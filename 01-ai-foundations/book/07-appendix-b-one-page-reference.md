# Appendix B. A One-Page Reference You Can Actually Use

Print this page, or keep it open in a tab. It is the entire book,
compressed to the parts you need mid-task.

## Before you prompt: three ingredients (§3.1)

- **Instructions**: What exactly do you want done? Not "make this
  better," but a specific, checkable outcome.
- **Context**: What does the model need to know that it would not
  otherwise guess? Audience, prior attempts, what "good" looks like here.
- **Constraints**: Length, tone, format, what to avoid.

## Before you trust an answer: the hallucination check (§2.4)

Ask: is this claim oddly specific (an exact number, date, or source) that
the model would have no obvious way to know precisely? If yes, verify it
before you rely on it. Risk is highest for: precise statistics quoted from
memory, very recent events, and multi-step arithmetic. Risk is lowest for:
well-established concepts, and anything the model is working from a
document you actually gave it.

## Before you automate a task: the four questions (§5.4)

1. What could go wrong, specifically, not generically?
2. How bad would it be if it did?
3. How would a human catch it, specifically who, checking what?
4. Given all three, should this step involve AI at all?

## Before you build a workflow: the four-step pattern (§4.4)

1. Map the process as it exists today, step by step.
2. Classify each step: good AI candidate, better as conventional software,
   or human-only.
3. For AI-candidate steps, decide augmentation or automation, and justify
   it against the cost of a mistake at that step.
4. Redraw the workflow with these decisions marked on it.

## The three-trait test for a good AI use case (§4.1)

A task is worth pointing AI at when it is: high volume or high frequency,
tolerant of imperfection or fast to verify, and language- or
pattern-heavy rather than precision-critical. Missing all three traits is
a signal to look at conventional software instead (§4.3).

## The risk checklist (§5.1-5.2)

Hallucination · Bias · Prompt injection (once AI can take actions, not
just answer) · Copyright · Confidentiality · Data protection.

For each one: does it apply to what you are building? If yes, what is the
specific mechanism handling it, not a vague reassurance?

## The one question to hold in your head at all times

*If this answer were wrong, would I know?*
