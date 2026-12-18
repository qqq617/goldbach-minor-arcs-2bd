# Short centered digit waves in the marked two-table norm

This is an exact alternative treatment of the prohibited zero digit in the [marked two-table comparison](FirstBoxFactoredEllMarkedTwoTableShortJ.md) at the same original periodic full q-lift and original positive atom. It replaces the K-scale minus separate long hole decomposition by a single short wave with an exact finite local center. Its own \(|j|\le A^{.0064}\) piece is paid independently (not identified with the previous mixed-scale j mask). The formula below gives a true fully-unit wide-j Fourier target, not an estimate of the wide contribution.

## 1. Exact short wave and both centers

At every original \(c=qw\), \(r\nmid c\), and any signed integer representative \(x_0\) of the original x residue, write \(\theta_k=x_0+ck\). Poisson on the unrestricted digit sequence gives
\[
 \sum_{u\in\mathbb Z}\psi_r(u/K)e_c(ux_0\bar r)
   =K\sum_{k\in\mathbb Z,\ r\mid\theta_k}
                \hat\psi_r(-K\theta_k/(r c)).
\]
The phase convention follows directly because \(\theta_k/r\) on the marked copies is exactly \(x_0\bar r\bmod c\). Now apply ordinary Poisson to the **entire same real k-line**, without the prime condition:
\[
 \frac K r\sum_{k\in\mathbb Z}\hat\psi_r\!\left(-\frac K r(x_0/c+k)\right)
 =\sum_{\nu\in\mathbb Z}\psi_r(r\nu/K)\,e(\nu x_0/c)
 =\psi_r(0).
\]
This holds for negative, positive or multiply shifted \(x_0\); the last equality uses the fixed actual smooth digit support and \(r/K\to\infty\). Thus the original nonzero-digit input has the **one exact short-scale expression**
\[
             Z_r(c,x_0)=
 K\sum_{k\in\mathbb Z}
       \hat\psi_r(-K\theta_k/(r c))\left(1_{r\mid\theta_k}-\frac1r\right).
\]
Both terms in the parentheses use the same genuine Schwartz wave, with \(|\theta_k|\ll_* c\, S/K\) effectively, not a long artificial zero-hole cap. This local center is additive on the r-residue. Independently the complete q-fiber mean of the original table is zero, *for each fixed \(x_w\bmod w\)*:
\[
 \sum_{t\bmod q}Z_r(qw,x_w+w t)=0
\]
because its exact \(e_q(u\bar r\,t)\) fiber sum has \(q\mid u\), impossible for the retained nonzero \(|u|\ll K\ll Q\). This requires \(r\nmid q w\) but not \((q,w)=1\). It does not identify the average of \(|Z_r|^2\) with zero; nor does it erase the later \(q\mid M\nu+RV\) condition.

## 2. Narrow j with the new centers

In the distinct active pair expand both short waves and write \(\theta=\theta_k,\theta-cj=\theta_{k-j}\). For every k and j both integers are nonzero since they equal the original w-unit x modulo \(w>1\). For either integer v on this same line the absolute sum over active prime labels of its centered projector is at most
\[
     \sum_{r\in\mathcal P_1,\ r\nmid c}
              |1_{r\mid v}-1/r|
          \le \tau(|v|)+\sum_{r\asymp S}r^{-1}\ll_*\!1.
\]
This handles both mixed spike/harmonic patterns and both harmonic factors in the absolute pair bound; it does not discard their signs for the wide residual. At fixed j the product of the two actual Schwartz tests has k-sum \(O_*(S/K)\), uniformly in this translation and the prime caps. As usual restrict only polynomial-size v before the divisor bound and sum the Schwartz tails afterwards. Including both K front factors, every \(|j|\le A^{.0064}\) therefore contributes a pointwise active weight \(O_*(SK(1+A^{.0064}))\) before multiplying by the genuine spectator factor. The literal spectator-distinct coefficient is unchanged \(|Z_2|^2-B_2\); the previous positive one-atom bound and full left Parseval apply on the same w-unit x-line. This yields at most \(A^{.0064} Q^2 W^2 J_0(SK)^2\) for this new narrow signed piece, and the already established original Cauchy pairing and #516 normalizer give \(-.005500\) worst linear exponent. No two independent representative cuts were inserted. The repeat union can still be accounted for in its original positive decomposition; this note only uses two distinct active slots below.

