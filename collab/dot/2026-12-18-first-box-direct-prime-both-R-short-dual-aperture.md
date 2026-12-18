# Direct true-prime both-R chart: one short true dual aperture

**Scope.** This is a strict absolute estimate in the exact direct true-prime comparison of [both-R] §1. It treats one short true dual interval, whose location may depend on the actual \(c,g\), **not** on \(R\), an amplifier, or a mark. It applies to the dense surviving both-mark-hit term of [both-mark] with its genuine amplifier centers as well as to each uncentered-amp direct carrier pattern. It does not bound a circular aperture repeated over every lift, a union with the separately transformed reciprocal comparisons, or the generic off-axis signed term.

## 1. The closed aperture and left-coordinate count

Keep \(g\asymp G\), \(c=vp\asymp C\), \(R=p_XD_1\asymp R_*=XD\asymp C/S\), and the original absolute outside envelope. In the exact output [both-R](1), \(x=cm-Ag=R n\). At fixed \(g,c\) allow a single arbitrary real interval \(I_{g,c}\) of length at most a fixed constant times \(C A^{-.027}\), holding \(n\in I_{g,c}\). There are at most \(O(C A^{-.027}+1)\) integer \(n\)'s in it, including either choice of endpoint inclusion. The closed frame has \(C A^{-.027}\gg1\), so the \(+1\) is absorbed; if the interval is empty there is no term. In particular this includes the literal origin aperture \(|n|\ll C A^{-.027}\), equivalently \(|m-Ag/c|\ll R A^{-.027}\) with the existing \(R\)-hit.

At the absolute-count stage and for each fixed nonzero \(c,g\), forget only the factorization and prime tests for \(R\) to count the integer pairs
\[
 R\in I_R,\quad n\in I_{g,c},\qquad R n\equiv-Ag\pmod c ,
 \tag{1}
\]
where \(I_R\) is a single interval of length \(O(R_*)<c\) containing the true \(R\) dyad (use any fixed enclosing interval). The \(n\) interval also has length \(<c\) for large \(A\). Translation across \(0\) or a residue cut does not change either length or the Fourier estimates below. For each pair in (1), the integer \(m=(Rn+Ag)/c\) is uniquely determined, and the actual \(p_X,D_1\) factorizations of \(R\) have divisor multiplicity, hence \(A^{o(1)}\). The true \(v,p\) factorizations of \(c\) likewise have divisor multiplicity. The units here are exact: \((Ag,c)=1\) on the original outer position, so (1) implies \((R,c)=(n,c)=1\). In particular \(n=0\) is impossible for \(c>1\). The other original prime/unit tests can be retained or majorized only **after** the absolute estimate; no signed sum over arbitrary integer \(R\)'s is compared to its true subarray.

