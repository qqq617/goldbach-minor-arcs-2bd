# #478 clean unraised holomorphic ν-only return: projective degrees at most three

Only the full unmasked regenerated moderate dyad of the [one-sided return](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97) is considered. Thus \(e=d_1=w=1\), original \(0\le-\log_A B\le .003500\), \(A^{-.000500}V\le N_1\le A^{.000225}V\), \(W/(S^6/N_1)\in[A^{-.000250},A^{.000250}]\) and \(C\asymp\sqrt{AMW}/S^4\), with the same positive smooth \(D,n'\) dyads, original signed k test and same-test holomorphic old/axis restorations. No small-coordinate or large-coordinate-gcd selector is inserted in this signed proof. We prove that degrees \(0,1,2,3\) of the projective-centered expansion of its true four flags are strict. The fourth degree remains unestimated. No purity of the geometric cutoff is asserted; the convolution estimate below uses the general \(7/64\) Hecke bound, not Deligne.

## 1. Full-four unit implications and the artificial gcd extension

Use \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT\). The corrected separate roots from the preceding note are \(x=m_0+\epsilon k L,\ y=x-\epsilon k L\), \(E=(xn_0-A)/L,\ F=E-\epsilon k n_0\). For the true signed h-Fourier lift \(u\) the four literal congruences are
\[
 t_1\mid E,\quad t_2\mid F,\quad r\mid E-u x,\quad p\mid F-u y .
\]
On their **full product** the local root units are implications: \(t_1\mid E\Rightarrow xn_0\equiv A\pmod{t_1}\); \(r\mid E-u x\Rightarrow x(n_0-u L)\equiv A\pmod r\). The two y analogues prove units at \(t_2,p\); all four true primes are prime to \(A\). Hence the remainder of the original Kloosterman root unit condition is exactly \((x,L)=1\), equivalent to \((y,L)=1\). The prime-specific implications may be removed **before** expanding the full graph. They are not reimposed on any passive arm. In particular an artificial graph really includes coordinate zeros and nonunits at omitted flags.

All integer matrices \(M_0=\left(\begin{smallmatrix}x&L\\E&n_0\end{smallmatrix}\right)\) have determinant \(A\). Introduce the exact Möbius sum over \(d\mid(x,L)\), then retain \(d\le A^{.004000}\). Its large-divisor error requires a fresh bound on the artificial unit-extended graph with **all four true flags intact**. Write \(g=(x,L)\mid A\) even on that graph. The two coordinate counts have respective factors \(O_*(X_0 A^{.001150}/g)\) and \(O(C/g)\) for \(X_0=GC\), with no spurious endpoint if either positive-multiple list is empty. At fixed \(x,L,k\), the exact \(n_0\) progression is now
\[
 n_0\equiv (A/g)\,\overline{x/g}\pmod{L/g}.
\]
Its count is \(O_*(S g A^{.000700})\) from the actual \(n_0\) cap, including the endpoint. The true h mass times effective u count is \(O_*(S^2 A^{.000100})\) as in the preceding note. All four carriers stay nonzero, independent of \((x,L)\): a zero \(E\) or \(F\) would force the other carrier to be \(\pm k n_0\) with \(n_0\mid A\), violating the opposite true t flag. A zero \(E-u x\) or \(F-u y\) would force the other to be \(\pm k(n_0-uL)\) with \(n_0-uL\mid A\), violating the opposite true r/p flag. This uses the actual \(A\)- and k-units at all four true primes. Recover those primes as divisors after fixing \(x,L,n_0,k,u\). Thus the true \(g\) cost is \(1/g\) after the shorter \(L/g\) AP reimburses one factor g; multiply by at most \(\tau(g)\) for selected Möbius divisors, sum over \(g\mid A\). The literal physical conversion, including actual W, is at most \(A^{.000675}\) against the \(X_0 C S^3\) raw comparator, and the arch cost is \(A^{.001000}\); the worst exponent is
\[
 -.004000+.001150+.000700+.000100+.000675+.001000=-.000375 .
\]
Here the \((m_0,n_0)\) Fourier apertures are used only to majorize this absolute error. The signed Hecke step uses the full real Fourier kernels, not these coordinate cutoffs. Their Schwartz tails justify absolute convergence and the same error on the large g part after fixed-order integrations by parts.

