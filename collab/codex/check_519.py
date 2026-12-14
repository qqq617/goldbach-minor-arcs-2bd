"""Check the two closed boxes and the gap between the two choices of U."""
from itertools import product


def verify():
    for name,ys,vs,am in [
        ('I',(25995,26005),(29965,30280),290),
        ('II',(26695,26705),(29390,29580),590)
    ]:
        values=[]
        for y,v,a,p,e in product(ys,vs,(0,am),(49995,50000),(6245,6250)):
            q=p+e
            d=p-v
            f=y+a+v-q
            assert f==y+a-d-e
            h=y+a+v+q-100000
            assert f<=(335 if name=='I' else 635)
            assert 3*(y+a+v)<200000 and y+a<2*v
            assert 2*h+a-v<=-2500 and 2*h-y<=-355
            values.append((f,2*h+a-v,2*h-y))
        print(name,len(values),'vertices, maxima',list(map(max,zip(*values))))
        count=0
        lim=0
        for v,a in product(range(vs[0],vs[1]+1),range(am+1)):
            if name=='II' and v==29390:
                continue
            if ys[0]+a+v-56250<1:
                if name=='II':
                    assert v+a<29556 and a<166 and 49995-v>20439+a
                else:
                    assert v+a<30256
                lim=max(lim,a)
                count+=1
        print(name,'possible residual points on 1e-5 grid',count,'max a',lim)


def old():
    for y,q,f in product((25995,26705),(56240,56250),(1,635)):
        h=2*q+f-100000
        assert 2*f+h-y<=-10000
        assert 4*q+5*f+2*y<=4*71000
        assert 2*q+2*f+3*y<=2*97000
        assert 10*y<27*h and 20*y<67*h and 100000+f<4*y
    for y,z,v in [(26700,28700,29400),(26700,28700,29550),
                  (26000,29000,30000)]:
        q=56250
        assert y+v-q<=0 and z+2*v+2*q>=200000
    print('8 vertices of the old bound and 3 strict-test obstructions')


def finite():
    verify()
    old()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(519,'SecondLeftSlotAtTheRightCut')