We use the uniform composite-modulus estimate, with \(B\) any unit mod \(c\),
\[
 \#\{(u,w)\in I\times I':uw\equiv B\bmod c\}
   \ll_* |I|_{\mathbb Z}|I'|_{\mathbb Z}/c+\sqrt c ,
 \tag{2}
\]
for arbitrary translated integer intervals with at most \(c\) elements. To see the endpoint and composite uniformity, write their unnormalized finite additive Fourier coefficients as \(\widehat I(\rho),\widehat I'(\lambda)\), and complete the unit relation in both slots. The result is
\[
 c^{-2}\sum_{\rho,\lambda\bmod c}
       \widehat I(\rho)\widehat I'(\lambda)\,
           S_c(\rho,B\lambda),
\]
with the compatible Fourier signs (\(\widehat I(\rho)=\sum_{u\in I}e_c(-\rho u)\)). The zero-zero term is \(\varphi(c)|I|_{\mathbb Z}|I'|_{\mathbb Z}/c^2\). For all others use the classical Weil–Estermann bound
\[
 |S_c(\rho,B\lambda)|\le \tau(c)\sqrt{c}\sqrt{(\rho,\lambda,c)}.
\]
It applies to the complete unit sum for any positive \(c\), squarefree or not; \(B\) unit makes the displayed gcd the exact common-input gcd. For any divisor \(b\mid c\), the usual geometric-sum bound gives
\[
 \sum_{\substack{\rho\bmod c\\ b\mid\rho,\ \rho\ne0}}
        |\widehat I(\rho)|\ll(c/b)\log(2c),
 \qquad |\widehat I(0)|\le c .
\]
This is valid for intervals centered anywhere, positive or negative, by the exact geometric sum and \(|\sin(\pi\rho/c)|\gg\min(\rho,c-\rho)/c\). Use \(\sqrt{(\rho,\lambda,c)}\le\sum_{b\mid(\rho,\lambda,c)}\sqrt b\). On two nonzero frequencies the normalized divisor sum is \(O(\log^2(2c)\sum_{b\mid c}b^{-3/2})\); for either nonzero frequency axis it is \(O(\log(2c)\sum_{b\mid c}b^{-1/2})\). Both are \(c^{o(1)}\), proving (2), with zero axes included. Applied to (1) this gives
\[
                 O_*\bigl(R_*A^{-.027}+\sqrt C\bigr)
 \tag{3}
\]
at each original \(g,c\), with the exact allowable adaptive interval location. We have not moved the interval past the \(c,g\) summation or made it depend on individual \(R\)'s.

## 2. Remaining weights and normalization

At a recovered record \((c,g,n,R,m)\) keep all original digit modes and true primes. In the dense both-hit case [both-mark], choose the two actual ordinary amps \(a,b\) and the two signed modes \(j_s,j_t\) at a cost \(O_*(P^2V^2)\), \(V=S/H\), including their summable tails. Do not count the amp or \(G\)-shell factor again. For fixed choices, the two marks are divisor-recovered from
\[
 s\mid U_s=aRn+cR j_s,\qquad
 t\mid U_t=bRn-cRj_t .
\]
Each integer is nonzero modulo \(c\): its residues are respectively \(-aAg\) and \(-bAg\) because \(Rn=cm-Ag\), and both arms are units by the true input at \(c\). This holds also for either signed mode zero. The extra restrictions \(a\ne b,s\ne t,(ab,g)=1\), base \(g\)-classes, and actual prime/unit windows can only shrink this absolute envelope, as can \(|C_a(s)C_b(t)|\le1\). If either mark is harmonic in the earlier direct chart, its true prime sum with \(1/s\) or \(1/t\) costs \(O_*(1)\) rather than divisor recovery. The genuine amp gate or the exact amp center similarly has bounded absolute size. No character estimate on these weights is needed.

There are \(O(GC)\) possible \(g,c\)'s before (3) and before the already counted factorization multiplicities. The original Poisson prefactor is \(K_0\ll_*PHS\) and the two digit coefficients have bounds \(O_*(H/S)\) each. The common \(\widehat W(xK_0/(cstR))\) from [both-R] has bounded absolute size. Thus relative to the unchanged \(C^2S/G\) the bound is
\[
 O_*\!\left(
 \frac{GC\,(R_* A^{-.027}+\sqrt C)\,P^2V^2\,(PHS)\,(H^2/S^2)}
      {C^2S/G}\right)
   \ll_* \frac{F^2 P H}{S} A^{-.027}+\frac{F^2 P H}{\sqrt C},
 \tag{4}
\]
using \(P G\ll_* F\). The one power of \(G\) in the numerator is the \(g\)-shell count, and the second appears only upon dividing by the target. The replacement at (3) includes the whole \(R\)-count; in particular there is no additional \(p_X\) or \(D_1\) count. All prime factorization multiplicities in the fixed-size products, polynomial-size carrier integers, standard dyadic digit tails and outside test bounds cost \(A^{o(1)}\) only.

The exact raw exponents of the two displayed terms are \(2f+.018+h-y-.027\) and \(2f+.018+h-(x+y+d)/2\). On the original correlated closed frame they have maxima \(-.000970\) and \(-.019000\), respectively. The cutoff and arbitrarily small tail losses can be chosen with fixed room. This proves the strict one-aperture cut and leaves the actual off-axis dense signed comparison open.

[both-R]: 2026-12-18-first-box-direct-prime-both-R-hits.md
[both-mark]: 2026-12-18-first-box-direct-prime-both-mark-hits.md
[Exact modulus coordinates and corner check](check-first-box-direct-prime-both-R-short-dual-aperture.py).
