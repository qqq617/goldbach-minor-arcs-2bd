from fractions import Fraction as F
from itertools import product


def check_frame():
    frame = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    alpha, eta, gcut = F(".018"), F(".048"), F(".0044")
    rows = []
    for x,y,d,z in product(*frame):
        c = x+y+d
        f,h = c-z,c+z-1
        alias = alpha+h-y+eta
        assert alias < -F(".021")
        assert eta-gcut > F(".043")
        assert c-alpha-h-eta > max(x,d)  # conditional m-window T/r
        assert c-eta > max(x,d)+y       # narrow c-window vs r*s
        for r in (x,d):
            nu = r+2*y-c+eta
            assert nu < min(r,y)
        delta_error = 2*f-2*eta
        mixed = alpha+h-y+3*eta/2
        diag = 2*f+h-y-alpha
        same_odd = 2*f-2*y-alpha
        for r,E in ((x,d),(d,x)):
            other_mixed = eta/2+E-y
            assert other_mixed < 0
            if r==x:
                bx = 3*r/2+2*y+h-1-alpha+max(0,mixed,other_mixed)
            else:
                bd = 3*r/2+2*y+h-1-alpha+max(0,mixed,other_mixed)
        rows.append((delta_error,mixed,bd,bx,diag,same_odd,alias))
    maxima = tuple(map(max,zip(*rows)))
    assert maxima == tuple(map(F, ("-.000480",".002610","-.022540",
                                  "-.097555","-.009970","-.442580",
                                  "-.021390")))
    return len(rows),maxima


def check_negative_four_IE():
    count = 0
    for seed in range(1,100):
        amps, marks = (2,3,5), (7,11,13,17)
        amplitudes = {}
        for a,s in product(amps,marks):
            z = 0j
            for j in (-2,-1,1,2):
                h = ((seed*a+j*s)%13-6)+1j*((seed*s-j*a)%11-5)
                # Different complex per-wave coefficients, with the actual
                # second copy taken by conjugation. Incorporate a positive
                # single-wave mark scale into the exact same test.
                z += h * s * (int((a+j+s+seed)%7==0)-int((a+j)%5==0))
            amplitudes[a,s] = z
        square = lambda x: (x*x.conjugate()).real
        whole = square(sum(amplitudes.values()))
        by_amp = sum(square(sum(amplitudes[a,s] for s in marks)) for a in amps)
        by_mark = sum(square(sum(amplitudes[a,s] for a in amps)) for s in marks)
        both = sum(square(z) for z in amplitudes.values())
        mixed = -sum((amplitudes[a,s]*amplitudes[b,t].conjugate()).real
                     for a,s,b,t in product(amps,marks,amps,marks)
                     if a!=b and s!=t)
        assert mixed == -whole+by_amp+by_mark-both
        assert mixed <= by_amp+by_mark
        count += 1
    return count


if __name__ == "__main__":
    n,m = check_frame()
    print(f"{n} exact Gaussian/cap corners:", ", ".join(f"{float(v):.6f}" for v in m))
    print(check_negative_four_IE(), "exact negative four-group comparisons")
