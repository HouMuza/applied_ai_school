# Chapter 3. Working Effectively With AI

**Assumptions:**
- You have read Chapter 2 and can explain, in your own words, why a
  fluent answer is not automatically a correct one.
- You have an AI assistant open and are willing to actually try the
  prompt rewrites in this chapter, not just read them.

Chapter 2 gave you a mental model of what a language model is doing.
This chapter turns that model into a skill: getting reliably better
results from the same tool, on the same day, without needing a better
model to be released. Everything here is technique built on mechanism.
If a piece of advice in this chapter feels like a "trick," go back and
connect it to Chapter 2 first, tricks are forgotten, mechanisms are not.

## 3.1 Instructions, Context, and Constraints

Almost every disappointing AI answer is missing one of three ingredients.
Naming them turns "that answer wasn't very good" into a specific,
fixable diagnosis.

**Instructions** are what you actually want done, stated specifically. "Make
this better" is not an instruction, it is a wish. "Cut this to 150 words
for a reader with no background in finance, and keep all three numbers" is
an instruction. The model cannot infer a standard of quality you have not
described, in the same way a new colleague could not either.

**Context** is the background the model needs to do the task *well*, not
just technically complete it. Who is the audience? What has already been
tried? What does "good" look like for this specific case, as opposed to
the general case? If you know something relevant that is not in your
prompt, the model does not know it either, no matter how obvious it seems
to you.

**Constraints** are the boundaries: length, tone, format, and what to avoid.
A generic answer with no constraints is often technically correct and
practically useless, too long to skim, wrong register for the audience, or
in a shape that cannot be dropped straight into whatever you are actually
building.

### A worked comparison

| | Weak prompt | Prompt with instructions, context, and constraints |
|---|---|---|
| **Ask** | "Write about our return policy." | "Write a 100-word customer-facing summary of our 30-day return policy, for a first-time online shopper who has never returned anything to us before. Reassuring tone, no legal jargon, end with the one action they need to take." |
| **What's missing in the first** | No audience, no length, no tone, no clear deliverable | *(nothing, it has all three)* |
| **Typical result** | A generic paragraph, could belong to any company, wrong length for the actual use case | A usable draft close to what you would actually publish |

Before sending any prompt, a genuinely useful habit is to ask yourself
whether you have given the model the same information you would give a
competent colleague encountering this task for the first time. If the
answer is no, you have found the gap.

## 3.2 Zero-Shot and Few-Shot Prompting, and Structured Output

**Zero-shot** prompting means asking directly, with no examples: "Summarise
this email in two sentences." This works well for tasks the model has
almost certainly seen thousands of times before in training, and it is
the right default for straightforward, common requests.

**Few-shot** prompting means showing the model one or two examples of the
exact input-output pattern you want *before* giving it the real input. This
is the single highest-leverage technique in this chapter for getting a
consistent format or style, especially on tasks that are unusual, or where
"good" is easy to recognise but hard to describe in words. Showing beats
explaining, almost every time.

**Structured output** means asking for the response in a specific,
predictable shape: a table, a bulleted list with the same fields every
time, or a simple labelled format. This is what turns a one-off answer
into something repeatable. A free-text paragraph has to be re-read and
re-interpreted every time; a consistent structure can be scanned, compared,
or handed to someone else without translation.

### Worked example: from zero-shot to structured few-shot

Suppose you are extracting information from customer feedback, one message
at a time, and want the same three data points every time.

**Zero-shot** ("What's the main issue in this message and how urgent is
it?") tends to produce a different-shaped answer for every message: a
sentence sometimes, a short paragraph other times, occasionally missing
the urgency rating entirely because the model did not judge it obviously
present.

**Few-shot with structured output** looks like this: you show the model
two examples of a customer message alongside the answer in the exact
format you want (`ISSUE: ... / URGENCY: low, medium, or high / SUGGESTED
ACTION: ...`), and then give it the real message and ask for the same
format. The result comes back the same shape every single time, because
you showed the model precisely what "done" looks like instead of
describing it in the abstract.

This is what makes an AI-assisted workflow *repeatable* rather than a
series of one-off conversations, a distinction Chapter 4 builds on
directly when it moves from single prompts to full workflows.

## 3.3 Working With Documents, Images, Tables, and Spreadsheets

Modern assistants increasingly accept more than typed text: uploaded
documents, screenshots, photographs, and, in many products, spreadsheets or
tables directly. The framework from Section 3.1, instructions, context,
constraints, still applies. An attached file is *context*. It is not a
substitute for telling the model what you actually want done with it.

Two habits consistently save real time here:

- **State the goal before, or alongside, the attachment**, rather than
  attaching a file and hoping the model infers your intent. "Pull every
  date and dollar amount from this contract into a table with columns
  Date, Amount, and Clause" gets a dramatically more useful result than
  uploading the contract with no instruction at all.
- **Spot-check anything numeric against the source.** This is Chapter 2's
  hallucination risk, applied to reading a file rather than answering from
  memory. A model summarising a spreadsheet can misread a number, drop a
  row, or misattribute a figure to the wrong category, and it will do so
  in the same fluent, confident tone as everything else it writes. Checking
  a handful of the extracted numbers against the original document takes a
  minute and catches almost every real error before it matters.

## 3.4 Choosing the Right Tool Without Becoming Dependent on One

Different assistants, and different modes within the same assistant (a
faster, lighter-weight mode versus a slower mode built for harder reasoning
tasks), trade off speed, depth, and cost differently. A quick email does
not need the same tool as untangling a genuinely difficult problem, and
using a heavyweight tool for every trivial task is its own kind of
inefficiency.

The larger risk over time is not choosing the wrong tool for one task, it
is single-tool dependency: learning only one product's interface so
thoroughly that you are stuck when it changes, goes down, or simply is not
the best option for a specific job. The skill this course builds is
working with AI as a *category*, prompting well, structuring requests,
verifying outputs, which transfers instantly to whatever specific tool you
are handed at a new job, on a new laptop, or after your current favourite
product changes its interface again.

## Chapter Conclusion

**Why this matters.** Instructions, context, constraints, and structured
output are not a checklist for one perfect prompt. They are the building
blocks of a *repeatable* way of working with AI, and repeatability is what
turns a clever one-off answer into something you can rely on across dozens
of similar tasks. Chapter 4 takes this exact foundation and scales it from
a single prompt to a full, multi-step workflow.

**A common mistake.** Rewriting a prompt from scratch every single time
instead of building and reusing a template. If you have found a prompt
structure that reliably produces what you need for a recurring task, the
efficient move is to save it, with clear blanks for the parts that change,
and reuse it, not to reinvent the instructions, context, and constraints
from nothing each time you need the same kind of output. The practical
exercise at the end of this chapter's original module is built around
exactly this: turning one good prompt into a template you will actually
use again.
