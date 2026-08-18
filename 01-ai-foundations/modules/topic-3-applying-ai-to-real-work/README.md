# Topic 3: Applying AI to Real Work

## Lesson 1: What Makes a Good AI Use Case

Not every task is worth pointing AI at. The tasks that pay off share a
few traits:
- **High volume or high frequency** — you (or someone) does this often
  enough that a small time saving per instance adds up.
- **Tolerant of imperfection, or easy to check** — either the cost of an
  occasional wrong answer is low, or a human can verify the output
  quickly (much faster than doing the task from scratch).
- **Language- or pattern-heavy, not precision-critical** — drafting,
  summarizing, classifying, and explaining tend to work well; exact
  arithmetic, legal certainty, and anything with real safety
  consequences need much more caution (see Topic 4).

A quick test: if a wrong answer here would be expensive, embarrassing,
or dangerous, and hard to catch before it causes damage, treat that as a
reason to slow down and add human review, not a reason to avoid AI
outright.

## Lesson 2: Augmentation versus Automation, and Human-in-the-Loop

- **Augmentation**: AI produces a draft, suggestion, or analysis; a
  person still makes the final call. Lower risk, and usually where a
  process should *start*.
- **Automation**: AI's output goes directly into action with no human
  step in between. Higher leverage, but only appropriate once you trust
  the failure rate and the cost of a mistake.
- **Human-in-the-loop** is the deliberate design of *where* a person
  checks the AI's work — not "review everything" (defeats the purpose)
  and not "review nothing" (risky), but a considered choice about which
  steps need a human eye based on cost of error and how easy the output
  is to verify.

## Lesson 3: When Conventional Software Is the Better Answer

AI is not always the right tool. Prefer conventional software (a
spreadsheet formula, a script, a database query, a simple rule) when:
- The task has one exact correct answer and the rule for getting there
  is already known — AI adds cost and uncertainty for no benefit.
- Consistency matters more than flexibility — a rule-based system gives
  the exact same output for the exact same input, every time; a
  language model, by design, does not guarantee that.
- The volume is low enough that the setup cost of an AI workflow isn't
  worth it.

A good rule of thumb: reach for AI when the task involves judgement,
language, or unstructured input; reach for conventional tools when it's
a fixed, well-defined calculation or lookup.

## Lesson 4: From Single Prompts to Repeatable Workflows

Topic 2 built one reusable prompt template. A **workflow** chains
several steps together — extract, then summarize, then format, then
route to the right person — where each step's output feeds the next.
Thinking in workflows rather than single prompts is what turns "I asked
AI for help with X" into "I redesigned how X gets done," which is the
actual goal of this topic's practical.

## Practical

See [`practical-worksheet.md`](practical-worksheet.md).
