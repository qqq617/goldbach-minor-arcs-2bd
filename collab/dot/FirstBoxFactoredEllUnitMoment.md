# Unit-residue fourth moment in the factored ell-pole

This note sharpens the **energy input** in three previously separate ledgers: the true divisor tags of 89999ff9 (proof [FirstBoxFactoredEllMiddleTags.md](FirstBoxFactoredEllMiddleTags.md)), the linear high-\(g\)-response cut of 7796d942 ([FirstBoxFactoredEllHighResponse.md](FirstBoxFactoredEllHighResponse.md)), and the quadratic shifted energy of 9da07c33 ([FirstBoxFactoredEllShiftEnergy.md](FirstBoxFactoredEllShiftEnergy.md)). The smooth \(p\) is still the actual auxiliary integer; \(d\) remains a true prime. These improvements do not identify or intersect the linear and shifted-energy selectors. The dense flat, small-tag both-active covariance is still open.

## 1. The Parseval sample is primitive

Use the exact ell completion of 4c12e45d ([FirstBoxFactoredEllPole.md](FirstBoxFactoredEllPole.md)) and the true additive shifts \(v=\nu+s j/\delta\) of 89999ff9, where \(j=dp\asymp NS\), \((d,p)=1\), and \(\delta\mid p\). On the actual rows \((A,j)=1\) by the inherited \(A\)-unit gates at \(d,p\). At a fixed pair of common right modes define
\[
 T_i(j,y)=\sum_{\substack{r\asymp S\ {\rm prime}\\r\nmid j}}
     \sum_{b\ne0}\psi_{i,r}(b/K)e_j(-b y\bar r).
\]
Here the actual, possibly complex, prime coefficients are included in \(\psi_{i,r}\). The sign can equivalently be absorbed into the caps. The two caps need not be equal. They are smooth and compact at scale \(K\), with uniform bounds on each fixed derivative after a common mode is normalized. This is exactly the inherited separation: the two reciprocal real factors \(e(Ag b/(u r j))\) and \(\overline{e(Ag b'/(u r'j))}\) have bounded scaled derivatives and are separated on compact normalized boxes; the left ell arch is uniformly Schwartz after Poisson, and its subsequent \(g/G\) Fourier modes do not affect the right caps. Thus these caps are independent of \(j,v,g,\nu,\delta\) at fixed mode, apart from the true condition \(r\nmid j\). The envelopes for taking Minkowski across fixed modes are integrable by smooth separation. A fixed number of scale-comparable dyads does not affect the argument.

The exact unit-padded function whose unnormalized \(x\)-Fourier transform is the genuine distinct-right table \(\mathcal G_j(v)\) is
\[
 F_j(x)=1_{(x,j)=1}
       \left[T_1(j,A\bar x)\overline{T_2(j,A\bar x)}
                           -T_{\mathrm{diag}}(j,A\bar x)\right].
\]
Here \(T_{\mathrm{diag}}\) is the part with the two actual right primes equal, with their original two cap families. On the actual \(j\) sample \(x\mapsto A\bar x\bmod j\) permutes the **units**, not merely the nonzero classes. Keep that gate until this change of variables; only then enlarge the positive fourth moments to all \(j\asymp NS\) with their own unit residues. This does not say \(A\) is a unit on the enlarged levels or enlarged \(u\).

