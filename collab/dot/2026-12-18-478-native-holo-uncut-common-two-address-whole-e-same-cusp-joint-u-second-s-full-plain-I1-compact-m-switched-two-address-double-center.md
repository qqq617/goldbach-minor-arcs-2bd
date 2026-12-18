# #478 clean ordinary switched H: exact two-address row with both h-side centers

This is a structural reformulation of the same full **linear** clean switched input used by the [r-only centered comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-r-square-p-centered.md) and [alternate u-only comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-u-square-mobius.md). Work on the genuinely clean \(a=d=d_0=1\), near-top \(K/S^3,V/(GS^2),M/M_{\rm nat}\gg_*A^{-.001}\), bounded ordinary switched \(B\asymp1\) dyads, with the actual signed exterior \(k\ne0\), \((k,A)=1\), and \(\lambda\ne0\). The four different primes \(r,p,t_1,t_2\) remain true prime variables and A-units. The old original finite-B cutoff is not reinstated. No new bound for wide covariance or ordinary leading weight two is claimed.

## 1. Linear restorations and both exact means

Use the exact same-M restorations in the [full auxiliary geometry](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-aux-and-physical.md) with \(a=d=d_0=1\). Form \(Q=rp,\ T=t_1t_2,\ c=jpt_2\), and write \(z_{\rm Kl}\) for the unit in its completed Kloosterman sum. We keep \(j\perp rp t_1t_2\). The original level already forces \(j\perp rt_1\); the \(p\mid j\) branch is contained in the [paid \(p\mid D\) axis](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-modulus-axes.md), and the \(t_2\mid j\) branch is the other paid axis once the first is split off. Keep \(r,p,t_2\nmid\lambda\) as fixed role gates. The pairs with an omitted gate \(r,p,t_2\mid\lambda\) have their original [linear marker estimates](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-cross-markers.md) on the D-unit residual; include any p-axis overlaps only in the p-axis first. Keep the previous linear large-\((A,\mu\lambda)\) removal and the independent \(L_k\mid Aj\) removal (in §1 of the alternate u-only comparison). These removals are not filters of a subsequent positive square.

With \(n=t_1\mu\), set
\[
 D=n\lambda-A,\quad e=D/j,\quad L_k=\lambda k+\epsilon j,\quad C=e k+\epsilon n,\quad U=ju-n,\quad F=u L_k-C.
\]
To factor the two addresses, restore the already paid **linear** mark union
\[
 p\mid D;\qquad
 r\mid\mu D C,\quad p\mid\mu C,\quad t_2\mid Uu,\quad (D,k)\ge A^\tau
\]
for any fixed positive \(\tau\) used in a prior k-gcd cutoff. Restore \(p\mid D\) only under the retained \(p\nmid j,\ t_2\nmid j\) gates; it is paid on its own raw subset. For the remaining restorations use the earlier cross-marker bounds **in \(p\nmid D\)** only, and with the same true h integral and all original active divisibility gates. Their overlapping union costs no more by assigning the first passing mark in those original absolute counts. This is comparison with a sum of entire paid linear terms on the same actual smooth M/B dyad. It is not a transfer of a mask into an h mean or an estimate of an artificial passive piece. The condition \(t_2\nmid D\) is automatic on the restored active term: when \(t_2\nmid j,\ t_2\mid C\) and \(t_2\mid D\), one would have \(t_2\mid n\), hence \(t_2\mid A\). No separate deletion of \(u=0\) is made.

For the restored input, the raw z-unit and the \(\mu\)-class have a simple exact description:
\[
 (\lambda,j)=1,\qquad j\mid D,\qquad t_2\mid C,\qquad p\nmid L_k.
\]
Indeed \(z_{\rm Kl}\equiv\lambda+\epsilon j\bar k\bmod{jpt_2}\); at j its unit condition is exactly the displayed one. At \(t_2\), \(t_2\mid C\) gives \(nL_k\equiv Ak\bmod{t_2}\) by \(jC=nL_k-Ak\), so \(n,L_k,z_{\rm Kl}\) are all units there. At p use \(k\) a p-unit. Conversely \(j\mid D,t_2\mid C\) imply \(n z_{\rm Kl}\equiv A\bmod{jt_2}\) by that same integer identity, so that the original \(\mu=rb+jt_2 l\), \(b=A\overline{rt_1 z_{\rm Kl}}\bmod c\), determines an integer \(l\). Since \(j,p\) are coprime here the two imposed \(u\)-classes \(r\mid U,\ p\mid F\) are exactly \(u\equiv Tl\bmod Q\), by the raw CRT (equivalently reduce the equality for \(\mu\) at r and p with that unit \(z_{\rm Kl}\)). In particular this equivalence holds for \(p\mid D,\ p\nmid j\), and does not require r or p to avoid \(\mu\).

