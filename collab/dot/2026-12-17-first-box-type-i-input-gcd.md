# Type I: positive input-gcd split of the true-unit table

Status: an **independent positive comparison** starting from 643c98cf, after the genuine right-unit output enlargement and the already paid high \(bD\rho^2\ge A^{.0031}\) tail, but **before the fourth is expanded**. The terms with actual input \(g=(h_0\nu_0,R_0)\ge A^{.0015}\) cost a strict power. For smaller exact \(g\), this gives a rerun with both the input and output genuine units at the reduced modulus, and with an exact separated smooth \((h,\nu)\) coefficient apart from divisibility legitimately absorbed into scales. No Frobenius or matching cut from the signed fourth is transferred to this independent comparison. The positive small-\(g\) comparison, including its signed generic part, still needs an estimate.

## 1. Exact divisor assignments before any fourth

Fix the same common smooth modes, outer profiles \(\rho,b\) and true low Selberg cell \(D\) as in 643c98cf. Thus \(S=V/b,\ R\asymp V/\rho,\ R_0=R/D,\ c_0=uR_0\). The true table is
\[
 T_D(X)=\frac{S}{\sqrt{c_0}}
 \sum_{\substack{0\ne h_0,\ h_0\ll_* H/D\\ \nu_0\ne0,\ u\nmid\nu_0}}
 W_H(h_0 D/H)\,\widehat W_S(\nu_0 S/c_0)
 K_{c_0}(h_0\nu_0X),
 \quad X\in(\mathbb Z/c_0)^\times .
\]
For a signed h cap use \(|h_0|\) in the length statement. \(K_c(t)=c^{-1/2}S_c(1,t)\). Here the notation for the caps includes exactly the previously separated smooth modes, including signed coefficients, with their original integrable mode bounds. At fixed \(u,R,D\), the left coordinate remains the injective true \(X_u=-A\overline{b\ell\delta_0\rho}\), and the inherited right density is \(\varphi(R)/(R\varphi(R_0))\).

If \(p^k\parallel R_0,\ k\ge2,\ p\mid h_0\nu_0\), the summand is zero: on the \(p^k\)-factor of \(S(1,t)\), translation of the root by \(j p^{k-1}\) leaves the inverse term unchanged modulo \(p^k\) since \(p\mid t\), while summing the first term gives zero. Thus \(g=(h_0\nu_0,R_0)\) is squarefree and unitary in \(R_0\) on every nonzero summand. Split the table at \(G=A^{.0015}\) inside the genuine positive norm using \(|T_D|^4\le8(|T_{D,<G}|^4+|T_{D,\ge G}|^4)\). The exact high-\(g\) indicator is
\[
 {\bf1}_{g\ge G}=\sum_{d\mid h_0\nu_0,\ d\mid R_0} c_d,\qquad
 c_d=\sum_{a\mid d}\mu(d/a){\bf1}_{a\ge G}.
\]
In particular \(c_d=0\) for \(d<G\), \(|c_d|\le \tau(d)\), and non-squarefree/nonunitary \(d\) are zero terms by the preceding argument. No later signed sum is enlarged by this identity.

For each retained \(d\), expand the exact union \(p\mid h_0\) or \(p\mid\nu_0\) at its primes. The resulting summands are \(d_h\mid h_0,\ d_\nu\mid\nu_0\), where \(d_h,d_\nu\mid d,\ [d_h,d_\nu]=d\), with coefficient \((-1)^{\omega(w)}\) for \(w=(d_h,d_\nu)\). Put
\[
 h_0=d_h h',\quad \nu_0=d_\nu\nu',\quad
 C'=uR',\ R'=R_0/d,\quad X'=w\bar d X\bmod C',\quad
 S'=S d_\nu/d,\quad H'=H/(D d_h).
\]
CRT gives exactly
\[
 \frac{S}{\sqrt{c_0}}K_{c_0}(h_0\nu_0X)
   = \frac{\mu(d)}{d_\nu}\frac{S'}{\sqrt{C'}}
                           K_{C'}(h'\nu'X').
