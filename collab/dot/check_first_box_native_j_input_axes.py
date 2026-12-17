"""Finite and rational audits for removing nonunit input axes from native J."""
from fractions import Fraction as F
from itertools import product


def finite():
    cases=0
    for u,r,ps in ((5,7,(2,3)),(7,11,(2,3,5)),(11,13,(2,3,5,7))):
        c=u*r
        for Q in (17,19,23):
            for k,p,x in product(range(1,c),ps,range(1,c)):
                if k%u and k%r:
                    continue
                assert not (k%u==0 and k%r==0)
                q,other=(u,r) if k%u==0 else (r,u)
                original=F(k*pow(p*Q,-1,c)*x,c)
                reduced=F((k//q)*pow(p*Q,-1,other)*x,other)
                assert (original-reduced).denominator==1
                gam=(k//q)*pow(Q,-1,other)%other
                assert gam*pow(p,-1,other)%other==k//q*pow(p*Q,-1,other)%other
                cases+=1
    return cases


def principal_r_frequencies():
    c=0
    for r in (7,11,13,17,19):
        for a1,a2,v in product((-3,-2,-1,1,2,3),(-3,-2,-1,1,2,3),
                                range(r+1,2*r)):
            W=[w for w in range(r+1,2*r) if (a1*w-a2*v)%r==0]
            assert len(W)<=1
            assert all(w%r==a2*v*pow(a1,-1,r)%r for w in W)
            c+=1
    return c


def corners():
    params=((F(".25995"),F(".26005")),(F(".29989"),F(".300185")),
            (F(".199815"),F(".20006")),(F(".06245"),F(".0625")),
            (F(0),F(".00262")),(F(".5624"),F(".5625")))
    rows=[]
    for y,vb,d,e,a,q in product(*params):
        S=vb+e
        R=e-a
        V=S-R
        C0=y+vb
        J=C0-d
        H=y+S+q-1
        aperture=3*V+H-e
        first=H+(R-S-e)/2
        assert V+H-e<C0 and aperture<2*C0
        unit_pr=R+2*V+2*H-2*C0
        axis_shape=R+aperture-2*C0
        assert axis_shape==e+S+H-2*y-2*R
        axis=max(R-y,R-vb,axis_shape)
        crossed_W=first+axis/4
        uc_np=max(-vb,aperture-2*y-2*vb)
        uc_pr=2*e+2*H-y-d-R
        assert uc_pr==y+J+R+2*V+2*H-3*C0
        rows.append((unit_pr,axis,crossed_W,uc_np,uc_pr))
    out=tuple(max(row[i] for row in rows) for i in range(5))
    assert out[0]<F("-.08") and out[1]==F("-.02934")
    assert out[2]<F("-.003") and out[3]<F("-.089") and out[4]==F("-.024275")
    print("unit principal / axes squared / crossed W / u-overlap NP / u-overlap P",
          *(float(z) for z in out))


if __name__=="__main__":
    print("exact one-factor axis routing cells",finite())
    print("large prime numerator pins",principal_r_frequencies())
    corners()
