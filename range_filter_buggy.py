def in_window(timestamp: int, start: int, end: int) -> bool:
    """Return the behavior of a deliberately faulty implementation.

    The independent API contract is [start, end), but this version
    mistakenly includes the upper bound.
    """
    return start <= timestamp <= end
