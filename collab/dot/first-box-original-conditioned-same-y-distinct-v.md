# Original first-box conditional \(Y\) row: signed distinct-\(V\) variance

**Scope.** An exact decomposition of the original \(\#531(1)\) type-56 column with \(\ell=DP_0j,\ U=Y,\ m=XZT\), followed by a power-saving signed estimate for **distinct true \(V,V'\)** in the positive smoothly enlarged variance of its first, conditionally centered part. The same-\(V\) main is retained and evaluated, not paid at a power. The second, lower-modulus \(D_\ell\) part is not estimated here. In particular this note does not bound the original linear \(\mathcal T_{56}^{\circ}\), any earlier reconstructed high table, or a shifted-\(\ell\) covariance.

## 1. Exact unit center and pre-square placement

Write \(L=\log(2A)\), \(\ell=DP_0j\asymp P,\ U=Y\asymp N,\ m=XZT\asymp M,\ V\asymp R\), and \(NM\asymp_{\log} A\), with the original mother endpoint scales and \((A,U\ell V)=1\). Defining
\[
 D_b(n)=1_{b\mid A-n}-\frac{1_{(n,b)=1}}{\varphi(b)},
\]
we have the literal original identity
\[
 D_{\ell V}(mU)
   =1_{\ell\mid A-mU}\,D_V(mU)
      +D_\ell(mU)\frac{1_{(mU,V)=1}}{\varphi(V)}.                 \tag{1}
\]
This follows from \((\ell,V)=1\); the actual right-prime unit in the second term is retained. \(V\) is larger than all factors of \(\ell\); \(U\) is also larger than all factors of \(\ell\), and is smaller than \(V\). These are size separations of prime **factors**, not a claim that \(\ell<U\). They ensure \((U,\ell V)=1\), for every retained true \(U,\ell,V\), including when the original \(T\) is a two-prime product. No condition \((m,V)=1\) is imposed artificially.

Use the small physical independent cells or the exact finite product-comparison modes of [\(\#306\), §4] before any Cauchy. At each such mode the actual first term of (1) has exterior coefficients in \((m,\ell)\), a \(Y\)-prime coefficient, and interior \(\beta_V\) independent of \(m\). A \(DV\) comparison with a fixed band uses one mode in \(D\), another in \(V\); the \(P_0j\) gate belongs wholly to \(\ell\), and the original \(X,Z,T\) ordering belongs to the genuine \(m\) coefficient (a comparison against \(Y\) is separated as above). A mother product comparison uses one mode of \(m\) and one of \(Y\). The original logarithms split as sums of one-slot logarithms. No weight depending jointly on \(V,m\) is assumed separable merely by taking a bound on it; any allowed exact multiplicative comparison is separated in this pre-square step. In particular the normalization below uses neither a \((A-mU)/(\ell V)\)–dependent auxiliary cutoff nor a high Fourier projector. Fixed real modes' coefficients have only the usual logarithmic bounds, so the power estimates tolerate their integrated coefficient cost. In the local lemma the entries \(\beta_V\) may be arbitrary complex and may even depend on the fixed \((\ell,U)\), but are independent of \(m\).

Apply Cauchy in \((m,\ell)\) with the true signed exterior weights outside the second, positive factor. For each compact dyad of \(m\), that factor may be enlarged to all \(m\) using a fixed nonnegative \(\psi(m/M)\ge1\) on the original \(m\) interval, \(\psi\in C_c^\infty((0,\infty))\). No arithmetic condition is deleted inside its signed wave. From \(\#531(1)\), all retained \(\ell\) are larger than the entire chosen \(Y\) dyad by a fixed power (see §4). If two \(Y\) labels share an admissible \(m,\ell\), each gives \(m U\equiv A\pmod\ell\), forcing \((m,\ell)=1\) and then \(U_1=U_2\) as integers. Thus the enlarged variance of this first term is *exactly* a sum of the local variances below with weight \(|\alpha_U|^2\), not a deletion of signed mixed \(Y\) terms. The local lemma remains true as the same-\(U\) diagonal even if its scales are used elsewhere with \(\ell<N\); uniqueness across \(U\)'s is asserted only for (1) on the full original type-56 table.

## 2. Local exact centers and the same-prime main

At fixed \(\ell,U\) set \(Z=M/\ell\). Run \(m\) in the unique class \(A\overline U\pmod\ell\), and put \(q=(A-mU)/\ell\), an integer of either sign. For any retained prime \(r\) of scale \(R\), set \(B_r(v)=1_{r\mid v}-1/r\). Since \(\ell\) is a unit at \(r\),
\[
 D_r(mU)
   =B_r(q)+\frac{B_r(m)}{r-1}.                                \tag{2}
\]
The two indicated residues of \(m\bmod r\), namely \(m=A\overline U\) at the hit and \(m=0\) at the unit-center hole, are distinct since \((A,r)=1\). In particular the **true** \(D_r\) has complete \(r\)-mean zero. For distinct \(r,s\), their local classes vary independently on the \(\ell\) progression, so \(\sum_{m\bmod \ell rs;\,\ell\mid A-mU}D_r(mU)\overline{D_s(mU)}=0\) exactly. This is the genuine \(h=0\) cancellation, including both unit-center holes. For \(r=s\), the mean of the actual square on the \(\ell\) progression is
\[
      \frac1r-\frac{1}{r(r-1)}=\frac{r-2}{r(r-1)}.               \tag{3}
\]
Because \(M/(\ell r)\) is power-large, Poisson in the \(r\) local classes gives the total same-prime contribution, for any \(B>0\), as
\[
 Z\,\widehat\psi(0)
     \sum_{r\ {\rm actual}}|\beta_r|^2\frac{r-2}{r(r-1)}
     +O_B(Z A^{-B}).                                            \tag{4}
\]
Log-bounded coefficient norms are understood in (4). This main remains, is nonnegative, and is generally of order \(Z/L\) for bounded coefficients on a full single prime dyad. With one factor \(\log r\) in \(\beta_r\) its upper size is \(O(ZL)\), not \(O(Z/L)\). Several dyads have the literal sum in (4).

For estimating the distinct-prime sum, retain the \(B_r(q)\) term first. In the exact expansion of \(B_r(q)B_s(q)\) at \(r\ne s\) the zero Poisson coefficients are
\[
 \frac{M}{\ell r s}
 -\frac1s\frac{M}{\ell r}
 -\frac1r\frac{M}{\ell s}
 +\frac1{rs}\frac{M}{\ell}=0.
\]
Only the first arm has a non-negligible nonzero mode; in each other arm the period is at most \(\ell\max(r,s)\ll M A^{-c}\) for fixed \(c>0\). Those tails are \(O_B(ZA^{-B})\) even after summing over the actual primes. The remaining nonzero mode on the hit–hit has exact prefactor and phase
\[
 \frac{Z}{rs}\,
  \widehat\psi\!\left(\frac{hZ}{rs}\right)\,
  e\!\left(\frac{Ah}{U\ell rs}\right)\,
  e_U(-Ah\overline{\ell}\,\overline r\,\overline s),
        \qquad h\ne0.                                         \tag{5}
\]
Indeed the unique complete hit is \(m=A\overline U\bmod\ell rs\); apply ordinary AP Poisson and the signed reciprocity
\(e_{\ell rs}(Ah\overline U)=e(Ah/(U\ell rs))e_U(-Ah\overline{\ell rs})\).
This derivation fixes the same complete class in both copies and makes no approximation to the \(m\) progression.

## 3. Uniform signed distinct-prime estimate

Allow \(r\asymp R_1,\ s\asymp R_2\) in two actual prime dyads, with \(R_i>U\) by a fixed power. Set \(\mathcal H=\ell R_1R_2/M=R_1R_2/Z\). For \(h\) in a smooth dyad, the real weight in (5) apart from \(Z/(R_1R_2)\) admits a Fourier separation in \((r/R_1,s/R_2)\). More precisely insert a fixed compact cutoff on both dyads, extend it periodically to a bigger fixed square, and integrate by parts twice in each variable. For any \(B>0\), its separated coefficient \(\ell^1\) norm is
\[
 \ll_{B,\psi}\bigl(1+A/(UM)\bigr)^{4}
                 (1+|h|/\mathcal H)^{-B}.
\]
Differentiating the chirp in (5) produces at most four factors of
\((A/(UM)) |h|/\mathcal H\); polynomial factors in \(|h|/\mathcal H\) are absorbed by higher Schwartz decay of \(\widehat\psi\). This verifies the required separation on the *actual* physical \(m\) scale. The original pre-square modes stay in the separate \(r\) or \(s\) weights, as do \(\beta_r,\overline{\beta_s}\), the original prime intervals and the original exclusions \(r\mid A\) or \(s\mid A\) (these excluded primes are simply absent). Choose any fixed small \(\epsilon>0\) such that \(\mathcal H A^\epsilon<U\); the modes outside that cap are arbitrarily power-small by the same envelope. Thus every retained \(h\ne0\) is a unit at \(U\).

For such \(h\), put \(\xi=-Ah\bar\ell\bmod U\). For each separated mode, pool the actual weighted prime samples by \(x=\bar r\bmod U\), \(y=\bar s\bmod U\), not by independently randomized slots. If \(\Gamma_i=\sup|\beta|\) on the corresponding dyad, the two resulting vectors have squared norms
\(\ll \Gamma_i^2(1+R_i/U) R_i\) by the maximum number of integers in a residue class (and inversion is a permutation). On counting measure the exact matrix \(e_U(\xi xy)\) on complete field residues has operator norm \(\sqrt U\), including the possible zero rows in the extension. Hence the true \(r,s\) inverse bilinear sum is
\[
 \ll \Gamma_1\Gamma_2 R_1R_2/\sqrt U.
\]
When the dyads overlap, the artificial inclusion of \(r=s\) in this matrix bound is followed by removal of those explicit diagonal terms with cost \(O(\Gamma_1\Gamma_2\min(R_1,R_2))\) per mode. Nothing about their actual period \(\ell r\) was inferred from (5), which was derived only for distinct primes. Summing \(h\) and restoring (5) proves the distinct-prime \(B_r(q)\)-pair bound
\[
 \ll_* \Gamma_1\Gamma_2 Z\mathcal H
       \left(U^{-1/2}+\frac{1}{\max(R_1,R_2)}\right)
            +O_B(ZA^{-B}).                                      \tag{6}
\]

For completeness the \(B_r(m)/(r-1)\) corrections in (2) cost only
\(O_*(Z/R_{\min})\) in the variance for log-bounded weights. On the original positive compact support of \(\psi\), \(m>0\); after the legitimate enlargement to arbitrary integers in that smooth interval there are \(O_*(1)\) prime divisors of \(m\). Thus the weighted sum of the corrections is \(O_*(R_{\min}^{-1})\) pointwise, including the explicit companion \(\sum_r 1/[r(r-1)]\). Its positive squared norm on the actual \(\ell\) progression is \(O_*(Z/R_{\min}^2)\). The \(B_r(q)\) sum has squared norm \(O_*(Z)\) by its exact same-prime mean and (6). Cauchy in this identical positive \(\psi\) measure gives the stated cross cost for the whole variance. Removing the exact correction on the same-prime diagonal changes only \(O_*(Z/R_{\min})\) as well (in fact its mean difference is \(1/[r^2(r-1)]\) per prime). Hence (6), plus this explicit lower-order correction, also bounds the distinct-prime sum for the **true** \(D_r\)'s. This agrees with its exact zero mode proved before the estimate.

## 4. Scales and what is left

Write \(y=\log_A N,\ d=\log_A D,\ \pi=\log_A(DV),\ \eta=\log_A(P_0j)\) at the original representatives. We use
\[
 y\in[.25995,.26005],\quad
 d\in[.199815,.20006],\quad
 \pi\in[.49995,.5],\quad
 \eta\in[.06245,.0625].
\]
Every conclusion tolerates the original \(o(1)\) scale changes. For fixed common \(\ell\) and one or two \(V\) dyads inside the actual compact right window,
\[
\begin{array}{l|r}
 \log_A(P/N)\ {\rm min} & .002215\\
 \log_A(R/U)\ {\rm min} & .039840\\
 \log_A(PR/M)\ {\rm max} & -.177450\\
 \log_A\mathcal H\ {\rm max} & .122735\\
 \log_A(\mathcal H/\sqrt U)\ {\rm max} & -.007290 .
\end{array}
\]
Here \(P=D(P_0j)\), \(R=V\), \(M=A^{1-y+o(1)}\); after the original product-scale partition both \(R_i\) have the same exponent representative up to the allowed \(o(1)\) fluctuations. For the other term in (6), \(\mathcal H/\max(R_1,R_2)\) has the same exponent as \(PR/M\) on these scales. Thus a conservative \(O(Z A^{-.007000})\) distinct-prime saving holds after any fixed logarithmic coefficient losses and independently of the genuine prime weights on the selected dyads. The true same-prime contribution (4) is not inferred small from this.

The original **linear** upper bound obtained by this particular Cauchy still contains the square root of (4), multiplied by the true exterior norm of the \(XZT\) coefficients and the outer \(\ell,Y\) masses. In particular this off-diagonal lemma does not by itself get an \(A^{-c}\) saving in that linear estimate, nor an \(o(A)\) after arbitrary original physical-shell or mode summation. The exact second term of (1), with its genuine \(V\)-unit factor and lower modulus \(\ell\), is a different signed input.

[\(\#531(1)\)]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/531-only-one-right-pair-in-the-first-box.md
[\(\#306\), §4]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371/collab/codex/306-three-right-groups-in-the-high-range.md

[Finite checker](check-first-box-original-conditioned-same-y-distinct-v.py): 310,559 exact unit identities, 1,093 CRT means, 20,850 signed reciprocity rows, 310,559 conditional center factorizations, seven inverse-column finite poolings and 16 exact corners. It does not test the analytic smooth Poisson tails.
