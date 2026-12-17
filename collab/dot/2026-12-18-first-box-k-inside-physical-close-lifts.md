# A \(k\)-inside positive comparison and its physical close-lift terms

This is an alternative sufficient comparison for the original signed first-box nonzero term, before the row absolute in #517. It is not the \(\mathcal M_K\) comparison with \(k\) outside the square, and it does not import masks from the other smooth-\(p\) charts, the direct linear determinant chart, or D8. It gives an exact right-centered physical form, its sharp-scale absolute baseline, and strict estimates for the physical diagonal and near-lift terms.

## 1. Where the positive comparison starts

Use (1) of [f6f1bf98](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f6f1bf988ecab699138abe27910924b83cc2ebd2/collab/dot/2026-12-17-first-box-pre-abs-double-centered-determinant.md), i.e. the genuine post-first-square nonzero \(m\)-Poisson term with \(\alpha_u\overline{\alpha_d}\beta_p\overline{\beta_r}\), real phase \(e(Ak/(u\ell p r))\), and inverse phase \(e_{u r}(A g k\overline{dp})\), where \(u-d=\ell g\ne0\). The repeated left and right positions and the original \(m\)-Poisson zero have already been handled there. Extract \(M/(PS^2)\). The target of the resulting signed linear sum is \((NS)^2\) with a power saving. Work one dyadic \(0<|k|\asymp K\lesssim H\) at a time with the original smooth nonzero band; a finite right- or left-order orientation restriction can stay inside the packet.

First Cauchy in the original outer labels \((\ell,u,p)\), with \(t=u\bmod\ell\) determined, leaving **the entire sum over \(k,d,r\)** inside. The outer count is \(O(PNS)=O(P^2FS)\). After that positive step broaden \(p\asymp S\) to a smooth integer, preserving \((p,A\ell u)=1\), which was automatic on the original true right prime at these first-box scales, as well as the summand-level \(r\nmid p\). There is no restriction \((p,k)=1\) in this comparison. The sufficient positive norm is
\[
\mathcal Q_K=\sum_{\ell,u,p}w_p(p/S)
 \left|\sum_{\substack{d\equiv u\ (\ell)\\d\ne u}}\!
 \alpha_d\sum_{\substack{r\asymp S\\r\nmid p}}\!
 \beta_r
 \sum_{k\in\mathbb Z}\psi_{\ell,u,d,p,r}(k/K)
 e(Ak/(u\ell p r))e_{ur}(Agk\overline{dp})\right|^2 .
\]
Outer weights bounded by the inherited fixed log powers can be majorized here. The \(\psi\) notation includes the genuine real arch from the normalized \(M\)-hat and any separated modes or orientation gates. Each cap is uniformly smooth on a fixed compact nonzero \(k/K\)-band, with the inherited subpower derivative losses. In particular the explicit real phase in the formula is not absorbed into a changed modular representative. Its dependence is accounted for in the physical identity below. The target is
\[
                     \mathcal T_{\mathcal Q}=P^2F^3S^3,
\]
because \(((NS)^2)^2/(P^2FS)=P^2F^3S^3\). A power saving in \(\mathcal Q_K/\mathcal T_{\mathcal Q}\) suffices for its original signed band by Cauchy. The per-row absolute variant with \(r\)-dependent signs is not asserted.

## 2. Physical CRT, and exact right centering

Put \(L=\ell p\), and let \(i=\overline{dp}\pmod{ur}\). This inverse exists on every enlarged term: \(u,d\ne r\) by scale, \(d\ne u\) are genuine primes, and the relevant \(p\) units are retained. Define
\[
m_0=\frac{A(1+\ell g p i)}u .
\]
This is integral since \(1+\ell g p i\equiv1-dp i\equiv0\pmod u\). Moreover \(u m_0-A=A\ell g p i\) and \(d m_0-A=A\ell g(dp i-1)/u\). Thus \(m_0\) gives exactly the joint class
\[
u m\equiv A\pmod L,\qquad d m\equiv A\pmod r .
\]
The CRT has coprime \(L,r\); \(r\nmid\ell\) by scale and \(r\nmid p\) by the actual gate. The first condition is a single class modulo \(L\), with \(u\) a unit there. The algebra does not require \(p\) to be prime. Its precise phase is
\(e(km_0/(Lr))=e(Ak/(u\ell pr))e_{ur}(Agki)\).

