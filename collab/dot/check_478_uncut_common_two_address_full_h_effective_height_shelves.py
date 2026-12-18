from itertools import product

def raw_shelf(T,V,mixed=True):
    out=[-10**12]*3
    for a,b,c,p,eta,s in product(*[(a-5,a+5) for a in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-eta+s
        for g in (f-1000,f):
            for zr,ze in ((0,0),(g,0),(0,g)) if mixed else ((0,0),(g,0)):
                z=zr+ze
                for zu in (0,zr):
                    zw=zr-zu
                    vtop=g+2*s if V is None else V
                    assert vtop<=g+2*s
                    for v,ch,h,d in product((0,vtop),(0,2000),(0,s),(0,3100)):
                        assert 0<=h<=s<2*s<T+d
                        beta=v-g-2*s
                        for x in (0,h,2*s,T+d):
                            ct=min(x,h+max(0,x-2*s))
                            base=(381952-128*d+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                                  +32*max(0,1000000-ch+T-x-8*s-z)
                                  +14*max(0,1000000-ch-beta-x-5*s-z))
                            align=max(0,2*(v+h-4*s-zu)+x-zr-g,
                                        2*(v+h+x-6*s-g-zu))
                            non=max(0,v+h-4*s-zr-zu-2*ze,
                                      v+h+x-6*s-zr-zu-2*ze,
                                      h+g+x-4*s-2*zr-zu-2*ze,
                                      h+g+2*x-6*s-2*zr-zu-2*ze)
                            rows=(base+64*ze,base+64*ze+32*align,base+96*ze+64*non)
                            out=[max(x,y) for x,y in zip(out,rows)]
    return tuple(out)


rows={
    (337000,None):(-2314304,-76192,-1410272),
    (383000,280000):(-2158208,-1201440,-183488),
    (379000,290000):(-1774208,-305440,-311488),
    (368000,300000):(-1838208,-81440,-934176),
    (354000,310000):(-2094208,-145440,-1190176),
}
for (T,V), expected in rows.items():
    assert raw_shelf(T,V)==expected
print("native table:",rows,"/256000000")

sig,g=147650,27700
f=146161+147033+147325-499179-60769+sig
assert f-1000<=g<=f and g+2*sig==323000
witnesses=[(323000,336900),(279900,382900),(289900,378900),(299900,367900),(309900,353900)]
old=[]
for (v,T),(outerT,outerV) in zip(witnesses,rows):
    assert v<=g+2*sig and v<=(outerV if outerV is not None else g+2*sig)
    assert 2*sig<T<outerT<443100 and v>213700
    xi=T
    beta=v-g-2*sig
    # True e=c=d=B=1, actual full h, and delta b=1.
    common=(381952+64*(5*sig-1000000+beta+min(xi,sig+max(0,xi-2*sig)))
                +32*max(0,1000000+T-xi-8*sig)
                +14*max(0,1000000-beta-xi-5*sig))
    old.append(common+64*max(0,v+xi-4*sig))
assert old==[177152,548352,1316352,1188352,676352]
print("positive old product floor on attained inner dyads:",old)
