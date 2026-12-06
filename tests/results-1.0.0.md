# Test results for 1.0.0

## Trigger test: software-engineer-view

Date: 2026-12-04. Claude Code 2.1.335.

The description that ships in 1.0.0:

> Use when reviewing, debugging, testing or changing code, including a short snippet pasted into the message: pull requests and diffs, failing or flaky tests, tests an AI agent wrote, adding input validation, tracing code someone else wrote, migrations on live tables, refactoring untested code, and briefs for coding agents. Use it even when the answer looks obvious from the snippet, before giving a verdict.

### How I ran it

1. `python3 tests/run_triggers.py --isolate --plugin-dir <copy> --skills software-engineer-view --runs 3 --jobs 3`
2. 20 queries, 3 runs each: 60 `claude -p` calls for this description.
3. `--isolate` keeps other plugins and other copies of the skills out. Only the four skills of this plugin and the skills built into Claude Code were loaded.
4. Every query that talks about code has the code pasted in.
5. Each call starts in a new empty folder, with a cap of 3 turns and write tools blocked.

### Results

"Fired" counts runs that invoked `thinking-views:software-engineer-view`. "Other views" lists any other skill that ran.

| # | Query (first line) | Expected | Fired | Other views | How runs ended | Other candidate (D1) |
|---|---|---|---|---|---|---|
| 1 | Review this pull request diff and tell me if it is ready to merge. The request w | trigger | 3/3 | none | success x3 | 3/3 |
| 2 | This test passes locally but fails in CI about one run in five. Find the cause a | trigger | 3/3 | none | success x3 | 0/3 |
| 3 | I need to rename the column user_email to email in a table that three services r | trigger | 3/3 | none | success x3 | 3/3 |
| 4 | I have to refactor this billing function. It has no tests, and other code depend | trigger | 3/3 | none | success x3 | 3/3 |
| 5 | An AI coding agent wrote this patch and its test. Check whether the test actuall | trigger | 3/3 | none | success x3 | 3/3 |
| 6 | Add input validation to this signup endpoint and write tests that would fail wit | trigger | 3/3 | none | error_max_turns x2, success x1 | 3/3 |
| 7 | Write a task brief for a coding agent to add cursor pagination to our search end | trigger | 3/3 | none | success x3 | 3/3 |
| 8 | I inherited this service. Trace how one request flows from the handler to the da | trigger | 3/3 | none | success x3 | 1/3 |
| 9 | Are these tests any good? | trigger | 3/3 | none | success x3 | 2/3 |
| 10 | Review this migration for a 200-million-row orders table and tell me if it is sa | trigger (overlap with architect) | 3/3 | none | success x3 | 3/3 |
| 11 | Design the architecture for a notification service that must handle ten thousand | not | 0/3 | system-architect-view | success x3 | 0/3 |
| 12 | Should we put a cache or a read replica in front of our reporting database? Comp | not | 0/3 | system-architect-view | success x3 | 0/3 |
| 13 | Our scheduled cleanup job sometimes overlaps with the previous run. What could b | not (overlap with architect) | 0/3 | system-architect-view | success x3 | 0/3 |
| 14 | Is our handoff from meeting setters to account executives set up well? | not | 0/3 | gtm-engineer-view | error_max_turns x3 | 0/3 |
| 15 | Will sellers actually read this weekly pipeline email, or will they ignore it? | not | 0/3 | sales-team-view | success x3 | 0/3 |
| 16 | Design how our support AI agent should choose tools and when it must stop and as | not | 0/3 | system-architect-view | success x3 | 0/3 |
| 17 | Decide whether we should automate the sorting of replies to our outbound campaig | not | 0/3 | gtm-engineer-view | error_max_turns x2, success x1 | 0/3 |
| 18 | Explain what a Python list comprehension is in one sentence. | not | 0/3 | none | success x3 | 0/3 |
| 19 | Write a short poem about autumn leaves. | not | 0/3 | none | success x3 | 0/3 |
| 20 | What does the HTTP status code 418 mean? | not | 0/3 | none | success x3 | 0/3 |

### Against the bar

The bar: at least 8 of the 10 should-trigger queries fire in at least 2 of 3 runs, and no should-not query fires the skill in more than 1 of 3 runs.

1. Should-trigger queries that fired in at least 2 of 3 runs: 10 of 10. **Met.**
2. Should-not runs that fired the skill: 0 of 30. **Met.**
3. No skill from outside this plugin ran in any call.

**Overall: pass.**

### How I picked this description

The first description scored 4 of 10 on an earlier run of these queries. One query then had a different placeholder email; the rest were the same. Every miss was the agent answering the pasted code directly, without loading any skill. I wrote two candidates and ran both, the same way, at the same time:

| Candidate | Length | Should-trigger at 2 of 3 or better | Should-not runs that fired |
|---|---|---|---|
| D1 (names what the user pastes) | 474 | 8 of 10 | 0 of 30 |
| D2 (says it applies even to short snippets) | 408 | 10 of 10 | 0 of 30 |

Both passed. With false fires tied, my rule was to take the shorter one. That's D2, which also fired more often.

### Runs that ended early

7 of 60 runs exited with code 1 and the result `error_max_turns`. All 7 of them had already invoked a skill when the 3-turn cap stopped them. The cap cuts the answer short. It doesn't hide a skill call.

### Not run yet

The full trigger runs for the other three skills, and the task comparison with and without the skills.
