#!/usr/bin/env python3
"""Rational frame and interval coverage checks; not an analytic spectral test."""
from fractions import Fraction as F
from itertools import product

A = F(".003350")
PAID_MIN = F(".003200")
FIRST_TOP = F(".046750")
SECOND_LOW = F(".040400")
SECOND_TOP = F(".083300")


def second_geometry():
    theta = F(7, 64)
    eta = F(".025000")
    corners = []
    for y,q,p,w in product(
            tuple(map(F, (".25995", ".26005"))),
            tuple(map(F, (".5624", ".5625"))),
            tuple(map(F, (".29989", ".300185"))),
            (SECOND_LOW, SECOND_TOP)):
        nu = y + w
        f = nu - p
        h = 2*q + f - 1
        sigma = q - p
        diag = 2*f + h-y
        ram = (2*h-q)/2 + eta/2
        same = (3*q+F(13,4)*f-F(7,4)-y/2)/2 + eta/2
        diff = (q+f+F(3,2)*y-1+max(0,F(1,4)+f/4-y))/2 + eta*theta/2
        interp = 10*y-27*h+27*eta
        corners.append((f, nu+sigma, 2*h-sigma-3*eta,
                        3*h-2*nu-3*eta, diag, ram, same, diff, interp))
        assert 0 < h < min(sigma,y)
        assert eta<h and h>y/4
        assert y/3 < y-h < F(3,5)*y
        assert f<min(sigma,y)
    ans = (min(row[0] for row in corners),) + tuple(
           max(row[i] for row in corners) for i in range(1,9))
    assert ans == tuple(map(F, (".000165", ".605960", "-.000690",
        "-.256320", "-.004670", "-.100290", "-.013140",
        "-.0002078125", "-.099555")))
    return len(corners), ans


def coverage():
    # An o(1) square-root-factor adjustment must fit these strict gaps.
    x_top = F(".15005")
    assert PAID_MIN < A
    assert 2*A < F(".027200")
    assert SECOND_LOW < FIRST_TOP
    assert x_top/2 < SECOND_TOP
    assert SECOND_LOW > PAID_MIN
    return A-PAID_MIN, FIRST_TOP-SECOND_LOW, SECOND_TOP-x_top/2


if __name__ == "__main__":
    print("second geometry exact corners:", second_geometry())
    print("cutoff/overlap margins:", coverage())
