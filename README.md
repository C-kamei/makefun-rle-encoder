# Fastest Run-Length Encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/C-kamei/makefun-rle-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/C-kamei/makefun-rle-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Encode one line of lowercase letters as run-length pairs
(`aaabbc` → `a3b2c1`) as fast as possible in pure Python, ranked by
CPU time among entries that pass every hidden test. It reads the test
line from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes the
encoding to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

Method: `itertools.groupby` (C implementation) finds the runs; each
run's length is taken with `len(list(g))`. Output is built in a
bytearray from precomputed tables — one combined letter+count object
per (letter, count 1..9), the common case, plus single-letter and
count tables for longer runs. No `re` import (importing `re` alone
costs ~35 ms a run).

Checked against the kit's public examples (ex1-brief, ex2-brief,
ex3-brief — all pass) and two self-generated 10-case sets mirroring
the hidden tests' shapes (single letter, one 900,000-letter run,
alternating letters, cycling alphabet, random lines, digit-boundary
run lengths, long runs among short ones — all pass, worst case
~120 ms CPU locally against a 1.3 s cap). Entry: main.py, Python
3.13 standard library only.

Try make.fun: https://make.fun/r/fk5m5avs
