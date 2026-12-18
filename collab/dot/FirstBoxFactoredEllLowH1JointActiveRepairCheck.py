#!/usr/bin/env python3
"""Exact residue, role-color and corner checks for the repaired h1 argument."""
from fractions import Fraction as F
from itertools import product
from math import gcd

R=(3,5,7)
Z=(11,13,17)
P=(19,23,29)
T=(31,37,41)

def check_colors(pool):
    pairs=tuple(product(pool,repeat=2))
    totals=dict.fromkeys(pairs,0)
    for bits in product((0,1),repeat=len(pool)):
        color=dict(zip(pool,bits))
        for r,s in pairs:
            totals[r,s]+=color[r]==0 and color[s]==1
    assert all(4*n==(1<<len(pool))*(a!=b) for (a,b),n in totals.items())
    return len(pairs)

counts=[check_colors(R+Z),check_colors(P+T)]+[0]*9
for c in (-149,-143,-127,127,131,143,149,157):
    c0=abs(c)
    for q in (4,8,9,10,25,27):
        for spike in (False,True):
            D={}
            for r,s in product(R,Z):
                if gcd(r*s,c*q)!=1: continue
                for p in P if spike else (1,):
                    if gcd(p,c*q)!=1: continue
                    for a1 in range(-(55//p),56//p+1):
                        a0=p*a1
                        if a0==0 or gcd(a0,c)>1: continue
                        x=r*a0
                        D.setdefault((x%c0,r*p*s%q),[]).append((r,p,s,a1,x))
            for (x0,m),rows in D.items():
                for (r,p,s,a,x),(R0,P0,S0,A0,X) in product(rows,repeat=2):
                    dx=x-X
                    dprod=r*p*s-R0*P0*S0
                    assert x0 and gcd(x0,c0)==1 and dx%c0==0 and dprod%q==0
                    counts[2+spike]+=1
                    if dprod==0:
                        assert (r,p,s)==(R0,P0,S0)
                        assert dx==0
                        counts[4+spike]+=1
                    elif dx:
                        assert abs(dx)>=c0 and abs(dprod)>=q
                        counts[6+spike]+=1
                    if spike:
                        assert x%p==0 and (x//r)==p*a
                        assert 55<min(P)*min(T)
for c,p,r,a,k in product((-151,-143,143,151),Z,R,range(-8,9),range(-5,6)):
    x=r*a
    if not k or gcd(x,c)>1 or gcd(c,p)>1: continue
    c0=abs(c)
    sg=1 if c>0 else -1
    cinv=pow(c,-1,p)
    pinv=pow(p,-1,c0)
    # Original active full phase changes under an actual translated lift.
    assert k*x*cinv%p != k*(x+c)*cinv%p
    counts[8]+=1
    # Bare reciprocal residue factor is unchanged, but its real phase is not.
    for X in (x,x+c,x-c):
        assert (k*X*cinv*c0+sg*k*X*pinv*p-sg*k*X)%(p*c0)==0
        assert k*(X-x%abs(c))*pinv%c0==0
        counts[9]+=1
# Exact full finite unit average of any one nonzero digit phase: as
# multiplicities of exponent classes, not floating-point cancellation.
for p,s,k in product(P+T,range(-4,5),range(-5,6)):
    if k==0: continue
    coeff=[0]*p
    for u in range(1,p):
        coeff[k*s*u%p]+=1
    assert coeff==([p-1]+[0]*(p-1) if s==0 else [0]+[1]*(p-1))
    counts[10]+=1
assert all(counts)

mx={}
for z,s,q,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),('0','.00275'))]):
    B=F('.2899')
    cut=F('.0410')
    off=q/4+s-3*z/4-3*B/4
    diag=3*q/4+s-F(1,2)-3*B/4
    harmonic=(z+q-1)/2
    spike=(4*z+3*q-3-g)/4
    E={'bare off':off-cut/2,'bare diag':diag-cut/4,
       'full bare':max(off,diag),
       'harmonic gain':harmonic,'spike gain':spike,
       'spectator product floor':3*z+2*q-2-g,
       'absolute double-spike gate':F('.0054')-B,
       'one-spike aperture':s-F('.2903')}
    for k,t in E.items():
        if k=='one-spike aperture': mx[k]=min(mx.get(k,F(20)),t)
        else: mx[k]=max(mx.get(k,F(-20)),t)
expected={'bare off':'-.0145775','bare diag':'-.005615','full bare':'.0059225',
          'harmonic gain':'-.073725','spike gain':'-.038075',
          'spectator product floor':'-.004850','absolute double-spike gate':'-.2845',
          'one-spike aperture':'.00959'}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
assert max(mx['bare off'],mx['bare diag'])<F('-.0054')
assert mx['full bare']+max(mx['harmonic gain'],mx['spike gain'])<F('-.0054')
print("finite checks",counts)
print("exact corners",{k:float(v) for k,v in mx.items()})
