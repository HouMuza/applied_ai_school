# Applied AI

*Build with AI*

Practical, second level of the Applied AI School live cohort pathway.
Building AI applications with Python, APIs, embeddings, vector search,
RAG, agents, and evaluation.

Part of the three-level pathway:

```
AI Foundations  ->  Applied AI     ->  AI Engineering
Use AI              Build with AI      Engineer AI
```

## Setup

All notebooks and the Topic 7 app use the shared venv and
`requirements.txt` at the repo root:

```bash
cd ../..
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Every notebook loads `Qwen/Qwen2.5-0.5B-Instruct` from Hugging Face — a
small, open-weight, Apache-licensed instruct model, chosen so the whole
level runs offline and free, with no API key required. The exact same
model is reused in the AI Engineering level, where its architecture
(including its use of grouped-query attention) is opened up directly.

**macOS note**: notebooks that combine `sentence-transformers` and a
`transformers` causal LM in one process set `KMP_DUPLICATE_LIB_OK=TRUE`
internally to avoid a known Apple Silicon OpenMP crash — no action
needed, just don't remove those lines if you're editing a notebook.

## Modules

| Module | Topic |
|---|---|
| [`topic-1-python-and-apis-for-ai/`](modules/topic-1-python-and-apis-for-ai/) | Python refresher, HTTP/REST/auth/rate-limits, building an API around a model |
| [`topic-2-building-with-language-models/`](modules/topic-2-building-with-language-models/) | System/user roles, temperature/sampling, structured outputs, streaming |
| [`topic-3-embeddings-and-semantic-search/`](modules/topic-3-embeddings-and-semantic-search/) | Embeddings, similarity, FAISS, building retrieval by hand |
| [`topic-4-retrieval-augmented-generation/`](modules/topic-4-retrieval-augmented-generation/) | Chunking, context construction, citations, RAG failure modes |
| [`topic-5-tools-function-calling-and-agents/`](modules/topic-5-tools-function-calling-and-agents/) | Hand-rolled ReAct agent loop, tool calling, failure modes |
| [`topic-6-evaluating-ai-systems/`](modules/topic-6-evaluating-ai-systems/) | Golden datasets, LLM-as-judge, adversarial testing, guardrails |
| [`topic-7-turning-ai-into-an-application/`](modules/topic-7-turning-ai-into-an-application/) | FastAPI + Gradio app, Dockerfile, logging, secrets |
| [`topic-8-capstone-project/`](modules/topic-8-capstone-project/) | Capstone project brief |

## Status

Topics 1-8 built and validated (notebooks execute end to end; the
Topic 7 app's test suite passes). Topic 8 is a project brief rather
than code, by design.
