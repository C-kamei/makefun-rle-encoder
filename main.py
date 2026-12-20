# Fastest Run-Length Encoder (make.fun bounty
# u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
#
# Reads the single test line from $MAKEFUN_INPUT_DIR/<id>.in (falling
# back to /input) and writes its run-length encoding to
# $MAKEFUN_OUTPUT_DIR/<id>.out (falling back to /output).
# Python 3.13 standard library only; run as `python3 -P -s main.py`.
#
# Method: itertools.groupby (C implementation) finds the runs; the
# length of each group is taken with len(list(g)). Output is built in
# a bytearray from precomputed tables: one combined letter+count
# object per (letter, count 1..9) — the common case in the hidden
# tests — plus single-letter and count tables for longer runs.
# No regex import (importing re alone costs ~35 ms a run).

import os
from itertools import groupby

_in = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

for _name in os.listdir(_in):
    if _name.endswith(".in"):
        _cid = _name[:-3]
        break
else:
    raise SystemExit(0)

with open(os.path.join(_in, _name), "rb") as _f:
    _data = _f.read()
if _data.endswith(b"\n"):
    _data = _data[:-1]
if _data.endswith(b"\r"):
    _data = _data[:-1]

# Combined letter+count table for the common short runs (n = 1..9).
_T = [[bytes([c]) + str(n).encode() for n in range(10)] for c in range(256)]
_C = [b""] + [str(i).encode() for i in range(1, 100)]
_B = [bytes([i]) for i in range(256)]
_out_b = bytearray()
_ext = _out_b.extend
for _k, _g in groupby(_data):
    _n = len(list(_g))
    if _n < 10:
        _ext(_T[_k][_n])
    elif _n < 100:
        _ext(_B[_k])
        _ext(_C[_n])
    else:
        _ext(_B[_k])
        _ext(str(_n).encode())

os.makedirs(_out, exist_ok=True)
with open(os.path.join(_out, _cid + ".out"), "wb") as _f:
    _f.write(_out_b)
