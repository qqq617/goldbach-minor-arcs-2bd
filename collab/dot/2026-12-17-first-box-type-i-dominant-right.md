# Type I: even matching at a dominant right prime power

Status: in the same **true-unit** comparison (643c98cf, d6eed704), strengthen literal global-right matching on those surviving levels \(R_0\) whose **largest prime-power factor** \(Q\) has a coprime spectator \(B=R_0/Q\le A^{.050}\). Pay all spectral witnesses admitting an even pairing **modulo Q**, whether or not the matching persists modulo \(B\), and their exact intersection with u-even. Q is chosen at the level, independent of the four labels. On levels not satisfying the spectator inequality retain only the existing literal whole-\(R_0\) result. This does not remove generic u-odd, Q-odd covariance, or make a claim about choosing different large prime powers for different tuples.

### 1. Exact grouping and nonzero left aggregate

Use the fixed smooth modes, original unit right output, Selberg amplitude \(\kappa_D=S/\sqrt{uR_0}\), and \(bD\rho^2<A^{.0031}\) as in 643c98cf. Put \(U=uB\), with \((U,Q)=1\), and let \(X\bmod uR_0\) be the genuine Selberg unit argument: \(X_u=\bar b x_u,\ X_{R_0}=\bar b x\). The normalized CRT factorization uses \(K_U(m X\bar Q^2) K_Q(m X\bar U^2)\). For a canonical Q-even witness, group \(m\bmod Q\) in the unexpanded left spectator factor:
\[
 \mathcal B_Q(X_U)=\sum_{r\bmod Q}
       \left|\sum_{m\equiv r\;(Q)}a_m K_U(m X_U\bar Q^2)\right|^2 .
\]
Each paired Q factor is \(K_Q(r X_Q\bar U^2)^2\ll_*1\) on all \(r,X_Q\), by Weil at first argument 1. The entire exact Q-witness, whether conjugate or same-sign, is pointwise \(O_*(\kappa_D^4\mathcal B_Q(X_U)^2)\); the all-Q-equal overlap is bounded the same way. To pay the **aggregate nonzero \(\ell\) frequencies**, subtract the \(j=0\) complete unit-u term with \(P/u\) weighting from the actual short smooth \(\ell\)-weighted sum. Bound both separately by the indicated positive square. No absolute bound on each nonzero \(\ell\) mode is inferred here. The outer level condition is fixed before these expansions.

Restore the full smooth \(\nu_0\) for the positive \(\mathcal B_Q^2\) estimate. At omitted \(u\)-multiples or \(\nu_0=0\), the \(K_U\) factor splits into \(K_u(0)\) and a bounded normalized spectator Kl; in the \(\ell^2(r)\) norm after multiplication by \(\kappa_D\) the difference is still
\[
     O_*\!\left(\frac{SH(1+b/(\rho D))}{uD\sqrt{R_0}}\right).
\]
This follows already from \(\ell^1\) summation of the omitted labels, and is a fixed small power below \(\sqrt{VH}\), uniformly in the actual unit spectator coordinate. Rapid \(\nu_0\) tails are harmless. This is a positive comparison, not a cut in the expanded sectors.

### 2. Opening only the spectator side, and exact nonunit lifts

Apply Parseval over \(r\bmod Q\). For dual \(\gamma\bmod Q\), open the one Kl factor at \(U=uB\), with root \(a\bmod U\) a unit. Fourier inversion on the actual smooth \(\nu_0\) imposes
\[
   t\equiv \gamma uB h_0\pmod Q,\qquad
   t\equiv X_U\bar Q h_0\bar a\pmod U ,
\]
with \(t\asymp S\). The normalization \(\kappa_D(uR_0/S)/\sqrt U=\sqrt Q\) cancels Parseval's \(1/Q\) after squaring. The remaining factor is a genuine sum of \(e_U(a)\) over the roots of the second congruence, not an assumed inverse of a nonunit.

