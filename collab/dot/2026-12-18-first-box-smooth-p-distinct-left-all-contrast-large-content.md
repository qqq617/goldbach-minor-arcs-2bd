# Distinct left primes: large denominator content for every contrast

This is an absolute estimate for a literal sector of the shifted **\(k\)-Poisson** table of 3fa120f6 and 70735e15. It is not an estimate for the remaining low-content signed discrepancy, the separate \(p\)-Poisson unit chart, or the original distinct-eight Schatten term. In particular, it does not import any chirp or representative selectors. It complements the earlier joint short-contrast/content estimate in 151f53f0: the present condition is on \(b\) alone.

## 1. Input and conclusion

Use \(u,d,d'\asymp N\) as true left primes, \(d\ne d'\), \(d,d'\ne u\), and \(r,r'\asymp S\) as distinct true right primes. The left rows have \(u-d=\ell g,\ u-d'=\ell g'\), with \(\ell\asymp P\), \(g,g'\ne0\), and \(|g|,|g'|\ll F=N/P\). Put
\[
h=g'-g,\quad D=dd',\quad c=u r r',\quad
B=g\,d'r'-g'\,d r .
\]
The dummy integer \(p\asymp S\) is a unit modulo \(c\), as in the source. It need not be prime. Its extra condition of being a unit modulo \(D\) is not used below. After \(k\)-Poisson the true lift obeys
\[
w\equiv AB\overline{D p}\pmod c,\qquad n=(D p w-AB)/c .
\]
The coefficient is \(K\widehat W(-K(w/c+\gamma_p))\) up to bounded original real modes, with \(\gamma_p=A(1/r-1/r')/(u\ell p)\). Its effective support has \(|w|\ll A^\epsilon c/K\), hence \(|n|\ll A^\epsilon N^2S/K\), since \(K\lesssim H\) and \(AFH\asymp N^2 S^2\). Arbitrarily rapid Schwartz tails are allowed and no sharp \(p\)-dependent shift replaces the original aperture.

Write \(b=(p,B)\). For each nonempty dyadic \(b\asymp B_*\) with \(1\le B_*\ll S\), the contribution of true congruence hits to the original smooth-\(p\) comparison, relative to \(P^2F^3S^3/K\), is
\[
\ll_\epsilon A^\epsilon\left(\frac{K}{B_*}+
\frac{K^2 N B_*}{S^3}+
\frac{K^2}{SPF}+\frac{K}{B_* PF}+\frac{K^2}{S^2}\right).
\]
The last three terms are only needed if primes dividing \(A\) are retained. Thus \(b\ge A^{.1531}\) is payable, uniformly in **all** \(0<|h|\ll F\); more generally a fixed power separation \(b\ge K A^\delta\) suffices. This uses only the bounds already imposed on the original coefficients, with no GRH input.

The constant \(1/p\) subtraction used to form the discrepancy in 70735e15 has exact zero total on its **whole** integer slope for each fixed outer tuple. The shell above is a predicate on that fixed tuple via \(b=(p,B)\), so this whole-slope scalar remains zero on the shell. If one works on the high-\(|n|\) remainder after subtracting an old low-lift sector, one must subtract the actual low scalar there; those published low scalar estimates were absolute and survive restriction to this \(b\) shell. In particular, a truncated high scalar is not asserted to vanish. The bound here counts true congruence hits and thus can be restricted further by a literal low/high \(n\) cutoff without its own extra cost.

## 2. Algebra and the order of enlargements

Both \(d,d'\) are units for \(B\), by reducing the two terms separately modulo the corresponding prime and using \(0<|g|,|g'|<N\). In particular \(B\ne0\), \(b\) is a unit modulo \(D\), and \(b\) is a unit modulo \(c\) since \(b\mid p\). Write \(p=b p_1,\ B=b B_1\). The lift gives \(b\mid n\); write \(n=b n_1\). Exact reduction gives
\[
b n_1 r\equiv A h\pmod d,\qquad
b n_1 r'\equiv A h\pmod {d'}.
\]
For the first identity use \(d'\equiv-\ell h\), \(u\equiv\ell g\pmod d\); for the second use \(d\equiv\ell h\), \(u\equiv\ell g'\pmod {d'}\). Both signs are plus. Also \(b\mid g d'r'-g'd r\).

For fixed \((\ell,t,u,d,d',b,r,r',n_1)\), the nonzero integer
\[
(AB_1+c n_1)/D=p_1w
\]
recovers \(p_1\) up to divisor multiplicity, then recovers \(p,w\). This happens on true hits **before** any widening, and does not require the enlarged tuples to admit such a recovery. If \(w=0\) and \(A\) is a unit at the two right primes, the congruence modulo \(r\) already rules it out. If the source does not exclude primes dividing \(A\), both \(r,r'\mid A\) are necessary for \(w=0\); retain the genuine \(p\) count \(O(S)\) for each such right pair, giving the last term of the stated bound.

If either \(d\mid A\) or \(d'\mid A\) occurs, there are at most \(O(PF^2 A^\epsilon)\) such left tuples (fix the marked prime, \(\ell\), a shift, then the remaining left prime in the same progression). On these tuples fix true \(r,r'\) and a divisor \(b\mid B\). The two displayed congruences give exactly one residue for \(n_1\) modulo \(D\) even when \(A\) is nonunit. The box admits \(O(1+ A^\epsilon S/(K B_*))\) representatives. This crude bound, and divisor recovery away from \(w=0\), give the two stated left-divisor error terms. Hence in the rest of the proof \(Ah\) is a unit modulo \(D\).

Fix a left tuple. Enlarge only the now **positive count** of allowable \((b,r,r',n_1)\): use smooth nonnegative bumps in \(r/S,r'/S,n_1/L\), where \(L\asymp A^\epsilon N^2S/(K B_*)\) covers both signs and all effective real shifts. Set \(v=(b,g,g')\), \(m=b/v\), \(g_1=g/v,\ g_2=g'/v\). Because \(r,r',d,d'\) are units modulo \(b\) on true hits, the condition \(b\mid B\) forces both \(g_1,g_2\) to be units modulo \(m\): for each prime dividing \(m\), \(g_1,g_2\) cannot both be divisible by it, and divisibility of just one contradicts the congruence. This holds with either sign of either shift. For each fixed \(v\mid(g,g')\), we may sum over \(m\asymp B_*/v\) with this unit condition and with \((m,dd')=1\); an empty interval contributes nothing. Having recorded this gate, enlarge the true right primes to integers with \(r\) unit modulo \(d\) and \(r'\) unit modulo \(d'\). The reduced mixed congruence is exactly
\[
r'\equiv \lambda r\pmod m,\qquad
\lambda=g_2 d\,\overline{g_1 d'}\pmod m .
\]
The extra right-prime conditions and any other original gates can be dropped **only in this positive count**. The case \(m=1\) is a congruence on the single residue class and uses the same formulas.

## 3. Completing \(n_1\), then the two right variables

Let \(\widehat W(y)=\int W(x)e(-xy)\,dx\). Poisson in \(n_1\) gives factor \(L/D\) at a dual \(\nu\), with multiplier \(\widehat W(\nu L/D)\) and phases
\[
e_d(M_1\overline r)\,e_{d'}(M_2\overline {r'}),\qquad
M_1=\nu Ah\,\overline{b d'}\pmod d,\quad
M_2=\nu Ah\,\overline{b d}\pmod {d'} .
\]
The zero \(\nu\) branch uses the direct count \(O(S^2/m)\). For each \(v\mid(g,g')\), summing \(m\asymp B_*/v\) gives at most \(O(1)\) in reciprocal weight. Therefore the total zero branch is \(O_\epsilon(A^\epsilon S^3/(K B_*))\).

For the other branch the effective \(\nu\)-width is \(A^\epsilon D/L\ll A^\epsilon K B_*/S \ll N\); all retained nonzero \(\nu\) activate **both** local inverse waves. The omitted terms at \(|\nu|\ge\min(d,d')\), and farther Schwartz tails, are negligible by arbitrarily many integrations by parts, using polynomial-size trivial counting. The normalized smooth weight \((L/D)\sum_{\nu\ne0}|\widehat W(\nu L/D)|\) is \(O(1)\) even if \(D/L<1\), by rapid decay and no included zero. It is uniform in \(b,r,r'\) and in the original modes after the positive majorant.

For a fixed \(m\) and a residue \(a\bmod m\), the progression \(r\equiv a\pmod m\) contributes exactly
\[
\frac{S}{md}\sum_{\eta\in\mathbb Z}\widehat W_1(\eta S/(md))\,
 e_m(\eta a\overline d)\,S_d(\eta\overline m,M_1).
\]
The opposite progression has \(a'=\lambda a\) and the analogous formula at \(d'\) and \(\eta'\). This follows by CRT on \(\mathbb Z/(md)\), with the inverse phase kept on true \(d\)-units; in particular no inverse of \(a\) modulo \(m\) is required. Summing **all** \(a\bmod m\), enabled by the positive enlargement, inserts
\[
m\,{\bf1}_{\eta \overline d+\eta'\lambda\overline {d'}\equiv0\pmod m}
 = m\,{\bf1}_{\,m\mid g_1(d')^2\eta+g_2 d^2\eta'} .
\]
Both signs follow from the same Poisson convention on the two progressions. Complex conjugation in the original coefficient was already discarded in the positive majorant.

In the nonzero integer case the effective ranges have \(|\eta|,|\eta'|\ll A^\epsilon D_0\), \(D_0=N B_*/(v S)\). For each \((v,\eta,\eta')\) the integer \(g_1(d')^2\eta+g_2 d^2\eta'\) is independent of \(m,b,\nu\); it recovers \(m\) up to divisor multiplicity. The two local Weil bounds, both uniform for active \(M_1,M_2\), give a combined prefactor \(O(S^2/(mN))\). Thus the summed nonzero integer terms cost at most
\[
O_\epsilon\!\left(A^\epsilon\frac{S^2 v}{B_* N}\,D_0^2\right)
=O_\epsilon(A^\epsilon N B_*/v)
\]
per \(v\). If \(A^\epsilon D_0\) is below the fixed effective lower cutoff for a nonzero integer slot, this term is empty; otherwise the bound on the number of retained nonzero pairs is \(O(A^{2\epsilon}D_0^2)\). In this step the normalized \(\nu\)-weight is summed **after** fixing a recovered \(m\); it is uniformly bounded there. It is not used to count additional \(m\).

In the exact integer-zero case, \(d^2\mid\eta\) and \((d')^2\mid\eta'\), since \(d,d'\) are distinct and the nonzero \(g_1,g_2\) have magnitude \(\ll F\ll N\). The effective \(\eta,\eta'\) ranges are at most \(A^\epsilon N\), so \(\eta=\eta'=0\). At such a dual pair the two active inverse complete sums equal \(-1\) each, not \(O(\sqrt d)\) and \(O(\sqrt{d'})\). Their total is \(O_\epsilon(A^\epsilon S^2/N^2)\) after summing the \(1/m\) factor on each fixed-\(v\) shell and then its divisor-many \(v\). All partial zero cases such as \(\eta=0,\eta'\ne0\) are already in the nonzero integer argument.

This proves a bound \(O_\epsilon(A^\epsilon(S^3/(K B_*)+N B_*))\) on the number of enlarged relevant hits per left tuple, using \(S^2/N^2\ll N B_*\). All tails in the two right completions are negligible uniformly: \(\eta,\eta'\) are cut at \(A^{\epsilon}\) times the respective inverse scales, and even the unit residue counts and all dyadic support ranges have polynomial growth. Tiny right dual caps only leave the zero values, which have been included.

## 4. Normalization and scope

There are \(O(P^2 F^3)\) left tuples before opening the right overlap; the true \(k\)-Poisson factor is \(K\), and divisor recovery and bounded original coefficients cost only \(A^\epsilon\). The principal two normalized ratios are therefore \(K/B_*\) and \(K^2 N B_*/S^3\). At \(K\lesssim H\) and \(B_*\ll S\) the second ratio has exponent at most \(2h_H+z-2\sigma=3z+2q-2\le-.004850\), where \(h_H=z+\sigma+q-1\) and \(q=\log_A(PS)\). For \(B_*\ge A^{.1531}\) the first exponent is at most \(-.000365\). The optional factors for \(A\)-divisors are smaller still. Take all power losses from tails and smooth majorants below the strict margin.

This is an extension in the true \(b=(p,B)\) selector: all nonzero contrasts \(h\) occur, and the only high-content threshold is \(b\ge K A^\delta\) (or the fixed threshold above). There is no estimate for general \(b\) near 1. The \(n_1\) completion is a completion of an auxiliary positive count with \(p_1\) recovered by an absolute divisor bound; its zero \(\nu\) coefficient cannot be canceled against the original \(1/p\) scalar by identification.

[Exact arithmetic checker](check_smooth_p_distinct_left_all_contrast_large_content.py).
