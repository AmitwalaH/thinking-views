# Tests

I test two things:

1. **Triggers.** Does the right skill activate for a real task, and stay quiet for a task that belongs to another view?
2. **Tasks.** Does an agent with the skill do the job better than the same agent without it?

Both call a real model. That costs tokens, and results vary from run to run, so I run every query three times.

## Files

| Path | What it holds |
|---|---|
| `triggers/<skill>.json` | 20 queries per skill: 10 that should trigger it and 10 near-misses that shouldn't |
| `tasks/<skill>.md` | 3 tasks per skill, each with a rubric taken from the skill's own reply format |
| `run_triggers.py` | Sends the trigger queries through `claude -p` and scores them |
| `results-<version>.md` | What I measured for that release |

A trigger entry looks like this:

```json
{"query": "...", "should_trigger": true, "either": ["skill-a", "skill-b"]}
```

`either` is optional. I use it for honest overlaps, where more than one view could fairly own the query.

When a query talks about code, a diff, a record or a document, the material is pasted into the query. Otherwise the agent goes looking for a file that isn't there, and the test measures that instead of the trigger.

## Running the trigger tests

You need Claude Code installed and signed in. Run from the repo root. The plugin loads with `--plugin-dir`, so nothing gets installed into your settings.

1. Check the scorer:

   ```
   python3 tests/run_triggers.py --self-test
   ```

2. Smoke test, two should-trigger queries per skill, one run each (8 calls):

   ```
   python3 tests/run_triggers.py --isolate --runs 1 --per-skill 2 --only-true
   ```

3. One skill, every query three times (60 calls), raw results saved:

   ```
   python3 tests/run_triggers.py --isolate --skills software-engineer-view --runs 3 --jobs 4 --out raw.json
   ```

4. All four skills (240 calls): drop `--skills`.

The runner prints how many `claude -p` calls it will make before it starts.

Every call starts in a new empty folder, with stdin closed, no saved session, a cap of 3 turns, and Bash, Edit, Write and NotebookEdit blocked. To block a skill by name, add `--deny "Skill(<name>)"`.

To compare two versions of a description, copy the plugin to a folder under `dist/` (it's git-ignored), change the description there, and point `--plugin-dir` at the copy.

## Isolation

Other plugins, and other copies of these skills, compete with the plugin under test. `--isolate` adds `--setting-sources project` to each call. That skips your user settings, so plugins switched on there and skills synced to your account don't load. Nothing in your settings changes. The plugin from `--plugin-dir` and the skills built into Claude Code still load, because everyone has those.

Don't use `--safe-mode` for this. It turns off the plugin under test as well.

Each call records its exit code and how the run ended (for example `success` or `error_max_turns`), so a failed call can be explained.

## Trigger pass rules

1. A hit counts only if the invoked skill name has the `thinking-views:` prefix. A copy of the same skill installed some other way doesn't count.
2. A should-trigger query must fire in at least 2 of 3 runs. If it has `either`, a hit on any listed skill counts.
3. A should-not query must fire in at most 1 of 3 runs.
4. A should-not query with `either` is an honest overlap. Any result passes. I report it but don't score it.
5. If another install of the same skills is present, I say so. It competes with the plugin and lowers the hit rate.

For a whole skill to pass, at least 8 of its 10 should-trigger queries must pass, and none of its should-not queries may fire it in more than 1 of 3 runs.

## Running the task comparison

For each task in `tasks/<skill>.md`:

1. Run the prompt three times with the plugin loaded (`claude -p "<prompt>" --plugin-dir .`).
2. Run it three times without the plugin, with no copy of these skills loaded. That's the baseline.
3. Strip anything that shows which side wrote an answer, such as skill names. Shuffle the six answers.
4. Someone who doesn't know which side wrote what scores each answer against the rubric, one point per line met.
5. Unblind and compare the average score of each side.

## Task pass rule

The runs with the skill must beat the baseline on the rubric for every task, with blind grading. A tie is a fail.

## Writing up results

Results go in `tests/results-<version>.md`: the raw counts per query and per task, the Claude Code version, the date, and any other installs of these skills that were present.
