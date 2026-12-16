# Playwright Browser Practice

Two Playwright scripts on made-up pages that separate "the click worked" from "the page did what I wanted", plus a locator that matches two buttons.

## What you need

- Python 3.9 or newer
- About 100 MB of download for Playwright's headless Chromium (installed in step 2)

## Steps

1. Get the code:

   ```sh
   git clone https://github.com/tony-workbench/playwright-browser-practice.git
   cd playwright-browser-practice
   ```

2. Create a virtual environment, install Playwright, and download its Chromium:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python -m playwright install chromium
   ```

3. Run the basic check. It prints `Observed: Ready`:

   ```sh
   .venv/bin/python button_state_demo.py
   ```

4. Run the four exercises, which are also the test. Two checkpoints fail on purpose and are reported as expected; the script exits with an error only on an unexpected result:

   ```sh
   .venv/bin/python locator_and_checkpoint_exercises.py
   ```

Both scripts run the browser headless. To use an installed Google Chrome instead of the downloaded Chromium, set `PLAYWRIGHT_CHANNEL=chrome` before the command.

## Docs

- [docs/notes.md](docs/notes.md): the goal, each exercise, and what it shows

## Licence

[MIT](LICENSE)
