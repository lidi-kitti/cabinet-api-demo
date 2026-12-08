def call_with_retry(action, attempts=3, base_delay=0.0, sleep=None):
    """Retry a flaky call. Tests pass a no-op sleep so they stay fast."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    pause = sleep if sleep is not None else __import__("time").sleep
    last_error = None
    for attempt in range(attempts):
        try:
            return action()
        except Exception as exc:
            last_error = exc
            if attempt == attempts - 1:
                raise
            pause(base_delay * (2**attempt))
    raise last_error
