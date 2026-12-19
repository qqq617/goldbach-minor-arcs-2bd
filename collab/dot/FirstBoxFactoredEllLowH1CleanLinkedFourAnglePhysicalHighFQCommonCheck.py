from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, sin, cos, tau

def beta(a, m):
    return pow(a, -1, m)

P = 11*13*17
prime_menu = (19,23,29,31,37,41,43)
widths = (1,2,7,15,33,100,170)
moduli = (11*13,11*17,13*17,P)
counts = Counter()
for m, V in product(moduli,widths):
    C = defaultdict(list)
    for q in prime_menu:
        for x in range(-V,V+1):
            if not x or gcd(x,P)>1 or gcd(x,q)>1: continue
            C[q*beta(x,m)%m].append((q,x))
    for vals in C.values():
        # Uniform angle packing in scaled positive first-coordinate half-plane.
        # Here 43<S_max=44, |x|<=V gives scaled Euclidean norm <=sqrt(2).
        assert len(vals)<=1+F(7*44*V,m)
        for (q,x),(r,y) in combinations(vals,2):
            det=q*y-r*x
            assert det!=0 and det%m==0
            counts['same_ratio_nonzero_carriers']+=1
    if 2*max(prime_menu)*V<m:
        assert all(len(vals)==1 for vals in C.values())
        counts['full_no_wrap_dyads']+=1

# Exact q/xi dual residue orthogonality with arbitrary q-dependent weights.
# Use the two-prime modulus so actual classes collide, then check with its true
# complex character table. This is not a numerical check of an asymptotic bound.
p1,p2=11,13
m=p1*p2
logs1={pow(2,i,p1):i for i in range(p1-1)}
logs2={pow(2,i,p2):i for i in range(p2-1)}
assert len(logs1)==p1-1 and len(logs2)==p2-1
pairs=[(q,x,complex((3*q+5*x)%11-5,(7*q+2*x)%13-6))
       for q,x in product(prime_menu,range(-101,102))
       if x and gcd(x,q*P)==1]
bundled=defaultdict(complex)
for q,x,B in pairs: bundled[q*beta(x,m)%m]+=B
squared=0.0
for a,b in product(range(p1-1), range(p2-1)):
    val=0j
    for z,B in bundled.items():
        t=tau*(a*logs1[z%p1]/(p1-1)+b*logs2[z%p2]/(p2-1))
        val += B*complex(cos(t),sin(t))
    squared+=abs(val)**2
target=(p1-1)*(p2-1)*sum(abs(B)**2 for B in bundled.values())
assert abs(squared-target) < 1e-9 * max(1,target)
counts['joint_character_rows']=len(pairs)

# Exact coincidence partition, with signed and zero-padded own-prime rows.
bounds=(3,4,6)
fns=[lambda x:(7*x%5)-2,lambda x:(3*x%11)-4,lambda x:(9*x%13)-7]
D=[{x:fn(x) for x in range(-B,B+1) if x} for B,fn in zip(bounds,fns)]
def A(*I):
    ret=0
    for h in range(-max(bounds),max(bounds)+1):
        val=1
        for i in I: val*=D[i].get(h,0)
        ret+=val
    return ret
direct=sum(D[0][x]*D[1][y]*D[2][z] for x,y,z in product(*D) if len({x,y,z})==3)
assert direct==A(0)*A(1)*A(2)-A(0,1)*A(2)-A(0,2)*A(1)-A(1,2)*A(0)+2*A(0,1,2)
counts['angle_product_records']=len(D[0])*len(D[1])*len(D[2])

s0,s1,z0,z1,bl0,L0,F0 = map(F,('.299890','.300185','.289950','.290050','.289900','.147450','.027340'))
Xlo,Xhi,Y,Farey,gmax = map(F,('.450925','.468605','.170000','.134000','.002750'))
assert 2*z1-Farey<Xlo
assert s1+Xhi<3*s0              # full P no-wrap on organic widths
assert Xlo>s1                    # two-prime ratio multiplicity X/S
assert Y+s1 < 2*(z0-gmax)+F('.00429') # n short at the two-prime modulus
lin1=F('.5735')/4+s1/4-bl0/2-(z0+F0)/4
lin2=F('.0550')/2+s1-3*bl0/4-(L0+z0+F0)/4
assert lin1==F('-.00585125') and lin2==F('-.005925')
assert max(lin1,lin2)<F('-.0054')
print(dict(counts), 'exact linear margins', lin1,lin2)
