"""Exact interval certificates for the eight A/B diagnostics of Claude 099.
No repository files, floats, or non-standard packages are needed.
"""
from fractions import Fraction as F
from itertools import product

# Units of 1e-6 for all input coordinates, radii, and fixed divisor cuts.
# Coordinates as printed in Codex 463, not exact original samples.
# A = Y / De, B = Z / De, C = W / De, D = Y / D, E = W / V.
rows = {
    "31.02": ((156487,263809,287852,291852,499765,57595), 150,
              (("A",204000),("D",None))),
    "47.12": ((156726,261480,286514,295279,497557,59996), 800,
              (("A",194000),("B",210000),("D",None))),
    "47.01": ((169787,275153,275774,279286,497324,61073), 25,
              (("A",190000),("C",218125),("E",None))),
    "47.02": ((179523,272348,274010,274118,495144,58057), 800,
              (("A",212000),("D",None))),
    "47.23": ((178707,270045,274678,276570,495735,59214), 500,
              (("A",209000),("D",None))),
    "47.27": ((171105,272110,276421,280364,497401,60041), 250,
              (("A",193000),("C",219000),("D",None))),
    "31.16": ((166098,275288,275554,283060,499582,61696), 100,
              (("-",173500),("A",195000),("C",219000),("E",243000),("D",None))),
    "47.18": ((186136,267076,273256,273532,498426,61750), 100,
              (("A",185000),("C",211500),("-",215500),("D",None))),
}


def bound(center,radius,plan):
    left = min(center[0]-radius, F(center[4]-radius,3))-500
    right = F(center[4]+radius,2)
    starts = [left] + [d for label,d in plan[:-1]]
    ends = [d for label,d in plan[:-1]] + [right]
    assert all(a < b for a,b in zip(starts,ends))
    out = []
    for (label,_),a,b in zip(plan,starts,ends):
        if label == '-':
            out.append((label,a,b,None))
            continue
        triples = []
        for v in product(*[(c-radius,c+radius) for c in center], (a,b)):
            x,y,z,w,p,e,d = v
            q = p+e
            assert 139380 <= x <= 188400 and min(y,z,w) >= 139380
            assert p <= 500000 and e <= 62500 and 529000 <= q <= 562500
            u,l = {'A':(y,d+e), 'B':(z,d+e), 'C':(w,d+e),
                   'D':(y,d), 'E':(w,p-d)}[label]
            s = q-l
            f,h = u-l,u+s+q-1000000
            triples.append((f,s-2*h,2*u-3*h))
        m = tuple(map(min,zip(*triples)))
        assert min(m)>0, (label,a,b,m)
        out.append((label,a,b,m))
    return out

if __name__ == '__main__':
    nr = 0
    for name,(center,r,plan) in rows.items():
        print(name, 'radius',r)
        assert abs(sum(center[:4])-1000000) <= 2
        for label,a,b,m in bound(center,r,plan):
            print(' ',label,str(a),str(b), ('OPEN' if m is None else ' '.join(map(str,m))))
            nr += m is not None
    print(nr, 'closed intervals;', nr*128, 'vertex tests')

# Exclusions on the smaller actual b-divisor D (D*V = b).
# For notes 417, 528: (start,end,U,l,marked slot) ; no mark means 528.
# For e-rows, J divides e. Use J in place of D in the exponent checker.
excl = {
 "31.16": [
   (10000,21000,"ZW","Ve","Z"),(21000,35000,"YZ","Ve","Y"),
   (51500,62000,"XW","V","X"),(62000,82800,"XY","V","Y"),
   (91000,103600,"X","De","X"),(113000,124000,"XW","Ve","X"),
   (124000,144600,"XY","Ve","Y"),(152400,165400,"X","D","X"),
   (173500,195000,"Y","De",None),(195000,219000,"W","De",None),
   (219000,243000,"W","V",None),(243000,250000,"Y","D",None)],
 "47.18": [
   (14200,30000,"ZW","Ve","Z"),(30000,55000,"YZ","Ve","Y"),
   (55000,83300,"XY","V","Y"),(101700,118000,"XW","Ve","W"),
   (118000,145000,"XY","Ve","Y"),(154000,185000,"Y","De",None),
   (185000,211500,"W","De",None),(215500,250000,"Y","D",None)]
}
excl_e = {
 "31.16": [(3500,20000,"ZW","be/J","Z"),(20000,34000,"YZ","be/J","Y")],
 "47.18": [(3600,34000,"YZ","bJ","Y")],
}
def inspect(name,rule):
    center,radius,_=rows[name]
    t=radius+1 # slack for uniform little-o(1) scale errors
    low,high,U,L,mark=rule
    all_m=[]
    for x,y,z,w,p,e,d in product(*[(c-t,c+t) for c in center], (low,high)):
        v=dict(zip("XYZW",(x,y,z,w)))
        q=p+e
        assert min(v.values()) >= 139380 and x<=188400 and 529000 <= q <= 562500
        nu=sum(v[k] for k in U)
        ell={"D":d,"V":p-d,"De":d+e,"Ve":q-d,"be/J":q-d,"bJ":p+d}[L]
        f=nu-ell
        h=2*q+f-1000000
        if mark:
            s=v[mark]
            assert mark in U and s<=279000
            m=(f-150, s-h-2*f-200, 4*(749800-q)-5*f-2*s,
               2*(999800-q-f)-3*s)
        else:
            m=(f,q-ell-2*h,2*nu-3*h)
        all_m.append(m)
    m=tuple(map(min,zip(*all_m)))
    assert min(m)>0,(name,rule,m)
    return m
