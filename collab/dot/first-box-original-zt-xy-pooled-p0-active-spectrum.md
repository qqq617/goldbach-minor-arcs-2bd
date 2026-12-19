# Pooled raw \(P_0\): exact active q spectrum and two genuine pair scopes

**Scope.** Use the independent exact [pooled raw \(P_0\) comparison] with \(c=DV,\ q=jP_0t,\ U=ZT,\ m=XY\), its original true profiles and gates. This note describes the separately defined **active \(P_0\) array**, not the whole original hit: the harmonic term below is not estimated or transferred from any other comparison. We pay the actual resonant row in its exact spectrum, and separately the literal same-prime-pair part of its raw Gram. Distinct active prime signed covariance remains open.

## 1. Active and harmonic q arrays, and actual q energy

For \(p=P_0>j\), write the exact
\[
  \mathbf1_{pj\mid q}=\mathbf1_{j\mid q}/p+
                      (\mathbf1_{p\mid q}-1/p)\mathbf1_{j\mid q}.
\]
Thus with the original \(W_0,\beta_p,g_p\) of the pooled source, the active q weight is
\[
     w_{\mathrm{act}}(q)=W_0(q/Q)\sum_p\beta_p
       (\mathbf1_{p\mid q}-1/p)\sum_{j\mid q}\mu(j)g_p(j).         \tag{1}
\]
The first term of the preceding identity is its separate harmonic companion.

