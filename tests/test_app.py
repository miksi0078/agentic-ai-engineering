import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from app import AssistantHandler, retrieve


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.documents = [
            {"title": "Password reset", "text": "Use the reset link.", "source": "account"},
            {"title": "Billing", "text": "Cancel a plan from Billing.", "source": "billing"},
        ]

    def test_returns_matching_answer_and_source(self):
        result = retrieve("How do I reset my password?", self.documents)

        self.assertEqual(result["source"], "account")
        self.assertEqual(result["answer"], "Use the reset link.")
        self.assertGreater(result["score"], 0)

    def test_returns_none_when_no_terms_match(self):
        self.assertIsNone(retrieve("weather forecast", self.documents))

    def test_empty_or_stop_word_only_questions_do_not_match(self):
        self.assertIsNone(retrieve("  ", self.documents))
        self.assertIsNone(retrieve("how do I", self.documents))


class AssistantApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), AssistantHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def request(self, path, body=None):
        data = None if body is None else json.dumps(body).encode()
        request = Request(self.base_url + path, data=data)
        with urlopen(request) as response:
            return response.status, json.loads(response.read())

    def test_health_endpoint(self):
        status, response = self.request("/health")
        self.assertEqual(status, 200)
        self.assertEqual(response, {"status": "ok"})

    def test_ask_returns_grounded_answer(self):
        status, response = self.request("/ask", {"question": "How can I cancel my subscription?"})
        self.assertEqual(status, 200)
        self.assertEqual(response["source"], "billing-help")
        self.assertIn("Billing", response["answer"])

    def test_ask_returns_fallback_without_a_match(self):
        _, response = self.request("/ask", {"question": "What is the weather?"})
        self.assertIsNone(response["source"])
        self.assertEqual(response["score"], 0)

    def test_ask_rejects_empty_question(self):
        with self.assertRaises(HTTPError) as error:
            self.request("/ask", {"question": " "})
        self.assertEqual(error.exception.code, 400)
        self.assertEqual(json.loads(error.exception.read())["error"], "Question must be a non-empty string")


if __name__ == "__main__":
    unittest.main()