Write \(w=(h_0,B)\) (h₀ is a u-unit), \(B_1=B/w,\ U_1=uB_1\). Necessarily \((t,U)=w\), so \(h_0=w h_1,\ t=w t_1\) and \((h_1t_1,U_1)=1\). The second congruence determines the single residue \(a\equiv X_{U_1}\bar Q h_1\overline{t_1}\pmod{U_1}\). If a prime \(p\) divides both \(w,U_1\), the unit \(p\)-power lifts run through a complete additive group of length \(p^{v_p(w)}\), whose primitive additive sum is zero. Otherwise the remaining \(w\) variable is CRT-independent and its full unit sum is \(\mu(w)\), with the induced \(U_1\) phase
\[
               e_{U_1}(X_{U_1}\overline{Qw}\,h_1\overline{t_1}).
\]
Thus only squarefree **unitary** divisors \(w\mid B\) survive, with exactly this factor \(\mu(w)\). The right congruence reduces to \(t_1\equiv\gamma uB h_1\pmod Q\); its coefficient is still \(uB\), not \(uB_1\). It was divided only by a genuine unit at Q.

Now separate \(d=(h_1,Q)\), \(Q_1=Q/d\), \(h_1=d h_2,\ t_1=d t_2\). The \(\gamma\) reduction modulo \(Q_1\) has exactly \(d\) lifts. With \(\gamma'\bmod Q_1\), put \(e=(\gamma',Q_1),Q_2=Q_1/e,\gamma'=e\gamma_1,t_2=e s_1\). The condition becomes \(s_1\equiv \gamma_1 uB h_2\bmod Q_2\), so \(s_1\) is a unit there. \((h_1t_1,U_1)=1\) now means \((h_2 s_1,U_1)=1\) since d,e are U₁ units. The root phase is exactly that of the direct left coordinate
\[
 X'=X_{U_1}\overline{w d e^2}\pmod{U_1}
\]
at modulus \(U_1 Q_2\), since multiplying \(X'\) by \(\overline{Q_2}\) gives \(X\overline{Qwe}\) locally. The physical short-right frequency is \(h_2/s_1\equiv (uB\gamma_1)^{-1}\bmod Q_2\), a bijection of true unit frequencies, including \(\gamma'=0\), \(e=Q_1,Q_2=1\) by the usual modulus-one convention. No other nonunit root map has been used.

The old normalized right unit density after first summing \(X_Q\) and lifting the \(B_1\)-coordinate is exactly \(\varphi(R)/(R\varphi(B_1))\le1/B_1\) per spectator unit. \(X'_u\) remains a fixed unit dilation of the genuine short-\(\ell\) inverse sample and \(X'_{B_1}\) is a bijective dilation of the complete spectator units. These coordinates are independent before either of the two positive bounds in §1.

### 3. Reduced right zero difference, with the genuine spectator cost

At fixed \(D,B,w,d,e\) the reduced physical \(F_0\) (4c805874 §3, with the large aperture correction of d6eed704 §3) now has parameters
\[
      S'=V/(bwde),\quad H'=H/(Dwd),\quad
      Q_2=R/(DBde),\quad \widetilde\rho=S'/Q_2=\rho D B_1/b .
\]
The positive splitting into the finite arithmetic profiles costs divisor level at each true R. Square each piece with the exact \(\gamma\) lift factor \(d^2\), and extend its physical right ratio to all residues only in the positive \(F_0\) sum. Its extra digit exclusions \((h_2,eQ_2)=1\), and the fixed \(B_1\) gates on digits and denominators, remain in the coefficients. The right divisor recovery in the nonzero \(\Delta\) count still recovers \(Q_2\) (hence original \(R\) at fixed profile). Both \(H'\) and \(H'\widetilde\rho\) are \(o(N)\) with power slack because \(B\le A^{.050}\); therefore the extra u-unit factors in 4c805874 still collapse exactly, and fixed \(B_1\) unit gates do not affect this step. The additive #578 is applied over actual left moduli \(uB_1\) with size \(N B_1\) and arbitrary unit directions. This is where a **real** spectator cost occurs. The positive right-square diagonal still uses \(NP\) left-u sample scale after \(1/B_1\) spectator normalization, in either actual \(\ell\) or complete \(P/u\)-weighted mean.

