#!/usr/bin/env python3
"""Finite r-row orthogonality classes and exact low-content corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def units(q):
    return [a for a in range(q) if gcd(a,q)==1]

rps=(11,13,17,19)
spec=(23,29,31,37)
cnt=[0]*11
for c in range(23,41):
    d=6
    rlabels=[(r,a,r*a) for r,a in product(rps,range(-d,d+1))
             if a and gcd(a,c)==1 and gcd(r,c)==1]
    for q in (3,4,5,6,7,8,9,10):
        side={}
        for r,a,x in rlabels:
            for s in rps:
                if s==r or gcd(s,c)>1: continue
                key=(x%c,(r*s)%q)
                assert key[0] and gcd(key[0],c)==1
                side.setdefault(key,[]).append((r,a,x,s))
        for key,records in side.items():
            for (r,a,x,s),(R,A,X,t) in product(records,repeat=2):
                dx=x-X
                dq=r*s-R*t
                assert dx%c==0 and dq%q==0 and gcd(r,c)==gcd(R,c)==1
                cnt[0]+=1
                if dx and dq:
                    assert abs(dx)>=c and abs(dq)>=q
                    cnt[1]+=1
                elif dx:
                    assert r!=R and r==t and R==s
                    cnt[2]+=1
                else:
                    assert x==X
                    if r==R: assert a==A
                    else: assert a%R==0 and A%r==0
                    cnt[3]+=1

        same={}
        for r,a,x in rlabels: same.setdefault((x%c,r*r%q),[]).append((r,a,x))
        for recs in same.values():
            for (r,a,x),(R,A,X) in product(recs,repeat=2):
                dx=x-X
                if dx:
                    assert r!=R and r*r-R*R!=0 and (r*r-R*R)%q==0
                    cnt[4]+=1
                else:
                    cnt[5]+=1

        by_q={}
        for p,pp in product(spec,repeat=2):
            if p==pp or gcd(p*pp,c)>1: continue
            by_q.setdefault(p*pp%q,[]).append((p,pp))
        for pairs in by_q.values():
            for (p,pp),(s,ss) in product(pairs,repeat=2):
                D=p*pp-s*ss
                if D: assert D%q==0
                else: assert {p,pp}=={s,ss}
                cnt[6]+=1

# True t0=c-residue: reciprocal phases are periodic only after
# the real reciprocity factor; the genuine local mean need not be.
for c,p,intx,k in product((47,53,61),spec,range(-20,30),range(-3,4)):
    if gcd(c,p)>1 or gcd(intx,c)>1 or not k: continue
    t0=intx%c
    cinv=pow(c,-1,p)
    pinv=pow(p,-1,c)
    # exp_p(k*x/c) equals exp_c(-k*x/p)*exp(k*x/(pc)).
    assert (k*intx*cinv*c + k*intx*pinv*p - k*intx)%(p*c)==0
    assert k*(intx-t0)*pinv%c==0
    if (p-intx)%p==0:
        assert (intx+p)%p==0 and (intx+c)%p!=0
        cnt[7]+=1
    cnt[8]+=1

# Correct relative y-span inequality after the two exact divisor tags.
for w,j,f,q0,ell,a in product(range(10,15),range(1,6),range(1,4),range(3,7),range(1,5),range(1,7)):
    M=F(w,f*j*q0)
    if ell>M: continue
    L=lcm(a,ell)
    J0=F(3)
    Y=F(w,J0)
    if L*q0>=Y:
        assert F(ell,L)<=F(J0,f*j)
        cnt[9]+=1
    if f*j*q0<=w: cnt[10]+=1

mx={}
for z,s,q,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),('0','.00275'))]):
    B=F('.2899')
    cut=F('.0520')
    E={
      'bare off':q/4+s-3*z/4-3*B/4-cut/2,
      'bare diag':3*q/4+s-F(1,2)-3*B/4-cut/4,
      'spectator mean':3*q/4+5*s/4-z/4-F(1,2)-3*B/4-cut/4,
      'spectator product floor':3*z+2*q-2-g,
      'low conductor forward':(z+s-q)+s-(z-g)-s/4,
    }
    for k,t in E.items(): mx[k]=max(mx.get(k,F(-20)),t)
expected={'bare off':'-.0200775','bare diag':'-.008365',
          'spectator mean':'-.00580625','spectator product floor':'-.004850',
          'low conductor forward':'-.03432625'}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
print("finite checks",cnt)
print("exact corners",{k:float(v) for k,v in mx.items()})
