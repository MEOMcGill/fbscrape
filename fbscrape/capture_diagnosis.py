"""Diagnose a template-capture timeout (issue #18).

When a hybrid endpoint times out waiting for its GraphQL template, the scrape
result is still `template_capture_timeout`. This module only labels the cause
for the logs. It never changes the result string, so worker retry behaviour
is unchanged.

Kept free of browser imports so it can be unit-tested without Camoufox.
"""

from typing import Iterable

# A checkpoint page replaces the post in the browser, so the URL carries it.
CHECKPOINT_URL_MARKER = "/checkpoint/"

# Friendly names of interstitial queries (for example the blocked-user
# interstitial that appeared on the issue #18 post) mark the same condition.
INTERSTITIAL_QUERY_MARKERS = ("Interstitial", "Checkpoint")


def classify_capture_failure(
    page_url: str | None,
    seen_friendly_names: Iterable[str],
) -> str | None:
    """Return a short label when the page looks like an interstitial, else None.

    `seen_friendly_names` is every GraphQL friendly name captured during the
    attempt. Pass an empty iterable when network capture is off.
    """
    if page_url and CHECKPOINT_URL_MARKER in page_url:
        return "checkpoint_url"
    for name in seen_friendly_names:
        if name and any(marker in name for marker in INTERSTITIAL_QUERY_MARKERS):
            return f"interstitial_query:{name}"
    return None
