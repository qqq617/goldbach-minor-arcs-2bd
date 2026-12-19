# Original \(56\): literal \(V\)-principal neighbor of the \(D,P_0\)-active term

**Scope.** The unprojected original type-56 sum of [\(\#531(1)\)], after the exact full-totient inclusion of [the three harmonic neighbors], on the same original physical coefficients and ordering. The \(V\)-principal part of that original \(D,P_0\)-active term is \(O_J(A(\log(2A))^{-J})\). The surviving jointly three-active sign is stated exactly but is **not estimated**. This is neither an independent-product model for the three local waves nor a deletion inside an earlier positive variance.

Write \(p=P_0,\ n=XYZT\), and \(D_b(n)=1_{b\mid A-n}-1_{(n,b)=1}/\varphi(b)\). The original true \(D,p,j\) are prime to \(n\), and \(V\) is prime to \(Dpj\), by the genuine size bands. On \(1_{Vj\mid A-n}\), the \(D,p\) divisibilities of \((A-n)/V\) are the respective divisibilities of \(A-n\). Since \((V,j)=1\), the remaining active term of that inclusion is therefore, identically on the original rows,
\[
 1_{j\mid A-n}
 \left(D_V(n)+\frac{1_{(n,V)=1}}{V-1}\right)
 \left(1_{D\mid A-n}-\frac1{D-1}\right)
 \left(1_{p\mid A-n}-\frac1{p-1}\right).                       \tag{1}
\]
In particular \(1_{(n,V)=1}\) is not erased. The \(V\)-principal part in (1) equals
\[
 \frac{1_{(n,V)=1}}{V-1}
 \left(D_{Dpj}(n)-\frac{D_{Dj}(n)}{p-1}
       -\frac{D_{pj}(n)}{D-1}+\frac{D_j(n)}{(D-1)(p-1)}\right). \tag{2}
\]
Here ordinary complete totient centers match term by term because \((n,Dpj)=1\) and \(D,p,j\) are pairwise coprime; no modification of \(D_b\) on a nonunit input is used.

To bound (2), **freeze the actual \(V\)**, and take the genuine marked prime \(U=Z\), exterior complement \(m=XYT\). The size bands separate \(Z,V\) by a fixed power, so \(1_{(n,V)=1}=1_{(m,V)=1}\) is wholly an original exterior coefficient, with any true \(T=V\) row retained or excluded exactly as written. This includes both ordered T branches. Neither \(X,Y\) nor either factor of composite T can equal \(V\), but their unit condition can harmlessly be left in the same factor. In each of the four terms freeze any further omitted \(D,p\) at its own harmonic weight. The live modulus \(\ell\) is respectively \(Dpj,Dj,pj,j\). The true \(DV\) product constraint and original \(pj\) window are functions of the retained/frozen right labels only; the actual \(\mu(j)\), all original integer endpoints and the right log remain there. Inside a fixed physical family each retained right label tuple has bounded multiplicity at its \(\ell\), since its large prime factors are separated and all are larger than \(j\). No fast mode of a right comparator enters \(Z\). Freeze the exterior \(m\) labels before any moving \(Z\)-interval comparison. As in §1 of [the three harmonic neighbors], their genuine finite interval restrictions are handled by disjoint integer dyadic nodes before exterior Cauchy (boundedly many selected nodes per generation); uniform interval SW plus the trivial interval bound applies to the actual prime \(Z\) or its original log weight. The original \((A,Z)=1\) excludes at most \(O(\log A)\) primes, and \((A,\ell)=1\) is preserved.

For the largest possible modulus \(P\asymp Dpj\), \(N\asymp Z\), \(M\asymp XYT\), the original scales give
\[
 \log_A(P/N)\le .20006+.0625-.28995=-.027390+o(1),
 \qquad
 \log_A(P/M)\le .26256-(1-.29005)=-.447390+o(1).
\]
Every smaller retained \(\ell\) only improves them. All four rows are thus in the complete-period \(D_\ell(mU)\) short-column comparison of §2 of [the three harmonic neighbors]. More explicitly, after exterior Cauchy enlarge only its positive \(m\) variance with a smooth common cap. Its complete period \(\ell\) gives \(M/\ell\) times the centered squared residue mass of the actual \(Z\)-prime interval. Since every such \(Z>\ell\), an induced character agrees exactly with its primitive conductor character on all of these primes. Large conductors \(d\asymp K>L^B\) give \(O((K+N/K)N L^{O(1)})\) summed over the partition nodes by the ordinary multiplicative large sieve; sum small conductors by ordinary SW uniformly in interval endpoints, together with \(\sum_I \min(|I|L^C,NL^{-B'})^2\ll N^2 L^{-B'+C}\) for the disjoint nodes. Taking \(B,B'\) large gives \(N^2 L^{-J}\) for arbitrarily large \(J\). \(M/P\) is power-large, so complete-period replacement tails are negligible, leaving \(MN^2L^{-J}/P\) for the variance. The first Cauchy factor has squared norm \(\ll MP L^{O(1)}\), by the actual prime product multiplicities and true harmonic/interval labels; thus it gives \(O_J(A L^{-J})\) on each original physical family. Sum the frozen prime weights \(1/(V-1),1/(D-1),1/(p-1)\) as required by each arm, and the original log-finite physical/mode decomposition, at a harmless fixed logarithmic cost. This argument needs neither the inverse fourth moment nor a fixed-residue estimate for a growing target.

The exact remaining signed raw term, with the original exterior weights and \(\mu(j)\), is
\[
 1_{j\mid A-n}\,D_V(n)
       \left(1_{D\mid A-n}-\frac1{D-1}\right)
       \left(1_{p\mid A-n}-\frac1{p-1}\right).                   \tag{3}
\]
Equivalently it has nonprincipal local multiplicative characters at each of the three distinct primes \(V,D,p\); when \(V\mid n\), both \(D_V\) and all such extended characters on that prime's nonunit class are zero. This reformulation keeps the true product \(n=XYZT\), common \(j\)-hit, original prime labels, and growing fixed target \(A\). It creates no independent character sample or new sign estimate.

[\(\#531(1)\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/531-only-one-right-pair-in-the-first-box.md
[the three harmonic neighbors]: first-box-original-double-active-d-p0-harmonic-arms.md

[Finite checker](check-first-box-original-three-active-v-principal-annex.py): 2,720 exact center rows including 200 true \(V\)-unit holes, 228 quotient checks, and eight exact corners.