Poisson on \(k\) now returns the exact physical expression
\[
K \sum_{u m\equiv A\ (L)}
       \widehat\psi_{\ell,u,d,p,r}(-Km/(Lr))
       \bigl(1_{r\mid d m-A}-1/r\bigr).
\]
Indeed the joint hit gives the first term. For the second, write \(m=L(s+\xi)\) in the full first class. Poisson gives
\[
\frac{K}{r}\sum_{s\in\mathbb Z}\widehat\psi(-K(s+\xi)/r)
=\sum_{j\in\mathbb Z}\psi(jr/K)e(j\xi)=0.
\]
This uses the cap's compact nonzero support and \(K\ll r\), with no \(k=0\) value. Both right-hit factors after squaring can therefore use the same exact subtraction on the full physical progression. This is a right center **inside the new \(\mathcal Q_K\)**, not the other prime center in the pre-absolute linear comparison. After restricting two physical lifts, a center is not reinserted by repeating the zero calculation on a shorter interval; instead we already have the exact centered expansion of the full norm.

## 3. Absolute baseline and close-lift sector

The physical scale is \(L S/K\), so one fixed left progression contains \(O(A^\epsilon V)\) effective \(m\)-representatives, \(V=S/K\). More precisely the uniform Schwartz envelope in \(m/(LV)\) can be summed over dyadic tails, using sufficiently many derivatives to absorb polynomial-sized label counts. For each genuine \(d\) and any \(m\), \(dm-A\ne0\) because \(d\) is a prime not dividing \(A\). On effective ranges it has polynomial size. Thus, even with the right center,
\[
\sum_{r\asymp S}|\beta_r|\left|1_{r\mid dm-A}-1/r\right|\ll_\epsilon A^\epsilon .
\]
The true \(d\)-count at each outer row is \(O(F)\). This gives \(\mathcal Q_K\ll_\epsilon A^\epsilon P^2F^3S^3\) on the entire physical support. This absolute bound has **no power saving** at the required target.

For two physical lifts in a square, write \(m'-m=L h\) since the first class is identical. The entire literal sector \(|h|\le J\) has only \(O(1+J)\) possible \(m'\) per \(m\), including the exact equality. The same positive majorant yields
\[
 \left|\mathcal Q_K\big|_{\{|h|\le J\}}\right|/
                    \mathcal T_{\mathcal Q}
       \ll_\epsilon A^\epsilon\frac{K(1+J)}{S}.
\]
In particular \(J=A^{.1470}\) pays power \(-.000450\) in all enclosing first-box corners, since \(\log_A(H/S)=z+q_*-1\) with \(z=\log_A N\) and \(q_*=\log_A(PS)\). The slash notation refers to the literal signed expansion of the physical square and not to a sign-definite subnorm.

The exact same-left \(d=d'\) sector has a separate factor \(1/F\) by dropping one left choice in this same pointwise divisor majorant. The exact same-right \(r=r'\) sector costs \(O_\epsilon(A^\epsilon(K/S+1/S))\): in the real hit-hit piece fix \((m,d)\), choose the divisor-level \(r\) of the nonzero \(d m-A\), then for each \(d'\) the other hit \(r\mid d'(m+Lh)-A\) pins \(h\bmod r\) since \(d'L\) is a unit. An effective \(O(V)\)-window gives only \(O(1+V/r)=O(1)\) such lifts (use dyadic decay for tails). In a hit-constant piece the true hit again identifies divisor-many \(r\) and the other factor costs \(1/r\). Two constants give \(\sum_r r^{-2}\ll1/S\). These three estimates are valid on subsets after taking the indicated positive majorants. Thus a disjoint partition removes their finite union, with true center coefficients intact.

## 4. The untouched wide sign

In the remaining physical expansion one can require \(d\ne d'\), \(r\ne r'\), and \(|m'-m|>L A^{.1470}\). Keep
\[
a=(u m-A)/(\ell p),\qquad
a\equiv -A\,\overline{\ell p}\pmod u,\qquad
a'=a+u h .
\]
The two actual centered right gates are \(r\mid dp a-Ag\) and \(r'\mid d'p(a+u h)-Ag'\), each with its corresponding \(1/r\) or \(1/r'\), and the two original Schwartz weights in \(m,m'\) keep their sign. These identities follow by multiplying \(dm-A=\ell(pa-gm)\) by \(u\), and likewise for \(m'\). Neither the single-slot cancellation on the full \(m\)-line nor the absolute baseline proves a strict bound for this wide signed covariance. No combination with a \(k=k'\), Ramanujan, high-content or representative-frequency sector is inferred.

[Exact arithmetic checker](check_first_box_k_inside_physical_close_lifts.py).
