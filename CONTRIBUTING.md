# Contributing

Thanks for taking a look. Please read this before you open a pull request.

## Open an issue first

I want to see the problem before the fix. A pull request with no issue behind it may get closed.

## Show me the failure

In the issue, give me:

1. The prompt that caused the problem, word for word.
2. What the agent did. Paste the output, or the part that went wrong.
3. What you expected it to do.
4. Which skill was involved, or which skill should have activated and didn't.
5. The agent and version you used.

Take any private details out of the prompt and output before you post them.

## Wording changes need evidence

A skill's wording, and its description most of all, decides when it activates and what it does. So I only merge a wording change with before and after evidence:

1. Run the same prompts with the current wording and with yours.
2. Use the trigger and task tests in `tests/`, plus the prompt from your issue.
3. Paste the results for both versions in the pull request.

A change that reads better but has no evidence won't get merged.

## New skills

I don't take new skills by pull request. If you think a view is missing, open an issue and tell me what gap it fills.

## Checks

Run these before you push:

```
python scripts/check_skills.py
claude plugin validate --strict .
```

Write in plain words and short sentences, and no em dashes.
