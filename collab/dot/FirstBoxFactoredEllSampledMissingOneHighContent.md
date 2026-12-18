# High true A-content in the missing-one leading smooth-Fricke trace

Use the \(a_0=1\) core of the smooth-Fricke sampled comparison, with its exact pooled \(\widetilde\beta_m\), and the genuine one-missing right-prime leading term of 295833ff, rederived at the level \(bm\) (no e-Möbius). In this exact leading term it suffices to keep
\[
                       a=(A,nk)\ge A^{.1684}
\]
to get a strict bound in **all** original \(J,T\) dyads, including high JT. This is an actual selector of the spectral trace's original indices before Hecke changes, not a cut on the original physical q, h or \(\nu\), and not a condition on later compressed output. It is only for the one-missing leading term. The full-new and lower-content leading terms are not estimated here. Independently, the same proof pays the **k-only selector** \((A,k)\ge A^{.1684}\): in that version set \(a=(A,k),\ a_n=1,\ a_k=a\), without making any additional selection on n. The joint version below really moves content from \(nk\) and uses its additional n progression; it does not use an inference from an arbitrary subfamily of a signed k-only estimate.

## 1. The restricted pooled square, including the actual Fricke correction

Keep the physical four right primes \(\mathbf r\), \(m=\prod r_i\) and \((A,bm)=1\). For the joint cut write \(a_n=(a,n)\), \(a_k=a/a_n\mid k\), so each contributes its actual division. For the separately stated k-only cut use the allocation in the introduction. All subsequent estimates use only the two chosen allocations and their genuine divisibilities. We shall only enlarge the true equality \((A,nk)=a\) to these divisibility conditions **in a norm bound**, not in a signed outer trace.

If \(w\mid A\) and \(w\mid k\), the original uncapped-by-w pooled coefficient \(\beta_m\) obeys
\[
 \sum_m\sum_{w\mid k}|\beta_m(k)|^2
       \ll_\varepsilon A^\varepsilon S^4 K^4
                  \min(1,K/S+K/w).
\]
For the bound 1 use 862998a8. To prove the other bound, first \(|\beta_m(k)|\ll K\): at a genuine right prime \(r_i\) the digit is \(qk\overline{m/r_i}\bmod r_i\), k is an r-unit, and the \(O(K)\) digit residues each allow \(O(1+Q/r_i)=O(1)\) actual q representatives. Each fixed q,k has at most one genuine signed digit tuple. To count all records for \(w\mid k\), use \(w\mid B_m\). After fixing three true primes and their signed digits, put \(L_3=r_1r_2r_3\), \(B_3=\sum_{i\le3}u_i L_3/r_i\). Then
\[
     B_m=r_4B_3+u_4 L_3,\qquad g_0=(w,B_3)\mid u_4 .
\]
Since \((L_3,w)=1\), the remaining \(r_4\) lies in one residue modulo \(w/g_0\) for each admissible \(u_4\). The count of genuine nonzero signed \(u_4\)'s is \(O(K/g_0)\) on a nonempty sector, not merely \(1+K/g_0\) applied outside that sector: if \(g_0>C K\) the sector is void, and if \(g_0\) is near this endpoint the same fixed arch constant absorbs the unit term. The r-range always has at most \(O(1+Sg_0/w)\) integer representatives, including the seam where this is bounded, the whole class for modulus 1, and arbitrary prime deletion. The final two slots thus cost \(O(K/g_0+KS/w)\). Recover the original q as a divisor of the actual nonzero \(B_m\); this uses neither primality of q nor a uniform pointwise q-density on smaller fibers. The number of records is \(O_\varepsilon(A^\varepsilon S^3K^4(1+S/w))\). Multiplying by the pointwise coefficient bound proves the claimed energy. This argument still allows the genuine unequal role signs and caps.

