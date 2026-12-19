from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
cnt=Counter()
atoms=[(t,n,F(n,t)) for t in range(4,11) for n in (-3,-2,-1,1,2,3)]
by_sum=defaultdict(list)
for t,n,x in atoms:
    for u,h,y in atoms:
        by_sum[x+y].append((t,n,u,h))
def valuation(r,p):
    k=0
    while r%p==0:r//=p;k+=1
    return k
for z,pairs in by_sum.items():
    for a,b in product(pairs,repeat=2):
        t,n,u,h=a; v,j,w,k=b
        r=[t//gcd(t,abs(n)),u//gcd(u,abs(h)),v//gcd(v,abs(j)),w//gcd(w,abs(k))]
        M=lcm(*r)
        assert M*M<=r[0]*r[1]*r[2]*r[3]
        assert lcm(r[0],r[1])*gcd(r[2],r[3])%M==0
        assert lcm(r[2],r[3])*gcd(r[0],r[1])%M==0
        for pr in (2,3,5,7):
            vm=[valuation(y,pr) for y in r]
            assert vm.count(max(vm))>=2
        if z:
            g1,g2=gcd(t,u),gcd(v,w)
            a1,a2=t//g1,u//g1;b1,b2=v//g2,w//g2
            s1,s2=n*a2+h*a1,j*b2+k*b1
            assert s1*s2
            assert F(g1,g2)==F(s1*b1*b2,s2*a1*a2)
        cnt['rational_zero_records']+=1

# Exact complete-unit kernel projection has equal fibers to reduced units.
for D in range(2,120):
    for R in range(1,D):
        D1=D//gcd(D,R)
        refs=Counter()
        for e in range(D):
            if gcd(e,D)==1:
                refs[(R//gcd(D,R))*pow(e,-1,D1)%D1]+=1
        assert list(sorted(refs))==[x for x in range(D1) if gcd(x,D1)==1]
        assert len(set(refs.values()))==1
        cnt['unit_quotient_projections']+=1

# The actual repeated-angle lattice, not a product of independent prime samples.
for m,p,N,L in ((11*13,17,36,5),(7*11,13,28,4),(5*7,11,20,3)):
    P=m*p
    for c in range(P):
        if gcd(c,P)>1:continue
        pts=[(n,u,v) for n,u,v in product(range(-N,N+1),range(-L,L+1),range(-L,L+1))
             if n and u and v and gcd(n,P)==1 and (n-c*u)%m==0 and (n-c*v)%p==0]
        for a,b in combinations(pts,2):
            det=a[0]*b[1]-a[1]*b[0]
            assert det%m==0
            if det:
                cnt['repeated_pair_minor']+=1
        for a,b,d in combinations(pts,3):
            det=(a[0]*(b[1]*d[2]-b[2]*d[1])
                 -a[1]*(b[0]*d[2]-b[2]*d[0])+a[2]*(b[0]*d[1]-b[1]*d[0]))
            assert det%P==0
            cnt['three_dimensional_index']+=1
        cnt['tested_ratio_classes']+=1

sigma,zmax,zmin,qlow,qhigh,beta,jfull,kmax,hmax,Lmin,Flo,Y,delta,gamma=map(F,
 ('.300185','.290050','.289950','.562400','.562500','.289900','.027835',
  '.152735','.0085','.147450','.134000','.170000','.00417','.0050'))
baseline=(sigma-zmin+qhigh)/2-beta
assert baseline==F('-.0035325')
assert baseline-delta/2==F('-.0056175')
hi1=2*delta+gamma/2+Y/2+F('2.2')*sigma+F('.7')*zmax+F('.3')*qhigh-1-beta/2
hi2=2*delta+Y+F('2.2')*sigma+F('.2')*zmax-F('.2')*qlow-F('.5')-beta
hi3=2*delta+gamma/2+hmax/2+kmax/2-Flo/2-F('.299890')/2+F('1.5')*jfull
hi4=2*delta+F('1.5')*jfull-beta/2
assert (hi1,hi2,hi3,hi4)==tuple(map(F,('-.016918','-.005623','-.083735','-.0948575')))
assert max(hi1,hi2,hi3,hi4,baseline-delta/2,baseline-gamma)<F('-.0054')
assert F('.289950')-F('.002750')-Y>4*jfull
assert 4*zmax-3*Flo<4*F('.299890')
print(dict(cnt), 'baseline',baseline,'four high monomials',hi1,hi2,hi3,hi4)
