# A physical determinant cutoff on the genuine four-distinct short ell covariance

This is a sector of the **post-\(\nu\)-Poisson four-distinct signed quadratic expansion**, not a linear Fourier selector, a v mask, or an enlargement of the weighted \(h+h_g\) energy. Use the same whole unweighted short-frequency comparison as b17735f6/ee8e2f03, or exactly either literal both-active or unit mask proved in the annex indexed at ce729707. In all cases the actual levels \(j=dp\asymp C=NS\), true \(d\), composite auxiliary \(p\), \(\delta\mid p\) with \(\delta\le A^{.10}\), b-digit weights and the original unshifted \(\nu\)-envelope are unchanged. For one designated cross role use the physical determinant \(\mathscr D\) defined below. On the post-Poisson terms with \(|\mathscr D|\le A^{1.1748}\), including zero, the absolute bound is strict relative to \(N^3S^6\). Large determinants and the genuine bulk all-four signed term remain open.

## 1. The original short and weighted orbit

In the original right table's two copies, let the four mutually distinct actual prime labels be \(r,r'\) at \(x\) and \(s,s'\) at \(x'\). Fix a common pair of real modes. The four genuine signed b-caps, from the original dyads away from \(b=0\), after exact b-Poisson have total weight \(K^4\); use tails \(\ll Z A^\eta\), \(Z=C/K\), at each lift only **after** this exact identity. Conjugation of the other right slots conjugates the Fourier weights but keeps the same plus lift congruence (the original exponent is \(-b(A\bar x)\bar r/j\)), just as in b17735f6. This defines each signed physical lift at each slot. Denote by \(z,z'\) the lifts at the designated cross primes \(r,s\). Let \(X=r z,\ Y=s z'\), both nonzero as integers and units modulo the original j. Then \(x\equiv A/X,\ x'\equiv A/Y\pmod j\); both other right lifts are genuine units as well.

At fixed actual \(j,\delta\), exact short completion gives \(\delta L\,\widehat W(Lh/j)/k\) over the signed Möbius or two-axis \(k\mid j\), \(q=j/k\), and orbit \(x'=x+h+\ell q\bmod j\), with \(\delta\mid h,\ \ell\bmod k\). Use the exact formula of the literal annex: on the term \(k\mid v\), write \(v=k n\), so unshifted \(\nu=k n-sj/\delta\); the complete s sum enforces \(\delta\mid h\) even if \(k\nmid sj/\delta\). For the unmasked comparison use \(k=1\). Now truncate the true Schwartz tails at \(|h|\ll PA^\eta\) for estimates. The physical determinant is
\[
                 \mathscr D=A(X-Y)-h XY .
\]
Since r,z,s,z′ are units at the true modulus j, the actual orbit imposes \(q\mid\mathscr D\), and for fixed \(j,k,h,X,Y\) there is exactly one \(\ell\bmod k\) satisfying the x-orbit if this holds. In particular the \(\ell\)-choice never cancels the \(1/k\) weight.

After levels have been specified, the true other right primes are recovered from one lift at each of \(x,x'\):
\[
             r'\mid X-j c_0,\qquad s'\mid Y-j c_0',
               \qquad |c_0|,|c_0'|\ll V A^\eta,\quad V=S/K .
\]
Both divisor integers are nonzero since \(X,Y\) are units at j. They recover divisor-many actual primes \(r',s'\) for each \(c_0,c_0'\), and the corresponding opposing lifts are then exactly fixed. Their signed weights and any extra cap restrictions simply improve this absolute count. Thus the normalized count has two \(V\)-choices at this step, and no uncounted lifted alias. All signed integer variables are in fixed power ranges, so all divisor multiplicities have subpower cost.

## 2. Four cases including small nonzero determinant at h=0

Let \(1\le D_*\) be the permitted cutoff; either take \(D_*=A^{1.1748}\), or use the adaptive cutoff \(D_*=A^{-\epsilon_0} N^2S^3/K^2\) with a fixed small \(\epsilon_0>0\). Both ensure \(P A^\eta D_*<A^2/2\) for sufficiently small \(\eta\) and large A, uniformly in the enclosing box (for the adaptive case use \(K\ge1\) and \(P N^2S^3\ll A^{1.743}\)). Count the following actual branches:

* **\(h\ne0,\ \mathscr D\ne0\).** At fixed signed h and signed \(0<|\mathscr D|\le D_*\), use
  \[
                 (hX+A)(hY-A)=-A^2-h\mathscr D\ne0 .
  \]
  The RHS is a nonzero polynomial-size integer, so it recovers divisor-many signed \(X,Y\), by factoring and dividing by the fixed nonzero h. Their original right primes \(r,s\) are then divisors of the nonzero \(X,Y\); \(z,z'\) are determined. Since \(q\mid\mathscr D\), there are divisor-many q. For fixed q, the \(1/k\)-weighted levels \(j=qk\asymp C\), with all witnesses d,p, cost \(A^\epsilon\): \(\sum_{k\asymp C/q}1/k\ll1\), and there are divisor-many d,p for fixed j. The \(qk\) summation is important; do not count an extra unweighted level or orbit factor. Hence the count \(A^\epsilon (P/\delta)D_*V^2\) times \(\delta L K^4\) has ratio \(A^\epsilon D_*K^2/(N^2S^3)\).

* **\(h\ne0,\ \mathscr D=0\).** The same factorization is now \(-A^2\), still nonzero, so fixing h recovers \(X,Y,r,s,z,z'\) without choosing either labeled prime beforehand. No recovery of q is used. Restore at most \(O(C/\delta)\) original d,p since \(\delta\mid p\); for each j the sum of the allowed reciprocal k-weights is at most \(\sum_{k\mid j}1/k\ll_\epsilon A^\epsilon\), and there is still at most one orbit \(\ell\) per k. The resulting ratio is \(O_\epsilon(A^\epsilon K^2/(\delta N S^2))\).

* **\(h=0,\ \mathscr D=0\).** One has \(X=Y\) as integers, and \(r,s\) are distinct genuine primes. Thus \(r s\mid X\) and at fixed \(r,s\) the common multiplier has \(O_\epsilon(A^\epsilon Z/S)\) signed choices, since \(|X|\ll S Z A^\eta\), \(Z/S=N/K\gg1\). Then \(x'=x\), so the only orbit is \(\ell=0\). Use the same \(O_\epsilon(A^\epsilon C/\delta)\) weighted restored-level count. With the two \(V\)-choices this gives ratio \(O_\epsilon(A^\epsilon K/P)\). This does not assume the rational equality for any other choice of designated slots.

* **\(h=0,\ \mathscr D\ne0\).** Here \(\mathscr D=A(X-Y)\), so there are at most \(O(D_*/A)\) allowed **nonzero signed** determinants (none if \(D_*<A\)). Choose \(X\) in its true signed size \(O_\epsilon(A^\epsilon S Z)\), then \(Y=X-\mathscr D/A\) is determined; use that both are nonzero to recover the designated true primes divisor-wise. Recover q and sum \(j=qk\) with \(1/k\) exactly as in the first branch. The ratio is \(O_\epsilon(A^\epsilon\delta F D_* K/(A N^2S))\); no h-aperture factor is inserted on this actual zero mode.

Since \(LP\asymp C\), these ratios use exactly the original \(\delta L K^4\) factors. At the fixed cutoff \(A^{1.1748}\) the enclosing maximum exponents for the four lines, respectively, are
\[
                 -.000090,\quad -.584950,\quad -.109580,\quad -.425015,
\]
taking \(\delta\le A^{.10}\) in the last line. With the adaptive cutoff the first is strict by \(A^{-\epsilon_0}\) and the last retains power slack. Count all original signs of h, digits, \(\mathscr D,X,Y\), and retain the signed Fourier and IE terms until doing this absolute comparison. One may use this bound for a subset of these already absolutely counted physical terms, or for a finite union of the same event applied at other designated cross-role pairs by a disjoint assignment: every event has the same absolute count on the same expanded chart. This does not assert that such a determinant cutoff exists prior to the physical b-Poisson and short-kernel expansion, and does not remove any literal large-\(\mathscr D\) term.

[Exact factorization, weighted orbit endpoints, and corner checker](check_first_box_ell_allfour_determinant.py).
