from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

alpha, eta, theta = map(F, ('.018', '.0025', '7/64'))
d0, omega = 1-2*theta, 1-4*theta

def corner(x,y,pi,u,d,xi):
    q=pi+u
    f=x+y+d-q
    h=2*q+f-1-xi
    rr=y+alpha-h
    baseline=x+F(5,2)*y+d-1-xi
    mloss=max(0,y-2*(2*q-1)+2*eta)
    vals={}
    for name,ks,ls,shift,loss in (
        ('one/a',alpha+rr,3*alpha,0,alpha),
        ('one/b',alpha+rr,alpha,0,alpha),
        ('one/ab',rr,2*alpha,0,2*alpha),
        ('two/a',rr-alpha,alpha,2*alpha,alpha),
        ('two/b',rr,alpha,2*alpha,2*alpha),
        ('two/ab',rr-alpha,2*alpha,2*alpha,3*alpha),
    ):
        vals[name+' interp']=(1-d0)*ks+d0*(ls-rr+shift)
        square=-loss+max(0,mloss-2*shift)
        vals[name+' square']=square
        vals[name+' norm']=baseline+square/2
    vals['principal/full interp']=2*(1-d0)*alpha-omega*rr
    vals['principal/full square']=-2*alpha+mloss
    vals['principal/full norm']=baseline+vals['principal/full square']/2
    vals['principal/mark-a square']=vals['one/b square']-2*alpha
    vals['principal/mark-b square']=vals['one/b square']-2*alpha
    vals['principal/mark-ab square']=vals['one/ab square']-2*alpha
    vals['narrow/T square']=max(-d0*F('.006'),2*alpha-omega*rr,mloss-(2+d0)*F('.006'))
    vals['narrow/T norm']=baseline+vals['narrow/T square']/2
    vals['high eA entire norm']=baseline+max(-eta,F(3,2)*alpha+y/4-(2*q-1))/2
    vals['high e direct square']=max(2*theta*(y+h+alpha)-(h+alpha),alpha-h,3*alpha-h)
    vals['unmarked RHS large-index bump']=(1+f-alpha-xi)/2-2*y
    vals['axes square']= (2+2*theta)*alpha-h
    vals['zero-difference completion square']=h+alpha-y
    return vals

C=list(product((F('.14995'),F('.15005')),(F('.25995'),F('.26005')),
    (F('.49995'),F('.5')),(F('.06245'),F('.0625')),
    (F('.199815'),F('.20006')),(F(0),F('.01801'))))
maxima={}
for tup in C:
    for name,val in corner(*tup).items():
        maxima[name]=max(maxima.get(name,val),val)
assert len(C)==64
assert all(v<0 for v in maxima.values())
want={'one/a square':F('-.00255'),'one/b square':F('-.00255'),
      'one/ab square':F('-.02055'),'two/a square':F('-.018'),
      'two/b square':F('-.036'),'two/ab square':F('-.054'),
      'one/a norm':F('-.00104'),'one/b norm':F('-.00104'),
      'high eA entire norm':F('-.001015'),'principal/full square':F('-.02055'),
      'principal/full norm':F('-.01004'),'narrow/T square':F('-.0012375'),
      'narrow/T norm':F('-.00038375')}
for k,v in want.items():
    assert maxima[k]==v,(k,maxima[k],v)

# Direct phase quotients on actual, possibly signed, representatives.
def modfrac(num, den):
    return F(num % den,den)
def inv(a,c):
    return pow(a,-1,c)
cells=0
marks=0
s=10007
a_list=(3,5,7,11)
for e in (1,2,13):
    for a,b in product(a_list,repeat=2):
        if a==b or gcd(a*b,e)>1: continue
        for ell in range(-29,30):
            if ell==0: continue
            first=ell%b!=0
            if first:
                D=b*s
                base=a*inv(e*ell,D)
            else:
                D=s
                r=ell//b
                base=a*inv(e*r,s)
            for m in range(-90,91):
                if m==0: continue
                A=int(m%a==0)
                B=int(m%b==0)
                assert int(A or B)==A+B-A*B
                if A:
                    rhs=(m//a)*a*a*inv(e*(ell if first else r),D)
                    assert modfrac(m*base,D)==modfrac(rhs,D)
                    marks+=1
                if B:
                    rhs=(m//b)*(a if first else a*b)*inv(e*(ell if first else r),s)
                    assert modfrac(m*base,D)==modfrac(rhs,s)
                    marks+=1
                if A and B:
                    rhs=(m//(a*b))*(a*a if first else a*a*b)*inv(e*(ell if first else r),s)
                    assert modfrac(m*base,D)==modfrac(rhs,s)
                    marks+=1
                cells+=1

# Marked a in the b s row: denominators remain exactly b s, same b injects
# the short ell, and distinct rational phases are (s b b')^-1 separated.
for a,e in product(a_list,(1,2,13)):
    z=[]
    for b in a_list:
        if a==b or gcd(e,b)>1: continue
        z.extend((modfrac(a*a*inv(e*ell,b*s),b*s),b,ell)
                 for ell in range(-29,30) if gcd(ell,b*s)==1)
    assert len({f for f,b,ell in z})==len(z)
    assert all(f.denominator==b*s for f,b,ell in z)
    for (f,b,_),(g,bp,_) in combinations(z,2):
        d=abs(f-g)
        assert min(d,1-d)>=F(1,s*b*bp)
# Check CRT and the unit-group principal projector exactly in
# Z[X]/(1+X+...+X^(b-1)): a complete nonzero slope sum is -1.
crt_checks=0
for a,b,e in product(a_list,a_list,(1,2,13)):
    if a==b or gcd(e,b)>1: continue
    for ell,m in product(range(1,23),range(-10,11)):
        if gcd(ell,b*s)>1 or gcd(m,b)>1: continue
        base=modfrac(m*a*inv(e*ell,b*s),b*s)
        at_b=modfrac(m*a*inv(e*ell*s,b),b)
        at_s=modfrac(m*a*inv(b*e*ell,s),s)
        assert modfrac((at_b+at_s).numerator,(at_b+at_s).denominator)==base
        h=m*a*inv(e*ell*s,b)%b
        assert sorted(h*t%b for t in range(1,b))==list(range(1,b))
        # At b, the coefficient average is minus 1/(b-1).
        coeff=[0]*b
        for t in range(1,b): coeff[h*t%b]+=1
        assert [coeff[i]-coeff[b-1] for i in range(b-1)]==[-1]+[0]*(b-2)
        crt_checks+=1

print(f'{crt_checks} CRT/principal finite checks')
print(f'{len(C)} exponent corners; {cells} dual records; {marks} normalized mark phases')
for k,v in maxima.items():
    print(f'{k:34s} {float(v):+.10f}')
