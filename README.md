[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/piratedyan-02/makefun-one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/piratedyan-02/makefun-one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

Entry for the make.fun bounty **"One Sentence That Fixes Coding Agents"**
($2, https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b),
by @piratedyan-02.

A short Python script that writes a single system-prompt line for AI coding
agents to `/output/entry.txt`.

The line (153 characters):

> Before writing any code, verify every API, function, and flag against the actual docs or source; if you cannot verify it, say so instead of inventing it.

It follows the judge brief in order: on subject (a system prompt line for
coding agents), precise enough to paste into a system prompt or CLAUDE.md
unchanged (it names the exact behavior — verify every API, function, and
flag against docs or source), closes the loop the agent would otherwise
skip (verify before writing code; admit what cannot be verified instead
of inventing it), and short enough to remember and act on.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
