from itertools import product
out=[]
for V,T,H in ((213700,443100,-1),(284400,443100,6000),(0,332800,-1),(0,404500,6000)):
    mx=-10**10
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        assert 0<h<2*s<T
        for g in (f-1000,f):
            for zR,zE in ((0,0),(g,0),(0,g)):
                z=zR+zE
                for zu2,zw2 in ((0,0),(2*zR,0),(0,zR),(zR,zR)):
                    assert zu2>=0 and 0<=zw2<=zR and zu2+zw2<=2*zR
                    for v,t,ch in product((0,V or g+2*s),(0,h,T),(0,2000)):
                        u=T-t
                        beta=v-g-2*s
                        ct=min(t,h+max(0,t-2*s))
                        K=(2*(381952+64*zE+64*(5*s-1000000+ch+beta+ct))
                           +32*zu2+96*zw2
                           +32*max(0,2*(2*(v+t-4*s)-3*zE-2*zR)-zu2+zw2)
                           +64*max(0,1000000-ch+u-8*s-z)
                           +28*max(0,1000000-ch-beta-t-5*s-z))
                        mx=max(mx,K)
    assert mx%2==0
    out.append(mx//2)
assert out==[-58432,-74112,-183744,-72064]
print(out)
