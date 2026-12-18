# Unequal κ with true residual conductor at most \(A^{.0075}\)

**Scope.** In the exact expanded quartic of [short-clock criterion] and [κ diagonal], keep \(v\ne v'\), both copies of its distinct-prime \(j\)-Gram, \((z,qq')=1\), and now \(\kappa\ne\kappa'\). The further condition
\[
        z_0=\frac{|z|}{\gcd(|z|,A(hq'-h'q))}\le Z=A^{.0075}
\]
defines the only part bounded here. It is the actual residual conductor, not \(z/\gcd(z,\Delta)\) or an independently varied artificial factor. This is a strict relative bound on that signed subpiece of the **quartic target**. No ordinary \(z_0>Z\), nonunit-\(z\), whole top box, or previous native mask is estimated.

## 1. Nonzero determinant and the actual residual period

Use the same unit-prime \(j\)-Poisson and signed reciprocity as in [κ diagonal]. Thus \(\kappa=h\bar q\bmod |z|\), \(\kappa'=h'\bar q'\bmod |z|\), with both \(h,h'\ne0\) and \(\ll_*H\); all primes in their actual denominators are units at \(A,z\). Put \(\Delta=h q'-h'q\). In the present unequal-residue mask \(\Delta\ne0\) regardless of shared right primes. The inverse-row factor is \(e_z(\sigma(\kappa'-\kappa)L_0)\), with \(\sigma=\pm1,\ L_0=A\bar k_0\bmod |z|\). Its genuine conductor is \(z_0\): since \(qq'\) is a unit, \(\gcd(|z|,\sigma A(\kappa'-\kappa))=\gcd(|z|,A\Delta)\). If \(m=|z|/z_0\), then \(m\mid A\Delta\). For a fixed positive \(z_0\) there are therefore divisor-many possible \(m\)'s and signs of \(z=\pm m z_0\), rather than a free \(B\) count. A \(z_0=1\) factor is allowed (the unequal κ frequencies can be killed by the actual multiplier \(A\)); it is the trivial-period factor, not a declared κ-diagonal.

The remaining real factor is still \(e(\sigma L_0(h/q-h'/q')/z)=1+O_*(1/J)\), paid as in [κ diagonal] but with the true \(O_*(Z)\) possible \(z\)'s. In the main term isolate the exact function
\[
 \psi_{z_0}(k_0)=1_{(k_0,z_0)=1}\,e_{z_0}(c\bar k_0),\qquad
 (c,z_0)=1,\qquad
 c=\operatorname{sgn}(z)\,\sigma A(\kappa'-\kappa)/m\bmod z_0.
\]
The formula is independent of the chosen signed representatives (and interpreted as one for \(z_0=1\)). Only the part of the original inverse-sample unit gate not assured by \(\psi_{z_0}\) is expanded:
\[
 1_{(k_0,z)=1} e_z(\sigma A(\kappa'-\kappa)\bar k_0)
   =\psi_{z_0}(k_0)
      \sum_{\substack{d\mid (k_0,|z|)\\(d,z_0)=1}}\mu(d).
                                                               \tag{1}
\]
On the left the phase is defined only on the stated unit domain, with zero otherwise. If a prime divides \(z_0\) the genuine local unit condition is inside \(\psi_{z_0}\) even when \(z\) has a higher power of that prime. Thus no \(d\) in (1) makes the surviving inverse undefined. Conversely primes dividing \(z\) but absent from \(z_0\) still have the exact usual inclusion–exclusion. Both lower-period and original finite poles stay in the corresponding sums.

## 2. Four distinct primes

At each fixed \(z=\pm m z_0\) the four actual right-prime functions have exactly the one-pole forms of [κ diagonal], with the same blocked poles and \(c_i\ne0\). The replacement of the bounded real error is done before averaging \(k_0\). Restore and then subtract the actual divisor-many removed zero clock rows, paying \(O_*(1)\) at fixed remaining labels. In (1) write \(k_0=d u\), with \(d\mid |z|\) and \((d,z_0q q')=1\). The genuine interval has \(L=|z|/d\) points up to dyadic constants, and exactly all old unit restrictions are realized by the four pole factors and (1).

Keep \(d\le A^{.035}\) first. Apply shifts by multiples \(p_1 s\) in \(u\) as in [κ diagonal], with \(s\ll B/(dD)\ll D\); each other right-prime correlation has two distinct simple poles and square-root complete bound uniformly under additive completion. At \(p_1\) the factor is exactly the unit indicator, and its removed single progression costs \(L/D+1\). The additional factor is
\(\psi_{z_0}(d(u+p_1s))\overline{\psi_{z_0}(du)}\), genuinely periodic of period \(z_0\); any complete additive twist of it costs at most \(z_0\) in absolute value. This does not assume its shift is primitive or that \(z_0\) is squarefree. Since \((z_0,qq')=1\), the complete bound on the remaining period is \(O_*(z_0 D^{3/2})\). Fourier completion on the actual shifted interval preserves this bound. Consequently after the actual divisor sum the \(k_0\) mass per fixed \(z\) is
\[
 O_*\left(z_0^{1/2}D^{3/4}\sqrt B+\sqrt{BD}+B/\sqrt D+
                       B A^{-.035}\right).
\]
The tail \(d>A^{.035}\) above is counted by the genuine \(B/d\) length, since \(d\mid |z|\), and carries no second \(z_0\) factor from period completion. Real remainder and restored-row errors contribute \(O_*(B/J+1)\) at fixed \(z\), separately. This is the true signed use of the low residual modulus, not monotonic domination of a signed κ sum.

At fixed \(q,q',h,h'\) and actual \(z_0\), sum over the divisor-many possible \(z\)'s proved in §1. Thus the first term uses \(\sum_{1\le z_0\le Z}z_0^{1/2}\ll Z^{3/2}\), and the other terms only \(O(Z)\). The factor before these sums is the actual \(J^2/(q q')\asymp J^2/D^4\), at most \(O(D^4)\) right tuples, \(O_*(H^2)\) actual nonzero Fourier pairs, and \(O_*(F^2)\) clock pairs. Relative to \(B^2F^2J^2/a^2\) the worst hard term is
\[
 O_*\big(a^2 H^2 D^{3/4} B^{-3/2} Z^{3/2}\big),
\]
with exact maximum \(-.001045\). The remaining terms have strictly better exact maxima; in particular the large-\(d\) ratio is \(a^2H^2 A^{-.035} Z/B\), worst \(-.008620\). Soft Fourier/divisor costs can be chosen with total exponent strictly smaller than .0003. No zero \(\Delta\) or unrestricted \(z\)-count is included in this estimate.

## 3. Overlaps within this exact unequal-conductor mask

One shared right prime costs at most \(O(D^3)\) tuples. The nonzero determinant still recovers \(m\) before the actual \(Z\) choices, so trivial \(O(B)\) inverse-row counting gives ratio \(O_*(a^2H^2Z/(BD))\), exact worst \(-.173680\). If \(q=q'\), unequal κ excludes \(h=h'\); the same nonzero determinant recovery works with \(O(D^2)\) tuples and \(O_*(H^2)\) Fourier pairs. The resulting ratio is \(O_*(a^2H^2Z/(BD^2))\), also strict. This is not the same-κ same-denominator diagonal in [κ diagonal], and in particular no \(H\)-rather-than-\(H^2\) saving is used for it.

The ordinary unequal-residue remainder still has the full right covariance with the true \(z_0>A^{.0075}\) inverse factor. A scalar \(k_0\) estimate alone even of size \(O(1)\) for all free \(z\) would leave a positive hard factor \(a^2H^2/B\); one must keep further numerator or \(z\)-correlation to address it.

[short-clock criterion]: first-box-uncut-h1-short-clock-norm-criterion.md
[κ diagonal]: first-box-short-clock-kappa-diagonal.md
