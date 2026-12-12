#!/usr/bin/env python3
# claude 077: cells of the codex 333 residual C4prime already removed by 322 sec 3 (303 (5), l=be).
# Draft count (Monte Carlo over x,y,z,q); the criterion itself is checked cell by cell.
# Usage: python3 -B c077_cp4.py SEED N
# C'_4 of codex 333 sec 6 versus the cell-wise use of 303 (5) with l=be (322 sec 3, specified inner prime).
import random, sys
TH=7/64
def B(q): return .0103+7/16*(q-.5625)
def S303(nu,sig,q):
    f=nu-q; h=nu+q-1
    t=max(0.0,min(2*h/3,(10*sig-27*h+40*max(0.0,sig/4-h))/67))
    return nu+1.5*sig-1+max(0.0,.25+f/4-sig)+t/2
def c303(nu,sig,q):
    f=nu-q; h=nu+q-1
    c=[.219-sig, nu-.58, .0005-f, 2*f+h-sig+.001, S303(nu,sig,q)+.0005, h-sig+.01, TH+f+h/2-sig+.001, 2*h-q+.01, 1.5*nu-1+.01]
    return max(c)
def in333(nu,sig,q): return .5705<=nu<=.5776 and .281<=sig<=nu/2 and .545<=q<=.5625 and 2*nu+3*sig-2<=B(q)
seed=int(sys.argv[1]); N=int(sys.argv[2]); random.seed(seed)
tot=0; c3=0; cov=0; rest=[]
for _ in range(N):
    q=random.uniform(.5284,.5625)
    x=random.uniform(.1336,.14425); y=random.uniform(.281,.2959); z=random.uniform(.281,.2959)
    w=1-x-y-z
    if not (x<=y<=z<=w<.2959 and y+z>.5705 and 2*q+6*x+7/96>=2-.0003): continue
    nu=y+z; sig=y; tot+=1
    if in333(nu,sig,q): c3+=1; continue
    if c303(nu,sig,q)<0: cov+=1; continue
    rest.append((x,y,z,w,q,2*nu+3*sig-2))
print('C4 after 303(2):',tot,' in 333 region (1):',c3,' C4prime:',tot-c3,' of which 303(5) cell-wise covers',cov,round(cov/max(1,tot-c3),4),' left',len(rest))
if rest:
    qs=[r[4] for r in rest]; g=[r[5] for r in rest]
    print(' left: q',round(min(qs),4),round(max(qs),4),' 2nu+3sig-2',round(min(g),4),round(max(g),4),' q<.545:',sum(1 for r in rest if r[4]<.545))
def c333(nu,sig,q,steps=80):
    f=nu-q; h=nu+q-1; r=sig-h
    lo=max(.0002,2*nu+3*sig-2+.0001); hi=f-.001
    best=9
    for t in range(steps+1):
        al=lo+(hi-lo)*t/steps if hi>lo else lo
        c=[nu+1.5*sig-1-al/2+.00005, al+.001-f, .4*sig-r, r-.6*sig, al-.06*sig, 7*al-.4*sig+.039,
           al+2*TH*(h+sig)-h+.016, 3*al+2*TH*sig-(1-2*TH)*r+.017, al+(1+f)/2-2*sig+.035, al-(1-2*TH)*h+.079,
           TH*(al+h)+(1-TH)*((17/4+TH)*al+sig/4-h)+(1-3*TH)*(f-al)+.00046]
        best=min(best,max(c))
    return best
lo=[r for r in rest if r[4]<.545]; hi=[r for r in rest if r[4]>=.545]
e3=sum(1 for r in lo if c333(r[1]+r[2],r[1],r[4])<=1e-12)
print(' left with q<.545:',len(lo),' of which 333 (3)-(4) with q-range extended (074, to be checked):',e3)
print(' left with q>=.545:',len(hi),' 2nu+3sig-2 - B(q) range',round(min(r[5]-B(r[4]) for r in hi),4),round(max(r[5]-B(r[4]) for r in hi),4))
xs=[r[0] for r in rest]; print(' left x range',round(min(xs),4),round(max(xs),4))
