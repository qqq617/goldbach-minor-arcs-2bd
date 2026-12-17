# Entire left \(p\)-Haar component of the centered physical square

This is a strict estimate for a new exact sector of the **whole \(k\)-inside physical** \(\mathcal Q_K\) in 91e84842. It is taken **before** selecting close-lift, repeated-right/left, gcd, or other literal masks. It uses the original centered right tables with their mixed constants. The surviving left-\(p\)-centered physical covariance remains unproved.

With the original first-box scales, the entire left \(p\)-Haar component \(\mathcal Q_K^{\rm Haar}\) satisfies
\[
\mathcal Q_K^{\rm Haar}/(P^2F^3S^3)
   \ll_\epsilon A^\epsilon\, F K/N .
\]
At \(K\lesssim H\), this saves the power \(z+2\sigma-1\le-.109580\). No RH or prime distribution theorem is used here.

## 1. Exact left Haar split, and the correct measure

Retain the actual positive dummy-\(p\) support \((p,A\ell u)=1\), genuine \(u,d,r\) and the right-prime gate \(r\nmid p\). Write \(L=\ell p\), \(\beta=A/L\), and \(u-d=\ell g\ne0\). On the physical progression for the true first hit put \(a=(um-A)/L\). The exact left gate is \(p a\equiv-A\overline\ell\pmod u\), and the second physical lift in the square has \(a'\equiv a\pmod u\). The centered right slot now reads
\[
K\,\widehat\psi_{\ell,u,d,p,r}\!\left(-K(a+\beta)/(u r)\right)
 \left(1_{r\mid d p a-A g}-1/r\right).
\]
Here the cap is the original smooth nonzero \(k\)-band from the \(k\)-inside comparison, including any valid separated mode. The congruence and the inverse progression are exact, since \(m=(A+L a)/u\). We may view this displayed slot as an arithmetically defined function of **every integer \(a\)** even if the corresponding \(m\) is not integral; the true left gate selects exactly the integral original \(m\). In particular the right congruence now uses the integer \(dp a-Ag\), with its existing center intact.

Inside the full physical expansion write
\[
1_{p a\equiv-A\overline\ell\ (u)}
      =\frac1u+\left(1_{p a\equiv-A\overline\ell\ (u)}-\frac1u\right)
\]
on the common residue \(a\equiv a'\equiv\tau\in\mathbb F_u^\times\). There is one such gate for both \(a,a'\), not two. Uniform measure \(1/u\) here is the **additive Haar term** for completing \(p\) modulo \(u\), even though the actual \(p\)-domain has its unit predicate. Nothing is returned to the original \(m\)-Poisson zero. The \(1/u\) term is a positive sum of packet squares over \(\tau\), with the same retained \(p\) domain. We can include \(\tau=0\) for an upper bound in this positive term. Parseval in \(\tau\) contributes a second \(1/u\). Thus, up to the original positive outer weights,
\[
\mathcal Q_K^{\rm Haar}
 \le \sum_{\ell,u,p}\frac{K^2}{u^2}
 \sum_{\lambda\bmod u}
 \left|\sum_{d} \alpha_d\sum_r \beta_r
       \sum_{a\in\mathbb Z}
       \widehat\psi_{\ell,u,d,p,r}\!\left(-K(a+\beta)/(u r)\right)
       e_u(\lambda a)
       \left(1_{r\mid d p a-A g}-\frac1r\right)\right|^2 .
\]
The upper bound is only for the Haar part. Subtracting it from the original support leaves a signed \(p\)-centered covariance, not a new positive norm to be enlarged.

## 2. Exact short \(b\) slot

Use Cauchy in the true AP left label \(d=u-\ell g\), costing \(F\). At a fixed such \(d\) and \(r\nmid p\), the congruence in \(a\) has residue \(C=A g\overline{dp}\pmod r\). The centered indicator is \(r^{-1}\sum_{j\bmod r,\ j\ne0} e_r(j(a-C))\). Poisson on \(a\), at frequency \(\lambda/u+j/r\), gives the **exact** short index
\[
 b=u r n-\lambda r-u j,\quad n\in\mathbb Z,\qquad
 b\equiv-\lambda r\pmod u ,
\]
with coefficient
\[
 \frac{u}{K}\,\psi_{\ell,u,d,p,r}(b/K)\,
               e(\beta b/(u r))\,e_r(A g b\,\overline{u d p}).
\]
Indeed the Fourier transform of \(x\mapsto\widehat\psi(-Kx/(u r))\) is \((u r/K)\psi(u r\,\xi/K)\). The translation by \(\beta\) gives the displayed real factor, and \(j\equiv-b\,\overline u\pmod r\) gives the last phase with the plus sign. This \(b\)-description already includes the right center: on the actual cap, \(0<|b|\ll K\ll r\), so \(j\ne0\) is automatic. Likewise \(|b|\ll K\ll u\) implies at most one \(b=b_\lambda(r)\) per \(r\), and \(\lambda=0\) gives no contribution (would force \(b=0\)).

For \(\lambda\ne0\), the permitted true prime table has magnitude
\(M_{u,\lambda}\ll K(1+S/u)\ll KS/N\), since each \(b\) determines one residue \(r\bmod u\). Set \(J_r=(b+\lambda r)/u\). This is an integer and a unit modulo \(r\) because \(u J_r\equiv b\not\equiv0\pmod r\). Consequently the arithmetic phase is exactly
\[
                         e_r(A g J_r\,\overline{d p}).
\]
There is no real-phase deletion in this simplification. All \(A\)-prime exclusions are the original ones, so \(A g J_r\) is a unit at every participating true prime \(r\).

The retained factor \(e(\beta b/(u r))\) is a smooth function on compact normalized \((b/K,r/S,u/N,\ell/P,p/S)\) scales with derivative costs bounded by the original arch envelope: its scale \(AK/(P S^2 N)\) is \(O_{\log}(1)\). The exact \(\psi\)-modes also have common smooth separation at these scales (and at \(d/N\) if present). At fixed \((u,g,\lambda)\), extract the bounded outer factors in \((\ell,d,p)\) by Fourier separation, leaving coefficients depending only on the right labels \(r,b_\lambda(r)\) and the fixed \(u,g,\lambda\). The compact support in \(b/K\) is retained by first inserting the same fixed band; changing modes does not enlarge it to \(|b|\gg K\). Minkowski with the integrable mode envelope gives only subpower loss. In particular the arithmetic prime table is independent of \((\ell,d,p)\) after this separation. If an actual comparison has an interval orientation cutoff in \(r\) at \(p\), keep the maximum over such intervals in the second-moment bound below; standard dyadic decomposition and random signs of disjoint fixed nodes give at most logarithmic loss. No arbitrary moving prime gate is allowed.

## 3. Positive enlargement after divisor recovery

After Parseval and the \(d\)-Cauchy step the \((u/K)^2\) in the a-Poisson expression cancels exactly the \(K^2/u^2\). Fix \(u,g,\lambda\) and one extracted mode. Put \(t=dp\). Each \(t\asymp NS\) has at most divisor-many originals: a divisor \(d\) determines \(p=t/d\) and \(\ell=(u-d)/g\). The gate \(r\nmid p\) is precisely \(r\nmid t\) on the original positions since the genuine \(d\) is smaller than \(r\). Use this gate to define the whole extended table. The remaining task at these fixed labels is at most a subpower times
\[
 \sum_{t\asymp NS}
 \left|\sum_{r\in\mathcal P_{u,\lambda}} \beta^*_{r}\,
           1_{r\nmid t}\,e_r(A g J_r\,\overline t)\right|^2 .
\]
Only now enlarge \(t\) with a positive smooth majorant of length \(T=S^2 A^\epsilon\), covering the actual interval. The separated factors \(\beta^*_r\) are fixed, not selected by \(t\).

Complete the products over \(r\) or \(rr'\). The diagonal unit average is at most 1. For distinct \(r,r'\), the exact complete average is \(1/(rr')\) because the two nonzero inverse waves each have complete sum \(-1\), and CRT factors them. The nonzero Poisson modes have arbitrarily rapid decay on the \(T/(rr')\) scale. The zero averages and all tails together therefore give \(O_\epsilon(A^\epsilon S^2M_{u,\lambda})\). This upper bound includes any exact fixed right-prime subtable and the indicated dyadic interval maximum. It is not applied to the signed \(p\)-centered remainder.

Summing the resulting \(S^2(KS/N)\) over \(O(N)\) genuine \(u\), \(O(F)\) nonzero \(g\), and \(O(N)\) values of \(\lambda\), and inserting the \(F\) Cauchy factor, yields
\[
\mathcal Q_K^{\rm Haar}\ll_\epsilon A^\epsilon F^2 N K S^3 .
\]
The target is \(P^2F^3S^3=N^2F S^3\), giving the asserted ratio.

The untouched sign now has the exact factor
\(\big(1_{pa\equiv-A\overline\ell\ (u)}-1/u\big)\) on the common \(a,a'\) residue, in addition to both original right centers and real arches. This Haar proof does not bound that sign or assert that its terms commute with other projected or physical masks.

[Exact arithmetic checker](check_first_box_k_inside_left_p_haar.py).
