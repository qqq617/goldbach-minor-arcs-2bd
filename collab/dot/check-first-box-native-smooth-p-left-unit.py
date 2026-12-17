#!/usr/bin/env python3
from fractions import Fraction
from math import gcd,lcm

# A finite version of the crucial one-left-prime condition and the
# compatible two-copy unit gate, including artificial composite p.
ds=[31,37,43,47]
count=compat=0
for p in range(53,31**2):
    bad=[d for d in ds if p%d==0]
    assert len(bad)<=1
    count+=bool(bad)
    for d in ds:
        for dp in ds:
            good=p%d!=0 and p%dp!=0
            assert good==(gcd(p,lcm(d,dp))==1)
            flags=int(p%d==0)+int(dp!=d and p%dp==0)
            ie=1-flags+int(dp!=d and p%(d*dp)==0)
            assert ie==int(good)
            compat+=1

sigma,q=Fraction(".300185"),Fraction(".5625")
assert sigma+3*q-2==Fraction("-.012315")
print(f"{count} artificial one-left-prime axes; {compat} exact two-copy unit gates; corner exact")