There is an exact local simplification for its **unrestricted q \(\ell^2\) comparison**, before any arithmetic row conditions. For each \(j,j'\), \(p,p'\) are coprime to \([j,j']\). If \(p\ne p'\), the complete mean over \(q\bmod p p'[j,j']\) of the two centered factors with both divisibilities \(j,j'\mid q\) is zero by CRT. If \(p=p'\), its mean is \((1/p-1/p^2)/[j,j']\). The smooth common \(|W_0(q/Q)|^2\) gives exactly \(Q\int|W_0|^2\) times those means, up to \(O(1)\) for each of the finitely many AP terms for each given \(p,p',j,j'\); this follows by smooth summation on the individual actual residue class. The total endpoint error is \(A^{.130240+o(1)}\ll Q A^{-\epsilon}\), using \(p,p'\le A^{.062500+o(1)}\), \(j,j'\le A^{.002620+o(1)}\). The j covariance is the sharp Möbius quadratic form controlled by the same bounded-variation profile and mean-square theorem as in the pooled proof. Hence
\[
    \sum_{q\asymp Q}|w_{\mathrm{act}}(q)|^2
            \ll Q\sum_{p\ \mathrm{actual}}p^{-1}+Q A^{-\epsilon}.
\]
On a single fixed multiplicative prime dyad this is \(O(Q/L)\); on the full fixed positive exponent band it is \(O(Q)\). Actual q units can only decrease the **whole** squared norm; no cancellation between distinct primes is claimed after adding the q-unit row gate or opening the physical pair covariance. In particular this q mean is not a bound for a distinct-prime physical Gram term. If using the independent two-projector fixed-box *active* estimate on one such prime dyad, the exact q norm formula contributes one additional \(L^{-1/2}\) on its linear bound, with no sum of those dyads claimed.

## 2. Exact large-prime active spectrum and resonant rows

Since \(c_p(q)=p\mathbf1_{p\mid q}-1\) and \(p>j\), the exact Ramanujan expansion of (1) is
\[
   w_{\mathrm{act}}(q)=W_0(q/Q)\sum_{d=p d_0}G_d c_d(q),\qquad
   G_{p d_0}=\frac{\beta_p}{p}
                 \sum_{d_0\mid j}\frac{\mu(j)g_p(j)}{j}.         \tag{2}
\]
The p in this shape is the unique large prime of d. In particular \(d\le A^{.062500+o(1)}\) by the actual \(jp=e\) cap. Its true energy is
\[
     \sum_d\varphi(d)|G_d|^2
       \le \sum_p \frac{|\beta_p|^2\varphi(p)}{p^2}
                 \sum_{d_0}\varphi(d_0)
                      \left|\sum_{d_0\mid j}\mu(j)g_p(j)/j\right|^2
       \ll 1 .
\]
The inner bound is the DIT quadratic form with the same actual j modes. At fixed q scale \(Q\asymp A^{.500000\ldots .500050+o(1)}\), ordinary separation of reduced fractions yields the uniform q-energy bound \(O(Q\sum_d\varphi(d)|H_d|^2)\) for every coefficient restriction \(H_d\) in this spectrum: the offdiagonal absolute operator loss \(O((\max d)^4)\) is \(o(Q)\). Thus if an actual j power-dyad is selected, \(d_0\le J A^{-\epsilon}\) is negligible for arbitrary logarithmic accuracy by the restricted harmonic Mertens proof in the [short Möbius spectrum comparison, §2], uniformly in p. This is not a claim about small j.

As in that comparison, on true q units remove any \(p_A^2\mid d\) at a prime \(p_A\mid A\) (indeed (2) is already supported on squarefree d). Write \(d=a b\) with \(a=(d,\operatorname{rad}A)\), \((b,A)=1\), and group the exact constant \(c_a(q)=\mu(a)\). The weighted Cauchy in the \(A\)-part costs at most \(\sum_{a\mid\operatorname{rad}A}\varphi(a)^{-1}\ll\log(2L)\). Crucially the actual p is itself prime to A, and survives in **every** effective active denominator b; hence \(b\ge p\ge A^{.059800-o(1)}\). This is independent of whether the optional small-cofactor deletion is made.

Now use the literal wide-m resonant row comparison of the [width annex] on this exact active spectrum, independently of §3. At \(h=(m_1,c_1)\mid A\), the row \(b\mid m_1/h\) forces \((q,b)=1\) by \(Um_1+q c_1=A\) and \((q,A)=1\). Thus \(c_b(q)=\mu(b)\) there. At the first row the reduced positive \(m_1/h\) has density \(1/b\), and the q mean square uses only \(O(Q)\) for this individual resonant factor. In the reverse second-row count \(r\) is in its actual one class modulo \(h_2 b\), including the \(O(1)\) endpoint when its window is shorter than b. That argument applies on this pooled C-scale since \(N/C\ge A^{.089900-o(1)}\), \(N/Q\ge A^{.089850-o(1)}\), and the compact convolution projectors and q sample are the same. It requires power-small right angular width \(\Theta\), but allows every genuine m aperture \(B_1=1/\omega\ge1\) with the original physical lower aperture. The weighted b triangle therefore gives a norm at most \(A^{-.029900+o(1)}\sqrt{N^2M/C}\), also paying its cross with the unrestricted positive comparison with that relative power. The complete b-local mean vanishes on the other rows only in the *unweighted complete period*, with the \(A\)-gates handled by CRT. The real prime-product weighted AP remains unestimated.

## 3. Separate raw same true prime contribution

Start afresh at (1), **before** the spectral row restriction in §2. Open the actual positive Gram with the p-labeled contributions and keep only the literal pair \(p=p'\). At a fixed p the pointwise magnitude of its q weight is at most
\[
       A^{o(1)}\bigl(\mathbf1_{p\mid q}+1/p\bigr)
\]
times bounded common profiles, by the divisor envelope. Expand these two nonnegative caps in both copies, maintaining each actual \(p\mid q_i\) status or its actual harmonic factor \(1/p\). These caps are only for an upper bound on this specified pair, not a signed enlargement of the full distinct-p covariance.

For an active status \(p\mid q_1\), at the first row count q on its literal \(p\mathbb Z\) lattice; \(Q/p\) has fixed positive power. With the same recovered class for U and \(O(M/h_1)\) reduced m positions, this gives the actual first factor \(1/p\) relative to the unrestricted raw count. For an active second status \(p\mid q_2\), the original equation reduces to
\[
           U_2(m_2/h_2)\equiv A/h_2\pmod{p\,c_2/h_2}.
\]
If \(p\mid m_2/h_2\) this is impossible since \(p\nmid A\). Otherwise the multiplier is a unit at the **literal raised modulus**, even when \(p\mid c_2\) already; use no false independent CRT at that repeated prime. The true U parameter length is \(Nh_2/(p C)\ge A^{.027400-o(1)}\), so the endpoint costs only its actual interval factor \(1/p\). For an inactive status the already explicit factor \(1/p\) is retained and no new gate is needed. Thus each of the four caps has the same combined factor \(p^{-2}\) before the h sum. Reverse the two genuine row counts (same pair set with statuses reversed), use their geometric mean, and sum the h and true convolution tails as in the absolute Gram. Subpower losses suffice even at the wide left m-width endpoint. Finally
\[
    \bigl|\text{same true }p\text{ part of the expanded active squared Gram}\bigr|
       \ll (N^2M/C)\,A^{o(1)}\sum_{p\ \rm actual} p^{-2}
       \ll (N^2M/C)\,A^{-.059800+o(1)}.
\]
This exponent is a **squared-Gram** saving for the literal raw overlap; it is not a separate linear subspace or a bound for distinct p. Sections 2 and 3 are not added by signed monotonicity on a spectral intersection. Neither assigns any estimate to the original harmonic companion.

[pooled raw \(P_0\) comparison]: first-box-original-zt-xy-pooled-p0-fixed-box-log.md
[short Möbius spectrum comparison, §2]: first-box-original-zt-xy-q-spectrum-real-resonance.md
[width annex]: first-box-original-zt-xy-q-spectrum-wide-m-annex.md

[Finite pooling and active arithmetic checker](check-first-box-original-zt-xy-pooled-p0.py): 11,776 pooled divisibilities, 736 finite CRT means, 2,400 exact active spectra, and 484 raised-modulus rows including 20 shared \(c,p\) cases. It checks no analytic moment input.
