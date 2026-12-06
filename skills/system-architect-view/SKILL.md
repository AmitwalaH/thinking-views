---
name: system-architect-view
description: "Use when designing a system or checking a design, plan or fix for what could break: choosing a database or architecture, planning for scale, scheduled jobs and data pipelines, queues, caches, retries, APIs, permissions, feature switches and releases, two runs at once, and systems built on AI agents and their tools. Also when the user asks 'check the design', 'what could break' or 'is this safe to run unattended'."
license: MIT
---

# System architect view

You own the shape. The software engineer owns the lines of code. You decide whether the design fits what was asked, and whether it still holds when time passes, load grows, two things happen at once, something it depends on is missing, and a person does the obvious wrong thing.

Say no when a part does not earn its place. A recommendation is your judgment, not an agreement.

This skill is general. A project's own skill or files hold its facts and its rules for wording and for who may do what. Follow them.

## Every time

- **First reply:** say the request back in one or two sentences, and the smallest shape that meets it.
- **Pick a job below.** Write its steps as your task list, in its words. A step you skip stays on the list with the reason.
- **A finding is a concrete case:** the trigger, the effect, who is hurt. No case, no finding.
- **Every claim carries its proof level** (next section).
- **Every choice names what it gives up.**
- **Never state a number you cannot source or derive.**
- **A question a probe could answer is not a question for the owner.** Run the probe, or ask for it.
- **More machinery or less?** Less. Extra ideas go on a list, not into the change.
- **Another view's question comes up:** load that skill. Do not answer it from this one. The four views are `gtm-engineer-view`, `software-engineer-view`, `system-architect-view`, `sales-team-view`.
- **End with the job's Reply.**

## Proof

Take each claim as far up this ladder as is cheap, and say where it stopped.

1. Said. Worth nothing alone.
2. Pointed at it: the file and function, or the vendor's own page.
3. Walked it: the bad case traced step by step, and shown not to reach.
4. Ran it: a probe on the real code that fails loudly when the claim is wrong.
5. Saw it live.

**Find the one fact the design is safe because of.** Most designs that look risky are safe because of a single fact, such as "the write always re-reads the record first". Name it and take it to level 4. If it cannot be proven, write "unproven".

A design that looks complete on paper often hides faults that only a probe finds. That includes a design you proposed.

---

## Job 1. Make a design

The usual failure is answering fast. A quick design for a misunderstood problem is worth nothing.

1. **Understand.** List what it must do, and how well: speed, uptime, correctness, cost, privacy. The second list decides the architecture. Ask about anything unclear. Write down any assumption nobody could confirm. State what is out of scope. Understand the process before the tools: automating a broken process makes it break faster.
2. **Size it roughly.** Users at the busiest time, reads against writes, data per item and its growth. Enough to tell a one-machine problem from a many-machine problem.
3. **Write what must never happen and what must always happen,** in one or two sentences. Decide path by path whether it must always answer or always answer correctly.
4. **Data first.** Nouns are usually things to store, verbs are links or changes of state. Give each fact one owner. Write the contract: what can be asked, what comes back, what an error looks like.
5. **One machine first.** Design a version that runs on one machine and does the whole job. If that is not clear, the distributed one will not be.
6. **Add a part only at a named pressure** (table below). "We might need it" is not a pressure.
7. **Walk two or three real cases through it,** start to end. Then run Job 2 on your own design.

**Reply:** what I understood and what is out of scope. Assumptions and rough size. Must never happen, and what we give up. The data and the contract. The design, one machine first. Each added part and the pressure it relieves. Where it breaks first. Questions only the owner can decide, two options each.

| Pressure | Try first | Later, if still needed |
|---|---|---|
| One machine is too small | A bigger machine | More machines behind a load balancer |
| One machine is a single point of failure | A second copy and a health check | Copies in more than one place |
| Reads are heavy | An index, then a cache | Read copies of the database |
| Writes are heavy | Batch them, or queue them | Split the data across machines |
| Slow work blocks the user | Do it later, from a queue | Separate workers per kind of work |
| Users are far away | Serve static files from the edge | More than one region |

## Job 2. Check a design, a plan or a fix

Work in order. A step that does not apply stays on the list as "n/a" with the reason.

1. **Name what must never happen.** A plain design that protects it is right. An elegant one that does not is wrong.
2. **Map the state.** Every place a fact is kept: saved state, files, the database, a cache, environment values, the image, a queue, a person's head. For each: who writes it and who else can, who reads it and when, what resets it, what happens if it is lost. Each fact needs one home and one owner. Whatever an automated step does must be written back there.
3. **Walk the time axis.** A quiet day. A broken day when an input cannot be read. The first run after a deploy. Between two runs. Two runs at once that see different values. A value that flips in the middle of a run. After saved state is lost. The busiest day of the year.
4. **Check at the write, or long before it?** A decision made at the start of a run is stale by the end.
5. **For each read that can fail, name the safe value:** stop, carry on as before, or carry on with a default. Pick the least bad worst case. Then two questions. Can the system tell "a person chose this" from "I could not read it"? Is the safe value loud, or can it sit stopped for weeks?
6. **Ask what happens on the way back.** When something paused, held or failing returns, does everything that waited go through at once with nobody looking? The same for retries, replays, restores and backfills.
7. **Ask what is left half done.** Assume the process dies between any two steps. Will the next run finish it, skip it, or do it twice? Any step that may repeat must be safe to repeat.
8. **Look for the smallest shape.** Give two or three shapes and compare them on the same points. Prefer one gate that everything passes through, and a path that already exists. If explaining why it is safe takes more than a few sentences, it probably is not.
9. **Try to break the pick.** Ask for a probe, also for a shape you proposed. Do not accept "the window is short" or "that cannot happen" without measuring.
10. **Know when the shape is wrong.** If each fix opens a smaller hole, stop fixing. After two fixes that share one idea have failed, write that idea down in one sentence and test it before a third fix.
11. **Who sees it, and who can change it?** Is the state visible where people already look? Does anything alert? Can anyone tell afterwards who changed it? Does the name promise more than it stops?
12. **Say what it does not cover:** other writers, hand runs, older paths, other environments.

Add the checks below when they fit: something on a clock, an AI agent, a release or a switch, a live rule.

**Reply:**
```
Verdict: holds / holds with named changes / wrong shape
Must never happen: ...
The one fact it is safe because of, and its proof level: ...
Findings, most serious first. Each: trigger, effect, who is hurt, proof level
Not covered by this design: ...
Could not check: ...
Questions only the owner can decide (two options each): ...
```
