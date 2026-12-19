# True \(g\)-Poisson on the raw shifted chart: all literal nonunit \(b\) axes

**Scope.** Start from [the unrestricted raw smooth-high target] after the strictly paid [actual \(\ell_j\)-unit restriction]. Work on its original smooth enlarged exterior \(g\) profile, with a signed smooth dyadic partition of the nonzero integers \(g\); do not insert a sharp \(g\)-mask across this Poisson. Everything below is an exact comparison on these raw shifted unit-\(\ell_j\) rows, with the hard original \(\kappa\)-size cutoff if used. No extra local digit unit or local \(\kappa\)-unit is assumed. It removes all \(b\) not unit at \(r\) in the \(g\)-Fourier series and leaves the actual dense \(b\)-unit term unresolved.

## 1. Exact signed \(g\) completion

Keep actual \(u,r=p'V'\), \(c=ur\), original \(\ell_0\), common exterior signed high-\(a\) shift \(j\), and \(\ell=\ell_0+j\) with \((\ell,c)=1\). Set \(d=u-\ell g\). On a given smooth **signed nonzero** \(g\)-dyad of size \(G\ll_* F=N/P\), the compact weight \(W(g)\), including the original \(d_0=u-\ell_0 g\) envelope, satisfies \(W(0)=0\), uniformly smooth at the \(G\)-scale. The original support \(|g|\ll_*F\) is already enforced by the compact \(d_0,\ell_0,u\) frame; use a smooth dyadic partition on its nonzero integers. No arbitrary nonsmooth extra selector in \(g\) is removed. Every nonzero integer \(g\) on this support is a unit at \(c\) by the true prime size gaps, and \(d\) is automatically a unit at \(u\) since \(d\equiv-\ell g\pmod u\). Impose the exact \(r\)-unit at \(d\) before Poisson. With \(T=A\kappa\bar q\) on the necessary residue rings, the raw equality is
\[
 \sum_g W(g)\,1_{(d,r)=1}e_c(Tg\bar d)
 =\frac{e_c(-T\bar\ell)}r
   \sum_{b\in\mathbb Z}\widehat W(b/r)e_r(bu\bar\ell)\,
              S_r(-b\bar\ell,T\bar\ell).
 \tag{1}
\]
Indeed \(g/\!d=(u/\!d-1)/\ell\bmod c\) for true \(d\)-units, and the first term in the bracket has modulus \(r\) because \(u/c=1/r\). In the full \(r\)-residue Fourier sum put \(d=u-\ell g\), affine bijectively. This gives the exact positive Fourier sign in \(e_r(bu\bar\ell)\), the negative sign in the first Kloosterman argument, and the single factor \(1/r\) for the unnormalized Kloosterman sum. The physical weight never contains \(g=0\); even the \(r\)-completed expression followed by inversion has \(W(0)=0\). Real hat/chirp weights in the two inside slots are still evaluated at \(\ell_0\); they are not moved to \(\ell\). The old \(d_0\) is positive in its compact \(N\)-dyad, but nothing here supposes it is a unit at \(r\). For generic work the true \(b\)-aperture is \(\ll_*r/G\) by the \(G\)-scale smooth weight.

## 2. Exact local reverse Poisson on each \(v\mid b\)