For nonzero differences, with \(\Omega=H'\widetilde\rho/(S')^2=H\rho b B d e^2/V^2\), the enlarged left capacity after spectator averaging is
\[
 N^2 B_1(1+\Omega)+\frac{V^2 H\rho}{b^3 w^3 d^3 e^2}.
\]
Here \(N^2B_1\Omega\) arises from the required large-aperture \(k=jQ_{\rm den}+k_0\) splitting when \(\Omega>1\), exactly as d6eed704; \(Q_{\rm den}\) is the primitive rational denominator of the reduced F₀ coefficient, not the dominant prime power. The short-pair multiplicity is \(1+H^2\rho B_1 e/(V D w d)\). The full ratio to \(NP(V/\rho)(VH)^2\) has diagonal \((b^2 D^3 B w^4 d^3e^3)^{-1}\), and off-diagonal
\[
 \frac{\rho}{NPV b^2D^2 w^4d^2 e^2}
  \left(N^2 B_1(1+\Omega)+\frac{V^2H\rho}{b^3w^3d^3e^2}\right)
  \left(1+\frac{H^2\rho B_1 e}{VDwd}\right).
\]
To sum these bounds fix \(D,B,w,d,e\) before the moving-modulus norm; a fixed \(Q_2\) recovers \(R\) exactly. Canonical q choice only suppresses this positive bound. Diagonal sum harmonic over B and summable over D,d,e. Let \(M=A^{.050}\). The four non-wrap terms cost at most the four ratios of d6eed704 times \(M^2,M^3,M,M^2\) respectively, via \(B_1\le B\) and elementary powers summed over \(B\le M\); w divisors are subpower. For the wrap first sum e using \(e\ll V/(\rho DBd)\), not \(V/(\rho Dd)\). The two additional ratios are bounded by \(M^2 NH\rho/(PV^2 b)\) and \(M^2 NH^3\rho/(PV^2 b)\) respectively. Every logarithmic harmonic/factorial weight is harmless under the exact margins below.

### 4. Exact overlap with u-even and scope

A fixed u-even witness gives two integer differences \(u\Delta_1,u\Delta_2\), with \(J_D=NbH/(\rho D^2)\), \(|\Delta_i|\ll_*J_D/u\). In the present Q chart \(J_D/(uQ)=bH B/(VD)\ll1\) with fixed power slack. Thus if the Q witness is the same pairing both differences vanish as integers. For a crossed witness \(\Delta_1=\pm\Delta_2\), and the remaining base labels match modulo Q. The record counts are \(O_*(J_D^2)\) and \(O_*(J_D^2 (J_D/u)/Q)\) (both base widths exceed Q by fixed power in the low-D chart). Multiply by the nonzero \(\ell\)-frequency twisted complete \(O(\sqrt u)\) u trace and absolute bounded local right factors on unit outputs. Relative right ratios are \(\sqrt u/(P b^2D^2)\) and \(B H\sqrt u/(P V bD^3)\). This is the actual combined intersection in the same positive Selberg cell; exact witness inclusion-exclusion is valid before cutting it. No estimate on any unrelated masked overlap is invoked.

At right target the original \(W_\rho\) factor is \(H/(\sqrt{VF}\rho^2)\), times each right ratio square root. Worst rational corners: diagonal \(-.011225\); ordinary offdiag \(-.09745,-.0697825,-.0358725,-.008205\); wraps \(-.171175,-.01839\); u/Q intersection \(-.069845,-.11857\). Thus one may **replace** global-R₀-even removal by Q-even on the canonical dominant-Q levels, since global equality implies Q equality. On other levels no strengthening is asserted. Both-unequal generic signed kernels remain. Finite checker `python -B collab/dot/check_first_box_type_i_dominant_right.py` verifies 2,128 vanishing and 25,528 surviving spectator root sums cyclotomically, 1,466 phase checks on 11,848 exact primitive gate records, and the enclosing corners.
