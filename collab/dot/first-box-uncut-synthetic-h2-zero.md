# A strict synthetic \(h_2=0\) comparator on the uncut clean determinant line

**Scope.** This is an independent estimate for the comparator defined in (1) below. It uses a fixed even holomorphic weight \(\ell\ge4\) and genuine signed clean marks. Its algebraic origin is the potential \(h_2=0\) arm of a matched uncut Poisson calculation, on the original \(h=(C,t)=1\) line and its **artificial** determinant continuation \(K\equiv\sigma\eta\pmod t\). A general original row with \(h>1\) only gives the congruence modulo \(t/(C,t)\); no such row is being treated here. This note does not establish that the original opposite harmonics equal this comparator, does not remove any original mask, and does not transfer to arbitrary spectral or geometric dyad cuts. The previous retraction of the high-product bound remains in force.

## 1. Exact synthetic seed and its absolute order

Take four distinct right primes \(p,r,p',r'\asymp D\), all prime to \(A\). Put \(R=rr'\), \(q=pr,\ q'=p'r'\). The amplifier \(a\asymp P\) is fixed, \(t=ag\ll_* F\), hence prime to the four right primes, and \(\sigma=\pm1\). The positive original left variable has \(x\asymp X\) with \(X\ll_*FD^2\); this use of \(X\) is a dyad length, not a Bessel-arch ratio. The positive seed integer \(h_1\) is supported in \(h_1\ll_*H<D\), with the actual original right dyad \(q'h_1\asymp Y\) if desired. In particular a nonempty seed has \(h_1\ge1\); the two signed original digit sheets are represented after the appropriate simultaneous sign reflection. Let \(\Psi(x,h_1)\) be a compact smooth real mode of the original type, or a sum/integral of modes with a bounded/subpower integrated product of the coefficient bounds. At fixed mode the \(x,h_1\) factors separate, or can be separated by smooth Fourier modes in their true normalized boxes. All modes and the bounded original real phases may be complex. None may depend on the summation variables \(K,z\).

For \(K>0\), \((K,ptp')=1\), and \(z\in\mathbb Z\), set \(\eta=\sigma(K-tz)\), and require \((\eta,Ar r' K)=1\). With \(e_c(u)=e(u/c)\), define
\[
 {\cal E}=
 B\sum_{\substack{K>0\\(K,ptp')=1}}\frac1{R K}
 \sum_{\substack{z\in\mathbb Z\\(\eta,Ar r'K)=1}}
 \sum_{\substack{h_1>0\\(h_1,pr)=1}}
 e_{rK}\!\big(At h_1\,\overline{p\eta}\big)
 \int_{0}^{\infty}\Psi(x,h_1)\,
 J_{\ell-1}\!\left(\frac{4\pi\sqrt{Axh_1/(Rq)}}{K}\right)
 e\!\left(-\frac{\sigma xz}{R K}\right)dx .                    \tag{1}
\]
Here \((K,t)=1\) gives \((\eta,t)=1\) automatically. The restrictions \(p'\nmid K,\ r'\nmid\eta\) preserve the opposite genuine slope domain; in particular \(r'\nmid\eta\) is **not** silently omitted, and \((\eta,A)\) is literal. No cut is imposed on \(K,z\) or the \(z\)-progressions. If both signs of \(K\) are used with \(J_{\ell-1}(\cdot/K)/K\), the two halves agree by \(K,z,\eta\mapsto-K,-z,-\eta\); (1) denotes one half. Every phase uses a true unit whenever an inverse occurs.

At fixed \(A,t,p,r,p',r',\ell\) and original smooth mode, the series in (1) is absolutely convergent. For fixed \(K\) integration by parts gives rapid decay in \(z\), at aperture
\[
 1+\frac{R K}{X}\left(1+\frac{\sqrt{A X\,h_1/(Rq)}}{K}\right).
\]
For \(K\) above the fixed natural Bessel length, normalized \(x\)-derivatives of the Bessel cost only a constant times \(K^{-(\ell-1)}\) with fixed polynomial scale factors. The resulting summed \(z\)-weight is \(O(K)\) at large \(K\) for the fixed test. The remaining \(1/K\) and \(K^{-(\ell-1)}\) are summable for every stated weight. Young/Schwartz tails of original digit modes can instead be removed before the comparator at arbitrary power precision; no large-derivative grid depending on the residue is used. This argument is **not** a weight-two absolute interchange.

## 2. Whole \(z\)-Poisson with both true unit gates

Expand \((\eta,A)=1\) by \(d\mid A\), with coefficient \(\mu(d)\), and \(r'\nmid\eta\) by \(v\in\{1,r'\}\), with coefficient \(\mu(v)\). Since \(r'\nmid A\), \(u=dv\) is an exact coprime product. For each \(u\), the term is empty unless \((u,tK)=1\): if a prime divides \(u\) and \(t\), then \(\eta\equiv\sigma K\ne0\) there; if it divides \(u\) and \(K\), this contradicts the remaining \((\eta,K)=1\). Also \((u,rp)=1\). The actual \(u\mid\eta\) progression is \(z\equiv K\bar t\pmod u\), independent of \(\sigma\). Keep \(\eta\) a unit modulo \(rK\).

The full period of this progression and the phase is \(urK\). For each fixed residue \(z_0\bmod urK\), the \(x\)-integral and the complete \(z\)-progression Poisson are exactly
\[
 \sum_{z\equiv z_0\,(urK)}
  \int W(x)e\!\left(-\frac{\sigma xz}{R K}\right)dx
 =\frac{r'}u\sum_{j\in\mathbb Z}
       W(r'j/u)e_{urK}(-\sigma j z_0) .                       \tag{2}
\]
Indeed the continuous Dirac comb is on \(\sigma x\,urK/(RK)\in\mathbb Z\); reindex by \(\sigma\) and use the Jacobian \(RK/(urK)=r'/u\). The complete test is Schwartz in \(z\); (2) is equivalently ordinary Poisson on its Fourier transform. The \(x>0\) support makes \(j>0\), and no zero frequency has been deleted.

By CRT, the \(u\)-factor of \(e_{urK}(-\sigma j z_0)\) is \(e_u(-\sigma j\overline{rt})\), and its \(rK\)-factor, with \(z=(K-\sigma\eta)/t\) on that ring, is
\[
 e_r(-\sigma j\overline{ut})\,
 e_{rK}(j\overline{ut}\,\eta).
\]
The two extracted factors multiply to \(e_{ur}(-\sigma j\bar t)\). As \(z\bmod rK\) varies, \(\eta=ut\,b\) runs once over the units, with \(b\in U_{rK}\). Since \(d\mid A\) and \(u=dv\), the surviving finite sum is therefore exactly
\[
 e_{ur}(-\sigma j\bar t)\,
 S_{rK}\big(j,(A/d)h_1\overline{pv}\big),
 \qquad S_c(m,n)=\sum_{b\in U_c}e_c(mb+n\bar b).              \tag{3}
\]
There is no division by \(rK\) or \(urK\) in (3). The physical factor \(B/(RK)\) from (1) times the true Jacobian in (2) is \(B/(u rK)\). The Bessel becomes
\[
 J_{\ell-1}\!\left(
      \frac{4\pi\sqrt{(A/d)j h_1}}{\sqrt{p v}\,rK}\right).
\]
Thus the \(j\) dyad is \(J_x=u X/r'\) when nonempty, its actual coefficient contains \(e_{ur}(-\sigma j\bar t)\), and the \(h_1\) coefficient keeps its original right dyad. The complete Fourier mode is not transferred through either unit gate.

To realize the remaining modulus condition, keep \((K,pv)=1\) and expand \((K,dtp')=1\) with \(e\mid\operatorname{rad}(dtp')\) and \(e\mid K\), coefficient \(\mu(e)\). Despite possible overlaps among \(e,d,t,p'\), this is a single squarefree divisor \(e\) of the product, not a product of independently counted choices. It is coprime to \(rpv\): \(t<D\), \(d\mid A\) is right-unit, and \(p'\) is distinct from \(r,p,r'\). The exact level for this row is \(L=r p v e\), squarefree. The cusp divisor \(pv\) is exact, and the off-diagonal opposite-cusp moduli are precisely \(re\mid rK,\ (rK,pv)=1\). Its geometric denominator is \(\sqrt{pv}\,rK\), so the scalar outside the full-level Petersson trace is \(B\sqrt{pv}/(dv)\), up to the common fixed transform constant. The opposing cusps at level \(L\) are inequivalent because \(pv>1\); consequently there is no full-level same-cusp diagonal to subtract. The trace at this **actual** raised level includes its full oldspace.

## 3. Positive bounds with genuine old raises and fixed index

Write \(A'=A/d\). The ordinary positive fixed-weight holomorphic sieve, in the primitive harmonic Petersson normalization at each \(L_0\mid L\), has bound \(O_*\big((1+Z/L_0)\sum_n|a_n|^2\big)\) on a length-\(Z\) dyad; use the same normalization and two-lift rank as in [holomorphic positive norms] and [old shift norms]. Any bounded-polynomial weight dependence is subpower in the ordinary softly truncated holomorphic height modes. In particular do not replace \(L_0\) by \(L\) within that sieve.

At a missing prime in \(L/L_0\), the two-lift inverse Gram coefficient is \(O(\sqrt{\ell_1\ell_2}/(\ell+1))\), with \(\ell_i\in\{1,\ell\}\), times bounded local inverse-Gram factors in the same harmonic norm. Atkin at a \(pv\)-prime permutes the actual lift supports. If the total first shift is \(u_1\mid L/L_0\), its coefficient is on \(u_1\mid j\) and the length really shortens to \(J_x/u_1\); the first \(\sqrt{u_1}\) is reimbursed. A right shift \(w\mid L/L_0\) splits as \(w=w_1w_2\), \(w_1=(w,A')\), with \(w_2\mid h_1\) exact. The index becomes
\[
 \frac{A'h_1}{w}=(A'/w_1)(h_1/w_2).
\]
The \(\sqrt{w_2}\) is repaid by the actual shortening \(H/w_2\). Good inverse Hecke expansion at \(L_0\) rewrites each \(\lambda_f((A'/w_1)b)\) as a divisor sum of fixed \(\lambda_f((A'/w_1)/j_0)\) times \(\lambda_f(b/j_0)\) with \(j_0\mid b\) good. At bad primes of the squarefree primitive source the coefficient product is literally multiplicative in the local powers (Steinberg). Deligne thus bounds the fixed scalar at divisor cost; the \(j_0\)-terms really shorten the right counting length further. Neither a missing shift factor nor an unbounded fixed-index length is assigned to the compact arch.

Here is the volume audit without assuming the old source level is large. Put \(m=L/L_0=m_A m_*\), with \(m_A=(m,\operatorname{rad}(A'))\). Right primes \(r,p,v\) are prime to \(A'\), so \(m_A\mid e\). The two coefficient norms before the sieve volumes cost at most
\[
 \sqrt{J_x H}\,\frac{\sqrt{m_A}}{m_A m_*}.
\]
In the volumes use \(1+J_xm_A m_*/L\le m_A m_*(1+J_x/L)\) and
\(1+Hm_A m_*/L\le m_*(1+Hm_A/L)\), where \(Hm_A/L\le H/(rpv)\ll_*1\). Thus all missing-prime Haar factors are repaid, with no fake right shortening at a shared \(A'\)-prime. The expression is bounded by
\[
 O_*\!\left(
  \frac{B\sqrt{pv}}{dv}\sqrt{J_x H}
               \sqrt{1+\frac{J_x}{rpv}}\right)
 =O_*\!\left(
 B\sqrt{\frac{p X H}{d r'}}\sqrt{1+\frac{dX}{r'rp}}\right)
 \ll_* B\sqrt{XH}.                                           \tag{4}
\]
The last step uses \(p\asymp r'\), \(X\ll_* FD^2\), and \(F/D\ll_*1\): after squaring the relevant factor is \(1/d+X/(r'rp)\). This is uniform in \(d,v,e\), even when \(J_x\) is long. There are only divisor-level \(d,e,L_0\), lift and Hecke choices, and two \(v\)'s. True \(J_x\) below one contains no positive \(j\); true short \(Y\) makes the \(h_1\) column smaller or empty. Both cases were counted before using the coarse bounds. This proves (4) for (1) without any previous digit-seed estimate.

For the comparison to the native target, triangle over original right tuples and \(g\sim G\) with \(PG\ll_*F\). Relative to \(N^2D^4/P\), (4) gives
\[
 O_*\!\left(\frac{P B G}{N^2}\sqrt{F D^2 H}\right)
 \ll_* \frac{D^2}{\sqrt A},
 \qquad BF=N,\quad AFH\asymp_*N^2D^2 .
\]
The exact closed-frame maximum is \(-.099880\). The only result here is this strictly paid **synthetic** geometric seed. A finite matching calculation, the original \(C\)-unit tail, and the genuine doubly centered signs are separate.

[holomorphic positive norms]: first-box-switched-m-unit-near-product-holo.md
[old shift norms]: first-box-switched-m-unit-same-cusp-old.md
