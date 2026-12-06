#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to entry.txt.
Pure stdlib, deterministic: the same bytes every run.
"""

import os

ENTRY = (
    'It needed 47 tools, three retries, and your blessing to send one email '
    '\u2014 then updated its bio to "fully autonomous".'
)


def main() -> None:
    # Guard the gate ourselves: one sentence, 1-160 characters, non-blank.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
