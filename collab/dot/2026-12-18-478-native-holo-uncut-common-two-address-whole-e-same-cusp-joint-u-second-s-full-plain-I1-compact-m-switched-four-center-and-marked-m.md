# #478 clean bounded switched H: exact four centers and payment of the native neutral m marks

This extends the [exact two-address row](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-two-address-double-center.md) in a different order. Begin on the **full** signed \(a=d=d_0=1\) switched geometry of the [same-M restoration](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-aux-and-physical.md), with the true smooth \(j\asymp J\) window at bounded \(B\ll1\) used for the [second old and continuous comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-second-old-continuous.md). This is after the original same-M restorations, **before** any post-Poisson limits or D, λ, μ, carrier/gcd, or p/t₂ modulus selections. Keep the literal h support \(0<|h|<\min(r,p)\), both original signs, the actual \(\epsilon=\operatorname{sgn}\nu=\operatorname{sgn}\xi\), the positive switched column \(m_s=-\epsilon m\), and the true exterior \(e_{P'}(-\epsilon |\nu|\bar k)\) only once. The same-M restorations of the proper-old and nonunit ν terms, and of the t₁/t₂ multiples on the positive m column, are the only prior restorations used; do not delete the later λ=0 or modulus-prime geometric branches. The result is an exact full-dyad equivalence to a four-centered row, with the new single and double neutral means paid individually. The four-centered bulk is not estimated.

## 1. Full-support raw CRT, including \(p,t_2\mid j\)

Use \(Q=rp,\ T=t_1t_2,\ P'=pt_2,\ N=QT,\ c=jP'\), and \((j,rt_1)=1\). At fixed signed \(k\) and \(\lambda\in\mathbb Z\), the original complete residue is
\[
 z_{\rm Kl}\equiv\lambda+\epsilon j\bar k\pmod{jpt_2},
 \qquad b\equiv A\overline{rt_1 z_{\rm Kl}}\pmod c .
\]
The inverse \(\bar k\) need only be modulo \(pt_2\), even if \((j,k)>1\). The \(z_{\rm Kl}\)-unit test is equivalent to \((\lambda,j)=1\) and \(L_k=\lambda k+\epsilon j\) a unit at p and t₂, regardless of valuations of j there. For \(\lambda=0\) this forces \(j=1\) and no new exception. Keep this full unit test before any centering.

The raw \(\mu\)-class is \(\mu=rb+jt_2 l\), and the raw \(u\)-class is \(u\equiv Tl\bmod Q\). Put \(n=t_1\mu,\ D=n\lambda-A,\ e=D/j,\ C=e k+\epsilon n\). The \(\mu\)-class is equivalent to \(j\mid D,\ t_2\mid C\): use \(n z_{\rm Kl}-A\equiv0\bmod{jt_2}\), first read \(j\mid D\), then divide the identity \(n z_{\rm Kl}-A=j(e+\epsilon n\bar k+pt_2\mathbb Z)\) as integers and invert k only at t₂. On an allowed \(\mu\)-row the raw identity \(n z_{\rm Kl}-A\equiv jT l z_{\rm Kl}\bmod{jpt_2}\), multiplied by k, gives \(C\equiv TlL_k\bmod p\) by integer division by j, not division modulo p. Modulo r the same \(\mu\)-class gives \(n\equiv jTl\). Thus \(r\mid ju-n,\ p\mid (uL_k-C)\) together give precisely the raw \(u\)-class. These implications and their converses are independent of \(D=0\), branch exclusions, or the valuations at p and t₂.

Choose \(0\le n_0<j\) with \(\lambda n_0\equiv A\bmod j\), set \(e_0=(\lambda n_0-A)/j\), and write
\[
 n=n_0-jy,\quad x=u+y,\quad
 V(z)=jz-n_0,\quad C_0=e_0 k+\epsilon n_0,\quad W_k(z)=z L_k-C_0.
\]
Then at the actual \(t_1\), \(\mu=(n_0-jy)/t_1\) corresponds bijectively to integers y with \(t_1\mid V(y)\). We have \(t_2\mid C\iff t_2\mid W_k(y)\), \(ju-n=V(x)\), and \(uL_k-C=W_k(x)\). The t₁ and t₂ roots in y give one \(y_0\bmod T\); the r and p roots in x give one \(x_0\bmod Q\). On a passive t₁ row the displayed \(\mu=(n_0-jy)/t_1\) may be nonintegral: use the same continuous real Fourier integral in this argument, not its restriction to a lattice. No \(D=0,\mu=0,x=0,y=0\) axis is omitted in the artificial mean rows; no divisor count at one of these zeros is used. The actual \(\omega_H\) factor is \(\widehat\omega_H(\epsilon(x-y)/Q)\). The real phase in the m integral is \(e(n_0 m_s/(jN)-y m_s/N)\), as \(\mu m_s/(r c)=n_0 m_s/(jN)-y m_s/N\). The n-column integral, all Bessel and κ factors, the exact geometric coefficients, and smooth B dyad are unchanged.

## 2. Exactly what each neutral mean selects

At each fixed y and fixed real mode prior to any arithmetic cutoff, the h test has the three exact zero means on the r progression, p progression, and full integer u sum proved in the two-address note. Therefore one can use the product of the two centered x factors on **each** of the following y measures. To see the y means, revert the x and y Poissons before separating or truncating y. Fourier convention is \(\widehat\omega(v)=\int \omega(h)e(-hv)dh\). Undoing x in its active progression gives
\[
 \sum_{x\equiv x_0(Q)}\widehat\omega_H(\epsilon(x-y)/Q)
    =\sum_{h\in\mathbb Z}\omega_H(h)e_Q(-\epsilon h(x_0-y)).
\]
Then y appears in the phase \(e(y(\epsilon h/Q-m_s/N))\) of the full real m integral. If both y primes are active its Dirac comb is
\[
  Q\sum_{a\in\mathbb Z} e_T(-a y_0)
                           \,\delta(m_s-\epsilon hT-Qa).
\]
Here \(Q=N/T\) is the Jacobian from the original m integration, canceling the **original** \(1/Q\) from the m progression. This is an equality on the actual smooth compact test in \(m_s>0\), with no new positivity or approximate cutoff. With \(m_s=\epsilon hT+Qa\), the combined phase
\(e(m_s n_0/(jN))\,e_Q(-\epsilon h x_0)e_T(-a y_0)\) is \(e_c(m_s b)\): at any allowed y, \(x_0-y\equiv Tl(Q)\) and \(\mu/(rc)=b/c+l/Q\), so the two l factors cancel using this exact m congruence. This also verifies the sign of the reconstruction against the original literal h convention.

If the \(t_1\) indicator is replaced by \(1/t_1\), the y-class has period \(t_2\) and density coefficient \(1/t_1\). Its comb has the **same** measure Q, at \(a=t_1 a'\) and with phase \(e_{t_2}(-a' y_0)=e_T(-a y_0)\). Since \(t_1\mid T\) and \(t_1\nmid Q\), this is exactly the original trace with the true \(t_1\mid m_s\) condition and unchanged phase. The \(t_2\)-passive term likewise gives the original \(t_2\mid m_s\) trace. When both are passive, the factor \(1/T\) times the period-one Jacobian N is again Q, now \(a=T a'\) and the same phase (equal to 1); this is the true \(T\mid m_s\) trace. Thus the full four-centered factor
\[
 \left(1_{r\mid V(x)}-\frac1r\right)
 \left(1_{p\mid W_k(x)}-\frac1p\right)
 \left(1_{t_1\mid V(y)}-\frac1{t_1}\right)
 \left(1_{t_2\mid W_k(y)}-\frac1{t_2}\right)
\]
with the exact real weight equals the full restored clean switched B dyad with \(m_s\) prime to \(T\). This equality also holds on the clean literal \(x/2\) second-Bessel summand when that separate compact j-weight is used. The proof uses unrestricted y, µ and λ with their actual Schwartz arch; it does not identify the passive terms after a further support cut. The Schwartz integrations before reversal, or integration of the displayed distribution on the actual test, justify these rearrangements without applying a tail approximation to a mean.

## 3. Native bounded-B estimate for the three marked traces

Apply the very same [second-trace old/continuous](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-second-old-continuous.md) and [second all-four-new](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-second-new-deep.md) machinery on the native smooth \(j\asymp J\) weight, with **only the true counting support** \(t_i\mid m_s\), or both. Restore neither a D selector nor a post-Poisson frequency restriction. The original m,n dyads are compact positive, the index pair \(Am_s,|\nu|\) is of the actual same sign, and the two exact cusps \(\infty,W_{rt_1}\) are distinct; there is no diagonal. The actual literal Pascadi same-sign test, t=0 and continuous conversions are exactly as in those notes. Old/continuous estimates remain strict with this further first-coefficient support: every lift count is bounded by its original containing support, and no mixed signed spectral form is claimed monotone. For holomorphic second spectra use the ordinary two norms, good Hecke at A (a subpower by Deligne), and the uniform bounded B transform; the following left norm already gives a stronger strict bound.

For all-four-new second Maaß, use inverse good Hecke at A with the same divisor \(b'\mid A\) and exact coefficient \(l_{b'l}\) from the cited comparison. The inserted \(t_i\) is coprime to \(A,b',Q\), so the original congruence has
\[
 O_*\!\left(H(1+M/(Q t_i))\right)
        =O_*\!\left(H(1+M/S^3)\right)
\]
possible original marked \(m_s\); the intersection has no more. The weighted h of each such m stays the original one, read before inverse Hecke. Its left norm is therefore \(O_*(\sqrt{H(1+M/S^3)})\) after the actual injection to \(M/b'\ll_*N\). The true k-pooled right \(\sqrt{(V+P')G}\) and its fourth-moment comparison \(\sqrt G\sqrt{(V+P')G}\) are unchanged. The fixed-index quarter at \(A/b'\) uses \(Y=1\), admissible even on exceptionals since \(N^2/A\gg1\). The other half of the old Hecke factor is bounded pointwise, yielding \(A^{\theta/2}\), \(\theta=7/64\), once. This does not need shrinking B: the actual real/continuous transforms have the previously verified rapid height decay, and the scalar exceptional envelope \(B^{1-2\theta}(1+|\log B|)\) is bounded on this dyad. The given ordinary coefficient bounds do not assume that marked m is unit at the new level.

The exterior and genuine right fourth norm are \(O_*(K/(\sqrt A\sqrt S))\) with the old \(X,Z\) factors bounded as before, and **no** further signed k count. \(H\ll_*S,\ M\ll_*S^6/K,\ K\ll_*S^3\) now give the endpoint and main contribution
\[
 O_*\!\left(A^{\theta/2}\frac{K}{\sqrt A}
                         (1+\sqrt{M/S^3})\right)
 \ll_* A^{\theta/2}S^3/\sqrt A .
\]
Its worst honest exponent is \(3\sigma-\tfrac12+\tfrac7{128}\le -0.0023475\) on the native σ box, with room for all fixed slack. The holomorphic case costs no \(A^{\theta/2}\) and needs no fourth-right cost; other spectra have the already stricter old/continuous bounds. Both single marks and their intersection are therefore genuinely paid on this **same** full original B dyad. There is no conclusion about a y center at a later hard µ,λ or D cut, arbitrary auxiliary levels, unbounded B, or wide signed cancellation of the remaining simultaneous four centers.

[Exact prime-power CRT, comb and scalar checks](check_478_s_full_plain_I1_compact_m_switched_four_center_and_marked_m.js).