## 3. Exact wide Fourier pairing, including composite levels

Put \(L=S/K\) and take fixed distinct active primes \(r,r'\) with \(R=rr'\), distinct spectator primes \(p,p'\) with \(M=pp'\), all in the original color roles. For fixed spectator digits \(v,v'\ne0\) put \(V=p'v-pv'\), so \(V\in U_M\). Each prime here is a true c-unit. Let \(P_w(x)=|N_w(x)|^2\) on \(U_w\) and zero outside, with normalized \(\hat P_w(\ell)=w^{-1}\sum_{x\bmod w}P_w(x)e_w(-\ell x)\). For fixed signed j define
\[
 A_j(y)=\hat\psi_r(-S y/r)
           \overline{\hat\psi_{r'}(-S(y-j/L)/r')},\qquad
 H_j(\theta)=\left(1_{r\mid\theta}-\frac1r\right)
             \left(1_{r'\mid\theta-cj}-\frac1{r'}\right).
\]
The exact distinct pair contribution at these q,w, primes, digits and j (apart from the original spectator digit coefficients) is
\[
 K^2\sum_{\theta\in\mathbb Z}
    A_j(\theta/(cL)) H_j(\theta) P_w(\theta)e_c(\theta V\bar M).
\]
This is the genuine single common theta before any Poisson, with P_w evaluated at the original residue mod w. For the convention of (1), the Fourier coefficient of \(H_j\bmod R\) at a residue \(a\) is
\[
 \widehat H_j(a)=R^{-1}1_{(a,R)=1}\ e_{r'}(-a c j\bar r).
\]
Both zero local modes vanish, by the exact local center, independent of the real test.

Apply theta Poisson after opening \(P_w\) and this centered finite spectrum. Its literal integer frequency satisfies
\(\nu\equiv-a c-(V\bar M+q\ell)R\bmod cR\).
The \(R\)-coordinate determines \(a=-\nu\bar c\bmod R\), making the local phase \(e_{r'}(\nu j\bar r)\) and forcing \((\nu,R)=1\). The \(c\)-coordinate after multiplying by M gives
\[
 q\mid M\nu+R V,\qquad
 \ell\equiv -(M\nu+R V)/q\cdot\overline{RM}\pmod w .
\]
The division by q here is a **literal integer division**. No inverse of q at w is used, even on real shared factors of q,w. Hence the exact alternative formula is
\[
 \frac{K^2 c L}{R}
 \sum_{\substack{\nu\in\mathbb Z\\(\nu,R)=1\\q\mid M\nu+RV}}
       \hat A_j(\nu L/R)\ e_{r'}(\nu j\bar r)\
       \hat P_w\!\left(-\frac{M\nu+RV}{q}\overline{RM}\right).
\]
The coefficients \(\hat A_j\) have rapidly decaying tails in \(j/L\) and \(\nu L/R\) with the true given prime hats, so the effective apertures are \(j\ll_* L,\ \nu\ll_*SK\). In particular \(\nu=0\) is absent exactly. Since \(V\) is a true M-unit and \(\nu\) a true R-unit, \(M\nu+RV\) is a unit at every genuine right prime and is nonzero. Its quotient is not assumed to be a w-unit. The sought wide covariance still has the actual \(\nu,q,V\) shared lock, complex phase \(e_{r'}(\nu j\bar r)\), and the original variable w inverse-density spectrum. Triangle over prime quadruples at this point does not give the needed bound; the exact mean removal is not a claim of generic cancellation.