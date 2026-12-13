"""Affine exponent checks only for 416."""

from fractions import Fraction as Q
from itertools import product, combinations_with_replacement


def exps():
    for xyz in combinations_with_replacement([22999,23001],3):
        for pev in product((49999,50000),(6249,6250),(0,510),(0,1)):
            x,y,z,p,e,g=[Q(n,100000) for n in xyz+pev[:3]]
            u = (Q(153,10000)-3*g,Q(39,1000)-g)[pev[3]]
            v = 1-y-z
            w = v-x
            rho = e-g
            b = p+g+u
            q = p+e+u
            f = v-b
            h = q+v+rho-1
            same = h/2+f+Q(7,64)-x
            distinct = v+rho+3*x/2-1+Q(1,4)+f/4-x
            assert Q(1,4)+f/4-x > 0
            yield (f,h,q,2*f+h-x,2*h-q,10*x-27*h,same,distinct,3*(v+rho)/2-1,x-h)

def finite():
    rows = list(exps())
    assert len(rows) == 64
    cols = list(zip(*rows))
    lo = [min(v) for v in cols]
    hi = [max(v) for v in cols]
    assert [lo[0],lo[1],lo[9]] == [Q(s) for s in ('.00098','.15985','.02597')]
    assert hi[:9] == [Q(s) for s in (
        '.03493','.20402','.6015','-.00022','-.19346','-2.01585',
        '-.00573','-.0263025','-.09622')]
    print(len(rows), 'vertices. Maxima:', [float(v) for v in hi])


if __name__ == '__main__':
    finite()
