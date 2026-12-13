"""Integer checks of 443, including the sign of the rough-factor expansion."""
from collections import Counter
from math import prod
from random import Random

def factors(n):
    out=[]
    p=2
    while p*p<=n:
        while n%p==0:
            out.append(p)
            n//=p
        p+=1
    if n>1:
        out.append(n)
    return out


def finite():
    terms=Counter()
    for n in range(12,11**4):
        fs=factors(n)
        if min(fs)<=10:
            continue
        assert prod(fs)==n and 1<=len(fs)<=3
        terms[len(fs)]+=1
        assert int(len(fs)==1)==1-int(len(fs)==2)-int(len(fs)==3)
    print("factor counts",dict(terms))
    rng=Random(443)
    u=100000
    visits=Counter()
    for it in range(160001):
        q=rng.randint(52900,56250)
        e=rng.randint(q-50000,6250)
        x,y=sorted(rng.randint(13938,18840) for _ in range(2))
        w=rng.randint(37460,42362)
        if it==0:
            x,y,w,q,e=13938,13938,42300,56250,6250
        z=u-x-y-w
        if not (y+w<=q+50 and 27475<=z<=w):
            continue
        t=x+e
        h=q-w
        assert 10000<=h<=t-20 and t<=30000 and q+w<=98620
        assert 3*t+h+2*max(0,25000-t)+max(0,t+2*w-u)<=99980
        assert w-12600<=z<=34664
        if w>=41814:
            visits["triple eligible"]+=1
            assert z>=29214
        r=13938 if it==0 else rng.randint(13938,w//2)
        a,b,c,d,k=sorted([x,y,z,r,w-r])
        assert k==z and w<=c+d<=42362
        if d>=27740:
            visits["323"]+=1
            continue
        def mark(n):
            return (n-q>=15 and 3*n-q-d<=99980 and
                    5*n-q+2*d<=4*74980 and 2*n+3*d<=2*99980)
        if d+k>=q+20:
            visits["pair"]+=1
            assert mark(d+k)
        if b+c+d>=q+20:
            n=b+c+d
            visits["small marker"]+=1
            assert n<=60005 and b<=20500 and c+d+q<=98620
        if max(d+k,b+c+d)<=q+20:
            visits["retained"]+=1
            assert b<=18810 and a+k>=43730 and a+b+c>=43730
    print("overlapping tests",dict(visits))
    assert len(terms)==3 and len(visits)==5


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(443,'LongestCorrection')
