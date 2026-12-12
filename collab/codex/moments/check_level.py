"""Exact arithmetic checks for 005–006, with a separate numerical contour check.

All integer and rational calculations use only the Python standard library.
The numerical check concerns the Cauchy kernel after the Wronskian step.
"""
from cmath import exp
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import pi
from check_moments import factors, prime


def trace_powers(two_cos, d):
    """Euler coefficients and cos(j theta), where two_cos = 2 cos(theta)."""
    a = [Q(1), two_cos]
    b = [Q(1), two_cos/2]
    for _ in range(2, d+1):
        a.append(two_cos*a[-1]-a[-2])
        b.append(two_cos*b[-1]-b[-2])
    return a, b


def gram(ct):
    for p, angle in product([2, 3, 5, 7, 11, 13], [Q(2), Q(0), Q(-2), Q(6,5), Q(-4,7)]):
        assert prime(p)
        pp = Q(p)
        b = 1/pp
        tau, cosine = trace_powers(angle, 22)
        rho = [Q(1), angle/(pp+1)]
        for j in range(2, 9):
            rho.append((tau[j]-b*tau[j-2]) / ((1+b)*pp**j))
        # V_i = p^{-i/2} E(p^i z), divided by the common square root of the index.
        expected = [[rho[abs(i-j)]*b**min(i,j) for j in range(9)] for i in range(9)]
        for a in range(1, 9):
            for i, j in product(range(a+1), repeat=2):
                g = Q(0)
                for k in range(a+1):
                    mult = (p-1)*p**(min(k,a-k)-1) if 0 < k < a else 1
                    amp = max(a-2*k, 0) + min(i,k) - i + min(j,k) - j
                    ph = abs(2*min(i,k)-i-2*min(j,k)+j)
                    g += mult*pp**amp*cosine[ph]
                assert g/(pp**a*(1+b)) == expected[i][j]
                ct["principal cusp Gram entries"] += 1
        rows = [{0:Q(1)}, {1:Q(1), 0:-rho[1]}]
        rows.extend({j:Q(1),j-1:-angle*b,j-2:b*b} for j in range(2,9))
        norms = [Q(1)]
        norms.append(b*(1-angle**2*pp/(pp+1)**2))
        norms.extend(b**(j-1)*(1-b*b)*norms[1] for j in range(2,9))
        for i, j in product(range(9), repeat=2):
            value = sum(r*s*expected[u][v] for u,r in rows[i].items() for v,s in rows[j].items())
            assert value == (norms[i] if i == j else 0)
            ct["Gram orthogonalization entries"] += 1
        for u, v in product(range(6),repeat=2):
            def val(index, deg):
                return sum(r*tau[deg-l] for l,r in rows[index].items() if l <= deg)
            diag = [val(i,u)*val(i,v)/norms[i] for i in range(9)]
            kernel = [diag[0]] + [sum(diag[:j+1])/(1+b) for j in range(1,9)]
            diff = [x-y for x,y in zip(kernel, [Q(0)]+kernel)]
            assert all(not x for x in diff[3+min(u,v):])
            assert all(sum(diff[:j+1]) == kernel[j] for j in range(9))
            if u == v == 0:
                assert abs(diff[1]) <= 40*b and abs(diff[2]) <= 40*b*b
            ct["local first differences"] += 1


def hecke_products(ct):
    def expand(exponents):
        c = Counter({0:1})
        for r in exponents:
            out = Counter()
            for d, mult in c.items():
                for i in range(min(d,r)+1):
                    out[d+r-2*i] += mult
            c = out
        return c

    for k in (3,4):
        for a in product(range(5), repeat=k):
            c = expand(a)
            assert all(z <= sum(a) and (sum(a)-z) % 2 == 0 for z in c)
            for x in [Q(2),Q(-9,5),Q(1,3),Q(11,4)]:
                t, _ = trace_powers(x, sum(a))
                y = Q(1)
                for d in a:
                    y *= t[d]
                assert y == sum(t[z]*mult for z,mult in c.items())
                if sum(a) <= 2:
                    for w in (Q(0),Q(-3,5),Q(7,3)):
                        diff = sum(w**z*t[z]*m for z,m in c.items()) - w**sum(a)*y
                        assert diff == (1-w*w if a.count(1)==2 else 0)
                        ct["degree two Euler corrections"] += 1
                ct["higher Hecke products"] += 1


def budgets(ct):
    for n,y,w in product((Q(231,1000),Q(6,25),Q(1,4)),
                         (Q(3,8),Q(31,80),Q(2,5),Q(422,1000)),
                         (Q(111,256),Q(5151,10000),Q(27,50),Q(9,16))):
        assert y+w-1 <= -Q(31,2000)
        assert w-y-n <= -Q(87,2000)
        for k,bk in [(3,Q(29,20)),(4,Q(19,10))]:
            M = n+y+w-1
            loss = (2*Q(7,64)+(k-1)*(Q(1,2)-2*n)+max(0,bk*(k*M-2*n)-2*n))/k
            val = loss + 3*n+w-y-1
            if k == 3:
                assert val <= 5*n/3-y-Q(1,32)
                if y >= Q(31,80):
                    assert val <= -Q(1,480)
            else:
                assert val <= max(3*n/2-y-Q(1,128),39*n/20+9*y/10-Q(537,640))
                if y <= Q(31,80):
                    assert val <= -Q(9,3200)
            ct["006 rational bounds"] += 1
    assert Q(5,24)+Q(7,64)/12 == Q(167,768) < Q(9,40)


def numerical_contour(ct):
    def h(z):
        return exp(-z*z)*(1+4*z*z)*(1+4*z*z/9)
    for r in (0, .2, 1.7, 3.1, .07j, 7j/64):
        for shift in (.19,.25,.375):
            delta = 1/128
            val = 0j
            for i in range(-12*128,12*128+1):
                t = delta*i - 1j*shift
                val += delta*t*h(t)/(t*t-r*r)/(1j*pi)
            assert abs(val-h(r)) < 2e-12
            ct["numerical contour residues"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    counts = Counter()
    for fn in (gram, hecke_products, budgets, numerical_contour):
        fn(counts)
    for name, count in counts.items():
        assert count > 0
        print(name, count)
