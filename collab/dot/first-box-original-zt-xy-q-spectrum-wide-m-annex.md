# Wide m-angular annex to the actual ZT q-spectrum comparison

**Scope.** Use the identical compact original \(ZT/XY\) integer-hit source, actual \(A\)-unit gates, true bounded-variation power j-dyad, and outer positive \((c,m)\) Gram of [the q-spectrum comparison]. Keep its power-small right angular width \(B_2=1/\Theta\ge A^{\epsilon_0}\) and the positive-power lower physical apertures \(C\Theta,M\omega\ge A^{\epsilon_0}\). In this independent rerun allow any \(B_1=1/\omega\ge1\), including m-angular windows of fixed width; a bounded split into real circle lifts is allowed. No independent estimate of the remaining weighted AP, full-width right theta, or synthetic high-U spectrum is asserted. The original narrow-\(\omega\) proof is unchanged.

**Absolute comparison at wide \(\omega\).** The two fixed-row U progression counts, first \(O(N/Q)\) and second \(O(N h_2/C)\), and the reciprocal same-pair-set Cauchy are those of [the q-spectrum comparison, §1]. At \(|r|\le R,\ |s|\le S_*\) with \(R\ge B_1\ge1,\ S_*\ge B_2\), now use the exact elementary estimate
\[
 \sum_{h\mid A}\sqrt{(1+R/h)(1+S_*/h)}
   \le \tau(A)+(\sqrt R+\sqrt{S_*})\sigma_{-1/2}(A)
                           +\sqrt{RS_*}\,\sigma_{-1}(A)
   \ll \sqrt{RS_*}\exp(O(\sqrt L/\log L)).
\]
Here \(\tau(A)/\sqrt{RS_*}\) is power-small because \(S_*\) is. Also
\(\sigma_{-1/2}(A)\le\prod_{p\mid A}(1-p^{-1/2})^{-1}\).
For \(p\le L=\log(2A)\), ordinary partial summation of the prime upper bound gives \(\sum_{p\le L}p^{-1/2}\ll\sqrt L/\log L\); for the larger primes dividing \(A\), use their number \(O(L/\log L)\) and \(p^{-1/2}\le L^{-1/2}\). Thus the unrestricted bound (2) in that note remains valid at wide m widths with loss \(\exp(O(\sqrt L/\log L))\) times fixed log powers, instead of only fixed log powers. The same smooth Schwartz covariance tails cost a constant. In particular the low \(d\le J A^{-\epsilon}\) packet remains negligible at any logarithmic precision: the actual restricted harmonic Mertens bound (5) in that note has \(\exp(-c_\epsilon\sqrt L)\), stronger than this loss. The \(A\)-part tail in its autonomous grouped comparison remains power-small as before.

**Exact q-unit improvement on the genuine resonant row.** Use the literal raw \(d\)-family, or independently its \(A\)-reduced grouped replacement (there write \(d=b\) and use the grouped coefficients). On the *actual* row with \(h=(m,c)\mid A\), \(d\mid m/h\), one has \(d\mid m\). If a prime \(p\mid d\) also divided \(q\), then \(A=Um+q c\) would give \(p\mid A\), contradicting the retained \((q,A)=1\). Thus \((q,d)=1\) on that row, and \(c_d(q)=\mu(d)\) exactly, whether or not \(d\) originally shares factors with \(A\). The first-row q square mass on this row family is consequently \(O(Q)\), **not** \(O(Q\varphi(d))\). This is an actual row restriction on the exact original q spectrum. It is not a mean identity for the prime-weighted \(\ell\) progression.

At fixed \(q,h_1\), eligible \(m_1/h_1\) multiples of \(d\) still number \(O(M/(h_1d))\), with no nonzero endpoint when the interval cannot contain a positive multiple. Reversing the same Cauchy pair set, the second r shift lies in one class modulo \(d h_2\), while s lies in its actual class modulo \(h_2\). Even when \(R/d<1\), use the literal count \(O((1+R/(d h_2))(1+S_*/h_2))\), and the identical estimate after reversing. The h-sum inequality above with \(R/d\) in place of \(R\), but enclosing its endpoint by \(1+R/d\), gives
\[
 \sum_{h\mid A}\sqrt{(1+R/(dh))(1+S_*/h)}
         \ll \sqrt{(1+R/d)(1+S_*)}\exp(O(\sqrt L/\log L)).
\]
The \(\tau(A)\) term remains power-negligible since \(S_*\) is. Dividing by \(B_1B_2\) from the covariance and summing the genuine dyadic convolution tails yields, for one true resonant component,
\[
  \|S_{d,\mathrm{res}}\|_{\rm phys}^2
     \ll T_0 A^{o(1)}\,\frac{|S_d|^2}{d}
                            \left(\frac1{B_1}+\frac1d\right),
           \qquad T_0=N^2M/C .
\]
There is no claim of a second \(1/d\) when the r window is shorter than \(d\); the q-unit identity supplies the improvement that allows this endpoint. All masks on second U and q are either retained in the true pair or dropped only in the indicated positive count.

Finally take the \(\ell^2\) triangle over the actual \(d\ge D_0\) resonance components, and Cauchy with the actual \(\sum_d\varphi(d)|S_d|^2\ll L^{O(1)}\) (or the grouped energy). Since \(\varphi(d)^{-1}\ll(\log\log(3d))/d\),
\[
   \left\|\sum_{d\ge D_0} S_{d,\mathrm{res}}\right\|_{\rm phys}
     \ll \sqrt{T_0}\,A^{o(1)}
                        \left(D_0^{-1}B_1^{-1}+D_0^{-2}\right)^{1/2}.
\]
The cross with the full actual Gram is bounded by this norm times the unrestricted norm just proved, on the same positive measure. At \(D_0=A^{.001000}\) this is at least \(A^{-.000500+o(1)}\) relative cross saving for **every** \(B_1\ge1\), and improves to \(A^{-.001000+o(1)}\) when \(B_1\ge D_0\). The raw and \(A\)-grouped variants are alternative stand-alone runs; do not add their savings on intersections. Only their actual resonant row and other already justified q packets are removed. The true prime-product weighted nonconstant AP covariance is unchanged.

[the q-spectrum comparison]: first-box-original-zt-xy-q-spectrum-real-resonance.md
