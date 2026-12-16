"""Exact checks for the primitive finite Gram and rational compression scales."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def primitive_gram():
    count = 0
    for p in (3, 5, 7, 11):
        def centered(m):
            residue = [F(0)] * p
            if m:
                residue[0] -= F(1, p-1)
                for v in range(1, p):
                    residue[(v+m*pow(v, -1, p)) % p] += 1
            return residue
        T = {m: centered(m) for m in range(p)}
        for k,l in product(range(1,p), repeat=2):
            coeff = [F(0)] * p
            for n in range(p):
                for x,y in product(range(p),repeat=2):
                    coeff[(x-y)%p] += T[n*k%p][x]*T[n*l%p][y]
            coeff[0] -= p*p*(k==l)-p-1-F(1,p-1)
            assert len(set(coeff)) == 1
            count += 1
    return count


def rational_fibres():
    count = 0
    for d,s,t,N,G,H in ((31,107,113,34,3,2),(47,197,211,42,4,3),
                         (61,281,293,60,5,3),(101,379,383,101,7,3)):
        Q = d*s*t
        assert 2*(s+t)*H*(2*G)*(2*N) < Q
        table = {}
        by_fraction = defaultdict(Counter)
        for a,b,g,u in product(range(-H,H+1),range(-H,H+1),
                               range(G,2*G),range(N,2*N)):
            k=a*t-b*s
            if (u-d)%g or gcd(k*g*u,Q)>1:
                continue
            assert gcd(g,u)==1
            f=F(k*g,u)
            assert f.numerator%g==0 and f.denominator==u//gcd(k,u)
            q=k*g*pow(u,-1,Q)%Q
            if q in table:
                assert table[q]==f
            table[q]=f
            by_fraction[f][g]+=1
            count+=1
        for f,counts in by_fraction.items():
            for g,count_g in counts.items():
                assert count_g<=1+N//(g*f.denominator)
        for g,k in product(range(G,2*G),{a*t-b*s for a,b in product(range(-H,H+1),repeat=2)}):
            if not k:
                continue
            histogram=Counter(gcd(k,u) for u in range(N,2*N) if (u-d)%g==0)
            es=[e for e in range(1,min(2*N,abs(k))+1) if k%e==0]
            assert sum(e*freq for e,freq in histogram.items()) <= sum(e+F(N,g) for e in es)
    return count


def signed_inverse_energy():
    def delta(rr):
        return sum((1 if i<len(rr)//2 else -1)*prod(rr[:i]+rr[i+1:])
                   for i in range(len(rr)))
    countQ=count_rat=count_mod=0
    for m,R in ((2,7),(3,7),(4,4)):
        A=tuple(r for r in range(-R,R+1) if r)
        by_rat=defaultdict(list)
        for rv in product(A,repeat=m):
            by_rat[sum((F(1,r) for r in rv),F(0))].append(rv)
        for pairs in by_rat.values():
            for a,b in product(pairs,repeat=2):
                rr=a+b
                L=lcm(*rr)
                assert delta(rr)==0
                assert prod(rr)%(L*L)==0 and L<=R**m
                count_rat+=1
        for Q in (3*5*7,5*7*11,7*11*13,11*13*17):
            by_mod=defaultdict(list)
            for rv in product(A,repeat=m):
                if not all(gcd(r,Q)==1 for r in rv):
                    continue
                by_mod[sum(pow(r,-1,Q) for r in rv)%Q].append(rv)
            for pairs in by_mod.values():
                for a,b in product(pairs,repeat=2):
                    rr=a+b
                    de=delta(rr)
                    assert de%Q==0
                    if m==2:
                        x,y=a[0]+a[1],a[0]*a[1]
                        if x==0:
                            assert b[0]+b[1]==0
                        else:
                            rhs=y*y+x*de
                            assert (x*b[0]-y)*(x*b[1]-y)==rhs and rhs!=0
                    count_mod+=1
            countQ+=1
    return countQ,count_rat,count_mod


def lower_conductor_matching():
    count=0
    for d,s,t in ((11,13,17),(17,19,23),(23,29,31)):
        Q=d*s*t
        N=d
        H=3
        G=3
        tags=[(g,u,a*t-b*s) for g,u,a,b in product(range(G,2*G),
               range(N,2*N),range(-H,H+1),range(-H,H+1))
              if (u-d)%g==0 and gcd(g*u*(a*t-b*s),Q)==1]
        for p in (d,s,t):
            q=Q//p
            by_mod=defaultdict(list)
            for g,u,k in tags:
                by_mod[k*g*pow(u,-1,q)%q].append((g,u,k))
            for table in by_mod.values():
                om=defaultdict(set)
                for (g,u,k),(gp,up,kp) in product(table,repeat=2):
                    x=k*g
                    n=x*up-u*kp*gp
                    assert n%q==0
                    j=n//q
                    key=x*d-j*q
                    assert key!=0 and key%gp==0
                    lp=(up-d)//gp
                    assert x*lp-u*kp==-key//gp
                    om[(g,u,k,gp,j)].add(lp%(u//gcd(k,u)))
                    count+=1
                assert all(len(v)==1 for v in om.values())
    return count


def audited_corners():
    out=[]
    for z,s,v in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+v-1
        g=z+s-v
        Q=z+2*s
        r=F(".303")
        measure=h+s+g+z-Q
        assert measure == 2*z+s-1
        assert measure < 0 and g < z < s and h < z
        for R in (s,r):
            Y=Q-R
            L=2*Q-Y
            assert Q>Y and L>Q
            # R/Q * sqrt(Y) * Q choices * Q sqrt(N) H / (N² S³).
            assert R-Q+Y/2+Q+Q+z/2+h-(2*z+3*s)==h+R/2
        for R in (r,s):
            assert R<z+s and s+h+g+z>2*s
        pointwise4=lambda R: 3*h/2+(R-s)/2+max(0,3*R-Q)/4
        avg6=lambda R: F(5,3)*h+R/2-F(2,3)*s+max(0,3*R-Q)/6
        avg4=lambda R: F(3,2)*h+(R-s)/2
        lower_left=3*h/2+(r+g-s)/2-z
        lower_right=3*h/2+(r+g-s)/2-s
        lower_two=2*h+r-s-2*z
        out.append((measure,h+r/2,h+s/2,h+(z+r-s)/2,
                    pointwise4(r),pointwise4(s),avg6(r),avg6(s),
                    avg4(r),avg4(s),lower_left,lower_right,lower_two))
    m=tuple(map(max,zip(*out)))
    assert m[:6]==tuple(map(F,("-.119715",".304235",".3028275",".2991675",
                               ".235155",".23163625")))
    assert m[6:8]==(F(125419,600000),F(12373,60000))
    assert m[8:]==tuple(map(F,(".23051",".2291025","-.0456725","-.0558075","-.271815")))
    assert 2*(m[1]-m[3])==F(".010135")
    return tuple(map(float,m))


if __name__ == "__main__":
    print(primitive_gram(), "exact prime Gram checks;",
          rational_fibres(), "rational and modular tagged frequencies;")
    print(signed_inverse_energy(), "moduli / rational signed moments / modular signed moments;",
          lower_conductor_matching(), "lifted lower conductor collision checks")
    print(audited_corners(), "height, baseline ×2, fixed-B, individual 4th ×2, "
          "averaged 6th ×2, averaged 4th ×2, two projected-prime types, two+ corrections")
