def in_window(timestamp: int, start: int, end: int) -> bool:
    """Correctly implement the API contract: [start, end)."""
    return start <= timestamp < end
