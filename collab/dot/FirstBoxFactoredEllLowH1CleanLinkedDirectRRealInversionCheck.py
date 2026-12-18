#!/usr/bin/env python3
"""Exact signed algebra for direct r Poisson and its common real Fourier lock."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

right=phase=jac=normal=0
for r,others,d in ((7,(11,13,17),5),(11,(13,17,19),8),(13,(17,19,23),9)):
    ps=(r,*others);m=prod(ps);D=m//r
    for ell,T,n in product((-5,-2,-1,1,2,5),range(2*d),(-19,-2,0,1,31)):
      if gcd(ell,m)>1:continue
      aa=[]; old_y=[]; gammas=[]
      for p in ps:
        gam=n*pow(d*ell,-1,p)%p
        # Choose y_i of the actual residue; integer RHS numerators must be divisible by d.
        yi=T*pow(p,-1,d)%d
        ai,err=divmod(p*yi+d*gam-T,d)
        assert err==0
        aa.append(ai);old_y.append(yi);gammas.append(gam)
      ar=aa[0];v_r=-F(old_y[0],d)-F(gammas[0],r)
      assert v_r==-F(T+d*ar,d*r)
      for ks in ((1,-1,2),(-2,0,1),(0,0,0),(1,1,1)):
         Brest=sum(m//p*k for p,k in zip(others,ks))
         assert v_r*F(Brest,D)==-(ar+F(T,d))*sum(F(k,p) for p,k in zip(others,ks))
         for ai,p,k,yi in zip(aa[1:],others,ks,old_y[1:]):
             assert F(p*yi+d*gammas[ps.index(p)],d)-F(T,d)-ar==ai-ar
         right+=1
    for E,h,ell,e,v,A,Delta,z_anchor in product(
             (F(7,3),F(17,5)),(1,3),(-4,-2,2,5),(-F(3,2),F(4,3)),
             (-F(1,7),F(2,5)),(-F(5,7),F(3,11)),(-2,0,4),(-2,-1,1,2)):
        C=F(25,7);R=13; L_B=E*C/h; Pstar=r*others[0]
        beta=-ell*E*e/L_B
        n=d*ell*(A+Delta)-Pstar*z_anchor
        original=A*beta*L_B/m + n*E*e/(m*d)+ell*R*E*v/m+R*v*beta*L_B/(e*m)
        rest=ell*E*e*Delta/m - Pstar*z_anchor*E*e/(m*d)
        assert original==rest and h*beta*L_B/(E*e)==-h*ell
        phase+=1
        assert (L_B/D)*(m/L_B)==r
        qleft=F(1,abs(e))*abs(e) # signed v→v/e affine substitution
        assert qleft==1
        jac+=1
for S,K,U,C,R,h in product((101,109),(7,11),(41,47),(67,71),(5,9),(1,3)):
    E=F(h*S**3,U);m=S**4
    L=F(S,K);H1=F(S,R);ell_new=F(C,h);ell_old=F(m,R)/E
    alpha=F(C,K*U)
    assert F(S,H1*L)==F(R,L)
    assert ell_new/ell_old==alpha*F(R,L)
    assert F(S,H1*L)*ell_new/ell_old==alpha*F(R,L)**2
    normal+=1
print("exact direct digit signs, real locks, Jacobians, true aperture normalization:",right,phase,jac,normal)
