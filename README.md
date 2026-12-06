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
