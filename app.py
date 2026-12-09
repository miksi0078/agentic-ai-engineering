import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


KNOWLEDGE_PATH = Path(__file__).with_name("knowledge.json")
STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "do",
    "does",
    "for",
    "how",
    "i",
    "in",
    "is",
    "it",
    "my",
    "of",
    "the",
    "to",
    "what",
    "when",
    "where",
    "with",
}
MAX_BODY_SIZE = 16_384
MAX_QUESTION_LENGTH = 1_000


def tokenize(text):
    return {
        token
        for token in re.findall(r"[a-z0-9]+", text.lower())
        if token not in STOP_WORDS
    }


def retrieve(question, documents):
    question_tokens = tokenize(question)
    if not question_tokens:
        return None

    ranked = []
    for index, document in enumerate(documents):
        matched_tokens = question_tokens & tokenize(
            f"{document['title']} {document['text']}"
        )
        score = len(matched_tokens) / len(question_tokens)
        ranked.append((score, -index, document))

    score, _, document = max(ranked, default=(0, 0, None))
    if score == 0:
        return None
    return {"answer": document["text"], "source": document["source"], "score": score}


def load_knowledge():
    with KNOWLEDGE_PATH.open(encoding="utf-8") as knowledge_file:
        return json.load(knowledge_file)


class AssistantHandler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok"})
            return
        self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/ask":
            self.send_json(404, {"error": "Not found"})
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "Invalid Content-Length"})
            return
        if content_length <= 0 or content_length > MAX_BODY_SIZE:
            self.send_json(400, {"error": "Request body must be between 1 and 16384 bytes"})
            return

        try:
            request = json.loads(self.rfile.read(content_length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Request body must be valid JSON"})
            return
        if not isinstance(request, dict):
            self.send_json(400, {"error": "Request body must be a JSON object"})
            return

        question = request.get("question")
        if not isinstance(question, str) or not question.strip():
            self.send_json(400, {"error": "Question must be a non-empty string"})
            return
        if len(question) > MAX_QUESTION_LENGTH:
            self.send_json(400, {"error": "Question must be 1000 characters or fewer"})
            return

        result = retrieve(question, load_knowledge())
        if result is None:
            self.send_json(
                200,
                {
                    "answer": "I couldn't find an answer in the available knowledge base.",
                    "source": None,
                    "score": 0,
                },
            )
            return
        self.send_json(200, result)


def main():
    host = os.environ.get("HOST", "127.0.0.1")
    server = ThreadingHTTPServer((host, 8000), AssistantHandler)
    print("FAQ assistant listening on http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
