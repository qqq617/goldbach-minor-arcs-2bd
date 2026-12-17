# Native first-box J: remove the true large lift-prime digit axis before Cauchy

**Scope.** This is an independent first-variance choice \(R=1\) in [peer J §§1–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049), on the actual [#531 first-box \(56\) residual](../codex/531-only-one-right-pair-in-the-first-box.md), \(U=Y,\ l=D_{\mathrm{right}}\). The first right representation is the entire \(v\asymp S\), with no first mark p; the second genuinely has \(b r\), \(b\asymp B=e\) and \(r\) the long right prime. Its real modes, signed short digits and original divisor/prime weights are retained. This is a **linear deletion before the exterior Cauchy and b-lift**, not a bound inferred for a signed submask of the completed Gram. It neither combines with the \(R=P_0\) ridge nor estimates the remaining unit-at-\(P_0\) piece.

## 1. Actual digit mask and phase

Fix the log-size common-divisor profile \(\delta\) and one original common real mode, as in J. Denote the true distinct left primes by \(u,d_0\asymp N\), the long right prime by \(r\asymp V_b=S/B\), and the left sample by
\[
 u-d_0=\ell\delta g,\qquad
 c=ur\asymp C_0=NV_b,\qquad
 x_0=A g\overline{d_0}\pmod c,\qquad
 C=NS=C_0 B .
\]
All original labels and caps are in place. In particular \(r>u,d_0,g\), \((g,ud_0)=1\), \((A,c b)=1\), and \(b,\delta\) are smaller than \(u,r\); the reduced \(b\) retains its actual large prime \(P_0\), since the log-size profile cannot remove it. The raw coefficient table \(z_{v,a}\) is common over the left positions after the Fourier separation in J. It may retain the actual divisibility-compatible first representation, logarithmic factors, and original signed \(0<|a|\ll_* H\) cap. Divisor-bounded or Fourier-mode losses are denoted by \(\ll_*\), as usual permitting an arbitrarily small fixed \(A\)-power.

In the original linear expression \(\mathcal R\) of J, restrict \(d=(a,b)\asymp D\). Split by **actual** \(d\mid b\) and \(\rho=(g,b')\) with \(b'=b/d\). Put \(a=d h,\ g=\rho g_1,\ c'=c b'/\rho\). With \(x'=A g_1\overline{d_0}\bmod c'\) the exact phase and all unit conditions become
\[
 e_{cb}(Aga\overline{d_0v})=e_{c'}(h x'\bar v),\qquad
 (v,c b)=1\ \Longleftrightarrow\ (v,c')=1,\ (v,d\rho)=1 .
\]
Here \((h,b')=1\), \(0<|h|\ll_* H/d\), and \(x'\) is a unit modulo \(c'\). There is no requirement that \(\rho\) be coprime to \(b'/\rho\), or that \(d\) be coprime to \(b'\). The extra right gates are included in the common table for fixed \((b,d,\rho,\delta)\); nonzero signed digit support is not relaxed across zero. In particular the moment input need not treat an arbitrary function of the left \(c'\) as a right coefficient.

For these fixed parameters, \(c\) is recovered from \(c'\), and the distinct shelves \(u\asymp N,r\asymp V_b\) recover the ordered primes. Reduce \(x'\) modulo c and multiply by the unit \(\rho\) to recover \(x_0\). If two allowed samples have the same \(x_0\), then \(c\mid g d_0'-g'd_0\). The latter has magnitude \(O(NF)\ll c\), \(F=N/P_\ell\), while both fractions \(g/d_0,g'/d_0'\) are reduced. This recovers \(g,d_0\) and then \(\ell=(u-d_0)/(\delta g)\). Thus the actual \(c',x'\) sample has only the original harmless divisor/mode multiplicity, and at most \(\ll_* C_0N\) points: there are \(\ll_* C_0\) true \((u,r)\), and at most \(O(FP_\ell)=O(N)\) choices \((g,\ell)\) at fixed \((u,r)\). No primality assertion on the new modulus \(c'\) is necessary.

## 2. Fourth moment in the true reduced modulus

Apply Hölder with exponent four for each fixed \((b,d,\rho,\delta)\) and then [#573 (1), \(m=2\)](../codex/573-even-moments-for-integer-denominators.md) to the common inverse column \(\sum_{v,h}z_{v,d h}e_{c'}(h x'\bar v)\) at unit \(x'\). Its right lengths are \(S,H/d\); its modulus bound is \(O_*(C_0 b'/\rho)\), not \(C_0\) when \(b'\) grows. The hypotheses allow composite periods, arbitrary bounded joint digit coefficients, both signs, and nonprimitive \((v,h)\) (handled by #573 itself). We are bounding a modulus-four norm with nonnegative summands on an injective sample; only now enlarge the moduli and unit inputs to the full range. The bound in this box is
\[
 \ll_* (C_0N)^{3/4}
      \left((C_0 b'/\rho)^2+S^3H/d\right)^{1/4}
      (S H/d)^{1/2}.
\]
At a \(D\)-shell there are \(\ll_* B\) possible \((b,d,\rho)\): the d- and \(\rho\)-choices are divisors of \(b\), regardless of how many g occur. Discarding the favorable \(\rho^{-2}\) in the first capacity and summing by triangle, then dividing by the original \(C^2=N^2S^2\), gives
\[
 \boxed{\displaystyle
 \left|\frac{\mathcal R_{(a,b)\asymp D}}{C^2}\right|^4
 \ll_* \frac{B H^2}{S D^4}+\frac{B H^3}{N^2 D^3}.}
\]
Indeed the fourth-power factors before division by \(C^8\) are \(B^4(C_0N)^3(SH/D)^2\) times \((C_0B/D)^2+S^3H/D\). Signed divisor or label masks can be kept here whenever they belong to the original separated common table or outer count; this does not license adding left-dependent restrictions to the inner right table.

## 3. Exact units retained in the new positive comparison

Use the same closed outer frame as the [native J double-centered checker](check_first_box_native_j_double_centered.py), with
\[
\begin{array}{c|c}
(\log_A N,\log_A V_b)&[.25995,.26005]\times[.29989,.300185]\\
(\log_A P_\ell,\lambda=\log_A B)&[.199815,.20006]\times[.06245,.0625]\\
\epsilon_j,\ q&[0,.00262]\times[.5624,.5625].
\end{array}
\]
Here \(b=j P_0\) up to the original harmless small-factor profile, \(\log_A P_0\ge\lambda-\epsilon_j\), \(\sigma=\log_A S=\log_A V_b+\lambda\) and \(h_*=\log_A H=\log_A N+\sigma+q-1\), to the same log precision. The table records maxima of the **fourth-power** relative exponents:
\[
\begin{array}{c|rr}
\text{original linear mask}&BH^2/(S D^4)&BH^3/(N^2 D^3)\\ \hline
 b\mid a\ (d=b)&-.179615&-.089395\\
 P_0\mid a\ (d\ge P_0)&-.169135&-.081535
\end{array}
\]
The second row includes the first, not an extra subtraction. Sum dyadic d with the original small-factor and real profile sums. The \(P_0\mid a\) removal saves \(A^{-.02038375+o(1)}\) in the linear normalization, before choosing the arbitrarily small losses. In particular neither sign of \(a\) is discarded except by this actual divisibility.

Restart J's exterior Cauchy and complete lifts only on \(P_0\nmid a\). In the complete b-lift the additive class is \(\gamma=a\bar v\bmod b\) with \((v,b)=1\), so \(\gamma\) is a **unit at the actual \(P_0\)**. This need not make \(\gamma\) a unit modulo the entire \(b\), because the remaining small part can share a divisor with \(a\). The complete class-zero component is absent in this new comparison. The signed/balanced true unit-at-\(P_0\) remainder is unresolved.

[Exact local and frame check](check_first_box_native_j_pre_cauchy_digit.py): 212,354 reduced phase identities (including noncoprime splits), 13,172 finite injection records, 49,024 class/prime gates and 64 exact rational frame corners. This does not formalize #573 or any analytic moment estimate.
