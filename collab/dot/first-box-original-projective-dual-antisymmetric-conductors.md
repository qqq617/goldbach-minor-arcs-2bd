# Exact antisymmetric divisor and proper-conductor structure of the whole projective dual

**Scope.** This is an exact arithmetic/real-mode interface for the **whole** dual side of the written primitive projective sign change, as applied to a common finite-slope \((q,\kappa)\) packet. It is not an estimate of the signed high product, not a change of the positive \(n\)-projection, and not a new large-sieve theorem. The coprime cross-\(q\) sector is specified throughout. Original-side ray corrections, noncoprime terms, and the high full conductor remain to be estimated if this interface is used.

Use [#567, equation (3)] with the pinned [#520 radial pair]. Put \(T=C\sqrt V\), with \(q,q'\asymp Q\), \(0<|\kappa|,|\kappa'|\ll K<Q\), \(V\asymp Q/K\) power-large, and both ratios primitive. The actual \(m=1\) packet uses its common real modes and moving-label rules, not arbitrary coefficients depending on the projective sample. For the exact coprime cross \((q,q')=1\), put
\[
 M=q q',\qquad \Delta=\kappa q'-\kappa' q,\qquad D=M/T .
\]
Then \((\Delta,M)=1\) and \(\Delta\ne0\). At the genuine finite slopes the pair factor is \(e_M(-\Delta y\bar c)\), extended by zero when \((c,M)>1\). In particular the infinity direction has value zero. Both sides use the same unoriented half-plane \(c\ge1\): the simultaneous sign reversal preserves the projective factor, and the integer \(c=0\) axis vanishes, so exactly the same factor \(2\) divides both oriented full-plane sums. The projective real norm is \(r(c,y)=\sqrt{V c^2+y^2/V}\).

## 1. The exact full-ray operation is not \(P_D\)

Write \(P_{M,D}=\sum_{d\mid M}\mu(d)P_{D/d}\) as in the written sign change. At a primitive direction it is exactly \(\sum_{a\ge1,(a,M)=1}W(a r/D)\), with the same radial \(W\) as #520. Homogeneity of the finite-slope factor on units gives
\[
 \sum_{\substack{c\ge1,\,y\in\mathbb Z\\(c,y)=1}}
       P_{M,D}(c,y)\,e_M(-\Delta y\bar c)1_{(c,M)=1}
   =\sum_{c\ge1,\,y\in\mathbb Z}W(r(c,y)/D)\,
       e_M(-\Delta y\bar c)1_{(c,M)=1}.                      \tag{1}
\]
Explicitly, if primitivity is inserted by \(\sum_{d\mid(c,y)}\mu(d)\) first, put \((c,y)=d(c_1,y_1)\); then \((d,M)=1\) and the real scale is \(ad\). For each \(h=ad\), \(\sum_{d\mid h}\mu(d)=1_{h=1}\). Thus the \(d\) disappearance is exact only **after keeping the full \(a\)-ray sum with its \(M\)-gate**. Neither one ray summand nor a previously substituted \(P_D\) has this cancellation. All these rearrangements converge absolutely, since the radial weight has the stated polynomial decay in two dimensions. The original-side \(P_T-P_{M,T}\) remains a separate term.

## 2. Exact complementary divisors, including the periods

Define the partial Fourier transform by
\[
 \widetilde W(x,t)=\int_{\mathbb R}W(\sqrt{x^2+y^2})e(-ty)\,dy .
\]
It is even in each coordinate and \(\widetilde W(x,t)=-\widetilde W(t,x)\). For a single base Gaussian this is
\(2\pi(x^2-t^2)e^{-\pi(x^2+t^2)}\). In the \(a=2^j\) scale pair of #520 the two terms are
\[
 2\pi a\bigl((x/a)^2-(a t)^2\bigr)e^{-\pi((x/a)^2+(at)^2)}
 +2\pi a\bigl((a x)^2-(t/a)^2\bigr)e^{-\pi((a x)^2+(t/a)^2)} ,
\]
with the original weight \(2^{-12j}\). They exchange with opposite signs under interchanging \(x,t\).

At fixed \(c\) in (1), Poisson in \(y\) has width \(D\sqrt V=M/C\) and exactly the class \(\beta\equiv\Delta\bar c\bmod M\). Thus, **including \(T/D\)**, the dual contribution of each pair is
\[
 CV\sum_{\substack{c\ge1,\,\beta\in\mathbb Z\\
                  (c,M)=1,\ c\beta\equiv\Delta\pmod M}}
   \widetilde W(c/X,\beta/Y),\qquad
 X=M/(CV),\quad Y=C .                                      \tag{2}
\]
There is no missing finite residue factor and \(X\) is pair-dependent, not replaced by \(QK/C\) in the identity.

When \(c\beta\ne\Delta\), the actual product satisfies \(|c\beta|\gg M\), since \(|\Delta|\ll QK\ll M\). Then \(|(c/X)(\beta/Y)|\gg V\). Each paired Gaussian is exponentially small in this product, even if just one coordinate is large. Keeping half of its Gaussian decay to sum the integer lattice gives a total wrap contribution
\[
 O\bigl(CV(1+X)(1+Y)e^{-c_0V}\bigr).
\]
Indeed at scale \(a\) the remaining lattice count is bounded by the product of \(1+\)each Gaussian width, with widths \((Xa,Y/a)\) or \((X/a,Ya)\); the \(2^{-12j}a\) scale weight is summable. This avoids assuming Schwartz decay in each coordinate uniformly over the dyadic mixture.

Consequently (2), with a power-small error after the actual polynomial-size sums, is \(CV\,\mathscr D_{X,Y}(\Delta)\) where
\[
 \mathscr D_{X,Y}(\Delta)
 =\sum_{\substack{m,b\ge1\\mb=|\Delta|}}\widetilde W(m/X,b/Y).
 \tag{3}
\]
The divisor \(m\leftrightarrow b\) gives the exact \(\mathscr D_{Y,X}=-\mathscr D_{X,Y}\), and in particular exact zero at \(X=Y\). This does **not** kill a generic unequal pair of scales. Because \(\Delta\) is a unit modulo \(M\), both divisors are already units there. No new q-mask can be discarded in unrelated overlaps.

## 3. Exact cancellation at the same proper projective conductor

Each paired Gaussian, with optional symmetric real dyad partition on its two axes, is a sum of terms \(f(x)g(y)-g(x)f(y)\). For the following envelope take a fixed smooth compact f-dyad away from zero, smooth g with the inherited decay, and \(z=\Delta/(XY)\); g can be taken even, or equivalently use \(|\Delta|\) away from zero. The finite support and fixed smooth seminorms are part of the envelope hypothesis. Swapping the second divisor in (3) turns the kernel into
\[
 \sum_m 1_{m\mid\Delta}
 \left[f(m/X)g\!\left(\frac{\Delta}{mY}\right)
       -f(m/Y)g\!\left(\frac{\Delta}{mX}\right)\right].       \tag{4}
\]
These are the same exact real test and same determinant, not two estimates.

On primitive \(v=(q,\kappa),w=(q',\kappa')\), one has \(m\mid\det(v,w)\) exactly when their projective lines mod \(m\) agree. For example over \(p^e\), choose a unit coordinate of \(v\); the determinant imposes scalar proportionality, and primitivity of \(w\) forces that scalar to be a unit. CRT gives the general case. Let \(J_m=m\prod_{p\mid m}(1+1/p)\), and let \(P_l\) denote the exact primitive projective projection kernel in **counting measure** on \(\mathcal L_l\). The identity operator on \(\mathcal L_m\) splits into lifts from \(l\mid m\) whose kernels are
\[
 \frac{J_l}{J_m}P_l(\lambda\bmod l,\lambda'\bmod l).
\]
This follows by tensoring the local successive conditional-expectation differences; a lift has the stated reciprocal fiber size, also for prime powers. Therefore the exact coefficient at primitive conductor \(l\) in (4) is
\[
 A_l(z)=\sum_{h\ge1}\frac{J_l}{J_{lh}}
 \left[f(lh/X)g\!\left(\frac{zX}{lh}\right)
       -f(lh/Y)g\!\left(\frac{zY}{lh}\right)\right].
\]
The Euler expansion, including powers already dividing \(l\), is
\[
 \frac{J_l}{J_{lh}}
  =\frac1h\prod_{\substack{p\mid h\\p\nmid l}}\left(1-\frac1{p+1}\right)
  =\frac1h\sum_{\substack{e\mid h\\(e,l)=1}}\rho(e),
 \qquad \rho(e)=\mu(e)\prod_{p\mid e}(p+1)^{-1}.
\]
If \(p\mid l\), adding any power of \(p\) to \(h\) changes only the \(1/h\) factor. Write \(\Phi_z(t)=f(t)g(z/t)/t\). For every actual \(e\) in this signed expansion the bracket is
\[
 \frac{le}{X}\sum_{k\ge1}\Phi_z(lek/X)
 -\frac{le}{Y}\sum_{k\ge1}\Phi_z(lek/Y).
\]
Both have the identical integral \(\int_0^\infty \Phi_z(t)\,dt\); it cancels **for the same \(e,l,z\)**. The coefficient of this bracket is \(\rho(e)/e\). For the stated fixed compact dyads, one-dimensional Poisson gives, including any fixed real \(z\)-derivatives,
\[
 |A_l(z)|\ll \min\!\left(1,\frac{l}{\min(X,Y)}\right).
\]
Indeed split \(e\) at \(\min(X,Y)/l\); the bracket is \(O_N((le/\min(X,Y))^N)\) below it and \(O(1)\) above it, while \(|\rho(e)|/e\le e^{-2}\). These derivative envelopes extend to separating the bounded normalized pair coordinates on the compact dyads; \(X/X_0=(q/Q)(q'/Q)\) and \(z=V(\kappa/q-\kappa'/q')\) are the actual smooth quantities. No estimate for the high full conductor or the global Gaussian-scale tail is inferred from this fixed-mode inequality.

Finally, all switches above exclude \(\Delta=0\) on the true coprime cross. If extending an auxiliary comparison to all pairs with signed \(\sum_{j\mid(q,q')}\mu(j)\), choose one common value for the \(\Delta=0\) extension: primitivity forces then \((q,\kappa)=(q',\kappa')\), so the literal shared-q Möbius sum cancels that value. One must not swap a zero complementary divisor or infer this cancellation after bounding separate positive norms.

[#567, equation (3)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/567-primitive-directions-at-prime-level.md
[#520 radial pair]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/520-a-fourier-sign-with-positive-ray-sums.md
[Finite structural checker](check-first-box-original-projective-dual-antisymmetric-conductors.py).
