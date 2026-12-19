# Unit short shifts in the positive \(n\)-projection of the pure high product

**Scope.** This is a sufficient **positive** norm for the exact pure \(S_r(n,b)S_c(-n,B)\) contribution of [the right collision removal] after [the left additive axis]. It is not a selector in the original signed smooth-high table. In this sufficient norm the zero and nonunit short shifts are small; the genuinely signed **unit** short-shift covariance left below is open.

Put \(c=ur,\ r=p'V'\), \(I=S_i,\ J=J_o,\ C=NS_o,\ D=C/P,\ G\ll F=N/P,\ K=HI\), and \({\cal B}=N^2I^2S_o\). At fixed common real mode and exterior high shift \(j\), group the actual coefficient as
\[
 A_c(B)=\sum_{\substack{q,\kappa\\A\kappa\bar q=B\; (c)}} b(q,\kappa).
\]
Keep its true digit/prime filters, distinct inner labels and any retained original \(\kappa\) cutoff. A prime-coordinate additive mean is the uniform average in that coordinate of the CRT array. Write \(A_c^\circ\) for \(A_c\) with **all three** such means projected off. In the Kloosterman transform
\[
 K_c(n)=\sum_{B\bmod c}A_c(B)S_c(-n,B)
\]
one can replace \(A_c\) by \(A_c^\circ\) exactly, because each local unit root has zero sum against its full additive \(B\)-coordinate.

## 1. The actual projection and a positive test

Use the Fourier convention \(\widehat W(t)=\int W(y)e(-ty)\,dy\). Take
\[
 W(y)=\sum_{k\ge0}2^{-b_0 k}e^{-\pi(y/2^k)^2},\qquad
 \widehat W(t)=\sum_{k\ge0}2^{-(b_0-1)k}e^{-\pi(2^kt)^2}
\]
with any fixed decay parameter \(b_0>2\). Thus \(W(y)\gg_{b_0}(1+|y|)^{-b_0}\), and \(\widehat W\ge0\). Let
\[
 Z_{c,W}=c^{-2}\sum_{n\in\mathbb Z} W(n/D)|K_c(n)|^2.
 \tag{1}
\]
It is legitimate to drop the \(n\)-unit mask **here** by positivity. No such drop is made in the original pure product. In the normalized \(b,n\) expression for that product, the actual \(b\)-coefficient is the periodized \(\widehat W_g(b/r)\) supported on \(b\)-units. Consequently \(G_c(n_r)=\sum_{b\bmod r}^* \widehat W_g^{\rm per}(b/r)S_r(n_r,b)\) satisfies \(\sum_{n_r}|G_c(n_r)|^2\ll_*r^3G\): the complete Kloosterman matrix has operator norm \(r\), and finite Parseval gives periodized \(b\)-weight energy \(O_*(rG)\): the periodized coefficient is exactly the finite transform of the original signed physical \(g\)-list, which has \(O(G)\) bounded-amplitude values in distinct residues since \(G\ll r\). The actual \(\ell\)-weight is \(\widehat W_\ell(n/c)e(-nj/c)\). In each \(n\bmod r\) progression its squared norm after division by \(W(n/D)\) is \(O_*(P^2D/r)\), by its original Schwartz decay and the genuine \(D/r\asymp F\gg1\). Cauchy with the scalar \(1/(cr)\), and then over the actual \(O_*(C)\) moduli, gives the sufficient bound
\[
 |\mathcal T|\ll_*\sqrt C\,P\sqrt{DG}\left(\sum_c Z_{c,W}\right)^{1/2}.
 \tag{2}
\]
The real mode and original shift multiplier have the same summable envelopes as in the parent. This estimate retains no artificial short \(b\)-window.

