from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(a,m):
    return pow(a,-1,m)

def crt(rows):
    m=1
    for _,q in rows:
        assert gcd(m,q)==1
        m*=q
    return sum(a*(m//q)*inv(m//q,q) for a,q in rows)%m

phase=means=diag=0
left=[29,31,37,41,43]
right=[53,59,61,67,71]
for b,v,u,d,p,r in product([3,5,7],range(1,9),left,left,right,right):
    if gcd(b,v)!=1 or p==r or u%v!=d%v:
        continue
    A=13
    M=v*p*r
    if u==d:
        mv=A*inv(u,M)%M
        qm=A*inv(b*u,M)%M
        assert (b*u*qm-A)%M == 0 and (u*mv-A)%M == 0
        for j in [-3,-1,1,3]:
            assert (b*j*qm-j*mv)%M==0
        diag+=1
        continue
    L=b*u*r
    i=inv(d*p,L)
    g=(u-d)//v
    numerator=A*(1+v*g*p*i)
    assert numerator%u==0
    mv=numerator//u
    assert mv%v==(A*inv(u,v))%v
    assert mv%p==A*inv(u,p)%p
    assert mv%r==A*inv(d,r)%r
    assert mv%b==A*inv(d,b)%b
    M=v*p*r
    n=-mv*inv(M,b)%b
    q=(mv+n*M)//b
    assert (mv+n*M)%b==0 and q%M==mv*inv(b,M)%M
    x=crt([(A*g*inv(d,u*r),u*r),(-A*inv(v,b),b)])
    for k in [-2*b,-b,-1,1,b,2*b]:
        den=b*u*v*p*r
        left_num=k*q*(den//M)
        right_num=A*k+(den//L)*k*x*inv(p,L)
        assert (left_num-right_num)%den==0
        ramanujan_residues=sorted(A*k*inv(v*t*p*r,b)%b for t in range(1,b))
        if k%b:
            assert ramanujan_residues==list(range(1,b))
        else:
            assert ramanujan_residues==[0]*(b-1)
        phase+=1
        if k%b==0:
            j=k//b
            red_num=A*j+(u*v*p*r//(u*r))*A*g*j*inv(d*p,u*r)
            assert (j*mv*u-red_num)%(u*v*p*r)==0
            assert (k*q-j*mv)%M==0
            means+=1

# Actual CRT unit fibers, including composite j_0, and commuting means.
fibers=0
for D,b,J in product([11,13],[3,5,7],[1,2,4,8,9,16,25]):
    if gcd(D*b,J)!=1:
        continue
    n=D*b*J
    xs=[t for t in range(n) if gcd(t,n)==1]
    for h in [1,D,b,D*b]:
        blocks={}
        for t in xs:
            blocks.setdefault(t%(n//h),[]).append(t)
        sz=len([t for t in range(h) if gcd(t,h)==1])
        assert all(len(block)==sz for block in blocks.values())
        for t0,block in blocks.items():
            assert len({t%h for t in block})==sz
        fibers+=1

z0,z1,s0,s1,q0,q1,d0,d1,e0,e1,a0,a1=map(
    Q,[".28995",".29005",".29989",".300185",".5624",".5625",
       ".199815",".20006",".06245",".0625","0",".00262"])
cond,minus,plus,gprime,box=[] ,[] ,[] ,[] ,[]
for z,s,q,d,e,a in product([z0,z1],[s0,s1],[q0,q1],[d0,d1],[e0,e1],[a0,a1]):
    h=z+s+q-1
    f=z+s-q
    bb=e-a
    cond.append(2*(h-f)-d-bb)
    minus.append(-3*bb/4+(2*h-s)/4)
    plus.append((2*(h-bb)-z)/4)
    gprime.append(f+bb)
    box.append((z+s+bb,h+s))
assert max(cond)==Q("-.009645")
assert max(minus)==Q("-.04355125")
# The algebraic H/B cost uses q=pi+eta, which couples this corner.
assert (z1+2*s1+2*Q(".5")+2*a1-2)/4==Q("-.026085")
assert max(gprime)<z0
assert all(level>lo and level<3*s0 for level,lo in box)
assert Q(".05983")-s1-q1+1==Q(".197145")
assert 2*s0-z1-e1==Q(".247230")
assert s1-z0-Q(".05983")==Q("-.049595")
print(f"{phase} exact enlarged CRT phases, {means} reduced digit phases, "
      f"{diag} true diagonal classes, {fibers} complete marked CRT fiber families, "
      "and five exact corner conditions passed")
