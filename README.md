# Hairline

> Hairline: Deliver sugar by train through cracks in a teacup; chip shortcuts, then seal the tracks before the tea is poured.

[![Bounty](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/cryoras/makefun-pitch-game-one-line/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/cryoras/makefun-pitch-game-one-line/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Run with Python 3 (standard library only):

```sh
python3 main.py
```

The default destination is `/output/entry.txt`. For a local destination:

```sh
OUTPUT_PATH=/tmp/entry-a.txt python3 main.py
```

The program creates parent directories, validates the constant pitch, and writes exactly 123 UTF-8 bytes representing 123 characters, with no trailing newline. It uses no network or randomness.

`CANDIDATES.md` contains 24 scored pitches and the selection rationale.

Verification: ran the writer twice to `/tmp/entry-a.txt` and `/tmp/entry-b.txt`, then strengthened blank-text and line-separator validation and reran both. Both files remained byte-identical to their pre-revision content. Length, absence of a trailing newline, invalid inputs, and valid length boundaries passed checks.

Both output files have SHA-256:

```text
5c51cb87a5e274107ec71eba050f1aba99ad502bab44b6e8112633baec96e4e3
```

This directory is prepared for the coordinator; no entry has been submitted by this build.
