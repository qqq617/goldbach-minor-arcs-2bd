"""Checks of small-index removal, Hecke splitting and the sparse mean bound."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from check_449 import divisors
from check_451 import units
from check_452 import mu


def lift():
    cnt=over=0
    for c in range(1,73):
        for b in divisors(c):
            m=c//b
            mult,rem=divmod(len(units(c)),len(units(m)))
            assert not rem and mult<=b
            for x,y in product(range(-1,4),range(0,5)):
                lhs=Counter(((u*x+pow(u,-1,c)*y)%m) for u in units(c))
                rhs=Counter(((u*x+pow(u,-1,m)*y)%m) for u in units(m))
                assert lhs==Counter({t:mult*z for t,z in rhs.items()})
                cnt+=1
                over+=mult>1
    print('lifted Kloosterman histograms',cnt,'nontrivial lifts',over)


def levels():
    cnt=0
    for s,t,a in [(35,143,2),(15,77,8),(35,143,9),(21,55,10)]:
        level=s*t*a
        for j,m in product(range(1,85),range(1,67)):
            lhs=Counter()
            if gcd(j,level)==1:
                for d in divisors(gcd(j,m)):lhs[j*m//d**2]+=1
            rhs=Counter()
            for d in divisors(gcd(j,m)):
                if gcd(d,level)>1 or gcd(j//d,s*t)>1:continue
                for b in divisors(gcd(j//d,a)):
                    rhs[b*(j//d//b)*(m//d)]+=mu(b)
            assert lhs==rhs
            cnt+=1
    print('unit-index expansions',cnt)


def costs():
    n=0
    for L in (4,9,16,22,31,53):
        S=L*L
        for X in range(1,L+1):
            for Y,G,R in product({1,X,(X+1)//2},{1,X},range(1,X+1)):
                if G>R:continue
                T=S*Y
                a=Q(Y**2,T)**2*(1+Q(G,Y))*(T*(1+Q(X,R*R))+X**2*R**2)
                b=Q(Y*Y*(Y+G),S)*(1+Q(X,R*R))+Q(Y*(Y+G)*X**2*R**2,S*S)
                assert a==b and b<=2*(Q(X,R)+Q(X*X*R,S))**2
                n+=1
    print('squared costs',n)


def finite():
    lift()
    levels()
    costs()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(453,'SparseMixedMoment')
