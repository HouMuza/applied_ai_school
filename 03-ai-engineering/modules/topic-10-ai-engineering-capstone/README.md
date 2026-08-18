# Topic 10: AI Engineering Capstone

Take an open-weight model and design a **production serving solution**
for a defined workload — the engineering counterpart to Applied AI's
capstone, focused on the model and inference stack rather than the
application layer.

## What to produce

A design document plus supporting calculations/code, covering:

### 1. Model Selection, Precision, Quantisation, and Hardware Requirements

- Which open-weight model, and why (size vs. capability for your
  workload — Topic 3's architecture inspection is your toolkit here).
- What precision/quantization you'd deploy at (Topic 6) and the
  quality/memory trade-off you're accepting.
- The hardware this implies: GPU memory needed for weights at your
  chosen precision, plus room for activations and KV cache.

### 2. KV Cache Budget, Serving Configuration, and Batching

- Using Topic 7's formula, calculate KV cache memory at your expected
  sequence lengths and target concurrency.
- State your batching strategy (Topic 8) and why — static batching may
  be fine for a low-traffic internal tool; continuous batching matters
  once you have real concurrent load.

### 3. Latency, Throughput, Observability, Deployment, and Cost

- Target latency/throughput for your specific workload (a chatbot has
  different requirements than a batch summarization job).
- What you'd monitor in production (Topic 9) and why those specific
  metrics.
- A rough cost estimate: GPU-hours needed to hit your throughput target
  at your expected request volume.

## Suggested workloads to design for

Pick one (or propose your own) — the right answer to every question
above changes significantly depending on which you choose:

- **A real-time chat assistant**: low latency (fast TTFT) matters most;
  moderate throughput; users notice every stall.
- **A batch document-processing pipeline**: throughput matters far more
  than any single request's latency; can tolerate a queue.
- **An on-device or edge deployment**: hard memory ceiling drives every
  other decision (this is where INT4 quantization stops being optional).

## Explaining the Engineering Decisions

The practical's explicit ask: **explain the reasoning**, not just state
conclusions. For each major decision (model size, precision, batching
strategy, hardware), be ready to answer "what would change your mind?"
— what different workload characteristics would have led you to a
different choice. This is the question that distinguishes genuine
engineering judgment from a checklist.

## Presenting

Live session: present your design document, and be ready to defend one
specific number (a KV cache calculation, a cost estimate, a latency
target) under questioning — this level's culmination test isn't whether
your project runs, it's whether you understand *why* the engineering
choices you made were the right ones for the workload you chose.
