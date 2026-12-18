# Smooth full-Fricke sampled comparison with exact pooled k-centering

This is a **new sufficient comparison**, not a bound on its remaining signed cusp. Starting from the positive sampled fourth in 6846b484 and its h-completion in 316a2f3f, it removes the \((d,A)=1\) Möbius expansion entirely. The resulting distinct-four, nonzero-\(n\) geometric term is at the exact level \(bm\), with full Fricke \(W_{bm}\), smooth d and only its level unit gate. Its new coefficient still has the optimal pooled \(q\)-square, the same true \(k\)-unit property at the four right primes, and an exact zero mean in each prescribed small residue class. This is not a transfer of earlier sampled or quadratic frequency masks.

The core is obtained by setting \(a_0=1\) throughout. The bounded \(a_0\) variant below uses the same proof with the additional AP counts spelled out in §§3–4.

## 1. Positive enlargement preserving actual nonzero residues

Keep \(b\le A^{.0054}\), \((b,A)=1\), \(Q=S/b\), the original sample \(d\asymp N\) prime, admissible right families and \(C=NS\). Work in the unresolved \(K\ge\sqrt S\) range, in particular the 862998a8 pooled square range. Pick a single integer \(a_0\) with \(1\le a_0\le A^{.145}\) before all variables in the signed expansion. It can be 1 for an ordinary mean, or e.g. b for a conditional mean modulo b. Since \(a_0<d,r_i\) on the original supports, every original permitted prime d is still in the new positive enlargement below and \(a_0\) is a unit at \(m=\prod_i r_i\). No condition on \((a_0,b)\) is needed.

In the same nonnegative sampled fourth domination as 316a2f3f, enlarge d to smooth integers \(d\asymp N\) retaining \((d,b)=1\) and **\(d\nmid A a_0\)**, dropping the stronger \((d,A)=1\). Enlarge \((d,q)=1\) away positively as before, retain \((q,A)=1\), right-prime unit gates and the actual \((h,d)=1\). Continue to complete exactly \(Y=Y_0+dt\bmod dq,\ t\bmod q\), \(Y_0=-A/(bh)\bmod d\). This is legitimate even at \((d,q)>1\). Because \(d\nmid A a_0\) implies \(d\nmid A\), the class Y is **never zero modulo dq**. Thus the existing pointwise one-digit Poisson bounds apply on this whole sample, and the original triangle deletion \(r\mid A\) and all repeated-right terms are bounded exactly as in 316a2f3f and 06072385, with the same number of allowed positions. We may assume \((A,bm)=1\). The cutoffs on d can be chosen strictly below every right prime (\(S/N\) has a fixed power gap), so \(r\mid d\) is impossible in every new and restored arithmetic case.

Both exact completions from 316a2f3f use only the retained h,b,m units, not inverse A. They give \(q\,1_{q\mid B_m}\, e_d(Ak\overline{bmh})\) and then \(P_*/d\) times the original \(\widehat W_h(nP_*/d) S_d(n,Ak\overline{bm})\). The true \(B_m\ne0\), \(k=B_m/q\) is a nonzero integer with \((k,m)=1\), and the coefficient of the nonzero-n trace is the unchanged pooled \(\beta_m(k)\) of 862998a8. We write these sums for the same fixed frozen cap modes as the parent.

## 2. Exact n=0 payment on the enlarged (possibly A-nonunit) levels