if __name__=="__main__":
    for name,rs in excl.items():
        for rule in excl_e[name]+rs:print(name,rule,inspect(name,rule))

from itertools import combinations_with_replacement as tuples

cases = {
 "31.16": (165300,10000,[(35000,51500),(82800,91000),(103600,113000),
                         (144600,152400),(165400,173500),(325900,334500)],
                        {(4,5),(4,4,4)}),
 "47.18": (160000,5000,[(5000,14200),(83300,101700),(145000,154000),
                         (211500,215500),(282700,287300)],{(3,4)})
}

def check_shapes(name):
    center,radius,_=rows[name]
    t=radius+1
    pmin,pmax=center[4]-t,center[4]+t
    emin,emax=center[5]-t,center[5]+t
    k,omega,iv,expected=cases[name]
    lam=excl_e[name][0][0]
    assert k+300<min(center[0]-t,F(pmin,3))
    assert 2*lam < 34000 and emin>lam and emax<68000
    assert all(l[1]==r[0] for l,r in zip(excl_e[name],excl_e[name][1:]))
    assert excl_e[name][-1][1]==34000
    assert any(l < k-omega-1 and k+1 < r for l,r,*rest in excl[name])
    assert iv[-2][0]>k and k<pmin/3
    # Exhaust the smaller side; the complement of a single large group
    # has size >= k - o(1), hence cannot be in any band except iv[-2].
    cursor=omega
    for l,r in sorted(iv[:-1]+[(a,b) for a,b,*_ in excl[name]]):
        assert cursor==l
        cursor=r
    assert cursor>=F(pmax,2)
    assert iv[-3][1]<k-1
    assert iv[-1][0] <= pmin-iv[-2][1] <= pmax-iv[-2][0] <= iv[-1][1]

    def admissible(z):
        # Necessary conditions only: disjoint interval tests may overcount.
        # Test each nonempty proper subset and complementary total constraint.
        for mask in range(1,(1<<len(z))-1):
            a,b=(sum(iv[x][j] for i,x in enumerate(z) if mask>>i&1)
                 for j in range(2))
            c,d=(sum(iv[x][j] for i,x in enumerate(z) if not (mask>>i&1))
                 for j in range(2))
            if not any(max(a,pmin-d,l) <= min(b,pmax-c,r) for l,r in iv):
                return False
        return True

    todo=[(i,j) for i,j in tuples(range(len(iv)),2)
          if iv[i][0]+iv[j][0] <= pmax and iv[i][1]+iv[j][1]>=pmin]
    seen=set()
    while todo:
        z=todo.pop()
        if z in seen:
            continue
        seen.add(z)
        # Every predecessor splits one part into its two smallest parts.
        for h in set(z):
            w=list(z)
            w.remove(h)
            for i,j in tuples(range(w[0]+1),2):
                if iv[i][1]+iv[j][1] < iv[h][0] or iv[i][0]+iv[j][0]>iv[h][1]:
                    continue
                new=(i,j,*w)
                if admissible(new):
                    todo.append(new)
    assert seen==expected,(name,seen)
    assert all(iv[z[0]][0]>k for z in seen)
    return sorted(seen)

if __name__=='__main__':
    print(sum(len(excl[n])+len(excl_e[n]) for n in cases)*128,'extended vertex tests')
    for name in cases:
        print(name, 'surviving shapes (zero based)',check_shapes(name))

def sharpen():
    for name in cases:
        center,radius,_=rows[name]
        t=radius+1
        k,omega,iv,_=cases[name]
        lam=excl_e[name][0][0]
        checks=[]
        widths=[]
        for x,y,z,w,p,e,d,c in product(*[(v-t,v+t) for v in center],iv[-2],(0,lam)):
            q=p+e
            if name=="47.18":
                # 528, ell=d+e-c: first inequality must fail by threshold 10
                ell=d+e-c
                f=w-ell
                h=f+2*q-1000000
                checks.extend([q-ell-2*h,2*w-3*h])
                # 528, ell=d+c: second inequality must fail by threshold 10
                ell=d+c
                f=y-ell
                h=f+2*q-1000000
                checks.extend([f,2*y-3*h])
                widths.append(2*y+3*q-2000000-w+e+20)
            else:
                # 417, X / D: retain f < 160 to give margin over 150.
                f=x-d
                h=f+2*q-1000000
                checks.extend([x-h-2*f-200,4*(749800-q)-5*f-2*x,
                               2*(999800-q-f)-3*x])
                # 528, Y / De: second inequality must fail by threshold 10
                ell=d+e
                f=y-ell
                h=f+2*q-1000000
                checks.extend([f,2*y-3*h])
                widths.append(p-2*x+320)
        assert min(checks)>100
        assert max(widths)=={"31.16":168009,"47.18":3928}[name]
        print(name, 'minimum other slack, maximum auxiliary bound:', min(checks), max(widths))

if __name__=='__main__':
    sharpen()
