#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
N=10**6
base=(146161,147033,147325,499179,60769,147650)
caps={(0,0):0,(1,0):10000,(0,1):155000}
out={}
theta=F(7,64)
for (i,j),dlo in caps.items():
    rr=[]
    for ds in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(F(x+y,N) for x,y in zip(base,ds))
        h=a+b+c+pi+eta+s-1
        f=a+b+c-pi-eta+s
        vmax=4*s-h+F(3200,N)
        kmax=2*s+f
        kmin=2*s+F(24800,N)
        L=(2+i+j)*s
        Pa=(1+j)*s
        for D in (F(dlo,N),F(228000,N)):
            gain=(max(0,Pa-D)+max(0,D+f-Pa)+max(0,vmax-D-L))/2
            bmax=(1+vmax-kmin)/2
            rr.append((
                -F(1,2)+L-F(28000,2*N)+F(500,N)+gain,
                -F(1,2)+theta+L+F(500,N)-F(540000,N)*(1-2*theta)+max(0,vmax+kmax-2*s-L)/2,
                (vmax+kmax-1)/2,
                vmax-4*s,
                vmax-F(456000,N),
                bmax+2*s-1-D+F(2,10**10),
                2*s-D-kmin
            ))
    out[i,j]=tuple(max(x[y] for x in rr) for y in range(7))
for k in caps:
    print(k, *(str(x) for x in out[k]))
assert [2*N*out[k][0] for k in caps]==[-138312,-3415,-760]
assert [2*N*out[k][1] for k in caps]==[-854746,-707091,-707091]
assert max(out[k][2] for k in caps)<-F(11,100)
assert max(out[k][3] for k in caps)<-F(14,100)
assert max(out[k][4] for k in caps)<-F(10,1000)
assert max(out[k][5] for k in caps)<-F(1418,10000)
assert max(out[k][6] for k in caps)<-F(24,1000)

# Finite width check: a passive true prime can reappear with an e1/e1
# auxiliary B gate, but not in the moving right phase modulus.
from math import prod
r,s,rp,t=5,7,11,13
for (i,j) in caps:
    act=(r,s)+((rp,) if j else ())+((t,) if i else ())
    passive=tuple(p for p in (rp,t) if p not in act)
    for mask in product((0,1),repeat=len(passive)):
        aux=tuple(p for p,ok in zip(passive,mask) if ok)
        level=prod(act+aux)
        pa=r*(rp if j else 1)
        # Auxiliary B flags: right e1, left e1.
        out={p:((2,1) if p in (r,s) else (1,0)) for p in act+aux}
        inp={p:((1,2) if p==r or (j and p==rp) else (1,0)) for p in act+aux}
        def fixes(tab,lift,lower):
            for p,(x,y) in tab.items():
                xx,yy=(x,y+lift*x) if lower else (x+lift*y,y)
                if (x*yy-y*xx)%p:return False
            return True
        assert next(v for v in range(1,level+1) if fixes(out,v,False))==r*s
        assert next(v for v in range(1,level+1) if fixes(inp,v,True))==level
        assert next(v for v in range(1,level+1) if fixes(inp,v,False))==pa
print('passive auxiliary cusp widths verified')
