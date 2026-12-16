#!/usr/bin/env python3
"""Finite arithmetic audit for the 47.18 adaptive local-index deletion."""
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd, pi


def inv(a, p):
    return pow(a, -1, p)


def expq(a, q):
    return cmath.exp(2j * pi * ((a % q) / q))


def close(z, w):
    assert abs(z - w) < 1e-8, (z, w)


def check_double_completion():
    p_count = phase_count = kl_count = 0
    for p in (5, 7, 11, 13):
        for g1, g2 in ((1, 2), (2, 3), (1, 3)):
            a1, a2 = inv(g1, p), inv(g2, p)
            c = (a2 - a1) % p
            assert c and gcd(c, p) == 1
            for a in (1, 2, p - 1):
                lam = a * c % p
                old = {}
                for u, l in product(range(p), repeat=2):
                    if not (u and (u - l*g1) % p and (u - l*g2) % p):
                        continue
                    d1, d2 = (l-u*a1) % p, (l-u*a2) % p
                    v = a*inv(u, p) * (g1*inv(u-l*g1, p)-g2*inv(u-l*g2, p))
                    assert d1 and d2 and d1 != d2
                    assert (v-lam*inv(d1*d2, p)) % p == 0
                    old[d1, d2] = u, l, v
                    phase_count += 1
                assert len(old) == (p-1)*(p-2)
                for j, k in product(range(p), repeat=2):
                    b1 = (j+k*a1)*inv(c, p) + k
                    b2 = -(j+k*a1)*inv(c, p)
                    for (d1, d2), (u, l, v) in old.items():
                        assert (j*u+k*l-b1*d1-b2*d2) % p == 0
                    before = sum(expq(v+j*u+k*l, p) for u,l,v in old.values())
                    after = sum(expq(lam*inv(d1*d2,p)+b1*d1+b2*d2,p)
                                for d1,d2 in old)
                    close(before, after)
                    full = after + sum(expq(lam*inv(z*z,p)+(b1+b2)*z,p)
                                       for z in range(1,p))
                    if b1 % p and b2 % p:
                        kl = sum(expq(x+y+lam*b1*b2*inv(x*y,p),p)
                                 for x,y in product(range(1,p),repeat=2))
                        close(full, kl)
                        kl_count += 1
                    else:
                        one = b2 if b1 % p == 0 else b1
                        close(full, -sum(expq(one*z,p) for z in range(1,p)))
                    p_count += 1
    return phase_count, p_count, kl_count


def check_complete_crt():
    count=0
    for p,q in ((5,7),(5,11)):
        r=p*q
        for j,k in product(range(4),repeat=2):
            lam=3
            def completed(m,multip):
                return sum(expq(multip*(lam*inv(a*b,m)+j*a+k*b),m)
                           for a,b in product(range(m),repeat=2)
                           if gcd(a*b*(a-b),m)==1)
            close(completed(r,1),completed(p,inv(q,p))*completed(q,inv(p,q)))
            count+=1
    return count


def check_crt_and_rational_shift():
    nphase = union_count = nnon = 0
    for u, r in ((17,35),(19,55),(23,77),(29,91)):
        for left, right in (((101,103),(107,109)),
                            ((11,31),(13,41)), ((5,43),(7,47))):
            s,t = left[0]*left[1],right[0]*right[1]
            Q=s*t
            if gcd(Q,u*r) != 1:
                continue
            by_frequency = {}
            A = 2
            for a, b in product((-7,-4,-1,1,4,7), repeat=2):
                if gcd(a,s)>1 or gcd(b,t)>1:
                    continue
                kap=a*t-b*s
                assert kap and gcd(kap,Q)==1
                omega=kap*inv(Q,r)%r
                if gcd(omega,r)>1:
                    continue
                j=(kap-omega*Q)//r
                assert j*r+omega*Q==kap and gcd(j,Q)==1
                assert F(j,Q)+F(omega,r)==F(kap,Q*r)
                restored_a=(kap*inv(t,s))%s
                restored_b=(-kap*inv(s,t))%t
                assert (a-restored_a)%s==0 and (b-restored_b)%t==0
                by_frequency[omega]=by_frequency.get(omega,0)+1
                for l,g in product((-3,-1,1,4,6), (1,2,3,4)):
                    d=u-l*g
                    if gcd(d,u*r)>1 or gcd(l,u)>1:
                        continue
                    x=A*g*inv(d,u*r)%(u*r)
                    phase=kap*x*inv(Q,u*r)%(u*r)
                    z_u=-A*inv(l,u)*kap*inv(Q,u)*inv(r,u)
                    z_r=omega*A*inv(u,r)*g*inv(d,r)
                    assert (phase-z_u*r-z_r*u)%(u*r)==0
                    shift=-A*inv(l,u)*(omega*inv(r,u)+j*inv(Q,u))
                    assert (shift-z_u)%u==0
                    if kap%u==0:
                        assert z_u%u==0
                        nnon+=1
                    nphase+=1
            union_count+=len(by_frequency)
    return nphase, union_count, nnon


def check_group_count_logic():
    checked = degenerate = 0
    for P,V in ((5,31),(7,31),(11,41)):
        r=P*V
        # A short interval of length r and t coprime to r.
        for t in range(r, r+27):
            if gcd(t,r)!=1:
                continue
            for omega, a, b in product(range(r), range(1,V), (1,P,P+1)):
                d=gcd(a,r)
                assert d in (1,P)
                rhs=a*t%r
                if d==P and (b+omega*t)%P:
                    assert gcd(b+omega*t,r)!=d
                h=gcd(b+omega*t,r)
                if (rhs%h)==0:
                    assert d%h==0
                    r0=r//h
                    s0=(rhs//h)*inv((b+omega*t)//h,r0)%r0
                    assert ((b+omega*t)*s0-rhs)%r==0
                    assert ((b+omega*t)*(s0+r0)-rhs)%r==0
                    if h != d:
                        assert all(gcd(s0+i*r0,r)>1 for i in range(h))
                    else:
                        degenerate+=int(d==P)

                checked+=1
    return checked, degenerate


def check_endpoints():
    corners=[]
    for y,pi_,eta,d,c in product((266975,267177),(498325,498527),
                               (61649,61851),(211499,215501),(0,1965)):
        q=pi_+eta
        L=d+c
        sig=q-L
        f=y-L
        h=y+sig+q-1000000
        corners.append((sig-2*L,3*h-2*y,h-sig+2000,
                        f+2*h-2*y+2000))
    m=tuple(max(x[i] for x in corners) for i in range(4))
    assert m==(-74119,-5052,-170445,-123808),m
    assert F(m[1],2)+2000==-526
    return len(corners),m


if __name__=="__main__":
    print("changed phases, dual pairs, Kl3 identifications:", check_double_completion())
    print("complete CRT products:",check_complete_crt())
    print("CRT/shift phases, nonempty (r,omega) groups, u|kappa phases:", check_crt_and_rational_shift())
    print("group masks, compatible P'-divisible masks:", check_group_count_logic())
    print("corners / exact maxima (millionths):",check_endpoints())

