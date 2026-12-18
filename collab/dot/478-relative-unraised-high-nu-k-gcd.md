# #478 unraised relative sheet: an actual large gcd of the k pool and the new frequency

This is a signed component of the [actual unraised relative comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/684dd6e5), with the same exact clean \(a=d=d_0=1\) source, \(e=w=1,\ d_1\le A^{.000050}\), \(b_j=1\), relative centers and all original real modes. Use the same tight physical dyads and \(b=-\log_A B\in[0,.074000]\). Keep all four true primes \(r,p,t_1,t_2\) distinct, \(R'=rt_1,\ P'=pt_2,\ N=R'P'\). The new signed \(\nu\ne0\) is the one after the **literal j-Poisson**, not the original physical right frequency. We restrict to \((\nu,N)=1\) in the true-prime-new unraised sheet. Set \(v_1=\log_A N_1\) for the magnitude of a genuine \(\nu\) dyad \(N_1\), and write \(\mathcal L=A^\ell\) for the lower endpoint of a dyad of the actual \((|\nu|,|k|)\). The following signed pieces are strict:

* **Holomorphic:** \(\ell\ge .012000\) at every stated \(b\), including the ordinary \(b=0\) edge, for all genuine \(\nu\) dyads. Only the same-sign trace has a holomorphic term; the two negative indices can be reflected together.
* **Maaß:** \(\ell\ge .012000,\ v_1\ge .266000,\ b+\ell/2\ge .075000\). This estimate includes exceptional forms and is not an ordinary \(b=0\) Maaß estimate.

The corresponding margins are .0003575 and .0010700 prior to freely small powers. One may take the union over the applicable dyads. In particular these are not new bounds for generic \((\nu,k)=1\), nor a claim on an unchanged physical right-frequency cutoff. The old and continuous pieces are not inferred from a signed subset: the independently matched old/continuous treatment of the parent is separate.

## 1. Signed extraction of the actual gcd before the positive norm

