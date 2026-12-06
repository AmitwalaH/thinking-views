#!/usr/bin/env python3
"""Run trigger tests: send each query to `claude -p` with this plugin loaded,
and record which skills the agent invoked.

Usage:
    python tests/run_triggers.py --isolate --runs 3                    # full run, all files
    python tests/run_triggers.py --isolate --skills software-engineer-view --runs 3
    python tests/run_triggers.py --isolate --runs 1 --per-skill 2 --only-true   # smoke test
    python tests/run_triggers.py --self-test                           # check the scorer

A hit counts only when the invoked skill name has the `thinking-views:` prefix.
Each run starts in a new empty folder, with stdin closed, no saved session,
a turn cap, and write tools blocked.

--isolate adds `--setting-sources project`. The run then skips user settings,
so plugins switched on there and skills synced to the account do not load.
The plugin from --plugin-dir and the skills built into Claude Code still load.
"""

import argparse
import json
import math
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PREFIX = "thinking-views:"
REPO = Path(__file__).resolve().parent.parent
DENY = ["Bash", "Edit", "Write", "NotebookEdit"]


def parse_stream(stream_lines):
    """Return (skills invoked by Skill tool calls, final result event or {})."""
    skills, result = [], {}
    for line in stream_lines:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result":
            result = event
        if event.get("type") != "assistant":
            continue
        for block in event.get("message", {}).get("content", []):
            if block.get("type") == "tool_use" and block.get("name") == "Skill":
                skills.append(str(block.get("input", {}).get("skill", "")))
    return skills, result


def is_hit(skills, targets):
    wanted = {PREFIX + t for t in targets}
    return any(s.lstrip("/") in wanted for s in skills)


def passes(entry, fires, runs):
    """Pass rule: should-trigger fires in at least 2 of 3 runs; should-not in at most 1 of 3.

    A should-not entry with "either" is an honest overlap: any result passes.
    """
    if entry["should_trigger"]:
        return fires >= math.ceil(runs * 2 / 3)
    if entry.get("either"):
        return True
    return fires <= math.floor(runs / 3)


def run_once(query, args):
    cmd = [
        "claude", "-p", query,
        "--plugin-dir", str(args.plugin_dir),
        "--output-format", "stream-json", "--verbose",
        "--no-session-persistence",
        "--max-turns", str(args.max_turns),
        "--disallowedTools", " ".join(DENY + args.deny),
    ]
    if args.isolate:
        cmd += ["--setting-sources", "project"]
    with tempfile.TemporaryDirectory() as empty:
        try:
            proc = subprocess.run(cmd, cwd=empty, stdin=subprocess.DEVNULL,
                                  capture_output=True, text=True, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            return {"exit": None, "result": "timeout", "turns": None, "skills": []}
    skills, result = parse_stream(proc.stdout.splitlines())
    return {"exit": proc.returncode, "result": result.get("subtype", "no result event"),
            "turns": result.get("num_turns"), "skills": skills}


def self_test():
    def tool(name, skill):
        return json.dumps({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": name, "input": {"skill": skill}}]}})
    lines = [tool("Skill", "thinking-views:software-engineer-view"),
             tool("Skill", "other-copy:sales-team-view"),
             tool("Read", "thinking-views:sales-team-view"), "not json",
             json.dumps({"type": "result", "subtype": "error_max_turns", "num_turns": 4})]
    got, result = parse_stream(lines)
    assert got == ["thinking-views:software-engineer-view", "other-copy:sales-team-view"], got
    assert result["subtype"] == "error_max_turns"
    assert is_hit(got, ["software-engineer-view"])
    assert not is_hit(got, ["sales-team-view"]), "a copy without the prefix must not count"
    assert passes({"should_trigger": True}, 2, 3) and not passes({"should_trigger": True}, 1, 3)
    assert passes({"should_trigger": False}, 1, 3) and not passes({"should_trigger": False}, 2, 3)
    assert passes({"should_trigger": False, "either": ["a", "b"]}, 3, 3)
    assert passes({"should_trigger": True}, 1, 1) and not passes({"should_trigger": True}, 0, 1)
    assert is_hit(["thinking-views:b"], ["a", "b"]) and not is_hit(["thinking-views:c"], ["a", "b"])
    print("self-test passed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--per-skill", type=int, default=0, help="only the first N entries per skill (0 = all)")
    ap.add_argument("--only-true", action="store_true", help="only should-trigger entries")
    ap.add_argument("--skills", nargs="*", default=None)
    ap.add_argument("--plugin-dir", default=str(REPO))
    ap.add_argument("--isolate", action="store_true", help="skip user settings: no other plugins, no synced skills")
    ap.add_argument("--max-turns", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--jobs", type=int, default=1, help="claude -p calls to run at the same time")
    ap.add_argument("--deny", nargs="*", default=[], help="extra tools to block, e.g. Skill(name)")
    ap.add_argument("--out", default=None, help="write raw results as JSON here")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return 0

    plan = []
    for f in sorted((REPO / "tests" / "triggers").glob("*.json")):
        if args.skills and f.stem not in args.skills:
            continue
        entries = json.loads(f.read_text())
        if args.only_true:
            entries = [e for e in entries if e["should_trigger"]]
        if args.per_skill:
            entries = entries[: args.per_skill]
        plan += [(f.stem, e) for e in entries]

    print(f"Plan: {len(plan)} queries x {args.runs} runs = {len(plan) * args.runs} claude -p calls", flush=True)
    calls = [(i, r) for i in range(len(plan)) for r in range(args.runs)]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        outcomes = list(pool.map(lambda c: run_once(plan[c[0]][1]["query"], args), calls))

    results, failed = [], 0
    for i, (skill, entry) in enumerate(plan):
        raw = [outcomes[k] for k, (qi, _) in enumerate(calls) if qi == i]
        targets = entry.get("either") or [skill]
        fires = sum(is_hit(r["skills"], targets) for r in raw)
        ok = passes(entry, fires, args.runs)
        failed += not ok
        results.append({"skill": skill, "query": entry["query"], "should_trigger": entry["should_trigger"],
                        "targets": targets, "fires": fires, "runs": args.runs, "pass": ok, "raw": raw})
        first_line = entry["query"].splitlines()[0][:70]
        print(f"[{'PASS' if ok else 'FAIL'}] {skill} should_trigger={entry['should_trigger']} "
              f"fires={fires}/{args.runs} skills={[r['skills'] for r in raw]} "
              f"exits={[(r['exit'], r['result']) for r in raw]} :: {first_line}", flush=True)

    print(f"TOTAL: {len(results)} queries, {len(results) - failed} pass, {failed} fail")
    if args.out:
        Path(args.out).write_text(json.dumps(results, indent=2) + "\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
