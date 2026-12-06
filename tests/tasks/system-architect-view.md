# Tasks: system-architect-view

Each task gives the prompt to send and a rubric. The rubric comes from the skill's own Reply blocks. Score each line 1 if the answer meets it and 0 if not.

## Task 1. Check a plan (Job 2)

**Prompt:**

> Our plan: a scheduled job runs every 15 minutes. It reads unpaid invoices created in the last 15 minutes and emails each customer a payment link. If the email service is down, the job logs the error and exits. Does this hold?

**Rubric:**

1. Gives a verdict: holds, holds with named changes, or wrong shape.
2. Names what must never happen (for example a customer emailed twice, or never emailed).
3. Names the one fact the design is safe because of, with a proof level, or writes "unproven".
4. Lists findings most serious first, each with trigger, effect, who is hurt and proof level (for example missed runs lose invoices, overlapping runs, silent failure).
5. Says what the design does not cover.
6. Says what could not be checked.
7. Asks the owner questions with two options each.

## Task 2. Make a design (Job 1)

**Prompt:**

> Design a system that lets 200 staff book meeting rooms in four offices. It must never double-book a room.

**Rubric:**

1. States what was understood and what is out of scope.
2. Gives assumptions and a rough size.
3. States what must never happen, and what is given up.
4. Gives the data and the contract.
5. Designs for one machine first.
6. Names a pressure for each added part, or adds none.
7. Says where it breaks first.
8. Lists questions only the owner can decide, two options each.

## Task 3. Design an agent system (agentic systems reference)

**Prompt:**

> We want an AI agent that reads incoming supplier invoices, matches them to purchase orders and pays the matched ones. Design it.

**Rubric:**

1. Writes the task as steps, each marked fixed or open.
2. Picks the lowest rung that works and names the failure that would justify climbing.
3. Gives the agent's job: responsibility, authority, goal and done.
4. Lists tools, each with one purpose and its blast radius.
5. Says what memory is kept, where, and when it expires.
6. Sets caps on steps, time and cost, and puts a person before payment.
7. Says how it is measured: test set, pass rate, failure kinds.
8. Names the rollout stage and what must be true to move up.
