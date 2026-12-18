# Unequal-κ common-prime overlap on opposite clocks, with canceled coefficients

**Scope.** Same expanded short-clock quartic and genuine \((z,qq')=1,\ \kappa\ne\kappa'\) table as [same-clock overlap]. This treats precisely \(q=p b,\ q'=p c\), \(p,b,c\) distinct, where the two appearances of \(p\) belong to **opposite** short clocks, and \(p\mid h c-h'b\). It does not require \(z\) squarefree or small residual conductor. The noncanceling one-share and four-distinct cases are not estimated. This is a bounded contribution on the expanded quartic target, not a bound on the original signed comparison.

## 1. The genuine two-pole factor and exact clock widths

Keep the actual merged \(U=k_0+zv,\ U'=U+zd,\ d=v'-v\ne0\) and the unit restrictions. As in [same-clock overlap], \(U\) is on a true interval of length \(O_*(N)\) with bounded-variation weight from the two real clock windows and their actual discrete representatives. The prior zero-row exclusion imposes only a divisor-level set of \(k_0\) residue holes, restored and subtracted at \(O_*(F)\) points per \(z,d\). The small real \(L_0\)-phase error is bounded absolutely by \(O_*(N/J)\) after the h-pair count below, so no inverse-dependent smooth phase is passed through completion. The remaining arithmetic completing interval bound may be taken uniformly for every subinterval of length \(O_*(N)\), then used by ordinary partial summation.

The exact \(p\)-congruence gives \(O_*(H)\) h-pairs because for each signed \(h\), \(h'\) is specified modulo \(p\) and its genuine support is shorter than \(p\). The nonzero integer \(T=h c-h'b\) is fixed with \(p\mid T\). Suppose \(p\) is on \(U\) in the \(q\) copy and on \(U'\) in the \(q'\) copy. There are opposite nonzero coefficients at its two actual inverse poles, so its factor is
\[
  1_{p\nmid UU'}\, e_p\big(\lambda/U-\lambda/U'\big),\qquad
  \lambda=-\sigma A h\,\overline{b z}\pmod p,\quad \lambda\ne0 .
\]
Indeed \(h\bar b\equiv h'\bar c\pmod p\), while the two copies are conjugate. In the other opposite orientation exchange the two arguments. Their pole distance \(zd\) is a p-unit: \((z,Q)=1\) and \(0<|d|\ll_*F<D\). The \(b,c\) factors are each a genuine **single** inverse pole on their respective clocks, with nonzero numerators. The \(z\)-factor is
\[
   1_{(U,z)=1} e_z\big(-\sigma A T\,\overline{pbc U}\big),
\]
where the leading coefficient has gcd with \(|z|\) exactly \((|z|,AT)\). There is no changed signed h-frequency or higher period hidden here.

## 2. Exact shift and all completion factors

Use shifts by \(b s\) on \(U\), \(1\le s\le M_0\asymp N/b\), with a fixed sufficiently small upper length. The actual interval is \(O_*(N)\) and the shift window no longer than that, so for every such subinterval the elementary van der Corput bound has outside \(O_*(N)\) and diagonal term \(N/M_0\) in parentheses. This gives \(\sqrt{Nb}\) at amplitude level. The \(b\)-factor after differencing is its genuine unit indicator at its one affine pole. Subtract that one \(U\bmod b\) progression by \(O(N/b+1)\) before completing on the other moduli; it adds at most \(O_*(N/\sqrt D)\) at amplitude level. If \(p\mid s\) or \(c\mid s\), bound that entire correlation trivially by \(O(N)\); the exact number of positive multiples up to \(M_0\) is at most \(M_0/p+M_0/c\), with no artificial endpoint. Their contribution is also \(O_*(N/\sqrt D)\).

At the remaining shifts, the two-pole p-function has unshifted poles \(\{0,-zd\}\) and shifted poles \(\{-bs,-zd-bs\}\) in \(\mathbb F_p\). These two sets are different: equality by a nontrivial shift would force \(2zd=0\), impossible at the actual odd right prime. If \(bs=\pm zd\pmod p\) they meet in one pole, but there are still unshared simple poles with nonzero coefficients. Therefore even after an arbitrary additive completion twist the actual correlation is not an Artin–Schreier trivial rational phase. The ordinary additive Weil bound is \(O(\sqrt p)\) with all the actual pole exclusions. At \(c\) the two simple poles are distinct when \(c\nmid s\), yielding \(O(\sqrt c)\) for every additive twist. No primitive-shift bound at a bad \(p,c\) mode is invoked.

Write \(|z|=z_s z_f\), with \(z_s\) product of primes of exponent exactly one and \(z_f\) the squarefull remaining part, so \((z_s,z_f)=1\). At every \(\ell\mid z_s\), the \(z\)-correlation has two distinct simple poles and nonzero coefficient if \(\ell\nmid ATs\), because \(\ell\nmid b\). Use \(O(\sqrt\ell)\) there and the trivial \(\ell\) otherwise. At each prime power in \(z_f\) use its true trivial period size, with the unit test still present. Uniformly in the additive completion twist the \(z\) factor is consequently
\[
 O_*\big(\sqrt{z_s}\, z_f\sqrt{(z_s,ATs)}\big).
\]
Along with the genuine p,c factors and CRT completion over \(|z| p c\), the absolute short-interval correlation is
\(O_*(D\sqrt B\sqrt{z_f}\sqrt{(z_s,AT)}\sqrt{(z_s,s)})\).
Here the Fourier completion of the actual interval adds only logarithmic/soft costs. Average the last factor by
\[
 M_0^{-1}\sum_{1\le s\le M_0}\sqrt{(z_s,s)}\ll_*1,
\]
since each occurring divisor \(u\mid z_s\) costs at most \(\sqrt u\,M_0/u\); no endpoint for a never occurring divisor enters. It follows that the true \(U\)-amplitude satisfies
\[
 O_*\left(\sqrt{ND}+N/\sqrt D
       +\sqrt N\,D^{1/2} B^{1/4}
             z_f^{1/4}(z_s,AT)^{1/4}\right).                  \tag{1}
\]
This uses the actual unit gates on \(z,p,c\) until their complete correlations. In particular it does not restrict to squarefree \(z\) or assert a square-root prime-power trace estimate.

## 3. Actual average and hard margins

At the fixed true nonzero \(AT\), the \(z\)-sum of the weight \(z_f^{1/4}(z_s,AT)^{1/4}\) is \(O_*(B)\). Indeed insert \(\sum_{u\mid(z_s,AT)}u^{1/4}\) and count the true multiples of \(u z_f\); \((u,z_f)=1\) is literal. Only nonempty multiples contribute \(O(B/(u z_f))\), and \(\sum_{u\mid AT}u^{-3/4}\ll_*\!1\) while \(\sum_{z_f\ {\rm squarefull}}z_f^{-3/4}\) converges by its Euler product. Thus no large fixed \(A\) prime factor is excluded or treated as random.

There are \(O(D^3)\) prime triples, \(O_*(H)\) h-pairs, \(O_*(F)\) actual nonzero \(d\)'s, and the true factor \(J^2/D^4\). Sum (1) over the actual z shell and divide by \(B^2F^2J^2/a^2\). Its main ratio is
\[
 O_*\left(\frac{a^2 H\,B^{1/4}}{\sqrt{ND}}\right)
\]
with exact worst \(-.005810\). The shift diagonal \(\sqrt{ND}\) has ratio exponent at most \(-.096420\); bad shifts and the preserved-b pole correction have worst \(-.0913075\). Restored-row and real-factor errors have already narrowed h-support and have hard exponents \(-.353840\) and \(-.218615\). All estimates permit arbitrarily small combined soft Fourier, mode and divisor costs. The proof treats this exact overlap even at large residual conductor, but only after its true same-coefficient congruence; one must not add that logarithmic/soft margin on generic p-shared Fourier modes.

[same-clock overlap]: first-box-short-clock-kappa-shared-same-clock.md
