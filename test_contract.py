"""A separate test written from the independent API contract [start, end)."""
from sut import in_window


def test_upper_boundary_from_contract():
    assert in_window(20, 10, 20) is False
