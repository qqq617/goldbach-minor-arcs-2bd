# #478 clean natural same-cusp geometry: true joint \(u\)-conductor at most \(A^{.187}\)

Work on the actual natural dual same-cusp chart of the [clean holomorphic transport](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-high-x.md), after its full original spectral/axis restoration, for \(X\le A^{.004000}\). The same original physical and clean arithmetic tags, genuine signed modes, natural positive dyads \(N=V^\vee\asymp L/G\), \(T\asymp S^3\), and four distinct true primes are retained. Set \(D=rt_1,\ P=st_2,\ L=DP,\ B=t_1t_2,\ C=rs\), \(U=J_0/G,\ J_0^2\asymp AG/S\). This estimate is on the **new same-cusp geometric** branch \((u,L)=1,\ (\Theta,L)=1\). In particular it does not follow from or duplicate the separate [true-prime Fourier axes](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-local-frequency-axes.md). No assumption on \((A,u)\) is made.

The actual additional selector is
\[
                v=\frac{u}{(u,n',A\Theta)}\le V_0=A^{.187000}.
\]
This is the joint conductor in the original Kloosterman arguments at the **\(u\)-part** of modulus \(Lu\), not an individual argument gcd, not the reduced conductor at a true prime of \(L\), and not a cutoff on an earlier spectral expansion. It is proved uniformly here across transition and the ordinary shallow small-\(X\) range, including the literal \(x/2\) leading term when that term is used. The near-primitive large \(v\) remains genuinely open.

## 1. Exact normalizer and \(u\)-arithmetic

Before any four-coordinate or two-coordinate Poisson, the actual same-cusp term has two short-Fourier coefficients
\[
 \alpha_{n'}=\frac1G\sum_{k\ne0} w(k/G)e_P(\sigma_0 k\bar D n'),
 \qquad \beta_\Theta,\quad \Theta=B h+C\ell,
\]
with respective compact positive dyads \(N,T\) and actual short \(h\) readback. A compact arch mode can remain inside the original real \(n',\Theta\) integral; its sup norm is subpower. The k-separated mode \(w\) is the literal common smooth signed mode of the same-cusp transport, not a new smoothing of a hard k subset. The actual \(\Theta\) support has \(O_*(S^2)\) values and uniformly bounded normalized coefficients: for fixed true tuple, \(\Theta\) determines the unique h in its band by the residue modulo \(C\), then \(\ell\). Previous unit restorations, Fourier signs, weight \(\kappa\) and the actual first Voronoi Arch test stay as in the full comparison. Reflecting a simultaneous negative arm or conjugating a column makes no difference to the estimate.

At \(u\asymp U/X\), the geometric factor to be bounded is
\[
 \frac{1}{U}\frac{S_{Lu}(n',A\Theta)}{Lu}
 J_{\kappa-1}\!\left(4\pi\sqrt{A n'\Theta}/(Lu)\right),
 \tag{1}
\]
inside the original normalized four-prime average. The prefactor \(1/U=G/J_0\) already includes the genuine first holomorphic Voronoi factor \(G/S\); there is no additional \(1/u\) outside the normalized Kloosterman and no new Poisson amplitude. Since the argument is \(\asymp_*X\), the literal Bessel is \(O_*(\min(1,X))\), uniformly for the actual integer weights \(\kappa\ge2\) (integral representation for the bound 1, power series at zero for \(O(X)\)). The literal \(x/2\) on the actual small-argument comparison is also \(O_*(X)\). Thus no \(X\)-gain from an auxiliary Bessel normalization is introduced.

On the specified \((u,L)=1\), \((A\Theta,L)=1\), put \(d=(u,n',A\Theta)\) and \(v=u/d\). Weil or unitary CRT of the \(L,u\) factors gives
\[
 \frac{|S_{Lu}(n',A\Theta)|}{Lu}
       \ll_* (L v)^{-1/2}\asymp_* S^{-2} v^{-1/2}.
 \tag{2}
\]
This holds at all prime powers of \(u\), including when a prime of \(A\) divides \(u\). Now write \(a=(d,A)\), \(w_0=d/a\). On each actual term \(a\mid A\) and \(w_0\mid \Theta\), the latter directly by comparing prime valuations in \(d\mid A\Theta\), with no requirement \((a,w_0)=1\). If \(v\) and the true nonzero \(\Theta\) are chosen first, \(a\mid A,w_0\mid\Theta\) give divisor-many possibilities for \((a,w_0)\), and recover \(d=a w_0,\ u=v d\) uniquely. This is only an upper candidate set; retain the original dyad and unit gates and the exact gcd when needed. In particular original rows inject into these labels: neither a factor of \(A\) nor a prime power is cancelled from a true modulus without its recorded label. There is no divisor count if \(\Theta=0\), which is absent on the positive real dyad.

## 2. Actual smooth \(\alpha\) on the \(d\)-progression

Here \(d\mid u\) implies \((d,P)=1\). Complete P-period \(L^1\), in the actual linear k phase, has the bound
\[
 \sum_{\nu\bmod P}|\alpha_\nu|
 \ll_* P/G .
 \tag{3}
\]
Indeed first include the smooth \(k=0\) atom and subtract \(w(0)/G\). Poisson in the signed k gives the exact sum of \(\widehat w(-\sigma_0 G z/P)\) over \(z\equiv \bar D\nu\bmod P\). Summing the absolute value over \(\nu\) is bounded by the full \(\sum_{z\in\mathbb Z}|\widehat w(-\sigma_0 G z/P)|\ll_*P/G\); the removed atom has the same \(P|w(0)|/G\) cost. The original k-unit gate is automatic on the true retained signed nonzero cap, and the original Schwartz tail past that cap is arbitrarily small; equivalently undo only that already negligible tail before the Poisson formula (3). No arbitrary mask in k is smoothed. Derivative-mode constants are the already summable original ones.

Since \(n'=d m\) on passing rows and \(d\) is a P-unit, (3) on consecutive turns of \(m\) gives the true absolute bound
\[
         \sum_{\substack{n'\asymp N\\ d\mid n'}}|\alpha_{n'}|
           \ll_* \frac{N}{G d}+\frac{P}{G}.
 \tag{4}
\]
The incomplete final period is explicitly the second term, also covering very short or empty \(m\) intervals. Weighted arch sup norms and signed modes do not alter (4).

## 3. Summing the joint conductor

Use (2) and choose \(v,\Theta,a,w_0\) in the order just proved. There are \(O_*(S^2)\) true \(\Theta\), divisor-many \(a,w_0\) per choice, and no extra free u-sum. For a reconstructed actual \(u\asymp U/X\), \(1/d\asymp_* X v/U\), so (1), (2), and (4) give
\[
 \begin{aligned}
 &\ll_* \frac{\min(1,X)}{U}\,S^{-2}S^2
 \sum_{1\le v\le V_0} v^{-1/2}
       \left(\frac{N Xv}{G U}+\frac PG\right)\\
 &\ll_* \min(1,X)\left[
          \frac{S^5}{A G}\,X V_0^{3/2}
           +\frac{S^2}{J_0}\,V_0^{1/2}
                 \right] .
 \tag{5}
 \end{aligned}
\]
In the second line use \(N\asymp L/G,\ U^2\asymp A/(SG),\ P\asymp S^2,\ G U=J_0\). The second term of (5) pays the final incomplete P period rather than assuming every progression has length at least P. The whole proof is uniform in the actual four-prime tuple before averaging, and taking this absolute value only on the selected original geometric summands does not transport any older spectral/projective mask.

At the exact clean corners \(10^6(\log_A S,\log_A G)\in[147645,147655]\times[27200,28250]\), \(V_0=A^{.187000}\), \(X\le A^{.004000}\), the two worst relative exponents are \(-.004425\) and \(-.0509625\). The first uses one factor \(X\) on \(X\ge1\) and \(X^2\) on \(X\le1\); the second is maximized with \(\min(1,X)=1\). Thus the two native budgets (half-relative plus .001492 exactly once) are \(-2882/(4\cdot10^6)\) and \(-95957/(4\cdot10^6)\). Both are strict below the chosen subpower allowances.

The selector is arithmetically possible even without an \(L\)-prime mark: take true h and \(\ell\) equal to an \(L\)-unit \(g\asymp S\) small enough for the h cap, so \(\Theta=g(B+C)\) is a true \(L\)-unit; take \(d_0=B+C\), \(u=d_0 v_0\asymp U\) with \(v_0\asymp U/S^2\) and \((u,L)=1\), and take a true \(n'\) multiple of \(d_0\). Then the common-gcd conductor is at most \(v_0\ll_* A^{.118}\). This illustrates real dyadic and unit compatibility of the selector, not a lower bound for any particular arch weight or for its mass.

This pays only the true \(u\)-conductor corner in the clean, natural-dual **already transported** same-cusp holomorphic geometry. General actual \(v>A^{.187000}\), especially \((u,n',A\Theta)=1\) at ordinary transition, is not estimated.

[Exact gcd-reconstruction, period and corner checker](check_478_uncut_common_two_address_whole_e_same_cusp_u_joint_conductor.py).
