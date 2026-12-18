# Actual q′-dilation principal and zero orbit on the small original q-fiber

This is a linear decomposition of the **unchanged original sampled physical comparison** in [the small \(Dg^2\) shell](FirstBoxFactoredEllOriginalLargeDelta.md). It retains the genuine \(g,e,G,w,\delta\) split and each original right response; it does not estimate an individual spectral term. The original \(d\mid A\) exact zero and the full synthetic correction have already been removed at their original positions. Treat one fixed original cap mode and true coloring at a time. On the remaining \(Dg^2<A^{.0055}\), \(\delta=(\theta,q)\asymp D,\ w=d/g>1,\ q' = q/\delta\), the exact position is \(x\in U_{q'w}\), with actual \(q\)-A-unit and each literal prime denominator gate.

## 1. The exact local projection at the true real phase

Take \(c'=q'w\), \(0<x<c'\), and set \(r=x/c'\) as a **real** coordinate. For each true prime p with \(p\nmid c'\), additive reciprocity gives
\[
 e_{c'}(u x\bar p)=e_p(-u\,x\overline{q'w})e(ur/p).
\]
The fixed p exclusions from the original \(A,b\) (and from \(\delta\), if needed elsewhere) remain in the coefficient. Here \(\delta\ll A^{.0055}<p\), so no p-unit has been removed in taking this reduced chart. At fixed r define
\[
 B_p(t;r)=\sum_{u\ne0}\psi_{i,p}(u/K)e(ur/p)e_p(-ut),
 \qquad {\cal H}_pB_p(t;r)=\frac1{p-1}\sum_{a\in U_p}B_p(at;r).
\]
The true digit cap has support \(0<|u|\ll K<p\), hence \(\sum_{t\bmod p} B_p(t;r)=0\) even with the full real factor. Consequently
\[
 {\cal H}_pB_p(t;r)=
 \begin{cases}
 B_p(0;r),&t=0,\\
 -B_p(0;r)/(p-1),&t\ne0 .
 \end{cases}
\]
In particular the zero orbit is retained and paid, not confused with a nonprincipal character at a nonunit.

Evaluate at the actual \(t=x\overline{q'w}\bmod p\). Its zero orbit is exactly \(p\mid x\); the actual x is a nonzero integer, so only divisor-many such true primes can appear. Both the zero-orbit terms and the nonzero-orbit means sum, in each color, to \(\ll_\varepsilon A^\varepsilon K\) in modulus. The latter sum uses \(\sum_{p\asymp S}1/(p-1)\ll1\). Thus writing
\[
 Z_i(c',x)=M_i(c',x)+Z_i^\circ(c',x)
\]
with \(M_i\) the sum of these exact local means, we have \(\sup_{c',x}|M_i|\ll_* K\). This step preserves the real factor **pointwise**; it does not require a common real phase before defining the local projection.

For each fixed r, \(B_p^\circ=B_p-{\cal H}_pB_p\) is zero at \(t=0\), and is a sum of exclusively nonprincipal multiplicative characters on \(U_p\), with zero extension at t=0. It also retains additive mean zero over all of \(\mathbb F_p\). Thus any genuine four-active prime term is exactly nonprincipal in the q′ action at **each** of its four distinct right primes once the real arch is separated. The true prime product then has a nonprincipal character of conductor that whole product. This last characterization concerns the expansion of the remaining table, not a GRH estimate of it.

## 2. All replacement terms with original b weights

Use the literal identity
\[
 \prod_{i=1}^4 Z_i-\prod_{i=1}^4 Z_i^\circ
 =\sum_{\varnothing\ne I\subseteq\{1,2,3,4\}}
       (-1)^{|I|+1}\prod_{i\in I}M_i\prod_{j\notin I}Z_j .
\]
In particular this exact split loses no one-principal or multiple-principal intersection. At each original location put any existing first-low or all-high indicator on **both sides**. After the identity it can be dropped on the absolute bound for each correction. It is not used in defining any character or in estimating a signed q′ sum.

At fixed \(g,e,G,\delta\) use the original \(P_*/(ew)\) front and \(|N_w(x)|\ll_*J/G\) on the actual nonzero n-dyad, as in the [middle-shell proof](FirstBoxFactoredEllOriginalMiddleDelta.md). For \(s=|I|\) factors replaced by K, use \(4-s\) actual [#573 fourth moments](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md), and \(s\) copies of the positive position count, with Hölder exponents 4. This gives at most
\[
 \ll_* (Q'W)^2 K^s(SK)^{(4-s)/2}
     \left(1+\frac{S^3K}{(Q'W)^2}\right)^{(4-s)/4}
\]
for every one of the \(s=1,2,3,4\) patterns (the last uses only the position count). Here \(Q'=S/(bD),\,W=N/g\); actual \((q',w)\) have only divisor multiplicity at \(c'=q'w\), with the same unit x sample as before. No fourth-moment bound for \(M_i\) is assumed.

Sum \(\delta\) over its actual D shell and divide by \(C^2(SK)^2,\ C=NS\), using \(PJ/N\ll_*1,\ eG=g\). The normalized bound for each pattern is
\[
 \ll_*\frac{J/F}{b^2 Dg^2}\left(\frac K S\right)^{s/2}
           \left(1+b^2D^2 g^2\,\frac{SK}{N^2}\right)^{(4-s)/4}.
\]
The last floor is \(1+O_*(A^{-.105280})\), since \(b\le A^{.0054},Dg^2<A^{.0055},g\ge1\), and \(\log_A(SK/N^2)\le-.127080+o(1)\). The worst of the four replacement counts is \(s=1\), with exponent \((z+q_*-1)/2\le-.073725\). All b sums keep the genuine \(b^{-2}\), and logarithmic shells and divisor labels cost \(A^{o(1)}\). This therefore holds also for the unweighted sum over the original b-range.

The genuine residual has all four local q′-dilation characters nonprincipal and zero local outputs removed at their own slot. One may retain any original low/high mask for the correction just paid. To use a smooth signed q′ average on the **residual**, however, it must first be treated without an output-dependent low/high mask (paid low pieces may be accounted for by the exact identities above). Its finite character action still has the actual \((q',Ax)=1\) condition at fixed \((w,x)\), and any analytic advance must take this x-dependent gate and the genuine unchanged modulus into account. No such subsequent covariance is asserted here.

[Finite Haar and product-pattern checks](check_first_box_ell_original_qprime_haar.js).