At \(a=(A,d)<d\), write \(d_1=d/a\), \(A_1=A/a\). As h runs through \(U_d\), the value
\[
 Y_0/a\equiv -A_1\overline{b h}\pmod {d_1}
\]
runs through each unit class of \(d_1\) exactly \(\varphi(d)/\varphi(d_1)\le a\) times. This uses the surjective reduction of \(U_d\) onto \(U_{d_1}\), and \(A_1\) is a true unit at \(d_1\). All lifts \(Y=Y_0+dt\bmod dq\) have \(a\mid Y\); dividing by a gives all \(Y'\bmod c'=d_1q\) in the indicated unit d-fiber, with the same multiplicity. Here \(d_1\ge2\), so \(Y'\ne0\bmod c'\). Each right phase descends identically under \((dq,Y)\mapsto(d_1q,Y')\), since every right prime exceeds d and its factor a and \(r\nmid dq\) iff \(r\nmid c'\). Thus the exact joint n=0 term is bounded by \(P_*/N\) times the average of the whole nonzero-class fourth moment plus its repeated-right envelope, weighted by at most a, not by a product of separately estimated Ramanujan terms.

For completeness the [primary #516(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) dilation proof directly covers even the smaller range \(C'=C/(ab)\asymp c'\ge Q\) needed here, regardless of whether this undilated \(C'\) exceeds \(SK\). Put \(\kappa=\max(1,S^2/C')\). The proof of #516 copies each \((c',Y')\) to \((ijc',ijY')\) for \(i,j\asymp\sqrt\kappa\), giving \(\gg\kappa\) labels and at most divisor-many preimages. Since \(C'\gg Q=S/b\), both factors remain \(O(\sqrt{bS})<\min r\), so retain exactly \(r\nmid c'\), all fixed \(r\mid b\) deletions, and the unmodified cap phases. The diluted scale \(\kappa C'\asymp S^2\) lies in the actual 515 range, and \(0<ijY'<ijc'\); here no zero is introduced. Applying the original 515 bound there and dividing by the genuine \(\kappa\) copies gives \(O_\varepsilon(A^\varepsilon C'^2(SK)^2(1+S^2/C'))\) at this C'. This is an extension by the proved copy argument, not a claim that the old stated range permitted the undilated smaller modulus. At each a the multiplicity of \(c'=d_1 q\) from d,q is at most divisor-many; the remaining arithmetic selectors only reduce a positive bound. Newton's upper bound for \(|\mathcal E_4|\) and the pointwise \(B_2^2\) envelope from 316a2f3f remain valid, so
\[
 \ll_\varepsilon A^\varepsilon\frac{P}{N}\sum_{a\mid A}
     a\left(\frac{C}{ab}\right)^2 (SK)^2
                    \left(1+\frac{abS^2}{C}\right)
 \ll_\varepsilon A^\varepsilon\frac PN
      (1+bS/N)\frac{C^2(SK)^2}{b^2} .
\]
Its worst relative exponent even to the tighter \(/b^2\) normalization is \(-.012000\). In particular \(d\mid A\) was not inserted into this origin payment.

## 3. Exact conditional k-centering, with small error on the original sign dyad

Let \(T_0=bKS^2\) up to a fixed arch constant covering the original k aperture. For each sign choose a fixed nonnegative smooth bump \(w_\pm(k/T_0)\) supported a fixed distance from zero at \(|k|\asymp T_0\). For \(\rho\bmod a_0\), put
\[
 \tau_{m,\rho}^{\pm}(k)=
   \frac{1_{k\equiv\rho\ (a_0)}1_{(k,m)=1}\,w_\pm(k/T_0)}
        {\sum_{j\equiv\rho\ (a_0),(j,m)=1}w_\pm(j/T_0)} .
\]
The denominator is \(\asymp T_0/a_0\) uniformly: the unconstrained AP mass has its integral with \(O(1)\) error, and, as each \(r_i\nmid a_0\), the four r-divisible masses together cost \(O(1+T_0/(a_0S))\), a strict smaller order. The \(\tau\)-weights are normalized on the **literal true k units**, and all original digit/q dependence is still in \(\beta_m\). This normalization exists for every residue, even when the original \(\beta_m\) has no record there; in that case the correction mass is exactly zero. In each sign write \(M_{m,\rho}=\sum_{k\equiv\rho(a_0)}\beta_m(k)\), with the sum restricted to that sign. Define
\[
 \widetilde\beta_m(k)=\beta_m(k)-M_{m,\rho}\tau_{m,\rho}^{\pm}(k),
 \qquad \rho=k\bmod a_0
\]
separately on the two signed supports. Then \(\sum_{k\equiv\rho(a_0)}\widetilde\beta_m(k)=0\) on each sign. The new coefficient retains true k-units modulo m and has the same pooled square bound: in each residue,
\[
 \|\tau_{m,\rho}^{\pm}\|_2^2\ll a_0/T_0,\qquad
 |M_{m,\rho}|^2\ll (T_0/a_0)\sum_{k\equiv\rho(a_0)}|\beta_m(k)|^2 .
\]
Within a sign all APs are disjoint, so 862998a8 gives \(\sum_{m,k}|\widetilde\beta_m(k)|^2\ll_\varepsilon A^\varepsilon S^4K^4\). The correction is an explicit replacement at the level of actual Fourier coefficients, not a claimed projection commuting with previous masks.

To bound the changed linear trace on \(d\nmid Aa_0\), use true h units, and for each h (actual or complete) let \(x=A\overline{bmh}\bmod d\). Open the k-unit condition by inclusion-exclusion over \(u\mid m\). As \((a_0,u)=1\), each \(\rho\) and \(u\mid k\) define one progression of step \(a_0 u\). The additive frequency on it has distance at least \(1/d\) from the integers, because \(u\) is a unit mod d (all right primes exceed d), and by the true \(d\nmid A a_0\). This holds **even when \(d\) shares primes with \(a_0\)**, with no presumption that x itself is a d-unit. For \(u=1\) or just one prime r, the length \(T_0/(a_0u)\gg N A^{.014785}\) at \(K\ge\sqrt S\). Smooth k-Poisson, also in a translated progression and for negative k, gives arbitrary power decay after the \(\tau\) normalization. For \(u\) containing at least two primes, terms with \(u\gg T_0\) are void away from zero. The remaining \(u\asymp S^2\) have \(T_0/(a_0u)\gg A^{.004945}\); the absolute normalized count is at most
\[
       \frac{a_0}{T_0}\left(1+\frac{T_0}{a_0 u}\right)\ll \frac1u\ll S^{-2}.
\]
In the nonzero-n sum the exact original completion equals the physical h sum minus its complete h average times \(P_*\widehat W_h(0)/d\). Each has total absolute h-weight \(O_\varepsilon(PA^\varepsilon)\) per d, so both receive the just-proved k estimate before summing \(m,\rho,d\). Finally \(\sum_{m,\rho}|M_{m,\rho}|\ll_\varepsilon A^\varepsilon S^4K^4\), seeing the genuine \(q\mid B_m\ne0\) as a divisor count after fixing four right labels and their four actual digits. Therefore the correction, relative to \(C^2(SK)^2\), is bounded by
\[
 O_\varepsilon(A^\varepsilon)\frac{QP N S^4K^4}{S^2 C^2(SK)^2}
   =O_\varepsilon(A^\varepsilon)\frac{PS K^2}{b N S^2}.
\]
The enclosing worst exponent is \(z+3q_*-2\le-.02245\) (even at the tighter \(/b^2\) normalization it is at most \(-.01705\)). No coincident copy of n=0 was omitted in making this correction; it is paid separately in §2.

## 4. Restore the full smooth d dyad exactly

For each \(d\mid A a_0\) and each h-unit, \(e_d(A k\overline{bmh})\) is constant on each residue \(\rho\bmod a_0\). Equivalently \(S_d(n,Ak\overline{bm})\) depends only on \(\rho\) there for every individual n, including n=0. Thus the exact \(\widetilde\beta_m\)-mean zero in every residue permits adding back **all** d divisible into \(Aa_0\) in its **nonzero-n signed trace**, without restoring any physical Y=0 sample: they vanish on the nose for each m and actual n and arch. In particular for \(a_0=1\) this is a literal scalar \(S_d(n,Ak\overline{bm})=c_d(n)\) at \(d\mid A\). The sufficient unsolved trace is now
\[
 QP_*\sum_m\sum_{n\ne0,k}\widetilde\beta_m(k)
   \sum_{\substack{d\asymp N\\(d,bm)=1}}
     \frac{w_d(d/N)}d\widehat W_h(nP_*/d)
                     S_d(n,A k\overline{bm}),
\]
with the same unmodified n-aperture. The standard opposite-cusp scaling of 316a2f3f applies at its actual level \(bm\) with full Fricke \(W_{bm}\), geometric denominator \(d\sqrt{bm}\), and **no** \(e\mid A\) Möbius or \(d_0\mid e\) lift. This chart proves a same-size reduction, not a bound for its full cuspidal newspace or for the all-nonconstant high missing-one term. The projected coefficient now has a top smooth correction; old spectral estimates using only the pooled square can be rederived if needed, but no previously masked trace is claimed to commute with this construction.

[Exact residue lift, centering/aperture and power checker](check_first_box_ell_sampled_smooth_fricke.py).