Apply pinned [#522(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/522-primitive-residues-and-bounded-common-factors.md#1-全部可逆类), with \(C\asymp NS\), \(H_{\rm test}=K\), and the full upper bound \(M_{\rm test}=S\) for the number of right primes in a dyad (a fixed factor in the dyad is harmless). Its smooth cap hypothesis is that of pinned [#515 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/515-a-fourth-moment-for-projective-prime-sums.md): arbitrary per-prime complex compact smooth caps with uniform scaled derivatives, \(1\le K\le M_{\rm test}\le S\), and \(K\le S^{1-\epsilon_0}\) with a fixed \(\epsilon_0>0\). This holds, for example with \(\epsilon_0=1/4\). The theorem permits \(1\le C\le S^3\); in fact \(SK<NS<S^3\) with power slack. The factor \(S^3 K/C^2\ll SK/N^2\) is a negative power on the enclosing box. Consequently each slot has
\[
  \sum_{j\asymp NS}\sum_{y\bmod j}^{*}|T_i(j,y)|^4
           \ll_\epsilon A^\epsilon(NS)^2(SK)^2 .
\]
The cross-family product has the same bound after Cauchy. The diagonal term has \(|T_{\rm diag}(j,y)|\ll_\epsilon A^\epsilon SK\) at every unit \(y\): each slot is \(O(K)\) at fixed \(r\), while the sum of absolute individual prime slots is \(O_\epsilon(A^\epsilon S)\). For the latter, exact digit Poisson is \(K\sum_{z\equiv y\bar r\ (j)}\widehat\psi_{i,r}(Kz/j)\) up to an immaterial sign in \(z\), and adding the \(b=0\) digit for this identity costs \(O(S)\). In the effective range \(|z|\ll j A^\eta/K\), write \(rz=y+j t\) after choosing a sign and \(y\in[1,j-1]\); then \(|t|\ll S A^\eta/K+1\) and \(y+j t\ne0\). At each \(t\) only divisor-many \(r\) divide this integer, and \(z\) is determined. Smooth tails with absolute bounded prime coefficients are negligible. This diagonal bound uses no extra \(v\)- or level-dependent prime multiplier. It applies on the same primitive sample.

There are \(O((NS)^2)\) available unit positions. Triangle, the two fourth moments and the diagonal estimate give
\[
 \sum_{j\ {\rm actual}}\|F_j\|_2^2\ll_\epsilon A^\epsilon N^2 S^4 K^2,
 \qquad
 \sum_{j\ {\rm actual}}\ \sum_{v\bmod j}|\mathcal G_j(v)|^2
                       \ll_\epsilon A^\epsilon N^3 S^5 K^2.        \tag{1}
\]
The second bound multiplies by \(j\asymp NS\) in unnormalized Parseval. The additive mean subtraction \(F_j^\circ\) in the separate shifted-energy ledger is a contraction on the complete \(x\) group; it need not be supported on the \(x\)-units after that subtraction. Apply its contraction **after** using the exact unit support of \(F_j\), not by invoking the primitive theorem on \(F_j^\circ\).

## 2. Three independent consequences

In each ledger, summing \(j\)-energy over actual \(d,p,\delta\mid p\) costs only divisor multiplicity per \(j\). Exactly the same real caps, true \(p/\delta\) and \(d\) axes, and original comparison target \(N^2S^3\) are used in the following separate applications.

1. **Actual signed middle divisor tags.** At \(\delta\mid p\) use the first Cauchy bound \(\sqrt{NG/F}\,\mathcal M_\delta^{1/2}/\delta\) of 89999ff9, with \(\mathcal M_\delta\) the full \(v\)-energy of that same table on true rows. The injectivity of the actual translated short \(\nu\)-windows stays unchanged for \(\delta\le A^{.10}\). Summing over \(\delta\ge D_0\) and using (1) gives relative cost
   \[
      A^\epsilon \frac K{\sqrt{S D_0}}\sqrt{G/F}.
   \]
   Take \(D_0=A^{.0054}\): the worst exponent is at most \(-.0000575\). Larger tags \(\delta>A^{.10}\) remain paid by their original raw estimate. This is an improvement in the expanded divisor tags, not an extra restriction on the physical \(p\)-sample.

2. **Linear high \(g\)-response.** In 7796d942 apply the actual composite-\(p\) inverse tenth moment to the threshold \(|H_p(v)|\ge A^{.0007}\sqrt G\). The first squared mass loses \(A^{-8(.0007)}\); its square-root gain is \(A^{-4(.0007)}\). Apply (1) to the second factor and sum all retained actual tags as in that ledger. The relative cost is
   \[
      A^\epsilon A^{-.0028}\frac K{\sqrt S}\sqrt{G/F},
   \]
   with worst exponent \(-.0001575\). This statement uses the linear per-mode \(H_p(v)\) selector, not a filter within the shifted quadratic energy.

3. **Quadratic short-shift error.** For the exact \((h,m)\) count of 9da07c33 use (1) and the Haar contraction to improve \(\sum_\delta\mathcal P_\delta\) to \(A^\epsilon N^2S^4K^2\). Every local orbit and both composite-\(p\) cases are unchanged; replace \(H_*\) by \(A^{.2291}\), still below \(P,d,p\) by a power. Thus the contribution of its absolute energy error after the same quadratic Cauchy normalization is at most
   \[
        A^\epsilon \frac{GK}{\sqrt{NS}}
                    \sqrt{1+\log A+H_*}
   \]
   relative to the target. The worst exponent is \(-.0000975\). The estimate pays only that error in the energy decomposition (including \(h=0\)), not a linear signed sub-sum or the wide equal-\(g\) covariance.

For clarity, on the enclosing box \(z=\log_A N\in[.28995,.29005]\), \(\sigma=\log_A S\in[.29989,.300185]\), \(q_*=\log_A(PS)\in[.5624,.5625]\), we use \(\log_A K\le z+\sigma+q_*-1+o(1)\) and \(G\ll F\), \(\log_A F=z+\sigma-q_*\). The respective upper exponents are \(z+\sigma/2+q_*-1-.0027\), \(z+\sigma/2+q_*-1-.0028\), and \(3(z+\sigma)/2-1+.11455\). The primitive factor in #522 has exponent \(\log_A(SK/N^2)\le-z+2\sigma+q_*-1\le-.12708\). All subpower and tail losses may be made smaller than the displayed margins.

For comparison, at \(\delta=1\) the unweighted **short** Parseval energy target from 89999ff9 is still \(N^3S^6 A^{-\epsilon}\). The new full energy (1) is \(N^3S^5K^2 A^\epsilon\); the remaining relative debt in that sufficient energy is \(K^2/S\), with worst exponent \(+.005285\) (half as much in the linear comparison). This sharpened input is not the desired remaining short-energy estimate.

[Exact corners and finite unit-permutation/Parseval tests](check_first_box_ell_unit_moment.py).
