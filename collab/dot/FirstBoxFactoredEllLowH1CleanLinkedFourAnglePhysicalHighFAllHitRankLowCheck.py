from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,lcm,prod,cos,sin,tau
cnt=Counter()
def phi(m):return sum(gcd(a,m)==1 for a in range(m))
def ram(m,x):
    return sum(complex(cos(tau*a*x/m),sin(tau*a*x/m)) for a in range(m) if gcd(a,m)==1)
for D,R in product(range(2,60),range(-11,12)):
    h=gcd(D,R);D1=D//h
    for x in (-17,-3,-1,0,1,2,15):
        lhs=sum(complex(cos(tau*R*x*pow(a,-1,D)/D),sin(tau*R*x*pow(a,-1,D)/D))
                for a in range(1,D) if gcd(a,D)==1)
        assert abs(lhs-F(phi(D),phi(D1))*ram(D1,x))<1e-8
        cnt['exact_M_principal_alias']+=1
for D,K in product(range(2,180),range(1,30)):
    a=[a for a in range(1,D+1) if D%a==0]
    d=sum(gcd(k,D)**.5 for k in range(1,K+1))
    assert d<=K*sum(1/x**.5 for x in a)+1e-9
    cnt['nonzero_gcd_floors']+=1

# Append the actual reduced denominator of fR/D, not a fresh independent label.
vals=[(t,n,F(n,t)) for t,n in product(range(3,12),(-3,-2,-1,1,2,3))]
for j in range(4000):
    A=[vals[((i+1)*j*13+i*i*7+17*i+23)%len(vals)] for i in range(8)]
    f=(4,6,11,14,18,25)[j%6]
    b=sum(((-1)**i*x for i,(t,n,x) in enumerate(A)), F(0))
    if not b:continue
    d=(b/f).denominator
    r=[t//gcd(t,abs(n)) for t,n,x in A]+[b.denominator]
    M=lcm(*r)
    assert r[-1]<=d and M*M<=prod(r)
    cnt['ninth_denominator_lcm']+=1

# True rank-two rows and orientation of all Plücker congruences.
for ps in ((5,7,11),(7,11,13)):
    P=prod(ps);cap=min(ps)//2
    for k in range(1,P):
        if gcd(k,P)>1:continue
        rows=[]
        for n in range(-120,121):
            if gcd(n,P)!=1:continue
            z=[n*pow(k,-1,p)%p for p in ps]
            z=[r if r<=p//2 else r-p for r,p in zip(z,ps)]
            if max(map(abs,z))<=cap:rows.append((n,*z))
        for u,v in combinations(rows,2):
            w={(i,j):u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(4),2)}
            if gcd(*w.values())!=1:continue
            B=(w[2,3],-w[1,3],w[1,2])
            assert all(w[0,i+1]%ps[i]==0 for i in range(3))
            C=tuple(w[0,i+1]//ps[i] for i in range(3))
            assert sum(p*b*c for p,b,c in zip(ps,B,C))==0
            for i,p in enumerate(ps,1):
                for j in range(1,4):
                    z=0 if i==j else w[i,j] if i<j else -w[j,i]
                    assert (w[0,j]-k*z)%p==0
            if max(map(abs,B+C))<min(ps):
                assert all(b*c for b,c in zip(B,C))
                cnt['short_nonzero_Plucker_products']+=1
            cnt['actual_primitive_wedges']+=1

d,s,z,zm,q,qhi,b,Y,Y0,Fl,J,H,gam=map(F,('.00417','.300185','.290050','.289950','.562400',
    '.562500','.289900','.1700','.1542','.1340','.027835','.0085','.0550'))
p=(3*s/4-zm/2+qhi/2-b-F(3,2)*gam,
   3*d+Y+gam/2+F('3.5')*s+F('1.5')*z-q-1-b/2,
   3*d+gam/2+H/2+F('.152735')/2-Fl/2-F('.299890')/2+F('2.5')*J,
   F('1.5')*d+Y/2+F('1.5')*s-F('.75')*q-b/2,
   F('1.5')*d-Fl/4+H/4+s/8-b/4+J,
   F('2.25')*d+F('.875')*Y0+F('2.5')*s+F('.375')*z-F('1.25')*q-F('.125')-F('.625')*b,
   F('2.25')*d+H/4+s/8-Fl/4-b/4+F('1.75')*J,
   3*d+F('1.25')*Y+F('3.25')*s+F('.75')*z-2*q-F('.125')-F('.625')*b)
assert p[0]==F('-.01098625') and p[1]==F('-.0116175')
assert p[2]==F('-.02673') and p[3]==F('-.0252175') and p[4]==F('-.032236875')
assert p[5]==F('-.00564875') and p[6]==F('-.008233125') and p[7]==F('-.01283875')
assert all(x<F('-.0054') for x in p)
assert 8*z-F('7.5')*Y0+J-4*F('.299890')==F('-.007825')
print(dict(cnt), [str(x) for x in p])
