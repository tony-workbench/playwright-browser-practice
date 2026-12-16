"""Start the headless browser both scripts use."""

import os

from playwright.sync_api import Browser, Playwright


def launch_browser(playwright: Playwright) -> Browser:
    """Launch headless Chromium, or an installed browser channel named in PLAYWRIGHT_CHANNEL (for example chrome)."""
    channel = os.environ.get("PLAYWRIGHT_CHANNEL") or None
    return playwright.chromium.launch(channel=channel, headless=True)
