"""Exact frozen-prime residual readbacks and closed corners for small actual Delta."""
from fractions import Fraction as F
from itertools import product
from math import floor, gcd

roots=residues=central=noncentral=0
for s in ((5,7,11,13),(7,11,13,17)):
    q=s[0]*s[1]; qp=s[2]*s[3]; M=q*qp
    for hs in product((-3,-2,-1,1,2,3),repeat=4):
        k=hs[0]*s[1]-hs[1]*s[0]
        kp=hs[2]*s[3]-hs[3]*s[2]
        d=k*qp-kp*q
        assert d==sum((1,-1,-1,1)[i]*hs[i]*(M//s[i]) for i in range(4))
        assert d and gcd(k,q)==gcd(kp,qp)==gcd(d,M)==1
        assert qp%q==d*pow(k,-1,q)%q
        assert (k*qp-d)//q==kp
        roots+=1
    for pstar in (1,3,19):
        masks=(0,) if pstar==1 else tuple(j for j in range(16) if (j&3) and (j&12))
        Z=4
        for mask,lam,tau in product(masks,range(-150,151,5),(F(0),F(1,4),F(3,4))):
            t=F(lam+tau,pstar)
            assert floor(pstar*t)==lam
            all_ok=True
            for i,s0 in enumerate(s):
                step=s0 if mask&(1<<i) else pstar*s0
                nu=floor(pstar*t/step)
                eligible=0
                for h in range(nu-pstar*Z-1,nu+pstar*Z+2):
                    if abs(pstar*t-h*step)>pstar*Z:
                        continue
                    r=lam-h*step
                    assert abs(r)<=pstar*Z+1 and (lam-r)%s0==0
                    if not mask&(1<<i):
                        assert (r-lam)%pstar==0
                    if abs(lam)>pstar*Z+1:
                        assert lam-r
                        noncentral+=1
                    else:
                        central+=1
                    residues+=1
                    eligible+=1
                all_ok &= bool(eligible)
                if mask&(1<<i):
                    assert eligible<=2*pstar*Z+3
                else:
                    assert eligible<=2*Z+3
assert (roots,residues,central,noncentral)==(2592,180348,80202,100146)

for I,H,L,pstar,k in product((300,400),(100,120),(800,1200),(1,3,17),(0,2,3,4)):
    M=I**4; Z=F(I,H)
    pre=F(H**4*L,pstar**(k+1)*M)
    assert pre*(pstar*Z*M)==F(I*H**3*L,pstar**k)
    assert pre*(F(pstar*M,L)*(pstar*Z)**k*Z**(4-k))==I**4

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
main=err=hessian=-1
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S0=J+R
    C0=n+S0; H=P+I+S0+n-1; K=H+I
    X=2*I+K-C0; Y=C0
    base=C0+n/2-(2*n+2*I+S0)
    main=max(main,base+(I+3*H+F(".785000"))/2)
    err=max(err,base+(J+4*I)/2)
    hessian=max(hessian,base+I+H+F(".615000")/2+F(".615000")-min(X,Y))
assert len(C)==128
assert (main,err,hessian)==tuple(map(F,("-.003700","-.098725","-.004795")))
print(roots,residues,central,noncentral,len(C),(main,err,hessian))
