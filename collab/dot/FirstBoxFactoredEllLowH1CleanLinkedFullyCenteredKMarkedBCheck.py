#!/usr/bin/env python3
"""Shifted fractional K bins, collision readbacks, and original corners."""
from fractions import Fraction as F
from itertools import product
def main():
    ni=no=nb=0
    S,K=103,10
    primes=(97,101,103,107)
    for b,p,r,alpha in product((-37,-31,29,41),primes,primes,(F(-1,3),F(0),F(2,5),F(5,7))):
        B=abs(b)
        hits=lambda prime:[k for k in range(-110,111) if k%prime and abs(F(k,prime)-alpha)<=F(K,S)/2]
        for k in hits(p):
            for z,y in product(range(-2,3),repeat=2):
                chirp=F(y*19+z,19*b)
                assert F(k,p)*chirp==alpha*chirp+(F(k,p)-alpha)*chirp
                ni+=1
            for kp in hits(r):
                diff=k*r-kp*p
                assert abs(diff)<=F(K*p*r,S)
                if diff%B:continue
                if p==r: assert k==kp;nb+=1;continue
                D=diff//b
                assert D and D%p and D%r
                assert (p+b*D*pow(kp,-1,r))%r==0
                no+=1
    ex=max((F(q)-F(n)-F(B))/2 for q,n,B in
           product((".5624",".5625"),(".28995",".29005"),(".2899",".2903")))
    assert ex==F('-.008675')
    print("factor, unequal collision, equal prime",ni,no,nb,"normalized",ex)
if __name__=='__main__':main()
