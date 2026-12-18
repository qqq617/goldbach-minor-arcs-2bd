from fractions import Fraction as F
from itertools import product
from math import gcd

cases=[
    (7,19,11,13,2,3,5,23,29),
    (19,7,11,13,2,3,5,23,29),
    (13,23,17,11,2,3,5,29,31),
    (23,13,17,11,2,3,5,29,31),
]
nA=nB=nAB=nPhase=nInt=nCorr=nDiagonal=0
for d,q,p,pX,A,a,b,s,t in cases:
    L=q*p
    c=d*L
    ib=pow(d,-1,L)
    for z in range(L):
        if z%p==0 or z%q==0:
            continue
        ra=ib*z%L
        for D1 in range(1,2*d*L):
            a_orth=(d*ra-D1)%c==0
            b_orth=(z-D1)%L==0
            assert a_orth==(D1%d==0 and (D1//d-ra)%L==0)
            assert a_orth==(D1%d==0 and b_orth)
            if a_orth:
                tD=D1//d
                assert pow(d*z,-1,L)==pow(d*d*tD,-1,L)
                nA+=1
            if b_orth:
                assert pow(d*z,-1,L)==pow(d*D1,-1,L)
                nB+=1
            nAB+=int(a_orth and b_orth)
    for h,hp in product(range(-9,10),repeat=2):
        J=a*h*t-b*hp*s
        assert (J==0)==(h==hp==0)
        n=A*J*pow(pX*s*t,-1,c)%c
        if J and J%(d*q)==0:
            assert n%d==n%q==0
            nInt+=1
        if J%d==0:
            cp=p-1 if J%p==0 else -1
            assert -F(cp,p-1)==F(1,p-1)-F(p,p-1)*(J%p==0)
            nCorr+=1
        if J and J%d==0:
            j=J//d
            for R1 in (1,3,5,7,31):
                if gcd(R1,L)>1:
                    continue
                z=pow(d*R1,-1,L)
                before=A*J*pow(d*d*R1*s*t,-1,L)%L
                after=A*j*z*pow(s*t,-1,L)%L
                assert before==after
                nPhase+=1
        raw=h*t-hp*s
        assert abs(raw)<d*L
        if raw%L==raw%d==0:
            assert raw==0
            nDiagonal+=1

E=[]
alpha=F('.018')
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y
    f=nu+d-q
    h=nu+d+q-1
    E.append((alpha/2+2*f+h-(nu+x)/2,2*f+h-2*x,
         2*f+h-2*y,F(3,2)*y+2*h-nu-2*d,
         2*h-nu-d/2,d-y,(h+y)-(nu+d),2*f-nu))
M=tuple(max(v[i] for v in E) for i in range(8))
assert M==tuple(map(F,('-.002995','-.032020','-.252020','-.074825',
                  '-.164810','-.059890','-.177450','-.314580')))
assert min(nA,nB,nAB,nPhase,nInt,nCorr,nDiagonal)>0
print('A multiple return, B full return, matching CRT supports',nA,nB,nAB)
print('actual d-fold phases, qd overlaps, p companion signs, exact diagonals',
      nPhase,nInt,nCorr,nDiagonal)
print('16 exact corners', ' '.join('%.6f'%v for v in M))
