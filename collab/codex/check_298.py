"""Exact endpoints for the lower product and complementary triple."""
from fractions import Fraction as Q
from itertools import product
from check_296 import run_lean


def vertices(*rows):
    return product(*[tuple(map(Q, r)) for r in rows])


def inequalities(n,b,e,t,six=False):
    loss = (Q(7,192) + Q(2,3)*max(Q(0),Q(1,4)-t) if six else
            Q(7,128) + max(Q(0),Q(1,4)-t)/2)
    return (Q(3,2)*(n+e)-1,3*n-b+2*e-1-t,n+e+Q(3,2)*t-1+loss)


def check():
    for six, N, E, S, cut, target in (
            (False,(".43359375",".5"),(0,"1/16"),(".1336",".25"),Q(".192"),"-1/2000"),
            (True,(".50",".5255"),(0,".05052"),("1/6",".2583"),Q(".206"),"-7/100000")):
        values=[]
        for inside in (False,True):
            limits = (S[0],cut) if inside else (cut,S[1])
            for n,e,s in vertices(N,E,limits):
                b = 1-n-Q(".00002") if six else Q(111,256)
                values.append(inequalities(n,b,e,s+e if inside else s,six))
        maxima = tuple(map(max,zip(*values)))
        assert all(isinstance(v,Q) for row in values for v in row)
        assert max(maxima) <= Q(target)
        if six:
            assert maxima[2] == -Q(43,600000)
        print("sixth" if six else "fourth",len(values),*[str(m) for m in maxima])


if __name__ == "__main__":
    check()
    run_lean(298, "LowerHalfProducts")
