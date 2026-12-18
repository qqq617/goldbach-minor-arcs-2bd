from fractions import Fraction as F
from itertools import product
from cmath import exp, pi
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
th=F(7,64); a=F(".018"); K=F(".030"); cost=F(".0026")
worst={}
for x,y,d,pi0,e in product(*frame):
    N=x+y; B=pi0+e-d; L=N-B; H=N+d+pi0+e-1; G=L-a; J=2*d-H
    E=a+2*H+F(1,2)+th+(G+J)/2-2*N-d
    rows={
      "each packet before explicit costs":E-(d-K)/2,
      "each packet after explicit costs":E-(d-K)/2+cost,
      "packet intersection after costs":E-d+K+cost,
      "input nonzero-c upper Jacobi relative":K+G-d/2,
      "input overlap end below both primes":F(".001")-L,
      "output mixed correlation relative":J-F(3,2)*d,
      "output fixed-r cusp before row-divisor gain":J-2*d,
    }
    for k,v in rows.items():worst[k]=max(worst.get(k,v),v)
for k,v in worst.items():
    assert v<0
    print(k,f"{float(v):.12f}",v)

# Normalization of the local eigenvectors and translated Jacobi correlations.
def characters(q):
    z=next(g for g in range(2,q) if len({pow(g,k,q) for k in range(q-1)})==q-1)
    logs={pow(z,k,q):k for k in range(q-1)}
    return [[0j]+[exp(2j*pi*j*logs[t]/(q-1)) for t in range(1,q)]
            for j in range(q-1)]

jac=comp=0
for q in (5,7,11,13,17,19):
    C=characters(q)
    for i,j,c in product(range(1,q-1),range(1,q-1),range(1,q)):
        J=sum(C[i][t]*C[j][(t+c)%q].conjugate() for t in range(q))
        assert abs(abs(J)**2-(1 if i==j else q))<1e-8
        jac+=1
    # Mixed additive completion finite checks; the proof uses Weil, not this test.
    for i,c,b in product(range(1,q-1),range(1,q),range(q)):
        T=sum(C[i][t]*C[i][(t+c)%q].conjugate()*exp(2j*pi*b*t/q)
              for t in range(q))
        if b==0: assert abs(T+1)<1e-8
        else: assert abs(T)<=3*q**.5+1e-8
        comp+=1
print("Jacobi and mixed finite cells",jac,comp)

# Check the input r'-residue affine equation for the actual upper action;
# across a short c interval each matching pair gives at most one residue.
locks=0
for p,q,a,r in ((11,2,3,13),(11,3,2,17),(13,2,3,19)):
    for g,gp in product(range(q,3*q+1,q),repeat=2):
        if gcd(a*g*a*gp*p*q,r)>1:continue
        residues=[]
        for c in range(r):
            # Upper n(c) moves [p q:ag] to [p q+c ag:ag].
            left=(p*q+c*a*g)*(a*gp)-(p*q)*(a*g)
            right=a*(p*q*(gp-g)+c*a*g*gp)
            assert left==right
            if left%r==0:residues.append(c)
        assert len(residues)==1
        locks+=1
print("one-translate residue locks",locks)

# The fixed-output r-line lower translate is the sole divisor restriction
# used in its arch overlap. Its absolute normalized correlation is
# indicator_{r|c}-1/(r+1) in the centered counting convention.
lower=0
for r,J,l in product((7,11,13,17),(9,23,42,57),(1,3,10,127)):
    c0=(l*J)//r
    mass=sum(abs(F(int(c%r==0))-F(1,r+1)) for c in range(-c0,c0+1))
    assert mass<=4*(1+F(l*J,r*r))
    lower+=1
print("lower cusp overlap cells",lower)
