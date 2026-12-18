#!/usr/bin/env python3
"""Finite exact checks only; the signed prime saving uses GRH in the text."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

P = Q("0.018")
corners = product(
    map(Q, ("0.14995", "0.15005")),
    map(Q, ("0.25995", "0.26005")),
    map(Q, ("0.199815", "0.20006")),
    map(Q, ("0.5624", "0.5625"))
)
worst = {}
for x, y, d, q in corners:
    f = x+y+d-q
    h = x+y+d+q-1
    v = y-h
    # Raw count /C^2S/G with G=F/P; harmonic saves S^(-1/2).
    raw = (P+h+y) + 2*(h-y) + (2*(x+y+d)-P-h+f-P) \
          + 2*(P+v) + f-P - 2*(x+y+d)-y
    assert raw == 2*f
    vals = dict(raw=raw, harmonic=raw-y/2, both_zero=raw-2*(P+v),
                one_zero=raw-(P+v), matched_slope=raw-3*P-v)
    for k, t in vals.items():
        worst[k] = max(t, worst.get(k, t))
assert worst == dict(raw=Q(".095520"), harmonic=Q("-.034505"),
                     both_zero=Q("-.115460"), one_zero=Q("-.009970"),
                     matched_slope=Q("-.045970"))
assert (Q(".011125") + Q("-.035765"))/2 == Q("-.012320")

# Four grouping signs: test the full mask and each polarized gate correction.
amps, marks = (3, 5, 7), (11, 13, 19)
checks = 0
for g, v, px in product((1, 2, 17), (29, 31, 37, 41, 43), (53, 59)):
    assert all(gcd(a,g*v*px) == 1 for a in amps)
    arrays = {name: {} for name in ("G", "P", "C")}
    def test_weight(a, s):
        # Unequal two-copy weights, arbitrary admitted array for finite IE only.
        return (Q((a*s+g)%11-5), Q((a+2*s+v)%13-6))
    for a,s in product(amps, marks):
        base = Q((v-px*s)%g == 0)
        full = base * ((v-px*s)%(g*a) == 0)
        pri = base / (a-1)
        for name, factor in (("G", full), ("P", pri), ("C", full-pri)):
            w1,w2 = test_weight(a,s)
            arrays[name][a,s] = (factor*w1, factor*w2)
    sums = {k: Q(0) for k in ("G","C")}
    for (a,s),(b,t) in product(product(amps,marks), repeat=2):
        ae, se = (a == b), (s == t)
        mask = 1-int(ae)-int(se)+int(ae and se)
        assert mask == int(a != b and s != t)
        vals = {k: (D[a,s][0],D[b,t][1]) for k,D in arrays.items()}
        G1,G2 = vals["G"]
        P1,P2 = vals["P"]
        C1,C2 = vals["C"]
        assert G1*G2-C1*C2 == P1*G2+G1*P2-P1*P2
        for k,(w1,w2) in vals.items():
            if k != "P":
                sums[k] += mask*w1*w2
        checks += 1

# The unit-only mean modulo a, within each actual base g-class.
local = 0
for a,g in product(amps, (1,2,17)):
    for r in range(g):
        if gcd(r,g) != 1:
            continue
        U = [s for s in range(a*g) if s % g == r and gcd(s,a) == 1]
        assert len(U) == a-1
        for u in range(1,a):
            assert sum(Q(s%a == u)-Q(1,a-1) for s in U) == 0
            local += 1

print("exact corner maxima:", {k:f"{float(v):+.6f}" for k,v in worst.items()})
print("positive norm cross: -0.012320")
print(f"checks passed: {checks} group-mask records and {local} conditional centers")
