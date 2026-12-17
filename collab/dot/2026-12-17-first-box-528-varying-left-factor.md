# First-box #528 with a genuinely varying small left factor

Status: an independent pre-variance extension of #528, and one strict row in a left Vaughan expansion of the original first-box 56 term (also available after the independent right Type I rerun of 20ac755e). This treats a varying bounded integer factor in the marked short product; it is not the rerun with that factor fixed outside the square. Small, balanced and other uncovered left Vaughan rows remain. The result does not estimate the dense signed right Gram of an earlier comparison or close the frozen proposition.

## 1. Scope and retained first variance

In #528 use the same variables and scales \(m\asymp M,\ \ell\asymp P,\ t\asymp S,\ U\asymp N,\ MN\asymp_{\log} A\), with the strict conditions
\[
 q=\log_A(PS)\in[.529,.6015],\quad
 F=N/P,\ H=L^{O(1)}PS^2/M,\quad
 f=\log_A F>0,\quad 2\log_A H<\log_A S,\quad 3\log_A H<2\log_A N
\]
at fixed power margins, \(L=\log(2A)\). Instead of a product with only large prime factors, allow
\[
 \alpha_U=\sum_{p a=U} w(p) z(a)
\]
where \(p\asymp Y\ge A^\kappa\) is a genuine marked prime for a fixed \(\kappa>0\), \((p a,A)=1\), \(a\) varies in an independent dyadic box, and \(z(a)\) has a fixed divisor/log-power envelope. The mark \(w(p)\) consists of an interval indicator, the original usual log factors, and smooth modes of log-power normalized variation, so Siegel–Walfisz applies with arbitrary log precision to its nonprincipal short-conductor sums. One may also allow an interval depending on \(a\), with the same uniform variation bound; for the application all non-endpoint modes on the mark are independent. Use the original arbitrary allowed bounded divisor-weighted \((m,\ell)\) column and independent \(t\) column. Full \(\varphi(\ell t)\), not a product of separate Euler factors, stays in the center.

Use the same lifted nonnegative first variance, complete-period four terms, and mixed/double-center treatment of #417 §§2–3 and #528 §2. The two places that need changes are the small-\(\delta\) complete-period unit variance (do **not** discard \((U,t)=1\)) and the true offzero CRT chart when the two \(U\)'s have a common factor. To impose a log-power \(\tau(\ell)\) cutoff, delete its tail **in the original linear sum**, along with the existing \(t\) tail. In the true term each \(n=mU\) has divisor-weighted multiplicity, and every \(\ell,t\) in it divides \(A-n\ne0\); \(n=A\) is impossible because the actual marked prime is coprime to \(A\). Insert an arbitrarily high fixed power of the truncation parameter and use the shifted divisor moments on \(n,A-n\). For the center use \(\sum_{\ell,t}\tau(\ell t)^{O(1)}/\varphi(\ell t)\ll L^{O(1)}\). This is why the same true \(\ell\) mask is a bounded weight in the lifted variance; it is not silently imposed after an unrestricted positive enlargement. Large \(\delta=(t_1,t_2)\), the same-\(U\) term, and the mixed/double-center period errors have the original bounds of #417 §3 (only the divisor envelopes, \(A-n\ne0\), the units and \(f>0\) are used there; the mixed Weil bound accepts composite \(U_1t'\)). The divisor-envelope bounds on \(\alpha_U\) and on \(\lambda_{m,\ell}\) continue to hold.

## 2. Exact fixed-right-gate complete period

