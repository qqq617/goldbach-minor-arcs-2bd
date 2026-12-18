# #478 clean natural same-cusp geometry: a true unilateral \(u\)-prime product sector

In the [clean same-cusp holomorphic transport](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-high-x.md), use the actual natural dual \(N\asymp L/G\), \(T\asymp S^3\), with all original restorations and clean physical/terminal tags as there. Restrict to \((u,L)=1\), \((\Theta,L)=1\), and \(0<X\le A^{.004000}\). Use \(D=rt_1,\ P=st_2,\ L=DP,\ B=t_1t_2,\ C=rs,\ U=J_0/G,\ J_0^2\asymp AG/S\). Set on the actual original \(Lu\) geometric row
\[
 d=(u,n',A\Theta),\qquad v=u/d,\qquad m=n'/d,\qquad n_0=A\Theta/d,\qquad
 b_l=\operatorname{rad}(v,m),\quad b_r=\operatorname{rad}(v,n_0),
\]
where \(\operatorname{rad}(v,m)\) means the radical of \((v,m)\). Then the sector
\[
                     b_l b_r\ge A^{.223000}
\]
has a strict power saving, including at \(v=u\) (and allowing arbitrary \((A,u)\)). The selector is an exact **unequal divisibility at \(u\)-primes**, after the genuine joint gcd reduction. It is not an \(L\)-prime Fourier mask, nor a small-\(v\) bound; the complementary all-\(u\)-unit near-primitive case is open. On small \(X\), the same bound also applies to the literal weight-two \(x/2\) if that exact leading part is used.

## 1. Complete local vanishing and the saving

Since \(d\) is the full joint gcd, \((v,m,n_0)=1\); hence \(b_l,b_r\) are coprime. Unit CRT at \(L,u\) separates the normalized \(L\)-factor \(\ll_*S^{-2}\) since \(A\Theta\) is an \(L\)-unit. At \(u\), reduce the complete sum by \(d\) using the constant number \(\varphi(u)/\varphi(v)\) of unit lifts per unit modulo \(v\). The resulting normalized \(v\)-sum is multiplied by the scalar \((\varphi(u)/u)/(\varphi(v)/v)\le1\); the CRT unit \(\bar L\) does not affect any valuation. At a prime \(p\mid b_l b_r\) exactly one of the two **reduced** arguments is divisible by \(p\). If \(p^e\Vert v\) with \(e\ge2\), average over shifts \(x\mapsto x+j p^{e-1}\) on each unit reduction modulo \(p^{e-1}\). The phase derivative \(m-n_0/x^2\bmod p\) is a unit (also for \(p=2\)), so the complete kernel is exactly zero. At \(e=1\), the local complete sum is the Ramanujan value \(-1\). At all other primes of \(v\) apply Weil with joint gcd one. On every retained nonzero row this gives
\[
        \frac{|S_{Lu}(n',A\Theta)|}{Lu}
          \ll_* S^{-2} v^{-1/2}(b_l b_r)^{-1/2}.
 \tag{1}
\]
No prime appearing in \(A\) is removed from this argument by assumption.

Keep the literal outside factor \(1/U=G/J_0\) of the true first Voronoi and the normalized Bessel \(O_*(\min(1,X))\). The first mode is exactly
\[
 \alpha_{n'}=G^{-1}\sum_{k\ne0}w(k/G)e_P(\sigma_0 k\bar D n').
\]
Use the complete \(P\)-period \(L^1\ll_*P/G\) of the [independent small joint-conductor proof](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-u-joint-conductor.md), including its explicit removed \(k=0\) atom. In the progression below \(d b_l\mid d v=u\), so \((d b_l,P)=1\) **on every actual row**. Thus on the true nonzero dyad
\[
        \sum_{d b_l\mid n'}|\alpha_{n'}|
          \ll_* \frac{N}{G d b_l}+\frac PG ,
 \tag{2}
\]
where the final incomplete period is retained exactly. Both compact real Arch and k-separated modes are those of the original first Voronoi; any negative common arm reflects the signs, and no arbitrary h, k or spectral cut is made.

## 2. Ordered count and actual transition budget

Write \(a=(d,A)\), \(w_0=d/a\). Choose the true packed \(\Theta=B h+C\ell\) first, \(O_*(S^2)\) values; its original coefficients are uniformly bounded. Then choose \(a\mid A,w_0\mid\Theta\), recovering \(d=a w_0\) uniquely at divisor cost. These choices give \(n_0=A\Theta/d\) and thus divisor-many choices \(b_r\mid n_0\), all before a left-prime label is taken. There is no divisor count at zero. At each true dyad \(b_l\asymp B_l\), sum actual possible \(b_l\) by \(O(B_l)\) integers, not actual prime sets. Coprimality to \(b_r\) and the retained exact gcd are just passing gates in this upper count: require \(b_l b_r\mid v\), and \((d b_l,P)=1\) (automatic if \(u=d v\) attains its true unit gate). For \(v\asymp V=U/(X d)\), the sum of \(v^{-1/2}\) along these multiples is \(O(V^{1/2}/(b_l b_r))\). There is no unabsorbed \(+1\): if the dyad admits a positive multiple then \(b_l b_r\ll V\); otherwise the corresponding contribution is empty.

Combine this sum with (1) and (2). On each retained dyad \(b_r B_l\gg A^{.223000}\), the first term of (2) costs \(O_*(N V^{1/2}/[G d (b_r B_l)^{3/2}])\) before the \(S^{-2}\); the final period costs at most \(O_*(P V^{1/2}/[G (b_r B_l)^{1/2}])\). More exactly its denominator is \(b_r^{3/2}B_l^{1/2}\), which is bounded below by the stated product power. The right-unit true prime tuple is fixed during this count. The \(S^{-2}\) from the complete kernel cancels the \(O_*(S^2)\) packed support, not an extra averaging factor. Substituting \(V=U/(Xd)\) and dropping only the helpful \(d^{-3/2}\), \(d^{-1/2}\), respectively, gives the relative bound
\[
 \min(1,X)X^{-1/2}\,O_*\!\left[
       \frac{N}{G\sqrt U}\,(A^{.223000})^{-3/2}
      +\frac{P}{G\sqrt U}\,(A^{.223000})^{-1/2}
                      \right] .
 \tag{3}
\]
Here \(1/U\) is counted once, before taking the original normalized four-prime average. The factor \(\min(1,X)X^{-1/2}\le1\) for either side of actual transition. The same normalization holds for the small-\(X\) literal leading test \(x/2\).

Writing \(\sigma=\log_A S,\ g=\log_A G\), the two exponents at worst \(X=1\) are
\[
  (17\sigma-1-7g)/4-\tfrac32(.223000),\qquad
  (9\sigma-1-3g)/4-\tfrac12(.223000).
\]
On the frozen clean rectangle their relative maxima are \(-.00456625\) and \(-.04967625\), giving strict native margins \(-6329/(8\cdot10^6)\) and \(-186769/(8\cdot10^6)\), with the single \(+.001492\) conversion after the half. Fixed dyadic and subpower allowances are chosen below these margins. Nonvacuity of \(v=u\) in this selector does not require a common divisor: e.g. whenever \(A\) has a true large prime factor \(p\asymp A^{.224}\) disjoint from \(L\), take \(u\asymp U\) divisible exactly once by \(p\), \(n'\) coprime to \(u\), and a true packed \(\Theta\) coprime to \(L\). Then \(d=1\) and \(b_r\ge p\). This only illustrates compatibility of the actual integer supports and does not assert any positive lower bound.

[Finite complete-prime-power, gcd and native-corner check](check_478_uncut_common_two_address_whole_e_same_cusp_u_unilateral.py).
