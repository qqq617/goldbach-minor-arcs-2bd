from itertools import product
from math import gcd
from collections import Counter

periods=signals=0
for s,t2 in ((13,17),(17,19),(23,29),(37,41)):
    assert s!=t2
    P=s*t2
    for G in (2,3,5):
        ks=list(range(-G,0))+list(range(1,G+1))
        assert all(gcd(k,P)==1 for k in ks)
        inv=[pow(k,-1,P) for k in ks]
        assert len(set(inv))==len(ks)
        dif=Counter((u-v)%P for u in inv for v in inv)
        assert dif[0]==len(ks) # exactly the complete-period delta
        periods+=1
        signals+=sum(dif.values())

fibres=cases=0
for S,r,s in ((11,11,13),(17,17,19),(23,23,29)):
    P=r*s
    for H,T,J,a,C in product((3,S-1),(S*S,S*S*S),(1,3,S,2*S,S*S,2*S*S),(1,2,5),(1,3,7)):
        if gcd(a*C,P)>1:
            continue
        inv=pow(C,-1,P)
        dEta=Counter()
        dJ=Counter()
        for j in range(J,2*J):
            if gcd(j,P)>1:
                continue
            for eta in range(1,T//(a*j)+1):
                T0=a*j*eta
                h=T0*inv%P
                if 2*h>P:
                    h-=P
                if not 0<abs(h)<=H or gcd(T0,P)>1:
                    continue
                assert (T0-C*h)%P==0 and gcd(eta,P)==1
                dEta[eta]+=1
                dJ[j]+=1
                fibres+=1
        assert max(dEta.values(),default=0)<=min(J,2*H*(1+J//P))
        for j,n in dJ.items():
            assert n<=min(T//(a*j),2*H*(1+T//(a*j*P)))
        assert max(dEta.values(),default=0)*max(dJ.values(),default=0)<=8*S*S
        cases+=1

best=-10**9
for a,b,c,p,eta,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-p-eta+s
    for g in (f-1000,f):
        best=max(best,4*1492+7*s-1000000-g)
assert best==12352 and periods==12 and fibres>10000
print("inverse periods",periods,"characters",signals,"right fibre tests",cases,"points",fibres)
print("clean natural translation diagnostic",best,"/4000000")
