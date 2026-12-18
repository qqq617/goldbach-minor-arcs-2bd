from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

def inv(a,m):
    return pow(a,-1,m) if m > 1 else 0

def crt(res, p):
    m=prod(p)
    return sum(r*(m//a)*inv(m//a,a) for r,a in zip(res,p)) % m

def divisors(n):
    return [a for a in range(1,n+1) if n%a==0]

counts=dict(projector=0, ap=0, z=0, z_zero=0, w_zero=0, b_zero=0, s_nonzero=0, unit_origin=0)
for ps in ((3,5,7),(5,7,11)):
    groups=[tuple(1 if t==p-1 else 0 for t in range(1,p)) for p in ps]
    for src in product(*groups):
        u=[F(1,p-1) for p in ps]
        decomposed=sum(prod(u[i] if (mask>>i)&1 else src[i]-u[i] for i in range(3))
                       for mask in range(8))
        assert prod(src)==decomposed
        counts["projector"]+=1
    M=prod(ps)
    Ds=divisors(M)
    for a in range(-2*M,2*M+1):
        ie=sum((-1)**sum(g%p==0 for p in ps) for g in Ds if a%g==0)
        assert ie==int(gcd(a,M)==1)
        counts["unit_origin"]+=1

ps=(11,13,17)
M=prod(ps)
for d, nu, C, q in product((8,9,10,25,27,32,35,37,41,49),
                            (-7,-6,-3,-1,1,2,4,5),(-7,1,5),(19,23,29,31)):
    if abs(nu)>=d or gcd(d,C*q*M)!=1:
        continue
    for j in (1,2):
        for act in combinations(ps,j):
            P=prod(act); miss=M//P
            for az, k in product(divisors(d),repeat=2):
                D=d//k
                for ds in (((-3,),(-1,),(4,)) if j==1 else ((-3,1),(-2,4),(4,-1))):
                    dl=crt([inv(a,p) for a,p in zip(ds,act)],act)
                    t0=(-q*az*inv(d*k,P)*dl)%P # z1=1
                    C0=C*inv(M,D)%D if D>1 else 0
                    c=C0*nu*inv(q,D)
                    for n in range(-2,3):
                        v=D*n+P*c
                        assert (q*v-C*nu*inv(miss,D))%D==0
                        assert ((F(n*t0,P)-F(inv(D,P)*v*t0,P))%1)==0
                        assert (-az*q*v*inv(d*d,P)*dl-inv(D,P)*v*t0)%P==0
                        counts["ap"]+=1
                        if not v:
                            assert nu%D==0 and F(1,k)<=F(abs(nu),d)
                            counts["z_zero"]+=1
                            continue
                        w=q*v
                        for gam in divisors(M):
                            gp=gcd(gam,P)
                            P1=P//gp
                            gam1=gam//gp
                            B=az*gam1*w*inv(d*d,P1)*dl
                            for b in (B%P1, B%P1-P1, B%P1+P1):
                                assert ((B-b)%P1)==0
                                for p,a in zip(act,ds):
                                    if P1%p==0:
                                        assert (az*gam1*w-d*d*b*a)%p==0
                                counts["z"]+=1
                                if not b:
                                    assert w%P1==0
                                    if gp==1:
                                        assert v%P==0
                                    counts["b_zero"]+=1
                                if j==2 and gp==1:
                                    carrier=az*gam*w-d*d*b*ds[1]
                                    if not carrier:
                                        assert w%D==0 and nu%D==0
                                        counts["w_zero"]+=1
                                if j==2:
                                    p1,p2=act
                                    for t in (-5,-2,1,3):
                                        assert t%p1!=0
                                        for sq, sp in ((1,1),(q,miss)):
                                            z1=(-d*sp*t*ds[0]*inv(sq*az,p1))%p1
                                            z1-=p1*(z1>p1//2)
                                            carrier=sq*az*z1+d*sp*t*ds[1]
                                            assert carrier!=0
                                            counts["s_nonzero"]+=1
# Exercise the exact zero map directly, including composite d, not only random frequencies.
for d, gp, az, gam, b, a in product((9,25,35,41), (1,7), (1,5), (1,17), (-7,1,11),(-2,1,4)):
    if d%az or gcd(d,gam)!=1 or (d*d*b*a)%(az*gam):
        continue
    w=d*d*b*a//(az*gam)
    for k in divisors(d):
        assert w%(d//k)==0
        counts["w_zero"]+=1

fp=lambda *xs: tuple(map(F,xs))
R=[]
for sig, zn, qs, B, bb, gg, H in product(
    fp(".29989",".300185"), fp(".28995",".29005"),fp(".5624",".5625"),
    fp(".2899",".2903"),fp("0",".0054"),fp("0",".00275"),fp("0",".0230")):
    for K in (sig/2,zn+qs+sig-1):
        for G in (0,gg):
            J0=zn+sig-qs-G
            W=zn-gg
            X=K+bb+2*sig-B-H
            def v(c):
                Z1=c+bb+2*sig-B-H
                R4=sig-bb-2*gg-B+(sig-K-H)/2
                return (R4-Z1/2, R4-sig/2, R4-X/2, R4+(J0-W)/2,
                    R4+(sig+J0-W-Z1)/2, R4+(2*sig-X-Z1)/2)
            base=v(0)[:5]
            cofactor=v(H+F(".0120"))[5]
            simple=v(W-F(".1140"))[5]
            R.append((*base,cofactor,simple,X-sig,W-X))
mx=tuple(max(column) for column in list(zip(*R))[:7])
assert mx==fp("-.06990375","-.06476125","-.14495000","-.04577625",
    "-.05091875","-.00600000","-.07647500")
assert min(row[-2] for row in R)==F(".136535")
assert max(row[-1] for row in R)==F("-.146375")
print("exact counts:",counts)
print("corners:", len(R),*(f"{float(z):.8f}" for z in mx))