For each **fixed** integer \(t\asymp S\), let \(\alpha_{U,t}=\alpha_U{\bf1}_{(U,t)=1}\). For \(Q\ll P L^{C_0}\) bound the sum over \(j\le Q,\ \tau(j)\le L^{C_1}\) of its centered squared norm on the **units** modulo \(j\). Its exact character formula is \(1/\varphi(j)\) times the sum over nonprincipal characters modulo \(j\) of the squared twisted \(\alpha_{U,t}\) sum. If \(r>1\) is the primitive conductor, the induced character extension on all integers is \(\chi^*(U){\bf1}_{(U,j)=1}\). Use
\[
 \sum_U \alpha_{U,t}\chi_j(U)
 =\sum_{\substack{a_0\mid j\\(a_0,r)=1}}
       \mu(a_0)\chi^*(a_0)
       \sum_v\alpha_{a_0v,t}\chi^*(v).
\]
By Cauchy the number of terms is at most the retained \(L^{C_1}\). At fixed \(a_0,r\) the possible \(j=rk\) have \(a_0\mid k\), and
\(\sum_{k\le Q/r,\ a_0\mid k}1/\varphi(rk)\ll L^{O(1)}/(a_0\varphi(r))\)
by \(\varphi(rk)\ge\varphi(r)\varphi(k)\) and the harmonic bound for \(1/\varphi(k)\). One is led to
\[
 \ll L^{O(1)}\sum_{a_0\le Q}\frac1{a_0}
    \sum_{1<r\le Q/a_0}\frac1{\varphi(r)}
     \sum_{\chi\bmod r}^{*}\left|\sum_v\alpha_{a_0 v,t}\chi(v)\right|^2. \tag{1}
\]
The standard primitive multiplicative large sieve on dyadic \(r\ge L^{C_2}\), with
\(\sum_v|\alpha_{a_0v,t}|^2\ll (N/a_0)\tau(a_0)^{O(1)}L^{O(1)}\),
bounds this part by \(L^{O(1)}(N^2/L^{C_2}+NQ)\): sum the \(a_0^{-3}\tau(a_0)^{O(1)}\) moments. This is uniform in \(t\); in particular the same \(t\) gates were never erased on different \(r\) rows.

For the remaining small \(r\), if \(a_0<Y_{\min}\) (the bottom of the marked prime interval) then \(p\nmid a_0\), so \(a_0\mid a\). The marked sum is a nonprincipal prime sum in the actual \(p\) interval, with the same mark; deleting \(p\mid At\) removes only \(O(L)\) primes. Siegel–Walfisz, then summing \(a/a_0\) with its fixed divisor weights, gives arbitrary log saving relative to \(N/a_0\) times \(\tau(a_0)^{O(1)}\). For \(a_0\ge Y_{\min}\), use the crude \(O((N/a_0)\tau(a_0)^{O(1)}L^{O(1)})\) bound in (1). Its tail has \(A^{-2\kappa+o(1)}\) after the \(a_0^{-3}\) sum, absorbing the log-sized small conductor count. The SW precision is chosen after \(C_2\). Thus each fixed \(t\) has unit variance \(O_K(N^2L^{-K})\), uniformly in the genuine retained \(t\) gates.

In the small \(\delta=(t_1,t_2)\) signed complete period of #417 (3), use the inner product of the two centered **already restricted** unit-class vectors at \(j=\ell\delta\). Bound it by half the sum of their squared norms. For fixed \(\delta,t_1\), the possible \(t_2\) are \(O(S/\delta)\) and \(M/\mathcal L\ll M\delta/(PS^2)\), \(\mathcal L=\ell[t_1,t_2]\). Summing \(t_2\) and then \(t_1\) costs \(O(M/(P\delta))\); the \(\ell\)-sum is precisely over a subset of the \(j\) tested in (1) (\(\tau(j)\le L^{C_1}\) after the actual cutoff). The \(\delta\)-sum is harmonic. Hence this part is \(O_K((MN^2/P)L^{-K})\) in the original first-variance units; no extra right length is lost.

## 3. The offzero chart with an actual common left factor

In a true nonzero \(U_1>U_2\) pair write
\[
 U_1=b u,\quad U_2=b d,\quad (u,d)=1,\quad t_1=\delta s,\quad t_2=\delta R,\quad
 U_1-U_2=\ell\delta g,\quad g=b g',\quad\mathcal L=\ell\delta sR.
\]
Indeed \(b=(U_1,U_2)\) is coprime to \(\ell\delta sR\), since the original two individual unit conditions are retained. No \((b,u d)=1\) assumption is made. Put \(c=b uR\), and split \(b=b_0 b_1\), where \(b_0\) is the full part of \(b\) supported on primes dividing \(uR\). Choose \(w\bmod c\) by
\[
 w\equiv\bar d\pmod{b_0 uR},\qquad w\equiv0\pmod{b_1}.
\]
This is legitimate: \((d,uR)=1\), and \(s\) is a unit modulo \(c\) by the true right and left gates. Choose any lift \(i=w\bar s\bmod c\). Then \(i\equiv\overline{ds}\pmod{uR}\), and
\[
 m'_0=\frac{A(1+\ell\delta g'si)}u
