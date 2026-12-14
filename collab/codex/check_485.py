"""Exact vertex verification for the marked triple with one inner right prime."""

from check_478 import Form, M,vertices_of,dot
x,n,q,p=[Form(int(i==j) for i in range(5)) for j in range(4)]
s=x+2*p
f=n+p-q
h=f+2*q-M
r=s-h
def pol(low,hi,ex=()):
 return [x-143900,156100-x,n-2*x-252900,714100-x-n,q+150-n,562500-q,q-551500,f-28900,p-low,hi-p]+list(ex)

def costs():
  # all expressions scaled by 128, including auxiliary prerequisites
  E=64*(2*q+f+3*s-2*M)
  base=[
    128*(4*f-s),128*(s-2*h),128*(7*h-6*s),128*(f+h-s),128*(p-r),
    128*(2*h-n+x),28*(h+s)-128*h,128*(f-2*p),
    E+128*f-192*x+14*M+64*(f-p),E+128*(f-x)+64*(h-s)+14*M+64*(f-p),
    E+128*f-192*x+14*M,E+128*(f-x)+64*(h-s)+14*M,
    E-384*p+14*M,E-384*p+64*(h-s+2*p)+14*M]
  for B in (E,E+128*(250000-s)):
    base+=[B+64*(f-h)+14*(h+s), B+32*(s-2*h), B+14*s-50*r,B+64*f-50*r,
           B-192*p+(64*p if B!=E else 0)+32*(2*f+p),B-192*p+(64*p if B!=E else 0)+32*(2*f+p)+64*r-32*p,
           B-64*p,B+64*r-128*p,B,B+64*r-24*s]
  base.append(128*(f+2*p-s))
  return base

def finite():
    from fractions import Fraction as Q
    def bounds(hyp,rows):
        vs,_=vertices_of(hyp,4)
        assert vs and all(dot(z,v)>=0 for z in hyp for v in vs)
        return len(vs),[max(Q(dot(z,v),v[-1]) for v in vs) for z in rows]
    base=pol(28700,62500,[1999800-q-n-3*x-7*p,275800-s])
    nv,raw=bounds(base,costs())
    nums=[r/128 for r in raw]
    threshold=[18300,40500,131100,18600,18750,40800,54000,28500,
               15000,15000,15000,15000,53000,53000]
    threshold.extend([5800,17000,2800,1100,35000,5200,29000,10600,100,100]*2)
    threshold.append(81000)
    assert len(threshold)==len(nums)
    for i,(y,u) in enumerate(zip(nums,threshold)):assert y<=-u,(i,y,u)
    print('vertices, affine checks',nv,nv*len(nums))
    print('outward upper bounds (millionths)',[-((-y)//1) for y in nums])
    nv2,bb=bounds(pol(28700,59300),[q+n+3*x+7*p,s])
    assert bb[0]<=1999800 and bb[1]<=275800
    print('full interval up to .0593',nv2,bb)
    # Check the optimized term for general real-length labels by exact substitution.
    vals=0
    for scale in range(220000,283001,1000):
        for fee in range(29000,63001,500):
            for qq in (551500,556000,562500):
                hh=2*qq+fee-M
                rr=scale-hh
                E=Q(2*qq+fee+3*scale-2*M,2)
                assert E+max(0,Q(8*rr-3*scale,16))==max(E,Q(29*scale-8*M,16))
                vals+=1
    print('terminal identities',vals)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(485,'ThreeLeftOneRight')