For \(a_0=1\), the exact Fricke correction on each sign is \(M_m\tau_m(k)\), with \(\|\tau_m\|_\infty\ll T_0^{-1}\), \(T_0=b K S^2\), and \(\tau_m\) supported on literal k-units away from zero at \(|k|\asymp T_0\). By the actual normalized shape, \(\sum_{w\mid k}|\tau_m(k)|^2\ll 1/(wT_0)\): if \(w>C T_0\) no nonzero k remains, and otherwise \(1+T_0/w\ll T_0/w\). Also \(|M_m|^2\ll T_0\sum_k|\beta_m(k)|^2\). Thus the correction's w-restricted square costs at most \(O_\varepsilon(A^\varepsilon S^4K^4/w)\), bounded by the displayed minimum. Consequently the same w-restricted square bound, with a harmless constant, holds for the **actual** \(\widetilde\beta_m\). This is not an assumption that the inserted smooth coefficient has the original q factorization.

## 2. Joint n and k content through the fixed-index transport

At a fixed absent prime r and \(m=r m'\), the primitive base level is \(\ell=B m'\), \(B\mid b\); put \(D_b=b/B\). As in 295833ff, the exact prime-old leading scalar, including the geometric prefactor, is \(-QP_*\sqrt{b m'}\,r/(r+1)^2\), and the other old slots have raw lift factors at most \(O_\varepsilon(A^\varepsilon)\sqrt{uv}/D_b\) with \(u,v\mid D_b,\ u\mid n,\ v\mid Ak\). Here both u and v are A-units, so \(v\mid k\), and \(a_n,a_k\) remain divisors of \(n/u,k/v\). All arch modes separating r,n,k and the true Bessel test can be chosen before these arithmetic cuts exactly as in 295833ff. We operate on the selected original \((n,k)\) coefficients, without requiring the arithmetic cut to be smooth.

The absent r is unramified at \(\ell\), is coprime to Ak and to all remaining old labels, and \(r\nmid n\). Use the actual identity \(\lambda_f(r)\rho_f(Ak/v)=\rho_f(rA k/v)\). The true Hecke product with \(n/u\) then takes divisors \(D\mid(n/u,A r k/v)\), \((D,\ell)=1\), and index \(A r (n/u)(k/v)/D^2\). For fixed \(a\mid A\), take
\[
    G_0=\gcd(D^2,A a),\qquad A'=A a/G_0,\qquad
    x=\frac{r(n/u)(k/v)}{a}\,\frac{G_0}{D^2}.
\]
The latter is an integer: \(a\mid(n/u)(k/v)\), and divisibility of the old joined index by \(D^2\) places \(D^2/G_0\) into that product after removing a. Thus the exact joined index is \(A' x\). Inverse Hecke multiplication separates a fixed \(A'/v_0\) and a variable \(x/v_0\), with the actual \(v_0\mid(A',x)\) and original level eligibility. Negative Fourier arguments are reflected with their original parity. Every r is a unit at all fixed A-supported labels and does not divide \(D\) (as \(n/u<r\)), so the compressed variable retains **r as an actual divisor**. The \(r\)-pooling hence precedes spectral absolute values, with the same divisor recovery as 295833ff, although the fixed index has changed.

For the n/r/k product coefficient bound fix \(a,a_n,u,v\) and the original Hecke labels, with \(D_A=(D,A a_n)\) and \(D_X=D/D_A\). The first is a divisor of the fixed polynomial-size \(A a_n\). Exact valuations show
\[
 D_X\mid n/(u a_n),\qquad D_X\mid k/v.
\]
For the first use \(D\mid n/u\) and \(a_n\mid n/u\), and for the second \(D_X\mid D/(D,A)\) and \(D\mid A r k/v\) with \(r\nmid D\). This does not assume \(D_X\) is prime to A. For each fixed output, r,n,k are recovered divisor-wise after multiplying back the fixed \(D^2/G_0\) and inverse labels. Therefore, before summing \(D_X\), the squared coefficient bound is
\[
 \ll_\varepsilon A^\varepsilon\frac{J}{u a_n D_X}
       \sum_{\substack{r,k\\D_X\mid k/v,\ a_k\mid k}}
                       |\widetilde\beta_{r m'}(k)|^2.
\]
The n-count uses the actual nonempty progression (else the term is zero), and all arithmetic equalities not needed in this norm estimate may now be dropped. Sum \(D_X\) by harmonic Cauchy, with the second weight on the true \(D_X\mid k/v\) progression, as in 06072385. All fixed A-supported divisor labels and lift labels cost only a subpower. The old factor \(\sqrt{uv}/D_b\) cancels the \(\sqrt u\) here and costs no extra power since \(\sqrt v/D_b\le1\).

The spectral variable aperture is at most \(J S T/a\) and the fixed index is at most \(A a\). At this actual base level \(\ell\gg S^3\), one has \((\ell,A)=1\) and hence also \((\ell,A a)=1\). On a nonempty original dyad \(a\ll J T\). Thus the [Pascadi Lemma G](https://arxiv.org/html/2404.04239#S3.SS4) fixed-index factor is bounded, with the **new fixed index after the joint content move**:
\[
 \frac{\sqrt{Aa}}{\ell}\ll_\varepsilon A^\varepsilon A^{z-\sigma+\beta/2}
                 \le A^{-.00714+\varepsilon},
 \qquad \beta=\log_A b .
\]
Also its exact exceptional aperture absorbs the full original small-Bessel argument cost, not a changed argument with the new fixed coefficient:
\[
  Z_0^{-2}\ll \frac{b S^4 N^2}{A J T},\qquad
  \frac{\ell^2}{A a}\gg\frac{S^6}{A a},\qquad
  \frac{S^2 J T}{b N^2 a}\gg A^{.01428}.
\]
Set \(X=\max(1,Z_0^{-2})\) in the squared fixed-index exceptional moment, exactly as in 295833ff, and use regular Lemma H in the variable index. The fixed-index coefficient level need not be prime. No exceptional test was swapped between two cap dyads.

## 3. Strict actual top-corner inequality

Cauchy over the \(O(S^3)\) surviving triple products, the w-restricted pooled square with \(w=a_k\), and the actual signed leading r factor give the following size relative to \(C^2(SK)^2\):
\[
 O_\varepsilon(A^\varepsilon)
 \frac{PS}{N^2\sqrt b}
 \sqrt{\frac{J}{a_n}}\left(1+\frac{JT}{a S^2}\right)^{1/2}
       \min(1,K/S+K/a_k)^{1/2}.
\]
This retains the actual \(\sqrt b\) geometric multiplier and does not replace the original sufficient normalization by a stronger \(b^{-2}\) target. The known inverse-Gram remainder is a separate step; this is a leading-term sector, not a revised uniform Gram estimate.

To check the exponent put \(h=\log_A K,\ \alpha_n=\log_A a_n,\ \alpha_k=\log_A a_k,\ \alpha=\alpha_n+\alpha_k\), and \(\alpha_* = .1684\). For \(\alpha\ge\alpha_*\) the content factors satisfy
\[
 -\tfrac12\alpha_n+\tfrac12\min(0,\max(h-\sigma,h-\alpha_k))
                 \le \tfrac12(h-\alpha_*).
\]
Indeed \(\alpha_k\le\sigma\) gives at most \((h-\alpha)/2\) (using \(a_n\) if \(a_k\le K\)); otherwise use \(h-\sigma<h-\alpha_*\). The variable sieve factor decreases with a. Taking the true top dyad \(J\ll F,\ T\ll bKS^2,\ h\le z+\sigma+q_*-1\), its worst possible positive-part argument at \(\alpha_*\) is \(f+\beta+h-\alpha_*\), which in the upper envelope is nonnegative at every corner (\(f+h=2z+2\sigma-1\ge.17968\)). Thus the final upper exponent simplifies to
\[
 q_*+\tfrac12 f-2z-\tfrac12\beta
       +\tfrac12(f+\beta+h-\alpha_*)+\tfrac12(h-\alpha_*)
 \ \le\ 2\sigma+q_*-1-\alpha_*\ \le\ -.00553 .
\]
Divisor and dyadic sums and all explicitly integrable real-mode envelopes retain arbitrary subpower losses, so the strict margin to \(-.0054\) is \(0.00013\). This shows only the designated high exact A-content in the original leading indices. In particular the entire lower-content wide part and the full four-retained newspace remain unsolved.

[Finite content, product-divisor and rational corner checker](check_first_box_ell_sampled_missing_one_high_content.py).
