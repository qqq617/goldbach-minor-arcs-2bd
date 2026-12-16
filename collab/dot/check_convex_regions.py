"""Check the two convex hulls in the supplement. Run next to check_complementary_coverage.py."""
from fractions import Fraction as F
from itertools import product
from check_complementary_coverage import rows

hulls = (
    ("31.02","47.12","47.02","47.23","47.27"),
    ("31.02","47.12","47.01","47.27"),
)

def margins(center,r):
    tests=[]
    for x,y,z,w,p,e in product(*[(u-r,u+r) for u in center]):
        q=p+e
        assert 139380<=x<=188400 and min(y,z,w)>=139380
        assert 529000<=q<=562500 and p<=500000 and e<=62500
        def m(u):
            return max(2*u+3*q-2000000, F(u,3)+2*q-1000000)
        d0=min(x,F(p,3))-500
        tests.append([y-m(z),z-m(w),F(p,2)-m(y),w-F(p,2),
                      d0+e-m(y),w-e-m(y),2*w-q])
    return [min(a) for a in zip(*tests)]

if __name__=="__main__":
    for i,ids in enumerate(hulls):
        tests=[margins(*rows[key][:2]) for key in ids]
        vals=[min(a) for a in zip(*tests)]
        out=vals[:5]+[vals[5+i]]
        assert min(out)>0
        print(i+1,' '.join(map(str,out)))