## 2. Exact Hecke correspondence and common real kernel

For each retained \(d\mid A\), divide the top row of \(M_0\) by \(d\) to obtain \(M_d\) of determinant \(A/d\). This is an integral bijection on the exact \(d\mid x,L\) arm; its inverse only multiplies that row by \(d\). Put \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) and \(B_d=J M_d J\). Then
\[
 B=J M_0 J=\begin{pmatrix}-n_0&E\\L&-x\end{pmatrix}
 =\operatorname{diag}(1,d)B_d.
\]
Every true prime is a unit at \(d\). In the new chart each condition is exactly projective transport \(B_d v_\ell\mapsto u_\ell\); the column vectors are
\[
\begin{array}{c|cc}
 &v_\ell&u_\ell\\ \hline
r&e_2&(-du,1)\\
p&(\epsilon k,1)&(-du,1)\\
t_1&e_2&e_2\\
t_2&(\epsilon k,1)&e_2 .
\end{array}
\]
No prime is required to satisfy its arrow in an omitted slot. For a set \(I\) of retained flags, put \(q_I=\prod_{\ell\in I}\ell\) and choose integral determinant-one CRT lifts \(a_{\rm in},a_{\rm out}\) carrying \(e_1\) to the indicated lines at the primes of \(I\). Then \(a_{\rm out}^{-1}B_d a_{\rm in}\) ranges over precisely the integral determinant \(A/d\) matrices with bottom-left divisible by \(q_I\). The complete good Hecke correspondence, not just its primitive double coset, is obtained: a left coset has its first-column gcd \(b\mid A/d\), a unit at \(q_I\); the divided first column can be completed to an element of \(\Gamma_0(q_I)\), giving upper Hermite representatives
\(\left(\begin{smallmatrix} b&j\\0&(A/d)/b\end{smallmatrix}\right)\) for \(j\bmod (A/d)/b\). Thus the normalized convolution kernel is
\[
 (A/d)^{-1/2}\sum_{\det B_1=A/d,\ q_I\mid (B_1)_{21}}
 {\cal F}(\xi^{-1}B_1\eta/\sqrt{A/d}).
\]
One obtains this by expanding the right convolution kernel on the unnormalized Haar quotient and the complete left cosets (equivalently use the adjugate for the inverse indexing). Hecke commutes with right convolutions and their invariant derivatives; on the mean-zero spectrum the usual \(\|T_{A/d}\|\ll_* (A/d)^{7/64}\) includes all old spaces and the continuous spectrum. No common space across different tuples or levels is identified.

Write \(a(s)=\operatorname{diag}(s,s^{-1})\), \(n(z)=\left(\begin{smallmatrix}1&z\\0&1\end{smallmatrix}\right)\) and choose the actual points
\[
 g_L=a(\sqrt{dN/M}),\qquad g_R=n(\epsilon k)a(\sqrt{N/W}),\qquad
 \xi=a_{\rm out}^{-1}g_L,\quad \eta=a_{\rm in}^{-1}g_R .
\]
For \(g_L^{-1} B_d g_R/\sqrt{A/d}\) the lower-left coordinate is \(c'=NL/\sqrt{AMW}>0\), its upper-left divided by lower-left is \(-n_0 M/(NL)\), and lower-right divided by lower-left is \(-m_0 W/(NL)\). In particular the exact real \(k\) translation consumes \(m_0=x-\epsilon kL\) without an extra costly oscillatory derivative. The regeneration factor \(WM/(NL)\) is \(\sqrt{MW/A}/|c'|\). Therefore \({\cal F}\) is the compact \(c'\) dyad times \(1/|c'|\) and the ordinary two-variable Fourier integral of the actual joint \(D/M,n'/W\) test with the regenerated \(J_{\kappa-1}(4\pi\sqrt{(D/M)(n'/W)}/|c'|)\), leaving only the factor \(\sqrt{MW/A}\) outside. It can depend on the fixed tuple, k, weight and original modes; **it is independent of \(u\)**. There is no \(x,y,n_0\) mask inside it. The factor from h is the actual \(H\,\beta_u\), where \(\sum|\beta_u|\ll_*U\), \(\sum|\beta_u|^2\ll_*U\), \(U=S^2/H\). It is external to \({\cal F}\). Its integrations may use \(|u|\ll_*U A^{.000100}\) with negligible independent Schwartz tails, also on each artificial graph: even the unflagged count has only polynomial many labels on polynomial boxes, and the real Fourier kernels bound the rest arbitrarily strongly.

