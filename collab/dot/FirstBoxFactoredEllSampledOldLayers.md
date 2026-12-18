# Two or more omitted right primes in the sampled opposite-cusp cuspidal spectrum

In the exact signed nonzero-n, distinct-four cusp of 316a2f3f, use the pooled q-coefficient square of 862998a8. This note pays **cuspidal old packets whose base conductor omits at least two of the four actual right primes**, including holomorphic, regular Maaß and exceptional cuspidal terms and the entire original d-unit Möbius expansion. New packets, packets missing just one right prime, and the continuous spectrum remain open. This is a strict estimate for those spectral terms in the positive sufficient sampled comparison, not a bound on the whole cusp, its generic new spectrum, or a projected wide-h form.

## 1. Actual cusp and exact level of the arithmetic gate

First remove \(r\mid A\) by the positive fourth-norm triangle **before** expanding the sampled table. Divisor-many such right slots are \(O_\epsilon(A^\epsilon K)\) pointwise; on the nonnegative enlarged sample of 316a2f3f their fourth cost, relative to \(C^2(SK)^2/b^2\), is \(O_\epsilon(A^\epsilon(P/N)(K/S)^2)\). This is a removal in a sufficient positive comparison, not a signed right-mask after the trace. Hence \((A,bm)=1\), since b was already a unit at A. Also \(k=B_m/q\) is a unit at all right \(r\mid m\) and \(0<|n|\ll_\epsilon A^\epsilon F\) implies \(r\nmid n\).

