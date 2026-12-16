from itertools import product
from fractions import Fraction as F
from check_first_box_physical_schatten_bands import configurations

def run():
    charts=0
    for m,d,eps,broken in product([2,3,5], range(4),
                                  list(product([0,1],repeat=3)),
                                  list(product([0,1],repeat=4))):
        active=[j for j in range(4) if j!=d]
        mask=dict(zip(active,eps))
        offs={j:(5*j+3)%m for j in active if not mask[j]}
        bands=[(2*j,2*j+1,delta) for j,delta in offs.items()]
        edges=[(2*j+1,(2*j+2)%8,0) for j in range(4) if not broken[j]]
        H=sum(eps)+sum(broken)
        pieces, coords=configurations(m,bands,edges)
        assert pieces==1+H
        a,sa=coords[2*d]
        b,sb=coords[2*d+1]
        if H==0:
            assert a==b
            assert (sb-sa+sum(offs.values()))%m==0
        else:
            assert a!=b
            assert m**(pieces-2)==m**(H-1)
        charts+=1
    worst=max(z-2*(z+s+q-1) for z,s,q in
        product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                (F('.5624'),F('.5625'))))
    assert worst==F('-.01453')
    print(charts,'triple-star graph charts; exact normalizing exponent',float(worst))

if __name__=='__main__':
    run()

