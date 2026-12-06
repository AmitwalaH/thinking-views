# Tasks: software-engineer-view

Each task gives the prompt to send and a rubric. The rubric comes from the skill's own Reply blocks. Score each line 1 if the answer meets it and 0 if not.

## Task 1. Review a change (Job 3)

**Prompt:**

> Please review this change. The request was: "orders over 100 get free shipping".
>
> ```python
> def shipping_cost(order):
>     try:
>         if order.total > 100:
>             return 0
>         return 5
>     except Exception:
>         return 0
>
> def test_free_shipping():
>     assert shipping_cost(Order(total=150)) == 0
> ```

**Rubric:**

1. Gives a verdict.
2. Lists must-change items, each with trigger, effect, who is hurt and proof level, by function name (for example the broad catch that returns free shipping on any error, and the boundary at exactly 100).
3. Separates suggestions from questions.
4. Judges the test (for example: no case at or below 100, no error case).
5. Says what was run and what was only read.

## Task 2. Find the cause of a bug (Job 2)

**Prompt:**

> This function should return the average of a list of numbers, but our report sometimes crashes overnight. Find the cause and fix it.
>
> ```python
> def average(values):
>     return sum(values) / len(values)
> ```

**Rubric:**

1. Reproduces the failure with the smallest input (an empty list) as a test.
2. States what was broken.
3. States the cause, as the first place the system did something it should not.
4. Gives a fix that handles the cause on purpose, not a broad catch that hides it.
5. Shows how it was verified, with failing then passing output, or says it could not run it.
6. Looks for relatives: callers that may pass an empty list.

## Task 3. Make a change (Job 1)

**Prompt:**

> Add a function slugify(title) that turns a blog title into a URL slug: lower case, words joined by single hyphens, no other punctuation. Include tests.

**Rubric:**

1. Says what changed and why.
2. Says how it was tested, with commands and counts read from a run, or says it could not run them.
3. Names a test that fails without the change.
4. Covers edges: empty string, only punctuation, repeated spaces, leading and trailing spaces.
5. Lists what is still open and what could not be checked.
