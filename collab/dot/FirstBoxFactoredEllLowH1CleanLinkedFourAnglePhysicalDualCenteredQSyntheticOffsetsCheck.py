from itertools import product
from math import gcd,prod
from fractions import Fraction as F

counts={"CRT":0,"frequency":0,"readback":0}
for P in ((3,5),(3,5,7),(3,5,7,11),(5,7,13,17)):
    M=prod(P)
    for delta,C,alpha in product((-29,-6,-1,0,1,6,29),(23,31,23*31),(-65,-1,1,65)):
        if gcd(M,C)!=1 or alpha%C==0: continue
        B=(sum((M//p)*pow(M//p,-1,p)*delta for p in P[1:]))%M
        for p in P:
            assert B%p==(0 if p==P[0] else delta%p)
            counts["CRT"]+=1
        for e in range(1,M+1):
            if M%e:continue
            m=M//e
            bar=pow(m,-1,C)
            h=(m*bar-1)//C
            for n0 in (-31,-3,0,3,31):
                x=F(-7,13)
                beta=F(alpha*bar,C)+F(B,m)-x/m
                n=m*n0-alpha*h-B
                assert m*(n0-beta)==n-F(alpha,C)+x
                assert (C*(n+B)-alpha)%m==0
                counts["frequency"]+=1
                for n2 in (n-1,n,n+1):
                    carrier=C*(n2+B)-alpha
                    assert carrier!=0
                    for p in P:
                        if m%p:continue
                        b=0 if p==P[0] else delta
                        assert carrier%p==(C*(n2+b)-alpha)%p
                        counts["readback"]+=1
saving=F(-251,4000)+F(114,1000)/2
assert saving==F(-23,4000) and saving<F(-54,10000)
print(counts,saving)
