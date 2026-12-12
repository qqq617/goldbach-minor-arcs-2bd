"""Rational coefficients of the small holomorphic tests and scale bounds in 299."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from check_296 import run_lean


def bessel_test():
    def series(j, r=6):
        return {j+2*k: Q((-1)**k, 2**(j+2*k)*factorial(k)*factorial(j+k))
                for k in range(r+1)}
    trials = 0
    for j,v in product(range(1,26,2), repeat=2):
        coef = {}
        for h,b1 in series(j).items():
            for k,b2 in series(v).items():
                coef[h+k] = coef.get(h+k,0)+2*j*b1*b2
        assert min(coef) == j+v >= 2
        assert coef[j+v] == Q(2*j,2**(j+v)*factorial(j)*factorial(v))
        # The antiderivative of the Wronskian has no boundary at zero.
        assert (j != v and (j-v) % 2 == 0) or 2*j*Q(1,2*v) == 1
        trials += 1
    print("odd orders, leading coefficients:", trials)


def check():
    count = 0
    for q,v,h,drop in product(map(Q,(0,1,5,31,128)), map(Q,(0,1,3,5,9,13,64)),
                              map(Q,(0,1,9)), map(Q,(0,"1/7","2/3",1))):
        n = (1-drop)*3*(q+2*v)/2
        bound = max(q+7*v/2,3*q/4+11*v)
        for z in (-q/4-12,-q/4,-q/8,Q(0),v,2*h,10*q):
            if z <= -q/4:
                assert 2*z+max(q,n) <= q+3*v <= bound
                assert 25*z/32+max(q,3*(n-q)/2) <= max(q,3*q/4+9*v/2) <= bound
            if -q/4 <= z <= 0:
                assert 25*z/32+3*(n-q-z)/2 <= 119*q/128+9*v/2 <= bound
            if z <= 0:
                assert 10*z+3*(n-q-z)/2 <= 3*(n-q)/2
            if z >= 0:
                assert 7*h/2-z+3*(n-q-z)/2+3*max(z,2*h)/2 <= 13*h/2+3*(n-q)/2-z
                assert 7*v/2-z+max(n-q,q+z) <= bound
                assert 13*v/2+3*(n-q)/2 <= 3*q/4+11*v
            count += 1
    print("scales:", count)


if __name__ == "__main__":
    bessel_test()
    check()
    run_lean(299, "WeightTwoSixth")
