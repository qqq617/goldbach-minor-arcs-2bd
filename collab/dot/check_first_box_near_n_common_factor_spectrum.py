"""Finite checks only; the character bounds and LS are analytic inputs."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

quotients = forbidden = 0
for u,d,h,A,D,ell in product(range(2,24),range(-9,10),range(-7,8),(2,3),(5,7),range(1,8)):
    if not d or not h or gcd(u,A*D*ell)>1:
        continue
    lhs = (ell*D*h-A*d)%u == 0
    q = gcd(u,d)
    if gcd(u,h)!=q:
        assert not lhs
        forbidden += 1
        continue
    U = u//q
    assert gcd(d//q,U)==gcd(h//q,U)==1
    assert lhs == ((ell*D*(h//q)-A*(d//q))%U==0)
    if U>1:
        t = A*(d//q)*pow(h//q,-1,U)*pow(D,-1,U) % U
        assert lhs == (ell%U==t)
    quotients += 1

edges = tuple(combinations(range(4),2))
pairings=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
counts = {"pair":0,"connected":0}
for n in range(7):
    for E in combinations(edges,n):
        adjacency = [set() for _ in range(4)]
        for a,b in E:
            adjacency[a].add(b)
            adjacency[b].add(a)
        pair_ok = any(all(edge in pairing for edge in E) for pairing in pairings)
        connected_3 = any(len(current)>=2 for current in adjacency)
        assert pair_ok ^ connected_3
        counts["pair" if pair_ok else "connected"]+=1

Bmin,Bend,delta=F(".2895"),F(".29010"),F(".0025")
corners=product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                (F(".5624"),F(".5625")))
worst=[F(-1)]*6
for z,s,q in corners:
    f,h,v=z+s-q,z+s+q-1,1-z-q
    k=h+2*s
    p=z-f
    T0=2*z+4*s+2*v
    # Wide near-N band; multiply all raw prefactors and rectangle sides.
    Vrect=(k-Bmin)+(3*s-Bmin)
    Eprincipal=(z+p)+Vrect+3*v-T0
    Ezero=p+Bmin+Vrect+3*v-T0
    Econnected=(z+p)+Vrect+2*v+2*delta-T0
    Enonprin=(z+p/2)+(2*s-z)+Vrect+2*v-T0
    ER=(k-Bend)+(3*s-Bend)
    Eend=(z+p/2)+(2*s-z)+ER+2*v-T0
    Eideal=(z+p/2)+z+ER+2*v-T0
    assert Eprincipal==s-z+q-2*Bmin
    assert Ezero==s-2*z+q-Bmin
    assert Econnected==s+2*q-1+2*delta-2*Bmin
    assert Enonprin==F(3,2)*q+F(7,2)*s-z-1-2*Bmin
    assert Vrect>2*s and ER>2*s
    ob=[Eprincipal,Ezero,Econnected,Enonprin,Eend,Eideal]
    worst=[max(a,b) for a,b in zip(worst,ob)]
assert worst==[F("-.006265"),F("-.006715"),F("-.148815"),F(".0254475"),
              F(".0242475"),F(".0038775")]
print(f"{quotients} exact quotient congruences; {forbidden} impossible gcd-mismatch checks")
print(f"{counts['pair']} pairable graphs; {counts['connected']} larger-component graphs")
print("Worst exponents: "+", ".join(str(float(x)) for x in worst))
