# Original \(56\) all-four-hit table: near true right products

**Scope.** In the literal residual nonzero \(h\) table of [the native three-active variance], on its true \(u\ne d,\ p\ne p',\ V\ne V'\) samples, the pair region
\[
        |pV-p'V'|\le A^{.325000}
\]
has a fixed power saving relative to \(MN^2/P\). This estimate uses the written projective large sieve [\(\#571(2)\)] underlying [\(\#573\)], with a new proof of its restricted packet energy below. It does not cover the generic separated right products, nor formally certify the written analytic chain. The close-product selection is on the exact native all-four-hit/nonzero table, not on an earlier positively enlarged Fourier form.

## 1. Interval-packet inverse fourth moment

Let the actual denominators \(s=pV\) lie in an integer interval \(I\) of length \(B\) within fixed dyads \(p\asymp J,\ V\asymp R,\ s\asymp S=JR\), with the two prime bands separated. Assume \(B\gg\max(J,R,H)\), up to fixed dyadic constants, and \(0<|h|\le H<\min(S,R)\). Initially retain only \((h,s)=1\). Absolute coefficient bounds are imposed on the actual common \(b(s,h)\); no support in \((c,x)\) changes these coefficients. Then
\[
 \sum_{c\le C}\sum_{x\bmod c}^{*}
 \left|\sum_{\substack{s\in I,\ s=pV\\(s,c)=1}}
        \sum_{\substack{0<|h|\le H\\(h,s)=1}}
                 b(s,h)e_c(hx\bar s)\right|^4
    \ll_* (C^2+S^3H)(BH)^2.                                   \tag{1}
\]
The prime-only version has denominators \(V\asymp R\) in an interval of length \(B_R\ge H_R\), and right side \((C^2+R^3H_R)(B_RH_R)^2\); no condition \(B_R\ge R\) is needed in that version.

Here is the restricted energy proof, so the improvement \(B^2\) is not inferred from a generic full-denominator moment by monotonicity. Follow the *primitive* lift of [\(\#573\), §2] with stretch \(W\asymp S/H\). Give each \(x\) at least \(W\) representatives \(y=x+j_0 c\), \(0\le y\ll cW\); these are actual primitive \((c,y)\) directions. Additive reciprocity and a common real Fourier mode turn the summand into the primitive affine-slope function \(z_s\) on modulus \(s\):
\[
 z_s([c:y])=1_{(s,c)=1}
                    \sum_{\substack{0<|h|\le H\\(h,s)=1}}
                    b_{\rm mode}(s,h)e_s(-h y\bar c).
\]
The integrating mode envelope is the same as in \(\#573\), since \(h W/s\) stays bounded. One may take fourth roots and use Minkowski before summing modes. The bounded coefficients still have the original denominator interval and digit support. At each prime of \(s\) this is genuinely primitive: \((h,s)=1\) gives unit additive slope and the non-affine point is zero. The energy \(E_s(z_s)\ll H\) is ordinary finite Parseval on the affine slopes. The separate fourth mean \(\mathbb E_{\mathcal L_s}|z_s|^4\ll H^3\) follows by additive orthogonality, because three signed digits determine the fourth modulo \(s\) with bounded multiplicity and the affine chart has \(s/J_s\le1\) of the measure.

Put \(Z=(\sum_s z_s)^2\), and use the finite primitive projections \(\Pi_q\) of [\(\#572\), §§2–3]. Each term of \(Z\) has \(q\le S^2\) up to a fixed dyadic enlargement. For any expanded four denominators all appearing prime factors must appear at least twice, else the projection inner product is *exactly zero* by the singleton top-coordinate argument of \(\#572\). In nonzero cases the local probability Cauchy there gives, up to bounded \(\omega\)-factors,
\[
      |\langle\Pi_q(z_{s_1}z_{s_2}),z_{s_3}z_{s_4}\rangle|
                   \ll (S H)^2/[s_1,s_2,s_3,s_4].
\]
Since all factors are from the two disjoint prime bands there are at most two distinct \(p\)'s and at most two distinct \(V\)'s. The local factors from \(\#571(2)\), and the number of label tuples or \(q\)'s per lcm, are bounded by a fixed log power (there are at most four distinct prime factors, all squarefree). For the nonidentical cases the reciprocal lcm sum is \(\ll (B/S)^2\), as follows.

* With two distinct \(p\)'s and two distinct \(V\)'s, the four chosen edges on these two prime sets have degree two at each vertex, counting repeated edges. They admit two actual edges with no shared vertex (either the two repeated disjoint edges, or either matching of a cycle). Thus the lcm is the product of two actually selected denominators in \(I\), and the reciprocal sum is bounded by the square of the sum of \(1/s\) over those denominators. There are \(O(B)\) such integers and their labels are uniquely recovered by band.
* With a single \(p\) and two distinct \(V\)'s, at fixed \(p\) the interval contains \(O(1+B/p)\ll B/p\) available \(V\)'s. The lcm weight is \(1/(p V_1V_2)\). Summing \(p\asymp J\) and both \(V\)'s gives \(O((B/(JR))^2)\). With one \(V\) and two \(p\)'s use \(O(1+B/V)\ll B/V\) and the identical conclusion. These are precisely where the hypotheses \(B\ge J,R\) are used; the many-prime lengths are not asserted short here.
* If all four denominators equal \(s\), sum that diagonal separately. The summands \(\|\Pi_q(z_s^2)\|_2^2\) are nonnegative, and the total over its \(q\)'s is \(\mathbb E|z_s|^4\ll H^3\) by Parseval on primitive projections. The log-bounded \(\#571\) weights are harmless. There are \(O(B)\) choices, so this portion is \(O_*(B H^3)\ll_* B^2H^2\).

These exhaustive cases bound the *weighted primitive energy of \(Z\)* by \(O_*(B^2H^2)\). For the prime-only version, the two-distinct-prime lcms are similarly products of two actually selected primes in its interval, and the all-equal comparison uses \(B_R\ge H_R\); this proves the stated variant. Apply the written [\(\#571(2)\)] on exactly the same stretched primitive-direction ball of radius \(\ll C\sqrt W\) as the ordinary [\(\#573\), §2] proof. Divide by the number of \(y\)-representatives, so the resulting volume factor is
\(((C\sqrt W)^2+S^4)/W=O(C^2+S^3H)\).
There is no second \(W\) gain and no assumption that these local prime roles are independent on the actual physical sample. This proves (1) and its prime-only variant.

## 2. Actual restricted Gram and complete residue recovery

Use the exact scales of [the native three-active variance]:
\[
 U\asymp N,\quad m\asymp M,\quad \ell=Dj\asymp P,\quad
 p,p'\asymp J,\quad V,V'\asymp R,\quad
 s=pV,\ r=p'V'\asymp S,\quad H=P S^2/M,\quad C=NS.
\]
In case the two copied prime dyads differ, \(J,R\) here and in the shortened inner calculation refer to the \(p,V\) side. A nonempty near pair forces the two product dyads comparable, so \(S\) and hence \(C,H\) still have their common product scales. There is no assumption that the two individual \(p\)-dyads (or \(V\)-dyads) are comparable by constants. The outer role split remains separate; for example \(N/(\ell p')\le A^{-.002215+o(1)}\) follows from the corresponding true outer exponent of \(jp'\). Both copied left and right labels remain genuine. Use the signed difference \(g=(u-d)/\ell\ne0\); \(|g|\ll F=N/P<p'\) by that fixed margin. The four-hit formula has actual prefactor \(M/(\ell rs)\) and phase
\[
   e(Ah/(u\ell rs))\,e_{ur}(Agh\,\overline{ds}),\qquad h\ne0 .
\]
The center subtraction and all lower-hit masks are already assigned in the exact old order. Here \(p\ne p'\), \(V\ne V'\) hold before this split, \(s,r\) are coprime, and \(u,d\) are distinct genuine \(Y\)-primes with appropriate size-unit gates to \(p,p',V,V'\). On \(c=ur,\ x=Ag\bar d\bmod c\), \(x\) is a genuine unit because \(g\ne0\) is shorter than even \(p'\). The \(u,p',V'\) roles are recovered from \(c\) by size. A candidate \(g/d\) is reduced, and determinants of two candidates have absolute size \(O(FN)<c\), so \(c,x\) recover \(g,d,\ell\), exactly within these signed windows. A dyadic marked-prime node adds no multiplicity as both \(u,d\) belong to the same disjoint node. With \(r\) restricted to an actual integer packet of length \(B\), the outer position count is \(O_*(N^2 B)\): for fixed \(u,d\) choose \(\ell\) among divisors of \(u-d\), and each \(r=p'V'\) has its literal unique role split. This is an actual restricted sample count, not cardinality of a fictitious completed outer interval.

For \(B=A^{.325000}\) partition \(s,r\) into integer packets of length \(\asymp B\). Only boundedly many neighboring \(s\)-packets are paired to each one of the \(O(S/B)\) \(r\)-packets. Keep the exact cutoff \(|s-r|\le A^{.325000}\) by a finite Fourier expansion of its integer **difference** in each such packet pair, with frequency group a fixed multiple of the maximal difference range, and \(\ell^1\ll\log A\). This leaves independent factors on \(s,r\); it does not replace the near subset of a signed sum by a larger subset. The original real Poisson weights separate in \(h,s,r,u,\ell\) as in [the native three-active variance]. Their Fourier mode losses are fixed log powers from the ratio \(A/(UM)\), after truncating signed h at \(H A^\epsilon\) with an arbitrarily small fixed \(\epsilon>0\) and choosing the tail order large first; the real cutoff and the two copied right prime weights stay in the appropriate mode. The same reasoning separates any previously admitted unmasked original right-product comparison. Thus the packet coefficient in \(s,h\) is common across \(c,x\), as required by (1).

For the primitive inner digits \(p\nmid h\) (and \(V\nmid h\) automatically since \(H<R\)), apply (1) inside a packet, and use Hölder over the actual positions just recovered. After summing the packet pairs, dividing the inverse-sum bound by \(N^2 S^2\) gives fourth power at most
\[
     \ll_* \frac{B}{S}
                     \left(\frac{H^2}{S}+\frac{H^3}{N^2}\right). \tag{2}
\]
Indeed the position factors before this normalization are
\((S/B)(N^2 B)^{3/4}(C^2+S^3H)^{1/4}(BH)^{1/2}\).
Restoring the actual prefactor \(M/(P S^2)\) converts the same relative bound to \(MN^2/P\). No \(p'\mid h\) exclusion has been imposed; \(p'\) occurs in the actual modulus, not in the inner \(s\).

## 3. The true inner \(p\mid h\) axis

If \(p\mid h\), freeze the true \(p\) first and put \(h=p k,\ s=pV\). The outer record already excludes \(p=p'\); retain this exclusion when the prime-only inner norm is enlarged. Then \((p,c)=1\), and the exact finite phase is \(e_c(A g k\overline{d V})\). The real phase and Poisson cap are evaluated on the same substitution \(h=p k\) (no additional scalar is inserted). The actual \(V\)-packet is an interval of length \(O(B/p)\), not the whole \(R\) dyad, and \(|k|\ll H/p\). In particular \(B/p\gg H/p\) and the prime-only packet lemma applies. Use the same recovered \(c,x\) and outer packet positions, with \(c\asymp NS\) still containing the actual other prime \(p'\). The inside volume comparison \(R^3(H/p)<C^2\) has fixed power room. The fourth-root packet factor \(((B/p)(H/p))^{1/2}=(BH)^{1/2}/p\) thus pays the sum over actual \(p\) harmonically. Reusing the same \(S/B\) packet and exterior normalizations gives just the first term of (2), \((B/S)H^2/S\). This is the entire inner nonprimitive axis; no higher gcd is possible since \(s\) is the product of the two distinct true primes and a nonzero \(h\) is shorter than \(V\).

## 4. Correlated scales and strict statement

With the original containing frame \(y=\log_A N,\ d=\log_A D,\ \pi=\log_A(DV),\ \eta=\log_A(pj),\ a=\log_A j\), write \(\sigma=\log_A S=\pi-d+\eta-a\), \(h_*=y+2\eta+2\pi-d-a-1\), \(b=.325000\). All hypotheses \(B\gg \max(J,R,H)\) and \(H<R\) hold with ample fixed room; original scale changes and product windows yield only the usual \(o(1)\). In (2) the two normalized fourth-power exponents are
\[
\begin{aligned}
 b-\sigma+2h_*-\sigma&=b+2(y+\eta+\pi-1)\le-.029900,\\
 b-\sigma+3h_*-2y&=b+y+5\eta+5\pi-2d-2a-3\le-.002080 .
\end{aligned}
\]
For the \(p\mid h\) shortened volume, \(R^3(H/J)<(NS)^2\) follows already from the exact frame (largest exponent of their ratio is \(-.216790\)). Thus after choosing the available fixed small power losses within the displayed gap the **variance contribution** is \(O(A^{-.000400} MN^2/P)\), safely below the fourth root of the weakest exponent. The exterior Cauchy is the one in the native comparison. No other all-four-hit product-distance region is removed.

[\(\#571(2)\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/571-primitive-components-at-prime-powers.md
[\(\#572\), §§2–3]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/572-projective-moments-from-local-projections.md
[\(\#573\), §2]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/573-even-moments-for-integer-denominators.md
[the native three-active variance]: first-box-original-three-active-p-v-variance-overlap.md
[Finite checker](check-first-box-original-all-four-hit-near-right-products.py): 20,736 denominator graphs, 36 additive-affine fourth means, 1,728 exact inner p-axis phases, and 32 rational corners. The projective large sieve is the stated written analytic input.
