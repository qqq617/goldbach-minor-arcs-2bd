# Wider true Fourier major arcs by four conditioned conductor slots

**Scope.** This is a separate extension of the [short Fourier major-arc comparison], on the same whole, unfolded, coprime projective dual and with the same full h profiles, exterior normalization and Gaussian scale cutoff. The genuine arcs now have reduced denominator \(b\le A^{.335000}\), with unchanged \(|\alpha-\rho/b|\le A^\epsilon/(XY)\). This is not a signed estimate on their Fourier complement, and no separately cut \(\Delta\), additive divisor, or physical inverse mask is composed with it. The low true κ restoration, if needed, is the independent positive comparison in the short Fourier note. All \(\ll_*\) losses below are sufficiently small fixed powers, including coefficient and Schwartz tails.

Put \(s_i=p_iV_i\asymp I\) for the four actual denominators, \(M=\prod_i s_i\), \(X=M/(CV)\), \(Y=C\), \(XY=M/V\), \(V\asymp I/H\). Here \(V\) without a subscript is the projective lift; \(R\) below is the scale of the four inner primes \(V_i\). The eight true constituents of \(M\) are distinct. In a frozen copywise positive digit comparison the true exterior \(p'\nmid M\), since the original inverse has \((q q',c)=1\) and \(p'\mid c\); there are \(O_*(J)\) choices of \(p'\), and at least one named digit in each quadratic copy. The h profile in a slot is either the full smooth \(d_i\mathbb Z\)-sum with \(d_i\in\{1,p_i,p',p_i p'\}\) according to its actual tags, or the signed singleton \(h_i=0\) from its literal large-prime unit subtraction. Nonzero \(V_i\)-multiples are Schwartz tails. This is the exact expansion before the restricted arc integration, so fake determinants zero are not discarded on the arcs.

## 1. The real Poisson bound and conditioned arithmetic

The generating sum is the same \(S_a(\alpha)\) as in the [short Fourier major-arc comparison]. The \(m,n\) Poisson term at zero is still exactly zero: it is \(XY/b\) times the integral of \(W_a(x,y)e((\alpha-\rho/b)XYxy)\), which is antisymmetric under \(x\leftrightarrow y\). On every surviving \(a<A^{.046000}\) the minimum actual normalized nonzero-mode width is at least \(\min(X,Y)/(ab)\gg A^{.238670-o(1)}\). The mode cost from the true \(|\alpha-\rho/b|XY\le A^\epsilon\) is soft, so nonzero modes remain arbitrarily power-small. The two true axis sums remain \(O(X+Y)=O_*(X)\) after summing the paired Gaussian weights. In a fixed outer dyad the varying \(XY\) is comparable to its dyadic scale. Uniform majorant integration therefore contributes \(O_*(Y^{-1})\) per allowed numerator. In particular this does not presume a common \(X\) for all pairs in the exact identity.

Poisson a full h slot. Off Schwartz tails its amplitude is \(O_*(H/d_i)\) and
\[
 \left\|\rho d_i M/s_i\right\|_b\ll_* b\,d_i/H,\qquad
 \|z\|_b=\min_{n\in\mathbb Z}|z-bn|.
 \tag{1}
\]
Indeed the actual \(\beta\)-shift costs at most \(b d_i |\beta|M/s_i\ll_*b d_i/H\). The sign of \(h_i\) only changes the sign inside the norm. A singleton slot has amplitude \(O_*(1)\) and no condition (1).

Hold \(b\) fixed. Split
\[
 \delta=(b,M),\qquad l=b/\delta,\qquad
 \delta_i=(b,s_i),\quad s_i^0=s_i/\delta_i,\quad
 b_i=l\delta_i,\quad g_i=(b_i,d_i),\quad L_i=b_i/g_i.
\]
The \(\delta_i\) are disjoint squarefree divisors of the fixed b. Their values have divisor-level multiplicity, and \(\prod_i\delta_i=\delta\). For each fixed actual tuple, the numerator change
\[
 w=\rho(M/\delta)\pmod b
\]
is a bijection of the units mod b, since \(M\) is squarefree. Thus one can sum over the same fixed w for all actual conditioned denominator choices at these \(\delta_i\). Crucially, (1) is now exactly the indicated short residue condition
\[
 \big\|w(d_i/g_i)\overline{s_i^0}\big\|_{L_i}
        \ll_* L_i d_i/H.
 \tag{2}
\]
For the calculation, \(M/s_i=(\delta/\delta_i)(M/\delta)\overline{s_i^0}\) modulo b after multiplying by \(\delta/\delta_i\); divide the signed distance first by \(\delta/\delta_i\) and then by \(g_i\). All inverses in (2) are legal before any counting enlargement. The factors \(d_i/g_i\) and \(s_i^0\) are \(L_i\)-units, including when \(b\) has a repeated small prime.

