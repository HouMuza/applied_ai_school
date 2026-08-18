# Chapter 2. Understanding Modern AI

**Assumptions:**
- You have read Chapter 1.
- You have access to at least one AI assistant to try the examples in this
  chapter alongside reading it.

If you take one chapter of this book slowly, make it this one. Everything
that follows, prompting well, choosing the right task, designing for
safety, rests on the mental model built here. Skip it, and Chapters 3
through 5 become a list of tips to memorise. Read it properly, and they
become obvious.

## 2.1 AI, Machine Learning, and Deep Learning: Three Circles, Not Three Words

These three terms get used as if they were interchangeable. They are not.
They nest inside one another, like three circles of decreasing size.

**Artificial Intelligence** is the broadest circle: the general goal of
getting a machine to do something that would normally require human
judgement. That goal has been pursued since the 1950s, using many
different methods, most of which had nothing to do with what we now call
AI in everyday conversation.

**Machine Learning** is the middle circle: one *method* for reaching that
goal. Instead of a person writing explicit rules ("if the email contains
these seventeen words, mark it spam"), you show a system thousands of
labelled examples and let it find the pattern itself. The system's
"knowledge" ends up encoded not as rules a person wrote, but as
statistical patterns the system discovered.

**Deep Learning** is the innermost circle: a specific approach to machine
learning that uses large, layered networks loosely inspired by neurons in
the brain. Almost every AI product you have used in the last several
years, chatbots, image generators, voice assistants, translation tools,
is deep learning underneath.

Here is why this distinction is not academic trivia. When an AI system
gets something wrong, the *right way to think about the fix* depends
entirely on which of these three circles you are actually dealing with.

| System type | How it fails | How you fix a specific failure |
|---|---|---|
| Rule-based (hand-coded) | Predictably, on cases the rules did not anticipate | Add or edit the specific rule |
| Classical machine learning | On patterns underrepresented in its training data | Retrain with better, more representative data |
| Deep learning (what this course covers) | In ways that are often surprising, and not obviously traceable to one cause | You generally *cannot* "patch" one wrong answer directly; you work around it (better prompting, added context, human review) rather than editing the model |

That last row is the one that matters for this course. When ChatGPT gives
you a wrong answer, there is no single line of logic you can find and
correct, the way you could with a spreadsheet formula. The model's
behaviour emerges from patterns learned across an enormous amount of text,
not from rules anyone wrote down. That is precisely why the skills in
Chapters 3 through 5, prompting well, verifying outputs, designing human
oversight, exist: they are how you compensate for not being able to reach
in and fix the one wrong belief a model has, because there usually isn't
one wrong belief to find. There is a vast, tangled web of learned
statistical association, and you are steering it, not editing it.

## 2.2 Foundation Models and the Rise of Generative AI

Older machine learning systems were built for one job each. A system that
detected spam could not also recommend a product. A system that
transcribed speech could not also translate it. Each new capability meant
building, and training, an essentially new system.

**Foundation models** broke that pattern. A foundation model is trained
once, on a very large and general body of data, and can then be pointed at
many different tasks without being rebuilt from scratch, often just by
being asked, in plain language, to do something new. This is why a single
tool like ChatGPT can write an email, summarise a legal document, explain
a scientific concept, and debug a formula, without being "four separate
products." It is one foundation model, prompted four different ways.

**Generative AI** describes what these models do when their job is to
*produce* new content: text, images, code, audio, rather than to classify,
score, or retrieve something that already exists. This is the specific
capability this course focuses on, and it is worth being precise about
because "AI" in casual conversation can mean almost anything, from the
autocomplete on your phone keyboard to a self-driving car's perception
system. Every technique in this course applies to generative, foundation
model-based AI assistants, the category that includes ChatGPT, Claude,
Gemini, Copilot, and their peers.

## 2.3 How a Language Model Actually Works: Tokens, Context, and Inference

You do not need the mathematics behind a language model to use one well.
You need three concepts, and once you have them, a striking number of the
tool's quirks stop being mysterious and start being predictable.

### Tokens: the model does not read the way you do

A model does not see words. It sees **tokens**, chunks of text that are
often, but not always, smaller than a whole word. A common word like "the"
is usually one token. A less common or more complex word, "unbelievably,"
for instance, might be split into several pieces, something like `un`,
`believ`, and `ably`, each handled as a separate token, though the exact
split depends on the specific model.

This single fact explains several behaviours that otherwise look like
bugs:

- Models are sometimes unreliable at tasks like counting the letters in a
  word, or reversing a string of text, because they are working with
  token-shaped chunks, not individual characters, the same way you would
  find it harder to count vowels if the words were pre-chopped into random
  syllables.
- Models can be inconsistent with precise arithmetic on large numbers,
  because digits get grouped into tokens in ways that do not always align
  with place value the way you would expect.
- Two prompts that look almost identical to you, differing only in
  spacing, punctuation, or capitalisation, can occasionally produce
  noticeably different results, because they tokenise differently under
  the hood.

None of this means the tool is unreliable in general. It means these
*specific kinds* of tasks (exact character counting, precise large-number
arithmetic) are worth double-checking rather than trusting outright, a
theme that will come back throughout this course.

### Context: everything the model can "see" at once

The **context window** is the total amount of text a model can consider at
one time: your current message, the conversation history, any documents
you have attached, and its own operating instructions, all combined, up to
some limit that varies by model and product. Once a conversation grows
long enough to exceed that limit, the oldest parts start falling out of
view.

This is why a long-running conversation can seem to "forget" something you
said near the beginning: it has not forgotten in the human sense, it
genuinely no longer has access to that part of the exchange. It is also
why attaching a very long document and expecting the model to weigh every
single sentence equally does not always hold, models tend to attend most
reliably to information near the beginning and end of a long context, a
pattern researchers call the "lost in the middle" effect. The practical
takeaway is simple: for anything that matters, put the most important
information near the start of your prompt or near the end, right before
your actual question, rather than burying it in the middle of a long
attachment.

### Inference: how an answer actually gets built

**Inference** is the step where a trained model generates a response, and
it happens one token at a time. The model looks at everything so far
(your prompt, plus whatever it has already written in its own reply), and
predicts the single most probable next token. Then it does that again.
And again. An entire paragraph is built this way, one token, informed by
every token before it, at a time.

This explains something genuinely important about how a model "commits" to
a direction in an answer, and rarely backtracks. Once it has written the
first few sentences of a wrong explanation, every token after that is
being generated *in light of* that already-wrong text. The model is not
reasoning ahead to a conclusion and then writing it down; it is writing its
way toward a conclusion, one probable next step at a time, with no
built-in mechanism to stop, reconsider the whole answer, and start over.
This is a large part of why a wrong answer from an AI assistant often
reads as fully coherent and internally consistent rather than confused,
each individual step followed reasonably from the step before it, even
though the overall direction was wrong from very early on.

> **Why "the model is thinking" is a useful shorthand and a misleading one**
>
> It is natural to describe an AI assistant as "thinking" about your
> question, and this book will occasionally use that shorthand too,
> because the alternative is clunky. But it is worth being precise at
> least once: there is no separate step where the model privately decides
> what is true and then reports it to you. Some modern models do produce
> visible "reasoning" text before their final answer, and this can improve
> quality on harder tasks. But even that reasoning text is generated the
> same token-by-token way as everything else, it is not a fundamentally
> different, more reliable process happening behind the scenes. Treat any
> AI output, reasoning included, as one continuous act of prediction, not
> as a verified conclusion handed to you by a separate, more careful
> process.

## 2.4 Why Hallucinations Happen, and Where a Model's Knowledge Ends

A model generates the *statistically most likely next token*, not a
verified fact retrieved from a database. When it does not actually know
something, it does not reliably say "I don't know." It produces something
that *sounds* right, because sounding right, being fluent and
well-structured, is what its training rewarded it for. This is called a
**hallucination**: a fluent, confident, and wrong answer, and it is the
single most important risk to understand in this entire course.

Two related limits are worth knowing precisely, because they explain *when*
hallucinations become more likely:

**Knowledge cut-off.** Most models are trained on data up to some fixed
point in time and have no inherent awareness of anything after it, unless
the specific product you are using has added live web search on top of the
base model. Ask a model without that capability about very recent events,
and it will either say so, or, more dangerously, generate a plausible-
sounding but fabricated answer rather than admitting the gap.

**No built-in fact-checking.** A model does not consult a verified source
before answering. It produces patterns learned during training, and two
contradictory statements can come out of the same model with equal
apparent confidence, because confidence, in the sense of fluent, assertive
phrasing, is not connected to correctness the way it is when a careful
human expert states something with confidence.

### A short, honest table of where this bites hardest

| Task type | Hallucination risk | Why |
|---|---|---|
| Explaining a well-established concept | Low | Heavily represented in training data, many consistent sources |
| Summarising a document you provided | Low-moderate | Model can drift from the source, verify against the original |
| Citing specific sources, dates, or statistics from memory | High | Exactly the kind of precise, low-frequency detail models fabricate most often |
| Answering about very recent events | High (without live search) | Past the knowledge cut-off; the model may not admit this |
| Basic arithmetic on small numbers | Low | Simple and heavily represented |
| Multi-step arithmetic or logic on large numbers | Moderate-high | Errors compound across steps |

The pattern in that table is the real lesson: hallucination risk rises with
specificity and recency, and falls when the model is working from
information you have actually given it, rather than pulling from memory.
That single insight is the seed of Retrieval-Augmented Generation, a
technique the next course level, Applied AI, covers in depth: instead of
asking a model to *remember* a fact, you hand it the fact directly and ask
it to *use* that fact, which is a dramatically more reliable pattern.

## 2.5 Putting It Together: Reading an AI Answer Like a Skilled Reader

The three ideas in this chapter, tokens, context, and inference, and the
one risk built from them, hallucination, combine into a single practical
skill: reading an AI answer the way a skilled editor reads a draft, not the
way a casual reader consumes a finished article.

A skilled reader notices when a claim is oddly specific (an exact
statistic, a precise date, a named source) without an obvious reason the
model would know it precisely. A skilled reader notices when an answer
about a fast-moving topic does not mention any uncertainty about
timeliness. A skilled reader notices when a long answer stays confident in
tone all the way through, even in the parts that are furthest from
well-established facts, because confidence of tone, as you now know, is
not evidence of accuracy.

None of this requires distrust of the tool in general. Most of what an AI
assistant tells you, on most tasks, is genuinely reliable, and treating
every sentence with equal suspicion would make the tool useless. The skill
is *calibration*: knowing which parts of an answer sit in the low-risk zone
of the table above, and which sit in the high-risk zone, and adjusting how
much verification you do accordingly. Chapter 3 turns this reading skill
around and applies it to your *own* prompts, and Chapter 4 turns it into a
framework for deciding, task by task, how much oversight a given piece of
AI-assisted work actually needs.

## Chapter Conclusion

**Why this matters.** Tokens, context, and inference are not trivia to
memorise for their own sake. They are the mechanism behind nearly every
quirk you will encounter using AI tools: why long conversations lose track
of early details, why a model can sound certain while being wrong, why
some tasks (precise counting, exact recent facts) deserve more scepticism
than others. Understanding the mechanism turns "AI is unpredictable" into
"AI is predictable, once you know what to expect it to struggle with,"
which is a categorically more useful place to be.

**A common mistake.** Treating a model's confident tone as a proxy for
accuracy. This course has seen this mistake cause real damage: a
statistic cited in a report that turned out to be fabricated, a "fact"
repeated in a meeting that was actually a plausible-sounding invention.
The fix is not to distrust every answer equally. It is to know, from the
table in Section 2.4, exactly which kinds of claims warrant a second look,
and to look every time, calmly, as routine practice rather than an
afterthought.
