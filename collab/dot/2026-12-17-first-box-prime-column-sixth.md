# First-box original R: a right-prime-column sixth norm and one signed three-prime cycle

This is an independent sufficient comparison for the original absolute \(\mathcal R\) in [517 §2, equation (4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) and [534 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md). It is not the angular high-projected D8 or the right-completed linear E norm. Keep \(u,d\asymp N,r\asymp S\) true primes and the original unit conditions, \(c=ur\asymp C=NS\), \((A,c)=1\), the actual difference \(u-d=\ell g\) after fixing its sign, \(\ell\asymp P,\ 1\le g\ll F=N/P\), and fixed actual cap \(\psi_p(a/H)\) from the common arch mode. The per-entry smooth hats can depend on the fixed right prime \(p\), not on the current row. All harmless divisor/log losses are stated as \(A^\epsilon\).

For each true \(c\), use one row per actual coordinate \(X=A g\overline d\bmod c\) and **one column per right prime** \(p\asymp S\), explicitly omitting \(p\mid c\) (and any fixed forbidden right primes). Define
\[
 K_c(X,p)=T_p(c,X)=\sum_{a\ne0}\psi_p(a/H)e_c(aX\overline p),
 \quad G_c=K_c^*K_c,\quad M_6=\sum_c\operatorname{Tr}(G_c^3).
\]
Then
\[
 \boxed{\quad (\mathcal R/(N^2S^2))^6\ll A^\epsilon\,M_6/C^4.\quad}  \tag{1}
\]
At these exact levels with the same actual sample and weights, to prove a negative power on the right it suffices to bound the single real signed total
\[
 \mathcal C_3=\sum_c\sum_{\substack{p,q,s\\\text{pairwise distinct}}}
                  G_c(p,q)G_c(q,s)G_c(s,p)
       \ \le\ C^4 A^{-\delta}                                      \tag{2}
\]
for a fixed \(\delta>0\). Equation (2) remains open. It is one-sided, summed over \(c\) and all triples **before any absolute value**; no claim is made for a sum of per-level or per-triple absolute values.

## 1. Exact passage from the original absolute sample

The two genuine primes \(u,r\) occupy disjoint fixed scales; their factorization is unique (divisor-level multiplicity would also suffice). Given \(c,X\), two actual rows satisfy \(c\mid g_1d_2-g_2d_1\). Its absolute value is \(O(F N)<c\), and \((d_i,g_i)=1\), since \(g_i\mid u_i-d_i\), \(u_i\) is prime and \(g_i<u_i\). Equality of the positive reduced fractions then recovers both \(g_i,d_i\), hence \(\ell_i\). The original bounded slot/divisor multiplicities and outer weights are harmless \(A^\epsilon\). Each row is a unit at \(c\). At fixed \(c\), \(\ell g\) labels give at most \(O(PF)=O(N)\) rows.

For the common fixed-hat mode in (4) of 517, each summand is the absolute value of the row sum of \(K_c\), with any separated fixed right-prime coefficients absorbed in its hat or used as a fixed bounded column vector. Thus \(\|K_c\|_{\rm op}\sqrt{\#X\#p}\ll\sqrt{NS}\|K_c\|_{\rm op}\) bounds the level sum after taking original outer absolute values. A row-dependent integer interval in the usual prime order needs no uncontrolled row-dependent column vector: use the dyadic interval tree of 516. At each layer each row uses at most two nodes. Split these into two assignments; if \(n_J\) rows choose the node of \(m_J\) columns, its contribution is at most \(\sqrt{n_Jm_J}\|K_c\|_{\rm op}\) by submatrix contraction and row Cauchy. The disjoint layer has \(\sum_Jn_J\ll N,\ \sum_Jm_J\ll S\), so Cauchy costs only \(\sqrt{NS}\), and the layer count is logarithmic. The authorized bounded-variation row weight is handled by ordinary partial summation to interval maxima. Any row-dependent digit cap must already have been separated into common modes as in 517; none is inserted in this comparison.

There are \(O(C)\) levels. Hölder and \(\|K_c\|_{\rm op}\le\|K_c\|_{S_6}\) give
\[
 \mathcal R\ll A^\epsilon C^{1/2} C^{5/6}M_6^{1/6}.
\]
Since \(N^2S^2=C^2\), this proves (1). The statement is uniform for the actual fixed modes and handles the other sign of the original difference by swapping sides as in 517.

## 2. Actual per-column envelope and a paid diagonal

Restore \(a=0\) only for digit Poisson and subtract its actual coefficient. The restored Poisson sum for a slot \(p\) has amplitude \(H\) and actual lift \(p h\equiv X\bmod c\), with height \(|h|\lesssim L C/H\) on a dyadic Schwartz window \(L\ge1\). The amplitude decays by arbitrary powers in \(L\). At fixed true \(u,r,p,g\), each such hit has
\[
             d p h= A g+c k,\qquad |k|\ll L N V,\qquad V=S/H .
\]
Indeed \(d p |h|/c\ll L N S/H=LNV\), and \(A F/c\ll_{\log}NV\), using the first-box scale identities. No nonunit inverse has been introduced: \(p\nmid c\) in every retained column, and \(d\) is an original \(c\)-unit.

Since \(p\nmid c\), \(p\mid Ag+ck\) pins a single \(k\bmod p\). The progression has \(O(1+LNV/S)\ll L N/H\) members. The integer \(Ag+ck\) cannot vanish, since that would imply \(c\mid Ag\), whereas \((A,c)=1\) and \(0<g\ll F<c\). For each member, its ordinary integer divisors recover \(d\) and then \(h\), with divisor-level multiplicity; \(\ell=(u-d)/g\) is fixed. This counting uses even the enlarged integer set of \(d\), but not a new \(d\) inverse in a nonunit class. The zero-digit subtraction costs \(O(N)\) per column. Summing the Schwartz windows and \(g\) proves
\[
 \sum_{X}|K_c(X,p)|\ll A^\epsilon NF,\qquad
 G_c(p,p)\ll A^\epsilon N F H,
\]
using the trivial cap sup \(O(A^\epsilon H)\) for the squared column norm.

For each true row, \(p h=X+c k'\), \(|k'|\ll L V\) in the same window. Each fixed nonzero \(X+c k'\) recovers only divisor-many \(p\); nonzero is certain because \(X\) is a unit. With amplitude \(H\) this gives \(\sum_p|T_p(c,X)|\ll A^\epsilon S\); zero-digit subtractions cost \(O(S)\). Hence \(\operatorname{Tr}G_c\ll A^\epsilon N S H\), and \(\sum_c\operatorname{Tr}G_c\ll A^\epsilon C^2 H\). Put \(D_c=\operatorname{diag}G_c\) and \(M_D=\sum_c\operatorname{Tr}(D_c^3)\). We obtain
\[
 M_D\ll A^\epsilon (N F H)^2 C^2 H
       =A^\epsilon C^4 F^2 H^3/S^2
       \ll C^4 A^{-.086695+\epsilon}.
 \tag{3}
\]
The exact last corner exponent is \(\max(2f+3h-2\sigma)=-.086695\).

## 3. All repeated primes are already absorbed

For a Hermitian Gram matrix the sum of all triples in \(\operatorname{Tr}G_c^3\) with any repeated prime is exactly
\[
          3\operatorname{Tr}(D_c G_c^2)-2\operatorname{Tr}(D_c^3)
            \ \ge\ 0 .
\]
For example \(p=q\ne s\) contributes \(G_c(p,p)|G_c(p,s)|^2\), and the adjustment leaves one copy of the all-equal term. Schatten Hölder and positive \(D_c,G_c\) give
\[
  \operatorname{Tr}(D_c G_c^2)
      \le (\operatorname{Tr}D_c^3)^{1/3}
          (\operatorname{Tr}G_c^3)^{2/3}.
\]
Hölder **over all levels** and Young imply
\[
 M_6 \le \mathcal C_3+3 M_D^{1/3}M_6^{2/3}
     \le \mathcal C_3+\tfrac12 M_6+O(M_D).
\]
Use (3) and any actual bound (2) before concluding (1). The mixed trace here is \(D_c G_c^2\), not a pointwise bound on each off-diagonal Gram coefficient. This nets exactly the signed cycle of three distinct right primes with each prime shared at two sample points. No reduction to a complete prime field, broadening of the signed three-prime term, or cancellation of that cycle has been proved here.
