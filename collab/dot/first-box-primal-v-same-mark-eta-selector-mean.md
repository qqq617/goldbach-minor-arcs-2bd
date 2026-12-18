# A strict mean of the original \(\kappa\)-selector on the squarefree one-axis \(\eta\) diagonal

**Scope.** On [one axis], take the original \(\eta_1=\eta_2\) term and its stated independent positive outer comparison, with its \(1/e\) factor relative to the larger \(\eta\) norm. Use exactly one right-prime axis \(k_{\rm d}=b\kappa\), squarefree \(d_0=1\), full-new Maaß, and the original high-product dyads \(K,Y>D^2,\ (K/L_\kappa)(Y/L_n)>A^{-.081}\) left by [low product]. The argument below acts on the original first-column selector **before** the \(n\)-column digit Poisson; in particular it bounds no arbitrary intersection obtained by inserting a \(\nu\)- or \(t\)-mask later. The original second column is used with its two true nonzero digit gates. Ordinary no-axis and \(\eta\) offdiagonal are outside the result.

## 1. The literal mean before the digit transformation

Fix \(e\) and the ordered right tuple, \(L=pp'rr'\), with \(R=rr'\). The old selector is
\[
 b\kappa a e+\ell_{\rm d}R\equiv0\pmod{pp'} .
\]
There are two exact cases.
* If \(b\mid pp'\), this requires \(b\mid\ell_{\rm d}\). Put \(z=\ell_{\rm d}/b,\ M=pp'/b,\ R_0=R\). Dividing the full integer congruence by \(b\) gives \(\kappa ae+zR_0=0\bmod M\).
* If \(b\mid rr'\), put \(z=\ell_{\rm d},\ M=pp',\ R_0=R/b\). Cancel \(b\), a unit modulo \(pp'\), to get the same congruence.

In both cases \(R_0,ae\) are units at \(M\). The actual \(z\)-scale is \(M/G\); this follows by literal rescaling of the second smooth argument \(\ell_{\rm d}G/(pp')\). After the common smooth modes of [one axis], the first column has a smooth test in \(\kappa/K,zG/M\) at fixed other true labels. Applying Poisson in \(z\) gives
\[
 \alpha_\kappa={\bf1}_{(\kappa,L)=1}\,
 \frac1G\sum_{j\in\mathbb Z}C_j(\kappa/K)e_M(-j ae\overline{R_0}\kappa),
 \qquad C_j(x)=\int_{\mathbb R} W(x,z)\,e(-j z/G)\,dz . \tag{1}
\]
Here \(W\) includes the fixed \(K/L_\kappa\) normalization and smooth caps and has bounded normalized derivatives, with rapid decay in the variable \(z\). There is no remaining arithmetic cutoff in \(z\); any large-\(\ell_{\rm d}\) truncation used in the parent can be taken smooth with arbitrarily small tails. The sign in (1) follows from the genuine residue \(z=-ae\overline{R_0}\kappa\bmod M\). The effective alias support is \(|j|\ll_*G\ll D\), allowing the finite smooth tails, but the expression for \(j=0\) is exact even without a cutoff. A \(\kappa\)- or \(\ell_{\rm d}\)-separation mode simply changes \(W\) smoothly before its integral. The \(j=0\) component on the actual signed \(\kappa\) dyad is thus \(G^{-1}C_0(\kappa/K){\bf1}_{(\kappa,L)=1}\), not the unrestricted smooth column. No \(e\)- or \(A\)-divisibility is lost: \(a,e\ll D\) and \(L\) consists of the actual right primes, unit at \(A\).

## 2. The exact right-unit condition in this mean

On the original normalized spectral expression move the inverse-Hecke factor \(\lambda_f(A/a_A)\), \(a_A\mid(A,n)\), to the fixed first-index Fourier coefficient as in [prime denominator] §2. Thus the fixed index is \(A/a_A\) at the actual first cusp, with bounded normalized square \(O_*(1+\sqrt A/L)\), while the positive second square contains the product of the \(\lambda_f(|\kappa|)\) column and the unchanged opposite-cusp original \(n/a_A\) column. Work at the true squarefree full-new \(L\); all Atkin–Lehner maps used here act by unit scalars, including \(W_b\). The product sieve and its coefficient Hecke grouping are exactly those in [prime denominator] §2; for two newform columns the grouping only includes unit-at-\(L\) common Hecke divisors and is valid even when an original index is nonunit. The \(a_A\) sum is divisor-level, the second length only shortens from \(Y\), and its true norm squared is \(O_*(H^2Y_\circ/E)\) for \(Y>D^2\), \(Y_\circ=Y/L_n\).

First expand \({\bf1}_{(\kappa,L)=1}=\sum_{w\mid(\kappa,L)}\mu(w)\) **on the mean only**, before any Voronoi summation. For \(w>1\) the \(\kappa=w\kappa_0\) column is supported at length \(K/w\), and is empty if that dyad contains no such positive absolute index. Squarefree newness gives \(\lambda_f(w\kappa_0)=\lambda_f(w)\lambda_f(\kappa_0)\) on every \(\kappa_0\), after separating signs, with \(|\lambda_f(w)|=w^{-1/2}\). Its squared norm including \(G^{-2}\) and this factor is \(O_*(K/(G^2w^2))\); the first nonempty dyad justifies the integer endpoint. The product length cost is bounded since
\[
 (K/w)\,Y/L\ll_* L_\kappa L_n/D^5\ll_* A^{2\pi-1}\le A^{o(1)}.
\]
Take the finite \(w\mid L\) sum absolutely. With \(X=K/L_\kappa\), the norm ratios to the nominal \(L_\kappa/G,\ H^2/E\) are \(X^{1/2}/(w\sqrt G)\) and \(Y_\circ^{1/2}\), so the original small-\(Z\) charge \((XY_\circ)^{-\theta}\), \(\theta=7/64\), is absorbed. The total nontrivial unit-deletion terms cost at most \(B_{\rm rel}/D\), worst \(-.228440\). They use the actual second digit gates and not any \(t\)-projected term.

## 3. Untwisted first-column Voronoi for the \(w=1\) term

Now and only now the first column is a genuinely smooth unrestricted signed dyad. Use the untwisted Fricke form of [283](2)–(6) on the actual squarefree level \(L\), whose scaling is \(L\). This can be applied to the \(\lambda_f\) column by temporarily multiplying by \(R_f(1)\); for a normalized true newform the first coefficient is nonzero, the transformed newvector is a unit scalar, and the original normalized spectral weight is unchanged after dividing back. The fixed \(\lambda_f(A/a_A)\) was already moved before this step. The effective length \(U=L/K\) (up to subpower spectral-height factors) lies above \(A^{.309530}\), and the prefactor is \(K/(G\sqrt L)\) up to such factors. For each dual dyad \(U'\ll_*U\), with its actual nonzero signed coefficient and original sign parity, the squared dual coefficient norm is at most
\[
 \ll_* \frac{K}{U G^2}\,U'\max(1,U/U')^{2\theta}.
\]
This follows from the precise normalized Mellin transform of [283](5),(6), with Fourier separation keeping the form dependence in summable mode amplitudes rather than coefficient arrays. There is no constant term or dual \(m=0\) in a Maaß cusp form. The spectral height may be cut at an arbitrarily small fixed power before this step by the original arch transform; the genuine \(K,Y\) Fourier modes and the smooth Voronoi tails are handled exactly as in [prime denominator]. Since \(1-2\theta>0\), this dyad norm times \(1+U'Y/L\) is largest at \(U'\asymp_*U\). Thus the product factor now is \(1+Y/K\), not \(1+KY/L\).

The relative bound, with the exact same \(N^2D^4/P\) normalization and \(1/e\) factor, is
\[
 \ll_* B_{\rm rel}G^{-1/2}(XY_\circ)^{1/2-\theta}
                       \sqrt{1+(L_n/L_\kappa)Y_\circ/X}.
\]
The constant term is at most \(B_{\rm rel}\). The length term is bounded by \(B_{\rm rel}(L_n/L_\kappa)^{1/2}A^{.081\theta}\), since \(X^{-\theta}Y_\circ^{1-\theta}\le A^{.081\theta}\) on the exact high-product dyads. The worst exact exponents are \(-.028380,-.009390625\), respectively. This proves the literal selector mean. In particular no \((\kappa,L)=1\) test was commuted through the untwisted transform.

## 4. Exact safe order for continuing the original chart

Remove the mean (1) at this position, with the true untransformed \(n\) column. The first table left is \(\alpha_{\ne0}=\alpha-\alpha_0\) on the original \(\kappa\)-unit support. Its global dyad norm is still \(O_*(\sqrt{K/G})\) by the **triangle inequality** from the original exact sparse selector and the proved smooth mean norm \(O_*(\sqrt K/G)\), not by counting all nonzero Fourier modes. Now one may **rerun** [prime denominator] on this changed first table: the artificial zero digit payments, inverse-Hecke step and the \(t=0\), prime-denominator bounds there only needed that dyadic first norm and its independence from \(n\), not the shape of its selector. Its new \(n\)-column digit Poisson, cusp scaling, support, level and arch are literally unchanged. This is a new application of those proved inequalities, not an assertion that an arbitrary Fourier mask is inherited by an old signed bound. Only after that order the full-unit \(t\), \(j\ne0\) remains; this note gives no estimate for that dense joint term or any subsequently chosen intersections.

[one axis]: first-box-primal-V-same-mark-eta-diagonal-one-axis.md
[low product]: first-box-primal-V-same-mark-eta-squarefree-low-product.md
[prime denominator]: first-box-primal-V-same-mark-eta-squarefree-prime-denominator.md
[283]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/283-voronoi-on-the-difference-of-two-frequencies.md
[Exact selector and corner checks](check-first-box-primal-v-same-mark-eta-selector-mean.py).
