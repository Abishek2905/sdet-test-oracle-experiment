from sut import in_window

def test_upper_boundary_from_observed_behavior():
    assert in_window(20, 10, 20) is True
