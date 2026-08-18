"""
FastAPI wrapper around rag_engine.RAGEngine -- the "interface" half of
Topic 7's model-logic/interface split.

Run: uvicorn main:app --reload --port 8000
"""
import logging
import os
import time
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from rag_engine import RAGEngine

# --- Secrets & config: from environment, never hardcoded ---
API_KEY = os.environ.get("APP_API_KEY", "dev-only-key-change-me")
RATE_LIMIT_PER_MINUTE = int(os.environ.get("RATE_LIMIT_PER_MINUTE", "20"))

# --- Logging: enough detail to debug a bad answer, without dumping full
# user input by default (a Foundations-level privacy consideration,
# applied here) ---
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("rag_app")

engine: RAGEngine | None = None  # loaded once, on startup -- not per-request
request_log: dict[str, list[float]] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    global engine
    logger.info("Loading RAG engine...")
    engine = RAGEngine()
    logger.info("RAG engine ready.")
    yield


app = FastAPI(title="Applied AI School -- Topic 7 Demo API", lifespan=lifespan)


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    request_id: str
    question: str
    answer: str
    sources: list[str]
    latency_seconds: float


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest, authorization: str = Header(default=None)):
    request_id = str(uuid.uuid4())[:8]

    # --- Auth ---
    if authorization != f"Bearer {API_KEY}":
        logger.warning(f"[{request_id}] rejected: bad or missing API key")
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    # --- Rate limiting ---
    now = time.time()
    history = [t for t in request_log.get(authorization, []) if now - t < 60]
    if len(history) >= RATE_LIMIT_PER_MINUTE:
        logger.warning(f"[{request_id}] rate limited")
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    history.append(now)
    request_log[authorization] = history

    # --- Error handling around the actual engine call ---
    start = time.time()
    try:
        result = engine.answer(req.question)
    except ValueError as e:
        logger.info(f"[{request_id}] bad request: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        logger.exception(f"[{request_id}] unexpected error during generation")
        raise HTTPException(status_code=500, detail="Internal error generating an answer")
    elapsed = time.time() - start

    # Log metadata, not the full question/answer text, by default.
    logger.info(f"[{request_id}] answered in {elapsed:.2f}s, {len(result['sources'])} sources used")

    return AskResponse(request_id=request_id, latency_seconds=round(elapsed, 3), **result)


@app.get("/health")
def health():
    return {"status": "ok", "engine_loaded": engine is not None}
