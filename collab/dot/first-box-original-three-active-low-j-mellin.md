# Original three-active raw table: low primitive conductor on a genuine power \(j\)-dyad

**Scope.** Independently on the unmasked original linear type-56 column after [the three-active reduction], for \(j\asymp J\) and a fixed \(\delta>0\), the complete primitive multiplicative groups of the \(j\)-hit with conductor \(d\le JA^{-\delta}\) have total \(O(A L^C e^{-c_\delta\sqrt L})\), \(L=\log(2A)\). The actual \(j\) profile must have bounded variation (or a fixed logarithmic bound for the relevant mode norms) at fixed remaining labels. In particular the original \(jp\) and right/physical cell interval restrictions have this property. The result does not use a \(q\)-additive spectral approximation or transfer to a reconstructed Fourier cut. Small \(j\)-dyads not reaching a fixed positive power and the remaining high primitive conductors are not estimated here.

Let \(n=XYZT\) retain all its genuine prime-product factors and unit and order conditions. On the actual \(j\)-range \((n,j)=1\), and \((A,j)=1\) is independently required; all the genuine left prime factors exceed \(j\) by fixed powers. Thus the exact multiplicative expansion of \(1_{j\mid A-n}\), with the original sign \(\mu(j)\) and actual profile \(g(j)\), groups by primitive conductors as
\[
 \sum_{\substack{j\asymp J\\(j,A)=1}}\mu(j)g(j)\,1_{n\equiv A\ (j)}
  =\sum_d S_d\sum_{\chi\bmod d}^{*}\bar\chi(A)\chi(n),\qquad
 S_d=\sum_{\substack{j\asymp J\\d\mid j,\ (j,A)=1}}
                     \frac{\mu(j)g(j)}{\varphi(j)} .
\]
Values induced on a \(j\)-th modulus agree exactly on the true \(n,A\)-units. At this identity one may fix all original left and right labels other than \(j\); bounded variation of \(g\) in that \(j\) interval is uniform. No independent profile across the later signed samples is needed in the upper bound. \(S_d=0\) unless \(d\) is squarefree and \((d,A)=1\). Then putting \(j=dv\) yields \(\mu(d)/\varphi(d)\) times the actual profile sum of \(\mu(v)1_{(v,Ad)=1}/\varphi(v)\) on \(v\asymp J/d\).

For completeness, the latter arithmetic function is \((\mu(n)/n)*h_{Ad}\), where \(h_{Ad}\) is multiplicative and
\[
 h_{Ad}(r^k)=
 \begin{cases}r^{-k},&r\mid Ad,\\
             -1/[r^k(r-1)],&r\nmid Ad
             \end{cases}\qquad (k\ge1).
\]
This follows by dividing the Euler factors for the restricted \(\mu/\varphi\) and \(\mu(n)/n\). Uniformly for \(Ad\le A^{O(1)}\), for \(\alpha=(\log(2A))^{-1/2}\) (decreased to \(1/4\) for bounded \(A\)) one has \(\sum_{z}|h_{Ad}(z)|z^\alpha\ll(\log(2L))^C\). For primes outside \(Ad\) the absolute local factors converge uniformly; for primes dividing it, split at \(L^2\), using \(r^\alpha\ll 1\) on the former primes and at most \(O(L/\log L)\) prime factors on the latter. These give a logarithmic Euler product in the former and \(O(1)\) total in the latter. Write \(Y_0=J/d\ge A^\delta\). At \(z\le\sqrt{Y_0}\), ordinary ζ zero-free-region Mertens for \(\sum\mu(n)/n\) on intervals with endpoints comparable to \(Y_0/z\), and partial summation in the true BV profile, give \(O(L^C e^{-c_\delta\sqrt L})\) after the \(|h_{Ad}(z)|\) sum. For \(z>\sqrt{Y_0}\), the Rankin bound just proved costs \((\sqrt{Y_0})^{-\alpha}\); the inner harmonic sum costs at most a fixed log power. Thus
\[
            |S_d|\ll \varphi(d)^{-1} L^C e^{-c_\delta\sqrt L}.
\]
This bound is uniform in the fixed original labels and the actual profile endpoints.

The \(\varphi(d)\) multiplicity of an individual group is not charged by replacing its characters by absolute values. Because \(n,A\) are units at \(d\), finite character orthogonality and divisor inversion give the **whole** primitive group
\[
 \sum_{\chi\bmod d}^{*}\bar\chi(A)\chi(n)
         =\sum_{b\mid d}\mu(d/b)\varphi(b)\,1_{b\mid A-n}.
\]
Consequently its variation weighted by \(1/\varphi(d)\), summed over all \(d\le JA^{-\delta}\), is at most
\[
 \sum_{b\mid A-n}\varphi(b)\sum_{\substack{b\mid d\\d\le J}}\frac1{\varphi(d)}
                   \ll \tau(A-n)L^C.
\]
Indeed \(\varphi(bd')\ge\varphi(b)\varphi(d')\), and the remaining harmonic sum up to \(J\) is logarithmic. Here \(A-n\) is truly positive and nonzero on the original left support. Finally take absolute values of the other three original factors only at this point:
\(|D_r(n)|\le 1_{r\mid A-n}+1/(r-1)\). At fixed \(n\) their actual prime sums over \(r=D,p,V\), including all true \(V\)-unit holes in the original expression, cost at most \((\tau(A-n)+L)^3\) times the log weights. The original bounded ordered prime-product multiplicities, or their fixed divisor envelopes, and the ordinary shifted divisor-moment bound sum this to \(A L^C\). This proves the stated bound including the original signs and product endpoints. Logarithmically many comparable power \(j\)-dyads can be summed at fixed \(\delta\). The remaining nonprincipal mass with \(d>JA^{-\delta}\) in a power \(j\)-dyad, and all true bounded-\(j\) rows, stay open.

[the three-active reduction]: first-box-original-three-active-v-principal-annex.md
