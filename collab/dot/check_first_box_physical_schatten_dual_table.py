from fractions import Fraction as F
from itertools import product
from math import gcd
import cmath

def proj(v,x,y):
    return F(0) if not (x and y) else F(int(x==y))-F(1,v-1)

def ker(v,a,b):
    return F(0) if not(a and b) else v*(F(int(a==b))-F(1,v-1))

def rank(A,p):
    a=[list(r) for r in A]
    i=0
    for j in range(4):
        k=next((k for k in range(i,len(a)) if a[k][j]%p),None)
        if k is None: continue
        a[i],a[k]=a[k],a[i]
        s=pow(a[i][j]%p,-1,p)
        a[i]=[v*s%p for v in a[i]]
        for k in range(i+1,len(a)):
            c=a[k][j]%p
            a[k]=[(x-c*y)%p for x,y in zip(a[k],a[i])]
        i+=1
    return i

def axis(v,edges):
    for a,b in product(range(v),repeat=2):
        fin=sum(float(proj(v,x,y))*cmath.exp(2j*cmath.pi*(a*x-b*y)/v)
                for x,y in product(range(v),repeat=2))
        assert abs(fin-float(ker(v,a,b)))<1e-10
    assert all(sum(ker(v,a,b) for b in range(v))==0 for a in range(v))
    test_form=[]
    for i,j in edges:
        a=[0]*4;a[i]=1;a[j]=-1
        test_form.append(a)
    for i in range(4):
        a=[0]*4;a[i]=1
        test_form.append(a)
    for mask in product([0,1],repeat=6):
        A=[a for a,k in zip(test_form,mask) if k]
        n=sum(all(sum(x*y for x,y in zip(a,b))%v==0 for a in A)
              for b in product(range(v),repeat=4))
        assert n==v**(4-rank(A,v))
    return v*v,2**6

def dual_test():
    out=0
    for u,r,ps in [(5,7,[11,13,17,19,23,29,31,37]),
                   (11,13,[17,19,23,29,31,37,41,43])]:
        c=u*r
        for A,x,y,j in product([2,3],range(1,u),range(1,r),range(4)):
            X=A*(x*r*pow(r,-1,u)+y*u*pow(u,-1,r))%c
            hs=[]
            for i in range(2):
                p=ps[2*j+i]
                sign=(-1)**(i+j)
                theta=sign*(F(A*x*pow(r*p,-1,u)%u,u)+F(A*y*pow(u*p,-1,r)%r,r))
                numer=theta*c
                assert numer.denominator==1
                h=int(numer)%c
                if h>c/2: h-=c
                assert gcd(h,c)==1 and (sign*p*h-X)%c==0
                b=(X-sign*p*h)//c
                assert (X-b*c)%p==0 and X!=b*c
                hs.append(sign*p*h)
                out+=1
            assert (hs[0]-hs[1])%c==0
    return out

def powers():
    worst=[-F(100)]*4
    for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                         (F('.5624'),F('.5625'))):
        h=z+s+q-1
        t=(h-s/2-F('.0027'), 2*(z+s)-8*(h-F('.0027'))+F('.008'),
           z-2*h+F('.0081'), max(2*h-s,F('.0054')))
        worst=[max(x,y) for x,y in zip(worst,t)]
    assert worst==list(map(F,('-.0000575','-.00864','-.00643','.0054')))
    return [float(x) for x in worst]

if __name__=='__main__':
    print('projection transforms and lattice ranks:',axis(5,[(0,3),(1,2)]),axis(7,[(0,1),(2,3)]))
    print('unit CRT dual coordinates and divisor locks:',dual_test())
    print('exact low-cap, rare, triple-star, low-j powers:',powers())

