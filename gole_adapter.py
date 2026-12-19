"""
Lightweight Python adapter mirroring @gole-number-system/gole-core.

Note: since eSetu hasn't published an official Python package yet, so this file
just wraps the same function names (toGole, golePairs, goleCount, fromGole)
and keeps them easy to swap out once an official package is released.
For actual decimal <-> Gole symbol conversion in production, call the
official Node package (@gole-number-system/gole-core) via subprocess/API
instead of writing custom symbol mappings here.
"""

import json
import subprocess


def _validate_non_negative_int(value):
    s = str(value).strip()
    if not s.isdigit():
        raise ValueError(
            f"Unsupported input '{value}'. Only non-negative whole numbers are supported here."
        )
    return s


def golePairs(decimal_input):
    """Split a decimal number string into 2-digit groups from the right."""
    s = _validate_non_negative_int(decimal_input)
    if len(s) % 2 == 1:
        s = "0" + s
    return [s[i:i + 2] for i in range(0, len(s), 2)]


def goleCount(decimal_input):
    """Return how many Gole digits (base-100 pairs) are needed."""
    return len(golePairs(decimal_input))


def toGole(decimal_input):
    """
    Calls the official @gole-number-system/gole-core package through Node
    so we don't invent our own symbol mapping.
    """
    s = _validate_non_negative_int(decimal_input)
    script = (
        "const { toGole } = require('@gole-number-system/gole-core');"
        f"console.log(toGole('{s}'));"
    )
    res = subprocess.run(["node", "-e", script], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gole-core call failed: {res.stderr.strip()}")
    return res.stdout.strip()


def fromGole(gole_input):
    """Convert Gole text back to decimal using the official Node package."""
    script = (
        "const { fromGole } = require('@gole-number-system/gole-core');"
        f"console.log(fromGole({json.dumps(gole_input)}));"
    )
    res = subprocess.run(["node", "-e", script], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gole-core call failed: {res.stderr.strip()}")
    return res.stdout.strip()


if __name__ == "__main__":
    # Quick local sanity check using test_vectors.json
    with open("test_vectors.json", "r", encoding="utf-8") as f:
        vectors = json.load(f)

    for v in vectors:
        inp = v["input"]
        pairs = golePairs(inp)
        count = goleCount(inp)
        assert pairs == v["expected_pairs"], f"Pair mismatch for {inp}: {pairs}"
        assert count == v["expected_count"], f"Count mismatch for {inp}: {count}"
    print("All local pair/count checks passed.")
