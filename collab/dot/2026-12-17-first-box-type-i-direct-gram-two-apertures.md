# Smooth-long Type I: two sparse labels in the direct positive Gram

Status: appendix to the exact direct positive \(W_\rho\) chart of [41951e78](2026-12-17-first-box-type-i-direct-gram-d-principal.md). This pays an independent second aperture and its exact overlap with the earlier dilated Fourier aperture. No fully dense signed estimate, no deletion of an arbitrary original signed submask, and no transfer to the separate short-left-strip Gram are asserted.

Use the same actual outer context \(\mathcal L=(u,d,\ell,g)\), common modes, smooth \(R\) upper weight, and \(c=uR\). In the preceding proof the genuine positive envelope
\[
 \mathcal E_\rho=\sum_{\mathcal L,R}w(R/R_0)\sum_{\lambda\bmod d}|B_\lambda(c)|^2
       \ll_* N^2V^3\,\frac{H}{\rho P}
\]
was proved under exactly the same slot-unit restrictions and real caps. External nonnegative bounded context weights are understood. Here \(d\) is the true prime \(d\asymp N\), \(A g\bar u\) is a unit at \(d\), and the summation over \(R\) after reversal retains the previous meaning; \((R,d)=1\) is automatically restored only on summing all \(b_0\).

## Two labels and their simultaneous exact kernel

For an ordered original pair let \(Q=st,\ k=h t-h's\). The two actual class labels are
\[
 b_0=a\overline Q\bmod d,\qquad
 \delta_d=k\overline Q=h\bar s-h'\bar t\bmod d .
\]
Both are **dilated** labels, not restrictions on the ordinary residues of \(a,k\) independent of \(Q\). For fixed \(\mathcal L\) choose sets \(\mathcal B,\mathcal D\subset\mathbb F_d\) beforehand, independent of \(R\) and all the right phases except through testing the displayed \(b_0,\delta_d\). They may depend on the fixed context. A set that depends on \(R\) cannot be commuted backward through the reverse \(R\)-Poisson.

Define \(C_\delta(c)=\sum_{\lambda}B_\lambda(c)\overline{B_{\lambda-\delta}(c)}\), with exactly the original fixed-mode slot and real phases. Expanding the same \(|\mathcal D_c(v)|^2\) in [41951e78](2026-12-17-first-box-type-i-direct-gram-d-principal.md), the exact piece for a given pair of labels is
\[
 \sum_{\mathcal L,R} w(R/R_0)\,
       \frac{e_d(-b_0 R)}{d}\,
       S_d(b_0,-A g\bar u\,\delta_d)\,C_{\delta_d}(c).             \tag{A}
\]
Indeed the actual \(v\)-sum is over the units and its factor is
\(e_d(b_0v-A g \bar u\,\delta_d\bar v)\); thus (A) is not a compensated approximation or a new smoothing of signed data. The identity retains the real \(R\)-cap, which was included in the two-slot \(B_\lambda\). Always
\[
                 |C_\delta(c)|\le\sum_\lambda|B_\lambda(c)|^2
\]
by translation and Cauchy on the full \(\mathbb F_d\).

**\(\delta_d\)-only cut.** For all \(b_0\bmod d\), orthogonality in (A) enforces \(v=R\bmod d\) and restores \((R,d)=1\). The multiplier of \(C_{\delta_d}\) is then the unit phase \(e_d(-A g\overline{uR}\delta_d)\). Hence \(|\mathcal D|\le K_\delta\) costs in this signed cut at most \(K_\delta\mathcal E_\rho\). For \(\delta_d=0\) this is the literal positive diagonal \(C_0\) on the original reversed \(R\)-unit subarray.

**\(b_0\)-only cut.** With all \(\delta_d\), the already proved bound is \(K_b\mathcal E_\rho\) for \(|\mathcal B|\le K_b\): use the full positive \(|\mathcal D_c(v)|^2\) before absolute values. It is not obtained by assuming positivity on a further \(\delta_d\) submask.

**Simultaneous cut.** On the exact two-label array (A) the coefficient has magnitude \(1-1/d\) at \((0,0)\), \(1/d\) on exactly one zero axis (the literal Ramanujan sum is \(-1\)), and at most \(2/\sqrt d\) when both labels are nonzero by the prime Kloosterman Weil bound. Thus the rectangle \(\mathcal B\times\mathcal D\) costs at most
\[
 \ll \mathcal E_\rho\left(
       \mathbf1_{0\in\mathcal B,\,0\in\mathcal D}
       +\frac{K_b+K_\delta}{N}
       +\frac{K_b K_\delta}{\sqrt N}\right).                     \tag{B}
\]
The coefficient at \((0,0)\) must be kept when reconciling the two full signed axes. To remove the first two sparse strips together use the exact disjoint subtraction \(W_{\mathcal B}+W_{\mathcal D}-W_{\mathcal B,\mathcal D}\), with (B) for the actual intersection. In particular neither positive full projector is assumed monotone under the other cut.

A useful additional class on the remaining nonzero channels uses the centered **integer representatives** \(b_0^\circ,\delta_d^\circ\). The event \(0<|b_0^\circ\delta_d^\circ|\le T_0\) uses only \(O(T_0\log(2d))\) integer pairs, by the divisor/harmonic bound. More generally any contextwise subset of at most \(T_0\) nonzero/nonzero pairs, fixed on the same precise label array, can use the nonzero bound \(O_*(T_0\mathcal E_\rho/\sqrt N)\) in (A). This bound remains valid with the complements of both preceding strips because it already uses absolute values of each **reversed** pair coefficient and the Cauchy bound for the whole \(C_\delta\). It does not insert any new right label masks inside \(C_\delta\).

## Exact margins and scope

Use the correlated closed frame from the preceding note; with \(h=\log_A H,\ p=\log_A P,\ n=\log_A N,\ w=\log_A\rho\), divide by \(N^2V^3\). For \(K_b,K_\delta\le A^{.105}\), both single-strips cost worst exponent \(-.004480\). The double-zero intersection is \(-.109480\), exactly one zero axis in the rectangle is \(-.294530\), and the nonzero/nonzero rectangle is \(-.044505\). The extra nonzero product class with \(T_0=A^{.254}\) costs worst \(-.000505\) with the harmless harmonic factor; the ceiling for this count alone is \(\log_A T_0<.254505\) with fixed slack. These are squared \(W\) normalizations, followed by the original square root and harmonic \(\rho\) aggregation. The dense complement remains open in this same independent direct chart.

[Finite projection and exact corners](check-first-box-type-i-direct-gram-two-apertures.py).
