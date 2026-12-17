"""Finite small combined Farey discrepancy audit."""
from fractions import Fraction as Q
from itertools import product

tests=nonzeros=zeroes=0
for u,r,rp in product([7,11],[13,17,19],[13,17,19]):
    hits={}
    for nu,nup,j in product(range(1,r),range(1,rp),range(-u-1,u+2)):
        D=j*r*rp-u*(nu*rp-nup*r)
        assert Q(D,u*r*rp)==Q(j,u)-Q(nu,r)+Q(nup,rp)
        tests+=1
        if not D:
            assert r==rp and nu==nup and j==0
            zeroes+=1
        if 0<abs(D)<min(u,r,rp):
            assert j%u and r!=rp
            assert nu==(-D*pow(u*rp,-1,r))%r
            assert nup==(D*pow(u*r,-1,rp))%rp
            assert (u*nu+D*pow(rp,-1,r))%r==0
            assert (u*nup-D*pow(r,-1,rp))%rp==0
            assert D not in hits
            hits[D]=(nu,nup,j)
            nonzeros+=1

rows=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    rows.append(f+2*h+Q('.1119')-z/2-s)
assert max(rows)==Q('-.000105')
print(f'{tests} exact smooth arguments, {nonzeros} unit distinct small-lift locks, {zeroes} true zero classes')
print('worst exponent:',max(rows))