All original prime labels, the k sign/dyad and the joint smooth real mode are fixed exactly as in the [common-pool comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/36464d5c). In particular the level and cusp do not vary with k, the original k weights are bounded, and the phase is exactly \(e_{R'}(-\epsilon\nu\overline{|k|})\). The genuine k progression is \(d_1\mid k,\ |k|\asymp K_0\ll G\), with original gates left in its weight. The d₁-old dilation \(\gamma\mid d_1\) on this right column replaces \(\nu=\gamma v\) and attaches the true normalized coefficient \(\sqrt{\gamma}\); the same exact ν mode evaluated at \(\gamma v\) is kept. Positive norm enlargement of that mode by its uniform envelope does not move any selection into the original signed comparison.

For a dyadic gcd interval \(\mathcal I\subseteq[\mathcal L,\infty)\) the literal identity is
\[
 1_{(|\nu|,|k|)\in\mathcal I}
 =\sum_{\substack{l\mid|\nu|,\ l\mid |k|\\l\in\mathcal I}}
   \ \sum_{\substack{d\mid|\nu|/l\\ld\mid |k|}}\mu(d).
\]
For each \(v\ne0\), apply Cauchy to the divisor-many \((l,d)\); this bounds the squared coefficient by the sum of squared \((l,d)\) columns up to \(A^{o(1)}\). Put \(q_0=ld\), \(h_0=(q_0,\gamma)\), \(h_1=(q_0,d_1)\). A single column has genuine divisibility \(q_0\mid |k|\) and \(q_0\mid\gamma v\). Thus \(v=(q_0/h_0)y,\ k=q_0 t\) with integer y and signed t. All \(q_0,\gamma\) are prime to \(R'\), and
\[
 e_{R'}(-\epsilon\gamma v\overline{|k|})
    =e_{R'}(-\epsilon(\gamma/h_0)y\,\overline{|t|}).
\]
The original \(\nu\)-unit restrictions need not be expanded; only in the positive norm can they be dropped. At fixed \(q_0\), the \(|t|\) are distinct on one sign and are smaller than \(R'\), so these are distinct frequencies modulo \(R'\). There is no coprimality assumption between \(q_0\) and \(\gamma\), including their repeated common factors (in this parent \(\gamma\) happens to be squarefree). Likewise \(q_0\) need not be prime to \(d_1\).

There are \(O(G/[q_0,d_1])\) k terms on the original dyad if that column is nonempty, since in that case \([q_0,d_1]\ll G\). The integer y has its genuine length \(O(N_1 h_0/(\gamma q_0))\), or the nonzero dyad is empty. Complete the **positive** y norm over full periods, allowing the one extra period. With the \(\sqrt{\gamma}\) factor, Parseval bounds this \((l,d)\) column's squared norm by
\[
  O_*\!\left((N_1 h_0/q_0+\gamma R')\,G/[q_0,d_1]\right).
\]
The original \(\nu\) support \(N_1\ll_* A^{.000225}V\), \(G R'\ll_* A^{.000025}V\), and \(q_0\ll G\) pay even the extra period. This gives
\[
 \ll_* A^{.000225}\frac{VG}{d_1}
                 \frac{\gamma h_1}{q_0^2}.
\]
For any \(h_1\mid d_1\),
\(\sum_{\substack{q_0\ge\mathcal L\\ h_1\mid q_0}}h_1/q_0^2
 \ll 1/\mathcal L\), also when \(h_1>\mathcal L\). The same \(q_0\) has at most divisor-many \((l,d)\), not an independent count of q₀ and its divisors. Consequently the true shifted right coefficient satisfies
\[
 \|\mathrm{right}_{\gamma,\mathcal I}\|_2
   \ll_* A^{.0001125}\sqrt{\frac{VG}{d_1}}
                         \sqrt{\frac{\gamma}{\mathcal L}} .
\]
This division of the phase does **not** divide the spectral argument again: it is an estimate of a coefficient norm on the original shifted variable v. All Hecke factors, Maaß test weights, relative signs, and lower-level d₁-old Fourier columns remain as in the parent. On the D side the independent normalized old dilation \(\beta\mid d_1\) still uses the shortened a progression at fixed h and the same inverse good-Hecke \(b'\mid(D,A)\). No new d₁-old contribution, prime old projection, or separate k sum results.

## 2. Two independent spectral budgets

Use \(J_B=\sqrt{AMV}/(S^3B)\), the same geodesic and Poisson prefactor, and the original single \(Q/M\) physical Jacobian. As in the common-pool comparison the ratio with \(\sqrt{VG/d_1}\) is \(O_*(B S^{7/2}/\sqrt{AG})\) up to the previously budgeted smooth modes, counting factors and \(\sum d_1^{-1/2}\). Replace that norm by the actual estimate above. Use the parent's .002200 ledger (its .000025 right shift allowance covers \(\sqrt\gamma\)), plus .0001125 for the actual top frequency in this right norm, .0001125 for the Maaß fourth-moment top aperture if used, and .000025 spare. Thus .002450 covers every fixed loss in either comparison. The real normalized derivative budget, signed Fourier separation and large-sieve weights have not changed.

**Holomorphic.** Deligne for the same inverse-good-Hecke fixed index \(A/b'\), and the ordinary two counting norms at the literal parent cusps, give the exponent
\[
  3.5\sigma-.5-g/2-b-\ell/2+.002450,
  \qquad \sigma=\log_A S,\quad g=\log_A G .
\]
The actual \(\nu\) argument of the test is retained, with no exceptional weight. The worst over the parent \(\sigma,g\) frame is \(-.0003575\) at \(b=0,\ell=.012000\).

**Maaß.** Use the parent left second/right fourth/fixed-index quarter allocation, leaving \(A^{\theta/2}\) by the honest pointwise half, \(\theta=7/64\). The fourth-moment length is still that of the right **spectral** sequence (at most \(N_1^2\) after convolution; the harmless old scaling can only shorten it). Its occupancy costs at most \(A^{g/2+.0001125}\), as \(N_1\ll_*G S^2 A^{.000225}\) and actual primitive level \(q_*\gg S^4\). This is the .0001125 counted in the ledger, and the \(g/2\) cancels the explicit \(-g/2\) in the physical ratio. On \(v_1\ge .266000\), the weighted exceptional residual has no positive fixed exponent: the hinge \(2b+g-3\sigma+.5\) is at most .233315, still below \(v_1\) after the parent's .000175 shape error. Use the same literal-cusp \(Y_D\asymp q_*/M'\) and fixed-index \(Y_A\asymp q_*^2/(A/b')\) with the original weighted left and fixed coefficient powers. Both signs, real spectra and t=0 are exactly the parent transforms. The exponent is therefore at most
\[
  3.5\sigma-.5+\theta/2+.002450-b-\ell/2 .
\]
At \(b+\ell/2=.075000\) its exact worst is \(-.0010700\). The true range of \(\ell\) is at most \(g+o(1)\) since the gcd divides k. Both displayed scopes contain admissible aperture lengths: for example \(\ell=.013000,b=.069000\) is strictly inside the Maaß condition, while \(\nu\) near its full aperture can lie above the previously proved short-\(\nu\) wedge endpoint. Integer labels with such a gcd are available with true-prime-unit k and ν; no density or conclusion at smaller gcd is inferred.

[Finite signed gcd extraction and exact rational endpoints](check_478_s_full_plain_I1_relative_unraised_high_nu_k_gcd.js).
