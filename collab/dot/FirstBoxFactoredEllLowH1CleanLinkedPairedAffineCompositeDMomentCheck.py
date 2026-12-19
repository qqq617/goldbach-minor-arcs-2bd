#!/usr/bin/env python3
"""Exact induced Gauss decompositions and composite paired corners."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd
def divisors(n):return [i for i in range(1,n+1) if n%i==0]
def mob(n):
    c=0;p=2
    while p*p<=n:
        if n%p==0:
            c+=1;n//=p
            if n%p==0:return 0
        p+=1
    return (-1)**(c+(n>1))
def logs(f):
    if f==1:return {0:0},1
    units=[u for u in range(f) if gcd(u,f)==1];m=len(units)
    for g in units:
        ls=[pow(g,i,f) for i in range(m)]
        if len(set(ls))==m:return {u:i for i,u in enumerate(ls)},m
    raise ValueError(f)
def main():
    hist=nonzero=cancel=0
    for f,scale in product((1,3,4,5,7),(1,2,3,4,6,10,12)):
        d=f*scale
        chars,m=logs(f)
        for n in range(-2*d,2*d+1):
            h=Counter((n*x%d,-chars[x%f]%m) for x in range(d) if gcd(x,d)==1)
            ie=Counter()
            for r in divisors(d):
                mu=mob(r)
                if not mu or gcd(r,f)!=1:continue
                R=d//r;delta=R//f
                cr=chars[r%f]
                for y in range(R):
                    if gcd(y,f)==1:
                        ie[(n*r*y%d,-(chars[y%f]+cr)%m)]+=mu
                for i in chars:
                    s=[n*r*(i+f*k)%d for k in range(delta)]
                    if n%delta==0:
                        assert len(set(s))==1 and s[0]==r*delta*(n//delta)*i%d
                        nonzero+=1
                    else:
                        mult=delta//gcd(delta,n)
                        count=Counter(s)
                        assert len(count)==mult and set(count.values())=={delta//mult}
                        cancel+=1
            assert all(h.get(k,0)==ie.get(k,0) for k in h.keys()|ie.keys())
            hist+=1
    p1=F('-.0265775')+F('.0830')/4
    p2=F('.010285')-F('.0830')/2
    assert p1==F('-.0058275') and p2==F('-.031215')
    print("exact IE histograms, retained progression cases, canceled cosets",hist,nonzero,cancel)
    print("powers",p1,p2)
if __name__=='__main__':main()
