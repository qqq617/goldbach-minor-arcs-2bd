#!/usr/bin/env python3
# claude 077 sec 4: the band of C4prime with q>=.545.  Which codex 333 (3)-(4) condition blocks,
# and how much of the band a smaller exponent of a in C_* of 333 (7) would cover.  Draft.
# Usage: python3 -B c077_band.py
import random
TH=7/64; M=1e-4
def B(q): return .0103+7/16*(q-.5625)
names=['spec','f-al','r>=.4s','r<=.6s','al<=.06s','7al','h-cond','3al-r','al+(1+f)/2','al-h','(4)']
def cons(nu,sig,q,al,kap):
    f=nu-q; h=nu+q-1; r=sig-h
    return [nu+1.5*sig-1-al/2, al+.001-f, .4*sig-r, r-.6*sig, al-.06*sig, 7*al-.4*sig,
           al+2*TH*(h+sig)-h, 3*al+2*TH*sig-(1-2*TH)*r, al+(1+f)/2-2*sig, al-(1-2*TH)*h,
           TH*(al+h)+(1-TH)*(kap*al+sig/4-h)+(1-3*TH)*(f-al)]
def best(nu,sig,q,kap,steps=200):
    f=nu-q; lo=max(.0002,2*nu+3*sig-2+2*M); hi=f-.001
    if hi<lo: return None
    for t in range(steps+1):
        al=lo+(hi-lo)*t/steps
        if max(cons(nu,sig,q,al,kap))<-M: return al
    return None
random.seed(3); cells=[]
while len(cells)<3000:
    q=random.uniform(.545,.5625); x=random.uniform(.1336,.14425); y=random.uniform(.281,.2959); z=random.uniform(.281,.2959); w=1-x-y-z
    if not (x<=y<=z<=w<.2959 and y+z>.5705 and 2*q+6*x+7/96>=2-.0003): continue
    nu=y+z; sig=y; g=2*nu+3*sig-2
    if not (B(q)<g and sig<=nu/2): continue
    cells.append((nu,sig,q))
for kap in (17/4+TH, 4.0, 3.5, 3.0, 2.5, 2.0):
    ok=sum(1 for c in cells if best(*c,kap) is not None)
    print('alpha-exponent in C_*',round(kap,3),': band covered',ok,'of',len(cells))
from collections import Counter; bind=Counter()
for nu,sig,q in cells:
    al=2*nu+3*sig-2+2*M; c=cons(nu,sig,q,al,17/4+TH)
    for i,v in enumerate(c):
        if v>-M and i!=0: bind[names[i]]+=1
print('violations at minimal alpha with fixed-margin reading:',dict(bind))
