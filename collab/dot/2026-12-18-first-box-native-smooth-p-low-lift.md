# Smooth-p opposite variance: true small Poisson lifts and the compatible scalar cancellation

Work in the **same** sign-bearing opposite variance with the smooth integer p extension and target (2) of [the smooth-p comparison](2026-12-18-first-box-native-opposite-smooth-p.md). Keep the genuine three-active branch \(r\ne r'\), \(r\not\equiv r'\pmod u\); one may already have removed its specified narrow residue strip, since that selector on \(r,r',u\) is independent of k and the Poisson lifts. This note bounds actual small integer lifts after the common k-Poisson, including their compatible centered versions. It does not transport any of the older expanded covariance masks or bound the wide large-lift discrepancy.

## 1. Exact lift and the one real shift

All original roles \(u,d,d',r,r'\) remain the true distinct-size primes where specified in the comparison; \(d,d'\ne u\), but \(d=d'\) is possible. Set
\[
  g=(u-d)/\ell,\quad g'=(u-d')/\ell,\quad
  D_{\rm L}=[d,d'],\quad c=u r r',\quad
  B=g(D_{\rm L}/d)r'-g'(D_{\rm L}/d')r.
\]
These are exact integers and both signed \(g,g'\) are nonzero of size \(O(F)\). We have \((D_{\rm L},c)=1\). The dummy p is supported in the same smooth \(p\asymp S\) interval, and the original positive extension gates are precisely \((p,c)=1\) after the two opposite-prime sums are opened. Keep them after Poisson. Both \(r,r'\) are coprime to \(AB\): reduction at \(r\), for example, leaves \(g(D_{\rm L}/d)r'\ne0\), since these smaller factors are units and \(r'\ne r\).

In each fixed \((\ell,t,u,d,d',r,r',p)\), the three local coefficients of the previous comparison are precisely those of
\[
 e_c(AkB\,\overline{D_{\rm L}p})\,e(k\gamma_p),
 \qquad \gamma_p=\frac{A}{u\ell p}\left(\frac1r-\frac1{r'}\right).
 \tag{1}
\]
For instance at \(u\), after the factor \(\overline{rr'}\), the combined numerator divided by \(D_{\rm L}\) is \(g/(d r)-g'/(d'r')\equiv-\bar\ell(\bar r-\bar r')\pmod u\). At \(r\), after the factor \(\overline{u r'}\), only \(g\overline{u d}\) remains, and at \(r'\) only \(-g'\overline{u d'}\). Multiplication by \(A k\) gives the old orientations. In particular the wide condition at \(u\) is also preserved. The genuine real phase \(\gamma_p\) is **not** discarded.

Use \(\widehat W(\xi)=\int W(v)e(-v\xi)\,dv\), with the existing compact smooth band weight \(W\) supported away from zero, and no further k-dependent selectors. The same role weights after legitimate mode separation are independent of k in the following Poisson, other than the common \(W\). The exact transformed sum of (1) is
\[
 K \sum_{\substack{w\in\mathbb Z\\
              w\equiv AB\overline{D_{\rm L}p}\ (c)}}
              \widehat W\!\left(-K(w/c+\gamma_p)\right).
 \tag{2}
\]
Thus the arch shifts the center of \(w\) by \(-c\gamma_p\), not its residue class. On the effective scales \(K|\gamma_p|\lesssim A^{o(1)}\); ordinary Schwartz tails bound the entirety of (2), and the small-lift argument below actually uses only \(\|\widehat W\|_\infty\) on its counted terms. Define the true integer lift
\[
                       n=(D_{\rm L}p w-AB)/c .
 \tag{3}
\]
All n signs in the following counts are allowed.

## 2. Strict bounds on small n

Fix one actual \((\ell,t,u,d,d')\), hence the two actual \(g,g'\). In the two layouts the equation (3) yields the following exact finite restrictions.

* **Distinct \(d,d'\).** Here \(D_{\rm L}=d d'\). Reduction gives
  \[
    n\equiv-A g d'\overline{u r}\pmod d,\qquad
    n\equiv A g' d\overline{u r'}\pmod {d'} .
  \]
  Both right sides are units. In particular \(n=0\) is impossible in this layout. For each fixed allowed \(n\), they pin one \(r\)-residue modulo \(d\) and one \(r'\)-residue modulo \(d'\). There are \(O((S/N)^2)\) right-prime choices, even allowing an interval of integers for this last upper count.
* **Same \(d=d'\).** Here \(D_{\rm L}=d,\ g=g'\), and
  \[
       n\equiv-A g\,\bar u\,(\bar r-\bar r')\pmod d.
  \]
  Fix \(n\) and \(r\); this either pins one unit \(r'\)-residue modulo \(d\) or is impossible. There are \(O(S^2/N)\) choices of \(r,r'\). At \(n=0\) it is exactly \(r\equiv r'\pmod d\), not an assertion of equality modulo \(u\). This zero may occur on the wide u-residue branch.

For every such fixed \(n,r,r'\), the integer \(AB+c n\) is nonzero because it is a unit modulo \(r\). It has polynomial height throughout the stated small-n windows. Equation (3) forces the artificial **integer** p to be a divisor of it (and still requires the original expanded gate \((p,c)=1\)), so there are divisor-many p and at most one w for each. This is an absolute bound on the actually transformed terms, not a positive inequality in the earlier signed \(k\)-expansion.

There are \(O(P^2)\) true \((\ell,t)\), and per such pair \(O(F^3)\) choices of \(u,d,d'\) in the distinct layout or \(O(F^2)\) in the coincident layout. Therefore the contribution of \(1\le |n|\le Y\) to the genuine comparison, after absolute values only on these selected terms in (2), is bounded respectively by
\[
 A^\epsilon P^2 K Y F^3 S^2/N^2,\qquad
 A^\epsilon P^2 K Y F^2 S^2/N .
 \tag{4}
\]
At \(n=0\) only the second layout can contribute, with the same bound and \(Y\) replaced by 1. The signs and original bounded weights (and both restored orientations of the signed first-square table) are harmless after this exact lift selection and counting.

The normalized target in this comparison is \(P^2 F^3 S^3/K\). Thus (4) gives the squared relative ratios
\[
 Y K^2/(N^2 S),\qquad Y K^2/(N F S).
\]
For the distinct layout take \(Y=A^{.574}\); the worst exponent is \(.574+\sigma+2q-2\le-.000815\). For the same layout take \(Y=A^{.311}\); the worst exponent is \(.311+3q-2\le-.001500\). The allowed log and arbitrary-small-power factors can be chosen smaller than these strict margins. In particular zero in the same layout has an even stronger separate margin.

## 3. Exact uniform subtraction and the signed high-lift remainder

For fixed \((\ell,t,u,d,d',r,r')\), write
\[
  n=n_0+D_{\rm L}s,\qquad
  n_0\equiv -AB\,\bar c\pmod{D_{\rm L}},\qquad
  a=(AB+c n_0)/D_{\rm L},
\]
with any full representative of \(n_0\). Then \(p w=a+c s\), and \(w\) is an integer exactly when \(p\mid a+c s\); the primes making up \(c\) remain excluded from the artificial p. Hence (2) can be written for each allowed fixed p as
\[
 K\sum_{s\in\mathbb Z}
   \left(\mathbf1_{p\mid a+c s}-\frac1p\right)
   \widehat W\!\left(-\frac Kp (s+a/c+p\gamma_p)\right).
 \tag{5}
\]
This is **exact** on the full integer line. Indeed the subtracted uniform term, before the factor \(K\), is \(K^{-1}\sum_{j\in\mathbb Z} e(j(a/c+p\gamma_p))W(jp/K)=0\) by Poisson, since \(W(0)=0\) and, for \(j\ne0\), \(p/K\to\infty\) and \(W\) is compactly supported. Thus the true real shift survives throughout, and does not spoil the scalar cancellation.

Uniform subtraction on a **truncated** small-lift range is not implicitly asserted to vanish. It is paid separately using the same (4): for fixed n, the same arithmetic progression restrictions on \(r,r'\) hold independently of p; in place of the divisor bound on p, sum the smooth weights divided by \(p\), which is \(O(1)\) on this containing \(p\asymp S\) interval. Thus both the true small-lift part and its compatible centered version meet the strict bounds above, including \(n=0\). After this exact removal the remaining target is the genuinely **signed** sum (5) restricted to larger actual n in the two layouts, with all original weights and the real shift. No estimate of that discrepancy, and no full first-box closure, is claimed.

[Exact arithmetic checker](check-first-box-native-smooth-p-low-lift.py).
