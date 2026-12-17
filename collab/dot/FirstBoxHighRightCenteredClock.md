# Restoring and centering the actual finite-clock principal

Use the whole physical tuple clock of c193718f on the literal wide \(z,z',h\) geometry complement of 2a3f5b81, in the same positive signed-dyadic \(g\) majorant and fixed real modes. This concerns the **finite constant-constant principal on tagged tuples**, not the integrated dual-ray principal of 14e5bacb and not the untagged shifted sector. The actual \(k\)-support of the physical clock is crucial.

Write the primitive clock as \((j,n)=(j_0,n_0)\) with \(n>0\) and \((j,n)=1\), and set
\[
 \omega(j,n)=\sum_{k\in\mathbb Z}
                  w_G(k n/G)\,w(-k j/T),\qquad T=NS,\quad V=S/K.
\]
This is nonnegative for the two positive weights chosen in the contraction. Its actual support has \(n\ll G\), \(|j|\asymp Tn/G\), correct opposite \(j\)-sign to the \(g\)-dyad, and \(k=0\) is absent. For a dyad \(n\asymp W\) on this support, \(\omega\ll G/W\). The conditions \(u\) true prime, \((A,u)=1\), and \((j,u)=1\) are the original left unit and matched primitive clock conditions. Every clock on this finite support has \(L_0\asymp S/n\gg S/G\), hence automatically is large at the cutoff of c193718f. This uses the discrete support in \(k\) and fails for an arbitrary continuously resonant dual ray.

## 1. Restore the whole integer geometry on this principal

At fixed clock and \(u\), let \(z_0\equiv-An\bar j\pmod u\) be the canonical nonzero lift, and write
\[
 z=z_0+u\beta,\qquad z'=z_0+u\beta',\qquad h=\beta'-\beta,\qquad
 L_0^{\rm int}=(z_0j+An)/u .
\]
The label \(L_0^{\rm int}\) is an integer, not the ray scale. The precise first two-slot summand, before the right diagonal is added, consists of the actual prime coefficients \(\beta_r\overline{\beta_{r'}}\), the first hat \(\widehat\phi_r(-K(z_0+u\beta)/(ur))\) and the conjugate of the independent opposite hat at \(r',\beta'\), with the actual right conditions
\[
 r\mid j\beta+L_0^{\rm int},\qquad
 r'\mid j\beta'+L_0^{\rm int}.
\]
These are exactly the divided clock locks, since \(u\) is a unit at the right primes. Each is initially paired with its own \(r\nmid z\) or \(r'\nmid z'\) b-Poisson unit gate. No prime coefficient or hat argument is discarded.

To restore the integer geometry, take common Schwartz tails \(|z|,|z'|\ll NV A^\eta\) just for estimates, with arbitrarily small \(\eta>0\), giving \(O_\epsilon(A^\epsilon V)\) indices on each side; no hard tail is retained in the identities. If both divisor integers are nonzero, they determine the right primes divisor-wise after fixing the clock and the two indices, independently of all coefficient signs. For fixed clock, the absolute principal tally on either short numerator interval \(|z|\le Z_*=A^{.4096}\) or \(|z'|\le Z_*\) is \(O_\epsilon(A^\epsilon V(1+Z_*/N))\), taking the original hats bounded just on these counted pairs. The \(|h|\le H_*=A^{.1196}\) tally is \(O_\epsilon(A^\epsilon V(1+H_*))\). This bound also handles any union by disjoint choice and never sums a restricted Fourier d-ray.

There are at most \(O(N W(TW/G))\) choices of \((u,n,j)\) on the \(W\)-shell; multiply by \(K^2\omega\) with \(\omega\ll G/W\). In the target units \(N^2S^3\) after cancellation of the inherited outside \(F\), the costs are at most
\[
       A^\epsilon\, W\,\frac{Z_*}{NV},
       \qquad
       A^\epsilon\, W\,\frac{H_*}{V}.
\]
Since \(W\ll G\ll F\), the enclosing exponent losses are at most \(-.000165\) and \(-.000115\), respectively. The shells are combined at logarithmic cost and the choices of \(\epsilon,\eta\) stay below the strict margins.

For a zero first or second integer, \(zj+An=0\) or \(z'j+An=0\), whence \(j\mid An\). For fixed \(u,n\) there are divisor-many such \(j\), and the zero numerator is fixed. A single zero has \(O(S)\) choices of its own free right prime; the other numerator has \(O_\epsilon(A^\epsilon V)\) choices and its nonzero lock recovers its right prime. Both zero forms force \(z=z'\) and allow \(O(S^2)\) right pairs. Including the finite \(k\)-weight, the two normalized costs are \(GK/(NS)\) and \(GK^2/(NS)\), respectively, up to \(A^\epsilon\). This includes both signs and all intersections of the restored geometric boundary. No inverse at a zero integer is used.

## 2. Exact slot centering at the complete integers

There is no hit from \(r\mid j\): as \(n\ll G<r\) and \(A\) is an \(r\)-unit, \(r\mid j\) implies \(r\nmid L_0^{\rm int}\). Exclude these \(r\)'s before defining the centered table. For every \(r\nmid j\), any true hit has \(r\nmid z\), because \(zj+An=0\bmod r\) and \(An\) is a unit. Thus at a true hit the original right gate is automatic, and the centered scalar baseline may be written on the **whole** integer \(\beta\) line with no artificial nonunit subtraction. The opposite statement at \(r'\) is identical.

The exact zero for every such slot, including every \(z_0\), is
\[
 \sum_{\beta\in\mathbb Z}\widehat\phi_r\!\left(-\frac{K}{r}
                            \left(\beta+\frac{z_0}{u}\right)\right)
      =\frac rK \sum_{m\in\mathbb Z}
                    \phi_r(mr/K)e(mz_0/u)=0.
\]
The sign on the right follows from the stated additive Fourier convention. Here the b-test \(\phi_r\) is the original fixed-mode smooth cap with support in a fixed compact band **away from zero in \(b/K\)**. For \(m=0\) its value is exactly zero. For \(m\ne0\) one has \(|m r/K|\gg1\) eventually, uniformly in \(r\), so these points all lie outside its original compact support. The constant bound and the arbitrary Schwartz tail estimates do not replace this exact support argument; in particular a previously truncated \(\beta\)-sum would not have this zero.

Define the genuine centered clock table
\[
 C_{u,j,n}(r)=\sum_{\beta\in\mathbb Z}
       \left(\mathbf1_{r\mid j\beta+L_0^{\rm int}}-\frac1r\right)
          \widehat\phi_r\!\left(-\frac{K(z_0+u\beta)}{u r}\right)
              \qquad (r\nmid j).
\]
The centering is exact by the preceding identity on the *restored* integer geometry. Equivalently the uncentered slot is \(K^{-1}\sum_b\phi_r(b/K)e_{ur}(-An b\bar j)\) by the same original b-Poisson (the whole unit is legitimate since \(r\nmid j\) and \(u\nmid j\)). The first slot is \(C_{u,j,n}(r)\) and the opposite is its own corresponding \(\overline{C_{u,j,n}(r')}\) with the original opposite hat. This refers to the squared norm of one fixed common mode; no positivity of a mixed mode with different independent input families is assumed.

## 3. The physical right diagonal and the exact residual

The added same-right diagonal is also strictly bounded. On the effective \(\beta\)-interval each \(r\nmid j\) has at most one hit since the interval diameter is \(O(V A^\eta)<r\). The centered sum equals its uncentered hit sum, so outside the zero integer the sum over all \(r\) of squared per-slot magnitudes is \(O_\epsilon(A^\epsilon V)\), counting the divisor primes for each \(\beta\); the true bounded prime coefficients and rapidly decaying tails are included. At the exceptional \(j\mid An\) one may add \(O_\epsilon(A^\epsilon S)\) instead, summing over divisor-many \(j\)'s just as above. Against the target the general diagonal costs \(W/V\ll G/V\), exponent at most \(-.119715\); the exceptional extra costs \(GK^2/(NS^2)\), exponent at most \(-.557215\).

Consequently, up to the strict errors above, the finite-clock principal is the genuine full square
\[
 K^2\sum_{\text{actual finite clocks }u,j,n}
       \omega(j,n)
       \left|\sum_{r\nmid j}\beta_r C_{u,j,n}(r)\right|^2.
\]
All sign that can help this principal lies in the prime/hat table **inside** the clock, or in its fully expanded distinct-prime covariance. The nonnegative clock factors themselves do not give cross-clock cancellation after this squaring. This is a centered target, not a bound for it, and says nothing about the separate untagged shifted sector or global closure.

[Finite clock, divisor and exact centering normalization checker](check_first_box_high_right_centered_clock.py).
