# The genuine Fourier major arcs of the antisymmetric projective-dual divisor sum

**Scope.** This is an independent decomposition of the exact whole unfolded coprime projective-dual term of [the antisymmetric divisor interface]. It uses the full factorized h input (the optional hard low κ slice is paid separately in the positive comparison). The true Fourier major arcs below, at each surviving real Gaussian scale, are strictly small. This is not a projection of the original signed high table, and it does **not** commute with the separately paid actual \(\Delta\)-, l- or \(v\)-masks.

Write \(s_1,s_2,s_3,s_4\asymp I\) for the actual four right denominators, \(q=s_1s_2,\ q'=s_3s_4,\ (q,q')=1,\ M=qq'\), and
\[
\Delta=\sum_{i=1}^4\epsilon_i h_i M/s_i,\qquad
 X=M/(CV),\quad Y=C,\quad XY=M/V,\quad V\asymp I/H.
\]
Keep the exact \(CV\) scalar. The whole large Gaussian scales \(a\ge A^{.046000}\) are already paid before this decomposition by [the adaptive real-scale comparison]. For each smaller actual scale, the major arcs are the intervals
\[
 \alpha=\rho/b+\beta\bmod1,\qquad
  (\rho,b)=1,\quad 1\le b\le A^{.119000},\quad
 |\beta|\le \frac{A^\epsilon}{XY},
 \tag{1}
\]
with a fixed sufficiently small soft \(\epsilon>0\). One can use their union rather than sum overlapping arcs.

## 1. Exact Fourier generating sum: the complete main is zero, axes are not

At each Gaussian pair write its real antisymmetric test as \(W_a(x,y)\), including the actual scale weight. Define its divisor coefficient at zero to be zero. Its signed-integer Fourier generating function is exactly
\[
 S_a(\alpha)=\frac12\sum_{m,n\in\mathbb Z}W_a(m/X,n/Y)e(\alpha mn)
  -\frac12\sum_{m\in\mathbb Z}W_a(m/X,0)
  -\frac12\sum_{n\in\mathbb Z}W_a(0,n/Y).
 \tag{2}
\]
The half converts the two signs of the m-divisor into the one positive m in the actual divisor sum; \(W_a(0,0)=0\). The two axes carry \(e(0)=1\) and are retained. The Gaussian decay gives absolute convergence at each scale; the a-pair weights sum absolutely.

On (1) complete \(m,n\) jointly mod b. The zero Poisson coefficient has the **complete** scalar \(XY\,b/b^2=XY/b\), since \(\sum_{m_0,n_0(b)}e_b(\rho m_0n_0)=b\). Its integral is
\[
 \iint W_a(x,y)e(\beta XYxy)\,dx\,dy=0
\]
by exchanging \(x,y\) at the same real offset. For the nonzero Poisson terms the actual normalized widths in both coordinates are at least \(\min(X,Y)/(a b)\), which is power-large throughout (1) and \(a<A^{.046000}\). Rescaling a paired Gaussian preserves the product \(xy\), so derivatives of \(e(\beta XYxy)\) cost only the arbitrarily small soft powers in \(\beta XY\), times Schwartz factors on the true normalized modes. Complete residue coefficients can be bounded by \(b^2\), with the \(1/b^2\) already in Poisson. Their nonzero-mode total is an arbitrary power-small error. In (2) the two true axis weights at scale a are bounded by \(O(a^{-11}(1+aX+aY))\); summing all surviving scales gives \(O(X+Y)\), not zero.

## 2. Exact h selection forces a genuine short prime denominator

First consider the full h product with its genuine p and \(p'\) digit tests. The extra reciprocity mode factor \(\widehat W(\xi-\kappa V/q)\) can be smoothly separated in the two bounded variables \(Vh_i/s_i\), with summable mode mass uniformly after the original decaying \(\xi\)-envelope. For example insert fixed compact cutoffs in those two variables, and Fourier invert the resulting two-variable function; its derivatives have arbitrary rapid decay in \(\xi\). Thus each fixed real mode has one smooth h-profile per digit. All actual s labels and their prime/ordering gates stay in place. The Fourier transforms of the individual h-profiles retain their original smooth tails, with the usual arbitrarily small fixed soft losses from truncating the summable real modes.

If the preceding source kept the hard high cutoff \(|\kappa|>A^{.527000}\), first use a triangle inequality in the positive \(n\)-projection seminorm: the high packet is the full one minus the true low packet. This is not dropping a hard condition from a signed sum. For that low packet the written \(m=1\) input with genuine per-packet energy \(H A^{.527000}/I\) gives relative bounds
\[
 \frac{\sqrt{H A^{.527000}}\sqrt{S_o}}{I^{3/2}},\qquad
 \frac{A^{.527000}\sqrt H}{N\sqrt{IS_o}},
\]
of exponents \(-.005035,-.001635\). This repeats the count at the positive scale itself, including the true moving-p' digit inclusion–exclusion. At fixed frozen \(p'\), that positive comparison puts the same digit restriction in both copies and all fixed gates/modes remain common, as in [the positive projection]. A different arbitrary hard κ mask is not opened here.

