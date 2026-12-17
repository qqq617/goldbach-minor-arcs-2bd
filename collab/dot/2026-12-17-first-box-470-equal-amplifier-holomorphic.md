# First box, #469: direct equal-amplifier holomorphic saving at the original level

This supplies a power saving for the **whole equal-amplifier holomorphic part** of the actual #470/#471 U=XY comparison, including the Q-new holomorphic source that was not covered by [the proper-source note](2026-12-17-first-box-470-proper-sources.md). It is a direct original-level proof, not an extension of #438 to holomorphic spectra and not a change of level. The inputs are the original #439/#469 spectral expansion, its stated holomorphic two-norm large sieve, Deligne at layer-out primes, and the ordinary layer-out Hecke relation. No claim on different amplifiers, native J, or the frozen Lean theorem.

## 1. Actual original cap, normalization, and holomorphic signs

Use the same closed first-box frame, \(P=A^{.018}\), \(H_0=H/\delta,\ H_1=P H_0,\ F_*=F/(P\delta), C'=C/\delta,\ \theta=7/64\) and \(s,t\asymp S\) distinct true primes as [the equal-amplifier Maaß note](2026-12-17-first-box-470-equal-amplifier-hecke.md). The original weight and modulus \(Q=st\) are exactly [#436(1)](../codex/436-the-difference-of-two-independently-dilated-frequencies.md) and [#469](../codex/469-keeping-the-equal-dilation-prime-out-of-the-large-index.md). In particular \(\delta g\mid s-t\), the original \(g\sim G\) retains its true support, and \(a\sim P\) is an actual amplifier prime prime to \(A Q\). Keep the two genuine nonzero digits \(h_1,h_2\), and set \(k_0=h_1t-h_2s\), \(k=a k_0\). The size \(H_0\ll_*S\) makes \(k_0\ne0\) and prime to \(Q\), and the pair of digits determined by the signed integer \(k_0\) is unique. This does not use artificial zero-digit axes.

Fix a signed j dyad \(|j|\asymp J\), and a genuine signed difference dyad \(|k_0|\asymp H_0 S/\Delta\), \(\Delta\gtrsim1\). The holomorphic spectrum arises only on the true same-sign Kuznetsov combination; the opposite-sign has no such contribution. On the negative same-sign pair one can use the conjugate coefficients or the standard sign reduction to positive indices; the resulting norms and layer-out Hecke relation are unchanged. The exact holomorphic test is a compact real integral of \(J_{\kappa-1}(x)\) after the original \(c/C'\) change, as in the cited holomorphic expansion. Here
\[
             x^2\asymp_* (G/F_*)(J/S)\Delta^{-1}
\]
with the original factors \(a/P\), \(|j|/J\), \(|k_0|\Delta/(H_0S)\), and \(c/C'\). In particular the cap still uses \(B=Ag\) and \(k=a k_0\) **before** moving any Hecke index. It is not replaced by a test built out of \(B/e\) or a shortened coefficient index.

Use the ordinary common Fourier mode decomposition on the three compact variables \(a/P,\ |j|/J,\ |k_0|\Delta/(H_0S)\), leaving the original real integral. It has the same or easier derivative bounds as the original two-sieve proof: for x in this real range, repeated \(x\partial_x\) of \(J_{\kappa-1}(x)\) is bounded by a fixed polynomial in \(x,\kappa\), by the recurrences, and the required scalings have bounded derivatives on the fixed dyads. The high-\(\kappa\) tail is the original rapidly decaying one (or directly from the Bessel power series for \(x\ll\log^{O(1)}A\)); the retained weight cutoff and mode cutoff can be chosen with their usual arbitrarily small fixed loss. Hence a fixed mode has an \(a\)-weight, a \(j\)-weight, and a \(k_0\)-weight, all of bounded modulus with summable losses, multiplied by a scalar depending on the level, g and the actual weight, outside the coefficient norm. Even the looser original common factor \((F_*/G)^\theta(S/J)^\theta\Delta^\theta\) suffices below. No transformation of the \(k_0\) column, no expansion at \(\ell=0\), and no plus/minus continuation across \(k_0=0\) is used. The initial nonunit-j values can remain: the first square below is a Fourier coefficient sum \(R_{f|W_Q}(j)\) on the actual j dyad, not a layer-out \(\lambda_f(j)\) sum.

The normalization converting a bound \(S^2 H_1\sqrt J (F_*/G)^\theta(S/J)^\theta\mathsf{save}\) for the signed term into the relative \(\mathcal W_{\delta,G}\) cost is the old one. The undamped prefactor \(F_* S^{3/2}H_1/C'\) has exponent \(x+\tfrac52 y+d-1-\xi\le+.000235\) (here \(d=\log_A D\) and \(\xi=\log_A\delta\)). Any surviving top factors \((G/F_*)^{1-\theta}(J/S)^{1/2-\theta}\) are bounded up to the original small losses.

## 2. Exact coefficient energy before Hecke merging

Use all three equal-amplifier rows of #469. In the notation \(n=k_0/v,\ v=r e\), their unshifted Hecke parameters are
\[
 \begin{array}{c|c|c|c}
 & B&r&\text{other gate or factor}\\\hline
 \mathrm{main}&Ag&1&\lambda_f(a)\\
 \mathrm{correction\ I}&Ag/a&1& a\mid g\\
 \mathrm{correction\ II}&Ag&a& a\nmid g,\ a\mid k_0 .
 \end{array}
\]
The two corrections have the actual minus sign, estimated separately as linear terms. In every row \(e\mid B\) before any other estimate; \((v,Q)=1\), and the outside \(\lambda_f(B/e)\) is bounded by the divisor bound by Deligne (also for old forms, as the index is genuinely prime to \(Q\)). The original \(\mu(e)\) is not changed. For main, v=e is independent of a even when a divides g or e. For correction II, \(a\nmid A g\) and \(a\mid k_0\), so \(v=a e\) is the true integer divisibility, not an averaged residue proxy.

Let \(c_n\) be the signed, weighted genuine difference coefficient at \(k_0=v n\), with the fixed \(\Delta\) dyad and the common compact mode. Each signed n has at most one original digit pair. For fixed \(h_1\), the second digit lies in intervals of total length \(O_*(H_0/\Delta)\), and is pinned modulo v since \(v\) is prime to s. Therefore
\[
        \sum_n|c_n|^2\ll_* H_0(1+H_0/(\Delta v))
                      =H_0^2(1/H_0+1/(\Delta v)).                  \tag{1}
\]
The coefficients are fixed before spectral Cauchy. This includes the case of n divisible by a or by e. Empty intervals are omitted. All \(\Delta\) factors in the holomorphic cap are absorbed using \((S H_0)^{2\theta}/H_0\ll A^{-.06353046875+o(1)}\) and \(2\theta<1\). There are only divisor-many e per true position, with no broadening of the position set or of e in this proof.

## 3. Genuine a-Hecke main row, at the original level

For a fixed mode of §1 and a fixed block I, \(c_n\) in (1) with v=e is common for the a-sum: \(k_0,e,\Delta\), the true digit hats and the support do not depend on a. The only remaining a dependence is the original amplifier weight, the known compact Fourier mode in a/P, and \(\lambda_f(a)\). All block gates on a are imposed before forming the column. The twisted scalar from the Bessel mode may depend on f but not on a,j,n after separation.

Use \( \lambda_f(a)R_f(n)=R_f(a n)+{\bf1}_{a\mid n}R_f(n/a)\) at the actual layer-out prime a. This holds in the original oldspace as well; if choosing the other cusp it follows by commuting \(T_a\) with its original \(W_Q\). The two actual common coefficient maps are
\[
 c^+_I(m)=\sum_{a\in I:a\mid m}\zeta_a^{\rm mode}c_{m/a},
 \qquad
 c^-_I(m)=\sum_{a\in I}\zeta_a^{\rm mode}c_{am}.
\]
As in the finite argument of the Maaß companion,
\[
               \sum_I(\|c_I^+\|_2^2+\|c_I^-\|_2^2)
                                        \ll_*P\|c\|_2^2.          \tag{2}
\]
The first map uses divisor-level \(a\mid m\) multiplicity before summing a. The second uses Cauchy among \(O(P)\) a values in its own block, then divisor-level \(a\mid n\) multiplicity when returning to original n. Both signed support lengths are \(\ll_* PH_0 S=H_1 S\), below the actual level \(Q\asymp S^2\) by a fixed power (worst exponent −.069390). The j length \(J\ll_* S\) is unchanged.

Now apply two ordinary **per-original-level holomorphic spectral large sieves**, the exact two norms used in #439 §2/#287 §2. After the harmless Deligne \(\lambda_f(B/e)\) scalar, the first square is \(\ll_* J\); \(R_{f|W_Q}(j)\) has the same norm by original \(W_Q\) unitarity. The second square is \(\ll_*P H_0^2(1/H_0+1/(\Delta e))\) from (1)–(2), since its enlarged support is still below Q. This is the only amplification change: the previous factor \(P^2\) in the second square is reduced to \(P\), with the real geometric caps intact. After the \(\Delta^\theta\) allowance, the old positions count \(S^2\) with divisor-level g,I,e, and the dyadic/mode sums, this bounds the main by its old absolute normalization times \(P^{-1/2}\). The relative W exponent is at most −.008765.

## 4. Both correction rows in the same original spectral split

For correction I fix a. Keep \(a\mid g\) in the actual summation, hence \(a\mid(s-t)\); there are \(O_*(S^2/P)\) different allowed pairs (s,t) at fixed a, with divisor-level g,I,e multiplicity. Each true level uses first square \(\ll_*J\) and second square \(\ll_*H_0^2(1/H_0+1/(\Delta e))\), by (1) with v=e and the original short supports. Both estimates are per actual level; there is no t widening. Triangle over \(a\) costs P already in \(H_1=P H_0\), so the gain is \(P^{-1}\) in the normalized absolute bound. Its W exponent is at most −.017765.

For correction II fix a and retain \(v=a e\) in the **actual** difference column. The first square remains \(\ll_*J\); for the second use (1) with v. In this case
\[
        \Delta^{2\theta}(1/H_0+1/(\Delta a e))\ll_* P^{-1},
\]
since \(\Delta\ll_* S H_0\), the first term's worst exponent is −.06353046875, and the second is \(\le 1/P\) up to constants. Thus the rate \(P^{-1/2}\) follows directly at each true level, with no use of a density of t or of a nonunit mark in any dual variable. Sum a as in the previous row (this time with the full \(O_*(S^2)\) true position count at fixed a). W exponent at most −.008765.

This establishes the original equal-amplifier holomorphic projection in full, both proper old and Q-new, with original Steinberg special positions and all genuine divisibilities retained. The opposite-sign geometry does not acquire a holomorphic term. The already proved equal-amplifier Maaß and continuous statements remain separate spectral projections. The different-amplifier same-sign holomorphic comparison and the true newspace dense low Maaß remainder are not settled.

[Exact support, Hecke indices, and exponent audit](check_first_box_470_equal_amplifier_holomorphic.py).