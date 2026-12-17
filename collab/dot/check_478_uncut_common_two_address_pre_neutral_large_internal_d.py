from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt

def positive_divisors(n):
    z=[]
    for a in range(1,isqrt(n)+1):
        if n%a==0:
            z.extend((a,n//a) if a*a!=n else (a,))
    return z

def signed_divisors(n):
    return [sg*a for a in positive_divisors(abs(n)) for sg in (-1,1)]

rows=prime_rows=zero=0
for A,d,t1,f,kappa,k in product((120,180,385,441,675),(1,2,3,5,7,9,15),
        (11,13,17),(-4,-1,1,3),(-7,-3,1,4),(-5,-2,1,3)):
    if A%d or gcd(A,t1)>1:
        continue
    W=d*t1*f
    N=A//d+kappa*t1*f
    if N==0:
        assert A+kappa*W==0
        zero+=1
        continue
    for J in signed_divisors(N):
        h20=N//J
        h2=d*h20
        Jp=J+k*kappa
        Wp=W+k*h2
        assert J*h2-kappa*W==A
        assert J*Wp-Jp*W==k*A
        assert Wp%d==0 and Wp//d==t1*f+k*h20
        D=gcd(h2,kappa)
        a=h2//D; c=kappa//D
        assert A%D==0 and gcd(a,c)==1 and a!=0
        w0=(-(A//D)*pow(c,-1,abs(a)))%abs(a) if abs(a)>1 else 0
        h0=((A//D)+c*w0)//a
        assert a*h0-c*w0==A//D and (W-w0)%a==0
        i=(W-w0)//a; j=i+k*D
        assert h0+c*i==J and w0+a*j==Wp and h0+c*j==Jp
        rows+=1
        if Wp==0:
            continue
        for t2 in (11,13,17,19,23,29):
            if gcd(A,t2)>1 or t1==t2:
                continue
            assert (Wp%t2==0)==((Wp//d)%t2==0)
            prime_rows+=int(Wp%t2==0)

# Nonzero f endpoint: both signs, without an independently added cell.
for B,C in product(range(1,22),range(1,26)):
    u=F(B,C)
    assert sum(0<abs(f)<=u for f in range(-B-1,B+2))==2*(B//C)

# Half the fixed relative debt .003100 less the original .001492.
assert F(1492,10**6)-F(3100,2*10**6)==-F(58,10**6)
assert rows>1000 and prime_rows>100
print(rows,prime_rows,zero,-58)
