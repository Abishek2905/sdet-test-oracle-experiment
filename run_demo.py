"""Run both tests against faulty and corrected implementations."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(*args, env=None):
    return subprocess.run([sys.executable, *args], cwd=ROOT, env=env,
                          text=True, capture_output=True, check=False)


out = run("generate_snapshot_test.py")
print(out.stdout.strip())
assert out.returncode == 0, out.stderr

print("\nRESULT MATRIX (P=pass, F=fail):")
print(f"{'Test oracle':<25} {'Buggy':>8} {'Fixed':>8}")
results = {}
for test_file, label in [("test_generated_behavior.py", "Observed behavior"),
                         ("test_contract.py", "Independent contract")]:
    for variant in ("buggy", "fixed"):
        env = {**os.environ, "SUT_VARIANT": variant}
        p = run("-m", "pytest", "-q", "-p", "no:cacheprovider", test_file, env=env)
        assert p.returncode in (0, 1), p.stdout + p.stderr
        results[label, variant] = "PASS" if p.returncode == 0 else "FAIL"
    print(f"{label:<25} {results[label, 'buggy']:>8} {results[label, 'fixed']:>8}")

assert results == {
    ('Observed behavior', 'buggy'): 'PASS',
    ('Observed behavior', 'fixed'): 'FAIL',
    ('Independent contract', 'buggy'): 'FAIL',
    ('Independent contract', 'fixed'): 'PASS',
}, results
print("\nAll four expected outcomes confirmed by pytest.")
