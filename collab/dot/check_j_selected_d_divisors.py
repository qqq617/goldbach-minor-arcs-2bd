from itertools import product
from fractions import Fraction as Q

BOXES = {
    "31.12":(162637,499639,62334,162287,168164,5560),
    "31.13":(149377,496559,62413,149028,160252,10900),
    "31.15":(167104,499983,62436,166754,168071,1000),
    "31.17":(164044,496292,61539,173101,175701,11690),
    "31.19":(152154,499206,54453,151805,154808,2680),
    "31.20":(159118,497484,61751,175859,178589,19500),
    "47.10":(165358,497759,61335,165009,171067,5740),
    "47.11":(167646,499189,61103,167296,172556,4940),
    "47.19":(150906,498808,61251,150557,160145,9270),
}
M=10**6
count=0
allmins=[]
for name,(Y,P,E,d0,d1,a0) in BOXES.items():
    out=[[],[]]
    assert 2*a0<50000 and 2*a0<d0
    for y,p,e,d in product((Y-11,Y+11),(P-11,P+11),(E-11,E+11),(d0,d1)):
        q=p+e
        assert 529000<=q<=562500 and y>=133600 and a0<=50000<=Q(d,2)
        for j,alphas in enumerate(((a0,50000),(50000,Q(d,2)))):
            for a in alphas:
                l,r=(d-a,e+a) if j==0 else (e+a,d-a)
                s=q-l
                f=y-l
                h=2*q+f-M
                assert 0<=r<=s
                out[j].append((f,133600-f,2*M-3*(y+s),s-h-2*r,s-2*h,2*y+2*r-3*h))
                count+=1
    got=[tuple(map(min,zip(*t))) for t in out]
    assert min(got[0]+got[1])>=10
    allmins.extend(got)
    print(name,*got)
assert count==576
print("vertices:",count,"minimum gates:",min(x for row in allmins for x in row))
