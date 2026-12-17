# First-box 56: pooled short original Poisson digits, keeping both true left gates

This estimates two actual subfamilies of the nonzero original \(m\)-Poisson digit in [517 §2, equations (3)–(4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md). The exact original center bookkeeping and normalization are in [the pre-row-absolute comparison](2026-12-17-first-box-pre-abs-double-centered-determinant.md), equation (1). Keep the [actual support \(\ell=D_5e\)](2026-12-17-first-box-original-ell-factor-retention.md), where \(D_5\) is its unique marked true type-5 prime. Neither completion below enlarges a signed original set of prime rows. This is not an E2, sixth-cycle or D8 estimate.

## 1. Native masks and scale

In one separated original real mode write \(N,P,S,M,F=N/P,C=NS\) for the scales in 517 and \(H\asymp_{\log}PS^2/M\). The original outer labels are true primes \(u,d\asymp N\), true primes \(p,r\asymp S\), \(u>d\), \(p\ne r\), right and left primes not dividing \(A\), \(u-d=g\ell\) with \(1\le g\ll F\), \(\ell\asymp P\). Any original surviving row masks and the \(\ell\) factor gate stay. The other orientation exchanges copies. The normalized signed contribution (before the factor \(M/(P S^2)\)) has target \(C^2 A^{-\eta}\). A sum of absolute values by physical row \((u,d,g,r)\) of a **specified** digit selector obeys the same bound: multiply by an arbitrary row sign \(\eta_{u,d,g,r}\) of modulus at most one, independent of \(p,k\). This sign does not depend on any completed variable newly introduced below.

Use \(\ell=bv,\ k=bj\) with \(b\asymp B,\ v\asymp R=P/B,\ 0<|j|\le T\ll N\). The following three options are valid, each with one unique lifting per term.

* For the literal window \(0<|k|\le T\) set \(b=1,\ v=\ell,\ j=k\), **without** a gcd restriction. This is just an identity, even when \((k,\ell)>1\).
* For the actual \(e\mid k\) window set \(b=e,\ v=D_5,\ j=k/e\) and retain the true original factor gate on this row. Each true \(D_5\) is larger than the whole effective original digit length, even with logarithmic or subpower tails, and \(D_5\nmid e\). We do not require a variable gcd gate in this choice.
* More generally one can set \(b=(k,\ell)\), select one dyadic band \(b\asymp B\) and the literal bound \(0<|k/b|\le T\), and put the single remaining condition \((j,v)=1\) in the right wave below. Indeed \((bj,bv)=b(j,v)\). A dyadic condition on \(b\) is then a condition on original labels, not a condition on a later Gram.

For any one of these options we prove
\[
 \frac{|\mathcal S(B,T)|}{C^2}
 \ll_\epsilon A^\epsilon
 \left(\sqrt{\frac{T}{FB}}+\frac{T}{N^{1/4}}\right).
 \tag{1}
\]
When there is no \((j,v)=1\) condition (in particular in the first two options), a stronger estimate holds:
\[
 \frac{|\mathcal S(B,T)|}{C^2}
 \ll_\epsilon A^\epsilon
 \left(\sqrt{\frac{T}{FB}}+\frac{T R^{1/4}}{\sqrt N}\right).
 \tag{1'}
\]
Both have the same absolute-row assertion provided the selection is made inside the original \(k,p\) sum of the row. In the first two options one may also require a literal cutoff \(|k|\le K\), provided one takes \(T\) to include every retained \(j\) in the \(b\)-band.

## 2. Exact two-wave separation

The original term before separation, after removal of the true complete \(m\) mean, has real factor
\[
 \frac{M w(\ell/P)}{\ell p r}
 \widehat\psi(kM/(\ell p r))\,e(Ak/(u\ell p r))
\]
times the original bounded-log coefficients and \(e_{ur}(Ag k\,\overline{dp})\). This is exactly the real factor in (1) of the pre-absolute note. In a fixed real mode \(M/(P S^2)\) is outside. The authorized common Fourier separation in that note makes all original \(p/S\) dependence a coefficient on the true \(p\) alone, with all other factors bounded by a fixed log-power envelope. For the present further separation, split both signs and split \(|j|\) into \(O(\log A)\) dyadic scales \(J\le T\), keeping the exact integer cutoff. On a fixed \(b/B,|j|/J\) compact box, the smooth \(k\)-mode is a smooth function at \(k/H=bj/H\). Separate in these two normalized real variables, or in their logarithms; the integrable mode envelope follows by sufficiently many derivatives on a fixed box. For \(BJ\gg H A^\epsilon\) the original smooth tail has arbitrarily small error by the known tail truncation; elsewhere its derivatives cost \(A^\epsilon\) after choosing the tail exponent as small relative to the final margin as necessary. For the two displayed numerical selectors below all \(bJ\) are already \(o(H)\). If a literal additional \(|k|=b|j|\le K\) cutoff is used, separate it exactly beforehand at logarithmic loss. For integer \(K\ge1\), the two sides of the cutoff are separated by the real level \(\log(K+1/2)\), with a gap \(\gg 1/(K+1)\). Discretize \(\log b,\log|j|\) on a common mesh \(1/L_0\), where \(L_0\) exceeds every relevant fixed power bound for \(10(K+1)\). Rounded sums then land on the correct side. The resulting one-sided cutoff on the integer sum of rounded indices is a prefix Fourier series on a cyclic group of polynomial length greater than twice their total range. Its normalized coefficient \(\ell^1\) norm is \(O(\log A)\) by the finite geometric series. Each Fourier mode factors into a coefficient in \(b\) and one in \(j\), independently of \(v,p\). No input phase is inferred from a rounded approximation. The resulting mode has a genuine common weight \(c_j\) depending only on the signed short integer \(j\) (and on the fixed modes); the bounded coefficient on a row may depend on \(b,v,g,u,d,r\), but not on \(j\) or \(p\). Hard support in \(D_5,e\), products and primality is not separated, and it stays in the row coefficient. No smoothing is required of that coefficient. Summing the fixed mode envelopes costs only \(A^\epsilon\).

The exact modular identity uses \(u-d=gbv\):
\[
 \begin{aligned}
 e_{ur}(Ag b j\,\overline{dp})
 &=e_{ur}(-Aj\,\overline{vp})\,e_r(Aj\,\overline{vpd})\\
 &=e_u(-Aj\,\overline{vrp})
   \,e_r\!\left(\frac{A}{v}\frac{j}{p}
                      \left(\frac1d-\frac1u\right)\right).
 \end{aligned}                                                   \tag{2}
\]
Indeed \(g b=(u-d)/v\) at the units \(u,r\), and the \(u\) in the numerator of the first split cancels the \(u\) in \(ur\). All inverses in the first line are legal: \(v\le O(P)\ll N\ll S\); \(u\) and \(r\) are distinct real primes, \(p\ne r\) and \(p>u\); \(d\) is a different positive true prime and \(d<r\). The actual \(r,u\) do not divide \(A\). The signs in (2) are for the orientation \(u>d\).

For \(u,r,v\) fixed put \(\xi=j\bar p\bmod r\). The normalized contribution for this mode is a sum over \(u,r,v,\xi\) of \(W_{u,r,v}(\xi)Q_{u,r,v}(\xi)\), where
\[
 \begin{aligned}
 W_{u,r,v}(\xi)
 &=\sum_{\substack{p\asymp S\ {\rm true},\ p\ne r,\ p\nmid A\\
                   0<|j|\le T,\ j\bar p\equiv\xi\ (r)}}
     b_p c_j\,\chi_*(j,v)\,e_u(-Aj\,\overline{vrp}),\\
 Q_{u,r,v}(\xi)
 &=\sum_{\substack{g\ll F,\ b\asymp B\\
                   d=u-gbv\ {\rm satisfies\ the\ original\ row}}}
  a_{u,d,g,b,v,r}\,
  e_r\!\left(\frac{A}{v}\xi\left(\frac1d-\frac1u\right)\right).
 \end{aligned}                                                       \tag{3}
\]
Here \(\chi_*(j,v)=1\) for the first two choices and \(1_{(j,v)=1}\) for the actual gcd choice. The notation \(\chi_*\) is an indicator, not a character. The original \(\alpha_u\overline{\alpha_d}\overline{\beta_r}\) and any row sign are in \(a\). Every right-prime \(p\) coefficient is in \(b_p\) and is independent of \(u,r,v\), aside from the displayed exclusion \(p=r\) and fixed outer mode labels. Extra permitted \(\ell\)-support only reduces the \(Q\) sum. In particular the potentially nonsmooth relation \(u-gbv\) prime is wholly in \(Q\). The sum over \(\xi\) may run over the whole field: \(W(0)=0\) since \(0<|j|\ll r\).

## 3. The two positive energies

For \(Q\), apply complete Parseval over \(\xi\bmod r\) with \(u,r,v\) fixed. The map \(d\mapsto (A/v)(d^{-1}-u^{-1})\bmod r\) is injective on the retained distinct \(d\) because \(u,d<r\) and all its factors are units. For a fixed \(d\), the number of its \((g,b)\) representatives is divisor-level, since \(gb=(u-d)/v\) is a fixed nonzero integer. Thus at each \((u,r,v)\) the squared norm is \(\ll A^\epsilon SFB\), and
\[
 \sum_{u,r,v,\xi}|Q_{u,r,v}(\xi)|^2
 \ll A^\epsilon (NSR)(SFB)
 = A^\epsilon N^2S^2.                                             \tag{4}
\]
This is where both \(g\) and the short factor \(b\) are genuinely pooled. It also works with the arbitrary bounded row sign.

For \(W\), after Cauchy–Schwarz separates (4), enlarge **only** its positive squared sum in \(v\) to all positive integers with one fixed nonnegative smooth majorant at scale \(R\). The majorant dominates the original range and is supported in \(v\ll P\ll u\). In the case \(v=D_5\), this drops \(D_5\) primality only in this separate positive norm; the \(Q\) factor still carries its true values. The normalized real modes above put any additional \(v\)-dependent factor into \(Q\), so no unsmoothed \(v\) or actual left prime gate remains in this enlargement.

Opening the squared sum over the common \(\xi\) gives
\[
  r\mid jp'-j'p,\qquad n=(jp'-j'p)/r,\qquad
     e_u(-An\,\overline{vpp'}).                                   \tag{5}
\]
If \(p=p'\), the true \(p\ne r\) and \(2T<r\) force \(j=j'\). If \(n=0\) and \(p\ne p'\), distinct true primes would give \(p\mid j\), impossible since \(0<|j|<p\). Thus the exact diagonal contributes \(\ll A^\epsilon NS^2RT\). No other \(n=0\) term is included. In every off-diagonal term \(0<|n|\ll T\ll u\), so \(u\nmid An/(pp')\) in the field. For a fixed pair \((p,j),(p',j')\) there are at most \(A^\epsilon\) eligible true \(r\), by divisors of \(jp'-j'p\ne0\). Importantly this divisor count uses the entire numerator in (5), not a rational coincidence modulo \(u\).

At a fixed off-diagonal term and \(u,r\), smooth completion in \(v\) gives \(O(\sqrt u)\) with the same fixed smooth \(R\) cap. To see this, for \(\lambda=-An\overline{pp'}\not\equiv0\pmod u\), complete \(e_u(\lambda\bar v)\) on the prime field and use the ordinary Weil bound for the complete Kloosterman sum, including the zero Fourier frequency, which is \(-1\). If \(\chi_*\) is present, its two gcd indicators expand into \(t\mid v\) with \(t\) of divisor-level types supported on \(jj'\) (the two divisors combine by their lcm). These \(t\) are \(u\)-units, since \(|j|,|j'|<u\). Write \(v=t x\), with smooth scale \(R/t\) and reciprocal parameter \(\lambda\bar t\ne0\). Each smooth completion costs
\[
  O\!\left(\sqrt u\,\frac{R/t}{u}
           \sum_{m\in\mathbb Z} \left|\widehat w\!\left(
                      \frac{(R/t)m}{u}\right)\right|\right)
  = O(\sqrt u),
\]
since \(R/t\ll P<u\); when the progression is empty the original sum is zero. No lower bound on \(R/t\) is used. This proves the same bound with \(A^\epsilon\) for the gcd variant. Taking absolute values after this completion and using the \(r\)-divisor count in (5) gives the full envelope
\[
    \sum_{u,r,v,\xi}|W_{u,r,v}(\xi)|^2
       \ll A^\epsilon\bigl(NS^2RT+ N^{3/2}S^2T^2\bigr).
                                                                    \tag{6}
\]
Cauchy in (4)–(6), divided by \(C^2\), gives (1) since \(R=P/B=N/(FB)\). The only prime smoothing was the positive \(v\) enlargement. No assumed cancellation of prime weights or new independence between \(g,e\) is used.

## 4. Pooling off-diagonal residues without a pointwise completion loss

For the first two options, \(\chi_*=1\), so in the expanded positive norm of \(W\) the \(v\)-sum depends on the actual tuple only through the **one nonzero field coefficient**
\[
 B_0=-A n\overline{pp'}\pmod u,\qquad
 \Phi_u(B_0)=\sum_{v\asymp R}w(v/R)e_u(B_0\bar v).
\]
The same common, nonnegative enlargement weight \(w\) from §3 is used; it does not depend on \(p,p',j,j',r\). We now use a different count instead of the pointwise Weil bound and the \(r\)-divisor sum. At fixed \(u\) and \(B_0\ne0\), choose the integer \(n\) with \(0<|n|\ll T\), and choose the true \(p\). The congruence
\[
             p'\equiv -A n\,\overline{B_0p}\pmod u
\]
gives \(O(1+S/u)\ll S/N\) actual integer lifts in the \(p'\) interval, hence also at most that many true prime lifts. For each signed \(j\) in its short interval, the identity \(jp'-j'p=nr\) implies \(j'p\equiv jp'\pmod{|n|}\). The complete residue class exists uniquely because \(p\) is a true prime, \(|n|\ll T\ll p\). It has \(O(1+T/|n|)\) allowed signed lifts \(j'\). Now \(r=(jp'-j'p)/n\) is an exact integer, not an additional divisor variable, and we keep it only if it is an actual eligible true prime. This also preserves \(p,p'\ne r\); discarding failed candidates only lowers the positive multiplicity. We used no sum over \(r\) after this recovery. The count at one \((u,B_0)\) is therefore
\[
 O\!\left(S\,\frac S N\,T\sum_{1\le |n|\ll T}
                              (1+T/|n|)\right)
       \ll A^\epsilon\,\frac{S^2T^2}{N}.
 \tag{7}
\]
The complete additive Parseval in \(B_0\bmod u\) has
\(\sum_{B_0}|\Phi_u(B_0)|^2\ll uR\), since \(0<v\ll R<u\) and \(v\mapsto\bar v\pmod u\) is injective on the smooth cap. Hence \(\sum_{B_0\ne0}|\Phi_u(B_0)|\ll u\sqrt R\), and (7) gives
\[
    \sum_{u,r,v,\xi}|W_{u,r,v}(\xi)|^2
       \ll A^\epsilon \bigl(NS^2RT + NS^2T^2\sqrt R\bigr).
 \tag{8}
\]
The diagonal here is exactly the same one in §3. Cauchy using (4) and (8) proves (1'). This use of Parseval is not claimed for a variable \((j,v)=1\) wave or another \(v\)-dependent mask. Such a gcd selector still has (1).

## 5. Strict original first-box windows

The [enclosing first-box corners](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md) give
\[
 z\ge .28995,\qquad f\ge .02734,\qquad
 \eta=\log_A e\in[.06245,.0625],\qquad
 \pi=\log_A(D_5 S)\le .5
\]
up to the fixed dyadic/log envelopes. At \(b=1,\ T=A^{.0271}\), the two exponents in (1') are at most \(-.000120\) and \(-.0522225\). This pays **all** \(0<|k|\le A^{.0271}\), not merely the \((k,\ell)=1\) subset. At the actual \(b=e,\ T=A^{.0896}\) they are at most \(-.000095\) and \(-.00536\). This pays \(e\mid k,\ 0<|k/e|\le A^{.0896}\) on the original \(\ell=D_5e\) rows. The formerly available pointwise-completion estimate (1) already gave a smaller \(.0723\) numerical cutoff, but this is superseded in this specific selector. The absolute low-\(k\) and marked-divisibility selectors are disjoint for large \(A\), since \(e\gg A^{.06245-o(1)}\). The two original marked-divisibility cutoffs below are alternatives, not separate additions.

There is a larger adaptive original selector: \(e\mid k,\ 0<|k|\le H A^{-.0001}\). On each true \(e\)-band take \(T\asymp (H/e)A^{-.0001}\) as an envelope, and keep the literal \(k\) cutoff by the finite separation in §2. Here
\[
 \frac{H}{F e^2}\asymp_{\log}\frac{(D_5 S)^2}{MN},\qquad MN\asymp_{\log} A,
\]
so the exponent of the diagonal term in (1') is at most \(\pi-.5-.00005\le-.00005\). The off-diagonal already saves even on \(T\asymp_{\log}H/e\): with \(h=z+\sigma+q-1,\ q=\pi+\eta,\ d_5=\pi-\sigma\), its exponent is
\[
   h-\eta+d_5/4-z/2=z/2+3\sigma/4+5\pi/4-1\le-.00483625.
\]
The final maximum uses \(z=.29005,\ \sigma=.300185,\ \pi=.5\), and the relative cutoff subtracts a further \(.0001\). Consequently the entire marked \(e\mid k\) digit range is also paid on any \(D_5S\le A^{1/2-\varrho}\) band with a fixed \(\varrho>0\), using the original smooth tail, without a hard digit cutoff. At \(\pi=.5\) for the whole marked digit range the diagonal normalization has exponent **zero**, exactly, and this argument does not close it. The digit range \(e\nmid k\) with larger \(|k|\) is also open. Each strict stated margin is fixed before choosing subpower losses. No claim is made about the other determinant, direct E, or D8 routes.

[Exact finite phase, collision, divisor and corner checks](check-first-box-pooled-original-digit.py).