Let \(1<v\mid r\) be one of \(p',V',r\). On the **full** series with \(v\mid b\) (including \(b=0\)), write \(b=v b_0\) and \(r_0=r/v\). The deleted local Kloosterman factor is exactly \(S_v(0,T\bar\ell\,\overline{r_0})=c_v(A\kappa)\), valid whether or not \(\kappa\) is a unit there. The remainder of (1) is the smaller ordinary \(g\)-Poisson transform with period \(r_0\), first argument \(-b_0\bar\ell\), and second \(T\overline{v\ell}\). Thus this full axis equals
\[
 \frac{c_v(A\kappa)}v\,e_c(-T\bar\ell)
   \sum_g W(g)\,1_{(d,r_0)=1}\,e_{r_0}(T\overline{v\ell d}).
 \tag{2}
\]
In particular the unit tests at deleted primes are exactly absent, and the \(g\) weight and support remain unchanged. Combining CRT, (2)'s phase is \(e_c(\kappa x_v\bar q)\) with
\[
 x_v\equiv -A\bar\ell\pmod{uv},\qquad
 x_v\equiv Ag\bar d\pmod{r_0}.
\]
For example the right combination is \(e_{r_0}(T\bar v\bar\ell(\bar d-\bar u))=e_{r_0}(Tg\,\overline{uvd})\), checking the scale. Each \(x_v\) is unit on its required gates. Use the literal Ramanujan expansion
\[
 c_v(A\kappa)=\sum_{\lambda\mid v,\;\lambda\mid\kappa}\lambda\,\mu(v/\lambda),
\]
since \(A\) is a unit at each genuine prime of \(v\). Thus the \(\lambda\) term is its exact scalar \(\lambda\mu(v/\lambda)/v\) and has \(c_0=c/\lambda,\ k=\kappa/\lambda,\ e_{c_0}(kx_v\bar q)\). This includes \(\lambda\) with the genuinely large \(V'\) prime, whether or not \(\kappa\) has additional powers; no “\(\kappa\)-unit” insertion has been made. The actual \(q\) is squarefree, \(k\ne0,(k,q)=1\) by the distinct inside labels and primitive digits, and the actual hard comparison on \(|\kappa|\) remains on \(|\lambda k|\) in the coefficient.

## 3. Recovered samples and strict bounds

Freeze the genuine primes of \(v\) at this step, including any \(\lambda\)-prime; the actual outer cost of the signed scalar after summing them is \(O_*(\lambda)\). Put \(J=J_o,R=R_o,I=S_i,S=JR,K=HI,\mathcal B=N^2I^2S\). For fixed freezes write \(L_0=N^2 S/v\) for the upper position scale. A single written \(m=1\) projective comparison (2) of [the native second Gram] uses \(C_0=NS/\lambda,\ Q=I^2\), true \(k\)-aperture \(K/\lambda\), and \(q\)-fiber energy \(E=O_*(H^2)\) for \(\lambda=1\), \(O_*(H^2/J)\) for \(\lambda=p'\), and \(O_*(H)\) for \(V'\mid\lambda\) (fix one digit first and solve the single residue of the other).

The actual sample multiplicity is one for singleton \(v\), for both cases \(\lambda=1,v\):
* For \(\lambda=1\), \(x_v\) at \(u\) recovers \(\ell_j\), hence the true \(\ell_0\) uniquely in its width \(O(P)<u\) at fixed \(j\). At the nondeleted right prime the equation \((A+\ell x_v)g=ux_v\) has a unit left multiplier \(A+\ell x_v=A u/d\); its genuine \(d\)-unit is still retained there. The true signed \(g\) size less than half this remaining prime recovers \(g\) uniquely.
* For \(\lambda=v\), \(x_v\bmod u(r/v)\) is precisely \(Ag/d\), with the actual \(d\)-unit at \(u\) and the nondeleted prime. The collision determinant is \(g d'_j-g' d_j=g d'_0-g'd_0\), bounded by \(O(FN)<u(r/v)\) by the true \(F<p',V'\) gaps. Reduced rational recovery uses \((g,d_0)=1\), \(d_0>0\), not primal \(d_0\)-units; hence it recovers \(g,d_0,\ell_0\).
For \(v=r\), at all retained primes \(x_v=-A/\ell_j\), so \(u\) recovers \(\ell_0\) as before and the actual multiplicity is \(O_*(F)\) over \(g\). Prime roles in the modulus are distinguished by size. In particular \(\ell_j\)-units are never replaced by an assertion about an unspecified inverse after shortening.

If \(p'\) still varies (i.e. \(v=V'\)), the moving outer \(p'\)-digit test is handled by exact two-digit IE, freezing \(p'\) only on the omitted-digit corrections. The row and energy factors each drop by \(J\) by fixing the omitted divisible digit first, also when the remaining digit is restricted modulo \(V'>H\). The roots repay the actual \(p'\) count. The actual real inside two-slot modes separate with bounded envelope from the outer \(\ell_0,u,r\) coordinates; the fixed shift and \(W(g)\) stay in the exterior weights when its exact physical sum has been restored. No new arithmetic comparison is transferred across a positive enlargement.

Thus Cauchy on the actual samples and the cited moment give the two relative bounds
\[
 \frac{\lambda\sqrt{L_0ME}\, I(NS/\lambda)}{\mathcal B},
 \qquad
 \frac{\lambda\sqrt{L_0ME}\, I^2\sqrt{K/\lambda}}{\mathcal B},
 \quad M=1\ (v\text{ singleton}),\ M=F\ (v=r),
\]
up to the usual soft factors and the original summable high-shift envelope. Their exact worst exponents over all \(v,\lambda\) are \(-.0273575\) and \(-.0134475\). The same conclusions hold for every signed \(G\)-dyad since \(G\le O(F)\). Apply exact inclusion–exclusion over \(p'\mid b,V'\mid b\), using (2) for both single axes and their intersection; in particular literal \(b=0\) is included only by that union. A conservative \(O(A^{-.012}\mathcal B)\) bound follows for the stated sum of axes. The surviving (1) with \((b,r)=1\) still contains the full global \(e_c(-T/\ell_j)\) and is not estimated.

[the unrestricted raw smooth-high target]: first-box-original-native-smooth-high-raw-shifted-target.md
[actual \(\ell_j\)-unit restriction]: first-box-original-native-smooth-high-ell-unit.md
[the smooth high extension]: first-box-original-native-smooth-l-many-left-smooth-high.md
[the native second Gram]: first-box-original-native-primitive-second-gram.md
[Finite residues and corners](check-first-box-original-native-smooth-high-unit-ell-g-poisson-axes.py).
