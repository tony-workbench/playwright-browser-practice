# Exercise notes

## Goal and checkpoint

Goal: the intended button shows `Ready` after a click. The checkpoint compares the button's current text with that goal, so a click can complete while the goal fails.

## Exercises

All in [locator_and_checkpoint_exercises.py](../locator_and_checkpoint_exercises.py); the first is also [button_state_demo.py](../button_state_demo.py).

1. **Original demonstration:** one `Start` button changes to `Ready`; the assertion checks the observed result.
2. **H1, changed result:** the button changes to `Waiting` while the goal stays `Ready`. The runner accepts only the expected `AssertionError: Waiting`. Changing the assertion to `Waiting` would change the goal.
3. **H2, two buttons:** a role-only read matches both buttons and raises Playwright's strict-mode error, which `two_buttons()` catches and prints as expected. A unique test ID reads the intended button after its label changes; the other button stays `Enter`.
4. **H3, failure evidence:** the script prints the goal, the state before, the proposed action, the completed click, the state after, and the failed checkpoint. The proposed action is fixed in code.

## Points

- A locator finds elements; it does not change their text. The button's own JavaScript changes the label after the click.
- `page.set_content()` replaces the whole page, so both H2 buttons belong in one HTML string.
- A completed action, an observed state and a passed goal check are three separate pieces of evidence.
- A failed assertion stops normal execution, so print observations before asserting when investigating a failure.
- A role and exact name can still match several identical buttons. A stable test ID or a scoped section picks the target.
- For saving a document, the checkpoint would be reopening it and comparing its saved contents.
- An attempt or time limit only says when to stop; success still needs a positive check. These scripts have no retry loop.

## Scope

In-memory HTML and fixed actions only: no real website, navigation, authentication or retries.
Next ideas: duplicate-label and reversed-order variations that check the locator still picks the intended button.
