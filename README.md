# Thinking Views

Four agent skills that make an agent check its work the way a senior GTM engineer, a senior software engineer, a senior system architect and a sales team would.

I built these because I wanted an agent to look at a piece of work from more than one side before it calls it done. A code change gets the engineer's questions. A design gets the architect's. A sales workflow gets the GTM engineer's, and anything a seller will read gets the sales team's.

## What's inside

| Skill | It activates when you |
|---|---|
| `gtm-engineer-view` | Design, check or fix a go-to-market or revenue operations system: lead and reply pipelines, CRM data, duplicates, lead scoring and routing, cold email deliverability, handoffs between teams, slipping deals, call briefs and meeting notes. |
| `software-engineer-view` | Write, change, review or debug code: a diff or pull request, a failing test, writing or judging tests, old code with no tests, renaming a live database column or interface, checking code a coding agent wrote. |
| `system-architect-view` | Design a system or check a design, plan or fix for what could break: databases, scale, scheduled jobs, data pipelines, queues, caches, retries, APIs, permissions, releases, and agent systems. |
| `sales-team-view` | Build or judge anything a seller or sales manager will read or act on: alerts, deal risk flags, call briefs, handoff notes, CRM fields, pipeline reviews, forecasts, coaching material, and a deal's real state. |

Each skill is a set of jobs. Each job has numbered steps and ends with a fixed reply format, so you can check the answer.

## How the views work together

Install all four. Each skill names the other three and tells the agent to load the right one when a question belongs to another view. The engineer view hands a question about an unattended job to the architect view. The GTM view hands anything a seller will read to the sales view. With one skill on its own, those handoffs have nowhere to go.

The skills are general on purpose. Your project's own skill or files hold its facts and rules, and the skills tell the agent to follow them.

## Install for Claude Code

1. Add the marketplace:

   ```
   /plugin marketplace add AmitwalaH/thinking-views
   ```

2. Install the plugin:

   ```
   /plugin install thinking-views@thinking-views
   ```

3. Run `/reload-plugins` or start a new session.

The same steps from a shell:

```
claude plugin marketplace add AmitwalaH/thinking-views
claude plugin install thinking-views@thinking-views
```

To update later:

```
claude plugin marketplace update thinking-views
claude plugin update thinking-views@thinking-views
```

Auto-update is off by default for marketplaces like this one. To turn it on, run `/plugin`, open the Marketplaces tab, pick `thinking-views` and switch auto-update on.

The skills load with the plugin name in front, for example `thinking-views:software-engineer-view`.

## Install for claude.ai

1. Open the latest GitHub Release of this repo.
2. Download the four ZIP files. Each one holds one skill folder at its root.
3. Make sure code execution is on (Settings > Capabilities).
4. Go to Customize > Skills, click "+", then "Create skill", then "Upload a skill".
5. Upload each ZIP. Do it four times, once per skill.

## Other agents

I have not tested this yet. This command should install the skills for agents that the `skills` installer supports:

```
npx skills@latest add AmitwalaH/thinking-views
```

## Pick one install method per agent

Use one install method for each agent. If you install the plugin and also copy the skills in some other way, the agent sees two copies of each skill. They compete to activate, and you can't tell which one ran.

## What these skills run, send or fetch

Nothing. The skills are plain text instructions. There are no scripts, hooks, MCP servers or network calls in them. The scripts in `scripts/` and `tests/` are for working on this repo. They are not part of the plugin.

## How I test them

1. `scripts/check_skills.py` checks the format of every skill: the frontmatter, the name, the description, the size limits, em dashes and relative links. CI runs it on every pull request and every push to `main`.
2. The plugin validator checks the plugin and marketplace manifests in strict mode. CI runs it too.
3. CI scans the repo for secrets with gitleaks.
4. `tests/` has 20 trigger queries per skill and 3 tasks per skill with rubrics. `tests/README.md` explains how I run them and what counts as a pass.

The numbers for each release are in its notes under `docs/releases/`.

## Versions and changelog

I use semantic versioning. The version lives in `.claude-plugin/plugin.json`. [CHANGELOG.md](CHANGELOG.md) lists what changed in each version.

## Contributing

Open an issue first. [CONTRIBUTING.md](CONTRIBUTING.md) has the details. For a security problem, see [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).

## Disclaimer

These skills are provided as is, without warranty of any kind. Test them on your own work before you rely on them. This project is not affiliated with Anthropic, or with any employer or client of mine.
