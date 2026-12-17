# First box native J: actual left Fourier fourth moment and a high-value cut

This is a separate, genuine sufficient version of the original nonnegative b-lift W, not a sign claim on the final ordinary pure-\(\delta\) Gram. It pays the high-value part of the **actual left additive Fourier vector** in a centered pairing. It leaves a bounded-left-vector joint covariance, not a proof that this low-value signed sum is already small. The fourth moment and the individual cut below are unconditional at this interface; any earlier GRH input in the project is not removed by them.

## 1. True left sample and its fourth

Use the closed native scales \(u,d\asymp N,\ r\asymp V_b,\ \ell\asymp P_l,\ g\ll F=N/P_l,\ c=ur,\ C_0=NV_b\), keeping the true prime \(u,d,\ell,r\) from #531 and the true equality \(u-d=\ell g\), \(g\ge1\). We need \(\ell^2\gg N,\ g\ll\min(u,d,r),\ (A,c)=1\); all have fixed room. Any fixed small δ from the positive reduction can be absorbed into the g scale, keeping the true prime ℓ; a fixed unit rescaling of A does not change the fourth. The main dyadic dimensions and all weights allow the original log/divisor losses. In particular we do not widen \(d\) to arbitrary integers in the following fourth, and we need no spectral opposite-cusp widening. For fixed \(u,r\) a single actual left tuple has residue \(x=A g\bar d\bmod c\), which is a unit. Let
\[
        E_c(t)=\sum_{\ell,g:\ d=u-\ell g}w_{u,r,\ell,g}\,e_c(tx).
\]
Here the weights are the fixed bounded/sample-majorizing common modes; the proof of the moment even permits arbitrary bounded weights and arbitrary restrictions of the indicated true samples, independent of t. At each fixed \(c\) the true sample map is injective up to divisor factorization of c: equality implies \(c\mid g_1d_2-g_2d_1\), whose height is \(O(FN)\ll c\); the true large primes \(d_i>g_i\) then give \(d_1=d_2,g_1=g_2,\ell_1=\ell_2\). In particular the complete left second moment is \(O_*(C_0^2 N)\).

By exact additive orthogonality, the complete fourth equals c times the signed-weighted count of four right input residues with the \(+,+,-,-\) equality. On both local coordinates \(A\) cancels. At u, \(g_i/d_i\equiv-1/\ell_i\), since \(d_i=u-\ell_i g_i\) and the chosen \(g_i,\ell_i\) are u-units. At r, the original rational denominator \(d_i\) is a unit. Thus the two exact tests are \(u\mid D_0,\ r\mid D_1\), where
\[
 D_0=(\ell_1+\ell_2)\ell_3\ell_4-(\ell_3+\ell_4)\ell_1\ell_2,\qquad
 D_1=\sum_{i=1}^4\epsilon_i g_i\!\prod_{j\ne i}d_j,\qquad
 (\epsilon_1,\epsilon_2,\epsilon_3,\epsilon_4)=(1,1,-1,-1).
\]
No residue condition on \(D_0,D_1\) is imposed before this signed expansion. We now upper-bound by absolute record counts.

* If \(D_0\ne0\) and \(D_1\ne0\), fix the four \(\ell\)'s and four g's. Nonzero \(D_0\) gives at most divisor-many eligible u. Once u (and hence all \(d_i\)) is fixed, nonzero \(D_1\) gives at most divisor-many r. Count \(O_*((P_l F)^4)=O_*(N^4)\) for all such records (before the c factor).
* If \(D_0=0,D_1\ne0\), the two pairs of true prime \(\ell\)'s coincide as multisets: clear denominators in \(\ell_1^{-1}+\ell_2^{-1}=\ell_3^{-1}+\ell_4^{-1}\), and each prime divides its signed multiplicity (absolute value at most 2). Count \(O_*(N P_l^2 F^4)\) using at most N choices of u and divisor-many r from \(D_1\ne0\).
* If \(D_1=0\), clear the **distinct** prime \(d\) denominators first; each such denominator d divides its signed sum of at most four \(g_i\)'s, of absolute value \(<d\). Thus each d-group balances exactly. Either there are two matched d's, so equality of the corresponding positive/negative g's yields the same \(\ell\) and pairings of actual whole left tuples, or all four d's coincide. In the latter case all \(\ell_i\) are prime divisors in the true interval of the same nonzero \(u-d\), and \(\ell^2\gg N\) permits only one such prime, after which the \(g_i\)'s agree. Thus there are no new cross records in the \(D_1=0\) sector. Bound the two paired partitions by \(O_*(C_0 N^2)\) using at most \(O(P_l F)\) left inputs for each u,r, and count any duplications harmlessly.

It follows that
\[
  \sum_{u,r}\sum_{t\bmod ur}|E_{ur}(t)|^4\ll_* C_0^2 N^2.
\tag{1}
\]
More precisely its truly nonpaired contribution, normalized by \(C_0^2 N^2\), is \(O_*(N/V_b+F^2/V_b)\). These are strict negative powers on this closed native box. In particular (1) is not just a prime-u inverse ℓ estimate for a fixed t_r; the true left \((\ell,g)\) sample is counted together in both coordinates, and t=0 is allowed in the moment.

## 2. Exact cut in the positive native criterion

