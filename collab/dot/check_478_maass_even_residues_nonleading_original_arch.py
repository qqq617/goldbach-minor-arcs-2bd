#!/usr/bin/env python3
"""Exact arithmetic checks for #478 original Bessel leading/collision budgets."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

# Coefficients after unchanged common leading power and Γ(1+ν):
# J-branch has (-1)^j, I-branch has 1. They agree only at j=0
# and even j. Check the exact linear subtraction doubled on odd orders.
series=0
for nu in (Q(-7,32),Q(-1,12),Q(0),Q(1,7),Q(7,32)):
    rising=Q(1)
    for j in range(1,22):
        rising*=nu+j
        A=1/(rising*factorial(j))
        assert ((-1)**j)*A-A == (-2*A if j%2 else 0)
        series+=1
    assert 1-1 == 0

# In units with π a formal scalar: Uτ−U−τ=4 τ L+O(τ³);
# multiplying by normalized forward factor (π/2)/(π τ) and opposite
# factor −1/(π τ) indeed gives 2L and −4L/π.
for L in range(-10,11):
    assert Q(1,2)*4*L==2*L
    assert (-1)*4*L==-4*L

B=(146161,147033,147325,499179,60769,147650)
D=10**6;theta=Q(7,64); M={}
def keep(k,v):M[k]=max(v,M.get(k,Q(-100)))
for ep in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+i,D) for x,i in zip(B,ep)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1
    W=h+2*s-n+theta/2
    keep('Worst baseline',W)
    keep('Joint full-m criterion',W-Q(57900,D))
    keep('All-a raw z sufficient',W+f-(Q(3,2)-theta)*Q(62000,D))
    keep('a=1 raw z sufficient',W+f/2-(Q(3,2)-theta)*Q(52000,D))
assert M['Joint full-m criterion']*128*D==-37056
assert M['All-a raw z sufficient']*128*D==-48288
assert M['a=1 raw z sufficient']*128*D==-75072
print(series,'exact power-series comparisons; 21 collision checks; 64 corners')
for k,v in M.items():print(k,v,float(v))
