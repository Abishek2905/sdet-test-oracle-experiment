"""Test-only selector for executing the same test against two implementations."""
import os

variant = os.environ.get("SUT_VARIANT", "buggy")
if variant == "buggy":
    from range_filter_buggy import in_window
elif variant == "fixed":
    from range_filter_fixed import in_window
else:
    raise ValueError(f"Unsupported SUT_VARIANT: {variant}")
