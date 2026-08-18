# Topic 8: Capstone Project

Design and build an end-to-end AI application you can demonstrate and
explain — pulling together everything from Topics 1-7 into one project
that's genuinely yours, not a variation on the in-class examples.

## What "end-to-end" means here

A capstone should include, at minimum:

1. **A real interface** (Topic 7) — an API, and ideally a simple UI —
   not just a notebook someone has to read code to use.
2. **Retrieval or tool use** (Topics 3-5) — grounded in your own data or
   connected to your own tools, not the course's example policy
   document or toy functions.
3. **Evaluation** (Topic 6) — a golden dataset for *your* project,
   deterministic checks where possible, and at least one deliberate
   adversarial or edge-case test.
4. **Honest documentation of limitations** — every system built in this
   course has failure modes (Topic 4's RAG failures, Topic 5's tool-
   selection sensitivity). State yours plainly rather than hiding them.

## Suggested project shapes

Pick one, or propose your own:

- **A domain-specific RAG assistant** over documents you actually care
  about (course notes, a codebase's docs, a hobby's reference material).
- **A tool-using agent** for a real repetitive task (research aggregation,
  structured data extraction from unstructured sources, a scheduling
  assistant).
- **An evaluation-focused project**: build a small AI system *and* a
  genuinely rigorous evaluation harness for it, with the harness itself
  as a first-class deliverable, not an afterthought.

## Architecture, Model Choice, Data and Retrieval Strategy

Document, in your project's README:
- Why you chose the model(s) you used (size, hosted vs. local, cost).
- Where your data comes from and how it's kept current.
- Your retrieval strategy, if applicable, and why (Topic 4's hybrid
  retrieval / reranking / GraphRAG options are all fair game here, not
  just plain vector search).

## Evaluation, Limitations, Risks and Deployment Approach

Document:
- Your golden dataset and what it caught (a project with zero eval
  failures found is more likely to mean a weak eval set than a perfect
  system — dig for the real failure modes).
- Known limitations and risks (Foundations Topic 4's checklist —
  hallucination, bias, privacy, prompt injection — applied to your
  specific project).
- How you'd actually deploy this (Topic 7's Dockerfile pattern, or your
  own).

## Published to GitHub With Clear Documentation

A public (or shared-with-instructor) GitHub repo with:
- A README that lets a stranger run your project from a clean clone.
- Clear separation of engine/interface code (Topic 7's pattern).
- Your evaluation results included, not just claimed.

## Presenting

Live session: walk through your architecture, demo it live (not just a
recording), and be ready to explain a specific failure case you found
and how you'd fix it — that question is the one that separates a real
capstone from a demo that only works on the happy path.
