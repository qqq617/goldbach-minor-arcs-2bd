# Original \(\eta\) diagonal, one completed right axis: the raised-level unit-\(\kappa\) branches

**Scope.** Same independent original \(\eta_1=\eta_2\) diagonal and its positive broadening as [one axis]. In the finite \(V\)-unit inclusion–exclusion, this pays the **entire** geometric term with raised level \(d_0 Q_4,\ d_0>1\), restricted to the genuine unit-\(\kappa\) part of one completed right axis. No proper/new or spectral-type split is made in those raised terms. It does not bound the squarefree \(d_0=1\) full-new unit-\(\kappa\) Maaß term, the ordinary no-axis comparison, or the original \(\eta\)-offdiagonal.

## 1. Exact Selberg descent with no change of level

Use the actual data of [one axis]: four distinct right primes, axis \(b\), \(s=Q_4/b\), \(d_0\mid s\), \(d_0>1\), \(s_1=sd_0\), \(L=b s_1\). The precise geometric term has modulus \(C'=Vs\), \(s_1\mid C'\), \((C',b)=1\), and denominator \(\sqrt b\,C'\), with sign variants of \(S(A n\bar b,\pm m;C')\). Here \(m=|\kappa|\) is unit at \(Q_4\), and \(n\) is the absolute nonzero shortened integer \(J_\eta\), also unit at \(Q_4\). In particular both are units at the actual raised \(L\), even when \(s_1\) includes another right-prime square. \(A\) remains unit \(L\) because every prime in \(L\) is one of the four true right primes. The outside prefactor and the genuine \(\eta\)-diagonal \(1/e^2\) weight are exactly those of [one axis].

Use the two exact Selberg identities in [295] §1, first with \(d\mid(An,m,C')\). Write \(d_A=(d,A)\), \(d_n=d/d_A\), so \(d_n\mid n\). Apply the reverse identity with a divisor \(d_S\mid A/d_A\) supported on the product \((m/d)(n/d_n)\) and on \(C'/d\). The resulting integer data and modulus are
\[
 B'=A/(d_A d_S),\qquad j_*=(m/d)(n/d_n)/d_S,\qquad
 C''=C'/(d d_S).
\]
The signed prefactor is \(\mu(d_S)/(\sqrt b\,C'')\), and \(A n m=(d d_S)^2 B'j_*\), so the **actual Bessel arch** is unchanged. Since \(d\mid m\) is unit at \(L\) and \(d_S\mid A\) is unit there, \(s_1\mid C''\) and \((C'',b)=1\) are exactly the original level conditions after descent. Conversely, multiplication by \(d d_S\) restores them. No prime or prime-square normalization of \(s_1\) is changed. In particular there is no residual lower-level factor \(\sqrt{(s,d)}\) and no need to pay it with a putative equidistribution of a selector.

On any fixed common separated mode of [one axis], at fixed \(d_A,d_n,d_S\) group \(j_*\) to a sequence \(c\). Its divisor-degree bound, with the actual sparse first coefficient \(\alpha_m\), is
\[
  \|c\|_2^2\ll_*
       \left(\sum_{d_A d_n\mid m}|\alpha_m|^2\right)
       \left(\sum_{d_n\mid n}|\beta_n|^2\right).                  \tag{1}
\]
Indeed each \(j_*\) has divisor-many factorizations \(d_S j_*=(m/d)(n/d_n)\). There is **no** extra assertion \(d_A\mid n\) (or a count of such \(n\)'s), and no replacement of the first coefficient by an unrestricted length \(m\)-window. At fixed \(d_A,d_S\), sum the square roots of (1) over the allowed \(d_n\)'s by Cauchy: in each of the two resulting sums a fixed \(m\), or fixed \(n\), contributes only divisor-many times. Thus this costs \(\ll_*\|\alpha\|_2\|\beta\|_2\), and \(d_A\mid A,\ d_S\mid A/d_A\) cost only divisor-level. It makes no difference whether \(d_A,d_n\) share a factor. Dropping extra divisor conditions only at this absolute upper envelope is allowed. This proves the particular sparse-coefficient use of [295]; its general \(\sqrt M\) statement with a possible Selberg level drop is not applied to an arbitrary \(m\) array.

## 2. Fixed-index norm and exact raised-frequency length

For each descended expression the two-cusp Kuznetsov of [295] uses the **same** level \(L=b s_1\) and width \(b\). Apply the full fixed-index spectral norm with \(B'\) at its indicated cusp and the full second spectral norm at the other cusp. All spectral sources are covered together. The normalized fixed-index squared cost \(1+\sqrt{B'}/L\) is \(O(1)\): \(B'\le A\) and \(L\gg_*D^5\). The other cost is
\[
 1+\frac{\operatorname{length}(j_*)}{L}
 \ \ll_*\ 1+\frac{L_\kappa L_n}{D^4 d_0}
 \ \ll_*\ 1+\frac{V_0 H}{NE}
 \ \ll_*1 .
\]
Here \(d_0>1\) gives \(d_0\gg D\),
\(L_\kappa=V_0D^3/N,\ L_n=HD^2/E\), and
\(V_0H/(NE)=V_0^2D^2/(MN)\asymp_{\log} A^{2\pi-1}\) with \(2\pi\le1\). All Selberg integer quotients only shorten the array. The fixed-index norm is the written two-cusp estimate used in [295] §1, with its full Maaß, continuous and holomorphic measures; no separate pointwise estimate of the fixed-\(A\) Maaß eigenvalue is necessary here.

The complete small-arch factor is at most \(1+Z^{-2\theta}\) for \(\theta=7/64\), with the usual smooth Bessel losses. Because \(A n m=(d d_S)^2B'j_*\) exactly, it is charged on the original \(|m|\)- and \(|n|\)-dyads, not after artificially shortening the argument. The two true minima proved in [one-axis Maaß] §3 apply unchanged:
\[
  \#m\ll_*\min\{K,(K+D^2)/G\},\qquad
  \#n\ll_*\min\{Y,H(1+Y/D^2)\}.
\]
They absorb the small-\(Z\) charge on every original nonzero dyad before the Selberg divisors are summed, since the analogues of the ratios there have the same worst low-end exponents \(-.03184265625,-.0179534375\). For the second estimate use actual pair-to-\(n\) injectivity and the true one-class \(H_2\) interval modulo \(e\); the Selberg restrictions only reduce the arrays and preserve their original dyadic ledger. The compact smooth separation of the real controls is the one in [one axis], so no uncontrolled \(V\)-dependent coefficient is supplied to the spectral norm.

The net estimate on each of the finitely many raised-level branches, before splitting spectral sources, is therefore the same original-\(\eta\)-diagonal relative envelope as [one axis]:
\[
       \ll_* \frac{P\sqrt E\,H D\sqrt{V_0G}}{N^{3/2}}
                        \ll_* A^{-.028380}.
\]
No factor depending on a pointwise \(A\)-Hecke bound is inserted. The strict term may be removed in the **finite geometric inclusion–exclusion** before doing the old/new splitting on the remaining \(d_0=1\) level. This is not subtraction of an arbitrary intersection of two signed spectral estimates. Consequently the remaining new unit-\(\kappa\) Maaß source at this one-axis scope can be taken at the squarefree level \(Q_4\) itself; it still needs a genuine estimate.

[one axis]: first-box-primal-v-same-mark-eta-diagonal-one-axis.md
[one-axis Maaß]: first-box-primal-v-same-mark-eta-one-axis-maass.md
[295]: ../codex/295-two-cusp-product.md
[Exact divisor/normalization/corner checks](check-first-box-primal-v-same-mark-eta-raised-selberg.py).
