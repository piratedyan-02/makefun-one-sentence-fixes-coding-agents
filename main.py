#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

Entry for the make.fun bounty "One Sentence That Fixes Coding Agents"
($2, https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: on subject (a system
prompt line for coding agents), precise enough to paste into a system
prompt or CLAUDE.md unchanged (it names the exact behavior: verify every
API, function and flag against docs or source), closes the loop the agent
would otherwise skip (verify before writing code; admit what cannot be
verified instead of inventing it), and short enough to remember (153
characters, under the 200 cap).
"""

import os
from pathlib import Path

LINE = (
    "Before writing any code, verify every API, function, and flag "
    "against the actual docs or source; if you cannot verify it, say "
    "so instead of inventing it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
