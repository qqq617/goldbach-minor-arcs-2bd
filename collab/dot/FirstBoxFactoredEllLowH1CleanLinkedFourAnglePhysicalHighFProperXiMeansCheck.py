from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
cnt=Counter()
ps=(11,13,17);P=prod(ps);q=19
for act in ((0,),(1,),(2,),(0,1),(0,2),(1,2)):
    m=prod(ps[i] for i in act)
    for f,a,e,x,y,D in product((2,3,4,5,7,8),(1,2,3,4),(1,*ps),
                         (-23,-13,-11,-1,0,1,11,13,23),(-11,-2,-1,0,1,2,11),(-3,-1,1,2)):
        if f%a:continue
        c=f//a
        lhs=(q*(a*e)*y-f*x*D)%m==0
        if m%e==0 and e>1:
            rhs=x%e==0 and (q*y-c*(x//e)*D)%(m//e)==0
        else:
            rhs=(q*e*y-c*x*D)%m==0
        assert lhs==rhs
        cnt['exact_e_active_and_inactive_aps']+=1
    for d,v,k,ce,h in product((5,7,8,9),(1,-1,2,-2),range(-6,7),
                         (1,2,3,4,5),(-7,-2,-1,1,2,7)):
        if gcd(d,q*P)>1:continue
        Z,A=1,1
        a_d=(A*v*pow(Z*q*P,-1,d))%d
        ell=d*k-m*a_d
        assert (Z*q*(P//m)*ell+A*v)%d==0
        for i in act:
            p=ps[i]
            D=2+i
            assert ((q*ce*k-h*D)%p==0)==((q*ce*ell-d*h*D)%p==0)
        cnt['signed_left_lifts']+=1

# Check exact finite additive Haar in one or two true coordinates without
# dropping any nonunit xi from a proper full-cycle projection.
for r in product((1,2,3),repeat=3):
    for i,j in ((0,1),(0,2),(1,2)):
        a=0;b=0
        for x in range(P):
            I=[int(x%p==y) for p,y in zip(ps,r)]
            a+=I[i]*I[j]
            b+=(F(I[i])-F(1,ps[i]))*(F(I[j])-F(1,ps[j]))
        assert F(a,P)==F(1,ps[i]*ps[j]) and b==0
        cnt['conditional_haar_aliases']+=1

# Whole recovered branches compared before taking the original square root:
# estimate the q restoration and the larger of the proper-mean raw powers
# with deliberately loose valid high-f corners.
s0,s1,z,beta,h0,Jlow,Jhigh,Xlo,Ehi,F0=map(F,('.299890','.300185','.290050',
 '.289900','0','.018990','.027835','.450925','.599280','.134000'))
N4=s1+s1/4-beta
assert N4+(Ehi-F0-s0-Xlo)/2 < F('-.0054')
assert N4+(-s0-Jlow)/2 < F('-.0054')
assert Ehi-2*s0<0  # actual e=1/no-p h apertures below 1, also E<c q p
print(dict(cnt))
