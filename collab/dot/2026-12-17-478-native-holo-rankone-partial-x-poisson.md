# #478 rank-one ordinary grid: exact common shifted-inverse row after partial Poisson

This is an **equivalent** new orientation, not a signed estimate. Scope the original centered two-neutral κ2 comparison after [whole-source formal d=E=1 collapse](2026-12-17-478-native-holo-mobius-total-row.md), **unit b, trivial terminal, no auxiliary, Hecke divisor one**, with actual shared original \(r,s,r',t\) and literal positive g profile. Use the [double center](2026-12-17-478-native-holo-rankone-double-neutral.md) with the bias corrections \(1/t,1/r'\). Work on the remaining ordinary-X dyads. To derive a clean identity keep \(f\perp L\) (already paid its true complement) but restore any other x-dependent primitive selectors that one wants to reuse (each was separately small in absolute value). In particular no artificial restriction \((\xi_0,f)=1\) is made. The only extra easy unit restrictions below depend on the **right** indices, not on the x variable to be completed. This does not reinterpret a signed hard original-q or d submask. Same f inverse residue is kept exactly.

## 1. Shared integer grid and permitted unit axes

Use \(p=rs,\ Q=tr',\ L=pQ\), \(f\) the positive geometric cofactor, and physical \(\xi\eta-f\varkappa=A\). The original raw x-summation unit at f gives \((\eta,f)=1\); let \(0\le\eta_0<f\), \(0\le\xi_0<f\) be the residues with
\[
 \eta=\eta_0+f y,\qquad \xi=\xi_0+f x,\qquad
 \xi_0\equiv A\overline{\eta_0}\pmod f .
\]
Thus \(\eta_0\) unit f, whether or not A is. Set \(y'=y-\sigma g\), \(\eta'=\eta_0+f y'\), with true \(g>0\), \(\sigma=\pm1\) the actual original right phase sign (no symmetric extension of g). Reflect the real h sign in its hat if necessary, so use \(x'=x+h\), \(\xi'=\xi_0+f x'\). The quartic local tests are now
\[
 t:\ \xi\eta=A;\quad r':\ \xi\eta'=A;\quad s:\ \xi'\eta=A;\quad r:\ \xi'\eta'=A
\]
in their respective fields, first two centered. This directly follows by adding/removing \(fh,fg\) in the exact rank-one carrier; no determinant restriction across \(\xi_0,\eta_0\) is relaxed. At s and r the original x unit already requires \(\eta,\eta'\) respectively units. At t, if \(t\mid\eta\) then the center reduces to its passive coefficient \(-1/t\); since \(\eta\ne0\) (s-unit), read t from its actual prime divisors and gain \(O(1/S)\) in the same absolute count. Likewise \(r'\mid\eta'\) forces its passive coefficient, and \(\eta'\ne0\) is true by r unit, so again read from a nonzero integer and gain \(O(1/S)\). Both together use the same union absolute bound or both exact little factors. Already paid integer-zero/hyperbola branches remain paid. Thus assume
\[
                    (\eta,st)=(\eta',rr')=1
\]
in the exact row to follow. These opposite unit masks depend only on \(\eta_0,y,g\) and actual true primes, not x or h.

With \((f,L)=1\), each prime imposes one root \(X_j\): \(X_j=f^{-1}(A\overline{\eta}-\xi_0)\) in the t,s fields, and \(X_j=f^{-1}(A\overline{\eta'}-\xi_0)\) in the r′,r fields. Put \(X_Q\) the CRT pair for t,r′ and \(X_p\) for s,r. An integer \(B\) fixed by \(y,y'\) and prime labels with
\[
 B\equiv y\pmod{s t},\qquad B\equiv y'\pmod{r r'}
\]
therefore gives a true unit \(\eta_0+fB\bmod f L\), and both roots use the same reciprocal of this shifted integer in their own prime factors. Its f residue is exactly the original \(\eta_0\).

## 2. Finite Fourier signs and the exact arch cancellation

Use \(\widehat V(c)=\int_{\mathbb R}V(t)e(-ct)dt\). Absorb the fixed reflection of h in the original \(F\); the actual short h test remains \(\widehat F(Hh/p)\) and \(F\) compact on its original real digit interval. At fixed f,η₀,y,g all the true double-Poisson real factors can be written \(W_{f,\eta_0,y,g}(x+\rho)\), where \(\rho=\xi_0/f\): physical \(\xi=f(x+\rho)\) and \(\eta=\eta_0+fy\), and original positive g-weight/phase fixed during this x step. This exact notation does not freeze the shared fractional inverse residue. The functions may be complex; no positivity or separability of the joint arch in x and y is needed, since here y is fixed.

At fixed x the two left true-prime equations select exactly the coordinate class \(h\equiv X_p-x\pmod p\). Use the **finite exact p-unit digit coefficient** from the first progression Poisson **before** making the signed partial completion:
\[
 \frac{R}{p}\sum_{\substack{\ell\in\mathbb Z\\(\ell,p)=1}}
       F(\ell/H)e_p(-\ell (X_p-x))
       =\frac1H\sum_{(\ell,p)=1} F(\ell/H)e_p(-\ell (X_p-x)).
\]
This is not just the all-digit Fourier arm. Equivalently, for \(h_0=X_p-x\), progression Poisson gives the right side as the exact four-arm combination
\[
 \sum_{h\equiv h_0(p)}\widehat F(Hh/p)
 -\frac1r\sum_{h\equiv h_0(s)}\widehat F(Hh/p)
 -\frac1s\sum_{h\equiv h_0(r)}\widehat F(Hh/p)
 +\frac{F(0)}H .
\]
Here H<p and the original compact digit has no other p-multiple. For the first term use progression Poisson \(p^{-1}e_p(\ell h_0)\) times \(pF(-\ell/H)/H\) and reflect \(\ell\); the two omitted-coordinate arms follow with their smaller modulus and exact \(1/r,1/s\), and the last is the joint omission. Since the local x at each retained s/r is a unit, each solved h coordinate is unique; the four arms may thus be recombined at the exact same unit fibre, without any ordinary estimate of omitted arms. This is a Poisson frequency \(\ell\), **not** the already fixed Hecke divisor one. Neutral centered product is
\[
 \frac1Q\sum_{j_0\bmod Q}^{*} e_Q(j_0(x-X_Q)).
\]
For \(a=\ell/p+j_0/Q\), doing the actual x-Poisson on the translated arch gives
\[
 \sum_{x\in\mathbb Z} W(x+\rho)e(a x)
   =\sum_{k\in\mathbb Z}
       e(-\rho(a-k))\,\widehat W(k-a).
\]
Set \(j=j_0-kQ,\ \gamma=\ell Q+j p\), so \(a-k=\gamma/L\) and \((j,Q)=1\) persists. The remaining two root phases are
\[
 e_p(-\ell X_p)e_Q(-j X_Q)
   =e_L(-A\overline f\,\gamma\,\overline{\eta_0+fB})
       e_L(\xi_0\overline f\,\gamma).
\]
For each actual γ, reciprocity \( \bar f/L+\bar L/f\equiv1/(fL)\bmod1\) proves
\[
 e_L(\xi_0\bar f\gamma)e(-\rho\gamma/L)
       =e_f(-\xi_0\bar L\gamma).
\]
Thus the indicated physical real phase **cancels exactly**, not up to an error to be summed. In this convention \(\xi_0=A\overline{\eta_0}\bmod f\), so the final total phase is exactly
\[
                  e_{fL}\!\left(-A\gamma\,
                              \overline{\eta_0+fB}\right).
\]
Using the conjugate Fourier convention reverses γ and the three matching phases together; it produces the conjugate phase, with the same cancellation. The two signed original \(U=\pm g\) alternatives only change \(y'=y-\sigma g\) and hence B; nothing changes sign in the inverse relation \(\xi_0\eta_0=A\bmod f\). Both waves contained in the actual original κ2 integral remain in W.

In particular the resulting same-weight partial row is the exact sum
\[
 \frac1{H Q}
 \sum_{\eta_0\in U_f}\sum_{y\in\mathbb Z}\sum_{g>0}
 \sum_{\substack{\ell\in\mathbb Z\\(\ell,p)=1}}\sum_{\substack{j\in\mathbb Z\\(j,Q)=1}}
  F(\ell/H)\,\widehat W_{f,\eta_0,y,g}(-\gamma/L)\;
  e_{fL}(-A\gamma\overline{\eta_0+fB}),
\]
with the original normalized g profile, true unit masks and other already separated scalar weights understood (no change of the original outer physical normalization). Complete real modes/finite initial cut, then use the actual Schwartz limits, just as in the two-coordinate Poisson proof; no replacing short h by all h at fixed broad Fourier cutoff without its exact Poisson. The sums over y and g are in the genuine positive/right and signed dual caps, not independent η₀ and ξ₀ samples. On original near-physical equalities \(F_*\asymp_*N/F,\ y\) has scale \(K/P_o\asymp_*F\), actual \(g\asymp G\asymp_*F\), and \(W\) in x has true ordinary aperture \(Y/(\mu p)\asymp_*R/\mu\) (over the moderate Hankel ratios), so its γ-tail is at genuine \(L\mu p/Y\asymp_*L/R\) there. These powers follow from \(AFH=N^2S^2\) and the literal \(J_v,K_v\), not nominal square boxes. ℓ remains in the true compact **p-unit** F support. Consequently \((\gamma,L)=1\) at every true prime, and γ retains its shared class \(\ell Q\bmod p\) and primitive \(j\bmod Q\); it is not a free uniformly weighted γ interval.

This exact single shifted inverse now contains the original common f-inverse and the two distinct true-prime y shifts as **one** modulus \(fL\). Full completion over η₀ and all y can return the original spectral right k-family, so it gives no automatic gain. No independent residue or stand-alone Fourier marginal estimate for the mixed row is claimed here. The outstanding signed correlation uses the actual positive g/short h quotient geometry in this identity.

[Finite exact sign and phase check](check_478_rankone_partial_x_poisson.py).
