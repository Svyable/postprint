"""Reweight the v0.6 certificate with exact integer arithmetic (NumPy).
Run with Python 3, NumPy, and the unchanged ../v0.6/growth_certificate.py.
The final verifier is separate pure-Python integer arithmetic.
"""
from pathlib import Path
import base64
import hashlib
import importlib.util
import json
import struct
import sys
import zlib
import numpy as np

A, B, D, STEPS = 863, 1000, 10**9, 80
ORIGINAL_SHA256 = '5b19dab28b72b95175df1279af358456bb35b4fe13d2652ef0945d5898f8519d'


def load(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == ORIGINAL_SHA256
    spec = importlib.util.spec_from_file_location('original_certificate', path)
    original = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(original)
    assert (original.M, original.J) == (177147, 36)
    weights = struct.unpack('<118098I', zlib.decompress(base64.b85decode(original.PACKED)))
    return 3*original.M, original.J, weights*3


def coefficients(J):
    c = []
    rhs = D**B * 3**A
    for j in range(1, J+1):
        lo, hi = 0, 2*D
        while hi-lo > 1:
            mid = (hi+lo)//2
            if mid**B * 2**(j*A) <= rhs: lo = mid
            else: hi = mid
        assert lo**B * 2**(j*A) <= rhs < (lo+1)**B * 2**(j*A)
        c.append(lo)
    return c


def reweight(M, c, weights):
    states = np.arange(M, dtype=np.int64)
    states = states[states % 3 != 0]
    x = np.concatenate([states+i*M for i in range(3)])
    idx = np.full(M, -1, dtype=np.int64)
    idx[states] = np.arange(len(states))
    branches = []
    v = x.copy()
    for coeff in c:
        v = (2*v) % (3*M)
        rows = np.flatnonzero((v % 3 == 1) & (v % 9 != 1))
        cols = idx[(v[rows]-1)//3]
        assert np.all(cols >= 0)
        branches.append((coeff, rows, cols))
    u = np.array(weights, dtype=np.int64)
    for _ in range(STEPS):
        # Positive terms only. This conservative guard rules out signed overflow.
        assert int(u.max()) * sum(c) < 2**63
        totals = np.zeros(len(x), dtype=np.int64)
        for coeff, rows, cols in branches:
            totals[rows] += coeff*u[cols]
        u = totals.reshape(3, -1).min(axis=0)//D
        assert np.all(u > 0)
    return [int(i) for i in u]


def verify(M, c, weights):
    states = [r for r in range(M) if r % 3]
    assert len(weights) == len(states) and min(weights) > 0
    w = dict(zip(states, weights))
    count = 0
    minimum = None
    for x in range(1, 3*M):
        if x % 3 == 0: continue
        v, total = x, 0
        for coeff in c:
            v = (2*v) % (3*M)
            if v % 3 == 1 and v % 9 != 1:
                total += coeff*w[(v-1)//3]
        margin = total-D*w[x%M]
        assert margin >= 0, (x, margin)
        minimum = margin if minimum is None else min(minimum, margin)
        count += 1
    assert count == 1062882
    return dict(exponent=f'{A}/{B}', scale=D, steps=STEPS, rows=count,
                min_margin=minimum, min_weight=min(weights), max_weight=max(weights),
                weight_sha256=hashlib.sha256(struct.pack('<'+'Q'*len(weights), *weights)).hexdigest())


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'../v0.6/growth_certificate.py'
    M, J, weights = load(path)
    c = coefficients(J)
    print(json.dumps(verify(M, c, reweight(M, c, weights)), indent=2))
