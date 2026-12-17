"""Exact finite short-neighborhood/primitive-lift audit in the native J ridge."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

cnt=Counter()
for u,r,s,T,J in product((19,23),(31,37),(5,7),(31,45),(3,7)):
    c=u*r
    if gcd(s,c)!=1:
        continue
    A=41
    assert gcd(A,c)==1 and J<min(u,r)//2 and 2*T<c
    nu=[F(0) for _ in range(c)]
    ms={}
    for m in range(-T,T+1):
        if gcd(m,c)!=1:
            continue
        y=(-A*pow(s*m,-1,c))%c
        assert y not in ms and gcd(y,c)==1
        ms[y]=m
        nu[y]=F(T+1-abs(m),T+1)
    H=list(range(-(J//2),J//2+1))
    Ne=[sum(nu[(y-h)%c] for h in H) for y in range(c)]
    av=sum(nu)/c
    var=sum((x-J*av)**2 for x in Ne)
    Rs={}
    for d in range(1-J,J):
        R=sum(nu[y]*nu[(y-d)%c] for y in range(c))
        if d:
            assert gcd(d,c)==1
        mu=d*s*pow(A,-1,c)%c
        alt=F(0)
        for y,m in ms.items():
            yp=(y-d)%c
            if yp in ms:
                mp=ms[yp]
                assert gcd(1+mu*m,c)==1
                assert (mp-m*pow(1+mu*m,-1,c))%c==0
                alt+=nu[y]*nu[yp]
                cnt["mobius"]+=1
        assert R==alt
        if d==0:
            assert R==sum(v*v for v in nu)
        Rs[d]=R
        cnt["shift_cases"]+=1
    assert var==sum(Rs[h-hp]-c*av*av for h,hp in product(H,repeat=2))
    cnt["variance"]+=1
    for aa,bb in product(range(-4,5),repeat=2):
        assert abs(aa)<min(u,r) and abs(bb)<min(u,r)
        if (aa%u==0 and bb%u==0) or (aa%r==0 and bb%r==0):
            assert aa==bb==0
        cnt["small_modes"]+=1

for c,b in product((19*31,23*37),(6,8,12)):
    cb=c*b
    # Both primitive and nonunit b-lifts; select a sparse representative set.
    for xi in range(1,cb,11):
        if gcd(xi,c)!=1:
            continue
        d=gcd(xi,cb)
        assert b%d==0
        m=cb//d;xi0=xi//d
        assert gcd(xi0,m)==1
        cnt["primitive_reduction"]+=1
        cnt["nonunit_b_lift"]+=(d>1)
        for w,a in product((5,7,11,13),(1,3,-2)):
            if gcd(w,cb)!=1:
                continue
            assert (a*xi*pow(w,-1,cb)-d*a*xi0*pow(w,-1,m))%cb==0
            cnt["phase_reduction"]+=1

for c,b,s in product((19*31,23*37),(5,7),(17,29)):
    cb=c*b
    for js in product((1,2),repeat=4):
        ws=[s*j for j in js]
        if any(gcd(w,cb)!=1 for w in ws):
            continue
        L=lcm(*js)
        for aa in product((-3,-1,1,3),repeat=4):
            raw=sum((1 if i<2 else -1)*aa[i]*pow(ws[i],-1,cb) for i in range(4))
            num=sum((1 if i<2 else -1)*aa[i]*(L//js[i]) for i in range(4))
            assert abs(num)<cb and (raw%cb==0)==(num==0)
            cnt["same_name_exact"]+=1

pairs=list(combinations((101,103,107,109),2))
for L,Lp in product(pairs,repeat=2):
    z=sum(s in L and s in Lp for s in (101,103,107,109))
    assert z==len(set(L)&set(Lp)) and (z==2)==(L==Lp)
    cnt["tag_multiplicity"]+=1

assert min(cnt.values())>0
print("finite exact counts:",dict(cnt))

out={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    C=n+r;P=b-a;v=r+a;s=r+b;h=n+s+q-1
    K=C+b;T2=C+2*b-h
    base=h+(P-b-s)/2
    f={
        "unit_shift_length":l-min(n,r),
        "T2_modulus":T2-C,
        "fourier_width_small":C-T2-min(n,r),
        "zero_fourier_unit_discrepancy":2*T2-C-min(n,r)-C/2,
        "nonunit_xi_floor":b+3*v+h-2*K,
        "excluded_true_side_vs_main":r+5*a+2*h-3*v,
        "support_mean":a+P+b-h,
        "variance_long_diag":2*a+b-l/2,
        "variance_unit_off":3*a/2+(b+h-P-C/2)/2,
        "added_digit_zero_energy":3*a+b-h,
        "added_digit_one_D":P+v+h-b-2*C,
        "whole_raw_positive_W":base+max(a+P+b-h,2*a+b-l/2,
                    3*a/2+(b+h-P-C/2)/2,3*a+b-h)/2,
        "right_axis_W":base+max(P-n,P-r,P+3*v+h-b-2*C)/2,
        "marked_W":base-P/4,
        "low_h_W":base+(h+F(".005")-l)/2,
    }
    for k,x in f.items():out[k]=max(out.get(k,-10),x)
assert out["whole_raw_positive_W"]==F("-.01350125")
assert out["right_axis_W"]==F("-.0121375")
assert out["low_h_W"]==F("-.0008975")
assert max(out.values())<0
print("64 true corner maxima:",out)
