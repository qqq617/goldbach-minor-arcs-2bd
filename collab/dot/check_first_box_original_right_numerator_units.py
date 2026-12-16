"""Exact comparisons of additive exponents as residues, no floating point."""
from itertools import product

def inv(x,p):
    return pow(x,-1,p)

counts = [0, 0, 0]
for u,r,s,t in product([7,11,13], [19,23,29], [19,23,29,31], [19,23,29,31]):
    if len({u,r,s,t}) != 4:
        continue
    for A,g,l,a,b in product([2,3,5,6], [1,2,3], range(1,u), [-3,-2,-1,1,2,3], [-3,-2,-1,1,2,3]):
        d=u-g*l
        if not 0<d<r:
            continue
        k=a*t-b*s
        if not 0<abs(k)<u*r:
            continue
        c=u*r
        lhs=A*g*k*inv(d*s*t,c)%c
        X=-A*k*inv(l*r*s*t,u)%u
        Y=A*k*inv(l*s*t,r)*(inv(d,r)-inv(u,r))%r
        assert lhs==(r*X+u*Y)%c
        assert not (k%u==0 and k%r==0)
        if k%r==0:
            counts[0]+=1
            assert (X,Y)==(-A*(k//r)*inv(l*s*t,u)%u,0)
        elif k%u==0:
            counts[1]+=1
            assert (X,Y)==(0,A*g*(k//u)*inv(d*s*t,r)%r)
        else:
            counts[2]+=1
            assert X*Y!=0
assert min(counts)>0
# Eight exponent corners, in units 10^-7.
m=[-10**8]*3
for z,sigma,q in product([2899500,2900500],[2998900,3001850],[5624000,5625000]):
    f=z+sigma-q; h=z+sigma+q-10**7
    e=[f+2*h-sigma-z//2,f+2*h+sigma//2-2*z,h-sigma]
    m=[max(x,y) for x,y in zip(m,e)]
assert m==[-1120050,-968025,-1474500],m
print("r-divisible / u-divisible / double-unit:",*counts,"corners",m)
