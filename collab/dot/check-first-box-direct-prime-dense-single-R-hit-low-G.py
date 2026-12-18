from fractions import Fraction as F
from itertools import product
from math import gcd


def check_frame():
    frame = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625")))
    alpha, small = F(".018"), F(".0044")
    rows = []
    for x, y, d, z in product(*frame):
        c = x+y+d
        f, h = c-z, c+z-1
        for r in (x,d):
            dual = r+2*y-c
            assert dual > 0 and r-dual > F(".089") and y-dual > F(".149")
            assert c-r > y
        assert y-h>0 and y-h-alpha>0
        rows.append((F(3,2)*d+2*y+h-1, F(3,2)*x+2*y+h-1,
                     2*f+h-y-2*small, 2*f+h-y, 2*f-2*y-2*small))
    m = tuple(map(max, zip(*rows)))
    assert m == tuple(map(F, ("-.007150", "-.082165", "-.000770",
                              ".008030", "-.433380")))
    return len(rows), m


def check_transforms():
    ccrt = mlocal = dual_zero = returns = empty_pole = 0
    for r,E,s,t,a,A in ((5,7,11,13,2,17),(7,11,17,19,3,23)):
        R, Q = r*E, r*s*t
        assert gcd(a*A*E,Q)==1
        for m, js, jt in product(range(1,12),(-2,-1,0,1),(-1,0,1,2)):
            ls,lt = a*m+R*js, a*m-R*jt
            if m % r == 0 or ls % s == 0 or lt % t == 0:
                empty_pole += 1
                continue
            cr = A*pow(m,-1,r)%r
            cs = a*A*pow(ls,-1,s)%s
            ct = a*A*pow(lt,-1,t)%t
            c0 = (cr*s*t*pow(s*t,-1,r)+cs*r*t*pow(r*t,-1,s)+
                  ct*r*s*pow(r*s,-1,t))
            for nu in range(0,18):
                C = (nu*A*(s*t)*pow(m*s*t,-1,r) +
                     nu*a*A*(r*t)*pow(ls*r*t,-1,s) +
                     nu*a*A*(r*s)*pow(lt*r*s,-1,t))
                assert (nu*c0-C) % Q == 0
                ccrt += 1
                if gcd(nu,Q)!=1:
                    dual_zero += 1
                    continue
                for p, other, j, sg in ((s,t,js,1),(t,s,jt,-1)):
                    l = a*m+sg*R*j
                    B = nu*a*A*pow(r*other,-1,p)%p
                    assert B
                    for mu in range(-3,4):
                        u = mu*pow(r*other,-1,p)
                        before = B*pow(l,-1,p)+u*m
                        after = (B*pow(l,-1,p)+u*pow(a,-1,p)*l
                                 -sg*mu*E*j*pow(a*other,-1,p))
                        assert (before-after)%p == 0
                        mlocal += 1
        for mu,h,hp in product(range(-10,11),range(-3,4),range(-3,4)):
            J = a*(h*t-hp*s)
            if max(2*abs(J),2*abs(mu*E))>=s*t:
                continue
            both = ((a*t*h+mu*E)%s==0 and (a*s*hp-mu*E)%t==0)
            assert both == (J == -mu*E)
            returns += int(both)
    assert returns > 2
    return ccrt, mlocal, dual_zero, empty_pole, returns


def check_positive_cells():
    found = 0
    for r,E,s,a,A in ((5,7,11,2,17),(7,11,17,3,23)):
        R = r*E
        for m,c in product(range(r*s),repeat=2):
            if (c*m-A)%r:
                continue
            hits = 0
            for j in (-2,-1,1,2):
                v = (a*m+R*j)%s
                if not v:
                    continue
                root = a*A*pow(v,-1,s)%s
                assert root
                B = int(c%s==root)-F(1,s)
                assert (c%s!=0)*B == B+F(int(c%s==0),s)
                hits += c%s==root
                found += 1
            assert hits <= 1
    return found


if __name__ == "__main__":
    n,m = check_frame()
    print(f"{n} exact corners: {', '.join(f'{x:.6f}' for x in map(float,m))}")
    print("c CRT, affine m cells, local zero modes, omitted poles, actual digit lifts:",
          *check_transforms())
    print(check_positive_cells(), "positive same-mark/r-hit unit-correction cells")
