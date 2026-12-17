"""Exact finite/scale audit for the independent native-J smooth-left ridge."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def root_equal(left,right,p):
    d=[left[j]-right[j] for j in range(p)]
    return len(set(d))==1  # Phi_p=1+X+...+X^(p-1).


local=zero_h=projectors=left_crt=groups=inclusion=0
for p in (3,5,7,11,13,17):
    for a,ap,h in product(range(p),repeat=3):
        if h:
            H=pow(h,-1,p)
            left=Counter((a*pow(x,-1,p)-ap*pow((x-h)%p,-1,p))%p
                         for x in range(1,p) if x!=h)
            right=Counter(((a+ap-ap*z-a*pow(z,-1,p))*H)%p
                          for z in range(1,p))
            right[0]-=1
            assert left==right
            local+=1
        else:
            left=Counter(((a-ap)*pow(x,-1,p))%p for x in range(1,p))
            assert root_equal(left,Counter({0:p*(a==ap)-1}),p)
            zero_h+=1
    for z in range(3):
        b=[F((j+1)**2+z*j) for j in range(p)]
        mean=sum(b)/p
        b=[x-mean for x in b]
        v=[F(0)]+[x+b[0]/(p-1) for x in b[1:]]
        assert sum(v)==0 and v[0]==0
        assert sum((x-y)**2 for x,y in zip(v,b))==F(p,p-1)*b[0]**2
        projectors+=1


def colproj(A,s,units=False):
    js=range(1,s) if units else range(s)
    return [[(F(row[j])-sum(row[k] for k in js)/len(js) if j in js else F(0))
             for j in range(s)] for row in A]


def proj2(A,u,r,units=False):
    return list(map(list,zip(*colproj(list(map(list,zip(*colproj(A,r,units)))),u,units))))


for u,r,k in product((3,5,7),(11,13,17),range(3)):
    A=[[F((i+1)**2*(j+2)**2+k*i*j) if i*j else F(0)
        for j in range(r)] for i in range(u)]
    B=proj2(A,u,r)
    Q=proj2(B,u,r,True)
    assert Q==proj2(A,u,r,True)
    assert all(sum(col)==0 and col[0]==0 for col in Q)
    assert all(sum(row)==0 and row[0]==0 for row in zip(*Q))
    A_gamma=[sum(A[i][j] for i in range(u)) for j in range(r)]
    mean=sum(A_gamma)/r
    assert B[0]==[-(x-mean)/u for x in A_gamma]
    projectors+=1

for A,u,r,delta,l,g in product((1009,2017,2027),(47,53,59),(67,71,73),
                               (1,2,3),(7,11,13),(1,2,3,4)):
    d=u-delta*l*g
    c=u*r
    if not (0<d<u<r and gcd(A*delta,c)==1):
        continue
    x=A*g*pow(d,-1,c)%c
    Ac=A*pow(delta,-1,c)%c
    z=(u*pow(delta*g,-1,r)-l)%r
    assert z and x%u==(-Ac*pow(l,-1,u))%u and x%r==Ac*pow(z,-1,r)%r
    for h,lam,gam,lamp,gamp in ((1,2,3,7,11),(-2,5,3,3,7)):
        t=(r*lam+u*gam)%c
        tp=(r*lamp+u*gamp)%c
        assert ((-Ac*(t+tp)*pow(h,-1,c))%c
                -r*(-Ac*(lam+lamp)*pow(h,-1,u))
                -u*(-Ac*(gam+gamp)*pow(h,-1,r)))%c==0
    left_crt+=1


for c,p,b,v,w,a in product((47*67,53*71),(11,13),(3,4,5,7),
                              (37,43),(59,61),range(1,22)):
    if gcd(b*p*v*w,c)!=1 or gcd(b,v*w)!=1:
        continue
    aa=[j for j in range(-80,81) if (a*w-j*v)%b==0 and a*w-j*v!=0]
    ts=[((a*w-j*v)//b)*pow(p*v*w,-1,c)%c for j in aa]
    assert len(set(ts))==len(ts)
    assert all((y-x+(j-i)//b*pow(p*w,-1,c))%c==0
               for (i,x),(j,y) in zip(zip(aa,ts),zip(aa[1:],ts[1:])))
    groups+=1

for h,p,pp in product(range(-127,128),(7,11,13),(7,11,13)):
    if h:
        x,y=h%p==0,h%pp==0
        assert int(x or y)==int(x)+int(y)-int(x and y)
        inclusion+=1
assert min(local,zero_h,projectors,left_crt,groups,inclusion)>0
print("finite identities:",local,zero_h,projectors,left_crt,groups,inclusion)

M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    S=r+b; p=b-a; v=S-p; c=n+r; h=n+S+q-1; D=3*v+h-b
    base=h+(p-b-S)/2
    raw_axis=max(p-n,p-r,p+D-2*c)
    leakage=max(p-2*n,p-2*r,p+D-2*c)
    group=max(h-b-l,h-b-c/2,-l,-p)
    cs={"base":base,"packed_shape":p+D-2*c,
        "axis_u_or_r_W":base+raw_axis/2,"projected_leak_W":base+leakage/2,
        "h0_W":base-l/2,"marked_union_W":base-p/4,"matched_raw_W":base+group/2,
        "matched_raw_full_energy":max(h-b-l,h-b-c/2),
        "left_K_tail":h+v-b-c,"h_below_moduli":l-min(n,r),
        "gcd_pullback_height":n-l+n+p-c}
    for k,z in cs.items():
        M[k]=max(M.get(k,-10),z)
assert M["base"]==F(".0038925") and M["packed_shape"]==F("-.02934")
assert M["marked_union_W"]==F("-.0117325")
assert M["matched_raw_W"]==F("-.0273575")
assert max(z for k,z in M.items() if k!="base")<0
print("original 64 exact corners:",M)
