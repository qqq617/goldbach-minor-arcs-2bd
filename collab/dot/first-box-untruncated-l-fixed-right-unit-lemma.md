# First-box first variance with a genuinely smooth, untruncated \(\ell\) column

**Scope.** This replaces the auxiliary \(\tau(\ell)\)-cutoff wording in the varying-left-factor first variance (d7bdb2d2 §§1–2) and its named accompanying-prime descendants. It concerns the **preterms** of the actual first nonnegative lifted variance, not \(\#528\)'s nonzero moment. Use no divisor cutoff on the \(\ell\)-variable after its positive enlargement. The original separate \(t\)-coefficient truncation stays. In particular this correction agrees with the genuinely smooth \(\ell\)-variable needed in the mixed completion of \(\#417\) §3.

## 1. Fixed actual \(t\): the untruncated unit-class bound

Write \(L=\log(2A)\), \(U\asymp N\), \(\ell\asymp P\), \(t\asymp R\), \(MN\asymp_{\log}A\), \(Q\ll P L^{C_0}\). For the applications all \(P\le A^{.5+o(1)}\) and the actual \(N/P\ge A^{.00015}\) after reserving slack in the stated representative frames. Suppose
\[
 \alpha_U=\sum_{p a=U}w(p)z(a),\qquad
 (U,A)=1,\quad p\asymp Y\ge A^\kappa ,
\]
where \(p\) is the genuine marked prime, \(z(a)\) has the fixed divisor/log envelope, and the separated marked weight \(w(p)\) has the original interval/log factors and log-power variation. No separation relative to a changing modulus is used: keep the exact \(t\)-dependent gate in \(\alpha_{U,t}=\alpha_U{\bf1}_{(U,t)=1}\). For \(j\le Q\) center the unit-class vector of this sequence by its own mean on \((\mathbb Z/j)^\times\). The sum of its squared counting norms is
\[
 {\cal U}(t)=\sum_{j\le Q}\frac1{\varphi(j)}
     \sum_{\substack{\chi\bmod j\\ \chi\ne\chi_0}}
           \left|\sum_U\alpha_{U,t}\chi(U)\right|^2 .
\]
The unique primitive inducing character has conductor \(r>1\), \(j=r k\), and on all integers its induced extension is \(\chi^*(U){\bf 1}_{(U,j)=1}\). Möbius expansion therefore gives
\[
 \sum_U\alpha_{U,t}\chi(U)=
   \sum_{\substack{a_0\mid j\\ (a_0,r)=1}}
      \mu(a_0)\chi^*(a_0)\sum_v\alpha_{a_0v,t}\chi^*(v).
\]
By Cauchy at most \(\tau(j)\le \tau(r)\tau(k)\) terms occur. Since \((a_0,r)=1\), \(a_0\mid k\) in this sum. The exact grouped harmonic bound needed is
\[
 \sum_{\substack{k\le Q/r\\a_0\mid k}}\frac{\tau(k)}{\varphi(rk)}
  \ \ll\ \frac{\tau(a_0)L^{C}}{a_0\varphi(r)} .
\]
Indeed use \(\varphi(rk)\ge\varphi(r)\varphi(k)\), \(k=a_0m\), \(\tau(a_0m)\le\tau(a_0)\tau(m)\), and \(\sum_{m\le Q}\tau(m)/\varphi(m)\ll L^C\); \(1/\varphi(a_0)\ll L^C/a_0\). Thus without any mask on \(j\),
\[
 {\cal U}(t)\ll L^C\sum_{a_0\le Q}\frac{\tau(a_0)}{a_0}
  \sum_{1<r\le Q/a_0}\frac{\tau(r)}{\varphi(r)}
  \sum_{\chi\bmod r}^{*}\left|\sum_v\alpha_{a_0v,t}\chi(v)\right|^2 .       \tag{U}
\]

On a dyadic primitive block \(r\asymp B\) use \(\tau(r)\ll_\epsilon B^\epsilon\) **in \(B\)**, not \(A^\epsilon\). The primitive multiplicative large sieve with the usual \(r/\varphi(r)\) weights, and
\[
 \sum_v|\alpha_{a_0v,t}|^2\ll (N/a_0)\tau(a_0)^C L^C ,
\]
bound this block inside (U) by
\[
 \ll_\epsilon L^C\tau(a_0)^C
      \left((N/a_0)^2 B^{-1+\epsilon}
                +(N/a_0) B^{1+\epsilon}\right).
\]
Here the norm bound follows from the fixed divisor envelope on \(U=a_0v\), using \(\tau(a_0v)\le \tau(a_0)\tau(v)\) and the ordinary divisor moments; the \(t\)-unit gate only decreases that norm and is unchanged in the sieve input. Sum the first dyadic term over \(B\ge B_0=L^{C_2}\), and the second over \(B\le Q/a_0\). The ensuing \(a_0\)-sums are bounded by convergent \(\sum\tau(a_0)^C/a_0^3\) and \(\sum\tau(a_0)^C/a_0^{3+\epsilon}\). The aggregate is
\[
 \ll_\epsilon L^C\big(N^2 B_0^{-1+\epsilon}+NQ^{1+\epsilon}\big).
\]
For example \(\epsilon=10^{-4}\) gives \(Q^\epsilon\le A^{.000051}\) eventually while \(Q/N\le A^{-.00015+o(1)}\); this is uniform even at the .000215 representative gap, with room to reserve its dyadic/log slack. It therefore suffices to choose \(C_2\) for arbitrary requested log precision.

For \(1<r\le B_0\) all counted primitive characters are nonprincipal. When \(a_0<Y_{\min}\), \(p\nmid a_0\), so \(a_0\mid a\); fix \(a/a_0\) first. The original \(p\) interval and weights have Siegel–Walfisz with arbitrary log precision, uniformly in such \(r\). The condition \((p,At)=1\) deletes only \(O(L)\) genuine primes at this fixed \(t,A\); \((a,t)=1\) is retained as a gate on \(a\), not moved into the marked sum. Summing the complementary divisors gives an arbitrarily log-small bound relative to \((N/a_0)\tau(a_0)^C L^C\). If \(a_0\ge Y_{\min}\), the crude bound \((N/a_0)\tau(a_0)^C L^C\) in (U) costs \(N^2 Y_{\min}^{-2+o(1)} L^{O(C_2)}\); this follows from the \(a_0^{-3}\) tail and the log-sized primitive conductor sum. Choose the SW precision after \(C_2\). We have proved \({\cal U}(t)\ll_K N^2 L^{-K}\) uniformly at each actual retained \(t\).

## 2. Exact placement in the first variance

Keep the original \(\beta_t\) log-power truncation on its actual coefficient, at the original linear signal **before** positive widening. Its true tail uses \(A-mU\ne0\) (the genuine nontrivial \(U\) is coprime to \(A\)), divisor-level multiplicities on \(n=mU,A-n\), and shifted divisor moments. The center tail uses the unchanged full \(\varphi(\ell t)\) with the harmonic divisor sum. There is no analogous \(\ell\) truncation needed: the actual \((m,\ell)\) coefficient, however irregular, stays outside the square in its usual divisor-moment \(L^2\) norm \(\ll MP L^C\). Use the literal common \(b_0m\equiv A\bmod\ell\) lifted positive square of \(\#417\) §2, then fixed smooth nonnegative majorants for all \(\ell,m\); do not retain an irregular \(\ell\)-mask inside its subsequent signed expansion.

For \(\delta=(t_1,t_2)\le\Delta=L^{C_3}\), set \(j=\ell\delta\), \({\cal L}=\ell[t_1,t_2]\). Combine the four complete-period means on the common unit classes with their exact signs as in \(\#417(3)\). They are the inner product of the **two separately \(t_i\)-unit-restricted** centered vectors at \(j\), times \(M\widehat\psi(0)/{\cal L}\). This continues to hold on the enlarged \(\ell\) where \((\ell,A)>1\): the shared unit label imposes \(\ell\mid U_1-U_2\), \((\delta,A)=1\) gives the additional \(\delta\) after division by \(\ell\), and in the double center the \(z_\ell=\varphi(\ell)/\varphi(\ell/(\ell,A))\) labels satisfy \(z_\ell\varphi({\cal L}/(\ell,A))=\varphi({\cal L})\). Replace the inner product by half the sum of its two true squared norms. For fixed \(\delta,t_1\), \(O(R/\delta)\) choices of \(t_2\) and \(M/{\cal L}\ll M\delta/(P R^2)\) cost \(O(M/(PR))\); then \(O(R/\delta)\) choices of \(t_1\) cost \(O(M/(P\delta))\). For each \(\delta,t_1\) the map \(\ell\mapsto j\) is injective and \(j\ll P\Delta\). Use the **untruncated** (U) and the harmonic \(\delta\)-sum to get \((MN^2/P)L^{-K}\). No bound on \(\tau(\ell)\) or \(\tau(j)\) was retained.

For \(\delta>\Delta\), count the complete true term at fixed \(\ell,\delta,U_1\) with \(O(1+N/(P\delta))\) possibilities for \(U_2\), and use the above \(1/{\cal L}\) weights for the two right copies. This gives relative \(L^C(F^{-1}+\Delta^{-1})\), \(F=N/P\); the centered terms have the additional \(1/\varphi(j)\) and relative \(L^C/\Delta\). In the actual true term (before subtracting its mean), fix \(m,U_1\) and take \(\ell,\delta\) from \(A-mU_1\ne0\) at divisor cost, count \(U_2\) by the same congruence, and dominate the \(t_1,t_2\) choices by \(\tfrac12(\tau(|A-mU_1|)^2+\tau(|A-mU_2|)^2)\). The two absolute counts are exchanged before applying the shifted divisor moment. The same-\(U\) true and mean terms are separately \(L^C/F\); fix its actual common \(m,U\) and take right divisors at divisor cost. These arguments neither retain nor require an \(\ell\)-divisor cutoff.

The double-center error after \(m=(\ell,A)m'\) and unit Möbius expansion is \(\ll_\epsilon N^2 A^\epsilon/P\): the \(\ell\)-dependent multiplicity is \(z_\ell\le(\ell,A)\), whose \(\ell\)-sum is \(O(P\tau(A))\). In the mixed true/center term make the actual substitution \(m=t'm'\), \(t'\mid t_2\) with \(\mu(t')\). Necessarily \((t',\ell t_1)=1\). Its nonzero \(m\)-Poisson terms are exactly the displayed formula immediately after \(m=t'm'\) in \(\#417\) §3, with finite phase \(e_{U_1t'}(-A a\overline{\ell t_1})\) and a smooth real weight. On \(0<|a|\ll_{\log}t'PR/M\), its real \(A a/(U_1t'\ell t_1)\) phase on the \(\ell\) dyad has normalized variation \(L^{O(1)}\) from \(MN\asymp_{\log}A\). Expand the actual \((\ell,U_2)=1\) and \(\ell t_2/\varphi(\ell t_2)\) by divisor progressions, retaining \((\ell,U_1t')=1\); each surviving progression step is a unit mod \(U_1t'\). Now the underlying \(\ell\) majorant is smooth with **no** divisor cutoff. Since \(P<U_1t'\), complete \(\ell\) using Weil at the genuinely possibly composite modulus \(U_1t'\), with \((At_1,U_1t')=1\). The cost per frequency is \(\ll_\epsilon A^\epsilon\sqrt{Nt'}(a,U_1t')^{1/2}\). Sum the nonzero \(a\)-gcd weight by the divisor bound \(H'/d\) for nonzero multiples of \(d\) up to \(H'\), with no spurious \(+1\) when \(H'<d\). Thus, with both \(t_i\) summed and the actual prefactor \(M/(t'P^2R^2)\), the relative cost is \(A^{o(1)}R\sqrt{NR}/M\). Precisely one may use an arbitrarily small fixed positive power on this strict-power error. If the nonzero aperture is empty it contributes nothing; the smooth tails are handled by the Schwartz estimate uniformly. No inequality between the later true/true Fourier width \(H\) and \(R\) was used in any of these preterms.
