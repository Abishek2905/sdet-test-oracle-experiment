# When a regression test protects the bug — reproducible pytest demonstration

## Purpose

Show a **test-oracle failure mode**: if a test derives its expected result from the currently faulty implementation, it can pass on the buggy version and fail when the implementation is corrected. A test derived from an independent contract exhibits the opposite behavior.

This is a **small, deterministic, deliberately constructed demo**, **not an LLM test-generation study**, and not an attempt to reproduce the paper's experimental statistics. The behavior-derived assertion is generated automatically by `generate_snapshot_test.py`, using the buggy version as the source of truth. The independent contract test was hand-written. These observations establish the mechanism only.

## Independent contract

API request/event filtering uses a half-open interval `[start, end)`:

- An event exactly at `start` is included.
- An event exactly at `end` is excluded.

The faulty implementation uses `start <= timestamp <= end`, accidentally including the upper boundary. The corrected implementation uses `start <= timestamp < end`.

## Run

Python 3 and pytest are required (tested with Python 3.13 and pytest 9.0.2 in this environment).

```bash
python -m pip install pytest
python run_demo.py
```

Expected result:

| Test oracle | Buggy implementation | Fixed implementation |
|---|---|---|
| Generated from observed behavior | PASS | FAIL |
| Independent contract | FAIL | PASS |

For a single test invocation:

```bash
SUT_VARIANT=buggy python -m pytest -q test_generated_behavior.py
SUT_VARIANT=fixed python -m pytest -q test_generated_behavior.py
SUT_VARIANT=buggy python -m pytest -q test_contract.py
SUT_VARIANT=fixed python -m pytest -q test_contract.py
```

`test_generated_behavior.py` is generated from the faulty implementation, and intentionally asserts the wrong expected behavior. The failing pytest runs are the *expected results* for the demo, not accidental script errors.

## Relevance to AI-assisted test generation

An LLM generating assertions from an implementation can fall into the same trap, but this demo alone cannot estimate how often it does. For empirical evidence see:

Mohammadali Charoosaei, Cedric Richter, Mike Papadakis (2026), *On the Risks of using LLM-Generated Tests for Regression Testing*, arXiv:2610.11835 (preprint), https://arxiv.org/abs/2610.11835.

The study used 145 historical pull requests from SciPy, Qiskit, pandas with fault injection. In the evaluated LLM generation setup, 8–17% of generated tests were fault-enforcing and 2.4–4.8% fault-revealing; these are **not universal rates for all LLMs or real-world software**.
