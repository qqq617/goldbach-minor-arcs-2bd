from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

bounds=[(".14995",".15005"),(".25995",".26005"),(".49995",".50000"),
        (".06245",".06250"),(".090400",".102950")]
rows=[]
for x,y,p,e,w in product(*(tuple(map(Q,a)) for a in bounds)):
    q=p+e; nu=x+y+w; f=nu-p; h=2*q+f-1
    X,W=10*y-27*h,20*y-67*h
    assert X<0 and W<0
    rows.append(dict(f=f,fg=max(f-w,f-x,f-y),nuR=nu+e,mixed=Q(3,2)*(nu+e)-1,
        hY=h-y,hR=h-e,diag=2*f+h-y,zero=2*h-q,same=3*q+Q(13,4)*f-Q(7,4)-y/2,
        distinct=q+f+Q(3,2)*y-1+max(0,Q(1,4)+f/4-y)+max(0,X/134,W/134)))
assert min(a["f"] for a in rows)==Q(".0003")
assert min(a["hR"] for a in rows)==Q(".0627")
for k,v in dict(f=".013100",fg="-.089850",nuR=".575550",mixed="-.136675",hY="-.122000",
                hR=".075550",diag="-.095850",zero="-.286400",same="-.150100",
                distinct="-.034375").items():
    assert max(a[k] for a in rows)==Q(v)

# True prime-product rows, genuine composite t_i and phase readback.
# Include smooth enlarged l values having prime coincidences with t_i; U_i
# retain their corresponding exact individual right units. Test all three
# marked coordinates as distinct slots, and signed representatives.
X=[37,41,43]; Y=[47,53,59]; P1=[19,23,29]
uch=[(x,y,p,x*y*p) for x,y,p in product(X,Y,P1)]
count=shared=repeated_t=0
for x,y,p,u in uch:
    for z,s,q,v in uch:
        if u<=v or gcd(u,v)!=1: continue
        d0=z*q
        for l,t1,t2 in product((6,13,25,35,65),(4,6,9,10,14,15),(4,6,9,10,14,15)):
            de=gcd(t1,t2)
            if (u-v)%(l*de) or gcd(u,l*t1)!=1 or gcd(v,l*t2)!=1: continue
            g=(u-v)//(l*de)
            if gcd(d0,de*g)!=1: continue
            r1,r2=t1//de,t2//de
            c,d=u*r2,d0*r1
            assert gcd(c,d*s)==1
            assert s%(de*g)==u*pow(d0,-1,de*g)%(de*g)
            period=l*lcm(t1,t2)
            for A in (1,71,73):
                if gcd(A,t1*t2*u*v)!=1: continue
                for I in (pow(d*s,-1,c),pow(d*s,-1,c)-2*c):
                    num=A*(1+l*de*g*r1*I)
                    assert num%u==0
                    m=num//u
                    assert (m*u-A)%(l*t1)==0 and (m*v-A)%(l*t2)==0
                    for h0 in (-15,-2,1,19):
                        assert Q(h0*m,period)==Q(A*h0,u*period)+Q(A*g*h0*I,c)
                        count+=1
                        shared+=gcd(l,t1*t2)>1
                        repeated_t+=t1==t2
assert count and shared and repeated_t
print(len(rows),"corners;", count,"signed CRT rows;",shared,"shared l/t;",repeated_t,"equal t")
