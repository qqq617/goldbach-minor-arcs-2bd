#!/usr/bin/env python3
from math import gcd
from fractions import Fraction as F
n=0
for f in range(1,30):
    for a in range(1,f+1):
        if f%a:continue
        for d in range(f,80,f):
            for Z in [-7,1,5]:
                if gcd(Z,d)>1:continue
                for v in [-7,-2,1,4,9]:
                    for N in [-17,-1,0,1,23]:
                        r=N*v*pow(Z,-1,f//a)%(f//a)
                        for y in [-11,-1,0,1,11]:
                            if (Z*y-N*v)%(d//a)==0:
                                assert (y-r)%(f//a)==0
                                n+=1
assert F('.1700')-F('.289950')==F('-.119950')<-F('.0130')
assert -F(2)+F(1,4)<-1
print(n,'genuine ray reduced-modulus class checks')
