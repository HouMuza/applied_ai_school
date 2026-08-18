# Topic 4: Responsible AI and Final Project

## Lesson 1: Hallucination, Bias, Privacy and Prompt Injection

- **Hallucination** (from Topic 1): fluent, confident, wrong answers.
  The risk grows with how specific and checkable the claim is — a wrong
  general summary is less dangerous than a wrong number in a report.
- **Bias**: models learn from real-world data, which carries real-world
  biases. A model can produce outputs that systematically favor or
  disadvantage certain groups, without ever being explicitly asked to —
  this is a property of the training data and process, not a bug you can
  simply prompt away.
- **Privacy**: anything you type into a hosted AI tool may be stored,
  logged, or in some cases used for further training, depending on the
  provider and settings. Treat prompts the way you'd treat an email to
  an outside vendor — appropriate for the sensitivity of what's in it.
- **Prompt injection**: when AI reads content from an external source
  (a webpage, a document, an email) and that content contains hidden
  instructions trying to redirect the model's behavior. This becomes a
  real risk once AI has any ability to take action (send an email, edit
  a file), not just answer questions.

## Lesson 2: Copyright, Confidentiality and Data Protection

- **Copyright**: AI-generated content's ownership and originality are
  still legally unsettled in many jurisdictions, and models can
  reproduce material close to their training data. Don't assume
  AI-generated text or images are automatically free to use commercially
  without checking your specific situation.
- **Confidentiality**: pasting client data, unreleased business plans,
  or personal information from others into a public AI tool can breach
  confidentiality agreements or privacy law, even if you never intended
  to share it further — the tool provider is now a party with access to
  it.
- **Data protection**: organizations handling personal data (health
  records, financial information, anything covered by regulations like
  GDPR) need to know whether their AI tools meet the same data-handling
  standards as the rest of their systems, not assume they do.

## Lesson 3: Why Fluent Answers Are Not Necessarily Correct

This is worth stating on its own, separate from Lesson 1's mechanics: a
model's *writing quality* and its *factual accuracy* are produced by the
same process but are not the same thing, and confident wording is not
evidence of correctness. The more polished and certain an answer sounds,
the more tempting it is to skip verification — which is exactly
backwards from what the risk actually calls for.

## Lesson 4: Designing Human Review, and Knowing When Not to Use AI

Pulling Topics 3 and 4 together into one design habit: for any AI-
assisted step, decide up front (a) what could go wrong, (b) how bad it
would be if it did, (c) how a human would catch it, and (d) whether, given
all that, this step should even involve AI at all. Some tasks — high
stakes, hard to verify, sensitive data — should simply stay manual, or
stay conventional-software, and that's a legitimate design decision, not
a failure to "use AI enough."

## Practical

See [`final-project-worksheet.md`](final-project-worksheet.md).