Use the original \((d,Ab)=1\) gate exactly. There is no q-dependent d gate in the enlarged parent. Write 
\[
  1_{(d,Ab)=1}=1_{(d,bm)=1}\sum_{e\mid A,\ e\mid d}\mu(e);
\]
here \(r>d\) at the smooth d-range, and \(e\) shares no factor with \(bm\). For each such e the cusp level is \(L_e=bme\), relative exact divisor \(bm\), and the geometric weight \(1/(d\sqrt{bm})\) is unchanged. In particular **the width does not become \(\sqrt{bme}\)**. This is the standard pair \(\infty,1/e\) with relative \(W_{bm}\), as in the primary cusp geometry of [#295](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md#1-两个尖点合并两个频率). The prefactor in front of the normalized trace is \(Q P_* \sqrt{bm}\), \(Q=S/b,\ P_*=PA^{o(1)}\). The signs of n and k give the indicated same- or opposite-sign formula, with no holomorphic part on the opposite-sign side.

At fixed signed dyads \(J\asymp|n|,\ T\asymp|k|\), \(1\ll J\ll_\epsilon A^\epsilon F,\ 1\ll T\ll_\epsilon A^\epsilon b K S^2\), set \(Z=4\pi\sqrt{A J T}/(N\sqrt{bm})\). Write \(d/N=Z\sqrt{(|n|/J)(|k|/T)}/x\), \(x=4\pi\sqrt{A|nk|}/(d\sqrt{bm})\). Fourier-separate the two compact real arguments \(|n|/J,|k|/T\) in \(w_d(d/N)\widehat W_h(nP_*/d)\). This is smooth on \(x\asymp Z\) with uniform scaled derivatives and rapidly summable modes (the h-argument \(J P_*/N\) is at most a subpower after the actual Schwartz tail). It only gives \(O(1)\)-bounded coefficients in n and bounded multipliers of the pooled \(\beta_m(k)\); it never reintroduces an unpooled q or a spectral dependence on right digits. Use the ordinary Bessel transform bounds in #295 (equivalently the bounds accompanying primary [Kuznetsov Proposition E](https://arxiv.org/html/2404.04239#S3.SS4)). In both signs the total cost is \(A^\epsilon(1+Z+Z^{-2\theta})\), \(\theta=7/64\), including exceptional Maaß forms. This is the actual original Bessel argument, not a cut after old projection.

## 2. The mixed old factor at each omitted right prime

Fix a missing subset \(\mathcal R\) of cardinality \(j\ge2\) and write \(R=\prod_{r\in\mathcal R}r\). A cuspidal packet in this class has primitive conductor \(\ell=d_0m/R\), \(d_0\mid be\). Each \(r\in\mathcal R\) occurs exactly once at \(L_e\), is unramified in the base newform, and both actual Fourier indices \(n,Ak\) are r-units. In the two-dimensional normalized old basis of raw degeneracy vectors \(f,f|r\), the Gram matrix is
\[
 \begin{pmatrix}1&\gamma_r\\\bar\gamma_r&1\end{pmatrix},
      \qquad \gamma_r=\frac{\sqrt r\,\lambda_f(r)}{r+1}
\]
(up to the common choice of unit phases). This is the usual prime-old Gram formula: the trace of \(f|r\) onto the contracted level is \(\sqrt r\,\lambda_f(r) f\); each raw norm gains \(r+1\). It also follows from the local coefficients of [Blomer–Milićević, (5.6) and Lemma 2, arXiv v1](https://arxiv.org/pdf/1404.7845#page=15). At r the local \(W_{bm}\) factor is the exact level-r involution. On the unramified base vector it swaps the two degeneracy vectors (up to unit phase): the local Weyl element fixes the spherical vector and the remaining diagonal factor is the other lift. Thus the unit Fourier arguments select **opposite** old coordinates after the cusp reflection, not two copies of the same coordinate. The local inverse Gram cross-entry divided by the level index is
\[
    O\left(\frac{|\gamma_r|}{(r+1)(1-|\gamma_r|^2)}\right)
                \ll r^{-3/2+\theta}.
\]
Here the known unramified bound for \(\lambda_f(r)\) gives \(|\gamma_r|=o(1)\); holomorphic packets obey the same weaker estimate. All missing-r factors multiply: normalized old Gram matrices tensor over different primes, as in the local construction in the same primary oldform lemma; the exact Atkin involution factors over coprime exact divisors. Both Fourier arguments really are units at *each* omitted right prime, so no other local entry is mixed into this product.

On the rest of the oldspace put \(D=be/d_0\). Use raw lifts indexed by \(u,v\mid D\) from an \(\ell\)-normalized base form. Their norm index on passing to the higher level is at least \(D\); a raw lift contributes \(\sqrt u\,\rho_f(n/u)\) and \(\sqrt v\,\rho_f(Ak/v)\) in normalized Fourier conventions, vanishing unless the indicated divisions are integral. This same \(\sqrt{\cdot}\) formula follows in the holomorphic case from the normalized slash and dividing out \(n^{(\kappa-1)/2}\). On this remaining degeneracy block the other factors of \(W_{bm}\) are unitary. The inverse Gram and that unitary insertion have entries bounded by \(A^\epsilon\) in raw unit-norm coordinates: the primary oldform lemma has \(\xi_g(u)\ll_\epsilon g^\epsilon(g/u)^{\theta-1/2}\); the squared norm of every corresponding evaluation vector is at most a divisor number times \(A^\epsilon\), and inserting the unitary costs no more by Cauchy. This includes arbitrary prime powers in b/e and their possible sharing with the primitive base level. Thus each pair of raw lifts has coefficient bounded by
\[
 O_\epsilon(A^\epsilon)\ R^{-3/2+\theta}\frac{\sqrt{uv}}{D},
           \qquad u\mid n,\quad v\mid A k.
\]
No coprimality of \(u,v\) with A, n, or k has been imposed. The scalar may depend on the base form but is bounded uniformly and is taken into spectral Cauchy, not treated as a geometric twist.

## 3. Product compression keeps the pooled q norm

Write \(v_A=(v,A)\), \(v_k=v/v_A\); then \(v_k\mid k\), exactly, without replacing \(v\) by a unit or supposing \(v_A\mid k\). Put \(A'=A/v_A\). On a trivial-nebentypus newform the normalized Hecke product holds with divisors coprime to \(\ell\), including when the arguments are ramified: at ramified primes the newform local Euler coefficient is completely multiplicative on prime powers (or vanishes there). Consequently the two base coefficients \(n/u\) and \(A'(k/v_k)\) may be joined, and A' then separated by inverse Hecke multiplication, as in the product compression of #295. In detail take \(D_*\mid(n/u,A'(k/v_k))\), \((D_*,\ell)=1\), \(D_A=(D_*,A')\), \(D_0=D_*/D_A\mid k/v_k\), and an inverse label \(v_0\mid A'/D_A\) coprime to \(\ell\). The new fixed index is \(a'=A'/(D_Av_0)\mid A\), and the other is
\[
                 x=\frac{(n/(uD_*))(k/(v_kD_0))}{v_0}.
\]
Each inverse label retains the exact divisibility ensuring that x is integral. This is simply the Hecke product and Möbius inverse restricted to the unramified primes; any ramified part of A' stays in the fixed index. For Maaß negative arguments insert the exact parity scalar of modulus one; holomorphic terms only have their admitted same sign.

For fixed labels before summing \(D_0\), divisor multiplicity at \(v_0x\) gives the compressed coefficient squared norm at most
\[
 A^\epsilon \frac{J}{uD_*}
       \sum_{D_0\mid k/v_k,\ v_k\mid k}|\beta_m(k)|^2 .
\]
The smooth real modes on the two dyads are harmless here. If the n progression is nonempty then \(uD_*\ll J\), so the same counting includes bounded-length endpoints. Cauchy over \(D_0\) uses its harmonic weight and \(\sum_{D_0\mid k/v_k}1\ll_\epsilon A^\epsilon\). This leaves \(\sqrt{J/u}\,\|\beta_m\|_2\), not a fresh q norm. The factor \(\sqrt{uv}/D\) above then costs at most \(\sqrt J\) because \(v\le D\). All other displayed labels, including e, \(d_0,u,v,D_A,v_0\), have divisor-many choices in their stated fixed parent integers. The length of x is at most \(JT\).

Now use the fixed-index and ordinary spectral large sieve [Pascadi, Lemmas G,H](https://arxiv.org/html/2404.04239#S3.SS4) at the actual primitive base level \(\ell=d_0m/R\). The coefficients after the exact \(W_{bm}\) insertion are base infinity coefficients (with a bounded old matrix scalar); equivalently, any base exact-divisor cusp has the same reciprocal width normalization \(\mu=1/\ell\). In the fixed-index factor,
\[
 \frac{\sqrt{(\ell,a')a'}}{\ell}
    \le \frac{\sqrt{d_0 A}}{d_0(m/R)}
    \ll \frac{\sqrt A}{S^{4-j}},
\]
since A is a unit at every remaining right prime. The variable-index factor is \(1+JT/S^{4-j}\). These are actual spectral Cauchy bounds on the newform subsets, enlarged only positively to the full frame at their base level. They do not replace old Fourier coefficients at the original level by new coefficients without the preceding old projection. The dyadic Bessel decay permits summing spectral heights, with the explicit exceptional factor in §1.

## 4. Exact corner budgets

Using the proved \(\sum_m\|\beta_m\|_2^2\ll_\epsilon A^\epsilon S^4 K^4\), the outer level sum costs \(S^4K^2\) after Cauchy (the role assignments and missing subsets have bounded multiplicity). The bound for j missing primes is therefore
\[
 \ll_\epsilon A^\epsilon QP\,\sqrt b\,S^2\,
       S^{-j(3/2-\theta)} S^4K^2\,\sqrt J
       \left(1+\frac{\sqrt A}{S^{4-j}}\right)^{1/2}
       \left(1+\frac{JT}{S^{4-j}}\right)^{1/2}
       (1+Z+Z^{-2\theta}).
\]
All original \(e\mid A,\ e\ll N\) arms of the d-unit indicator are included; e only changes the exact level/exact cusp before the old projection, and its sum costs divisor multiplicity. In particular **no e-level restriction is silently dropped**. Divide by \(C^2(SK)^2/b^2\), use \(T\ll_\epsilon A^\epsilon bKS^2,\ J\ll_\epsilon A^\epsilon F,\ \beta=\log_A b\le .0054\), and pessimistically use \(J,T\gg1\) in the exceptional factor. With \(q_*=\log_A(PS),\ z=\log_A N,\ \sigma=\log_A S,\ f=z+\sigma-q_*,\ h_K\le z+\sigma+q_*-1\), the upper exponent is
\[
 q_*+2\sigma+\tfrac12 f-2z+\tfrac32\beta
 -j(3/2-\theta)\sigma
 +\tfrac12(\tfrac12-(4-j)\sigma)_+
 +\tfrac12(f+\beta+h_K+(j-2)\sigma)_+
 +\theta(\beta+4\sigma+2z-1)_+ .
\]
The enclosing independent corners give maxima
\[
 j=2:\ -0.05119390625,\qquad
 j=3:\ -0.21856953125,\qquad
 j=4:\ -0.3357140625 .
\]
These retain strict room relative to the required .0054 sampled-fourth loss. The continuous spectrum is not a missing-prime cuspidal packet, and neither it nor packets missing zero or one right prime are bounded by this note.

[Mixed Gram, actual index compression and exact rational corners checker](check_first_box_ell_sampled_old_layers.py).