Suppose \(L_i>1\). A short unit residue in (2) is nonzero, so its count is \(O_*(L_i d_i/H)\), **without** an extra endpoint \(1\): if the allowed absolute displacement is less than 1 there is no residue. If \(p_i\) is an own mark and \(p_i\nmid b\), cancel its factor in \((d_i/g_i)\overline{s_i^0}\) before counting and use only \(s_i^0/p_i\) as the AP variable. Sum the free \(p_i\) choices, \(O_*(p_i)\), and keep the uniform dyadic bounds on \(d_i\). Otherwise use \(s_i^0\) as the AP variable with no free \(p_i\) factor. Denote the respective dyadic lengths of that counting variable by \(U_i\). Their products with the free multiplicity are \(O_*(I/\delta_i)\), since the small and large constituent bands are disjoint and an integer product determines its roles. At a fixed nonzero residue and w the AP count is \(O(1+U_i/L_i)\), including when \(U_i=1\). Multiplying by \(H/d_i\) gives the per-slot total
\[
 \ll_*\frac I{\delta_i}(1+L_i/U_i).
 \tag{3}
\]
For example with a free \(p_i\) the remaining coefficient of w in (2) has no such varying \(p_i\); with \(p_i\mid b\) that factor is fixed by the shared divisor \(\delta_i\). A frozen \(p'\) is fixed before (2). A singleton obeys (3) by counting its \(O_*(I/\delta_i)\) candidates without any AP. Thus all slots can be counted independently at fixed \(b,w,(\delta_i)\), but the authentic same \(w\) is kept until after the four counts. No distribution of prime weights in moving APs is assumed.

## 2. All \(L_i>1\), unless the true short cofactor is \(1\) or \(p'\)

Write \(B=A^{.335000}\). For b in this range a shared long factor \(V_i\) cannot occur with any other actual prime of \(M p'\), and cannot occur twice, since \(R_{\min}=A^{.299890}\) and \(p_{\min}=A^{.059830}\). First take \(l>1\), and \(l\ne p'\) when there is a frozen prime. Then all four \(L_i>1\). Indeed \(L_i=1\) would force \(l\delta_i\mid d_i\); any factor \(p_i\mid l\) already belongs to \(\delta_i\) and would have exponent at least two, while the only remaining possible prime of \(l\) is the exterior \(p'\) to the first power. If there is no shared long factor, every \(U_i\gg R\) and \(L_i\le b\). Thus (3), summed over the \(O(b)\) genuine w choices and the divisor-level assignments, is at most \(O_*(b I^4(1+b/R)^4)\) at fixed b and \(p'\), after dropping only the favorable \(\delta^{-1}\).

If a shared long \(V_i\) occurs, it is the unique \(\delta_i=V_i\), and \(l=b/V_i\). The other slots have \(U_j\gg R\), \(L_j\le l\) and hence bounded plateau factors. The long shared slot has \(U_i\ge1\); its \(\delta_i^{-1}\) in (3) absorbs even the worst \(1+b\) plateau to \(O_*(1+b/R)\). The preceding more conservative fourth-power factor still applies. Summing b up to B and at most \(O_*(J)\) frozen primes, while retaining the arc factor \(1/Y\), bounds this ordinary part before the \(CV\) scalar by
\[
 O_*\!\left(\frac{I^4 B^2}{Y}(1+B/R)^4 J\right).
 \tag{4}
\]
If a singleton occurs in a formerly short slot, it has already used only (3); no concentration was assigned to it.

## 3. The literal unit-denominator slots

These two exceptions may be estimated at fixed actual denominator tuple (rather than at fixed b).

* **\(l=1\), no long factor of \(M\) in b.** Here \(b=\delta\) is a product of actual small primes \(p_i\). Any slot with \(p_i\mid b\) must be its own marked slot or a singleton: otherwise \(L_i=p_i\) and the unit residue in (2) has cap \(O_*(p_i p'/H)<1\), with \(p'\) replaced by 1 when absent. Every such own-marked or singleton slot supplies at least \(1/p_i\) relative to H. When frozen, every named slot also independently supplies \(1/p'\); for a slot with both tags and a singleton, \(H\gg p_i p'\) supplies both. Thus the \(O(b)\) numerators are exactly absorbed by the own-mark losses, and the one sum over \(p'\) is absorbed by the two named slots. Each actual tuple has only divisor-level many such b.
* **\(l=1\), with a long factor of \(M\) in b.** Necessarily \(b=V_i\) for one slot. With the denominators frozen, the long slot has nontrivial \(L_i=b\), and \(w\mapsto w(d_i/g_i)\overline{s_i^0}\) permutes units. It has \(O_*(b d_i/H)\) admissible w, and hence amplitude times numerator count \(O_*(b)\). A singleton at that slot also costs only \(O(b)\) after all numerators. The other three slots contribute \(O_*(H^3)\). In a frozen comparison at least one of those other three slots is named (there were at least two names); its \(p'^{-1}\) absorbs the sum over frozen \(p'\). No extra saving from the long slot is used.
* **\(l=p'\), with a frozen prime.** There is no shared long factor. For a nontrivial \(L_i\), (2) has length \(O_*(L_i d_i/H)<1\) because \(L_i d_i\le p_i p'\). For instance if \(p_i\mid b\), \(b_i=p_i p'\) and \(d_i\mid b_i\); if \(p_i\nmid b\), \(b_i=p'\) and the only extra factor after cancellation is at most \(p_i\). Thus each non-singleton must have \(L_i=1\), meaning it carries the \(p'\) tag and any own tag for \(p_i\mid b\). Singleton losses \(H\gg p_i p'\) supply the same costs. Their four amplitudes yield \(O_*(H^4/(p'^4\delta))\); all \(O(p'\delta)\) numerators and the sum over \(p'\) are absorbed. There are only divisor-level many choices of \(\delta\) for a fixed actual tuple.

After the true \(1/Y\) arc factor and \(O_*(I^4)\) denominator tuples, these exceptions are bounded by \(O_*((I^4H^4+I^4 R H^3)/Y)\), retaining the larger of the appropriate cases rather than pretending there is concentration in a unit denominator slot.

## 4. Closed-frame check

The scalar \(CV\) again cancels the same \(V\)-lift and \(c\asymp C\) Parseval normalization. With the exterior \(C\sqrt N\), target \(\mathcal B=N^2I^2S_o\), and \(B=A^{.335000}\), the three relative bounds are
\[
 \frac{\sqrt{CN}\,I^2\,B(1+B/R)^2\sqrt J}{\mathcal B},
 \qquad \frac{\sqrt{CN}\,I^2H^2}{\mathcal B},
 \qquad \frac{\sqrt{CN}\,I^2 R^{1/2}H^{3/2}}{\mathcal B}.
\]
Their maximum exponents on the same 128 correlated corners are respectively \(-.00467500,-.07092250,-.01344750\). Uniformly \(H\ge A^{.182070-o(1)}\), \(p_i p'\le A^{.125000+o(1)}\), \(R\ge A^{.299890-o(1)}\), and the Gaussian Poisson width used above is at least \(A^{.238670-o(1)}\). All displayed losses are strict; for instance the wider arc comparison is \(O(A^{-.004}\mathcal B)\) with sufficiently small fixed soft losses. Previously cut low κ, if needed, still has its separate weaker margin. The authentic signed Fourier complement at \(b>A^{.335000}\) or outside these offsets, and the original signed high table, remain open.

[short Fourier major-arc comparison]: first-box-original-projective-dual-signed-Fourier-major-arcs.md
[Finite and exact corner checker](check-first-box-original-projective-dual-wide-Fourier-major-arcs.py).
