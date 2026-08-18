# AI Engineering

*Engineer AI*

Advanced, third level of the Applied AI School live cohort pathway.
Deep learning, PyTorch, transformers, training and fine-tuning,
inference, quantisation, KV caching, batching, model serving, and
deployment.

Part of the three-level pathway:

```
AI Foundations  ->  Applied AI     ->  AI Engineering
Use AI              Build with AI      Engineer AI
```

## Setup

Uses the same shared venv as Applied AI — see the repo root
`requirements.txt`. Every notebook here reuses
`Qwen/Qwen2.5-0.5B-Instruct` (introduced in Applied AI), now opened up
directly: its architecture, its attention mechanism, its KV cache.

**A CPU performance note**: forward passes (inference, generation,
inspection) are fast on CPU. A *backward* pass (training/fine-tuning)
on this model has a real fixed cost of tens of seconds per step in this
environment, regardless of batch size — Topic 5's fine-tuning demo is
scaled down accordingly (a handful of examples, few epochs) to keep
total runtime to a few minutes. A GPU removes this constraint entirely.

## Modules

| Module | Topic |
|---|---|
| [`topic-1-deep-learning-from-first-principles/`](modules/topic-1-deep-learning-from-first-principles/) | Tensors, forward/backward propagation, PyTorch training loop |
| [`topic-2-transformers-from-first-principles/`](modules/topic-2-transformers-from-first-principles/) | Embeddings, positional encoding, attention implemented from scratch |
| [`topic-3-understanding-llm-architecture/`](modules/topic-3-understanding-llm-architecture/) | Real model inspection, hooks, MHA/MQA/GQA |
| [`topic-4-llm-inference/`](modules/topic-4-llm-inference/) | Prefill vs. decode, sampling, benchmarking (TTFT, throughput) |
| [`topic-5-fine-tuning-and-model-adaptation/`](modules/topic-5-fine-tuning-and-model-adaptation/) | LoRA (runnable), QLoRA (explained, GPU-required) |
| [`topic-6-quantisation/`](modules/topic-6-quantisation/) | Scale/zero-point quantizer from scratch, GPTQ/AWQ explained |
| [`topic-7-kv-caching-and-llm-memory/`](modules/topic-7-kv-caching-and-llm-memory/) | Cache mechanics, memory budgeting, PagedAttention |
| [`topic-8-batching-scheduling-and-llm-serving/`](modules/topic-8-batching-scheduling-and-llm-serving/) | Static vs. continuous batching, chunked prefill |
| [`topic-9-production-deployment-and-scaling/`](modules/topic-9-production-deployment-and-scaling/) | Deployment guide, benchmarking script, parallelism strategies |
| [`topic-10-ai-engineering-capstone/`](modules/topic-10-ai-engineering-capstone/) | Capstone project brief |

## Status

Topics 1-8 built and validated (notebooks execute end to end on CPU).
Topics 9-10 are guides/scripts rather than notebooks, by design —
production deployment and a capstone design document aren't linear
notebook exercises.