The written \(m=1\) projective moment in [the previous primitive second Gram, §3](first-box-original-native-primitive-second-gram.md) applies to the additive-unit transform of \(A_c\):
\[
 \|A_c^\circ\|_2^2
   =\frac1c\sum_{x\bmod c}^*
       \left|\sum_B A_c(B)e_c(Bx)\right|^2,\qquad
 \sum_c\|A_c^\circ\|_2^2
   \ll_*\frac{(C^2+I^2K)I^2H^2}{C}.
 \tag{3}
\]
The moving \(p'\)-digit tests are kept by the exact two-digit inclusion–exclusion inside this positive norm. In an omitted-digit term freeze true \(p'\): actual energy drops by \(J\) and the sum over the \(p'\) freezes repays that factor on the squared-norm level. Fixed-label and modulus-unit gates are as in the parent. This analytic numerical estimate is relative to that exact written input, which in turn uses [Codex 571, §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) and [573, §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md). No new proof of the whole inherited projective estimate is claimed here.

## 2. Poisson and the nonunit shifts

Open \(K_c\) in (1) and Poisson in \(n\) on each Gaussian; absolute convergence of the weighted sums permits summing the Gaussian scales. The exact result is
\[
 Z_{c,W}=\frac{D}{c^2}\sum_{v\in\mathbb Z}\widehat W(Dv/c)T_c(v),\qquad
 T_c(v)=
 \sum_{\substack{x\bmod c\\(x(x+v),c)=1}}
 \sum_{B,B'\bmod c} A_c(B)\overline{A_c(B')}
          e_c(B/x-B'/(x+v)).
 \tag{4}
\]
Indeed the finite \(n\)-phase is \(e_c(n((x+v)-x))\); the complete residue factor is already present in this Poisson identity. For every \(v\), \(T_c(v)\) is an inner product across a **partial permutation** of unit \(x\)-coordinates. Both inputs can be centered; ordinary finite Parseval therefore gives \(|T_c(v)|\le c\|A_c^\circ\|_2^2\). At \(v=0\) this is the equality \(T_c(0)=c\|A_c^\circ\|_2^2\).

For every true \(t\mid c\),
\[
 \frac D c\sum_{v\in t\mathbb Z}\widehat W(Dv/c)
 \ll_{b_0} D/c+1/t
\]
by summing each Gaussian scale, including the actual zero term. Thus the union \(v=0\) or \((v,c)>1\) in (4) costs \(O_*((D/c+1/J)\|A_c^\circ\|_2^2)\). This proof also controls all \(v\)-tails and does not assume that nonzero \(u\)- or \(V'\)-multiples are absent. The original closed frame has \(D/c\asymp1/P\ll1/J\) and \(\log_A J\ge.059830\). In (2)–(3) one has \(P\sqrt{DG}\le O_*(\sqrt{NC})\); before the saving the two relative maximal powers are \(+.0038925,+.0178025\). After the density under the square root the worse power is at most \(-.0121125\) (the exact correlated maximum is \(-.0134475\)); in particular the change is \(O(A^{-.011}{\cal B})\) at the sufficient-bound scale with sufficiently small fixed soft losses. Equivalently the nonunit-shift contribution itself is \(O_*(J^{-1}\sum_c\|A_c^\circ\|_2^2)\) at the positive projection scale.

## 3. Exact remaining unit covariance

For unit \(v\), \(y=x/(x+v)\) sends the root domain to \(y,1-y\) units. At each prime \(t\mid c\), it gives the exact local factor
\[
 e_t\bigl(-(B+B')\overline{(c/t)v}\bigr)
 S_t\bigl(B'\overline{(c/t)v},B\overline{(c/t)v}\bigr)-1.
\]
The full arithmetic kernel on the **uncentered** table is the product of these three factors. In particular it is not the pure full Kloosterman minus a single global \(1\): an excluded \(y_t=1\) is a local hole. On the centered table every term with a local constant vanishes, by summing that \(B_t\) coordinate. Thus the exact remaining unit-\(v\) part of (4) may be written with \(A_c^\circ(B)\overline{A_c^\circ(B')}\) and kernel
\[
 e_c\bigl(-(B+B')\bar v\bigr)\,S_c(B'\bar v,B\bar v).
 \tag{5}
\]
Equivalently use the original rational coefficient table and keep the full local inclusion–exclusion. In its pure full Kloosterman factor the two arguments can be scaled to \((A\kappa', A\kappa\,\overline{v^2q q'})\); this changes neither the signed outer phase nor the local corrections when the table is uncentered. Formula (5) is the open all-unit short-shift covariance of this positive comparison, not a bound or a transfer to any old signed selector.

[the right collision removal]: first-box-original-native-smooth-high-g-poisson-double-unit-corrections.md
[the left additive axis]: first-box-original-native-smooth-high-pure-product-u-axis.md
[Finite and exact corner checker](check-first-box-original-native-smooth-high-positive-n-projection.py).
