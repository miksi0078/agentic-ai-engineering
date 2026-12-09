# Agentic AI Engineering

A hands-on path from core concepts to production-minded AI automation. This
repository starts with a working, retrieval-augmented FAQ assistant exposed as
an API and connected to an importable n8n workflow. It uses only Python's
standard library so you can run and test it without API keys or paid services.

## Quickstart: FAQ RAG assistant

### Requirements

- Python 3.10 or later
- n8n (optional, for the workflow integration)

### Run the API

```bash
python3 app.py
```

In another terminal, ask a question:

```bash
curl -X POST http://localhost:8000/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"How do I reset my password?"}'
```

The JSON response includes the retrieved answer, its source, and a simple
retrieval score. Questions without a matching knowledge-base entry receive a
clear fallback. Edit `knowledge.json` to add or change the assistant's
grounding material.

### Run tests

```bash
python3 -m unittest discover -s tests -v
```

### Connect with n8n

1. Start the API and make sure it is reachable from n8n. If n8n runs in Docker,
   start the API with `HOST=0.0.0.0 python3 app.py` and use the included
   `http://host.docker.internal:8000/ask` URL (adjust it for your environment).
   The API binds to `127.0.0.1` by default; only expose it on a trusted local
   network because this demo does not include authentication.
2. In n8n, import `workflows/faq-rag-assistant.json`.
3. Activate the workflow and send a POST request to the displayed production
   webhook URL with a JSON body such as `{"question":"How do I cancel?"}`.
4. The response includes the answer and source. No credentials are required
   for this local demo.

## Learning path

1. **Foundations:** inspect `tokenize` and `retrieve` in `app.py`; experiment
   with retrieval ranking and add relevant tests.
2. **API integrations:** trace the request through the HTTP API and the n8n
   Webhook → HTTP Request → Respond to Webhook workflow.
3. **Business automation:** extend the workflow with a real business trigger
   and add validation and error handling before connecting external services.
4. **RAG systems:** replace the small JSON knowledge base and lexical matching
   with chunking, embeddings, and a vector store; retain source attribution and
   tests for relevant, missing, and ambiguous context.
5. **Production readiness:** add authentication, observability, durable
   storage, deployment configuration, and human review for consequential
   actions before handling real customer data.

## Project layout

- `app.py` — dependency-free HTTP API and basic retrieval implementation
- `knowledge.json` — sample FAQ source material
- `tests/` — retrieval and API behavior tests
- `workflows/faq-rag-assistant.json` — importable n8n integration

This is an educational starter, not a production-ready customer support agent.
The retrieval method is intentionally small and transparent; evaluate
appropriate privacy, security, and reliability controls before using real data
or automating business actions.
