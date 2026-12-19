from fractions import Fraction as F
from itertools import product

def crt(a,b,U,p):
    return a%U if p==1 else (a+U*((b-a)*pow(U,-1,p)%p))%(U*p)
def minor(A,B): return A[0]*B[1]-A[1]*B[0]
def nearest(q,u,C):
    h=((C-u)/q).__floor__()
    return min((u+h*q,u+(h+1)*q),key=lambda y:abs(y-C))

tags=centers=maps=shared=shift_cross=0
for p,U,V in ((1,5,7),(3,5,7),(5,7,11)):
    P=U*V
    N=p*P
    Q,Qp=p*U,p*V
    for Z,w,z,zp in product((1,3),(0,1,-2),(-1,0,1),(1,2)):
        if p>1 and (z-zp)%p==0: continue
        R=(P-Z*w,-Z)
        X=(w,1)
        assert minor(R,X)==P
        if p==1:
            La=Lb=(0,0)
        else:
            La=tuple((-(ri+zp*xi)*pow(z-zp,-1,p))%p for ri,xi in zip(R,X))
            Lb=tuple((xi-la)%p for xi,la in zip(X,La))
            assert minor(La,Lb)%p
        nr=pow(N,-1,4)
        for ss,tt,l,v,A0 in product((-19,-7,0,13,71),(-31,0,12,43),(-2,0,2),(-1,1),(-1,1,3)):
            T=tuple(xi*(l+ss)+ri*v for xi,ri in zip(X,R))
            P1=tuple(crt(t,la*(l+ss-z*v),U,p) for t,la in zip(T,La))
            P2=tuple(crt(xi*tt,lb*tt,V,p) for xi,lb in zip(X,Lb))
            right_2=tuple(F(a*pow(U,-1,Qp),Qp)%1 for a in P2)
            theta=tuple((F(A0*xi*nr,4)+v2)%1 for xi,v2 in zip(X,right_2))
            yc=tuple(-Q*a for a in theta)
            y=tuple(nearest(Q,(a*pow(V,-1,Q))%Q,cc) for a,cc in zip(P1,yc))
            assert all((V*yi-a)%Q==0 and abs(yi-cc)<=F(Q,2) for yi,a,cc in zip(y,P1,yc))
            k=tuple((t-V*yi)//U for t,yi in zip(T,y))
            kc=tuple(F(xi*ss,U)-F(V,U)*cc for xi,cc in zip(X,yc))
            assert all(F(ki)-ci==F(xi*l+ri*v,U)-F(V,U)*(yi-cc)
                       for ki,ci,xi,ri,yi,cc in zip(k,kc,X,R,y,yc))
            assert minor(R,y)%U==minor(X,y)%U==0
            assert minor(R,k)%V==minor(X,k)%V==0
            centers+=4
            if p>1:
                assert all((V*yi-la*(l+ss-z*v))%p==0 for yi,la in zip(y,La))
                assert all((U*ki-lb*(l+ss-zp*v))%p==0 for ki,lb in zip(k,Lb))
                shared+=4
            for w,M,O,rangle in ((y,U,V,zp),(k,V,U,z)):
                rh=-minor(R,w)//M
                xi=minor(X,w)//M
                assert (rh-Z*xi)%O==0 and (rh-rangle*xi)%p==0
                maps+=1
            # Changing first artificial representative by Q shifts k by
            # a full opposite-product multiple and leaves homogeneous gates.
            k2=tuple(ki+xi*p for ki,xi in zip(k,X))
            assert minor(R,k2)%V==minor(X,k2)%V==0 and minor(Lb,k2)%p==0
            shift_cross+=1
            tags+=1
print(dict(real_affine_centers=centers,tag_rows=tags,shared_lines=shared,
           opposite_maps=maps,representative_shifts=shift_cross))
