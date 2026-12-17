"""Finite intersection and exact exponent audit for the native J ridge cuts."""
from fractions import Fraction as F
from itertools import product

u,r=3,5
groups=(
    (0,7), (1,11), (2,7), (3,13))
coords=list(product(range(1,u),range(1,r)))


def tensor(i):
    # Nonidentical signed matrices, centered independently in both coordinates.
    return {(x,y):(x-F(u,2))*(y-F(r,2))+(i+1)*(x-F(u,2))*[1,-1,-1,1][y-1]
            for x,y in coords}


B={i:{xy:F(z) for xy,z in tensor(i).items()} for i,p in groups}
for T in B.values():
    assert all(sum(T[x,y] for x in range(1,u))==0 for y in range(1,r))
    assert all(sum(T[x,y] for y in range(1,r))==0 for x in range(1,u))


def row_kernel(h,x,xp):
    return F((h+x*xp)%11-3,5)


def col_kernel(h,y,yp):
    return F((h+y*yp)%13-5,7)


count=low=mark=same=equal_u=equal_r=both=0
for h in range(-21,22):
    if not h:
        continue
    for threshold in (3,8,13):
        total=kept=omitted=cor_u=cor_r=cor_both=F(0)
        low_old=low_new=low_mark=low_group=low_int=F(0)
        for (g,p),(gp,pp),(x,y),(xp,yp) in product(groups,groups,coords,coords):
            low0=abs(h)<=threshold
            mark0=h%p==0 or h%pp==0
            same0=g==gp
            I,J=x==xp,y==yp
            term=B[g][x,y]*B[gp][xp,yp]*row_kernel(h,x,xp)*col_kernel(h,y,yp)
            if not mark0 and not same0:
                total+=term
                if not (low0 or I or J):
                    kept+=term
                else:
                    omitted+=term
                if not low0:
                    cor_u+=I*term
                    cor_r+=J*term
                    cor_both+=(I and J)*term
                else:
                    low_new+=term
            if low0:
                low_old+=term
                low_mark+=mark0*term
                low_group+=same0*term
                low_int+=(mark0 and same0)*term
            count+=1
            low+=low0;mark+=mark0;same+=same0;equal_u+=I;equal_r+=J;both+=I and J
        assert total==kept+omitted
        assert total-kept==low_new+cor_u+cor_r-cor_both
        assert low_new==low_old-low_mark-low_group+low_int
        for p in (7,11,13):
            assert sum(0<abs(j)<=threshold and j%p==0 for j in range(-21,22))==2*(threshold//p)
assert all((count,low,mark,same,equal_u,equal_r,both))
print("exact mask intersections:",count,low,mark,same,equal_u,equal_r,both)

out={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    S=r+b;p=b-a;h=n+S+q-1
    cap=h+(p-b-S)/2
    for k,v in dict(base=cap,short_h_W=cap+(h+F(".005")-l)/2,
                    local_u_W=cap-n/4,local_r_W=cap-r/4,both_W=cap-(n+r)/4,
                    scale_gap=h+F(".005")-l).items():
        out[k]=max(out.get(k,-10),v)
assert out["short_h_W"]==F("-.0008975")
assert out["local_u_W"]==F("-.0611200")
assert out["local_r_W"]==F("-.07115375")
assert out["both_W"]==F("-.13616625")
print("64 original correlated corners:",out)
