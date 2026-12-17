#!/usr/bin/env python3
"""Exact sign, combined-residue Laurent, and threshold checks for #478."""
from fractions import Fraction as Q
from itertools import product

sc=0
for ep,Fp,Fm,J,K,A,B in product([-1,1],range(-2,3),range(-2,3),range(-2,3),
                                  range(-2,3),range(-2,3),range(-2,3)):
    for k in (-1,1):
        p=Fp*(J if k==1 else ep*K)
        m=Fm*(ep*K if k==1 else J)
        F0=Q(p+ep*m,2)
        F1=Q(p-ep*m,2)
        assert p*A+m*B==F0*(A+ep*B)+F1*(A-ep*B)
        sc+=1

lc=0
for a,b,L,ge in product(range(-5,6),repeat=4):
    # D(τ)=a+b τ; exp(−τ log v)=1−L τ;
    # Γ(±τ)=±τ^{-1}−ge+O(τ).
    def part(s):
        C={0:a,1:s*(b-a*L)}
        G={-1:s,0:-ge}
        return {k:sum(x*y for i,x in C.items() for j,y in G.items() if i+j==k)
                for k in (-1,0)}
    R,S=part(1),part(-1)
    assert R[-1]+S[-1]==0
    assert R[0]+S[0]==2*(b-a*(L+ge))
    lc+=1

B=(146161,147033,147325,499179,60769,147650);D=10**6;t=Q(7,64); y=Q(95000,D)
M={}
def keep(k,E):M[k]=max(M.get(k,Q(-2)),E)
for signs in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+z,D) for x,z in zip(B,signs)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1;r=2*s-h
    for G in (Q(0),f):
        E=h+2*s-n+t/2+G/2+t*(f-G)+(Q(3,2)-t)*(y-r)
        keep('Odd/shifted even',E)
        keep('Small Y/T exponent',y-r)
        keep('Alpha secondary relative exponent',G/2-(1-2*t)*s)
        keep('All-a converges',-2+t)
assert M['Odd/shifted even']*128*D==-104086
assert M['Alpha secondary relative exponent']<Q(-1,10)
assert M['Small Y/T exponent']==Q(-52153,D)
print('exact:',sc,'same/opposite sign channels;',lc,'coalescing Laurent residues; 64 corners')
for k,v in M.items():print(k,v,float(v))
