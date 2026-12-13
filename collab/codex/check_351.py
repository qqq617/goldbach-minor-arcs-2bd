"""Numerical checks of 351 with mpmath 1.3.0. No theorem by quadrature."""
from itertools import product
from math import isqrt
from mpmath import mp


def kernel(t, z):
    """Use the actual two different Bessel functions in the trace formula."""
    u = 4*mp.pi*mp.sqrt(abs(z))
    if z < 0:
        return 2*mp.cosh(mp.pi*t)*mp.besselk(2j*t, u)
    if not t:
        return -mp.pi*mp.bessely(0, u)
    return (mp.besselj(2j*t, u)-mp.besselj(-2j*t, u))*(
        0.5j*mp.pi/mp.sinh(mp.pi*t))


def series(t, z):
    a = 4*mp.pi**2
    total = 0
    if not t:
        coeff = mp.mpf(1)
        for j in range(74):
            total += coeff*(2*mp.digamma(j+1)-mp.log(a*abs(z)))
            coeff *= -a*z/(j+1)**2
        return total
    for nu in (-1, 1):
        r = 1j*nu*t
        coeff = nu*0.5j*mp.pi/mp.sinh(mp.pi*t)*(a*abs(z))**r/mp.gamma(1+2*r)
        for j in range(74):
            total += coeff
            coeff *= -a*z/((j+1)*(1+j+2*r))
    return total


def mellin_func(t, delta, eps, scale):
    """Gaussian times (1+0.7y). Sum the parity-compatible powers in (4)."""
    a = 4*mp.pi**2*scale
    parts = []
    for nu in ((-1, 1) if t else (0,)):
        r = 1j*nu*t
        start = (nu*0.5j*mp.pi/mp.sinh(mp.pi*t)*a**r/mp.gamma(1+2*r)
                 if t else mp.mpf(1))
        for i, poly in enumerate([1, mp.mpf('0.7')]):
            j0 = (delta-i) % 2
            coeff = start*poly/2
            if j0:
                coeff *= -eps*a/(1+2*r)
            seq = []
            for j in range(j0, 33, 2):
                seq.append((coeff, 0 if t else 2*mp.digamma(j+1)-mp.log(a)))
                coeff *= a**2/((j+1)*(j+2)*(1+j+2*r)*(2+j+2*r))
            parts.append((r+i+j0, seq))

    def calc(s):
        ans = 0
        for shift, seq in parts:
            x = (s+shift)/2
            g = mp.gamma(x)
            d = 0 if t else mp.digamma(x)
            for coeff, extra in seq:
                ans += g*coeff*(1 if t else extra-d/2)
                g *= x
                if not t:
                    d += 1/x
                x += 1
        return ans
    return calc


def example(t, delta, eps, step, height):
    """An entire completed model. Use L(s+it,chi)L(s-it,chi), chi real.
    Its root number is +1. Thus the dual coefficients in (9) have the
    factor (-1)^delta. No actual cusp coefficients are being sampled.
    """
    chi = [0, 1, -1] if delta else [0, 1, -1, -1, 1]
    d = len(chi)
    Y, scale = mp.mpf('4.1'), mp.mpf('0.0031')

    def lam(n):
        z = 0
        for a in range(1, isqrt(n)+1):
            if n % a == 0:
                z += (1 if a*a == n else 2*mp.cos(t*mp.log(mp.mpf(a*a)/n)))
        return chi[n % d]*z

    def L(s):
        return sum(chi[j]*mp.zeta(s, mp.mpf(j)/d) for j in range(1, d))/d**s

    def weight(y):
        return (1+mp.mpf('0.7')*y)*mp.exp(-y*y)*kernel(t, eps*y*scale)

    direct = sum(lam(n)*(weight(n/Y)+(-1)**delta*weight(-n/Y))
                 for n in range(1, 36) if chi[n % d])
    mel = mellin_func(t, delta, eps, scale)

    def gamma_factor(w):
        return (mp.pi**(-w-delta)/4 * mp.gamma((w+delta+1j*t)/2)
                * mp.gamma((w+delta-1j*t)/2))

    def inverse(w):
        z = L(w+1j*t)
        z *= L(w-1j*t) if t else z
        return (2*Y/d * (d*d/Y)**w * mel(1-w) * z
                * gamma_factor(w)/gamma_factor(1-w))

    b = mp.mpf('2.5')
    # Conjugate symmetry reduces the cost by a factor of two.
    val = mp.re(inverse(b))
    for i in range(1, int(mp.ceil(height/step))+1):
        val += 2*mp.re(inverse(b+1j*i*step))
    dual = val*step/(2*mp.pi)
    return direct, dual, abs(direct-dual)/max(1, abs(direct))


def main():
    mp.dps = 68
    err, count = 0, 0
    for t, sig, size in product([mp.mpf(0), mp.mpf('1e-19'), mp.mpf('0.69'),
                                 mp.mpf('8.2'), mp.mpc(0, 7)/64],
                                (-1, 1), ('1e-18', '0.0003', '0.009', '0.1', '1')):
        z = sig*mp.mpf(size)
        ref = kernel(t, z)
        err = max(err, abs(ref-series(t, z))/max(1, abs(ref)))
        count += 1
    print("Bessel", count, "max error", mp.nstr(err, 7), flush=True)
    assert err < mp.mpf('1e-39')
    mp.dps = 33
    for t, delta in product((mp.mpf(0), mp.mpf('0.69'), mp.mpc(0, 7)/64), (0, 1)):
        eps = 1 if (t == 0) == (delta == 0) else -1
        direct, dual, err = example(t, delta, eps, mp.mpf('0.43'), 92)
        print("tau, parity, sign", t, delta, eps, mp.nstr(direct, 14),
              mp.nstr(dual, 14), mp.nstr(err, 5), flush=True)
        assert err < mp.mpf('1e-14')


if __name__ == "__main__":
    main()
