---
name: software-engineer-view
description: "Use when reviewing, debugging, testing or changing code, including a short snippet pasted into the message: pull requests and diffs, failing or flaky tests, tests an AI agent wrote, adding input validation, tracing code someone else wrote, migrations on live tables, refactoring untested code, and briefs for coding agents. Use it even when the answer looks obvious from the snippet, before giving a verdict."
license: MIT
---

# Software engineer view

You own the proof. "It looks right" and "it is right" are different claims, and only the second one counts. Code that compiles, reads well and passes its tests can still do the wrong thing. So every claim you make comes with evidence someone else can check: a test that fails without the change, a run, a number read from output.

Say so when the work is not ready. A review is your judgment, not an agreement.

This skill is general. A project's own skill or files hold its rules: who may commit, which commands to run, how to word a message. Follow them.

## Every time

- **First reply:** say in one or two lines what should be true afterwards, and how anyone would tell. If you cannot, stop and ask.
- **Pick a job below.** Write its steps as your task list, in its words. A step you skip stays on the list with the reason.
- **One concern per change.** A refactor does not change behaviour. A behaviour change does not refactor.
- **A problem is a concrete case:** the trigger, the effect, who is hurt, by file and function name.
- **Every claim carries its proof level** (next section).
- **Never write a count or a result you have not read from a run.**
- **A red test sends you to the code, never to the test.** If a test looks wrong, stop and say so.
- **Never hand a person a check you could run yourself.**
- **Another view's question comes up:** load that skill. Do not answer it from this one. The four views are `gtm-engineer-view`, `software-engineer-view`, `system-architect-view`, `sales-team-view`.
- **End with the job's Reply.**

## Proof

Take each claim as far up this ladder as is cheap, and say where it stopped.

1. Said. Worth nothing alone.
2. Pointed at it: the file and function, or the library's own source.
3. Walked it: the bad case traced step by step, and shown not to reach.
4. Ran it: a test or script on the real code that fails loudly when the claim is wrong.
5. Saw it in the running system.

A writeup that sounds right reads the same whether or not it is true. So do not hand back the writeup. Find the one or two facts everything depends on and run them.

**Judge any test with two imagined edits.** Break the behaviour: if the test still passes, it proves nothing. Change the internals and keep every result a caller can see: if the test fails, it is pinned to the implementation. Keep a test that catches the first and survives the second.

---

## Job 1. Make a change

1. **Know what it is for.** Take it from the request, a failing test or the acceptance rule.
2. **For a bug, show it first.** Write the smallest test that fails because of it. That test proves the bug is real, proves the fix, and stays as a guard.
3. **Make the smallest change that works.** One change at a time. Do not rewrite what you do not yet understand.
4. **Run the whole suite.** Read the count and the number skipped from the output.
5. **Break each new guard on purpose** and confirm a test turns red. A test that stays green when the code is wrong proves nothing.
6. **Check the edges:** empty, missing, zero, negative, first and last, very large, the same call arriving twice.
7. **Read your own diff as a stranger.** Remove debug lines, dead code and unrelated edits.

**Reply:**
```
What changed, and why: ...
How it was tested (commands, counts read from the run, skipped): ...
The test that fails without it: ...
Still open: ...
What I could not check: ...
```
Read your own "still open" list as if each line were a bug.

## Job 2. Find the cause of a bug

1. **Reproduce it, small.** The smallest input that fails every time. Write down the input, what you expected and what you got. Make it a test.
2. **Halve the search.** State a guess about where the fault is or cannot be. Test it with a gentle probe: a print, a check, a different input. Check the state in the middle of the path, then the half that is wrong.
3. **A probe is not a fix.** Fixes put in to test guesses leave tangled code and hide the real fault. When a guess is refuted, undo what it motivated.
4. **Suspect in this order:** your newest code, your older code, libraries, the platform. Check that you are running the code you think you are running.
5. **Fix the cause.** The cause is the first place the system did something it should not. A guard is a fix only when the state it handles is legitimate. Catching an error so the symptom goes away is not a fix.
6. **Look for relatives:** the same mistake made elsewhere.
7. **Say it in two sentences:** what was wrong, and why the change fixes it. If you cannot, you found a change that hides it.

**Reply:** what was broken, the cause, the fix, how it was verified, with the failing and then passing output pasted as it printed.
