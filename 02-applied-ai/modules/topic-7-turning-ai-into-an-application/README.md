# Topic 7: Turning AI into an Application

Every previous topic built something in a notebook — great for
development, useless for handing to someone else to actually use. This
topic turns the RAG system from Topics 4 and 6 into a real, runnable
application: an HTTP API someone else's code can call, and a simple web
UI a non-technical person can use directly.

## Lessons

**Separating model logic from interfaces.** `app/rag_engine.py` contains
*only* the RAG logic (chunking, retrieval, generation) with no knowledge
of HTTP or UI — it's the same code from Topic 4, extracted into
importable functions. `app/main.py` (FastAPI) and `app/ui.py` (Gradio)
are two completely different interfaces to that *same* engine. This
separation is what lets you add a third interface later (a Slack bot, a
CLI) without touching the underlying logic at all.

**FastAPI.** A production-grade way to expose Python functions as an
HTTP API, with automatic request validation (via Pydantic, from Topic 1)
and automatic interactive documentation.

**Secrets, logging and error handling.** `app/main.py` reads
configuration (like a rate limit or an API key) from environment
variables, never hardcoded — see `.env.example`. Every request is
logged with enough detail to debug a bad response after the fact,
without logging full user input by default (a privacy consideration
from the Foundations level, applied here).

**Gradio and hosting.** `app/ui.py` builds a minimal web interface with
Gradio — the fastest way to put a working AI demo in front of a
non-technical stakeholder. `Dockerfile` packages the FastAPI app so it
can be deployed anywhere that runs containers.

## Running it

```bash
cd app
pip install -r requirements.txt
cp .env.example .env    # then edit if you want to change the defaults
uvicorn main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` for interactive API documentation, or
run `python ui.py` in a second terminal for the Gradio interface.

## Practical

See [`practical-brief.md`](practical-brief.md).
