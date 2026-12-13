"""Exact row, lifted residual and subsample tests for 433."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd


def finite():
    rows=nonunit=ramified=missing=samples=freq=0
    for a in (3,5,7,11):
        for l in range(2,18):
            for b in range(1,l):
                if gcd(l,b)>1:
                    continue
                for m in (1,4,6,9):
                    y=(l+2*b+m)%13+1
                    A=l*y+m*b
                    if A%a==0:
                        continue
                    tk={k: Q(((k+2*m)%7-3),5) for k in range(-9,14) if (b+l*k)%a}
                    T=sum(tk.values())
                    C=Q(y-3,11)
                    X=T-C
                    js=[j for j in range(a) if gcd(b+l*j,a*l)==1]
                    h=a-int(l%a!=0)
                    assert len(js)==h
                    table={}
                    D=[]
                    for j in js:
                        U=b+l*j
                        z=(y-m*j)*pow(U,-1,a)%a
                        assert [(m+l*i)*U%(a*l)==A%(a*l) for i in range(a)]==[i==z for i in range(a)]
                        assert z not in table
                        mass=sum(t for k,t in tk.items() if k%a==j)
                        table[z]=mass-C/h
                        D.append(mass-T/h)
                    assert sum(D)==0 and sum(table.values())==X
                    D2=sum(d*d for d in D)
                    assert sum(u*u for u in table.values())==X*X/h+D2
                    assert D2<=sum((sum(t for k,t in tk.items() if k%a==j)-T/a)**2 for j in range(a))
                    for zs in combinations(range(a),2):
                        ok=[z for z in zs if z in table]
                        assert len(ok)>=1
                        H=sum((table[z]-X/h)**2 for z in ok)
                        val=sum(table[z]**2 for z in ok)
                        base=len(ok)*(X/h)**2
                        assert H<=D2 and val<=2*base+2*H and base<=2*val+2*H
                        samples+=1
                    rows+=1
                    nonunit+=int(gcd(l,A)>1)
                    ramified+=int(l%a==0)
                    missing+=int(len(table)<a)
        for j in range(-55,56):
            for t in range(1,a):
                res=[-j*t*z%a for z in range(a)]
                assert sorted(res)==(list(range(a)) if j%a else [0]*a)
                freq+=1
    print('rows',rows,'nonunits',nonunit,'a|l',ramified,'holes',missing)
    print('subsamples',samples,'frequency projections',freq)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(433,'TranslationCycle')
