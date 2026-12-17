"""Exact h-return, CRT theta-average and surviving lift diagonal checks."""
from fractions import Fraction as F
from itertools import product

lifts=diag=phases=0
u,R,pe,qe=5,19,17,23
De=pe*qe
for shared,other in ((13,11),(11,13)):
    D=shared*other
    for a,b,ga,eta in product(range(-3,4),range(-15,16),
                              range(-(shared//2),shared//2+1),
                              range(-(shared//2),shared//2+1)):
        n1=shared*a+other*ga
        m=shared*b+De*(eta-ga)
        n2=F(m+De*ga,shared)
        lam1=F(ga,shared)+F(a,other)
        lam2=F(eta,shared)+F(b,De)
        cross=De*n1-other*(m+De*ga)
        assert lam1==F(n1,D) and lam2==n2/De
        assert lam1-lam2==F(cross,D*De)
        if cross%R:
            continue
        V=cross//R
        assert (De*shared*a-R*V)%other==0
        assert m==(De*shared*a-R*V)//other
        assert (R*V*pow(D*pe,-1,qe)+b*pow(pe,-1,qe))%qe==0
        for U in range(u):
            real=F(U*n1,u*D)
            residue=F(U*a*pow(u,-1,other),other)+F(U*ga*pow(u,-1,shared),shared)
            assert (real-residue-F(U*n1*pow(D,-1,u),u)).denominator==1
            phases+=1
        if not V:
            assert a==b==0 and ga==eta
            if ga and ga%u:
                diag+=1  # nonzero surviving Fourier diagonal, not physical origin
        lifts+=1

cc=u*R
avg=0
for q in (11,13,29):
    for hp,gamma in product(range(-37,38),range(q)):
        X=pe*hp%cc
        k=(pe*hp-X)//cc
        phase=F(X*gamma*pow(q,-1,cc),cc)-F(gamma*pe*hp,cc*q)
        rhs=-F(gamma*(X*pow(cc,-1,q)+k),q)
        assert (phase-rhs).denominator==1
        assert (X*pow(cc,-1,q)+k)%q==0 if hp%q==0 else (X*pow(cc,-1,q)+k)%q!=0
        avg+=1

cost=[]
for z,s,Q in product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))):
    h=z+s+Q-1
    cost.append((s-z, (s-z)+z-s-h+F(".0081"), 2*h-2*s))
assert tuple(map(max,zip(*cost)))==(F(".010235"),F("-.14414"),F("-.29490"))
assert diag>0
print(lifts,"exact integral-lift returns;",phases,"left phases;",avg,
      "physical selector phases;",diag,"nonzero diagonal configurations")
