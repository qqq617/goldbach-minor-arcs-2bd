from fractions import Fraction as F
from itertools import product
from math import gcd
from functools import reduce

right = [31,37,41,43,47,53]
left = [11,13,17,19,23,29]
def crt(rows):
    M=1
    for _,m in rows:
        assert gcd(M,m)==1
        M*=m
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in rows)%M

lifts=dirs=shadows=contents=0
for ell in [2,3,4,5,6,7,8,9,10]:
  for t in range(1,ell):
    if gcd(t,ell)!=1:
      continue
    us=[u for u in left if u%ell==t]
    ud=[(u,d) for u in us for d in us if u!=d]
    # A fixed representative family of distinct four-prime assignments.
    rsets=[(31,37,41,43),(31,43,41,37),(47,53,37,31),
           (53,31,43,47),(41,53,31,47)]
    for (u,d),(up,dp),(p,r,pp,rp) in product(ud,ud,rsets):
      A=1_000_003
      assert gcd(A,ell*u*d*up*dp*p*r*pp*rp)==1
      Q1,Q2=p*r,pp*rp
      Delta=Q2-Q1
      assert Delta !=0
      a,b,ap,bp=[(x-t)//ell for x in [u,d,up,dp]]
      m=crt([(A*pow(t,-1,ell),ell),(A*pow(u,-1,p),p),(A*pow(d,-1,r),r)])
      mp=crt([(A*pow(t,-1,ell),ell),(A*pow(up,-1,pp),pp),(A*pow(dp,-1,rp),rp)])
      L=ell*Q1*Q2
      w0=(m*Q2-mp*Q1)%L
      for shift in [-3,-1,0,1,2,5]:
        w=w0+shift*L
        assert (t*w-A*Delta)%ell==0
        z=(t*w-A*Delta)//ell
        assert w!=0
        numerators=[z+s*w for s in [a,b,ap,bp]]
        ps=[p,r,pp,rp]
        assert all(n!=0 and n%P==0 and w%P!=0 for n,P in zip(numerators,ps))
        lifts+=1
        X=[n//P for n,P in zip(numerators,ps)]
        v=reduce(gcd,X)
        bs=[x//v for x in X]
        Wr=F(p*bs[0]-r*bs[1],a-b)
        Zr=p*bs[0]-a*Wr
        assert Wr==F(w,v) and Zr==F(z,v)
        assert (Zr+ap*Wr)/bs[2]==pp and (Zr+bp*Wr)/bs[3]==rp
        assert t*Wr-ell*Zr !=0 and A*Delta/(t*Wr-ell*Zr)==v
        dirs+=1
        g=(u-d)//ell
        if (u,d)==(up,dp):
          XX,YY=(z+a*w)//(p*pp),(z+b*w)//(r*rp)
          vv=gcd(XX,YY)
          b0,a0=XX//vv,YY//vv
          alpha=a0*u*r
          gamma=b0*d*p*pp
          den=alpha*vv+A*g*pp
          num=gamma*vv+A*g*p*r
          res=A*g*p*(a0*u*r*r-b0*d*pp*pp)
          assert den*rp==num and alpha*num-gamma*den==res
          if 0<abs(b0)<u:
            assert res!=0 and den!=0 and res%den==0
          shadows+=1
        if (u,d)==(dp,up):
          XX,YY=(z+a*w)//(p*rp),(z+b*w)//(r*pp)
          vv=gcd(XX,YY)
          b0,a0=XX//vv,YY//vv
          alpha=b0*d*p
          gamma=a0*u*r*pp
          den=alpha*vv-A*g*pp
          num=gamma*vv-A*g*p*r
          res=A*g*r*(a0*u*pp*pp-b0*d*p*p)
          assert den*rp==num and alpha*num-gamma*den==res
          if 0<abs(b0)<u:
            assert res!=0 and den!=0 and res%den==0
          shadows+=1
        G=gcd(z,w); A0=gcd(G,A)
        z0,w0=z//G,w//G
        assert gcd(z0,w0)==1
        assert (ell*z0-t*w0)%(A//A0)==0
        assert t*w0-ell*z0!=0 and A*Delta//(t*w0-ell*z0)==G
        assert all((z0+s*w0)%P==0 for s,P in zip([a,b,ap,bp],ps))
        contents+=1

mixed_content=0
for A,ell in product([12,18,20,35,49,64,77],range(1,10)):
  if gcd(A,ell)!=1:
    continue
  for t,z0,w0,G in product(range(ell),range(-4,5),range(-4,5),range(1,13)):
    if w0==0 or gcd(z0,w0)!=1:
      continue
    delta= t*w0-ell*z0
    A0=gcd(G,A)
    if delta==0 or A0==1 or G*delta%A!=0:
      continue
    assert delta%(A//A0)==0
    assert gcd(ell,A//A0)==1 and gcd(w0,A//A0)==1
    mixed_content+=1
assert mixed_content>0

boxes=0
for m in range(1,30):
  for B in range(m):
    for U,V in product([1,2,4,7,12],[1,3,5,8,12]):
      pts=sum(gcd(x,y)==1 and (y-B*x)%m==0
              for x in range(-U,U+1) for y in range(-V,V+1) if (x,y)!=(0,0))
      assert pts<=16*(1+F(U*V,m))
      boxes+=1
Z0,Z1,S0,S1,Q0,Q1=map(F,[".28995",".29005",".29989",".300185",".5624",".5625"])
rank1,rank2,content0,vol1,vol2=[],[],[],[],[]
for z,s,q in product([Z0,Z1],[S0,S1],[Q0,Q1]):
    h=z+s+q-1
    f=z+s-q
    rank1.append(2*h-2*s+4*F(".073"))
    rank2.append(2*h-s-2*f+2*F(".024"))
    content0.append(2*h-4*s)
    vol1.append(2*(q-s)+4*s-1)
    vol2.append(h+2*s)
assert max(rank1)==F("-.00290")
assert max(rank2)==F("-.001890")
assert max(content0)==F("-.894680")
assert max(vol1)==F(".725370")
assert max(vol2)==F(".753105")
assert max(vol1+vol2)-F(".754")==F("-.000895")
assert max(vol1+vol2)-2*F(".377")==F("-.000895")
print(f"{lifts} exact signed lifts, {dirs} four-cofactor directions, "
      f"{shadows} paired shadow directions, {contents} content identities, "
      f"{mixed_content} mixed A-content checks, {boxes} primitive rectangle tests and seven exact corners passed")
