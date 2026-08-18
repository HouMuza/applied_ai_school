# Chapter 4. Applying AI to Real Work

**Assumptions:**
- You have read Chapters 2 and 3, and have at least one working prompt
  template from Chapter 3's practical exercise.
- You have a real, recurring task in mind from your own work, studies, or a
  business you are involved in. This chapter is far more useful worked
  against a real example than read in the abstract.

Chapters 2 and 3 made you good at getting a good answer out of an AI
assistant for a single task. This chapter is about a different, harder
question: *which tasks deserve that effort in the first place, and how much
of the task should actually be handed over?* Skilled use of AI is not
"use it for everything." It is knowing where it belongs.

## 4.1 What Makes a Good AI Use Case

Not every task is worth pointing AI at. The tasks that consistently pay off
share three traits, and it is worth checking a candidate task against all
three before investing effort in it.

**High volume or high frequency.** You, or someone, does this often enough
that even a modest time saving per instance adds up to something real. A
task you do once a year rarely justifies building a repeatable AI workflow
around it.

**Tolerant of imperfection, or fast to verify.** Either an occasional wrong
answer costs little, or a human can check the output far faster than doing
the task from scratch. A first-draft email a person will edit anyway is
low-stakes. A number that flows straight into a financial report with no
review step is not.

**Language- or pattern-heavy, not precision-critical.** Drafting,
summarising, classifying, and explaining tend to work well, because they
play to a language model's real strength: fluent, pattern-consistent
generation. Exact arithmetic at scale, legal certainty, and anything with
genuine safety consequences need far more caution, for exactly the
hallucination reasons Chapter 2 covered in detail.

### A quick test for high-stakes tasks

If a wrong answer on this task would be expensive, embarrassing, or
dangerous, *and* it would be hard to catch before it causes damage, treat
that as a reason to design careful human review into the process, covered
in the next section, not as a reason to avoid AI entirely. The two
extremes, using AI on everything with no oversight, or refusing to use it
anywhere it might occasionally be wrong, both throw away value. The middle
path, matching the level of oversight to the level of risk, is the actual
skill.

## 4.2 Augmentation Versus Automation, and Human-in-the-Loop

Two structurally different ways to bring AI into a task:

**Augmentation** means AI produces a draft, a suggestion, or an analysis,
and a person still makes the final call before anything happens. This is
lower risk, and it is nearly always where a new process should *start*,
even one that will eventually be more automated.

**Automation** means the AI's output goes directly into action, with no
human checkpoint in between. This is higher leverage, in that it saves the
most time, but it is only appropriate once you genuinely trust the failure
rate for that specific task, and once you have thought honestly about what
a mistake actually costs.

**Human-in-the-loop** is the deliberate design decision that sits between
those two extremes: not "review everything," which defeats the point of
using AI at all, and not "review nothing," which is simply automation
wearing a different name. It is a considered choice about exactly *which*
steps need a human eye, made by weighing the cost of a mistake at that
step against how quickly a human can verify the output there.

### A worked example: a support-ticket triage workflow

Imagine using AI to help route incoming customer support tickets.

- **Categorising the ticket type** (billing, technical, shipping) is a
  good candidate for automation. A misrouted ticket is annoying but cheap
  to correct downstream, and the pattern is easy for a model to learn
  reliably.
- **Drafting a reply to an angry customer** is a good candidate for
  augmentation. The AI's draft saves the agent real time, but a human
  reviewing tone and specifics before sending protects the relationship
  in a way that is worth the extra seconds.
- **Approving a refund over a certain dollar amount** should very likely
  stay human-in-the-loop with a hard checkpoint, because the cost of a
  wrong automated approval, at that specific step, is directly financial
  and difficult to reverse.

Notice that all three decisions live inside the *same* workflow. Good
design is rarely "AI for the whole process" or "AI for none of it." It is
a series of small, specific decisions, exactly the kind of decomposition
Section 4.4 turns into a repeatable habit.

## 4.3 When Conventional Software Is the Better Answer

AI is not always the right tool, and knowing when to reach for something
else is as much a part of this skill as knowing when to reach for AI.
Prefer a spreadsheet formula, a script, a database query, or a simple fixed
rule when:

- The task has one exact correct answer, and the method for getting there
  is already fully known. AI adds cost and uncertainty here for no
  corresponding benefit.
- Consistency matters more than flexibility. A rule-based system produces
  the exact same output for the exact same input, every single time; a
  language model, by its nature as described in Chapter 2, does not
  guarantee that.
- The volume is low enough that the effort of building even a simple AI
  workflow is not worth it compared to just doing the task directly.

A useful rule of thumb: reach for AI when a task involves judgement,
language, or unstructured input. Reach for conventional tools when it is a
fixed, well-defined calculation or lookup. Getting this choice right is
not a consolation prize for the tasks AI cannot do; it is a genuine skill,
and one that experienced practitioners are visibly better at than
beginners, who tend to reach for AI reflexively because it is the newest
tool in the box.

## 4.4 From Single Prompts to Repeatable Workflows

Chapter 3 built one reusable prompt template. A **workflow** chains several
steps together, extract information, then summarise it, then format it,
then route it to the right person, where each step's output becomes the
next step's input. Thinking in workflows rather than single prompts is
what turns "I asked AI for help with this one email" into "I redesigned
how this entire process works," which is the actual goal of this chapter,
and of the practical exercise that follows it.

Building a workflow from an existing process follows a consistent pattern:

1. **Map the process as it exists today**, step by step, noting who or
   what currently does each step and roughly how long it takes.
2. **Classify each step** using Section 4.1's test: good AI candidate,
   better left to conventional software, or a step that needs a human,
   full stop.
3. **For every step marked as a good AI candidate**, decide augmentation
   or automation using Section 4.2's reasoning, and justify the choice
   using the cost of a mistake at that specific step.
4. **Redraw the workflow** with these decisions marked directly on it: where
   AI helps, where conventional software runs unchanged, and where a human
   checks the output before it moves on.

This four-step pattern is not specific to any one process. It is the same
decomposition whether you are redesigning how a five-person team handles
customer emails or how you personally organise your weekly reading. The
scale changes; the reasoning does not.

## Chapter Conclusion

**Why this matters.** The single biggest difference between someone who
gets real, sustained value from AI and someone who has a few impressive
but disconnected experiences with it is whether they think in workflows,
with oversight designed in deliberately, or in isolated prompts. This
chapter's four-step pattern, map, classify, decide oversight, redraw, is
the single most reusable tool in this entire book. Expect to use it again,
literally, in Chapter 5's final project.

**A common mistake.** Automating a step because it is *technically
possible* to automate, rather than because the cost of an occasional
mistake at that step is genuinely low. Technical feasibility and
appropriate risk are two different questions, and this course has seen
learners answer only the first one, build something that works in testing,
and then be surprised when a low-probability but high-cost failure causes
real damage in production. Section 4.2's human-in-the-loop framework
exists specifically to force the second question to get asked, every time,
before the first one gets acted on.
