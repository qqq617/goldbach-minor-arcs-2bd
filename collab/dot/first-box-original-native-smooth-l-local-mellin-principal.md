# Local Mellin principal arms of the smooth-\(\ell\) native comparison

**Scope.** Only on the widened primitive-\(\kappa\) portion of [the independent smooth-\(\ell\) rerun], all local principal character pieces of its **unit-\(a\)** Kloosterman sum are strictly paid. This applies neither to the original \(d\)-prime signed Gram nor to an arbitrary \(\kappa\)-mask on another chart.

Put \(B=A\kappa\bar q\bmod c\), a unit at every actual \(c=up'V'\) prime, and let \(P_v\), for squarefree \(v\mid c\), be the product of the local unit-\(B\) averages at primes dividing \(v\), acting on the finite \(S_c(-a,B)\) kernel only. All actual smooth weights, prime/digit supports and other coefficients stay outside this finite average; extension by character zero from unit \(B\) is not used. At \(t\mid c\), write \(\lambda=\overline{c/t}\bmod t\). The local exact average is
\[
 \frac{1}{t-1}\sum_{b\bmod t}^{*}S_t(-a\lambda,b\lambda)
   =-\frac{1}{t-1}\sum_{z\bmod t}^{*}e_t(-a\lambda z)
   =\begin{cases}-1,&t\mid a,\\ 1/(t-1),&t\nmid a.\end{cases}
\]
This includes \(a=0\). The projections commute here because they act on disjoint finite \(B\) coordinates of the **same** kernel, not on a changed weight.

For any \(Z\mid c\), first make the exact selection \(Z\mid a\) in the full \(\ell\)-Poisson. Its \(Z\)-local Kloosterman factors are exactly \(\mu(Z)\) and unaffected by \(P_v\). Put \(D_*=\operatorname{lcm}(Z,v)\). Then the joint selection/projection is precisely
\[
 \frac{\mu(Z)}Z
 \prod_{\substack{t\mid v\\t\nmid Z}}\frac{-1}{t-1}
 \sum_{\ell\in\mathbb Z}W(\ell)\,
    1_{(d,c/Z)=1}\,
    e_{c/D_*}(Ag\kappa\overline{d q D_*}),\qquad d=u-\ell g.
 \tag{1}
\]
To see the coefficients and signs with no truncated-period substitution, put \(a=Zb\) and reduce the unchanged exponential phase and Fourier scale to \(c/Z\). In the exact inverse Poisson on this modulus, the true physical phase has local factor \(e_t(Ag\kappa\overline{d q Z}\lambda')\), where \(\lambda'\) is the corresponding CRT unit. Its local unit-\(B\) average at \(t\mid v,\ t\nmid Z\) is \(-1/(t-1)\) when \(d\) is a unit there and zero otherwise, since the original \(d\)-unit indicator is retained. At primes outside \(D_*\) the CRT multipliers combine to the actual denominator \(d q D_*\) written in (1). In particular the \(d\)-unit condition is removed only at primes of \(Z\); even a prime removed from the phase because of \(v\) still has its original \(d\)-unit gate if it is not in \(Z\).

All extra \(d\)-unit selectors in (1) are exterior: after inverse Poisson the actual row is \((u,p',V',g,\ell)\), and \(d=u-g\ell\) depends on none of the inside \((s_i,h_i)\). Compact separation of the same real smooth modes does not touch these selectors or their signs. Their absolute values are at most one on the sample, so the row numbers and recovery multiplicity used in (4)–(6) of [the independent smooth-\(\ell\) rerun] still apply after freezing all the genuine weighted primes in \(D_*\). The harmonic factor in (1) is \(O(1/D_*)\). All remaining \(\kappa\)-unit restrictions must still be treated by the same literal IE from that proof; the frozen \(D_*\)-primes' own \(\kappa\)-unit tests stay in the common coefficient. When \(D_*=uV'\) or \(c\), the absolute physical row count itself gives relative \(O_*(H^2/(uV'))\) or \(O_*(H^2/c)\), respectively, regardless of the bounded extra selectors or \(\kappa\)-unit checks. These are strictly smaller than the quoted \(-.010\) power.

Now restrict literally to \((a,c)=1\) by exact IE over \(Z\mid c\) and remove local principal terms by the identity \(1-\prod_{t\mid c}(1-P_t)=\sum_{v\mid c,v>1}(-1)^{\omega(v)+1}P_v\) on the finite kernel. Every term has \(D_*>1\), so the bound just proved applies, without any Fourier truncation crossing these finite selections. This leaves the genuinely all-three local nonprincipal Kloosterman expansion on the unit-\(a\), unit-\(\kappa\) widened rows. No estimate of that signed covariance is asserted.

[the independent smooth-\(\ell\) rerun]: first-box-original-native-smooth-l-poisson-a-axes.md
