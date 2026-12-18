from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",".49995 .50000",".06245 .06250"))
th=F(7,64); best={}
for x,y,d,p,e in product(*frame):
    N=x+y;B=p+e-d;J=1-N-B;H=2*d-J;F0=N-B;X=F0+d
    assert 0<F0<d and 3*d>F(1,2)
    base=2*d+H+F0/2-N
    vals={
      "packet denominator error":base-d+th-(1-2*th)*d,
      "unit-model correction":base-d+th-d/2,
      "original low x":H-B+d/2+th-F(".070")*(F(1,2)-th),
      "actual high dual":H-B+d/2+th/2+max(F(0),2*F0-d+F(".140"))/4,
      "original pooled without Voronoi":H-B+d/2+th,
      "right small-arch plateau":th*(H+2*d)-H/2
    }
    for k,v in vals.items():best[k]=max(best.get(k,v),v)
assert tuple(best.values())==tuple(map(F,(
 "-.060471875","-.004205","-.00771875","-.0261975",".019625","-.023522890625")))
for k,v in best.items(): print(k,f"{float(v):.12f}",v)

def mul(A,B):
    return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],
            A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def adj(A):return A[3],-A[1],-A[2],A[0]

cases=vertical=cosets=0
for M0,q in product((1,6,10,14,15,21,30,42,70),range(1,24)):
    f=gcd(M0,q);M=M0//f
    if gcd(M,q)!=1:continue
    mats=[]
    for a in range(q):
        if gcd(a,q)!=1:continue
        u=pow(a*M,-1,q) if q>1 else 0
        b=(a*u*M-1)//q
        mat=(a*M,b,q*M,u*M)
        assert mat[0]*mat[3]-mat[1]*mat[2]==M and (q*M)%M0==0
        for y in (F(1,7),F(2,3),F(5,2)):
            X=-F(u,q);Y=1/(q*q*M*y)
            A,B,C,D=mat
            den=(C*X+D)**2+(C*Y)**2
            real=((A*X+B)*(C*X+D)+(A*Y)*(C*Y))/den
            imag=(A*D-B*C)*Y/den
            assert (real,imag)==(F(a,q),y)
            vertical+=1
        if mats:
            z=mul(mat,adj(mats[-1]))
            assert all(v%M==0 for v in z) and z[2]%(M*M0)==0
            cosets+=1
        mats.append(mat)
        cases+=1

D=7;P=13;Pp=17;Rp=19
labels={}
for r in (23,29,31,37):
    for a,b in product((-4,-3,-1,1,2,4),repeat=2):
        n=a*Pp*Rp-b*P*r
        assert 2*abs(b*r)<Pp*Rp and abs(b)<r
        assert n and n not in labels
        labels[n]=(r,a,b)

# Actual old-auxiliary denominator quotient and chirp scaling, independently.
dual=0
for S,Rp,a,g,d1,df,x in product((15,35),(11,13),(2,3,5),(1,4,6),(1,2,3),(1,2,3),(F(1,4),F(1,2),F(1))):
    if (a*g)%(d1*df) or gcd(d1,df)>1 or gcd(a*g,S*Rp)>1:continue
    qa=a*g//d1;B0=S*Rp; m0=B0*df
    assert gcd(qa,m0)==df and m0//gcd(qa,m0)==B0
    R=S;F0=max(a*g,40);K0=F0*R;K=x*K0;X=K/d1
    V=B0*qa*qa/X;G=K/(a*g*R);rho=F(a*g,F0)
    assert V*max(1,G*G)==F(B0*F0,R*d1)*max(rho*rho/x,x)
    dual+=1

# Gamma arguments pair by conjugation on Re z=1/2, real or imaginary spectrum.
gamm=0
for u,t,delta in product((F(-7,3),F(0),F(2,5)),(F(0),F(1,17),F(3,2)),(0,1)):
    for exceptional in (True,False):
        if exceptional:
            top=[(F(1,4)+F(delta,2)+sgn*t/2,u/2) for sgn in (-1,1)]
            bottom=[(F(1,4)+F(delta,2)+sgn*t/2,-u/2) for sgn in (-1,1)]
        else:
            top=[(F(1,4)+F(delta,2),(u+sgn*t)/2) for sgn in (-1,1)]
            bottom=[(F(1,4)+F(delta,2),(-u+sgn*t)/2) for sgn in (-1,1)]
        assert sorted(bottom)==sorted((a,-b) for a,b in top)
        gamm+=1
print("cusp matrices",cases,"vertical points",vertical,"same-coset checks",cosets,
      "disjoint n labels",len(labels),"auxiliary dual scaling",dual,"Gamma conjugations",gamm)
