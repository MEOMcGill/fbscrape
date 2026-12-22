"""Unit tests for capture-timeout diagnosis (issue #18). No network, no browser."""

from fbscrape.capture_diagnosis import classify_capture_failure


def test_no_marker_returns_none():
    assert classify_capture_failure("https://www.facebook.com/MarkJCarney2025/posts/1", []) is None


def test_none_url_and_no_names_returns_none():
    assert classify_capture_failure(None, []) is None


def test_checkpoint_url_is_flagged():
    assert (
        classify_capture_failure("https://www.facebook.com/checkpoint/1501092823525282/", [])
        == "checkpoint_url"
    )


def test_interstitial_query_name_is_flagged():
    names = ["CommentsListComponentsPaginationQuery", "usePseudoBlockedUserInterstitialF3Query"]
    assert classify_capture_failure(
        "https://www.facebook.com/MarkJCarney2025/posts/1", names
    ) == "interstitial_query:usePseudoBlockedUserInterstitialF3Query"


def test_checkpoint_query_name_is_flagged():
    assert classify_capture_failure("https://www.facebook.com/", ["FooCheckpointQuery"]) == (
        "interstitial_query:FooCheckpointQuery"
    )


def test_empty_names_are_ignored():
    assert classify_capture_failure("https://www.facebook.com/", ["", None]) is None
