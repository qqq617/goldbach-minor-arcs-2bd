"""Integer checks for the full local Fourier coefficient and zero union."""
from itertools import product
from fractions import Fraction as F


def check():
    weights = ({-2: 2, -1: -1, 0: 3, 1: 4, 2: -2},
               {-2: -2, -1: 2, 0: 1, 1: 3, 2: 4},
               {-2: 1, -1: 3, 0: 2, 1: -2, 2: 4})
    parts = ((1, ((0,), (1,), (2,))),
             (-1, ((0,1), (2,))),
             (-1, ((0,2), (1,))),
             (-1, ((1,2), (0,))),
             (2, ((0,1,2),)))
    ang = tuple(weights[0])
    counts = dict(identities=0, diagonal_cancellations=0, small_zero=0, alias_zero=0)
    for P in ((11,13,17), (13,17,19)):
        q = 23
        for gamma in product(*(range(-(p//2), p//2+1) for p in P)):
            def term(D):
                ans=1
                for p,g,a,W in zip(P,gamma,D,weights):
                    ans *= W[a] * (p * int((a-g)%p==0)-1)
                return ans
            lhs=0
            for sgn, blocks in parts:
                for x in product(ang,repeat=len(blocks)):
                    D=[None]*3
                    for W,aa in zip(blocks,x):
                        for i in W:
                            D[i]=aa
                    lhs+=sgn*term(D)
            distinct=[D for D in product(ang,repeat=3) if len(set(D))==3]
            rhs=sum(term(D) for D in distinct)
            assert lhs==rhs
            counts["identities"]+=1
            if len(set(gamma))==1:
                assert all(sum(a==g for a,g in zip(D,gamma))<=1 for D in distinct)
                counts["diagonal_cancellations"]+=1
        for U in range(-12,13):
            G=[(U+p//2)%p-p//2 for p in P]
            y=(U+q//2)%q-q//2
            if U not in G+[y]:
                continue
            if abs(U)<=2:
                assert G==[U,U,U] and y==U
                counts["small_zero"]+=1
            elif abs(U)>2:
                assert all(U-a != 0 for a in ang)
                if abs(y)<=2:
                    assert U-y!=0
                counts["alias_zero"]+=1
    assert F(".468605")-F(".018990")-2*F(".299890")==F("-.150165")
    assert F(".468605")+F(".152735")-F(".018990")-3*F(".299890")==F("-.297320")
    return counts


if __name__=="__main__":
    print(check())
