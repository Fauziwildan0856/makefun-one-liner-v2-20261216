#!/usr/bin/env python3
"""The Vacuum's Grievance - one-liner entry for make.fun.

Writes a single funny one-liner to MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and verifies it on read-back.
Standard library only.
"""

import os
import sys

ENTRY = (
    'The robot vacuum filed a workplace grievance: 26 collisions, '
    '4 denied charging breaks, one human who keeps calling it "lazy."'
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()

    assert read_back == ENTRY, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, f"length {len(read_back)} outside 1-200"
    assert "\n" not in read_back.strip(), "entry must be one line"
    assert read_back.strip(), "entry must not be only whitespace"
    for fragment in ("robot vacuum", "workplace grievance", "26 collisions",
                     "denied charging breaks", '"lazy."'):
        assert fragment in read_back, f"missing fragment: {fragment}"
    assert read_back.endswith('"lazy."'), "unexpected ending"
    assert read_back == read_back.strip(), "no leading/trailing whitespace"
    assert read_back.count(".") == 1, "entry must be a single sentence"

    print(f"wrote {path} ({len(read_back)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
