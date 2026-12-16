"""Finite checks for the shared-right affine Gram chart and normalizations."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

u,p,q,s=7,11,13,17
R=q*s
rng=Random(20261216)
phase=chart=nonzero=0
for A,m,h,t in product((2,3,5),(1,2,3),range(1,u),range(1,u)):
    xi0=A*m*t*pow(h,-1,u)%u
    ap=xi0*pow(u,-1,p)%p
    M=(xi0-u*ap)//p
    assert p*M==xi0-u*ap and (M*p-xi0)%u==0
    beta=F(M,u)
    betaR=M*pow(u,-1,R)%R
    for nuj in range(-p+1,p):
        a=(beta-betaR)*nuj/R
        b=F(A*m*t*nuj*pow(h*p*R,-1,u),u)
        assert (a-b).denominator==1
        phase+=1
        if nuj:
            for k in range(-15,16):
                assert A*m*nuj-h*p*R*k!=0
    for _ in range(10):
        b,j,v=rng.randrange(-35,35),rng.randrange(-30,30),rng.randrange(-p//2,p//2)
        if b%p==0:
            continue
        jj=b*v-ap+p*j
        xi=xi0+u*jj
        assert (xi-u*b*v)%p==0
        if gcd(b,q)==1:
            original=xi*pow(u*b,-1,q)%q
            z=(j+M*pow(u,-1,q))*pow(b,-1,q)%q
            assert original==(v+p*z)%q
        chart+=1

for nub,nuj,v,w in product(range(-35,36),range(-p+1,p),range(-p//2,p//2),range(-2,3)):
    if nub and nuj and abs(w-v)<p:
        assert nuj*(w-v)+p*nub!=0
        nonzero+=1

# A fixed conditional v leaves the q mean zero when P_q has acted.
def centered(table,i):
    ret={}
    for v,w in table:
        if i==0:
            avg=sum(table[a,w] for a in range(p))/p
        else:
            avg=sum(table[v,a] for a in range(q))/q
        ret[v,w]=table[v,w]-avg
    return ret
table={(v,w):F(2*v-3*w+1,5)*(abs(v-w)<=1) for v,w in product(range(p),range(q))}
projected=centered(centered(table,0),1)
assert all(sum(projected[v,w] for w in range(q))==0 for v in range(p))
assert all(sum(projected[v,w] for v in range(p))==0 for w in range(q))

# Positive enlargement bounds the cross part only from above once
# the removed diagonal error is explicitly restored.
for it in range(40):
    unit,extended,diag_unit,diag_all=0,0,0,0
    for b in range(1,60):
        vals=[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(4)]
        all_mass=abs(sum(vals))**2
        all_diag=sum(abs(z)**2 for z in vals)
        extended+=all_mass
        diag_all+=all_diag
        if b%p:
            unit+=all_mass
            diag_unit+=all_diag
    assert unit-diag_unit<=extended-diag_all+(diag_all-diag_unit)+1e-10

beta=F(".2895")
worst=[F(-1)]*3
for z,s,q0 in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                      (F(".5624"),F(".5625"))):
    f,h,v=z+s-q0,z+s+q0-1,1-z-q0
    assert 2*s-beta-v<s  # dual nu_j shorter than p
    assert beta+v>s     # conditioned physical j' longer than q
    e0=2*h-f-beta
    e1=s-2*beta
    ed=F(".032")-s
    worst=[max(a,b) for a,b in zip(worst,(e0,e1,ed))]
assert worst==[F("-.011765"),F("-.278815"),F("-.26789")]
print(f"{phase} exact reciprocal phases, {chart} conditioned affine locks, {nonzero} nonzero divisor checks")
print("Worst zero transverse / nonzero transverse / extra diagonal: "
      +", ".join(str(float(z)) for z in worst))
