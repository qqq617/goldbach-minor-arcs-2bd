from itertools import product
from math import gcd,isqrt

base=(146161,147033,147325,499179,60769,147650)
mx={}
for sg in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(base,sg)]
    n=a+b+c; q=p+e; f=n-q+s; h=n+q+s-10**6
    E={"joint_64x":64*(h+2*s-n)+7*f-39*(18000-5000),
       "mask_no_product_64x":64*(h-n)+96*s+7*f-39*18000,
       "mask_product_64x":64*(h-n)+96*s+7*(f-18000+5000),
       "G_over_Hz":f-h+5000,"fixed_index2":10**6+f-8*s}
    for k,v in E.items(): mx[k]=max(mx.get(k,-10**10),v)
assert mx["joint_64x"]==-122311
assert mx["G_over_Hz"]==-114876
assert mx["fixed_index2"]==-152919
assert mx["mask_no_product_64x"]<0 and mx["mask_product_64x"]<0

def divisors(n):
    return [i for i in range(1,n+1) if n%i==0]
def mu(n):
    y=n; parity=0
    for p in range(2,isqrt(n)+1):
        if y%p==0:
            y//=p; parity^=1
            if y%p==0: return 0
    if y>1: parity^=1
    return (-1)**parity
cnt=[0,0]
for g in range(1,121):
    for x in range(0,2*g):
        assert sum(mu(d) for d in divisors(gcd(g,x)))==int(gcd(g,x)==1)
        cnt[0]+=1
    for po in (77,143,187,221):
        if gcd(g,po)==1:
            x=pow(po,-1,g)
            ram=sum(d*mu(g//d) for d in divisors(gcd(g,x)))
            assert ram==mu(g)
            cnt[1]+=1
print(mx,cnt)
