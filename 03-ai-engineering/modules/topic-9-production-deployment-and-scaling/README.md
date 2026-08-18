# Topic 9: Production Deployment and Scaling

This topic is a guide plus a runnable benchmarking app, rather than a
notebook — deployment is inherently about running a persistent service,
not a linear sequence of cells.

## Model servers, containers, GPU deployment, observability

Applied AI Topic 7 already built the core pattern: separate model logic
(`rag_engine.py`-style) from the interface (FastAPI), containerize with
a `Dockerfile`. Production deployment for an LLM specifically adds:

- **A dedicated inference server** — for real workloads, you'd run
  something purpose-built (vLLM, TGI, or similar) instead of calling
  `model.generate()` directly inside a FastAPI request handler, because
  these servers implement Topic 7-8's KV caching and continuous batching
  properly, across many concurrent requests.
- **GPU deployment**: containers need the right CUDA base image and
  GPU passthrough (`--gpus` in Docker, or a GPU-enabled node in
  Kubernetes) — a plain `python:3.11-slim` image (like Applied AI
  Topic 7's) has no GPU access at all.
- **Observability**: structured logs (Topic 7's pattern), plus metrics
  specific to LLM serving — see the benchmarking metrics below — pushed
  to a monitoring system (Prometheus/Grafana or similar), not just
  printed to stdout.

## Benchmarking: TTFT, tokens/sec, GPU and memory utilization

`benchmark.py` in this folder runs exactly the metrics Topic 4 defined
(TTFT, inter-token latency, throughput) against a running server,
the way you'd actually validate a deployment before shipping it — hit
a real HTTP endpoint repeatedly and measure what users would experience,
not just what a single in-process call reports.

Run it:
```bash
cd ../../../02-applied-ai/modules/topic-7-turning-ai-into-an-application/app
uvicorn main:app --port 8000 &
cd ../../../../03-ai-engineering/modules/topic-9-production-deployment-and-scaling
python benchmark.py
```

## Data, Tensor, Pipeline, Context, and Expert Parallelism

When a model or workload is too large for one GPU, work is split across
several. Five distinct strategies, each splitting a *different* axis:

- **Data parallelism**: the *same* full model copied onto every GPU,
  each processing a different batch of requests — simplest, but needs
  the whole model to fit on one GPU.
- **Tensor parallelism**: a *single* layer's matrix multiplications are
  split across GPUs (e.g. each GPU holds a slice of the same weight
  matrix) — lets one layer be bigger than any single GPU's memory, at
  the cost of needing fast interconnect between GPUs for every layer.
- **Pipeline parallelism**: different *layers* live on different GPUs —
  GPU 1 holds layers 1-8, GPU 2 holds layers 9-16, and activations
  flow between them — less interconnect traffic than tensor parallelism,
  but can leave GPUs idle waiting on each other ("pipeline bubbles").
- **Context (sequence) parallelism**: a single very long sequence is
  split across GPUs by position, so no one GPU needs to hold the full
  sequence's activations/KV cache at once — relevant for very long
  context windows.
- **Expert parallelism**: specific to Mixture-of-Experts models, where
  different "expert" sub-networks live on different GPUs and each token
  is routed to only a few experts — lets total model size scale far
  beyond what fits on one GPU, without every token paying the full
  model's compute cost.

Real large-scale deployments typically combine several of these at
once (e.g. tensor parallelism within a machine, data parallelism across
machines) — a genuinely deep infrastructure topic that a single course
topic can only orient you toward, not fully cover.

## Practical: Deploy and Benchmark a Model-Serving Endpoint

1. Take Applied AI Topic 7's FastAPI app (or your own).
2. Run it locally (or containerize and run the container).
3. Run `benchmark.py` against it and record TTFT, throughput, and
   inter-token latency.
4. Write up: at your measured throughput, how many concurrent users
   could this single instance serve before latency degrades noticeably?
   What's your evidence?
