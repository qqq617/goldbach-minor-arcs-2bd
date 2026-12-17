"""Exact finite lift, inflating marks and rational-scale audits for native J."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

counts=Counter()
C,A=43*47,2017
for p,b,v,w in product((3,5),(4,7),(19,38),(23,46)):
    M0=C*b
    if gcd(v*w,M0*p)!=1:
        continue
    # Exponent form of finite lift orthogonality, including zero added axes.
    for x,a,ap in product((1,11,175),range(-4,5),range(-4,5)):
        inv_v,inv_w=pow(v,-1,M0),pow(w,-1,M0)
        xi0=x*pow(p,-1,C)%C
        exps=Counter((xi0+C*j)*(a*inv_v-ap*inv_w)%M0 for j in range(b))
        Delta=a*w-ap*v
        if Delta%b==0:
            t=(Delta//b)*pow(p*v*w,-1,C)%C
            assert exps==Counter({b*t*x%M0:b})
        else:
            assert len(exps)==b//gcd(Delta,b)
            assert set(exps.values())=={gcd(Delta,b)}
        counts["lift"]+=1
    for j in range(-81,82):
        if not j:
            continue
        f=F(j,p*w)
        if j%p:
            assert f.denominator%p==0 and j==f*p*w
        else:
            assert f==F(j//p,w)
        counts["digit_axes"]+=1

# Integer inflated-coordinate lemma with both prime marks and independent lifts.
records={}
for v,w in ((19,23),(38,46),(19,46),(38,23)):
    GG=records[v,w]=[]
    s0=gcd(v,w)
    for p,b in product((3,5),(4,7)):
        if gcd(v*w,C*b*p)!=1:
            continue
        M0=C*b
        for Y in range(-201,202):
            if gcd(Y,C)!=1:
                continue
            Z=(Y*v*pow(w,-1,M0))%M0
            Z=(Z+M0//2)%M0-M0//2
            if abs(Z)>201:
                continue
            MM,NN=p*Y,p*Z
            assert abs(MM)<C//2 and abs(NN)<C//2
            xi=v*Y%M0
            xx=p*xi%C
            assert xx==v*MM%C==w*NN%C
            assert xi==w*Z%M0 and gcd(xx,C)==1
            D=v*MM-w*NN
            assert D%(C*p*b)==0
            D//=C
            if not D:
                assert MM%(w//s0)==0 and NN%(v//s0)==0
                mm=MM//(w//s0)
                assert mm==NN//(v//s0) and mm and mm%p==0
            yy=(-A*pow(xx,-1,C))%C
            GG.append((p,b,MM,NN,D,yy))
            counts["integer_records"]+=1

for (v,w),GG in records.items():
    for one,two in product(GG,repeat=2):
        p,b,M,N,D,y=one
        pp,bb,MP,NP,DP,yp=two
        h=(y-yp)%C
        if gcd(h,C)!=1:
            continue
        mu=h*v*pow(A,-1,C)%C
        assert gcd(1+mu*M,C)==1
        assert MP%C==M*pow(1+mu*M,-1,C)%C
        assert NP%C==v*MP*pow(w,-1,C)%C
        if not D and not DP:
            s0=gcd(v,w)
            kap=mu*(w//s0)%C
            m,mp=M//(w//s0),MP//(w//s0)
            k=pow(kap,-1,C)
            assert (m+k)*(mp-k)%C==(-k*k)%C
            counts["both_zero"]+=1
        elif not D or not DP:
            counts["mixed_zero"]+=1
        else:
            assert D%(p*b)==0 and DP%(pp*bb)==0
            counts["both_nonzero"]+=1

for u,r,v,w in product((43,53),(67,71),(19,38),(23,46)):
    c=u*r
    for a,b in product(range(-4,5),repeat=2):
        assert abs(a*w+b*v)<c
        if (a*w+b*v)%u==0 and (a*w+b*v)%r==0:
            assert a==b==0
        counts["two_prime_zero"]+=1
assert all(counts[z]>0 for z in ("lift","digit_axes","integer_records","both_zero",
                                  "mixed_zero","both_nonzero","two_prime_zero"))
print("exact finite checks:",dict(counts))

"""Exact scale audit: same long pair in the independent native-J ridge."""
out={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    c=n+r;p=b-a;v=r+a;S=r+b;h=n+S+q-1
    D=3*v+h-b
    cap=h+(p-b-S)/2
    T=p+c+b-h;L=c-T
    U=a+T-v;X0=(F(1,4)-F(".001"))*c
    ex={
        "T_below_c":T-c,
        "small_frequency_integer":(v+L)-c,
        "no_nonzero_integer_ray":L-(v-a),
        "mixed_zero_D":a+h-v,
        "both_zero_D":2*h-c-p+2*max(0,U-X0),
        "four_box_Weil":2*h-p-2*b-c/2,
        "one_prime_degenerate":p-n/2,
        "constant_exact":3*p+2*b-2*h,
        "one_digit_axis":a+b-h,
        "both_digit_axis":p+2*b-2*h,
        "one_digit_primitive_shape":p+v+h-b,
        "raw_axis_relative":max(p-n,p-r,p+D-2*c),
        "projected_leak_relative":max(p-2*n,p-2*r,p+D-2*c),
    }
    group_2=max(-l,*(ex[z] for z in
        ("mixed_zero_D","both_zero_D","four_box_Weil","one_prime_degenerate",
         "constant_exact","one_digit_axis","both_digit_axis")))+2*a
    ex["same_long_full_W"]=cap+max(group_2,ex["raw_axis_relative"],ex["projected_leak_relative"])/2
    ex["same_long_raw_positive_W"]=cap+group_2/2
    ex["long_group_h_mark_W"]=cap-p/4
    ex["long_group_low_h_W"]=cap+(h+F(".005")-l)/2
    for k,z in ex.items():
        out[k]=max(out.get(k,-10),z)
assert out["same_long_full_W"]==F("-.0121375")
assert out["same_long_raw_positive_W"]==F("-.024945")
assert out["long_group_h_mark_W"]==F("-.0117325")
assert out["long_group_low_h_W"]==F("-.0008975")
assert out["one_digit_primitive_shape"] < F("1.119")
assert max(out[k] for k in out if k!="one_digit_primitive_shape") < 0
print("64 correlated corners:",out)
