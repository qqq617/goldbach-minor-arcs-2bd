# Small pairwise physical gcds in the wide \(k\)-inside comparison

This is a literal support cut in the **centered physical** \(\mathcal Q_K\) of 91e84842. It keeps the original first positive \(p\) enlargement, in particular \((p,A\ell u)=1\), and uses the two existing centers on the whole physical lines before selecting any predicate. It does not set a signed centered contribution equal to its positive hit contribution. We work on distinct \(d,d'\), nonzero \(h\), and optionally the already retained distinct right primes with wide \(h\); all bounds here remain valid with those additional restrictions by their absolute majorants. The remaining labels will have **small gcds**, not necessarily gcd 1.

Let \(L=\ell p,\ V=S/K\), and retain
\[
m'-m=Lh,\qquad um\equiv A\pmod L,\qquad
u-d=\ell g,\quad u-d'=\ell g'.
\]
Use the actual integer labels
\[
 a=(um-A)/L,\quad a'=a+uh,\qquad
 y=(dm-A)/\ell,\quad y'=(d'm'-A)/\ell.
\]
In particular \(\ell\mid dm-A\) and \(\ell\mid d'm'-A\) on the first progression since \(d,d'\equiv u\pmod\ell\). All four labels are nonzero, using \(u,d,d'\nmid A\). The slot identity is \(u y=dp a-Ag\) and \(u y'=d'p a'-Ag'\). Since all left primes are units at \(\ell\), one has \((d,y)=(d',y')=1\). Also \(a\equiv a'\equiv-A\overline L\pmod u\), so \(a,a'\) are units at \(u\).

For any fixed threshold \(G_*\ge1\), the union of events
\[
 \gcd(|X|,|Y|)\ge G_*,\qquad
 \{X,Y\}\subset\{a,a',y,y'\},\ X\ne Y\ {\rm as\ slots},
\]
has absolute cost, normalized to the target \(P^2F^3S^3\),
\[
                         O_\epsilon(A^\epsilon(1/V+1/G_*)).
\]
Thus \(G_*=A^\delta\) for any fixed \(\delta>0\) is a strict payment. In particular the nominal \(\delta=.005\) gives a fixed strict margin throughout the box. Every pair of the four slots can be retained with actual gcd less than that threshold in the remaining wide sign problem.

## 1. The pair \(y,y'\) and genuine composite \(p\)

Fix the labels \(\ell,u,d,d',p,h\) before varying \(m\) in the full first residue class. The exact determinant is
\[
           d'y-dy'=A(g'-g)-d d'p h .
\]
It is nonzero: reduction modulo \(d\) leaves \(A(g'-g)\ne0\), because distinct \(d,d'\) give \(0<|g'-g|\ll F<d\) and \(d\nmid A\). Thus the possible \(G=(y,y')\) are divisor-many divisors of this nonzero integer of polynomial size (on effective cap ranges). These includes all composite values of \(G\), with no assumed squarefreeness.

Both \(d\) and \(d'\) are units modulo \(G\). Along \(m=m_0+L j\) the integer \(y\) advances by \(d p j\). Consequently \(G\mid y\) either has no solution or restricts \(j\) to a single class modulo \(G/(p,G)\). With \(j\) of effective length \(V\), the count is \(O(1+V(p,G)/G_*)\), using the uniform smooth tail majorants for the real arches. The determinant also gives
\[
                 (p,G)\mid A(g'-g),\qquad (p,A)=1
       \quad\Longrightarrow\quad (p,G)\mid g'-g.
\]
This is integer divisibility for the actual **composite** dummy \(p\). It is not an independence assertion about two prime averages. Therefore at fixed \(\ell,u,d,d',h\) the positive \(p\)-count is bounded using
\[
 \sum_{p\asymp S}(p,g'-g)\ll_\epsilon S A^\epsilon ,
\]
by the divisor expansion of the gcd and \(0<|g'-g|\ll F\ll S\). This gives \(O_\epsilon(A^\epsilon S(1+V/G_*))\) possible \(p,j\) with the claimed predicate. Conditions on \(p\) can be dropped only in this nonnegative divisor majorant.

## 2. The other five pairs

For \((a,a')\) their gcd divides \(|h|\), since \(a'-a=u h\) and \(a\) is a unit modulo \(u\). Here \(h\ne0\). For each of the four pairs containing one of \(a,a'\) and one of \(y,y'\), the respective gcd divides the following fixed integer at fixed \(\ell,u,d,d',p,h\):
\[
\begin{array}{c|c}
(a,y)&-Ag\\
(a',y')&-Ag'\\
(a,y')&d'p u h-Ag'\\
(a',y)&-dp u h-Ag .
\end{array}
\]
The first two are nonzero because \(g,g'\ne0\). The last two are nonzero by reducing modulo the corresponding genuine prime \(d'\) or \(d\). Each has polynomial-size divisor support. Any such divisor \(G\) actually occurring in a pair is coprime to \(u\). Since each of \(a,a'\) advances by \(u j\), at most \(O(1+V/G_*)\) physical lifts meet that divisor. This case does not need the \(p\)-gcd average.

Each centered right sum, for fixed physical \(m,d\) or \(m',d'\), remains bounded absolutely by \(A^\epsilon\) times the same Schwartz envelope: use divisor-level support of the true nonzero \(y,y'\), respectively, and \(\sum_{r\asymp S}1/r\ll1\). Hence the estimates above are estimates on the **full centered expansion**, including both mixed terms and both constants, without changing any signs in the remaining terms. Sum \(O(P^2F^3)\) left tuples and \(O(A^\epsilon V)\) effective values of \(h\) and multiply \(K^2\). The loss factor relative to \(P^2F^3 S K^2 V^2=P^2F^3S^3\) is exactly the one stated. A disjoint partition proves the simultaneous union; tail dyads are absorbed by arbitrarily rapid uniform decay.

## 3. A compatible crossed-left cleanup

The sectors \(d\mid a'\) or \(d'\mid a\) are also payable, with normalized cost \(O_\epsilon(A^\epsilon(1/V+1/N))\). Indeed each is one residue of \(j\) modulo the indicated genuine prime, since \(u\) is a unit at it; the other labels and centered envelope are unchanged. After this literal deletion,
\[
\gcd(|d a|,|d'a'|)=\gcd(|a|,|a'|).
\]
Consequently the two affine products \(u y+Ag=d p a\) and \(u y'+Ag'=d'p a'\) have exact common gcd \(p\,\gcd(|a|,|a'|)\). This does not permit discarding \(p\) as a moving factor. Likewise, on the **true hit-hit branch only**, an original right prime dividing both \(y,y'\) is impossible once \(G_*<\min(r,r')\). Such a statement is not applied to the constant terms of the two centers, where the indicated right prime need not divide its own slot.

The genuine signed complement still has two different right primes, two different left primes, the actual wide \(h\), and the original shifted right-centered Fourier weights. This note does not estimate it.

[Exact arithmetic checker](check_first_box_k_inside_wide_physical_gcd.py).
