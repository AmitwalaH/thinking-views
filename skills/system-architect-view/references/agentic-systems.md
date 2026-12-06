# Agentic system design

Use this when the job is to design or judge a system where a model picks some of the steps. The check "An AI agent" in [SKILL.md](../SKILL.md) covers safety. This section covers the shape. Start from how agents fail, and plan an answer to each failure before the first run.

## 1. Who picks the next step?

Write the task as numbered steps a person would follow. Mark each step fixed or open. Fixed steps stay in code. Only open steps go to the model. Then take the lowest rung that does the job, and climb only when a measured failure calls for it. Each rung adds cost, delay and variation.

| Rung | Who decides | Fits |
|---|---|---|
| One model call | Code | One input, one output |
| A fixed chain of calls | Code | Stable steps in a known order |
| A router | Code, after one sorting call | Inputs that fall into clear kinds |
| Parallel calls, merged | Code | Subtasks that do not depend on each other |
| A lead that hands out work | The model, inside a brief | Subtasks that only show up during the work |
| Write, then critique, repeat | The model, with a stop rule | Clear quality rules, and revision helps |
| An agent in a loop | The model | An open path that each result reshapes |

## 2. Give the agent a job description

- **Responsibility:** it decides how to reach a goal. It never decides which goals are allowed, and it never sets the rules.
- **Authority:** what it may do without asking. Start with read-only. Widen only after it has earned it.
- **Goal:** a structured input with a success test, not a loose sentence.
- **Done:** the system decides when the run is over, not the agent's own feeling. When the success test cannot be met safely, it stops and hands over to a person.

## 3. The loop, and how it fails

The loop is: reason, act, observe, repeat. It ends on a final answer or on a cap.

| Failure | First fix |
|---|---|
| A call with bad arguments | A tighter schema, and an error message that says how to fix the call |
| The same call again and again | Keep the call history in view, and cap identical calls |
| An answer before the evidence | Require the answer to cite tool results |
| A run that never ends | A step cap and a time budget |

The agent does not run actions itself. A layer in code checks each request, applies the limits, runs it, and records what happened. Reflection and retries are bounded too.

## 4. Tools are contracts

- One purpose per tool. Names grouped by domain.
- The description says what it does, when to use it, and what comes back.
- Output is short, and says when it was cut.
- An error says what a valid call looks like.
- Each agent sees only the few tools its job needs.
- Small actions limit the damage of a wrong call. Broad actions are faster and riskier.
- Test: give a model the schema alone and look at the call it makes. A wrong call means the description needs work.

## 5. Memory in three layers

| Layer | Holds | Risk |
|---|---|---|
| Working | What is in the context right now | It overflows. Summarise or clear raw tool output once it is used. |
| Session | The plan, findings and open questions for this task | It goes stale inside a long run |
| Long-term | What carries across runs | Drift. Old or wrong memories steer new runs. |

Keep long-term memory small and curated. Decide what is stored, when it is read, and when it expires. Memory changes behaviour, so the same input can give a different run next month.

## 6. More than one agent

- One agent first. Add a second only when the work truly splits into separate lines, or one context cannot hold it.
- Coordination is the hard part, not intelligence. Shared state, context that falls out of step, and conflicting decisions are the old distributed-system problems again.
- Every worker gets a brief: the objective in one or two sentences, the output format, the tools it may use, and limits on scope and effort.
- Several agents multiply the cost. Match the effort to the size of the task.
- A lead agent gives structure and is also a single point of failure. Say what happens when it is wrong.

## 7. Measure before you tune

- Build a test set with known good outcomes first.
- Check four layers: the tool chosen, the arguments, the final answer, and the path it took.
- Runs vary. Run each task several times and track the pass rate.
- Read the whole trace of each failure and sort it: tool choice, arguments, memory, or putting the answer together. Each kind has a different fix.
- Every later change is scored against the same set before it ships.

## 8. Roll out in stages

1. **Shadow:** it runs beside people. Its output is reviewed and nothing acts on it.
2. **Assist:** its output reaches people as suggestions.
3. **A defined slice:** it handles one bounded kind of work, under monitoring.

At every stage: a step cap, a time and cost budget, least access, a person before any change of state, and a trace of every model call and tool call.

## 9. The failure that looks healthy

The servers are up, the calls succeed, and the behaviour is still wrong. So watch behaviour, not only uptime. The question changes from "which line failed" to "why did it decide that". Without a trace, nobody can answer it.

**Reply:**
```
The task as steps, each marked fixed or open: ...
The rung chosen, and the measured failure that justifies it: ...
The agent's job: responsibility, authority, goal, done: ...
Tools, each with one purpose and its blast radius: ...
Memory: what is kept, where, and when it expires: ...
Caps: steps, time, cost. Where a person approves: ...
How it is measured: test set, pass rate, failure kinds: ...
Rollout stage now, and what must be true to move up: ...
```
