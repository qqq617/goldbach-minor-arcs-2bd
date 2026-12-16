#!/usr/bin/env python3
"""Exact signed shared-small overlap checks; complex inputs have integer coordinates."""
from fractions import Fraction as F
from itertools import product


def theta_direct(ts):
    terms=[(frozenset((p,q)),ts[p]*ts[q].conjugate())
           for p,q in product(range(len(ts)),repeat=2) if p!=q]
    return sum(b*c.conjugate() for a,b in terms for d,c in terms if a&d).real


def theta_matrix(ts):
    vs=[(int(t.real),int(t.imag)) for t in ts]
    V=[sum(a[i] for a in vs) for i in (0,1)]
    M=[[sum(a[i]*a[j] for a in vs) for j in (0,1)] for i in (0,1)]
    rows=[sum(x*x for x in a) for a in vs]
    v3=[sum(w*a[i] for w,a in zip(rows,vs)) for i in (0,1)]
    vv=sum(V[i]*V[j]*M[i][j] for i,j in product((0,1),repeat=2))
    tr=sum(M[i][j]*M[j][i] for i,j in product((0,1),repeat=2))
    cross=sum(V[i]*v3[i] for i in (0,1))
    return 4*vv-8*cross+6*sum(w*w for w in rows)-2*tr


def check_theta():
    n=0
    coeff=(0,1,-1,1j,1+2j,-2+1j)
    for ts in product(coeff,repeat=4):
        assert theta_direct(ts)==theta_matrix(ts), ts
        n+=1
    return n


def check_strong():
    coef=F(4,64)+F(8,512)+F(6,4096)
    ratio=coef/F(31,32)**2
    assert coef==F(326,4096)
    assert ratio==F(163,1922)<F(1,10), ratio
    assert 1-F(1,4)-F(1,10)==F(13,20)
    return str(coef),str(ratio),str(F(13,20))


def check_power_budgets():
    medium=F(-56741,2*10**6)+F(27,1000)
    lowrank=F(3989-4100,10**6)
    assert medium==F(-2741,2*10**6)
    assert lowrank==F(-111,10**6)
    return str(medium),str(lowrank)


if __name__=="__main__":
    print("exact theta expansions:",check_theta())
    print("strong coherence fractions:",check_strong())
    print("moderate and low-rank exponents:",check_power_budgets())

