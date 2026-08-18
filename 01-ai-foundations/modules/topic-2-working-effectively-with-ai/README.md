# Topic 2: Working Effectively with AI

## Lesson 1: Instructions, Context and Constraints

A prompt has three ingredients, and most disappointing answers are
missing one of them:

- **Instructions** — what you actually want done. Vague instructions
  ("make this better") get vague results. Specific instructions ("cut
  this to 150 words for a non-technical reader, keep the three numbers")
  get specific results.
- **Context** — the background the model needs to do the task well:
  who the audience is, what's already been tried, what "good" looks
  like for this particular case. If you know something relevant that
  isn't in the prompt, the model doesn't know it either.
- **Constraints** — the boundaries: length, tone, format, what to avoid.
  Constraints are often the difference between a usable first draft and
  one you have to heavily edit.

A useful habit: before sending a prompt, check whether you've actually
given the model the same information you'd give a competent colleague
doing this task for the first time.

## Lesson 2: Zero-Shot and Few-Shot Prompting, Structured Outputs

- **Zero-shot** prompting is just asking directly, with no examples —
  "summarize this email in two sentences." Works well for tasks the
  model has clearly seen thousands of times before.
- **Few-shot** prompting means showing the model one or two examples of
  the exact input/output pattern you want *before* giving it the real
  input. This is the single highest-leverage technique for getting a
  consistent format or style, especially for tasks that are unusual or
  where "good" is hard to describe in words but easy to show.
- **Structured output**: asking for the response in a specific,
  parseable shape (a table, a bulleted list with fixed fields, JSON) —
  turns a free-text answer into something a spreadsheet, a script, or
  another system can actually consume. Even without writing code, this
  is what makes an AI-assisted workflow *repeatable* rather than a
  one-off conversation.

## Lesson 3: Working with Documents, Images, Tables and Spreadsheets

Modern assistants can take more than typed text as input: uploaded
documents, screenshots, photos, and increasingly spreadsheets or tables
directly. The instructions/context/constraints framing from Lesson 1
still applies — the file is *context*, not a replacement for telling the
model what you actually want done with it. Two habits that save real
time:
- State what you want *about* the file up front ("pull out every date
  and dollar amount into a table"), rather than just attaching it and
  hoping.
- For anything with numbers you'll rely on, spot-check a few values
  against the source file — this is the same hallucination risk from
  Topic 1, applied to "reading" a document rather than answering from
  memory.

## Lesson 4: Choosing the Right Tool, Without Becoming Dependent on One

Different assistants (and different modes within the same assistant —
"fast" vs "reasoning" models, for example) trade off speed, depth, and
cost differently. A quick email doesn't need the same tool as debugging
a gnarly problem or checking your reasoning on something important.

The bigger risk long-term is single-tool dependency: if you only ever
learn one interface, you're stuck when it changes, goes down, or simply
isn't the best tool for a specific job. The skill this course is
building is *working with AI as a category*, not memorizing one
product's menus.

## Practical

See [`practical-worksheet.md`](practical-worksheet.md).