\]
Indeed \(K_d(0)=\mu(d)/\sqrt d\), and the surviving CRT scale is
\(\bar d^{\,2}d_h d_\nu = w\bar d\) modulo \(C'\). This uses the actual unitary divisor \(d\), so \(w\bar d\) is a unit. The frequency cap is exactly \(\nu' S'/C'\), with no constrained extra \(\nu'\)-progression other than the original \(u\nmid\nu'\). The unit sample descends with constant multiplicity; after a further unit reduction to any \(R_1\mid R'\) the normalized density is exactly \(\varphi(R)/(R\varphi(R_1))\le1/R_1\), and the fixed unit scale on the left does not change injectivity of \(\ell\). There are divisor-many assignments per original \(R\), including \(D,d,w,d_h,d_\nu\), so the positive fourth can be separated over them at arbitrarily small power cost, with the indicated \(c_d\) included once at that same cost.

## 2. Positive high-\(g\) comparison and its axes

In one assigned cell, temporarily restore all the smooth \(\nu'\) including zero and the nonzero multiples of \(u\). This is a triangle in the positive fourth norm of that cell. Since \(h'\ne0, |h'|\ll_*H'<u\), the only added u-factor is \(K_u(0)=-1/\sqrt u\). The complementary normalized \(K_{R'}\) is bounded by a divisor loss on all inputs when \(X'\) is a unit (unit inputs use the classical prime-power bound, simple nonunit factors give a Ramanujan sum, and nonsimple nonunit factors are zero as in §1). The \(\nu'\)-axis has at most \(O_*(1+b/(\rho D d_\nu))\) effective terms, including its Schwartz tail. Its per-cell magnitude divided by \(\sqrt{VH}\) is bounded by
\[
 \frac{1}{\sqrt{VH}}\,
 \frac{SH}{d\,u\sqrt{R'}\,D d_h}
       \left(1+\frac{b}{\rho D d_\nu}\right)
 \ll_* \frac{\sqrt{H\rho}}{N\sqrt{D d}\,d_h}.
\]
This also covers \(R'=1\). No summation over all integers \(d\) is needed for this error: at an actual \(R\) there are only divisor-many assigned cells. Its normalized \(W_\rho\) power is at most \(-.438490\), even dropping the savings in \(D,d,d_h\).

For the restored cell apply the usual inverse Selberg identity as in 643c98cf, now with the exact divisor \(f\mid(\nu',h',R')\). The condition is exactly this because \(X'\) is a unit and \(h'\) is a u-unit. Write \(R_1=R'/f,\ C_1=uR_1,\ h'=f h_1,\ \nu'=f\nu_1\). The coefficient before the reverse Poisson is \(\mu(f)S'/(d_\nu C_1)\), and the real cap is precisely \(\nu_1 S'/C_1\). The ordinary reversed \(s\) column has \(s\)-length \(S'\), digit length \(H'/f\), genuine unit constraint \((s,C_1)=1\), amplitude \(1/d_\nu\) (signs are harmless in this positive norm), and unit coordinate \(X'\bmod C_1\). These are the actual inverse gates; there is no assumed freedom to erase a congruence on one of the two input factors. If the nonzero h window is not empty, \(H'/f\ll S'\) since
\[
 (H'/f)/S'=H/(D f S w)\ll1 .
\]
As usual, the nonzero h tail beyond an arbitrarily small power times its effective width is negligible; any nonempty endpoint window may therefore use the displayed lengths up to that power. In particular no nonexistent positive \(S'<1\) range is treated as a long column: when \(H'/f\) is too small the nonzero window is empty, and otherwise \(S'\gg H'/f\) with fixed power slack. The common smooth \(s\)-mode is unchanged by the exact assigned scaling.

At fixed \(D,d,d_h,d_\nu,f\), enlarge the left coordinate to complete units **in this positive fourth** and use #573(1) with modulus range \(C_1\asymp NV/(\rho D d f)\) and bounded multiplicity of the factorization \(uR_1\). The upper bound is
\[
 \frac{(C_1^2+(S')^3 H'/f)(S'H'/f)^2}{d_\nu^4 R_1}.
\]
Here \(C_1\) in the bound denotes the matching upper scale. Divide by \(\mathfrak B=NP(V/\rho)(VH)^2\). The exact two scale ratios, up to the common constant/divisor bounds, are
\[
 \frac{F}{b^2D^3 f^3 d^5 w^2},
 \qquad
 \frac{VH\rho^2}{NP b^5D^2 f^2}
             \frac{d_\nu}{d^4 d_h^3}
       \ \le\ \frac{VH\rho^2}{NP b^5D^2 f^2 d^3}.
\]
Although \(d\) is allowed to vary with \(R\), it is fixed before this bound, so \(R_1\) is the free modulus variable in #573. Summing \(D,f\) with their shown convergent powers and the squarefree \(d\ge G\) with their divisor-level assignment count costs at most
\[
     \ll_* F/G^4 + VH\rho^2/(NP G^2).
\]
The customary outer normalization is \(H/(\sqrt{VF}\rho^2)\) times the square root of this ratio. The two terms give \(H/(\sqrt V\,G^2\rho^2)\) and \(H^{3/2}/(N G\rho)\). At the actual enclosing frame of 4c805874 and \(0\le\log_A\rho\le.00155\) in the low \(bD\rho^2\) cell, the exact maxima are \(-.0003325,-.0623725\). Hence even after choosing all fixed tail and divisor losses smaller than the strict first margin, the high-\(g\) column is paid. This conclusion bounds its own positive fourth and the original positive comparison by the two-column inequality at the start; it does not use a positive assertion on the mixed terms of an already signed Gram.

## 3. Independent fully unit small-\(g\) comparison

At each actual \(R\), split the other positive fourth by the \(O_*(1)\) exact divisors \(g<G\), then by \(s=(g,h_0)\) and \(t=g/s\). Since \(g\) is squarefree and unitary, this exact profile is
\[
 h_0=s h,\quad \nu_0=t\nu,\quad (h,t)=1,\quad
 (h\nu,uR_0/g)=1 .
\]
The last condition uses the retained original u-axis removal. At primes dividing \(s\), there is no extra condition on \(\nu\). Expand the independent \((h,t)=1\) by \(a\mid t,\ a\mid h\), at divisor cost before the fourth. Then \(h=a h_1\), \(R'=R_0/g\), the input is \(h_1\nu\) with both variables genuine units at \(uR'\), \(X'=(a/g)X\bmod uR'\) is a genuine output unit, and the signed amplitude and smooth scales are exactly
\[
 \frac{\mu(g)\mu(a)}{t}\frac{S/s}{\sqrt{uR'}},
 \qquad |h_1|\ll_* H/(Dsa),\qquad
 |\nu|\ll_* uR'/(S/s).
\]
The same caps, effective widths and unit multiplicities are used. In particular the prime-output and composite-output character expansions of this new table can act on genuine unit groups with separated h and \(\nu\) weights. A dominant prime larger than \(G\) survives in \(R'\), but this observation alone gives no bound for its unmatched trace. None of the formerly proved signed Frobenius deletions is assumed to apply after selecting this new exact positive profile.

[Exact finite checker](check_first_box_type_i_input_gcd.py) verifies divisor masks and assignments, CRT phase identities, inverse Selberg on small moduli by cyclotomic remainders, unit lift sizes, the exact normalization and all enclosing corners. Run with \(\texttt{python -B collab/dot/check_first_box_type_i_input_gcd.py}\).
