"""Finite checks for the deleted first-line slope, not an analytic proof."""
from fractions import Fraction as F
from itertools import product


def cycle(a, b):
    p = len(a)
    c = [0] * p
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i+j) % p] += x*y
    return c


def hist(p, vals):
    out = [0] * p
    for exponent, coefficient in vals:
        out[exponent % p] += coefficient
    return out


def eq_cyclo(a, b):
    assert len({x-y for x, y in zip(a, b)}) == 1, (a, b)


def finite():
    raw = untwisted = zero = 0
    for p in (3, 5, 7, 11):
        for r, s in product(range(1,p), range(p)):
            tau = s*pow(r,-1,p) % p
            B = [0 if v==tau else ((3*v+2*s+1)%7)+1 for v in range(p)]
            G = [0 if v==tau else ((5*v+2*r+2)%9)+1 for v in range(p)]
            assert sum(B) and sum(G)
            for arr in (B,G):
                a = hist(p, ((b*(tau-v),arr[v])
                             for b,v in product(range(p),repeat=2)))
                eq_cyclo(a,[0]*p)
                zero += 1
            direct = sum(B[a*pow(d,-1,p)%p]*G[(a+s)*pow((d+r)%p,-1,p)%p]
                         for d,a in product(range(1,p),range(p)) if (d+r)%p)
            assert direct == sum(B)*sum(G)-sum(b*g for b,g in zip(B,G))
            untwisted += 1
            if p > 7:
                continue
            beta = [hist(p, ((-b*v,B[v]) for v in range(p))) for b in range(p)]
            gamma = [hist(p, ((b*v,G[v]) for v in range(p))) for b in range(p)]
            pairs = [[cycle(beta[b],gamma[bp]) for bp in range(p)] for b in range(p)]
            for la,mu in product(range(p),repeat=2):
                lhs = hist(p, ((la*d+mu*a,p*B[a*pow(d,-1,p)%p]
                                *G[(a+s)*pow((d+r)%p,-1,p)%p])
                               for d,a in product(range(1,p),range(p)) if (d+r)%p))
                c = mu*r % p
                t = (la*r+s*mu) % p
                rhs = [0]*p
                for x,b in product(range(2,p),range(p)):
                    inv = pow(x-1,-1,p)
                    bp = (x*b+c*x*inv) % p
                    e = (tau*(b-bp)+t*inv) % p
                    for j,val in enumerate(pairs[b][bp]):
                        rhs[(e+j)%p] += val
                eq_cyclo(lhs,rhs)
                raw += 1
    return raw,untwisted,zero


def corners():
    patch = []
    diagnostic = []
    for z,s,q,g in product(map(F,('.28995','.29005')),
                           map(F,('.29989','.300185')),
                           map(F,('.5624','.5625')),
                           map(F,('.2895','.29010'))):
        h = z+s+q-1
        v = s-h
        d = h+2*s-g
        a = 3*s-g
        U = d+a
        P = q-s
        patch.append(((P-z)/2+U+v/2-4*s, P+U-z-4*s, P+U-z-4*s-v))
        const = z/4+U/2-s-v/2
        vals = (6*s-4*h, F(9,2)*s-3*h, d+2*v, d+s+2*v-z, 2*d-z)
        diagnostic.append(tuple(const+B/4 for B in vals))
    patch = tuple(max(col) for col in zip(*patch))
    diagnostic = tuple(max(col) for col in zip(*diagnostic))
    assert patch == tuple(map(F,('-.0662225','-.153815','-.301265'))), patch
    assert diagnostic == tuple(map(F,('.533475','.459089375','.42555875',
                                     '.4280925','.3952225'))), diagnostic
    return tuple(map(float,patch)),tuple(map(float,diagnostic))


if __name__=="__main__":
    print("twisted nonzero-mean, untwisted, deleted zero-projector:",finite())
    print("patch endpoint bounds and failed fixed-label diagnostics:",corners())
