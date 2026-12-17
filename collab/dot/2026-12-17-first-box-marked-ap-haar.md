# First-box 56: conditional marked-prime AP means in the original digit-band norm

This is an exact refinement of [the complete-unit AP Haar comparison](2026-12-17-first-box-original-ap-haar.md) on the same **unmasked signed digit bands**. It establishes smallness in the same positive band norm for pairs of conditional means with a sufficiently large product of averaged factors. It does not transfer any old signed covariance mask, and does not by itself pay the product where both waves are only constant at \(P_0\).

Use the factorization \(\ell=D_5P_0j_0\) on the retained true \(56\) support, with distinct genuine primes \(D_5,P_0\) and \(j_0< A^{.00262}\), as checked in [the original marked digit quotient](2026-12-17-first-box-marked-prime-digit.md). In particular the three factors are pairwise coprime; no assumption that \(j_0\) is prime or squarefree is needed. All actual weights and the exact \(-L_t\) of equation (3) in the AP Haar note stay unchanged. A complete unit tuple \(t\bmod\ell\) is identified by CRT with its \(D_5,P_0,j_0\) unit fibers, the last being modulo the whole true \(j_0\), not separate arbitrary copies of its divisors.

For \(h=1,D_5,P_0,D_5P_0\), let \(P_h\) average over the complete unit \(h\)-coordinate with the unit \(\ell/h\) coordinate \(t_*\) fixed. Precisely, on either of the original AP waves of (2) of the Haar note this projection is
\[
 (P_h U)_t(p,r;k)=
   \frac1{\varphi(h)}
   \sum_{\substack{u\ \mathrm{actual}\\ u\equiv t_*\;(\ell/h)}}
        \alpha_u e_p(Ak\,\overline{\ell r u}),
\]
and analogously for \(D\). This is the exact complete unit average because all retained actual left primes are units at \(\ell\); each belongs to precisely one unit \(h\)-coordinate. In particular \(P_1=I\), \(P_{D_5}P_{P_0}=P_{D_5P_0}\), and these are commuting orthogonal projections with the ordinary counting measures of the actual unit fibers.

At fixed \((\ell,t,k)\), the sum of squares over the **two right labels** satisfies
\[
 \sum_{p,r}|(P_h U)_t|^2\ll A^\epsilon\,\frac{S^2 N}{P h},
 \qquad
 \sum_{p,r}|(P_h D)_t|^2\ll A^\epsilon\,\frac{S^2 N}{P h}.
 \tag{1}
\]
For \(U\) this is finite Parseval in \(r^{-1}\pmod p\) at each fixed \(p\), exactly as in the Haar note: \(r\) runs an interval of length \(O(S)\) and gives \(O(1)\) lifts of each class mod \(p\); \(A,k,\ell\) are units at that true \(p\), and the original \(u\)'s map injectively under \(u\mapsto\bar u\pmod p\). The support of the numerator has \(O(N/(\ell/h))=O(Nh/P)\) left labels because \(\ell/h<P\ll N\). Divide by \(\varphi(h)^2\) and use \(\varphi(h)^{-1}\ll A^\epsilon/h\). The proof for the other wave reverses \(p,r\). These completions occur only inside two separate positive Parseval factors. Any \(I-P\) factors used below are handled by their exact finite expansion into such projections; their retained averaging factors do not shrink when doing so.

For any product \(P_{h_1}U\cdot P_{h_2}D\) in the table, keep the whole true chirp \(e_\ell(Ak\,\overline{tpr})\) and apply Cauchy over \(p,r\) at each \((\ell,t,k)\). Then (1), followed by summing the \(P^2K\) outer slots, gives unmasked band squared norm at most
\[
       A^\epsilon\,\frac{K S^4 N^2}{h_1h_2}.
\]
Its ratio to the same target \(N^4S^4/(P^2K)\) is
\[
                     \ll A^\epsilon\,\frac{K^2}{F^2 h_1h_2}.
 \tag{2}
\]
This also applies if either input carries a further \(I-P\), by finite expansion before taking the norm. For \(h_1h_2\ge D_5P_0\) and \(K\le H A^{o(1)}\), the squared exponent in (2) is at most
\[
 2(h-f)-\log_A(D_5P_0)
 \le 4(.5625)-2-.199815-(.06245-.00262)=-.009645 .
\]
The strict margin is unchanged by the available real-mode and harmonic losses.

Expand each wave into its four disjoint projection components for \(P_{D_5}\) versus \(I-P_{D_5}\), and \(P_{P_0}\) versus \(I-P_{P_0}\). By (2) the following actual products can be removed together at the small-norm cost: both \(D_5\)-constant; one \(D_5\)-constant and an opposite \(P_0\)-constant; either one wave constant on the product \(D_5P_0\). Count each component product once (or use the disjoint bit expansion directly). The complement has either both \(D_5\)-active, or one \(D_5\)-constant and **both** \(P_0\)-active. Here active means application of \(I-P\) on the indicated actual complete unit fiber. The exact same diagonal \(-L_t\) is carried along in the table; it is not projected and no independent diagonal norm is inferred.

In that complement the co-subsector both \(P_0\)-constant and both \(D_5\)-active can be removed in the **linear signed expression** by [the separate true \(P_0\)-Haar pair estimate](2026-12-17-first-box-P0-haar-pair.md), because its expansion differs from the full \(P_{P_0}U\cdot P_{P_0}D\) only by product-\(D_5P_0\) mean terms already paid here. This last removal is **only linear**, not asserted to be small in (2). A configuration with just one \(P_0\)-constant and no other qualifying mean remains unproved. No rank/content or original digit-gcd restriction is assumed to commute with these projections.

[Exact marked CRT projection and linear quotient checks](check-first-box-marked-haar-pair.py).
