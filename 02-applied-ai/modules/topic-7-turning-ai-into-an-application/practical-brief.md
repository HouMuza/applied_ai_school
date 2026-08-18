# Practical: Turn One of Your Systems Into an Application

Take the RAG system (or the agent from Topic 5) and turn it into
something someone else can actually use, following the pattern in this
folder.

## Steps

1. **Extract the logic.** Pull the core function(s) — no HTTP, no UI —
   into their own module, the way `rag_engine.py` does here.
2. **Wrap it in FastAPI.** One endpoint that accepts a question and
   returns an answer, with request validation and at least one error
   case handled explicitly (empty input, retrieval returning nothing,
   generation failing).
3. **Add logging.** Every request should leave enough of a trail to
   debug a bad answer later, without logging anything you wouldn't want
   read back to you (Foundations Topic 4, applied practically).
4. **Add a UI.** A Gradio interface calling your API — the target is
   "someone with zero technical background could use this."
5. **Containerize it.** A working `Dockerfile` that builds and runs your
   app end to end.

## Bring to the live session

A working demo — API running, UI running, both actually answering
questions against your own knowledge base or tool set. This is the
direct foundation for Topic 8's capstone.