For the Fourier expansion of (2), expand the literal small-prime h digit tests. An own-\(p_i\) omitted digit is \(p_i\mid h_i\). A frozen auxiliary \(p'\) from the positive copy comparison imposes \(p'\mid h_i\) in its named slots, with at least one in each quadratic copy. Thus \(h_i=d_i k_i\), with \(d_i\in\{1,p_i,p',p_i p'\}\) in its actual type. The actual \(V_i\)-gate subtracts the literal singleton \(h_i=0\) in each such slot, with its own profile value; nonzero \(V_i\)-multiples are power-small by \(H\ll V_i\) (or absent with a supported digit cutoff). Expand these singleton subtractions exactly before Poisson on the remaining unrestricted \(k_i\)-sums. The supplied singleton cost is \(O_*(1)\), with no frequency restriction. All inclusion–exclusion terms are estimated on the same restricted Fourier arc integral. In particular, even if an artificial tuple has \(\Delta=0\), its arc integral is not set to zero: the complete-period zero Fourier coefficient of (2) disappears only before restricting the integral. On the actual primitive coprime table \(\Delta\ne0\).

Poisson in one such \(k_i\)-slot has amplitude \(O_*(H/d_i)\). Unless power-small, it requires an integer \(n_i\) with
\[
  \left|d_i\alpha M/s_i-n_i\right|\ll_* d_i/H ,
\]
also for the true signs after changing \(n_i\)'s sign. Under (1) this gives the integer inequality
\[
 |\,\rho d_iM-bn_i s_i\,|
       \ll_* b\, d_i(V+s_i/H)\ll_* b\,d_i I/H.                \tag{3}
\]
Both integers on the left are multiples of \(s_i\). Whenever \(d_i\) contains at most one small prime, the true \(H/d_i\) has exponent at least .122240 and (3) is \(<s_i\) on (1), for small enough soft losses. Thus \(b\mid d_iM/s_i\) at that slot. On the true packet this implies \(b\mid p'M\) (or \(b\mid M\) with no frozen prime), since \(d_i\mid p_i p'\) and \(p_i\mid s_i\). All those primes are in separated actual bands. The smallest short prime has exponent .059830, so \(b\le A^{.119000}\) can be only 1 or a single actual short prime of \(p'M\). No arbitrary residue-class prime count is used: for each fixed actual tuple the sum of its available numerators is \(O_*(A^{.062500})\).

The only exception with no such unrestricted lightly marked slot is that every non-singleton slot has \(d_i=p_i p'\). Retain all \(O(A^{.238000})\) rational centers. Each such slot loses at least \(A^{.119660-o(1)}\) from \(H/d_i\) compared with \(H\). Each singleton zero slot separately loses \(H\), whose exponent is strictly larger than .119660, regardless of its digit tags. Thus the four losses total at least \(A^{.478640-o(1)}\), including the all-singleton case. After summing \(O_*(A^{.062500})\) frozen primes the exponent \(.238000+.062500-.478640<0\) is already strictly smaller than the ordinary numerator allowance. In the ordinary frozen cases the same quadratic copy rule gives at least two named \(p'\) slots across the four factors. An unrestricted named slot loses \(p'\), and a named zero singleton loses \(H\gg p'\), so these slots repay the single sum over the actual frozen \(p'\) labels. Unmarked singletons can only reduce the bound.

## 3. Bound and scope

The true major arc width for each available numerator is \(O_*(1/(XY))\), the exact axes in (2) are \(O(X+Y)\) after the Gaussian weights, and \(X>Y=C\) on the original frame. Thus after the actual \(O_*(I^4)\) denominator quartets the major-arc component is
\[
              O_*\left(I^4 H^4 A^{.062500}/C\right)
\]
before the \(CV\) dual scalar. That scalar cancels the same \(V\)-lift and \(c\asymp C\) Parseval normalization of the ambient positive comparison. With exterior factor \(C\sqrt N\) and target \(\mathcal B=N^2I^2S_o\), the worst exact relative exponent is \(-.0396725\). This is \(O(A^{-.039}\mathcal B)\) at this sufficient-bound scale with small fixed soft losses. Restoring a previously cut low κ slice uses its own weaker small positive bound above, not this exponent.

What remains here is the genuine signed Fourier complement of (1) at the surviving real scales. The previously paid Δ/l packets or the unit-\(v\) covariance are not additional commuting projections of this Fourier decomposition.

[the antisymmetric divisor interface]: first-box-original-projective-dual-antisymmetric-conductors.md
[the adaptive real-scale comparison]: first-box-original-projective-dual-adaptive-gaussian-conductors.md
[the positive projection]: first-box-original-native-smooth-high-positive-n-projection.md
[Finite and exact corner checker](check-first-box-original-projective-dual-signed-Fourier-major-arcs.py).