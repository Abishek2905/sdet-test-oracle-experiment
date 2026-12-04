"""Generate one behavior-derived regression assertion from the buggy version.

IMPORTANT: This is a deterministic snapshot generator, NOT an LLM call.
It illustrates the same test-oracle failure mode discussed in the paper,
but does NOT replicate or validate the paper's LLM-generation rates.
"""
from pathlib import Path
from range_filter_buggy import in_window

observed = in_window(20, 10, 20)
assert type(observed) is bool
out = Path(__file__).with_name("test_generated_behavior.py")
out.write_text(
    "from sut import in_window\n\n"
    "def test_upper_boundary_from_observed_behavior():\n"
    f"    assert in_window(20, 10, 20) is {observed}\n",
    encoding="utf-8",
)
print(f"Generated {out.name} from the faulty implementation; expected={observed}")
