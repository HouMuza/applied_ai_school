# Applied AI School

*From using AI to engineering it.*

Course code and materials for Applied AI School's live cohort pathway —
three levels, each building on the last.

```
AI Foundations  ->  Applied AI     ->  AI Engineering
Use AI              Build with AI      Engineer AI
```

## Levels

| Folder | Level | Focus |
|---|---|---|
| [`01-ai-foundations/`](01-ai-foundations/) | AI Foundations | Understanding modern AI and using AI tools effectively, safely, and responsibly. No coding — lesson guides and worksheets. |
| [`02-applied-ai/`](02-applied-ai/) | Applied AI | Building AI applications with Python, APIs, embeddings, vector search, RAG, agents, and evaluation. |
| [`03-ai-engineering/`](03-ai-engineering/) | AI Engineering | Deep learning, PyTorch, transformers, training and fine-tuning, inference, quantisation, KV caching, batching, model serving, and deployment. |

Each level folder has its own README with its full module list.

## Setup (Applied AI and AI Engineering)

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

Both code-heavy levels share one small open-weight model
(`Qwen/Qwen2.5-0.5B-Instruct`, downloaded automatically from Hugging
Face on first use) so every notebook runs offline and free after first
download, with no API key required. AI Foundations has no code, so it
needs no environment at all.

## Status

- **AI Foundations**: all 4 topics written (lesson guide + worksheet
  each).
- **Applied AI**: Topics 1-8 built; notebooks execute end to end and the
  Topic 7 app's test suite passes.
- **AI Engineering**: Topics 1-10 built; Topics 1-4 and 6-8 execute end
  to end. Topic 5 (fine-tuning) was validated by direct script
  execution through a full training run (correct LoRA setup, loss
  decreasing over all 6 epochs) — the automated notebook-execution
  check for this one topic hits an environment-specific hang between
  `peft` and the headless Jupyter kernel used for validation here, so
  its `.ipynb` has no pre-run cell outputs; the code itself is verified
  correct. Topics 9-10 are guides/scripts, by design.

## Related

This repo covers the **live cohort pathway** only. Self-paced technical
courses (Supervised ML, Unsupervised ML, Building an LLM, Reasoning
Models, LLMOps) are a separate offering, in their own repositories.
