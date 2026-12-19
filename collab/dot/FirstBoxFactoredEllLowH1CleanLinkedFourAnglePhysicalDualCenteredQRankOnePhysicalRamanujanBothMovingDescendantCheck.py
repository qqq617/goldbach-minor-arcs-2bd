#!/usr/bin/env python3
"""Exact translated descendant ranks, harmonic f ledger, and corners."""
from fractions import Fraction as F
from itertools import product

def rnk(vs):
    vs=[v for v in vs if v!=(0,0)]
    if not vs:return 0
    u=vs[0]
    return 2 if any(v[0]*u[1]!=v[1]*u[0] for v in vs) else 1

def points(Q,z,a,H,U,hy,uy,r):
    return [(h,u) for h in range(hy-H,hy+H+1) for u in range(uy-U,uy+U+1)
            if (h-z*u)%Q==0 and (u-r)%a==0]

ranks=[0,0,0]; grids=led=0
for Q,z,a,H,U in product((11,17,23),(0,1,3,4),(2,3,5,7),(1,2,4),(1,2,4)):
    homog=points(Q,z,a,2*H,2*U,0,0,0)
    rank=rnk(homog)
    for h0,u0,r in product((-2,-1,0,2),(-3,0,3),range(a)):
        affine=points(Q,z,a,H,U,h0,u0,r)
        if affine:
            h,u=affine[0]
            assert all((v-h,w-u) in homog for v,w in affine)
            assert rnk([(v-h,w-u) for v,w in affine])<=rank
        if rank==0:assert len(affine)<=1
        if rank==1:
            nz=[v for v in homog if v!=(0,0)]
            # Shortest among the genuine doubled effective shape candidates.
            b=min(nz,key=lambda v:max(F(abs(v[0]),H),F(abs(v[1]),U)))
            assert b[1]!=0 and b[1]%a==0 and (b[0]-z*b[1])%Q==0
        ranks[rank]+=1
        grids+=len(affine)

for U,F0,W in product(range(1,45),range(1,13),(15,29,50,101)):
    for a in range(1,U+1):
        if U%a:continue
        mass=F(0);harm=F(0)
        for f in range(F0,2*F0):
            if f%a:continue
            ell=f//a
            count=2*W//f-(W-1)//f
            assert F(a,f)==F(1,ell)
            mass+=f*count*F(a,f)
            harm+=F(1,ell)
        assert mass<=3*W*harm
        led+=1

for C,s,x,y in (('.5900',0,'-.012098125','-.0127425'),
                  ('.8900',1,'-.012070625','-.0127150')):
    c=F(C);S=F('.299890')
    assert F('.1543425')+(c-(2+s)*S-F('1.311965')/2)/4==F(x)
    assert F('.1208425')+(c+F('.675')-(6+s)*S)/4==F(y)
assert F('.8900')-F('.299890')>(F('.8900')+F('.290050'))/2
assert 5*F('.300185')-3*F('1.311965')/2-3*F('.147155')+F('.0720')==F('-.8364875')
assert F('.300185')-F('1.311965')/2-3*F('.147155')+F('.0720')==F('-.7252625')
print(ranks,grids,led)
