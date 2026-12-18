# #478 ν-only return with original D units: exact m inversion, sharper short aliases, and local high axes

Work only on the **same native holomorphic regenerated moderate C dyad** (same \(B,N_1,W,e,d_1,w,k,h\) and physical caps) of the [published short-secondary-alias comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/a8f49399). As there use \(|x|\ge X_0 A^{-.003000}\), \(X_0=G C\), all true prime units at \(x\), and the native \(y\) units at \(p,t_2\). Here keep \((|x|,A)=1\). The distinction is that we **do not add the D axes** at \(t_1,t_2\) before the original same-cusp return. Instead start with the original \(D\)-unit holomorphic term and use the same matched old and \(\nu\)-axis restorations only. This defines its own full smooth native geometric comparison and genuine secondary \(L\) alias. The following are separate strict bounds on that actual comparison:
1. \(|v|\le A^{.136500}\) has exponent at most \(-.000870\) before freely small powers.
2. The full actual nonzero alias list with \(p\mid v\) or \(t_2\mid v\) has exponent at most \(-.0302475\), by the exact unit at a local Ramanujan factor in each case.

This is not a replacement of the earlier full-D-restored comparison, or a claim that a mask can be pulled back through a returned signed spectrum. Both-unit high \(v\), nontrivial \((|x|,A)\), other regenerated W,C weights and Maaß remain outside this statement.

## 1. Keep the original D unit before the full real hats

