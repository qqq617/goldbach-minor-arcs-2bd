# Original \(56\): three exact harmonic neighbors of the doubly active \(D,P_0\) term

**Scope.** The original unprojected \(\#531(1)\) type-56 physical rows only. The three proper-modulus neighbors below are \(O_J(A(\log(2A))^{-J})\), for arbitrary fixed \(J\), **using the written analytic input \(\#573(1)\)** for the one specified fourth moment. No extension of the formal statement of \(\#528\) below \(q=.529\) is used; the necessary lower-range variance is derived here. This does not estimate the genuinely doubly active \(D,P_0\) term, any old reconstructed high table, or the second term of the distinct same-\(Y\) decomposition with common modulus \(DP_0j\).

## 1. Full totient centers, regimes, and genuine weights

Write \(p=P_0,\ n=XYZT,\ c=V\). All true left prime factors are larger than \(p,j\); \(D\) lies strictly between the short \(X\)/composite-\(T\) factors and \(Y,Z\) or prime \(T\). For the composite T check, its factor exponents lie in \([.13938,.30005-.13938]\) up to the original uniform \(o(1)\). Thus \((n,Dpj)=1\), \((V,Dpj)=1\), and \((n,V)\) is left untouched. Let \(D_b(n)=1_{b\mid A-n}-1_{(n,b)=1}/\varphi(b)\). On the original rows,
\[
\begin{aligned}
 D_{VDpj}(n)={}&1_{Vj\mid A-n}
     \left(1_{D\mid q}-\frac1{D-1}\right)
     \left(1_{p\mid q}-\frac1{p-1}\right)\\
 &+\frac{D_{VDj}(n)}{p-1}
   +\frac{D_{Vpj}(n)}{D-1}
   -\frac{D_{Vj}(n)}{(D-1)(p-1)},\qquad q=(A-n)/V.              \tag{1}
\end{aligned}
\]
The first line is zero when its prefactor is zero and only otherwise uses the integer \(q\). This is ordinary inclusion–exclusion: the hit pieces reduce to the full original hit; the three surviving true unit-center pieces combine to
\(-1_{(n,V)=1}/[\varphi(V)\varphi(j)(D-1)(p-1)]\).
Keep the original \(j\)-unit and sign \(\mu(j)\), its original \(pj\) interval, both prime intervals, original \(DV\) interval and \(\log(DV)\), and the same left product and endpoint tests in every term. The suppressed overall minus when writing the original \(\mu(pj)=-\mu(j)\) is common to all terms.

For the \(p\)-harmonic neighbor freeze the true \(p\) with weight \(1/(p-1)\), take \(\ell=Dj,\ U=Y,\ m=XZT\), and \(R=V\). For the \(D\)-harmonic neighbor freeze \(D\) with weight \(1/(D-1)\), take \(\ell=pj,\ U=X,\ m=YZT\). For the double harmonic freeze \(D,p\), take \(\ell=j,\ U=X,\ m=YZT\). Actual \((\ell V,A)=1\) is always retained. Each frozen prime sum of \(1/(p-1)\) or \(1/(D-1)\) is \(O(1)\) over its genuine fixed positive-exponent band, by partial summation of the prime upper bound. Even the elementary all-integer harmonic bound would cost only logs, harmless here. Freeze and dyadize before comparisons. The original right product comparisons (in particular \(DV\) and \(pj\) intervals) separate between \(\ell\) and \(V\), or are internal after a prime is frozen. Use the exact [\(\#306\), §4] finite separation only on these right comparisons and the true right logarithm; \(\mu(j)\) belongs in the exterior \(\ell\) coefficient. The large constituent of \(Dj\) or \(pj\) is unique by size since \(j<A^{.00262+o(1)}\). Fixed log factors may be drawn outside the estimates.

The left marked prime \(U\) is weighted only by one or \(\log U\) on an interval and \((U,A)=1\). Do **not** put a rapidly varying arbitrary Fourier comparison into this prime weight. At fixed left complementary factors (in either original ordered T type), the genuine mother-product cap or a marked-prime comparison is an interval in \(U\), or a bounded union of intervals after deleting finitely many possible coincidences. This follows because each original comparison involving this one prime is a lower or upper bound on an integer power of \(U\) times fixed other factors; the comparison selecting the \(\#531(1)\) cells is already fixed on a cell. Any fixed sign or left log not on \(U\) stays in the exterior sample. Complement product multiplicity is bounded; if necessary split its finitely many factorizations rather than replacing a moving interval by its union.

One can accommodate these moving integer intervals without a loss at the small conductor as follows. Decompose an interval into the disjoint dyadic integer nodes inside it, with at most two at each generation. A bounded union has boundedly many nodes per generation. At a fixed generation, use one Cauchy on \((m,\ell,I)\) over the actual chosen nodes; the sum of the squares of the exterior coefficients is \(O(MP L^{C})\) for \(\ell\asymp P,\,m\asymp M\), by the bounded multiplicities and the genuine log weights. Then enlarge only the **positive** other factor to all nodes \(I\) of that one generation and all \(m\) using a common nonnegative \(\psi(m/M)\ge1\) over the original compact interval. The nodes at that generation are disjoint. The divisor and frequency estimates below may sum over \(I\) by counting each marked \(U\), or each \(U_1,U_2\) in the same \(I\), at most once. The small conductor bound uses uniform endpoint SW and the trivial bound \(\min(|I|,N L^{-B}) L^{O(1)}\), summed in square over disjoint \(I\) (see §2). This keeps exact integer endpoints, costs only logs over generations, and allows the true prime weights for SW. Conversely, arbitrary jointly varying other coefficients which cannot be placed by this original separation are not covered.

In what follows \(M N\asymp_{\log} A,\ \ell\asymp P,\ U\asymp N,\ V\asymp R\). Always \((U,\ell V)=1\), as \(U\) is a genuine prime larger than all prime factors of \(\ell\) and distinct from \(V\). For the reduced neighbors \(\ell<U\) by a fixed power. \(V\) is larger than \(U\), and is coprime to \(\ell\). No \(V\)-unit is assumed for the actual \(m\). The mother-product support is away from \(n=A\) as in the original comparison.

## 2. Exact center conversion and complete short-column part

Use the zero-mean additive function \(B_V(w)=1_{V\mid w}-1/V\). For each reduced neighbor separately,
\[
 D_{\ell V}(mU)=
   1_{\ell\mid A-mU}B_V((A-mU)/\ell)
   +\frac{D_\ell(mU)}{V}
   +\frac{1_{(m,\ell)=1}}{\varphi(\ell)}
         \frac{B_V(m)}{V-1}.                                  \tag{2}
\]
This identity includes the factor \(1/\varphi(\ell)\) in the last term. Indeed the center coefficients there combine by
\(-1/V +(1_{V\mid m}-1/V)/(V-1)=-1_{V\nmid m}/(V-1)\).
This gives the original full unit center, including when \(V\mid m\).

Sum the last term of (2) on the original physical weights, before Cauchy. At fixed \(m>0,\ell\), the number of \(V\mid m\) is divisor-level, and \(\sum_{V\asymp R}1/[V(V-1)]\ll 1/R\). Hence this term is \(O_*(A/R)\) after \(\sum_{\ell\asymp P}1/\varphi(\ell)\ll L^{O(1)}\), the true normalized left support and its logarithms. Here and below \(O_*\) may absorb arbitrarily small fixed powers only in estimates with a strict fixed power gap.

For the middle term there is an ordinary full-period variance using \(M/P\) power-large. At fixed retained \(\ell\), only unit \(m\bmod\ell\) contribute, and \(m\mapsto A\bar m\) permutes those classes. With \(a_U\) the true prime weight on \(I\), set
\[
 W_{\ell,I}=\sum_{x\bmod\ell}^{*}
       \left|\sum_{U\equiv x\,(\ell)}a_U
               -\frac{\sum_U a_U}{\varphi(\ell)}\right|^2
       =\frac1{\varphi(\ell)}
           \sum_{\chi\bmod\ell,\,\chi\ne 1}
               \left|\sum_U a_U\chi(U)\right|^2 .
\]
Smooth Poisson yields \((M/\ell)\widehat\psi(0)W_{\ell,I}\) up to arbitrarily small error. This is valid for any integer \(\ell\), including \(\ell=1\) where it is zero exactly. Since \(P<N\) by a fixed power, prime \(U>\ell\) is automatically prime to every \(\ell\); a character induced from \(d\mid\ell\) has exactly its primitive character values at all sampled \(U\). The total weight of moduli inducing a given character of conductor \(d\) is \(\ll L^{O(1)}/d\). For large \(d\asymp K\), the multiplicative large sieve bounds the contribution by \(\ll L^{O(1)}(K+N/K)\sum_{I,U}|a_U|^2\); the sum of these energies over the disjoint nodes is \(\ll NL^{O(1)}\). For \(1<d\le L^{B}\), uniform ordinary Siegel–Walfisz on the true prime interval, partial summation for the original log, and deletion of at most \(O(L)\) primes dividing \(A\) give \(|\sum_U a_U\chi(U)|\ll_K N L^{-K}\) for arbitrary \(K\), uniformly in its interval endpoints. Combining with \(O(|I|L^{O(1)})\), squared sum over the disjoint \(I\)'s is \(O_K(N^2 L^{-K})\), for arbitrary changed \(K\). Choose \(B\) and then \(K\) sufficiently large. Thus \(\sum_{\ell,I}W_{\ell,I}\ll_J N^2L^{-J}\). The \(\sum_V \beta_V/V\) middle-term coefficient of (2) is at most logarithmic and can be left outside the variance; if it depends on \(\ell\), it is handled before enlargement. The exterior Cauchy then proves \(O_J(A L^{-J})\).

## 3. First term of (2): complete-period arms and same marks

The positive enlarged variance to bound is the \((\ell,m,I)\) sum of
\[
 \psi(m/M)\left|\sum_{U\in I}a_U 1_{\ell\mid A-mU}
                \sum_V\beta_V B_V((A-mU)/\ell)\right|^2 .
\]
Its power-saving target is \(M N^2/P\). Two genuine marked primes \(u,d\) in an expanded row have \(u\equiv d\pmod\ell\) since \(m\) is \(\ell\)-unit; otherwise there is no row. On this shared progression \(m=m_0+\ell z\), the two quotient forms are affine functions of \(z\), with slopes \(-u,-d\). At distinct primes \(s,r\), both slopes are units, and by CRT the two \(B_s,B_r\) have product mean zero on their **actual** common period \(sr\), before any norm. At \(s=r\) and \(u\ne d\), simultaneous hits are impossible: \(\ell r\mid u-d\) would be required, but \(\ell r>N\) by a fixed power. Thus the local finite mean is \(-1/r^2\), including the two individual hits and the center. All its nonzero modes are negligible because \(M/(\ell r)\) is power-large. Counting \(\ell\mid u-d\) for this nonzero difference gives divisor multiplicity, so this same-\(V\), distinct-\(U\) contribution is \(O_*(M N^2/(P R))\).

For \(u=d\), the same-prime diagonal and the signed distinct-prime estimate of the [same-\(Y\) variance calculation] apply at fixed \(\ell,u\), or all modes vanish directly whenever \(P R^2/M\) is power-small. The result is \(O_*(M/P)\) per row. Only the local same-\(u\) calculation is invoked when \(\ell<N\); there is no uniqueness across the full \(U\) sum here. The sum over \(\ell,u,I\) is \(O_*(MN)\), giving \(P/N\) relative to the variance target.

For the \(D\)-harmonic and double-harmonic neighbors there are no non-negligible frequencies left: the **whole** period \(\ell s r\) is shorter than \(M\) by a fixed power. Mixed and double-center periods divide it. This proves both neighbors of these types without the fourth moment.

## 4. Literal \(p\)-harmonic distinct-prime nonzero chart

For the \(p\)-harmonic \(\ell=Dj\) row only, let \(u\ne d,\ s\ne r\). Treat \(u>d\) first; the other orientation exchanges the two copies and conjugates the weights. Write \(g=(u-d)/\ell>0\), \(F=N/P\), \(H=P R^2/M\). Because \(P R/M\) is power-small, the mixed terms in the expansion of \(B_s(q_u)B_r(q_d)\) have negligible nonzero frequencies, and their zero modes exactly remove the \(h=0\) hit–hit term by §3. The unique surviving hit–hit CRT class modulo \(\ell s r\) can be represented by
\[
       m_*=A(1+\ell g s i)/u,\qquad i=(ds)^{-1}\pmod{ur}.
\]
Indeed the numerator is \(0\bmod u\) before division since \(\ell g=u-d\); multiplying by \(u\) gives the first hit, and
\[
        m_*d-A=A\ell g(ds i-1)/u
\]
is a multiple of \(\ell r\). The exact nonzero Poisson phase, with prefactor \(M/(\ell r s)\), is
\[
 e\bigl(Ah/(u\ell r s)\bigr)\;
          e_{ur}\bigl(Agh\,\overline{ds}\bigr),\qquad
    0<|h|\ll_* H .                                             \tag{3}
\]
Distinct true \(r,s\) and \(u,d\) give every inverse in (3); since \(u,d\) are \(Y\)-primes and \(r,s\) are in the strictly larger \(V\)-band, there are no extra cross prime coincidences. The \(s=r\) exclusion is exactly the prime part of \((s,ur)=1\); the \(s=u\) exclusion in that condition is automatic by scale. Smooth physical cutoffs in \(\ell,r,s,u\) and in \(h/H\) separate the prefactor, the smooth hat and the real chirp before the inverse moment. The chirp and its real derivatives cost only powers of \(1+A/(NM)\ll L^{O(1)}\) times \(1+|h|/H\) factors; Schwartz decay of the Poisson hat repays any fixed such factors. For example smooth periodic Fourier separation over the fixed compact boxes with two derivatives per argument gives a bounded integrated product norm up to logs. Truncate at \(H A^\varepsilon\), say for a sufficiently small fixed \(\varepsilon\), and use arbitrary decay for the tails. A fixed retained mode leaves a common bounded coefficient in **both** \(s,h\), independent of \(c,x\). The \(r\)-weight and all other original coefficients are outside this inverse sum.

At \(c=ur,\ x=Ag\bar d\bmod c\), \(x\) is a unit since \(A,d,g\) are each units: \(0<g\ll F<\min(u,r)\). The number of actual outer \((\ell,u,d,r)\) positions is \(O_*(N^2 R)\) by divisors of nonzero \(u-d\). Each \(c,x\) has at most a bounded number of positions: \(c\) recovers \(u,r\) from their distinct genuine size bands, and comparing two resulting \(g/d\) gives a determinant divisible by \(ur\) of absolute size \(O(FN)<ur\) by a fixed power. The determinant is then zero, both fractions are reduced (\(d\) genuine prime \(>g\)), and \(\ell=(u-d)/g\) is recovered. There is no formal uniformity claim for arbitrary integer replacements of these true samples. Since the nodes \(I\) of a generation are disjoint, an admissible pair \(u,d\) in the same node occurs at most once in this count.

Use the written [\(\#573(1)\)] with moment order \(m=2\), equal tables of denominator size \(R\), digit size \(H\) (allowing the stated soft cap), \(C\asymp NR\), unit \(x\) and the genuine mode coefficients above. \(H<R\) and \(R^3H<C^2\) with room. Its fourth moment is \(O_*(C^2(RH)^2)\). By Hölder on the actual recovered samples,
\[
 \frac{1}{N^2 R^2}\sum_{\ell,u,d,r}
  \left|\sum_{\substack{s\asymp R\\(s,c)=1}}\sum_{h\ne0}
       b(s,h)e_c(hx\bar s)\right|
          \ll_* \frac{H^{1/2}}{R^{1/4}} .                        \tag{4}
\]
Restoring \(M/(P R^2)\) proves the same saving relative to \(M N^2/P\). This is the only non-elementary inverse-moment input beyond ordinary prime SW and large sieve. Its published analytic chain is a written input, not a Lean certification or an independent validation of all its sources.

## 5. Numerical frame and exact remaining term

For the \(p\)-harmonic estimates use
\[
 p_{\ell}=d+a,\quad r=\pi-d,\quad \nu=y,\quad m_*=1-y,\quad
 f=\nu-p_{\ell},\quad h=p_{\ell}+2r-m_*,
\]
where \(a=\log_A j\in[0,.00262]\); these are scale exponents, not new integer variables. The containing bounds of \(\#531(1)\) give
\[
\begin{array}{c|r}
 f_{\min}&.057270\\
 (p_{\ell}+r-m_*)_{\max}&-.237330\\
 h_{\min},\,h_{\max}&.059790,\ .062855\\
 (h-y/2)_{\max}&-.067170\\
 (r+h-2y)_{\max}&-.156960\\
 (h/2-r/4)_{\max}&-.04361875 .
\end{array}
\]
In the \(D\)-harmonic row \(p_{\ell}=\eta,\ \nu=x,\ r=\pi-d\), so \(P/N\le A^{-.087450+o(1)}\) and \(PR^2/M\le A^{-.187080+o(1)}\); the double-harmonic case is only shorter. All \(\ell r>N\) inequalities and the distinct \(U,V\) size conditions follow even from the containing corners. The real scales are unchanged on all true ordered \(T\) branches. The exterior coefficient logs, finite comparison modes, interval generations and physical scales can all be summed by choosing the initial \(J\) larger. There is fixed power room whenever \(O_*\) was used.

Finally one may replace \(1/(D-1),1/(p-1)\) by \(1/D,1/p\) in the first line of (1) at an independent fixed-power loss on the whole unmasked original parent. The difference of one constant is \(1/[D(D-1)]\) or \(1/[p(p-1)]\); sum that prime with its absolute harmonic-square weight. For a fixed original positive nonzero \(A-n\), the other prime if active, and \(V,j\), have only divisor-level choices; if the other prime is harmonic, its sum is at most logarithmic. This gives \(O_*(A^{1-\min(d_{\min},\log_A p_{\min})})\) using the same \(Vj\)-hit. No masked post-square transfer is claimed. Thus the genuinely active remaining raw piece is exactly the \(q\)-integer sum with its actual \(D\)- and \(p\)-nonzero additive factors \(c_D(q)/D\) and \(c_p(q)/p\) and the original signed \(j\)-weight, up to these proved tiny neighbors. Its weighted AP or signed covariance is still unproved.

[\(\#531(1)\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/531-only-one-right-pair-in-the-first-box.md
[\(\#306\), §4]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/306-three-right-groups-in-the-high-range.md
[\(\#573(1)\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/573-even-moments-for-integer-denominators.md
[same-\(Y\) variance calculation]: first-box-original-conditioned-same-y-distinct-v.md

[Finite checker](check-first-box-original-double-active-d-p0-harmonic-arms.py): 3,960 exact full-totient inclusions, 9,918 reduced center identities, 348 CRT hit classes and zero means, 8,004 signed phases, and 32 exact corners. This does not check the analytic moment or its external assumptions.
