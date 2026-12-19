# Integer I4/I5: whole short-right product projection and exact two-sided high comparison

**Scope.** On the integer replacements in pinned #532(3)–(7), keep the actual whole cells (6), the genuine right short labels, and the exact coefficient \(I_4-\tfrac12 I_5\). In addition to the independent left near-Nyquist reduction, this note pays the smooth density and the log-short Fourier residual of the whole **free right product** \(D'V'i\). This gives an exact two-high *sufficient* comparison on the original integer replacements, not on the genuine-prime source, and does not bound its signed high-high term. The smooth-right payment below uses the written analytic \(\#573(1)\) inverse-moment input; the underlying \(\#571\)–573 chain is marked as awaiting independent review in the repository. No formal verification or unconditional completion of the Goldbach reduction is inferred.

## 1. Actual fixed-label operand and a bilinear logarithmic norm

Use the retained cells of [pinned #532, (6)–(7)]. Fix every left \(\lambda_W\) and the three true right short labels. Write
\[
 \Gamma=\prod_W\lambda_W=A^{o(1)},\qquad
 \Delta=d_0v_0j\le A^{.002620+o(1)},\qquad
 c=\Delta c',\quad c'=D'V'i .
\]
The right free product scale is \(C'\asymp C/\Delta\), with \(C'\ge A^{.559880-o(1)}\), actual total \(C=A^{q+o(1)}\), \(q\in[.562400,.562500]\); the smallest free factor \(i\) lies between the exponents .059830 and .062500 up to \(o(1)\). Left powers/positions remain those of #531(1); each \(\lambda_W\) is at most \(\exp(O(L/\log(2L)))\), by #532(3), with \(L=\log(2A)\). Retain the actual squared/multiple occurrences when T is the ordered two-slot product in \(I_5\). Set
\[
 u=u_Y,\quad w=\prod_{W\ \mathrm{in}\ T}u_W,\quad
 b_L=u_Xw,\quad Z_L=u_Z,\qquad m' =u_X u_Y u_Z,
 \qquad n=\Gamma w m'=\Gamma u b_L Z_L .
\]
Use \(N_T,M'\) for the scales of \(w,m'\); \(N_T M'\asymp_{\log} A/\Gamma\). At fixed labels expand the original windows and log weights before any Fourier projection, by the same separated-mode/compact-cap procedure as [the original left integer projection, §1]. This can be done in both left and right free variables: on a boundary crossing of a product or factor inequality, freeze the other real variables and count one true free integer in a relative \(L^{-C_0}\) interval. For a right boundary this is a legitimate absolute crossing count: throughout the actual c support, fix the genuine w and sum m′ in its unit progression modulo c by Shiu with a modulus-power margin (c≤A^.562500 and M′≥A^.699850, and the residue is A times a true unit). This is O(M′L^C/c) including the divisor envelope and the full center. Counting the narrow free right interval with the other right factors fixed costs its prescribed relative log width, since each free factor has a positive fixed power length. The fixed left boundary and mother trims use the shifted divisor moment comparison of the cited left note. Thus the two-sided smoothing is done on the original linear operand before altering either coefficient, with arbitrary negative log error. The trims away from \(n=0,A\) come first; choose fine enough log cells so their support extensions retain \(0<n<A\) and \(A-n\ge A/L^{C_0}\). Thus every Fourier reconstruction below is multiplied by its fixed compact real cap; it never introduces \(n=A\). The separate true left-T coefficients, including ordered representations, are bounded by \(L^C\tau(w)^C\). The same applies to original right and left grouped coefficient arrays, uniformly in the fixed separated smooth modes after pulling out their summable mode bounds. Use only these original cap facts for the following two marginal estimates.

For arbitrary square-summable replacement coefficient arrays \(a(m'),b(c')\) on these caps, the unchanged \(D_{\Delta c'}\) operator with true w, right \((\Delta c',A)=1\), and the original multiplicative phases/caps satisfies
\[
 |\mathcal L(a,b)|\ll\frac{N_T M'}{\Delta}L^C
       \left(\frac1{M'}\sum |a(m')|^2\right)^{1/2}
       \left(\frac1{C'}\sum |b(c')|^2\right)^{1/2}.                 \tag{1}
\]
Indeed use the positive absolute kernel \(D_c^+=\mathbf1_{c\mid A-n}+\mathbf1_{(n,c)=1}/\varphi(c)\) with absolute true w envelope. At each fixed c the m′ hit vanishes if \((\Gamma w,c)>1\), because \((c,A)=1\); otherwise its progression count is \(O(M'/c)\), since \(M'\gg C\). The center has the same estimate up to logs. Thus the c′ marginal is \(O(N_T M'L^C/(\Delta C'))\).

For the other marginal hold \(m'\) fixed, \(v=\Gamma m'\), \(g=(A,v)\); if \((v,\Delta)>1\) nothing contributes. A hit needs the single unit class \(w=A\bar v\bmod\Delta\). In this class the nonzero reduced carrier
\[
        y=\frac{A-vw}{g\Delta}
              \equiv (A/g)\overline{\Delta}\pmod{v/g}
\]
is in a coprime progression. Every allowed \(c'\) divides y, since \((c',A)=1\), even if it shares \(\Delta\). Its dyadic size is \(\gg A/(g\Delta L^{C_0})\); the modulus \(v/g\) is a fixed power below \((A/(g\Delta L^{C_0}))^{3/4}\), since \(v\le A^{.700150+o(1)}\), \(\Delta\le A^{.002620+o(1)}\). Shiu's theorem with a fixed modulus-power margin bounds the sum of \(\tau(y)^C\) by \(O(N_T L^C/\Delta)\). The count is \(A/v\asymp_{\log} N_T\), and \(w\mapsto y\) is injective. Apply Shiu independently on the true \(w\bmod\Delta\) class to \(\tau(w)^C\) and use Cauchy with the doubled fixed powers to retain the actual w weights. For the center, \(\sum_{c'\asymp C'} \varphi(\Delta c')^{-1}\ll L^C/\Delta\) and \(\sum_w\tau(w)^C\ll N_T L^C\). This proves the m′ marginal \(O(N_TL^C/\Delta)\). Cauchy on the positive joint measure proves (1). Importantly this used the genuine w sum *inside* the marginal, not a square root loss at a fixed w. It requires no pointwise divisor bound on either Fourier-projected array.

