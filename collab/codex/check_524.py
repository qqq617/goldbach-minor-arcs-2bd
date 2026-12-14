"""Six edge variables and four arrays of sums over multiples."""
from itertools import product,combinations
from functools import lru_cache
from math import gcd,lcm,prod
from random import Random


def divisors(n):
    return [r for r in range(1,n+1) if n%r==0]


@lru_cache(None)
def mu(n):
    return (-1)**sum(n%p==0 for p in (2,3,5,7,11,13,17))


def coprime():
    rng=Random(524)
    sets=[[2,3,5,6,7,10,14,15,21,30,35],
          [6,10,14,15,21,22,33,35,55,65,77],
          [2,3,5,7,11,13,17,6,15,35,77,143,221]]
    checks=terms=collide=0
    for S in sets:
        div={s:divisors(s) for s in S}
        D=sorted(set(sum(div.values(),[])))
        ok=[tup for tup in product(S,repeat=4)
            if all(gcd(a,b)==1 for a,b in combinations(tup,2))]
        triples=[(a,b,c,lcm(a,b,c)) for a,b,c in product(D,repeat=3)
                 if lcm(a,b,c) in D]
        after={(a,b):[c for c in D if lcm(a,b,c) in D] for a in D for b in D}
        for t in range(3):
            mat=[{s:rng.randrange(-4,5) for s in S} for _ in range(4)]
            row=[{d:sum(z[s] for s in S if s%d==0) for d in D} for z in mat]
            direct=sum(prod(z[s] for z,s in zip(mat,tup)) for tup in ok)
            total=0
            for a,b,c,v1 in triples:
                for d in after[a,1]:
                    for e in after[a,d]:
                        v2=lcm(a,d,e)
                        for f in set(after[b,d])&set(after[c,e]):
                            sign=mu(a)*mu(b)*mu(c)*mu(d)*mu(e)*mu(f)
                            val=sign*row[0][v1]*row[1][v2]*row[2][lcm(b,d,f)]*row[3][lcm(c,e,f)]
                            total+=val
                            terms+=1
                            collide+=int(bool(val) and max(a,b,c,d,e,f)>1)
            assert direct==total
            for r in row:
                assert sum(r[z]**2 for _,_,_,z in triples)==sum(r[z]**2*7**(len(divisors(z)).bit_length()-1) for z in D)
            checks+=1
    print('array tests, assignments, nonzero shared assignments',checks,terms,collide)


def finite():
    coprime()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(524,'PairwiseCoprimeFourthExpansion')