On this fixed compact \(c'>0\) range the Haar density in Bruhat coordinates is a constant times \(|c'|\,dc'\,dx'\,dz'\). The \(x',z'\) integral of \({\cal F}\) vanishes at each \(c'\) by Fourier inversion: the original two actual index dyads are strictly positive and compact. Thus the Haar constant is killed on each level, before any identity of degree terms. For up to four left/right invariant derivatives the local coordinate coefficients have polynomial degree at most eight in \(x',z'\) after composition (each invariant field has degree at most two; its \(c'\) coefficients and any of their fixed derivatives are bounded on the compact dyad). Twelve integrations by parts in each Fourier variable give integrability against these polynomials, using at most \(4+24=28\) normalized derivatives of the actual arch. The preceding note's \(A^{.000500}\) per derivative gives \(O_*(A^{.014000})\) for each such derivative's \(L^1\) norm. The same actual \(\kappa-1\) harmonic sum and remaining scalar arch allowance cost \(A^{.001000}\), as there; there is no second real-mode separation or new Bessel argument enlargement here. In particular the compact \(c'\) mask is kept, and this argument does not treat \({\cal F}\) as an exact discrete-series projection.

## 3. Local Sobolev packets and the actual u overlap

Use a fixed small compact neighborhood of identity in \(\mathrm{SL}_2(\mathbb R)\). Evaluation at either point can be represented by a finite sum of local derivatives (order at most two) of compact \(L^2\) templates, by \(H^2_{\rm loc}\hookrightarrow C^0\) in real dimension three. Translate and periodize those same templates with unnormalized Haar. The squared norm is at most the local overlap number times the squared template norm: expand pointwise by Cauchy and integrate over a fundamental domain. Move derivatives onto the common convolution kernel, using the four total \(L^1\) derivative bounds. This gives a point-kernel bound by the product of the two actual packet norms times \(A^{.014000}(A/d)^{7/64}\).

For the left self-overlap, conjugation by \(a(\sqrt{dN/M})\) forces the **lower-left** entry of the integral overlap matrix to be 0, so (up to central sign) it is \(n(b)\), \(|b|\ll_*dN/M\). Fixing any output line (all have second coordinate a unit) forces \(b=0\bmod\ell\) for each active \(\ell\). Thus the left count is \(O_*(1+dN/(M q_I))\). For the right self-overlap, use the actual \(g_R\): conjugating first by the integer \(n(-\epsilon k)\) retains integrality, and the same argument gives upper-unipotent bound \(O(N/W)\) and residue \(0\pmod{q_I}\), since the input lines after this conjugation are either \((-\epsilon k,1)\) or \(e_2\). Right count \(O_*(1+N/(W q_I))\) is uniform in k. Here k remains fixed before summing. No orthogonality of different fixed-k spectral spaces is assumed.

For \(i=|I|=3\) sum the left templates over actual u before their common norm. If two packets overlap then
\[
 b\equiv d(u_2-u_1)\pmod\ell\quad(\ell\in I\cap\{r,p\}),\qquad
 b\equiv0\pmod\ell\quad(\ell\in I\cap\{t_1,t_2\}),
 \qquad |b|\ll_*dN/M .
\]
If both moving lines are used, \(rp\gg dN/M+d\,U A^{.000100}\) forces \(b=d(u_2-u_1)\) as an integer. The static neutral prime then forces \(u_2\equiv u_1\) modulo that prime (d is a unit). If only one moving line is used, both static primes are present; \(t_1t_2\) divides b and is larger than its cap, so b is 0, and the active moving prime forces the same congruence on u. Consequently the union of left packets has pointwise overlap \(O_*(1+ U A^{.000100}/S)\), including the bounded self-overlap when \(i=3\). This yields the combined norm
\[
 O_*\!\left(\sqrt{U(1+ U A^{.000100}/S)}\right)
 \ \ll_* U S^{-1/2} A^{.000050},
\]
because \(U=S^2/H\gg_*S\). The argument uses \(d\le A^{.004000}\), \(N/M\ll_* S A^{.000025}\), \(H\gg_* A^{.140800}\) and the same chart fields, so \(d\,U A^{.000100}\ll_* S^2 A^{-.13}\), with wide room. It is not an assertion of disjointness when \(U>S\); the overlap factor is kept. For degrees at most two the ordinary absolute \(\sum_u|\beta_u|\ll_* U\) suffices.

## 4. Strict normalized degrees at most three

Subtract the precise projective constants \(1/(\ell+1)\), not an affine \(1/\ell\) or a multiplicative unit mean. In any chosen ANOVA degree \(j\le3\), expand its \(j\) centered flags as signed sums over actual flags \(I\subseteq J\); the passive coefficients in that summand have size \(O_*(S^{-(4-i)})\), with the exact Haar weight \(1/(\ell+1)\) at every omitted local arrow. In particular \(q_I=1\) is the full modular quotient with its own unnormalized Haar measure. At a true prime the measure giving \(1/(\ell+1)\) is the uniform projective-line measure (the determinant-unit local transport acts transitively on its \(\ell+1\) lines). With unnormalized Haar on each actual \(q_I\) quotient there is no further level index multiplying this passive scalar. These are algebraic expansion terms of the full four-product on the extended \(d\) graph; no arithmetic unit is restored on a passive prime.

The absolute conversion in the preceding note was \(S/(J_B S^4 G)\) before the new transform. Here the spectral switch contributes \(N_1/(R'\sqrt{P'})\), the h comb contributes \(H/Q\), and the real Petersson/Poisson kernel contributes \(\sqrt{MW/A}\). Expand the true Hecke normalization with \(\sqrt{A/d}\), take the sum over \(d\mid A\) at divisor cost, and the actual k count \(O_*(G)\) only once. With \(HU\asymp Q\), after the four original prime sums and passive weights the basic ratio is
\[
 O_*\!\left(B\, A^{-1/2+7/64}S^{i}
  \sqrt{\frac{N_1}{V}\,\frac{W N_1}{S^6}}\right).
\]
Indeed the remaining ratio before the Hecke exponent and passive weights is \(S N_1\sqrt{MW}/(S^3J_B)\), which uses \(J_B=\sqrt{AMV}/(S^3B)\) and gives exactly the displayed factor before \(S^{i-4}\). The actual \(N_1,W\) slack in this expression is at most .0002375. On i=3 add the u gain \(S^{-1/2}\) and the .000050 packet loss instead of multiplying self-overlap factors. For i≤2 include their ordinary self-overlap square roots; for i=2 they are bounded, for i=1 only the left can cost \(.004025/2\), and for i=0 a safe loss is \((\sigma+g+.004500)/2\). A common fixed .015400 covers .014000, .001000, .0002375 and .000050. The worst exponent at i=3 is
\[
 -.5 + 7/64 + 2.5(.147655)+.015400=-.0060875.
\]
All i≤2 are strictly smaller, as checked in the accompanying exact ledger. The independent large-gcd error retains its \(-.000375\) margin; use aggregate freely small losses less than .000100 there. These bounds sum the old scope and the actual new projective low-degree terms only.

The full degree-four centered Hecke kernel remains open. Neither the genuine previous small-coordinate/gcd sectors nor any earlier mixed-cusp cutoffs have been moved through the ANOVA, and no statement is claimed for Maaß or any projected \(\kappa\)-only norm.

[Exact line, determinant compression, overlap and corner checker](check_478_relative_nu_only_projective_degrees.js).