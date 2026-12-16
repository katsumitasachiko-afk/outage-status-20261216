#!/usr/bin/env python3
"""outage-status-20261216 -- u-tidy-panda-57-1115 "The 3 A.M. Outage Status Page: One Calm Line".

Writes ONE one-line status update to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, Python 3 stdlib only, ASCII only, single trailing LF.
"""
import os

ENTRY = (
    "3:04 AM status page: checkout down. "
    "1,284 carts in read-only, backlog drains 40/min. "
    "Next update 3:20. We woke the DB owner, not you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = ENTRY + "\n"
    assert ENTRY.isascii(), "entry must be ASCII only"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 105 <= len(payload) <= 137, "checklist band 105-137 chars incl LF"
    assert len(payload) <= 140, "gate: 1-140 characters"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    print("%d chars incl LF | %d words | %s" % (len(payload), len(ENTRY.split()), path))


if __name__ == "__main__":
    main()
