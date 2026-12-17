from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from random import Random
q = Q
alpha, eta, theta = map(Q, ('.018', '.0025', '7/64'))
corners = list(product(
    (q('.14995'), q('.15005')), (q('.25995'), q('.26005')),
    (q('.49995'), q('.5')), (q('.06245'), q('.0625')),
    (q('.199815'), q('.20006')), (q(0), q('.01801')),
))
def terms(x,y,pi,ee,d,xi):
    qq=pi+ee
    f=x+y+d-qq
    hp=2*qq+f-1-xi
    u=f-alpha-xi
    baseline=x+q('2.5')*y+d-1-xi
    high=(2*theta)*(y+hp)-hp
    e_tail=u+y/4-hp
    ax=max(-alpha-hp,alpha+hp-y)
    lo=-alpha+max(0,y-2*(2*qq-1)+2*eta)
    hi=max(-eta,e_tail)
    repair=max(-alpha,e_tail,high,hp-y,-2*alpha)
    return {
        '2alpha<f':2*alpha-f,
        'long interval':qq+f+alpha-q('2/3'),
        'P8<S':8*alpha-y,
        'P3<Hprime':3*alpha-hp,
        'main large-index factor':(1+u)/2-2*y,
        'PSH ratio':2*alpha-q(9,16)*(y+alpha-hp),
        'relative long dual tail #468':f-alpha-xi+q('1.5')*alpha+(y+alpha-hp)-q('.75')*y,
        'unweighted baseline':baseline,
        'low-eA main square':lo,
        'high-eA main square':hi,
        'axis square':ax,
        'actual zero mode square':max(hp-y,-y),
        'large-e main square':high,
        'main W worst relative':baseline+max(lo,hi,ax,high,hp-y)/2,
        'a divides g W relative':baseline-alpha/2,
        'ordinary correction square':repair,
        'ordinary correction W relative':baseline+repair/2,
        'large delta W (relax xi)':baseline+xi-q('.0004'),
        'small G W':baseline-(1-theta)*q('.0004'),
        'short J W':baseline-(q(1,2)-theta)*q('.00075'),
    }
out={}
for args in corners:
    for key,value in terms(*args).items():
        out[key]=max(out.get(key,value),value)
expected = {
    'main large-index factor': q('-.005070'),
    'unweighted baseline': q('.000235'),
    'low-eA main square': q('-.002550'),
    'high-eA main square': q('-.002500'),
    'axis square': q('-.069390'),
    'actual zero mode square': q('-.087390'),
    'large-e main square': q('-.06353046875'),
    'main W worst relative': q('-.001015'),
    'a divides g W relative': q('-.008765'),
    'ordinary correction square': q('-.018'),
    'ordinary correction W relative': q('-.008765'),
    'large delta W (relax xi)': q('-.000165'),
    'small G W': q('-.00012125'),
    'short J W': q('-.00005796875'),
}
for key,value in expected.items():
    assert out[key] == value, (key, out[key], value)
assert all(out[key] < 0 for key in out if key != 'unweighted baseline')
assert len(corners) == 64

def mnorm(a):
    return sum(abs(v)**2 for v in a.values())

def hecke(n, vals):
    n=abs(n)
    out=1
    for p,L in vals.items():
        j=0
        while n % p == 0:
            n//=p
            j+=1
        out*=L[j]
    assert n==1
    return out

def sequence(x):
    a=[1,x]
    for i in range(12):
        a.append(x*a[-1]-a[-2])
    return a

r=Random(470469)
formal=0
merges=0
markers=[2,3,5,7,11,13]
for _ in range(80):
    vals={p:sequence(r.randrange(-4,5)) for p in [*markers,17]}
    bs={}
    # Distinct short cells, including negative indices and many a|m.
    for _ in range(45):
        m=r.choice((-1,1))*17**r.randrange(3)
        for p in markers:
            m*=p**r.randrange(3)
        bs[m]=r.randrange(-3,4)
    ws={p:r.randrange(-4,5) for p in markers}
    r.shuffle(markers)
    fam=[markers[:2],markers[2:5],markers[5:]]
    plus_count=defaultdict(int)
    minus_count=defaultdict(int)
    left=0
    right=0
    energies=[0,0]
    for cell in fam:
        cplus=defaultdict(int)
        cminus=defaultdict(int)
        for a in cell:
            for m,b in bs.items():
                lhs=hecke(a,vals)*hecke(m,vals)
                rhs=hecke(a*m,vals)+(hecke(m//a,vals) if m%a==0 else 0)
                assert lhs==rhs
                formal+=1
                left+=ws[a]*b*lhs
                cplus[a*m]+=ws[a]*b
                plus_count[a*m]+=1
                if m%a==0:
                    cminus[m//a]+=ws[a]*b
                    minus_count[m]+=1
        right+=sum(b*hecke(m,vals) for m,b in cplus.items())
        right+=sum(b*hecke(m,vals) for m,b in cminus.items())
        energies[0]+=mnorm(cplus)
        energies[1]+=mnorm(cminus)
    assert left==right
    assert energies[0]<=max(plus_count.values())*len(markers)*max(map(abs,ws.values()))**2*mnorm(bs)
    assert energies[1]<=max(minus_count.values())*len(markers)*max(map(abs,ws.values()))**2*mnorm(bs)
    merges+=1

print(f'{len(corners)} exact exponent corners; {formal} signed Hecke cells; {merges} block merges')
for key,value in expected.items():
    print(f'{key:35s} {float(value):+.10f}')
