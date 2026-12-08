import pytest

from app.retry import call_with_retry


def test_returns_on_first_success():
    def action():
        return "ok"

    assert call_with_retry(action, attempts=3, sleep=lambda _delay: None) == "ok"


def test_retries_then_succeeds():
    state = {"tries": 0}

    def action():
        state["tries"] += 1
        if state["tries"] < 3:
            raise TimeoutError("partner timed out")
        return "ok"

    delays = []
    result = call_with_retry(
        action,
        attempts=3,
        base_delay=0.1,
        sleep=delays.append,
    )
    assert result == "ok"
    assert delays == [0.1, 0.2]


def test_raises_after_last_attempt():
    def action():
        raise TimeoutError("still down")

    with pytest.raises(TimeoutError):
        call_with_retry(action, attempts=2, sleep=lambda _delay: None)
