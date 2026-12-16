"""Exact finite audit of a projective shift operator (no numerical exponents)."""
from itertools import product

def eqmod_cyclo(a,b):
    # Phi_p(X)=1+X+...+X^(p-1), both degrees at most p-1.
    assert len(set(x-y for x,y in zip(a,b)))==1, (a,b)

def direct(p,r,s,la,mu,b,bp):
    ret=[0]*p
    for d in range(1,p):
        if (d+r)%p==0:
            continue
        di=pow(d,-1,p); ei=pow((d+r)%p,-1,p)
        for a in range(p):
            ret[(la*d+mu*a+b*a*di-bp*(a+s)*ei)%p]+=1
    return ret

def reduced(p,r,s,la,mu,b,bp):
    ret=[0]*p
    if r:
        tau=s*pow(r,-1,p)%p
        c=mu*r%p; t=(la*r+s*mu)%p
        for x in range(2,p):
            inv=pow(x-1,-1,p)
            if (bp-x*b-c*x*inv)%p==0:
                ret[(tau*(b-bp)+t*inv)%p]+=p
    elif mu:
        d=(bp-b)*pow(mu,-1,p)%p
        if d:
            ret[(la*d-s*bp*pow(d,-1,p))%p]+=p
    elif b==bp:
        for d in range(1,p):
            ret[(la*d-s*b*pow(d,-1,p))%p]+=p
    return ret

def check_direct():
    n=zero=0
    for p in (3,5,7):
        for r,s,la,mu,b,bp in product(range(p),repeat=6):
            if r==s==0:
                continue
            eqmod_cyclo(direct(p,r,s,la,mu,b,bp),reduced(p,r,s,la,mu,b,bp))
            n+=1; zero+=int(b==0 or bp==0)
    return n,zero

def check_dft():
    n=axis=translated=0
    for p in (3,5,7,11):
        for c,t,xi,eta in product(range(p),repeat=4):
            lhs=[0]*p; rhs=[0]*p
            for x in range(2,p):
                inv=pow(x-1,-1,p)
                for b in range(p):
                    bp=(x*b+c*x*inv)%p
                    lhs[(t*inv-xi*b+eta*bp)%p]+=1
                if xi==eta==0:
                    rhs[(t*inv)%p]+=p
            if xi and eta and xi!=eta:
                X=pow(xi,-1,p); Y=pow(eta,-1,p)
                k=(t*X+c)*pow((Y-X)%p,-1,p)%p
                rhs[k]+=p
                if t:
                    q=c*pow(t,-1,p)%p
                    XX=(X+q)%p; YY=(Y+q)%p
                    if XX and YY:
                        rat=YY*pow(XX,-1,p)%p
                        assert rat!=1 and k==t*pow((rat-1)%p,-1,p)%p
                    elif XX==0:
                        assert k==0
                        translated+=1
                    else:
                        assert k==(-t)%p
                        translated+=1
            eqmod_cyclo(lhs,rhs)
            n+=1; axis+=int(xi==0 or eta==0)
    return n,axis,translated

def check_untwisted():
    count=0
    for p in (3,5,7,11):
        for r,s,b,bp in product(range(p),range(p),range(1,p),range(1,p)):
            if r==s==0:
                continue
            hist=[0]*p
            if r:
                hist[((b-bp)*s*pow(r,-1,p))%p]+=p
            if b==bp:
                hist[0]-=p
            eqmod_cyclo(direct(p,r,s,0,0,b,bp),hist)
            count+=1
    return count

if __name__=="__main__":
    print("direct and zero-padded mode checks:", check_direct())
    print("DFT, zero axes, translated axes:", check_dft())
    print("untwisted rank-one with full-mean correction:", check_untwisted())
