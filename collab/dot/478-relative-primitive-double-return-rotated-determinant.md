# #478 exact rotated determinant after a primitive double Voronoi return

**Structural diagnostic, not a signed estimate.** Fix the clean unraised holomorphic comparison at true level \(N=rp t_1t_2\), trivial character, signed nonzero k, and the same original real D and \(|\nu|\) tests and h weights as in [the one-sided return](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97) and [original left comb](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9f261f0e). This diagnostic concerns the full-basis, primitive \(z\) term, with the D and \(\nu\) columns open for both exact Voronoi formulas and **only** the divisor-one terms of inverse and direct good-Hecke at \(A\). The other Hecke divisors, original D/ν axes and old restorations for a selected primitive summand are not silently equated with this expression. There is no bound here for the original spectrum, or any inference from the previously withdrawn double-return estimate.

Set \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2\), all true primes distinct and coprime to Ak. Take the same-sign holomorphic pair with both normalized indices positive by simultaneous reflection. In the convention of the one-sided return, the conjugated first column has exterior \(e_{R'}(\epsilon|\nu|\bar k)\). The other column has \(D\)-twist \(e_Q(zD)\) and an exterior \(Q^{-1}\sum_{z\bmod Q}^{*}K_Q(Tz)\), where
\[
  K_Q(u)=\sum_h\omega_H(h)e_Q(-\epsilon h u).
\]
This is the primitive part of the literal original D comb (with \(D=\epsilon Th+Qa\)), not a restriction of the later physical variable \(\xi\). Use the usual \(\widehat f(\eta)=\int f(t)e(-\eta t)\,dt\).

## 1. Actual two cusp transports and real normalizers

Use determinant-normalized representatives \(W_F\) of the exact-divisor Atkin–Lehner operators. At denominator Q a representative of \(W_T\) taking \(\infty\) to \(z/Q\) is \(T^{-1/2}\left(\begin{smallmatrix}Tz&b_0\\N&T d_0\end{smallmatrix}\right)\) with \(T z d_0-Q b_0=1\). Its inverse takes \(z/Q+i y\) to \(-d_0/Q+i/(Q^2 T y)\). Consequently the left Voronoi atom after the good-Hecke divisor-one inverse is \(e_Q(-v\overline{Tz})\) at the regenerated positive index \(v\). The actual arch is \(J_{\kappa-1}(4\pi\sqrt{D v}/(Q\sqrt T))\) with real \(dD\), giving \(M/(Q\sqrt T)\) when normalized by \(D/M\). The original cusp \(W_{P'}\infty\) becomes \(W_{P'}W_T\infty\).

At denominator \(R'\) the complementary exact divisor is \(P'\). The same computation on the conjugated right column, with the indicated original sign at \(|\nu|\), gives atom \(e_{R'}(-\epsilon k\overline{P'}m)\), index \(m>0\), arch \(J_{\kappa-1}(4\pi\sqrt{|\nu|m}/(R'\sqrt{P'}))\) and amplitude \(N_1/(R'\sqrt{P'})\); see [the first transform and cusp-coefficient convention](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97) or [Kowalski–Michel–VanderKam, Appendix A](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf). The two usual \(2\pi i^\kappa\) factors are reciprocal in phase on the original two conjugate columns. On the full orthonormal space the common unitary slash \(W_{P'}\) moves the two regenerated columns to \(\infty,W_T\infty\), by the commuting exact-divisor involutions at this squarefree level. The divisor-one direct good-Hecke term rejoins \(A\) at \(v\); its normalized spectral index is \(A v\), not a new counting length. There is no additive twist attached to this Hecke join.

In this **specific \(W_T\) gauge**, the geometric matrices are exactly
\[
 \Gamma_0(N)W_T
 =\left\{T^{-1/2}
   \begin{pmatrix}T a_0 & b_0\\ N C&T d_0\end{pmatrix}:
     T a_0d_0-Q b_0 C=1\right\}.
\]
To check equality, multiply any matrix on the right by the inverse of a fixed one in this coset: the resulting integral determinant-one matrix has lower-left divisible by \(N\), and conversely left multiplication preserves the displayed conditions. The right scaling width is normalized to 1 since \(W_T\) normalizes \(\Gamma_0(N)\); both unipotent residue actions on \(a_0,d_0\) reduce modulo \(c=QC\). For the geometric positive lower-left take \(C>0\) and \((C,T)=1\). The geodesic modulus is \(c\sqrt T\), and the two exponent quotients are \(a_0/c,\ d_0/c\), with \(T a_0d_0\equiv1\pmod c\). Thus the mixed-cusp same-sign Petersson term has no diagonal (different cusps), Kloosterman \(S_c(m,A v\bar T)\) and factor \(1/(c\sqrt T)\), preserving the original harmonic \(\kappa-1\) in the usual normalized Fourier convention. This is the exact-divisor version of [Drappeau §4.1, Lemma 4.3](https://arxiv.org/html/1504.05549#S4.SS1); the displayed extra right Fourier phase for his different \(\sigma_{1/Q}\) scaling is **not** inserted into this \(W_T\) gauge.

Let \(m\asymp W,\ v\asymp V_D\) be actual positive smooth regenerated dyads, natural at \(W\asymp R'^2 P'/N_1,\ V_D\asymp Q^2 T/M\). Keep the two Voronoi integrals over the original compact \(|\nu|\) and D tests jointly. At the mixed Petersson step their joint real weight is multiplied by
\[
 J_{\kappa-1}\!\left(\frac{4\pi\sqrt{A m v}}{c\sqrt T}\right)
\]
and the actual smooth modulus dyad; denote the resulting test in \(m/W,v/V_D\) by \(\Psi_\kappa\). No independence of the two real inputs is presumed. The real scalars before their Poissons are exactly the Voronoi scalars above and \(1/(c\sqrt T)\), in addition to the original \(1/Q\) and original exterior physical and harmonic factors.

## 2. Both complete amplitudes and the exact idempotent

Open the Kloosterman root \(w\bmod c\), with \((w,c)=1\), as \(e_c(mw+A v\overline{T w})\). For m the true joint period is \({\mathcal L}=[c,R']=t_1c\), since \((C,T)=1\); for v it is \(c\), since \(Q\mid c\). The two Poissons, with the **full** joint Fourier hats, give complete real amplitudes \(W V_D\). In each variable the prefactor length/period from progression Poisson is multiplied by the full period from the finite residue sum. There is no \(1/{\mathcal L}\) or \(1/c\) gain hiding there; compare [the normalization correction](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/631a3e4f). If \(b,\xi\) are the *positive residue-lock labels* and can be signed integers, the arguments of \(\widehat\Psi_\kappa\) are \(-W b/{\mathcal L},-V_D\xi/c\). This sign is from \(\widehat f(\eta)=\int f(t)e(-\eta t)\,dt\) and the positive input additive phase. The literal locks are
\[
 b\equiv t_1w-\epsilon k\,p C\overline{P'}\pmod{t_1c},
 \qquad
 \xi+C\bar u\equiv A\overline{T w}\pmod c,\qquad u=Tz\bmod Q.
\]
In the first lock the inverse of \(P'\) is at \(R'\), in the second \(\bar u\) is at \(Q\) before multiplication by C. Multiplying the first lock by \(t_2\) gives
\[
  n+\epsilon k C\iota^\#\equiv T w\pmod{t_1c},
 \qquad n=t_2 b,\qquad \iota^\#=p\overline p_{r t_1}.
\]
In fact \(t_2\overline{P'}\equiv\overline p\pmod{r t_1}\), and its product with \(p C\) is lifted at the full \(t_1r p C\). The actual idempotent is \(1\bmod r t_1\) and \(0\bmod p\), not \(1\). This remains true at the repeated prime powers of C.

## 3. Rotated determinant, true active gates, and distinct zeros

The two locks reduce modulo C to \(n\xi\equiv A\bmod C\), so put
\[
 D_0=(n\xi-A)/C,\qquad D_1=D_0+\epsilon k\xi,\qquad J=u\xi+C,\qquad g=uD_0+n .
\]
The p and r reductions only follow after division by C in the *integer* congruence: multiply the v lock by \(n+\epsilon k C\iota^\#\), subtract A, divide by C, and then multiply by u modulo Q. This gives exactly
\[
 t_2\mid n,\qquad t_1\mid n+\epsilon k C,\qquad
 p\mid g,\qquad r\mid g+\epsilon kJ.
\]
Conversely the determinant integrality together with these gates and \((n,C)=1\) reconstructs one \(w\bmod c\): divide \(n+\epsilon k C\iota^\#\) by \(t_1\) in the integer lock and multiply by \(\overline{t_2}\pmod c\). Here \(t_2\) is a unit at \(t_1c\). Its unit at C is precisely \((n,C)=1\); the product congruence then forces its units at r,p since \(A\) is a unit there. Retaining \((n,C)=1\) is essential even if \(A\) is nonunit at C; no inverse of A mod C has been used. All gates are therefore equivalent on the original \(u\)-unit and \((C,T)=1\) support.

On this **full four-active** chart (not an omitted-flag graph):
* \(b\ne0\) and \(p\nmid b\) because \(n\equiv T w\bmod p\); \(n\ne0\). Also \(n+\epsilon kC\ne0\) since \(t_2\nmid kC\).
* \(n\xi-A\ne0\) since \(t_2\nmid A\), so C is a divisor of a fixed nonzero integer after \(t_2,b,\xi\) are fixed. Similarly \(D_1\ne0\), since \(\xi(n+\epsilon kC)-C D_1=A\) and \(t_1\nmid A\).
* \(J\) is a unit at \(r,p\) from \(J/u=\xi+C/u=A/(T w)\) in these residues. Hence \(J=0\) is impossible. The identities
\[
  \xi g-JD_0=A,\qquad \xi(g+\epsilon kJ)-J D_1=A
\]
hold integrally. A zero \(g\) would force \(r\mid\epsilon kJ\) via the opposite gate, and a zero \(g+\epsilon kJ\) would force \(p\mid\epsilon kJ\). Thus both moving carriers are individually nonzero. Their impossibility is not inferred on any deleted/mean arm.
* \(\xi=0\) is a separate allowed axis, with \(C\mid A\) and \(D_0=D_1=-A/C\); no division by \(\xi\) is used to count it. The other three carriers still read their actual primes, so in a raw alias count this axis costs one \(\xi\)-label rather than the full \(\xi\)-length. It is not \(b=0\).

## 4. Ordinary normalization and a remaining signed orientation

On \(C\asymp C_*\) with \(Q C_*\sqrt T\asymp\sqrt{A W V_D}\) the alias lengths before any soft Fourier tails are
\[
 B_* = t_1 Q C_*/W,\qquad X_* = Q C_*/V_D,\qquad U\asymp Q/H .
\]
The full original h list is unchanged: its primitive finite series may be unfolded with the literal \(H\widehat\omega(\epsilon H u/Q)\) and the same \(Q^{-1}\) comb, retaining the arithmetic condition \((u,Q)=1\). The three nonzero prime carriers permit divisor readback in the order \(t_2,b,\xi\) then C then u and \(t_1,p,r\). The resulting positive volume \(S B_* X_* HU\) (add genuine soft apertures if used) combines with \(W V_D/(c\sqrt T)\), \(Q^{-1}\) and the two actual Voronoi scalars, and with \(S/(J_B S^4 G)\) times the true \(O_*(G)\) k count. Up to fixed positive prime-ratio comparability this is \(N_1 M C_* /(J_B S^6)\), which equals
\[
 B\,O_*\!\left(\sqrt{\frac{N_1}{V}
                    \frac{W N_1}{S^6}
                    \frac{V_D M}{Q^2 T}}\right),
 \qquad J_B=\frac{\sqrt{AMV}}{S^3 B}.
\]
There is **no negative ordinary exponent** in this volume. The real hats and real harmonic factors cannot be omitted in an estimate. Negative or positive \(\xi\) stays as a signed label in the determinant; an absolute two-branch cap would not prove cancellation.

One possible alternative order retains \(J,\xi,D_0\), hence \(g=(A+J D_0)/\xi\) when \(\xi\ne0\), so \(C=J-u\xi\) and \(n=g-uD_0\). It recovers r,p from the two active g carriers **before** any u completion. On the original m,v real inputs the two Fourier phases can then be written exactly as
\[
 e\!\left(-\frac{D_0m}{\xi QT}\right)
 e\!\left(-\frac{\xi v+A m/(T\xi)}{Q C}\right).
\]
This keeps the same \(C=J-u\xi>0\) in the regenerated Bessel, the original signed h kernel, the moving true \(t_1,t_2\) gates, and \((n,C)=1\). At ordinary scales \(\xi U\) can be of order C; freezing that C-dependence or replacing the h kernel by an independent complete mean is not valid. This is a possible signed arrangement, not a new bound.

The accompanying finite test checks the exact mixed raw signs, idempotent, converse with the \(C\)-unit gate, primes shared with C, the two nonzero moving carriers and allowed \(\xi=0\). It verifies the signed AL matrix determinants independently of the lock algebra.
