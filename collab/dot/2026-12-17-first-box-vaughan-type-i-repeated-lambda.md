# Smooth-long Type I, U=Z: repeated right residues in the short-left-strip fourth moment

Status: a paid subbound in an **independent** short-\(\ell\) row-strip criterion for the actual small-divisor Type I component of the pre-variance Vaughan reduction (published \(\texttt{20ac755e}\), clarification \(\texttt{975fd6ee}\)). The remaining four-distinct-\(\lambda\) term below is still open. No signed-subset assertion after an earlier Cauchy, no transfer to the U=Y common-digit operator or ordinary-y chart, and no frozen theorem is claimed.

## 1. Exact parameters, modes and the unit chart

Use genuine \(U=Z\asymp N\), the actual \(\ell=D e a_0\asymp P\), and right inner smooth integer \(n=V_{\rm original}/a_0\asymp V\), \(a_0<A^{.0005}\). Both right copies are the same actual Type I integer long column; \(a_0\) is the small divisor label, not a digit. Split \(a_0\) only into dyadic length boxes and separate the original \(a_0 n\) parent windows in common modes before first variance. This puts the genuine signed \(\mu(a_0)\), the original \(e\) label and \(\mu(e)\), and their factorization multiplicity into the allowed joint \((m,\ell)\) weight; they are not replaced by smooth positive coefficients in the original linear sum. The usual positive first square, complete period and true/mixed/full center algebra are those of #417, as used by #528 (only its common first-variance reductions are used, not its failed endpoint inequality). Its truncations can keep \(\tau\) of each right label to fixed log powers, with the same actual divisor-tail cost. Original units \((D V_{\rm original} e,A)=1\) are kept in the right factors.

Put \(F=N/P,\ H=PV^2/M,\ C=NV\), writing central powers only and absorbing the standard log-power enlargements and fixed smooth-mode sums. For a fixed \(\delta\le L^{C_1}\) in the lifted early variance, set \(u-d_0=\ell\delta g>0\), retain the true left primes \(u,d_0\asymp N\), and write the two right reduced labels as \(r,s\asymp V\) with \((ur,d_0s)=1\). As in #528 the exact reciprocal expansion uses
\[
 T(c,x)=\sum_{\substack{s\asymp V\\(s,c)=1}}\ \sum_{0\ne h\ll H}
             z_{s,h}\,e_c(xh\bar s).
\]
Here \(z_{s,h}\) is common in \(u,\ell,g\) after the standard smooth separation, and may depend on fixed \(r,\delta\) and the chosen common mode. Bounds \(|z_{s,h}|\ll_*\!1\) and the usual Fourier truncations are sufficient. Polynomial-height divisor bounds and arbitrarily small power losses are denoted \(\ll_*\). Keep the signed outer coefficient until the actual Cauchy; the row-strip estimate below is on the corresponding positive square.