Write \(Q=rp,T=t_1t_2,R'=rt_1,P'=pt_2,N=QT\), \(x=sX\) with \(s=\pm1,X=|x|>0\), \(y=x-\epsilon kL\), and \(c=NL\). As in the earlier proof, the genuine \(D=\epsilon T h+Q a_{\rm old}\) is \(Q\)-unit since \(h\) is nonzero and smaller than the true primes. Keep the \(T\)-unit factor on the original integer D column by the smooth periodic real representative
\[
 {\cal U}_T(D)=
 \sum_{b\mid T}\frac{\mu(b)}{b}\sum_{\ell\bmod b} e_b(\ell D).
\]
It equals \(1_{(D,T)=1}\) for integer D, and the displayed finite coefficient \(\ell^1\) mass is at most 4. The original proper-old additions and the original \(\nu\)-axis restorations remain the same signed estimates since they already allowed this genuine \(D\)-unit list (use exactly that part of the [same-test restoration](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97)). The one-sided \(\nu\) Voronoi does not transform the D column. On the resulting full holomorphic level \(N\) same-cusp Petersson chart put \({\cal U}_T(D)\) into the **real D profile before** its first Poisson at c; the diagonal \(n'=AD\) is still absent in the actual W dyad.

The first \(n',D\) Poissons have usual negative Fourier arguments at the positive arithmetic residue-lock labels \(m_0,n_0\) and still contribute \(W M\). As \(b\mid T\mid c\), each mode of \({\cal U}_T\) only shifts the real \(n_0\) hat by \(c\ell/b\); it does not shift \(m_0\) or alter either of the finite arithmetic locks. **Keep the full shifted or unshifted \(n_0\) hats** in this exact identity. In particular their previous absolute cap is not used. The first \(m_0\) Fourier tail is still arbitrary outside normalized \(A^{.000650}\): take the first-variable derivatives as before with \({\cal U}_T\) independent of that variable, sum the at most 4 coefficient mass against the full shifted second hats (each is Schwartz in its own argument), and absorb the polynomial outer sum. Thus the actual native bound \(X\ll_* X_0 A^{.001150}\) holds with an independently negligible tail. No n₀/E cutoff has to be undone inside the later transform.

## 2. Exact m inversion before either L Fourier cap or new alias selection

The genuine mixed flags are exactly the earlier ones:
\[
 E=(x n_0-A)/L=t_1m,\quad F=E-\epsilon k n_0,\quad Ey-Fx=\epsilon kA ,
\quad t_2\mid F,\ r\mid E-u_h x,\ p\mid F-u_h y .
\]
Retain the original h sum over its smooth signed list which contains no zero and has \(h\) unit at r,p. The correct h phase is
\[
 e_Q(-\epsilon h u_h)
 =e_X(\epsilon s h E\bar Q)e\!\left(-\frac{\epsilon h E}{xQ}\right)
                 e_p(h k A\,\overline{r x y}).
\]
The AP for m is one residue modulo \(X t_2\), with
\[
 m\equiv-A\overline{t_1L}\pmod X,\qquad
 m\equiv\epsilon kA\overline{t_1y}\pmod{t_2}.
\]
The first congruence makes \(n_0=(A+Lt_1 m)/x\) integer; the second is \(t_2\mid F\) since the actual x,y are \(t_2\)-units. The sign of x is kept in this continuous reconstruction.

We spell out the real inversion rather than taking tails on m. At fixed \(L,x,m_0=x-\epsilon kL\) and other genuine labels define the compact smooth function
\[
 {\cal F}_L(t)= {\cal U}_T(Mt)
  \int_{0}^{\infty} \Psi(u,t)\,
       J_{\kappa-1}(4\pi\sqrt{AWM u t}/c)\,e(m_0 W u/c)\,du .
\]
Here \(\Psi\) is the literal smooth joint real test after the earlier \(\nu\) Voronoi, before this last Bessel. The residue-opening \(n_0\) factor is \(\widehat{\cal F}_L(-M n_0/c)\) in the convention \(\widehat f(\xi)=\int f(t)e(-\xi t)dt\). Poisson m at \(X t_2\), adding Fourier phase \(e(-a m/(X t_2))\) and the real reciprocity factor. Put
\[
 Z=aQ+\epsilon s hT,\qquad D_*=s Z=\epsilon T h+s aQ .
\]
The exact integral for the a term, before its positive finite residue phase, is
\[
 \begin{split}
 &\frac1{X t_2}\int_{\mathbb R}
 \widehat{\cal F}_L\!\left(-\frac{M(A+L t_1m)}{x N L}\right)
      e\!\left(-\frac{\epsilon h t_1m}{x Q}-\frac{a m}{X t_2}\right)dm \\
 &\hspace{20mm}=\frac{Q}{M}\,
       {\cal F}_L(D_*/M)\,
       e\!\left(\frac{A Z}{X N L}\right).
 \end{split}
\]
Indeed set \(\xi=-M(A+L t_1m)/(xNL)\). Its absolute Jacobian is \(XN/(Mt_1)\), and the two linear real phases become \(e(\xi D_*/M+A Z/(XNL))\); ordinary Fourier inversion then evaluates \({\cal F}_L\) at \(D_*/M\). The change of variables reverses orientation for one sign of x; the absolute Jacobian is needed, and the same stated phase holds for both. This argument operates on a smooth compact function and its full Schwartz transform, not on a truncated Fourier hat or a heuristic distributional integral.

It follows that \(a\) is exactly the old D-comb coordinate up to the signed \(s\), with true \(D_*>0,D_*\asymp M\), and \(|a|\ll_* S A^{.000050}\). Most importantly \({\cal U}_T(D_*)=1_{(a,T)=1}\), since \(Q\) is a unit at T and \(hT\) vanishes there. Take this factor **out** of the real smooth amplitude as an exact arithmetic restriction, without differentiating it. This forbids \(a=0\) and both true a axes in this genuine original-D-unit comparison only. In the older full-D-restored graph no such conclusion follows, even though the same scalar inversion formula without \({\cal U}_T\) is available there.

## 3. True secondary alias and unchanged common finite operator

The finite part of the m AP and h phase is unchanged from the earlier short-alias proof. At \(q=X P'\) define \(c_0\equiv0\bmod X,\ c_0\equiv\epsilon x\bar k\bmod P'\). Then the two parts combine exactly as \(e_q(-A Z\,\overline{R'(L-c_0)})\). The unit \((L-c_0,q)=1\) is exactly the original pair \((L,X)=1,(y,P')=1\). Thus the complete L Poisson on the smooth \(L/C\) profile gives \(C/(X P')\,e_{P'}(\epsilon s v\bar k) S_q(v,-A Z\bar{R'})\). In particular the real m factor was \(Q/M\), so it cancels the old \(M/Q\) in the **original** complete Poisson/comb scalar, not another Petersson or prime factor. To retain the same common comparator we still display it below alongside the original \(W M/(N C Q)\).

The local factors at fixed \(X,v,p,t_2,k\) remain
\[
 S_X(v\bar P',-A(a/T+\epsilon s h/Q)),\quad
 S_p(v\overline{Xt_2},-\epsilon s A h\overline{rX}),\quad
 S_{t_2}(v\overline{X p},-A a\overline{t_1 X}).
\]
The first is a convolution (up to reflection) of norm at most \(X\) on the counting measure, by the same literal Fourier multiplier as previously; \((A,X)=1\). Its residue columns are the actual \(\epsilon s h/Q\) and \(a/T\). At fixed p,t₂, \(h/r\) and \(a/t_1\) have collision heights \(O(S^2 A^{.000050})\ll X\), since \(X\ge X_0 A^{-.003000}\) and \(S^3/X_0\ll_* A^{.0034425}\). Therefore collisions are rational equalities. True h/r and a/t₁ units and signed numerator caps give norms respectively \(O_*(S)\) and \(O_*(S A^{.000025})\). In this particular route there is no \(a=0\) or \(t_1\mid a\) residue mass to delete after the fact.

For clarity all new smooth separation costs are explicit. After inversion, the derivative of \(D_*/M\) in the normalized h,a,prime ratio coordinates costs at most \(A^{.000075}\), since \(H\ll_*S\), \(|a|\ll_* S A^{.000050}\), \(M\gg_*S^3 A^{-.000025}\). The remaining reciprocal real phase \(|A Z/(X N L)|\ll_* A^{.003475}\), and its normalized derivatives allowing \(D_*/M\) cost at most \(A^{.003550}\). Also \(m_0 W/c=(x/L-\epsilon k)W/N\) and its normalized derivatives are \(O_*(A^{.001925})\). The ordinary regenerated Bessel has bounded spectral argument, with only the indicated D scale derivatives; the original \(\nu\)-Voronoi and real tests with genuine prime ratios have the same .000500 per-order envelope before these elementary chain-rule costs. All stated derivatives concern smooth **real** profiles at a fixed actual prime tuple; arithmetic inverses, the recovered exact a unit, signed weights and prime-role distinction stay in the list. It follows that the normalized L-transform and four-coordinate smooth separation in \((h/H,r/S,t_1/S,a/(S A^{.000050}))\) can use \(R=A^{.003700}\). This includes mixed derivatives on compact support, with the reciprocal phase retained literally. The L-normalized alias \(v C/(X P')\) has a true effective cap \(A^{.003900}\) by the fixed .000200 tail gap, so in particular
\[
               |v|\ll_* G P' A^{.005050}.
\]
Four-coordinate scaled Fourier Cauchy/Plancherel gives a total absolute mode cost \(R^2=A^{.007400}\), as in the earlier proof but with the exact inversion's improved rate. Keep p,t₂,k,X,v fixed in this norm; true p,t₂ multiplicity is summed only later. The old κ-sum allowance remains \(A^{.001000}\).

## 4. Independent short and marked-v bounds

For \(|v|\le A^{.136500}\) the nonzero aliases are p,t₂-units, so prime Weil gives local product \(O(S)\). For \(v=0\) the two local Ramanujan terms are both exactly \(-1\) here (h p-unit and a \(t_2\)-unit); the same bound is safe. Put the separate local factors into the respective h,r and a,t₁ vectors; the common X convolution gives at most \(O_*(X S^3 A^{.000025})\) at each fixed \(p,t_2,X,v\) after separated modes. Multiplying by \(Q/M\ll_* S^{-1}A^{.000025}\) and \(C/(X P')\) cancels X and leaves \(O_*(C A^{.000050})\) per such tuple. Now sum \(O(S^2)\) actual p,t₂, \(O_*(X_0 A^{.001150})\) actual signed x, and \(O(A^{.136500})\) aliases. The normalized old parent against \(C X_0 S^3\) contributes \(A^{.000675}\) including the literal \(W N_1/S^6\). The short ledger is thus
\[
 -\sigma+.136500+.001200+.007400+.000675+.001000\le -.000870 .
\]

For the other estimate first assign \(p\mid v\ne0\), then \(p\nmid v,\ t_2\mid v\ne0\). In the first case the p factor is exactly \(-1\), h true p-unit, and the other is bounded by \(2\sqrt{t_2}\) (or \(-1\) on the overlap). In the second case \(a\) is truly unit at \(t_2\) from the original finite representative **before** any hats, so the \(t_2\) factor is exactly \(-1\), other at most \(2\sqrt p\). Thus in either branch the local product cost \(O(S)\) above is replaced by \(O(S^{1/2})\). The retained nonzero alias multiples are \(O_*(G S A^{.005050})\) at the fixed marked prime from the genuine full cap. There is no separate \(+1\) nonzero alias when that list is empty; \(v=0\) was included only in the first short estimate. Otherwise the same finite weighted op and real modes apply (with **no** restriction transferred onto the old full-D-restored version). Its total exponent is
\[
  g-\sigma/2+.005050+.001200+.007400+.000675+.001000
       \le -.0302475 .
\]
Choose total freely small loss below .000100; the two estimates may be made disjoint by assigning the overlap to the short one. This leaves all generic high unit v terms, without assertion of another secondary spectral return.

[Exact Fourier inversion sampling and pre-retained D-unit local checks](check_478_relative_nu_only_original_D_unit_inverse_m.js).