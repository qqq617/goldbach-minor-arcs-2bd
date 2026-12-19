from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,lcm,prod
cnt=Counter()
atoms=[(t,n,F(n,t)) for t,n in product(range(3,8),(-2,-1,1,2))]
same=defaultdict(list)
for a,b,c in product(atoms,repeat=3):
    same[a[2]+b[2]+c[2]].append((a,b,c))
for rows in same.values():
    for a,b in product(rows,repeat=2):
        r=[t//gcd(t,abs(n)) for t,n,x in a+b]
        assert lcm(*r)**2<=prod(r)
        cnt['zero_sextuple_lcm']+=1

# Equivalence of ambient plane alignment and the exact local index,
# with nontrivial components and arbitrary unit kappa.
for p in (3,5,7):
    for k in range(1,p):
        for a in product(range(p),repeat=4):
            if not any(a):continue
            plane=[v for v in product(range(p),repeat=4)
                   if sum(x*y for x,y in zip(a,v))%p==0]
            assert len(plane)==p**3
            for i in range(1,4):
                M=sum((v[0]-k*v[i])%p==0 for v in plane)
                aligned=a[0]!=0 and (a[i]+k*a[0])%p==0 and all(a[j]==0 for j in range(1,4) if j!=i)
                assert M==(p**3 if aligned else p**2)
                cnt['plane_local_indices']+=1

ps=(11,13,17);P=prod(ps)
for f,us,q,k in product((4,6,8,9,10,14,15,18,21),
       ((-3,2,-1),(1,-2,3),(-2,-1,-3),(1,1,1),(2,1,-4)),
       (19,23,29,31,37,41),range(-12,13)):
    if gcd(f,P*q)!=1:continue
    R=sum((P//p)*u for p,u in zip(ps,us))
    assert gcd(R,P)==1
    h=gcd(R,f)
    ok=(k*P-q*R)%f==0
    frm=h and k%h==0 and (q*(R//h)-(k//h)*P)%(f//h)==0
    assert ok==frm
    assert k*P-q*R!=0
    if ok:
        binary=(k*P-q*R)//f
        for xi in (-3,-2,-1,1,2,3):
            if xi%q and binary%xi==0:
                a0=binary//xi
                assert f*xi*a0==k*P-q*R
                if not k: assert a0%q==0 and -R==f*xi*(a0//q)
                cnt['actual_carrier_factorizations']+=1
    cnt['composite_q_progressions']+=1

for m in (11*13,11*17,13*17,P):
    for V in (4,12,26,70):
        D=defaultdict(list)
        for q,xi in product((19,23,29,31,37,41),range(-V,V+1)):
            if xi and gcd(xi,q*P)==1:
                D[q*pow(xi,-1,m)%m].append((q,xi))
        for arr in D.values():
            assert len(arr)<=1+F(7*42*V,m)
            if m>2*41*V:assert len(arr)==1
            for (q,x),(r,y) in combinations(arr,2):
                assert q*y-r*x and (q*y-r*x)%m==0
                cnt['primitive_qxi_minors']+=1

d,s,z,zz,q,b,Y,Fl,J=map(F,('.00417','.300185','.290050','.289950','.562400',
                          '.289900','.1700','.1340','.027835'))
p=(2*d+Y+F('1.95')*s-F('.3')*zz-F('.7')*q-b,
   2*d+F('1.5')*J-b/2,
   4*d/3+Y/2+F(83,60)*s-F(11,30)*zz-F('.3')*q-F(5,6)*b,
   4*d/3-Fl/6+s/4-b/2+F(5,6)*J,
   d+Y/2+F(39,40)*s-F('.4')*zz-F('.1')*q-F('.75')*b,
   d+s/4+J/2-b/2,
   F(9,4)*d+Y+F(41,16)*s+z/4-F('1.375')*q-F('.875')*b,
   F(9,4)*d-Fl/8+s/4-b/2+F(7,4)*J)
assert p[0]==F('-.00686425') and p[6]==F('-.0058434375')
assert all(x<F('-.0054') for x in p)
assert 6*z-5*Fl==F('1.0703')
print(dict(cnt), [str(x) for x in p])
