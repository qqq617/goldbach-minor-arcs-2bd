from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(a,p):
    return pow(a,-1,p)

def crt(rows):
    c=1
    for _,m in rows:
        assert gcd(c,m)==1
        c*=m
    return sum(a*(c//m)*inv(c//m,m) for a,m in rows)%c

left=[11,13,17,19,23,29]
right=[31,37,41,43,47,53,59]
tested, swapped, zero_reps = 0,0,0
for ell in [2,3,4,5,6,7,8,9,10]:
  for t in range(1,ell):
    if gcd(t,ell)!=1:
      continue
    us=[u for u in left if u%ell==t]
    pairs=[(u,d) for u in us for d in us if u!=d]
    for (u,d),(up,dp),p,r,rp in product(pairs,pairs,right,right,right):
      if len({p,r,rp})!=3:
        continue
      for A in [1,5]:
        if gcd(A,ell*u*d*up*dp*p*r*rp)!=1:
          continue
        m=crt([(A*inv(t,ell),ell),(A*inv(u,p),p),(A*inv(d,r),r)])
        mp=crt([(A*inv(t,ell),ell),(A*inv(up,p),p),(A*inv(dp,rp),rp)])
        L=ell*p*r*rp
        w0=(m*rp-mp*r)%L
        Ls=ell*r*rp
        v_rhs=[(A*(rp-r)*inv(t,ell),ell),
               (A*rp*inv(d,r),r),(-A*r*inv(dp,rp),rp)]
        wp=crt(v_rhs)
        assert w0%Ls == wp
        for lift in [-2,-1,0,1,2]:
          w=w0+lift*L
          assert (t*w-A*(rp-r))%ell==0
          assert (d*w-A*rp)%r==0
          assert (dp*w+A*r)%rp==0
          num=u*up*w-A*(rp*up-r*u)
          assert num%p==0
          if u!=up:
            assert num!=0
          if w==0:
            zero_reps+=1
        for orientation in [False,True]:
          for orientation2 in [False,True]:
            a,b,l1,l2=(d,u,r,p) if orientation else (u,d,p,r)
            ap,bp,l1p,l2p=(dp,up,rp,p) if orientation2 else (up,dp,p,rp)
            assert crt([(A*inv(t,ell),ell),(A*inv(a,l1),l1),
                        (A*inv(b,l2),l2)])==m
            assert crt([(A*inv(t,ell),ell),(A*inv(ap,l1p),l1p),
                        (A*inv(bp,l2p),l2p)])==mp
            swapped+=1
        tested+=1
assert zero_reps==0
z0,z1,s0,s1,q0,q1=map(Q,[".28995",".29005",".29989",".300185",".5624",".5625"])
a,b,c=[],[],[]
for z,s,q in product([z0,z1],[s0,s1],[q0,q1]):
    h=z+s+q-1
    f=z+s-q
    a.append(h-s)
    b.append(2*h-f-s)
    c.append(2*h-2*s)
assert max(a)==Q("-.14745")
assert max(b)==Q("-.02245")
assert max(c)==Q("-.29490")
print(f"{tested} joint CRT and divisor tuples, {swapped} shared-prime orientations, "
      "all five integer lifts per tuple and three exact corners passed")