## 2. Near-Nyquist free right product projection

At fixed labels and separated modes the coefficients on \(c'=D'V'i\) are a product of genuine smooth free integer factors. Apply the argument of [the original left integer projection, §2] with the \(i\) polynomial and zeta shifts on \(D'\) and \(V'\). This is the same ordinary zeta statement, not a new prime theorem. More explicitly, subtract each factor's exact Lebesgue density in the log coordinate, giving one fully centered triple measure and seven terms each containing a true smooth factor. Their combined sampled smooth density has compact physical support and fixed log seminorms. For the three centered integer transforms use Euler--Maclaurin at Mellin height \(T_0<A^{.010000}\), taking enough derivatives since all true free lengths exceed \(A^{.059830-o(1)}\). On remaining shells use the smoothed critical-line zeta shifts for \(D',V'\). Cauchy in their two smoothing integrals and AM--GM of the two shifted zeta squares reduces to the same twisted fourth with the actual \(i\)-polynomial and unimodular shifts of its coefficients. Watt for \(T_0\le A^{.400000}\) gives its two relative exponent ceilings \(.400000-.559880=-.159880\) and \(.200000+.125000-.559880=-.234880\).

For \(T_0>A^{.400000}\) the true \(i\)-polynomial length is \(A^{.062500+o(1)}<T_0^{1/4-\epsilon_0}\) with a fixed margin. Bettin--Bui--Li--Radziwiłł Theorem 1.1 gives the true \(T_0L^C\) (not \(T_0^{1+\epsilon}\)) on each smooth comparable height interval, by the four shift circles, harmonic local Euler-factor sum and Cauchy formula as in the cited left projection. The shell envelope after normalizing by \(C'\) is \(T_0L^C/C'\). Sum up to \(C'/L^{B}\), and pass from log to compact physical Fourier by the same smooth low-pass Bessel argument there. For any desired log precision and sufficiently large fixed \(B\), the centered right coefficient \(\ell^2\) subspace through \(|\xi_{c'}|\le C'/L^B\) has that precision. Its exact discrete residual is the original right coefficient minus the sampled smooth density. A smooth cutoff finite Fourier operator can be used at both transition boundaries; the remaining right high norm is at most the original log-bounded normalized \(\ell^2\) norm plus that of its smooth profile. Right \((c,A)=1\) and all labels stay in (1), not in the Fourier coefficients. Therefore the right low component is paid by (1); the right smooth component is *not* paid by the coefficient norm and is treated next.

## 3. Genuine smooth-right comparison by switching to the short complementary quotient

For the right smooth density of §2 keep the full original integer left operand. At each separated smooth mode the weights of \(u=u_Y\) and \(c'\) are \(\Psi(u/N)\), \(R_0(c'/C')\), \(N\) the genuine free Y length. The other left product \(m=\Gamma b_LZ_L\) is not smoothed, and is kept with its actual divisor-labeled coefficients. Its scale is \(M_m\asymp_{\log} A/N\) after allowing the harmless fixed \(\Gamma\) normalization; the free \(b_L,Z_L\) have combined scale \(M_m/\Gamma\). All generated weights below have at most fixed log seminorms. The integral symbol below is valid on the original compact cap \(A-um>0\) with \(A-um\gg A/L^{C_0}\); at a zero term we will use the actual real variable \(A-um\), not an unrelated cutoff.

Keep \((\Delta,A)=1\); otherwise the original operator is identically zero. If \((\Delta,m)>1\) its terms also vanish, and this literal mark is retained. Discard \(g=(A,m)>A^{.004000}\) **before** opening the right A-unit IE: for each \(g\mid A,c\asymp C\), the hit in m and \(g\mid m\) lie in one compatible progression modulo \(gc\) when a hit is possible, since the original c is A-unit. Count in \(\widetilde m=m/\Gamma\) of length \(M_m/\Gamma\), lower \(g\mid m\) to \(g/(g,\Gamma)\mid\widetilde m\), and keep \((c,\Gamma)=1\) (a necessary hit gate). This gives relative \(A^{o(1)}(g^{-1}+C/M_m)\) with the common free-slot normalization; the full center has the same or smaller loss using the raw free-product divisibility count. Sum over \(g\mid A\) at divisor cost. The right value after local center/hit inclusion--exclusion keeps the full sign and is not an arbitrarily masked old norm.

Expand \(\mathbf1_{(c',A)=1}=\sum_{e\mid(A,c')}\mu(e)\) in the hit term only. The terms \(e>A^{.004000}\) are negligible before switching. In the artificial \(e\mid c'\) sample one must not assume \((u,c)=1\): count free \(\widetilde m\) in a congruence of modulus \(c/(u\Gamma,c)\), dropping the necessary consistency only for the upper bound. Uniformly for every c,
\[
 \sum_{u\asymp N}(u\Gamma,c)\ll \Gamma N\tau(c),\qquad
 \sum_u \#\{\widetilde m:\ c\mid A-u\Gamma\widetilde m\}
   \ll_\epsilon A^\epsilon \bigl(N+N M_m/c\bigr).
\]
The gcd sum follows by expanding divisors of c and counting nonzero multiples of divisors with no fake \(+1\) endpoint. Relative to the free left volume \(N M_m/\Gamma\) this costs at most \(A^{o(1)}\). The \(c'\) multiples of e in their genuine interval cost exactly \(O(C'/e)\) or zero if \(e\) exceeds the cap, not an independent e count. Summing the weighted e tail over \(e\mid A\) yields a strict saving relative to \(N M_m/(\Gamma\Delta)\). A fixed divisor/log bound on the original m coefficient and actual bounded smooth c′ profile is sufficient here.

Now fix \(g,e\le A^{.004000}\), and set \(A_0=A/g,\ m_0=m/g\). The original quotient \((A-um)/c\) is \(g v_0'\), with \(v_0'>0\), because \(g\mid A-um\) and the original c is coprime to A. **In the artificial e terms this deduction is not available a priori.** Instead perform the switch for the exact original \((c',A)=1\) hit with quotient \(g v_0'\) first. Only then expand \(e\mid c'\), now in the exact switched sample; the added artificial e rows therefore have the necessary original divisibility of the quotient by g. The previous large-e bound still applies, because this is a subset of the c-multiple count just proved. Equivalently add \(\mathbf1_{g\mid(A-um)/c}\) before the IE; it equals one on every original hit. Each exact switched e term is then
\[
  \sum_{v_0'>0}\ \sum_{u m_0\equiv A_0\ (r_0)}
         \Psi(u/N)\,
         R_0\left(\frac{A_0-um_0}{\Delta C'v_0'}\right),
 \qquad r_0=\Delta e v_0'.                                     \tag{2}
\]
There is no lost multiplicity: \(c'=(A_0-um_0)/(\Delta v_0')\) and \(e\mid c'\) are exactly this congruence and positive-cap weight. The original fixed short right \(v_0\) is not \(v_0'\). We have \((m_0,A_0)=1\), so (2) is zero unless \((m_0,r_0)=1\); no condition \((A_0,r_0)=1\) is imposed. All original left factor gates from this exact g decomposition are kept.

The zero of Poisson in u at this actual \(r_0\) equals
\[
 \frac{N}{\Delta e}\int \Psi(x)\sum_{(v_0',m_0)=1}
       \frac{1}{v_0'}R_0\left(\frac{A_0-Nxm_0}{\Delta C'v_0'}\right)dx
 \quad\text{when }(e\Delta,m_0)=1 .                              \tag{3}
\]
Uniformly on the real x support the relevant v scale is \(A/(gC)\) up to fixed logs. Ordinary summation by parts and the finite unit IE in \(m_0\) replace the inner harmonic v sum by
\[
 \frac{\varphi(m_0)}{m_0}\int R_0(y)\,\frac{dy}{y}
       +O_\epsilon\left(A^\epsilon gC/A\right).
\]
This is the real change \(y=(A_0-Nxm_0)/(\Delta C'v)\). Its positive numerator is separated from zero by the original caps. Extend the e main sum to all \(e\mid A,(e,m_0)=1\) at the earlier harmonic e-tail cost. Since \((\Delta,m_0)=1\) and \({\rm rad}(A m)={\rm rad}(A m_0)\), its factor is exactly
\[
 \frac{\varphi(m_0)}{m_0}
      \sum_{\substack{e\mid A\\(e,m_0)=1}}\frac{\mu(e)}e
      =\frac{\varphi(Am)}{Am}.
\]
In the original full unit center, first sum the true \(\Psi(u/N)\) on the c-units: its main is \(N\widehat\Psi(0)\varphi(c)/c\) with error \(O(A^\epsilon)\) from actual divisor IE, even when \(N<C\). After multiplying by \(1/\varphi(c)\) this error summed over c′ is \(O(A^\epsilon/\Delta)\) per m. The remaining harmonic c′ sum restricted to \((c',Am)=1\) is \(\varphi(Am)/(Am)\int R_0(y)dy/y+O(A^\epsilon/C')\), again exact unit IE. It follows that all zero modes in (3) match this original center with power-small error after the original large-g and large-e trims, including possible \(g=(A,m)>1\). No independent mean is assumed.

## 4. Nonzero switched u modes

Fix \(g,e\) and split \(g\) between \(\Gamma\) and the actual free B and Z slots. A canonical split is to remove \((g,\Gamma)\), then take successive gcds with each actual free factor; local tests \((u_W/g_W,g_{\rm rem}/g_W)=1\) enforce the assignment. The finitely many possible divisor assignments cost \(A^{o(1)}\). Keep \((m_0,A_0)=1\) as separate local conditions on each actual factor. The resulting product has form \(m_0=\Gamma_* b z\) with jointly divisor-labeled \(b\) supported in an interval of size \(B\ge A^{.445900-o(1)}\), and z supported at scale \(Z\in[A^{.285950-o(1)},A^{.290050+o(1)}]\), \(\Gamma_*=\Gamma/(g,\Gamma)\). The additive inverse on the true unit sample at \(r_0\) is \(m_0^{-1}=\overline{\Gamma_* b z}\). Fix a true dyad \(r_0\asymp R\), where
\[
 R\le A^{.444220+o(1)},\qquad
 H=R/N\le A^{.184270+o(1)},\qquad B\gg R,\quad H\ll Z .
\]
Poisson produces exactly \((N/r_0)\sum_h\widehat W_{m_0,v_0'}(hN/r_0)e_{r_0}(h A_0\overline{\Gamma_* b z})\) up to the common sign convention. The real weight is from (2). Its fixed derivatives on normalized \(b/B,z/Z,v_0'/V,h/H\) are bounded by fixed log powers and have arbitrarily high fixed Schwartz decay for \(|h|/H\gg L^C\). This follows directly from the explicit \(R_0\) argument (its denominator is comparable to \(A_0\) up to logs) and the fixed support and smoothness in x. Separate on these four normalized coordinates by a compact Fourier series on each dyad. The integrated/summed bounds are fixed powers of log on the main h range, and arbitrary Schwartz tails on its complement; a polynomially high h tail outside a small fixed power of \(H\) is negligible. This leaves common z,h coefficients with bounded envelope (or \(A^\epsilon\) from true divisor weights), permissible in #573(1). The remaining b and \(r_0\) coefficients can be bounded after that common wave is formed.

Group the true \(s=(A_0,r_0)\mid A_0\) and set \(r=r_0/s,\ A_*=A_0/s\). This makes \(x=A_*\overline{\Gamma_* b}\) a true additive sample unit modulo r, including the conventional mod 1 case. Keep the fixed \((z,s)=1\) in the common coefficient and true \((z,r)=1\) in the #573 wave; the whole \(r_0\)-unit condition is thereby respected. The actual \(r\)-dyad has scale \(R_1=R/s\), and for each actual r the map \(b\bmod r\mapsto x\) is injective on units. Over the b interval its multiplicity, including original factorization labels at subpower cost, is \(O_*(B/R_1)\), since \(B\gg R\). The true support on \(r_0=\Delta e v_0'\) is retained before positive broadening. The fourth-power moment in \(z,h\) from [pinned #573(1), \(m=2\)] is \(O_*\big((R_1^2+Z^3H)Z^2H^2\big)\). Hölder with the actual sample, upper-bounded by \(O_*(R_1 B)\) labels, consequently gives fourth power relative to \(N B Z\) at most
\[
 O_*\left(\frac{R_1^2 H^2 (R_1^2+Z^3H)}{R^4 Z^2}\right)
 \ \ll_*\ \frac{H^2}{Z^2}+\frac{Z H^3}{R^2}.                       \tag{4}
\]
This is uniform in s, and the s sum is divisor-level. There is no assumed A-unit at \(r_0\) and no new unrestricted digit alias. All actual scales lie in a closed frame with exponent upper bounds
\[
 2(.184270-.285950)=-.203360,\qquad
 .290050+.444220-3(.259950)=-.045580 .
\]
Here the second exponent uses \(Z H^3/R^2=ZR/N^3\), with N the true free Y. Even charging the full \(\Delta\)-loss .002620 to compare the fourth root with \(N B Z/\Delta\), the weaker strict linear exponent is \(-.045580/4+.002620=-.008775\). The e and g tails have their own strict .004 cutoff margins (before soft losses), and the exact center errors are power-small on larger margins. Choose all soft estimates smaller than the least of these margins. Finally sum genuine fixed short labels with \(1/(\Gamma\Delta)\) and the original \(\mu(d_0)\mu(v_0)(\mu*\mu)(j)\), all at fixed harmonic log costs. This pays the whole actual smooth-right comparison in each \(I_4,I_5\).

## 5. Exact joint conclusion

Write each normalized grouped coefficient as smooth sample plus its exact discrete residual, and split the residual by the respective smooth finite Fourier cutoffs at \(M'/L^B,C'/L^B\). The low pieces are paid by (1) in either operand, jointly with any original, smooth, or retained-high coefficient of log-bounded normalized \(\ell^2\). The smooth left XYZ density is elementary at fixed true \(w,c'\), because \(M'\gg C\); its shifted progression and full unit center have the same zero and rapid tails. That bound can use the projected right coefficient as well: the harmonic sum in c′ is bounded by ordinary Cauchy from its normalized \(\ell^2\) norm. The smooth right density is paid with the original left by §§3–4. With the smooth left component use its own elementary comparison just described, and with the low left component use (1). Thus the smooth right density against the retained high left is paid by exact subtraction; no factorizability of that projected high coefficient is assumed in (2). The surviving integer input has both actual residual coefficient frequencies near Nyquist, on both free physical products, with the original \(I_4-\tfrac12 I_5\) signs. This is not a signed estimate of the high-high comparison, and nothing transfers to a smooth right replacement of the original true-prime source.

[Finite integer switch and exact corner checker](check-first-box-integer-I4-I5-two-high-products.py)

[pinned #532, (6)–(7)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md
[pinned #573(1), \(m=2\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/573-even-moments-for-integer-denominators.md
[the original left integer projection, §1]: first-box-integer-I4-I5-XYZ-near-nyquist.md
[the original left integer projection, §2]: first-box-integer-I4-I5-XYZ-near-nyquist.md