At the original W b-lift **before** any signed Gram or ℓ completion, bound each sample set by its tuple multiset as in J/I; do not discard the true left primes \(u,d,\ell,r\). Removing harmless exterior weights by nonnegative comparison, p only occurs in \(x_0=A g\overline{dp}\); it can be filled over the common true prime interval while leaving the original \(u-d=\ell g\) window. Here \((p,ur)=1\) automatically by scales. Right p–b exclusions may be filled only at the positive b-lift exactly as in J; the genuine right units and any original fixed divisor profiles remain. On each common right mode the resulting nonzero-difference term after b-lift is
\[
 W_{\rm nz}/B
   =\sum_{c}\sum_{t\bmod c} E_c(t)\mathcal A_c(t),
 \qquad
 \mathcal A_c(t)=\sum_{\substack{p,Q,k\\ k/(pQ)=t\ (c)}}w_p\beta_{Q,k}.
\tag{2}
\]
All β are the original common table (with its b profile \(b/B\)); use the usual finite modes and norm triangle as in I(7). After this square has been lifted and opened, split the nonzero-difference linear table from the true zero difference by the original J diagonal estimate; then split the raw true shared-long table by [the already paid shared-long branch](2026-12-16-first-box-native-j-shared-long.md). That estimate is already linear in this same positive multiset comparison and does not require later ℓ completion. The added p-tuples have bounded divisor multiplicity per original x₀: equality of g/(pd) residues gives exact rational equality since FRN≪c, forces d same (true primes larger than g,p), and the possible g are divisors of the nonzero u−d, with p unique for each g. Thus earlier shared-long norm/payment remains valid for this comparison. Its additional square exponent is at most −.0419700 here (add half of it to original W capacity). Equation (2) denotes only the resulting nonzero, distinct-true-long branch, and is not monotone under arbitrary label masks. The sign/conjugate convention can flip t; all estimates are unchanged.

Write \(\mathcal B_c=P_uP_r\mathcal A_c\) in the full additive input coordinates. Exactly \(\sum_{\lambda \bmod u} E_c(\lambda,\gamma)=0\) and similarly in the r coordinate, because all underlying \(x=A g/d\) are genuine units. Thus \(\sum E_c\mathcal A_c=\sum E_c\mathcal B_c\). We may split the latter using a magnitude mask on \(E_c\) **only after** this equality; the high mask alone need not be centered. This is not a claim of raw unit or high masks on the original uncentered table.

Here \(R\) is the true p scale, \(B\) the b lift, \(V=S/R,\ \mathscr D=V^3H/B,\ Z=V^2H^2\). With \(p\nmid k\), pack p into the reduced denominator \(pQ\): p is the unique prime in its mark scale in \(pQ\) since right small companions \(\ll A^\alpha\) and long primes \(\asymp V_b\) are outside that scale. The weighted squared coefficient norm is \(O_*(R Z)\), packed aperture \(H/(R B V)\), and shape \(R\mathscr D\ll C_0^2\). With \(p\mid k\), [the own marked-numerator folding](2026-12-16-first-box-native-j-own-marked-numerator.md) is usable **as a coefficient lemma before any Gram**: reduced \(k_0=k/p\) is primitive, squared norm \(O_*(L_f Z)\) with \(L_f\ll R\), and shape \(\mathscr D/R\). Original weighted \(d_0\) profiles and common \((c,\alpha_{\rm gcd}\beta_{\rm gcd} d_0)=1\) conditions are handled exactly once as in I(7); no raw zero enters the divisor bound. The correlated exponents of packed shape relative to \(C_0^2\), folded shape relative to \(C_0^2\), and folded coefficient penalty relative to \(R\) are at most \(-.0293400,-.1490500,-.0472100\), respectively. In the last bound \(L_f=A^{2\alpha}(1+H R B A^\alpha/V)\) has worst raw exponent \(+.0126700\), with \(R=A^{\eta-\alpha}\) retained at each of the 64 correlated corners. Double additive Parseval on \(\mathcal B_c\) keeps only physical unit coordinates, so #578’s additive pre-character result in the two packed pieces and norm triangle give
\[
                        \sum_c \|\mathcal B_c\|_2^2 \ll_* C_0 R Z .
\tag{3}
\]
No GRH multiplier for the p primes is needed in (3), since this chart has no \(p\mid\nu\) or \(\nu\) labels.

Take the actual magnitude gate \( |E_c(t)|>\sqrt N\,A^{.0042}\) in the centered pairing. By (1),
\[
       \sum_{c,t \ {\rm high}}|E_c(t)|^2\ll_* C_0^2 N A^{-.0084}.
\]
Then (3) and Cauchy bound the high part absolutely. Relative to the original W target \(C_0 N R B V^2\), this is
\[
           O_*\!\left(A^{-.0042} H \sqrt{R/(B S)}\right).
\]
The original worst closed-frame exponent is \(+.0038925\), so the high part is strictly small: worst \(-.0003075\) before the fixed small losses. The now sufficient unresolved term is the **same signed pairing**
\[
             B\sum_{c,t: |E_c(t)|\le \sqrt N\,A^{.0042}}
                             E_c(t)\mathcal B_c(t),
\]
with true original samples and the full right coefficient centers. This reduction makes no claim about flat small-sized coefficients cancelling across distinct c or distinct right levels. No old peak or marked-shift masks were carried through this different ordering.


[Exact paired and nonpaired left fourth moment and correlated endpoints](check_first_box_native_j_true_left_fourth.py).
