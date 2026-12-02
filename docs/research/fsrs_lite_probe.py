#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FSRS-6 default-parameter probe (throwaway, gitignored under docs/research/).

Formulas transcribed from open-spaced-repetition/awesome-fsrs wiki raw markdown
(The-Algorithm.md): FSRS-6 section (same-day stability, trainable decay) +
FSRS-5 section (initial difficulty, linear damping, mean reversion).
D is clamped to [1, 10] per the wiki's symbol table.
"""
import math

W = [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001,
     1.8722, 0.1666, 0.796, 1.4835, 0.0614, 0.2629, 1.6483, 0.6014,
     1.8729, 0.5425, 0.0912, 0.0658, 0.1542]
DECAY = W[20]
FACTOR = 0.9 ** (-1.0 / DECAY) - 1.0
R_TARGET = 0.9


def clamp_d(x):
    return min(10.0, max(1.0, x))


def retrievability(t, s):
    return (1 + FACTOR * t / s) ** (-DECAY)


def interval(r, s):
    return s / FACTOR * (r ** (-1.0 / DECAY) - 1.0)


def init_s(g):
    return W[g - 1]


def init_d(g):
    return clamp_d(W[4] - math.exp(W[5] * (g - 1)) + 1.0)


def next_d(d, g):
    delta = -W[6] * (g - 3) * (10.0 - d) / 9.0
    d1 = clamp_d(d + delta)
    return clamp_d(W[7] * init_d(4) + (1 - W[7]) * d1)


def recall_s(s, d, r, g):
    hard = W[15] if g == 2 else 1.0
    easy = W[16] if g == 4 else 1.0
    inc = (math.exp(W[8]) * (11 - d) * s ** (-W[9])
           * (math.exp(W[10] * (1 - r)) - 1) * hard * easy)
    return s * (1 + inc)


def forget_s(s, d, r):
    return W[11] * d ** (-W[12]) * ((s + 1) ** W[13] - 1) * math.exp(W[14] * (1 - r))


def run(history):
    s = d = None
    out = []
    for g, t in history:
        if s is None:
            s, d = init_s(g), init_d(g)
        elif t == 0:
            s = s * math.exp(W[17] * (g - 3 + W[18])) * s ** (-W[19])
            d = next_d(d, g)
        else:
            r = retrievability(t, s)
            s = forget_s(s, d, r) if g == 1 else recall_s(s, d, r, g)
            d = next_d(d, g)
        out.append((g, t, round(s, 3), round(d, 3), round(interval(R_TARGET, s), 1)))
    return out


if __name__ == "__main__":
    seqs = {
        "A new good, good after 3d": [(3, 0), (3, 3)],
        "B new good, good after 7d": [(3, 0), (3, 7)],
        "C new good, again after 3d": [(3, 0), (1, 3)],
        "D new easy, easy after 45d": [(4, 0), (4, 45)],
        "E new good x5 on schedule": [(3, 0), (3, 2), (3, 5), (3, 14), (3, 40)],
    }
    for name, h in seqs.items():
        print(name)
        for row in run(h):
            print("   grade=%d elapsed=%d -> S=%s D=%s interval=%sd" % row)