Delete the original raw linear box \(u\mid r\) by the original count before CRT: \(\#\{r\asymp V:u\mid r\}\ll V/N\) since \(V/N\) is a positive power; there are \(O_*(N^2)\) allowed \((u,d_0,\ell,g)\) and an absolute \(O_*(VH)\) inner sum. Its relative cost to \(C^2\) is at most \(H/N\), before logarithmic profile losses. This uses no positive claim on an arbitrary off-diagonal mask.

Now fix \(\rho=(g,r)\), write \(r=\rho R,\ g=\rho g_1,\ c=uR,\ x=A g_1\bar d_0\bmod c\). Then \(u\) and \(R\) are coprime, \(x\) is a unit, \(R\asymp V/\rho\), \(\rho\ll F\), and
\[
 x_u=-A\,\overline{\ell\delta\rho}\pmod u,\qquad
 x_R=A g_1\bar d_0\bmod R.                                        \tag{1}
\]
The full actual \(x_R\) mask uses \(d_0=u-\ell\delta\rho g_1\), \(0<g_1\ll F/\rho\); retain all original unit conditions, with any bounded mode weights. At fixed \(u,\ell,R\), the map \(g_1\mapsto x_R\) is injective among actual units: equality implies \(u(g_1-g_1')\equiv0\bmod R\), then integer equality since \(F/\rho\ll R\). For fixed \(u\) the short \(x_u\) sample in (1) is injective as a function of the actual integer \(\ell\) in its interval (up to the original divisor-level labels already grouped), since \(P\ll N\). These use no primality of \(R\); all bounds below allow composite smooth long labels and square factors subject to the earlier divisor tail cutoff.

There are \(O_*(N^2 V/\rho^2)\) actual samples for one \(\rho\), by counting \(u,\ell,g_1,R\) with \(d_0\) determined. In the original Cauchy the positive square \(W_\rho=\sum_{\rm sample}|T(c,x)|^2\) is multiplied by this count: \(|\mathcal R_\rho|\ll_*(N\sqrt V/\rho)\sqrt{W_\rho}\). Thus \(W_\rho\ll_*\!N^2V^3 A^{-\eta}\) uniformly gives \(\mathcal R_\rho/C^2\ll_*\!\rho^{-1}A^{-\eta/2}\); the sum over exact \(\rho\) is harmonic. Fixed \(\delta\) profiles are the actual lifted ones and at most fixed log powers in all displayed scales.

## 2. Exact row-strip sufficient correlation and wraps

For each \(\lambda\bmod R\), use its least nonnegative representative \([\lambda]_R\). In the associated one-column sum use the **actual residue** \(h\bar s\equiv\lambda\bmod R\) and set \(k=(h-[\lambda]_R s)/R\). Define
\[
 L_{u,R,\ell,\lambda}
     =\sum_{\substack{s,h:\,(s,uR)=1\\ h\bar s\equiv\lambda\ (R)}}
       z_{s,h}\,e_u(x_u k\bar s),\qquad
 \widetilde L_\lambda=e_u(x_u[\lambda]_R\bar R)L_\lambda .        \tag{2}
\]
Then \(T(c,x)=\sum_{\lambda\bmod R}\widetilde L_\lambda e_R(x_R\bar u\lambda)\), by CRT and \(h=[\lambda]_R s+Rk\). Consequently the exact convolution is
\[
 P_\mu=\sum_{\lambda\bmod R}
                   \widetilde L_\lambda\overline{\widetilde L_{\lambda-\mu}},
 \qquad |T(c,x)|^2=\sum_{\mu\bmod R} P_\mu\, e_R(x_R\bar u\mu).
                                                                    \tag{3}
\]
The tildes keep the representative wraps. If one instead factors out \(e_u(x_u[\mu]_R\bar R)\), each summand of \(P_\mu\) has the exact extra phase
\(e_u(x_u([\lambda]_R-[\lambda-\mu]_R-[\mu]_R)/R)\); it must not be dropped in the eventual signed correlation.

Let \(G_{u,R,\ell}(\mu)\) sum \(e_R(x_R\bar u\mu)\) over the actual permitted \(g_1\)'s with their bounded mode weights. Parseval and the preceding injectivity give
\[
 \sum_{R,u,\ell,\mu}|G(\mu)|^2\ll_* N^2 V^2/\rho^3 .              \tag{4}
\]
For example, at each actual \(u,\ell,R\) the bound is \(R\,O_*(F/\rho)\), followed by \(O(NP)\) \(u,\ell\) and \(O(V/\rho)\) \(R\). Thus an actual right-strip sufficient input for the \(\mu\ne0\) contribution to \(W_\rho\) is
\[
 \sum_{R,u,\ell,\mu\ne0}|P_\mu|^2\ \ll_*\ NP V^3 H^2/\rho .       \tag{5}
\]
Indeed Cauchy by (4), divided by \(N^2V^3\), gives \(H/(\sqrt{V F}\rho^2)\). Its worst power exponent before the factor \(\rho^{-2}\) is
\(\tfrac32q+\tfrac12 n-1\le-.011225\), where \(n=\log_A N\). The known unconditional-in-\(\ell\)-support #573 complete fourth gives instead the \(N/P\) loss on the right of (5); that larger bound does not suffice. We do not assert (5) for the remaining four-distinct sector.

## 3. The actual one-column zero-difference and off-diagonal L² bound

Let \(F_0(u,R,\ell)=P_0=\sum_\lambda |L_\lambda|^2\). Here \(F_0\) is a table, not the small-parameter length \(F=N/P\). Expanding \(F_0\) gives \(R\mid ht-h's\) for \(s,t\asymp V\), and the \(u\)-phase of the difference \((h/s-h'/t)/R\). Equal rationals \(h/s=h'/t\) are the exact diagonal even for unreduced digits and composite labels. For each \(s,t\) their nonzero pairs have count \(O(H(s,t)/V)\) by the primitive integer step sizes; there is no extraneous \(+1\) when the step exceeds \(H\). Since \(\sum_{s,t\asymp V}(s,t)\ll V^2\log(2V)\), their pointwise total is \(O_*(VH)\). The squared contribution on the actual \(\ell\)-sample is \(O_*(NP V^3H^2/\rho)\).

Off the diagonal let
\[
 \alpha=(h,s),\quad\beta=(h',t),\quad
 s=\alpha v S_1,\ t=\beta v T_1,\quad (S_1,T_1)=1,\quad
 h=\alpha a,\ h'=\beta b ,
\]
so \((a,v S_1)=(b,v T_1)=1\). Put \(\Delta=a T_1-b S_1\ne0\). The exact \(R\)-lock is \(R\mid\Delta\), since \(\alpha,\beta\) are units at \(R\). Set
\[
 d_*=(v,\Delta/R),\quad Q=(v/d_*)S_1T_1,\quad k=\Delta/(R d_*).
\]
Then \((k,Q)=1\): \(\Delta\) is a unit at \(S_1T_1\), and the common divisor with \(v\) was exactly removed. This is also valid for \(S_1=1\) or \(T_1=1\). The exact \(u\)-phase is \(e_u(x_u k\bar Q)\). The original \(u\)-unit conditions on the two long labels are equivalent to \((u,\alpha\beta d_* Q)=1\). The extra factors are \(<u\): \(\alpha,\beta\ll H\), and nonzero \(R\mid\Delta\) gives
\[
  R\ll HV/(\alpha\beta v),\qquad v\ll H\rho/(\alpha\beta),\qquad
  d_*\le v\ll H F\ll N .                                         \tag{6}
\]
Thus for true prime \(u\), all remaining \(u\)-conditions on the off-diagonal term are precisely \((u,Q)=1\); the \(R\)-unit masks stay on the coefficients at fixed \(R\). Their weights, including actual smooth profile, are independent of \(u\) after the common mode separation.

At fixed \(\alpha,\beta,v,d_*,R,Q,k\), recover \(S_1,T_1\) by factoring \(Q/(v/d_*)\). For each ordered factorization the equation \(a T_1-b S_1=R d_* k\) admits \(O(1+H v/V)\) short pairs by integer step sizes, hence \(\ll 1+H^2\rho/V\) by (6). The other direction of counting first fixes \(S_1,T_1,a,b\) with a nonzero \(\Delta\); the possible moving \(R\asymp V/\rho\) are divisor-level (in particular \(R\) need not be prime). Thus the energy of the aggregated coefficient table for these four recovery profiles, summed over the actual \(R\), is
\[
 \sum_{R,Q,k}|b_{R;Q,k}|^2
  \ll_* (1+H^2\rho/V)\,
                       \frac{V^2H^2}{\alpha^2\beta^2 v^2}.        \tag{7}
\]
No count of \(R\) was spent before this divisor recovery. The primitive table satisfies
\[
 Q\ll V^2/(\alpha\beta v d_*),\qquad |k|/Q\ll H\rho/V^2 .
\]
Use #578 §1 in its pre-character additive form, separately for each fixed \(R\), with \(u\)-scale \(N\) and rational aperture \(H\rho/V^2\). Complete the short \(x_u\) strip **only in this off-diagonal estimate**, because the squared norm is nonnegative and (1) is injective. The column factors \(\tau(Q)^2D_{\omega(Q)}\) are \(A^{o(1)}\) after the inherited divisor cutoff on \(s,t\), since \(\omega(Q)=O(\log\log A)\). Computation of support after reduction, and the unchanged unit condition \((u,Q)=1\), are what allow #578 with composite denominators. The capacity is \(\ll N^2+V^2H\rho\) uniformly over these profiles. Sum (7) over \(R\) using this fixed capacity, then Minkowski over the recovery profiles. The weights \(1/(\alpha\beta v)\) from the square root sum harmonically, and \(d_*\mid v\) costs only \(\tau(v)\); no \(\rho\)-range or \(\ell\)-range factor is introduced. The resulting bound is
\[
 \sum_{R,u,x_u\text{ unit}}|F_0-\mathrm{diag}|^2
   \ll_* (N^2+V^2H\rho)(1+H^2\rho/V)\, V^2H^2 .                  \tag{8}
\]

For \(q=\log_A(D e V_{\rm original})\in[.5624,.5625]\),
\(n=\log_A N\in[.28995,.29005]\), \(p=\log_A P\in[.262265,.26306]\), write \(\sigma=q-p\), \(f=n-p\), \(h=2q+f-1\), \(0\le\log_A \rho\le f+o(1)\). Relative to \(NP V^3H^2/\rho\), the four terms of (8) have respective worst powers
\[
 -.244565,\quad -.211545,\quad -.043725,\quad -.010605.
\]
The last is \(6q-3+5n-7p\), evaluated on the independent enclosing frame. Thus \(\sum_{R,u,\ell} F_0^2\ll_*\!NP V^3H^2/\rho\) including the exact diagonal. The actual \(\mu=0\) term of \(W_\rho\) now costs at most
\[
 (F/\rho)\sum_{R,u,\ell}F_0\ll_* N^2V^2 H/\rho^2
\]
by the true sample count and the \(F_0^2\) bound; this has relative power \(H/(V\rho^2)\), uniformly negative.

## 4. Repetition in the actual right Gram, then the remaining correlation

At each \(u,R,\ell\) and \(\mu\ne0\), the four residue labels in the expansion of \(|P_\mu|^2\) are
\(\lambda,\lambda-\mu,\lambda',\lambda'-\mu\). The equality \(\lambda=\lambda'\) contributes at most \(\sum_{\lambda,\mu}|L_\lambda|^2|L_{\lambda-\mu}|^2=F_0^2\), even if all \(\mu\) are included on this upper side. If \(\lambda=\lambda'-\mu\) or \(\lambda-\mu=\lambda'\), the absolute summand has the form
\[
 |L_\lambda|^2|L_{\lambda-\mu}||L_{\lambda+\mu}|
 \le \tfrac12 |L_\lambda|^2\big(|L_{\lambda-\mu}|^2+|L_{\lambda+\mu}|^2\big),
\]
after relabeling in the second case. Their total is at most \(F_0^2\) each. These are all repetitions because \(\mu\ne0\); use an exact partition or the upper triangle to handle overlap when \(2\mu=0\bmod R\). This is a bound on the repeated contributions to the **right Gram** (5), not a positivity claim about an arbitrary signed cut in \(W_\rho\). Fixed modes and spectator weights remain the same. The whole repetition budget is \(\ll_*NP V^3 H^2/\rho\), and hence would cost \(H/(\sqrt{VF}\rho^2)\) after true left Cauchy and normalization, summable as in §1.

The only unresolved part of this sufficient right-strip criterion is the actual four-distinct sum
\[
 \sum_{R,u,\ell}\ \sum_{\mu\ne0}\
   \sum_{\substack{\lambda,\lambda'\bmod R:\\
        \lambda,\lambda-\mu,\lambda',\lambda'-\mu\ \mathrm{distinct}}}
 \widetilde L_\lambda\,\overline{\widetilde L_{\lambda-\mu}}\,
           \overline{\widetilde L_{\lambda'}}\,\widetilde L_{\lambda'-\mu}.
\]
It is enough to upper-bound its real part by \(O_*(NP V^3H^2/\rho)\), or to obtain a suitably weighted version of this bound directly paired with the left wave, not to bound every summand absolutely. No such estimate is claimed here.

[Finite composite CRT, primitive divisor, repetition and corner checks](check_first_box_vaughan_type_i_repeated_lambda.py).
