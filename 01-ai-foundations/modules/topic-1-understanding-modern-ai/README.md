# Topic 1: Understanding Modern AI

No coding in this level — this guide is written to be read, discussed
live, and worked through with whatever AI assistant you have access to.

## Lesson 1: AI, Machine Learning and Deep Learning

These three terms get used interchangeably, but they nest inside each
other:

- **Artificial Intelligence** is the broad goal: getting machines to do
  things that normally require human judgement.
- **Machine Learning** is one way to get there: instead of hand-coding
  rules, you show a system examples and let it find the pattern itself.
- **Deep Learning** is a specific kind of machine learning that uses
  large, layered neural networks. Almost every AI system you've used in
  the last few years — ChatGPT, image generators, voice assistants — is
  deep learning underneath.

The reason this distinction matters practically: when someone says "the
AI got it wrong," the fix depends entirely on which of these three
you're actually dealing with. A hand-coded rule system fails
predictably and you can patch the exact rule. A deep learning model
fails in ways that are much harder to predict or patch directly — which
is the root of a lot of what this course covers.

## Lesson 2: Generative AI and Foundation Models

Older machine learning systems were usually built for one narrow job:
detect spam, recommend a product, approve a loan. **Foundation models**
are trained once, on a huge amount of general data, and can then be
pointed at many different jobs without being rebuilt from scratch.
**Generative AI** is what these models do when their job is to *produce*
new content — text, images, code, audio — rather than just classify or
score something that already exists.

This is why a single tool like ChatGPT can write an email, summarize a
contract, and debug code without being "three different products" —
it's one foundation model, prompted three different ways.

## Lesson 3: How LLMs Work, Conceptually — Tokens, Context, Inference

You don't need the maths to use these systems well, but three concepts
explain almost every quirk you'll run into:

- **Tokens**: the model doesn't see words, it sees tokens — chunks of
  text, often smaller than a whole word. This is why models are
  sometimes odd at counting letters or doing precise arithmetic: they're
  reading in token-shaped pieces, not character by character.
- **Context**: everything the model can "see" at once — your
  conversation so far, any documents you've attached, its own
  instructions — has a size limit (the **context window**). Once a
  conversation is long enough, earlier parts fall out of view, and
  answers can start ignoring things you said a while ago.
- **Inference**: the step where a trained model actually generates a
  response to your prompt, one token at a time, each new token chosen
  based on everything before it. This is why models "commit" to a
  direction early in an answer and rarely backtrack — by the time
  they've written something questionable, later tokens are being
  generated *in light of* that earlier text.

## Lesson 4: Why Hallucinations Happen, and Where Model Knowledge Ends

A model generates the *most statistically likely next token*, not a
verified fact. When it doesn't actually know something, it doesn't
reliably say "I don't know" — it produces something that *sounds* right,
because sounding right is what it was trained to do. This is a
**hallucination**: a fluent, confident, wrong answer.

Two related limits worth knowing:
- **Knowledge cut-off**: most models are trained on data up to some
  fixed date, and have no built-in awareness of anything after it,
  unless the tool you're using adds live search on top.
- **No built-in fact-checking**: a model doesn't consult a database
  before answering — it's producing patterns from what it learned during
  training. Two contradictory statements can both come out sounding
  equally confident.

## Practical

See [`practical-worksheet.md`](practical-worksheet.md).