For each fixed passing exterior tuple and all signed k let
\[
 W(u)=\widehat{\omega_H}(\epsilon u/Q),
 \qquad \widehat f(v)=\int f(h)e(-hv)\,dh.
\]
The actual other arch factor from the \((m_s,|\nu|)\) integrations is independent of \(u\). For a single class \(b\bmod l\) at \(l=r,p,1\) the exact full-Schwartz identity is
\[
 \sum_{u\equiv b\ (l)}W(u)
  =\frac{Q}{l}\sum_{a\in\mathbb Z}e_l(ab)\,
                      \omega_H(-\epsilon a Q/l)=0 .
\]
For \(l=1\) take the full integer sum. The equality to zero uses \(Q/l\ge\min(r,p)\) and the true support \(0<|h|<\min(r,p)\), not an estimate for a finite u interval. It follows, at this point **before any arch mode separation**, that the original pair of active indicators inside the full signed u sum can be replaced by
\[
 \left(1_{r\mid U}-\frac1r\right)\left(1_{p\mid F}-\frac1p\right).
\]
Both single means and the double mean are exact zeros in this sum. The original real weight and sign of h are unchanged. No averaging or mean replacement on \(t_1,t_2\) is asserted.

## 2. Exact two-address changes

At fixed \(j,\lambda\), choose \(0\le n_0<j\) with \(\lambda n_0\equiv A\bmod j\), set \(e_0=(\lambda n_0-A)/j\), and define
\[
 V(z)=jz-n_0,\quad C_0=e_0 k+\epsilon n_0,\quad
 W_k(z)=zL_k-C_0 .
\]
Every original \(\mu\) with \(j\mid D\) is parametrized, **at the actual t₁**, by
\[
            n=t_1\mu=n_0-jy,\quad x=u+y,\quad
            t_1\mid V(y),\quad \mu=(n_0-jy)/t_1 .
\]
This is an exact discrete bijection, with no new Jacobian or t₁ normalization. Keep the actual signed nonzero \(\mu\) and its arch through this formula. The large-\((A,\mu\lambda)\) surviving gate becomes the y-only test \((A,(n_0-jy)\lambda)<A^{.020}\), since t₁ is an A-unit. The \(L_k\nmid Aj\) gate is k-only. Direct substitution gives
\[
 U=V(x),\quad F=W_k(x),\quad C=-W_k(y),\quad u=x-y,
 \qquad
 j W_k(z)=L_k V(z)+A k,\quad
 \lambda C_0-e_0L_k=\epsilon A .
\]
Thus either address uses the same affine function \(V\) and the same Möbius root \(z\equiv C_0/L_k\) wherever \(L_k\) is a unit. \(V(x)=0\) cannot occur under the retained large-gcd cut at these near-top j (it forces \(j\mid n_0\) and then \(j\mid A,n\lambda\)). A zero \(W_k(x)\) at any integer x forces \(L_k\mid Ak\) and hence \(L_k\mid Aj\), already removed. A zero \(W_k(y)\) is in any case impossible simultaneously with \(t_1\mid V(y)\), by \(t_1\nmid Ak\); do not treat such a zero as an independent t₂ divisor count. \(L_k\ne0\) by \((\lambda,j)=1,\ j\gg_*G\) on these dyads. These facts do not require deleting \(x=0\) or \(y=0\) individually.

Consequently, after the stated paid linear differences, the row at fixed \(j,\lambda\) is exactly the original-weight sum with arithmetic factor
\[
 \boxed{\displaystyle
  \left(1_{r\mid V(x)}-\frac1r\right)
  \left(1_{p\mid W_k(x)}-\frac1p\right)
  1_{t_1\mid V(y)}\,1_{t_2\mid W_k(y)} .}
\]
Keep \(p\nmid L_k\). The t₂ unit of \(L_k\) is automatic on its active pair by the same \(jW_k(y)\) identity and the true k and A units. Other retained prime role unit gates are fixed at \(j,\lambda\). No new centering of the y pair follows from this change.

The actual h factor is \(\widehat{\omega_H}(\epsilon(x-y)/(rp))\). The untouched \((m_s,|\nu|)\) integral has the phase with coordinates \(\mu M/(rc)=(n_0-jy)M/(jrp t_1t_2)\) and \(\lambda V/c\) (here the \(V\) in \(\lambda V/c\) is the original positive \(|\nu|\) scale, not \(V(z)\)). The exact \(1/Q\), \(1/(c\sqrt{rt_1})\), Weber and Petersson kernels, all original smooth dyads, and original prime and k normalizations remain in this weight. At bounded B, on the effective y support \(|y|\ll_*1+S\max|\mu|/j\), the arch is uniformly smooth in real prime ratios and the indicated normalized coordinates: \(\mu M/(rc)\) is at its true bounded Fourier scale, the substitution \(n_0-jy\) has derivative j, and the two Bessel kernels are at the same scales as in the parent. In these near-top dyads \(S\max|\mu|/j\ll_* S^4/M\), with the actual original M; no use of a shorter \(|y|\) interval is needed. If factoring smooth modes, first perform the full h identity above, then divide into compact dyads in \(y,\ x-y\), treating tails by the original arbitrary-order decay. Positive products of independent prime role measures can be organized by the same exact color averaging as before; no replacement of the signed prime weights or equality of the two column weights is involved. One should not take an independently truncated u or y sum in either original h mean.

Finally the k-dependence of a left root modulo an actual p-unit \(\lambda\) can also be written
\[
   C_0\bar L_k\equiv e_0\bar\lambda+
                         \epsilon A\,\bar\lambda\,\bar L_k\pmod p.
\]
This just separates a k-independent local additive shift; it is not independence of the two prime-address residues, does not complete a short k interval, and adds no saving.

[Finite raw CRT, double mean, signed address reconstruction and local phase checks](check_478_s_full_plain_I1_compact_m_switched_two_address_double_center.js).
