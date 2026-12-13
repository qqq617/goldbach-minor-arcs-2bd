"""Independent quadratures for (4)–(6) in 364. Requires mpmath 1.3.0."""
from mpmath import mp


def hstar(t):
    return (mp.exp(-t**2)*(t**2+mp.mpf('2.25'))*(t**2+mp.mpf('6.25'))
            / ((t**2+49)*(t**2+64)))


def contour(x, depth):
    step = mp.mpf(1)/20
    ans = mp.mpc(0)
    for n in range(-200, 201):
        t = step*n-1j*depth
        ans += t*hstar(t)*mp.besselj(2j*t, x)/mp.cosh(mp.pi*t)
    return ans*step*2j/mp.pi


def shifted_kernel():
    # Contours through Im t = 0, -1 and -2 straddle just one pole at -i/2.
    for x in map(mp.mpf, ('0.0625', '0.375', '1', '4', '12')):
        main = (2/mp.pi)*hstar(0.5j)*mp.besselj(1, x)
        first, second, third = (contour(x, depth) for depth in range(3))
        discrepancy = max(abs(first-second-main), abs(second-third))
        assert abs(main) > mp.mpf('1e-7')
        assert discrepancy < mp.mpf('1e-22')
        print("shift", x, "absolute error", mp.nstr(discrepancy, 4), flush=True)


def holomorphic():
    count = 0
    for V in (4, 8, 16):
        # Rational test values on the odd lattice. No asymptotic replacement.
        jset = list(range(V+1, 2*V, 2))
        for x in (mp.mpf('0.5'), mp.mpf('8'), mp.mpf('60')):
            vals = [(j, mp.mpf(j-V)**3*(2*V-j)**3/V**6) for j in jset]
            expected = sum(2*j*(1j)**(j+1)*F*mp.besselj(j, x) for j, F in vals)
            total = mp.mpc(0)
            for n in range(256):
                z = 2*mp.pi*n/256
                total += mp.exp(1j*x*mp.cos(z))*sum(
                    j*F*mp.exp(-1j*j*z) for j, F in vals)
            assert abs(2j*total/256-expected) < mp.mpf('1e-29')
            count += 1
    return count


def ode():
    def op(f):
        def applied(x):
            return x*x*(mp.diff(f, x, 2)+f(x))+x*mp.diff(f, x)
        return applied
    count = 0
    for z in (mp.mpf('0.125'), mp.mpf('3.75'), mp.mpf('40')):
        for nu in (1, 3, 15, 0.0625, -0.125, 1j, 9j):
            def f(x):
                return mp.besselj(nu, x)
            assert abs(op(op(f))(z)-nu**4*f(z)) < mp.mpf('1e-25')
            count += 1
    return count


if __name__ == "__main__":
    mp.dps = 42
    print("holomorphic", holomorphic(), "iterated Bessel operator", ode(), flush=True)
    shifted_kernel()
