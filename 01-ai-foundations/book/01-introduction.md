# Chapter 1. Introduction: What This Course Actually Teaches

**Assumptions:**
- You have access to the internet and at least one AI assistant (ChatGPT,
  Gemini, Claude, Copilot, or similar). A free account is enough.
- You have typed at least one question into one of them before.
- You do not need any programming background. None of this course requires
  code.

## 1.1 The Gap Between Using AI and Understanding It

Almost everyone reading this book has already used an AI assistant. You have
probably asked one to draft an email, explain a concept, or help with
homework. That puts you ahead of where this course starts from zero, and
also exactly where the course needs to meet you, because *using* an AI
assistant and *understanding* one are two different skills, and only one of
them is common.

Here is a simple test. The next time an AI assistant gives you an answer,
ask yourself: *do I know why it said that, and would I know if it were
wrong?* Most people cannot answer either half of that question honestly.
They know the tool produces useful things, sometimes. They do not know
*why* it is useful, which means they also do not know the shape of its
failures, which means they cannot reliably catch those failures when they
happen. That gap, between casual use and real understanding, is what this
course closes.

It closes it in four weeks, across four topics, each of which becomes a
chapter of this book:

1. **Understanding Modern AI** (Chapter 2) builds the mental model. What is
   actually happening when you send a message to an AI assistant, in terms
   you can hold in your head without a computer science degree.
2. **Working Effectively With AI** (Chapter 3) turns that mental model into
   a skill. Specific, repeatable techniques for getting better results,
   built on *why* those techniques work, not just that they do.
3. **Applying AI to Real Work** (Chapter 4) is about judgement. Knowing
   which tasks are worth handing to AI, which are better left to
   conventional tools, and which need a human, full stop.
4. **Responsible AI and Your Final Project** (Chapter 5) is about the risks
   that come with all of the above, and closes with a project where you
   design a real AI-assisted solution and defend the decisions in it.

## 1.2 A Brief, Honest History of How We Got Here

You do not need a history lesson to use AI well, but a little context
explains why this moment feels different from the "AI" you may remember
from a few years ago, chatbots that only understood a narrow script, or
recommendation systems that quietly picked what you saw next.

For decades, "AI" mostly meant systems built for one job. A spam filter
detected spam and did nothing else. A fraud detector flagged suspicious
transactions and had no opinion about anything unrelated. Building a new
capability meant building a new system, largely from scratch, trained on
data specific to that one task.

What changed, roughly in the years leading up to this course, is the rise
of **foundation models**: systems trained once, on an enormous and general
mixture of text (and increasingly images, audio, and more), that can then
be pointed at many different jobs without being rebuilt. The same
underlying model can draft a contract clause, explain a medical term,
debug a spreadsheet formula, and write a birthday poem, not because
someone built four separate systems, but because the model learned general
patterns in language and reasoning broad enough to stretch across all four.
When that general capability is used to *produce* new content rather than
just classify or score something, we call it **generative AI**, and it is
the specific kind of AI this entire course is about.

This is also why the tool you use today can feel meaningfully better than
the one you used a year ago without you changing anything about how you use
it. The underlying models keep improving, the interfaces keep adding
features, and the gap between "clever demo" and "reliable daily tool"
keeps narrowing. It is also why any book that tries to teach you the
*current* interface of a specific product will be wrong within months. This
book does not do that. It teaches the underlying behaviour, tokens, context,
training, inference, that has stayed stable across every major model
released so far, and is likely to stay stable for a good while yet.

## 1.3 The Four Habits This Course Builds

Reduced to their simplest form, the four chapters ahead build four habits.
You will recognise all of them by the end of the course; here they are as a
preview, in the same order.

| Habit | What it protects you from |
|---|---|
| **Knowing what a model actually does** (Ch. 2) | Trusting fluent-sounding answers that are confidently wrong |
| **Prompting with intent** (Ch. 3) | Vague requests that produce vague, unusable results |
| **Choosing the right tool for the task** (Ch. 4) | Using AI where it adds risk instead of value, or ignoring it where it would clearly help |
| **Designing in human oversight** (Ch. 5) | Automating a mistake at scale instead of catching it once |

Notice that only one of these four habits is about writing better prompts.
The other three are about judgement: knowing what you are dealing with,
knowing where it belongs, and knowing how to watch it. That balance is
deliberate. Prompting skill is useful and teachable, and Chapter 3 teaches
it properly, but it is the smallest of the four habits in terms of how much
it actually protects you. The other three are what separate someone who
"uses AI a lot" from someone who uses it *well*.

## 1.4 What This Course Is Not

To set expectations honestly: this is not a course on how to become a
prompt engineer, a data scientist, or a software developer. It will not
teach you to build an AI system, only to use one with real skill and real
caution. If you finish this course and want to go further, build
applications on top of AI models, work with APIs, understand retrieval and
agents, that is exactly what the next level, **Applied AI**, is for. This
course is the foundation everything after it stands on, which is also why
it comes first.

It is also not a course that will tell you AI is either magic or a fad.
Both framings are wrong, and both make you worse at using the tool: magic
thinking makes you trust outputs you should check, and dismissiveness makes
you ignore a genuinely useful capability out of reflexive distrust. The aim
here is calibration, trusting AI exactly as much as the evidence in front of
you warrants, no more and no less, task by task.

## Chapter Conclusion

**Why this matters.** Every subsequent chapter in this course assumes you
have internalised the distinction between using AI and understanding it.
When Chapter 2 explains why a model can sound certain and be wrong at the
same time, that is not trivia, it is the single most consequential fact in
this entire book, because it is the fact that determines whether you catch
a costly mistake before it leaves your inbox or ships in your report.

**A common mistake.** Treating "I use ChatGPT every day" as equivalent to
"I understand how to use AI well." Frequency of use and quality of use are
different things, and this course has consistently seen daily users of AI
tools make the exact same avoidable mistakes as first-time users, because
familiarity with an interface is not the same as understanding what sits
behind it. The rest of this book is the difference between the two.
