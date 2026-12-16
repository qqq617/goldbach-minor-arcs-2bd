"""Exact shared small-prime grid reindexing and AP frequency strip checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

count=active=small=0
for u,U,P,x,v in product((19,23),(11,13),(3,5),(1,5,7),(11,13,17)):
    r=U*P
    m=(-x*pow(u,-1,P))%P
    n0=(x+u*m)//P
    assert n0%u and n0%u==x*pow(P,-1,u)%u
    for z in range(r):
        for k in range(-4,5):
            M=z+r*k
            if (x+u*M)%P:
                assert z%P!=m
                continue
            assert z%P==m
            n=(M-m)//P
            assert n%U==(z-m)//P
            assert (x+u*M)//P==n0+u*n and n0+u*n
            assert ((x+u*M)%(v*P)==0)==((n0+u*n)%v==0)
            assert F(M+F(x,u),r*v*P)==F(n+F(m+F(x,u),P),r*v)
            active+=1
        count+=1
    for b in range(1,r):
        is_nonzero_grid_mean=(b%U==0)
        assert is_nonzero_grid_mean==(r//gcd(r,b)==P)
        if is_nonzero_grid_mean:
            a=b//U
            for p in (7,):
                for j in range(-3,4):
                    assert abs(F(j,v*p)-F(a,P))>=F(1,v*p*P)
                    small+=1
print("shared p-grid positions",count,"peak chart",active,"good-s frequency gaps",small)

budget=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in [
    (".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
    (".211499",".215501"),("0",".001965")]]):
    rho=eta-j; sig=pi+eta-d-j; h=y+sig+pi+eta-1; v=pi-d
    budget.append((2*sig-h-2*v,sig+v-h-2*v,h-v,rho-h))
mans=[max(r[i] for r in budget) for i in range(4)]
print("full cap/V², p-grid cap/V², H/V, R/H",mans,[float(a) for a in mans])
assert mans==list(map(F,("-.048124","-.109773","-.110594","-.109773")))

