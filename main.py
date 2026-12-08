#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Baseline checked 2026-12-08: total dollar stablecoin supply $278.55B
(DefiLlama, 7 Dec 2026) against a $312.15B peak on 18 May 2026; the
entry rounds that peak to $312 billion as its checkable 2027 target.
"""
import os
import stat

ENTRY = (
    "In 2027, stablecoin supply will rebound past its $312 billion May 2026 peak "
    "not from traders but from AI agents paying per API call in USDC, pushing "
    "daily agent payments above $100 million."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"gate: length {len(ENTRY)}"
    assert ENTRY.strip(), "gate: blank"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