\]
is an integer representing the solution for \(m'=b m\) modulo \(\mathcal L\). For the first congruence multiply it by \(u\); for the second use \(m'_0 d-A=A\ell\delta g'(ds i-1)/u\). Since \(si\equiv w\pmod{bu}\), \(m'_0\bmod b\) does not depend on \(s\). With
\[
 J_0=-m'_0\overline{\ell\delta R}\pmod b,\quad
 j\equiv J_0\bar s\pmod b,\quad m_0=(m'_0+\mathcal L j)/b,\quad
 x\equiv A g' w+uR J_0\pmod c
\]
(the mod-1 correction is vacuous), \(m_0\) is an integer in the actual solution class. The phase, including its real term, is exactly
\[
 \boxed{\quad e_{\mathcal L}(h m_0)=
      e\!\left(\frac{A h}{U_1\mathcal L}\right)\,
      e_c(h x\bar s).\quad}                                          \tag{2}
\]
The choice of lift of \(i\) changes \(m'_0\) by a multiple of \(b\mathcal L\), and changing \(j\) by \(b\) changes \(m_0\) by \(\mathcal L\), so (2) is independent of both representatives. Crucially \(c,x\) do not depend on the inner right \(s\). Hence the same common arch separation of #528 §2 / #476 §2 is legitimate, with the original \(h\)-range and \(U_1\) in the real arch. The right \(s\) condition remains exactly its original unit condition at \(c\). There is no arbitrary \(s\)-dependent mask moved through a signed norm.

Put \(\rho=(x,c)\). Since modulo \(uR\), \(x=A g'\bar d\), \((A,uR)=1\), and \((u,g')=1\) by the primitive difference, one has
\[
             \rho\mid b(g',R),\qquad \rho\mid g.
\]
For fixed \(c,x\), factor \(c\) into \(b,u,R\) at divisor cost; the reduced fraction \(g'/d\bmod uR\) is known. The primitive pair \((g',d)=1\) is unique by the cross-height \(O(FN/b^2)\ll uR\), since \(F\ll S\). Then \(\ell,\delta\) are divisor-level choices from \(u-d=\ell\delta g'\). The original \(\alpha_{U_i}\) multiplicities remain divisor-level. Thus the actual sample injection needed for the right moment changes only by divisor powers.

For the shell \(\rho\asymp B\), first fix \(b,U_1,U_2\), with \(O((N/b)^2)\) pairs as \(b\le g\ll F\ll N\). The necessary \(g\mid U_1-U_2,\ \rho\mid g\) give only divisor-level choices, and \(R\asymp S/\delta\) is a multiple of \(\rho/(\rho,b)\). Since \(\rho\le g\ll F\ll S/\delta\), its count is \(O(Sb/B)\). Summing \(b\) costs only a harmonic factor. This gives the genuine \(O_*(N^2S/B)\) sample bound on the **whole** \(\rho\)-dyad, not a bound per integer \(\rho\) followed by another factor \(B\). The symbols \(O_*\) here allow small powers only in strict-power-saving terms.

For fixed \(\rho\), reduce \(c,x\) by \(\rho\) with the common extra right coefficient gate \((s,\rho)=1\), and apply #573 §1 with moment order 2, including arbitrary bounded integer denominator weights. The table sizes \(S,H\) can be used up to the inherited log factors. Summing this positive fourth over \(\rho\asymp B\) gives the same
\[
          \ll_* (N^2 S^2/B+B S^3 H)(S H)^2
\]
as #528 (3). Hölder with the actual \(N^2 S/B\) count and divisor-level injection yields relative fourth powers \(H^2/(B^4 S)+H^3/(B^2 N^2)\). Both are strict on the stated margins. The original \(m,\ell\) Cauchy, \(M/(PS^2)\) prefactor and centered complete period are unchanged. This proves the marked-factor extension in §1 within the same written moment inputs.

## 4. A covered genuine pre-variance row, not all left decompositions

In the original first-box 56 term use \(L\)-precision Vaughan on a genuine **left** prime, for instance \(X\), or \(T\) on its genuine prime branch. Replace its prime indicator by \(\Lambda(W)/\log W\), \(W=X\) or \(T\). Proper powers contribute \(O_*(A/\sqrt{W_*})\) in each physical \(W\)-box: with \(W=p^k\) fixed, the original other left product is \(O(A/W)\) integers with divisor-level multiplicity; on the true side the remaining right labels divide \(A-n\ne0\), and on the centered side use the original harmonic \(\varphi\) denominators. All left and right units at \(A\) and original log weights remain. Apply the exact signed Vaughan identity as in 20ac755e §2 to **this** \(W\). Only its Type II product can have a chosen factor \(a\asymp A^\omega\) with \(\omega\in[.003200,.027200]\) when its two Vaughan cutoffs are \(A^{.001}\). In that term \(W=a n_1\); the \(\mu(a){\bf1}_{a>A^{.001}}\) belongs to the varying \(a\) weight, and \(\sum_{v\mid n_1,\ v>A^{.001}}\Lambda(v)\) stays on the complementary \(m\) column. The expansion orders and parent widths are unchanged; do not relabel one factor with the other's arithmetic weight. If desired define the row by the specified Vaughan factor \(a\) only, not by the existence of either factor in the range.

Use \(U=Y a\), mark the genuine prime \(Y\), and use \(\ell=D e\) and \(s=V\) in the original 56 term. In the independent right small-divisor Type I rerun \(V=a_{\mathrm R} n_{\mathrm R}\), take instead \(\ell=D e a_{\mathrm R}\), \(s=n_{\mathrm R}\); the original \(\mu(e)\), right divisor sign, full center and \((V,A)=1\) are unchanged. The cutoff on \(a_{\mathrm R}\) and coefficients of the right Vaughan terms are exactly those of 20ac755e/975fd6ee. Factors in \(\ell\) simply remain in the allowed \((m,\ell)\) column; the marked \(Y\) does not see their modes.

Do the parent \(a n_1\), right product, and all independent original comparisons by the same exact 306 §4 separation; they do not modulate \(Y\) through those factor boundaries. The global left-product endpoint can instead be separated with a log-width transition without losing the original sharp result: the affected \(O(A L^{-B})\) mother integers cost \(O(A L^{-B/2+O(1)})\) by Cauchy and ordinary shifted divisor moments, with \(n=A\) impossible, and the center uses the same harmonic denominator bound. Choose \(B\) for the desired precision. Compact smooth separation in \(\log(mU/A)\) has log-power derivatives and may be truncated at a sufficiently large fixed power of \(L\); the resulting \(Y^{i\xi}\) modes have log-power total variation, so §2's mark assumption still holds. Original log factors are either on their actual product label or separated by the same modes. This treatment does not assume that arbitrary high modes of an exact rounded left-product comparison preserve SW.

Use the common enclosing frame \(y\in[.25995,.26005]\), \(q\in[.5624,.5625]\), \(p=\log_A P\in[.262265,.26306]\), large enough also for the stated right rerun, and set \(\nu=y+\omega,\ f=\nu-p,\ h=2q+f-1,\ \sigma=q-p\). The exact affine corners give
\[
       \min f=.000090,\qquad
       \max(2h-\sigma)=-.000265,\qquad
       \max(3h-2\nu)=-.124545.
\]
As usual actual dyadic endpoints are unchanged with \(o(1)\) slack accounted for inside these margins. This pays a strict, actual signed pre-variance Vaughan coefficient row. In particular balanced factors of \(T\) near \(.15+.15\), the smallest left Type I factors, and all unspecified complementary assignments are **not** covered by this plan. No earlier signed right Gram is trimmed by this result.

[Finite CRT, divisor and exact rational corner checker](check-first-box-528-varying-left-factor.py).
