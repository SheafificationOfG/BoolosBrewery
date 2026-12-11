# Hard-mode strategy achieving exact average 4.5 (9/2) with engg_question_limit = 1.
#
# Tracks the set of consistent (role_assignment, philosopher_word) pairs (72 total,
# since swapping Math/Phys yes/no words does not affect legal responses).
# The decision tree is encoded as a pre-order bitstream: 2 bits per internal node for
# which colleague to ask, and 1 bit per active Math/Phys state for which of its 2
# non-philosopher words it should output. Leaves need 0 bits since only one role remains.
from base64 import b85decode
from itertools import permutations
from strats import *

R = (Foo, Bar, Baz)
P = (Alice, Bob, Charlie, Dan)
B = int.from_bytes(b85decode("0eN0Ch48-#r5_M}vh3!jxLCbg<5dGKN;O9#h34*4j3zfLvtb9p$R3Dwai%6}pc^a<6~S~zCnax-ROv|z?wS"))


def build(active):
    global B
    if len({r for r, _ in active}) < 2:
        return active[0][0]
    p = B & 3
    B >>= 2
    nxt = {w: [] for w in R}
    expr = Expr(0)
    for r, k in active:
        f = r[p]
        if f is Phil:
            ws = (k,)
        elif f is Engg:
            ws = R
        else:
            d = [w for w in R if w != k][B & 1]
            B >>= 1
            ws = (d,)
            c = Philosopher(1).equals(k) & Mathematician(f is Math).equals(d)
            for x, y in zip(P, r):
                c &= x.studies(y)
            expr |= c
        for w in ws:
            nxt[w].append((r, k))
    return [P[p](expr), {w: build(nxt[w]) for w in R if nxt[w]}]


T = build([(r, k) for r in permutations((Math, Phys, Phil, Engg)) for k in R])


class Strategy(Hard):
    engg_question_limit = 1

    def solve(self):
        n = T
        while type(n) is list:
            n = n[1][self.get_response(n[0])]
        for x, y in zip(P, n):
            self.guess[x] = y
