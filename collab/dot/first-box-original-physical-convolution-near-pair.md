# Native right-high hit as an exact tensor-smoothed integer-hit density

**Scope.** A standalone positive comparison for the original XY reciprocal hit with an arbitrary compact physical right coefficient of the stated log ℓ² bound. A single exact integer Poisson gives the full joint near-pair kernel. The XY diagonal, both single-difference axes, large individual/common shift gcds, the literal zero carrier, and the full named small difference determinant are strictly paid. No stationary-phase cutoff, completion of an artificial primitive character, or transfer from a signed sector is used. The signed generic mixed near pairs remain open.

## 1. One integer Poisson before expanding the Gram

For the original large-T right-high chart, fix the already allowed real-separated modes, compact product windows, true q dyad, and actual right coefficient \(B(c)\) compactly supported at \(c\asymp C>0\). It can be the physically capped soft-right reconstructed coefficient on the actual \(c'=DVP_0\) scale. Its true Fourier series \(F_B(\theta)=\sum_c B(c)e(-c\theta)\) has \(\sum_c|B(c)|^2\ll_* C\). Angular real lifts and any \(\theta\) dyad in this note are chosen on this **physical** coefficient, not stated to be unchanged signed dyads of a previously unclosed Fourier table. In the named XY chart the genuine \(U=XY>1\) is a unit modulo \(A\). The original q relation is \(A=Um+qc\), \(q=jt>0\), with \((q,A)=1\), \(QM\) not normalized independently of \(MN\asymp_{\log}CQ\asymp_{\log}A\). Actual \(U\asymp N,m\asymp M,q\asymp Q\); \(a_U,b_m\) are genuine separated prime-product coefficients, and \(w_q\) denotes the genuine short j weights and smooth q mode at \(q\), with \(|w_q|\ll_*\tau(q)^{O(1)}\). The only inverse \(\bar U\bmod q\) is taken when \((U,q)=1\), which is forced by the original q-to-A unit gate. This inverse gate stays in the exact comparison.

Let \(W_\Theta\) be a smooth real angular dyad in the chosen lift and \(J_{\omega_0}(w)=J(w/\omega_0)\) be a smooth part of the **additive m test**, with one or both signs, \(\omega_0=Y/M\ll1\) by a fixed power. Write the original finite hit in the inverse-U direction:
\[
\int W_\Theta(\theta)F_B(\theta)
 \sum_{q,U}\frac{w_q a_U}{q}e(A\theta/q)
   \sum_{k\bmod q} e_q(-Ak\bar U)
                 \sum_m b_m J_{\omega_0}(w)e(mw)\,d\theta,
   \qquad w=(k-\theta U)/q\pmod1.                              \tag{1}
\]
The frequency w is taken in the real lift through the support of \(J_{\omega_0}\); this is an exact partition of the original m test. For any k mod q there is at most one integer lift with w in that support, so the k sum in (1) can be extended to **all integers** with the real w cutoff, even if \(U>q\). The factor \(e(mw)\) is periodic in w because m is an integer.

At fixed genuine \(q,U,m,\theta\) apply integer Poisson to this full k sum. With \(\widehat f(v)=\int f(x)e(-vx)\,dx\), the change \(k=\theta U+q w\) gives exactly
\[
 \sum_{k\in\mathbb Z} J_{\omega_0}((k-\theta U)/q)
                  e_q(k(m-A\bar U))
   =q\sum_{\substack{m_1\in\mathbb Z\\m_1\equiv A\bar U\bmod q}}
          \widehat J_{\omega_0}(m_1-m)
                    e\big(\theta U(m-m_1)/q\big).
\]
Equivalently, one may periodize \(J_{\omega_0}\), expand its absolutely convergent Fourier series on the circle, and use the exact finite orthogonality in the q digit; the retained Fourier index is \(m_1-m\), and the finite sum is exactly q. In (1), the outside factor \(e(\theta(A-Um)/q)\), including the \(-\theta Um/q\) extracted from \(e(mw)\), then gives \(e(\theta c_1)\), where
\(c_1=(A-Um_1)/q\) is the actual integer right address. The q multiplier from Poisson cancels exactly the original \(1/q\). Thus (1) is the exact pairing of \(B(c)b_m\) with the following kernel:
\[
 \mathcal S(c,m)=
 \sum_{\substack{U,q,m_1,c_1\in\mathbb Z\\
                 Um_1+qc_1=A\\ (U,q)=(q,A)=1}}
       w_q a_U\widehat W_\Theta(c-c_1)\widehat J_{\omega_0}(m_1-m).
                                                               \tag{2}
\]
Same q or same U ratios need no special inversion or stationary convention in (2). The arithmetic coefficients are precisely the original separated q and U weights. In particular \(m_1,c_1\) are recovered integer **addresses**, not left prime product coefficients assumed to survive a positive broadening.

By Cauchy in the genuine physical coefficients \(B(c)\) and \(b_m\), the required squared comparison has outer factor \(\ll_* CM\) and the positive Gram
\[
             \sum_{m,c} W(m/M)\,K(c/C)\,|\mathcal S(c,m)|^2,     \tag{3}
\]
where the smooth nonnegative \(K,W\) dominate the actual positive compact caps. Retain these positive caps; full Fourier Parseval gratuitously erases them. The needed strict comparison in (3) is relative to \(N^2M/C\).

## 2. Exact covariance and its leading signed kernel

Opening (3), write \(r=m_2-m_1,\ s=c_2-c_1\). The covariance for two genuine addresses factors **exactly** into
\[
\begin{split}
 K_C(c_1,c_2)&=\sum_c K(c/C)
       \widehat W_\Theta(c-c_1)\overline{\widehat W_\Theta(c-c_2)},\\
 L_M(m_1,m_2)&=\sum_m W(m/M)
       \widehat J_{\omega_0}(m_1-m)\overline{\widehat J_{\omega_0}(m_2-m)} .
\end{split}
\]
In particular the exact arch is now a tensor of two convolution kernels, with no determinant or auxiliary-level dependence hidden in their measures. Each has arbitrary-order decay at its true widths \(1/\Theta\) and \(1/\omega_0=M/Y\). With smooth true caps, any contribution where one address is not in a fixed enlarged positive physical dyad is arbitrarily power small; then finite near differences imply both addresses genuinely lie at the indicated scales. No artificial c=0 or arbitrary small m term is needed. One may truncate to
\[
         |r|\ll_* B_1,\quad |s|\ll_* B_2,\qquad
                     B_1=M/Y,\quad B_2=1/\Theta
\]
with the usual arbitrarily small fixed-power enlargement to absorb remote tails. These are bounds on differences between actual integer addresses. All cutoff expansions and tail removals can be made with arbitrary fixed power losses because both physical widths are positive powers in the named frame.

For additional clarity the leading signed covariance can be written uniformly as
\[
 K(c_2/C)W(m_2/M)
       \left(\int |W_\Theta(\theta)|^2e(-s\theta)\,d\theta\right)
       \left(\int |J_{\omega_0}(w)|^2e(rw)\,dw\right),            \tag{4}
\]
with an error against the same rapidly decaying envelopes of relative size
\(\ll (C\Theta)^{-1}+Y^{-1}\). This follows by replacing \(K(c/C)\) by \(K(c_2/C)\) and \(W(m/M)\) by \(W(m_2/M)\) inside the two convolutions; the first moments of the corresponding Fourier factors are finite and cost \(1/\Theta\) and \(1/\omega_0\). Unweighted periodic Parseval in each convolution proves the integrals in (4); the two real frequency supports fit their chosen lifts. Smooth Taylor to arbitrary order gives the remote physical-cap tails if needed. Both real signs occur without an assumed symmetry of the original weights. In the dyads below these relative errors beat the raw unsigned norm loss by a fixed power, so (4) can also be used as the actual remaining signed filter. This is not a claim that its signed Fourier factors have favorable signs on each near pair.

When summing upper bounds on selected terms after the comparison, the exact coefficient size is \(\ll_*\Theta\omega_0=\Theta Y/M\). Thus the raw count target is again
\[
                      A^2/(Y C\Theta).
\]
The change in comparison from the old real-Mellin version is both the norm target (now \(N^2M/C\)) and the coefficient prefactor (now \(\Theta Y/M\)); **their ratio is unchanged**. The finite inverse, two physical projectors and integer source are enough: no small-G comparison, removal of individual k axes, or incomplete q-residue averaging is required.

## 3. Named XY frame and ordered arithmetic counts

For the primary XY comparison use \(U=XY,m=ZT\) with \(N=A^{.410000+O(.000100)+o(1)}\), \(M=A/N\) up to logs, \(A^{.559780-o(1)}\le C\le A^{.562500+o(1)}\), and \(Q=A/C\) up to logs, \(Q\le A^{.440220+o(1)}\). The precise named real dyads are
\[
        .484900\le\log_A(C\Theta)\le.486500,\qquad
        .511000\le\log_A Y\le.512500.                           \tag{5}
\]
Write \(B_1=M/Y,\ B_2=1/\Theta\). The positive squared norm target is \(N^2M/C\) and the absolute envelope per retained ordered pair is \(O_*(\Theta Y/M)\), where \(*\) here and below allows fixed log powers and arbitrarily small fixed power losses. Thus compare the raw array counts to \(A^2/(YC\Theta)\ge A^{1.001000+o(1)}\). These literal cutoffs and all following ordered counts are for this XY frame, not inherited by the optional shape discussed afterwards.

For a repeated original row \((U,q,m_1,c_1)=(U',q',m_2,c_2)\), fix the actual \(U,m_1\), and recover q as a divisor of the nonzero integer \(A-U m_1\); it cannot be zero since \(U>1\) is prime to A. The compact dyads give at most \(A^{1+o(1)}\) such rows. The contribution is at most \(O_*(A\Theta Y/M)\), hence relative \(Y C\Theta/A\le A^{-.001000+o(1)}\). This directly counts the complete repeat in the tensor covariance; it needs no approximation of a stationary point. All differing labels at the same \((m,c)\) are treated in the next item.


Write \(B_1=M/Y\), \(B_2=1/\Theta\), and use the harmless \(A^\epsilon\) enlargement of those two cuts in all following counts. Put \(r=m_2-m_1,\ s=c_2-c_1\) and \(h_i=(m_i,c_i)\); each \(h_i\mid A\) by the two integer equations. A sufficient raw array count with the tensor envelope of §2 is \(o_*(A^2/(Y C\Theta))\), with
\[
 A^2/(Y C\Theta)\ge A^{1.001000+o(1)},\qquad
 B_1\le A^{.079100+o(1)},\quad B_2\le A^{.077600+o(1)}.            \tag{8}
\]
Other than the already paid complete row repeat, the following subsets are disjoint by taking them in their stated order. This is bounding actual terms after the transform, not a positivity or signed-mask comparison.

1. **\(r=s=0\) with differing original rows.** Then \(h_1=h_2=h\ge C/N\): different U on the same \((m,c)\) must differ by a nonzero multiple of \(c/h\). For fixed h and a first actual row, there are \(O(Nh/C)\) possible U' and then q' is determined. The first row count is \(O_*(NM/h)\): fix \(U,m/h\), recover q as divisor of the nonzero \(A/h-U(m/h)\), since U is A-unit and >1. Sum h divisors. This yields \(O_*(N^2M/C)\), a strict target ratio \(O_*(\Theta Y/M)\) with the tensor envelope of §2.
2. **Same right address, \(s=0,r\ne0\).** The full integer \(A(U'-U)+UU'r\) is divisible by c and is nonzero (if zero, \(A\mid r\) by the true U-to-A units). Fix U,U',r, recover c by divisors. The actual first q progresses in one class modulo U, since \(Um+qc=A\) forces \((U,c)=1\); hence there are \(O(Q/N+1)\ll_* M/C\) first m positions, and the second is determined. Count \(O_*(N^2B_1 M/C)\), relative factor \(\Theta\).
3. **Same left address, \(r=0,s\ne0\).** Fix q,q',s, and recover m from the full nonzero \(A(q'-q)+qq's\), using q,q' units to A. The first c is in one class modulo m since \((m,q)=1\), so \(C\ll M\) gives \(O(1)\) c records. Count \(O_*(Q^2B_2)\), relative factor \(Y/C\) up to logs.
4. **Mixed shifts but \(\max(h_1,h_2)\ge A^{.080000}\).** Orient \(h_2\ge h_1\). At any fixed first row and h₂, the two shift windows pin at most \(O(1)\) r,s making both second coordinates divisible by h₂. Counting initial rows as in part 1 and then possible U' gives \(O_*(A/h_1)(1+Nh_2/C)\). In the opposite order without pinning one has \(O_*(A/h_2) B_1 B_2(1+Nh_1/C)\). If \(h_2\le C/N\), the first bound is \(O_*(A)\). If \(h_1\le C/N<h_2\), their minimum is at most \(O_*(A)\sqrt{(N/C)B_1B_2}=O_*(A)\sqrt{A/(Y C\Theta)}\). If \(C/N<h_1\), both orientations pin shifts and the minimum is \(O_*(A N/C)\). Here the U′ count is the actual progression length modulo \(c_2/h_2\), not a full-modulus count multiplied by h₂ twice. Summing the two divisor labels costs subpowers. Each bound has strict room under (8).
5. **Remaining mixed shifts, large shared shift divisor \(g=(r,s)\ge A^{.065000}\), and the exact zero carrier separately.** Use signed coprime \((r_0,s_0)=(r/g,s/g)\). Choose integers \(i,j_0\) with \(r_0j_0-s_0 i=1\). Left multiply each determinant-A matrix \(\left(\begin{smallmatrix}U_i&-c_i\\q_i&m_i\end{smallmatrix}\right)\) by \(\left(\begin{smallmatrix}r_0&s_0\\i&j_0\end{smallmatrix}\right)\). Its top row is \((k_i,z)\), \(k_i=r_0 U_i+s_0 q_i,\ z=s_0m_i-r_0c_i\) shared, and its bottom-right entry satisfies \(y_2=y_1+g\). Thus
\[
        z\mid A(k_2-k_1)+g k_1k_2.                             \tag{9}
\]
Here \(z\ne0\): otherwise \(h_i\ge M/B_1\gg A^{.080000}\). Also \(k_i\ne0\) from \((U_i,q_i)=1\) and \(0<|s_0|\ll B_2\ll N\). If the integer in (9) vanishes, \((A+g k_1)(A-g k_2)=A^2\), giving divisor-level k pairs even if g is small. At a fixed pair, enumerate U and recover q from \(s_0\ne0\); there are \(O(M/Q)\) m positions with \(Um+q c=A\). The second row is unique on the near inputs because \(c_2/h_2\gg N\). Count at most \(O_*(C B_1 B_2)\) over all mixed r,s. This pays the exact zero carrier including the small-g part.

   Otherwise recover z from the nonzero carrier. On \(g\ge A^{.065000}\), \(|r_0|\ll A^{.014100+o(1)}\ll M/C\), so \(|z|\asymp M|s_0|\) without an unproved generic determinant lower bound. For fixed z, the y parameter has length \(O(C/|s_0|)\) by unimodular inversion. It solves \(k_1 y\equiv A(z)\). With \(d=(k_1,z)\) one has \(d\mid A\), and its count is \(O(1+d(C/|s_0|)/|z|)\ll 1+d\). For fixed d sum the nonzero \(d\mid k_1\) at most \(O(K_g/d)\) times and \(k_2\) at most \(O(K_g)\), where \(K_g\ll_*(NB_1+Q B_2)/g\). This pays that y multiplicity exactly once. Both original rows are uniquely recovered when \(h_i<A^{.080000}\), since \(c_i/h_i\gg N\). The total is at most
\[
   \ll_* B_1B_2(NB_1+Q B_2)^2
              \sum_{g\ge A^{.065000}}g^{-4}
   \ll A^{.997340+o(1)} ,
\]
with the arbitrarily small near-cut power loss understood. We used \(NB_1\le A^{.489200+o(1)}\), \(QB_2\le A^{.517820+o(1)}\). The bound \((B_1/g)(B_2/g)\) for shifts uses r,s both nonzero and no spurious short-interval endpoints.

6. **Remaining mixed shifts with literal small determinant of the difference matrix.** In the same unimodular chart define the actual integer
\[
     \Delta=(U'-U)r+(q'-q)s
       =\det\left(\begin{pmatrix}U'&-c_2\\q'&m_2\end{pmatrix}
                     -\begin{pmatrix}U&-c_1\\q&m_1\end{pmatrix}\right)
       =g(k_2-k_1).
\]
Take \(|\Delta|\le A^{.320000}\), including the entire rank-one \(\Delta=0\) case. The zero carrier of (9) has already been paid. Here one can control the y lifts at arbitrary reduced \(r_0,s_0\), not only at large g. If \(r_0,s_0\) have opposite signs, the two terms of \(z=s_0m-r_0c\) have the same sign and \(|z|\gg C|r_0|+M|s_0|\). Its genuine y interval has length \(O(C/|s_0|)\ll |z|\). If \(r_0,s_0\) have the same sign, choose the integral Bézout row with \(|i|\ll|r_0|,\ |j_0|\ll|s_0|\): take a smallest representative \(i\bmod |r_0|\) and set \(j_0=(1+s_0 i)/r_0\). Since \(U,q>0\), the same-sign sum \(k_1=r_0U+s_0q\) gives \(|x_1|=|iU+j_0q|\ll|k_1|\). The exact identity \(k_1 y_1-z x_1=A\) therefore confines \(y_1\) to an interval of length \(O(|z|)\) about \(A/k_1\). In both cases the surviving \(k_1 y_1\equiv A(z)\) lifts number \(O(1+d)\), \(d=(k_1,z)\mid A\). There is no small-z loss in this argument, nor an unproved lower bound on that determinant. The true \(k_i\ne0,\ z\ne0\) gates are those just verified.

   With r,s fixed, count \(O(K_g/d)\) nonzero k₁ in the genuine interval and at most \(O(A^{.320000}/g)\) k₂ differences, since \(g\le\min(B_1,B_2)A^\epsilon\ll A^{.320000}\). Recover z by divisors of the actual nonzero carrier in (9), then use the preceding y bound. Summation over the d|A count only cancels the actual \(d\) multiplicity; no second gain is taken. Actual \(h_i<A^{.080000}\) still makes each row unique once \((m_i,c_i)\) are recovered. Summing \(O_*(B_1B_2/g^2)\) shift choices at each g gives
\[
  \ll_* B_1 B_2(N B_1+Q B_2)A^{.320000}\sum_{g\ge1} g^{-4}
   \le A^{.994520+o(1)}
\]
up to the stipulated arbitrarily small power loss. This is strictly below (8). The determinant is that of the actual two simultaneous changes, not the determinant \(Uq'-U'q\) of the two first columns.

The residual from this comparison has genuinely nonzero r,s, small \(h_i\) and g, the nonzero carrier in (9), and the high literal difference determinant \(|\Delta|>A^{.320000}\). The joint Poisson does **not** estimate its sign. Even the corresponding raw unsigned near-pair conjecture needs a true two-address density: choosing one genuine row, then r,s and one congruence class for U' gives \(O_*(A B_1B_2)\), larger than the desired count by \(C/N\), a fixed positive exponent. Nothing in the above parts turns that unsigned bound into a saving. This remains independent of the previously scoped character high-conductor, κ and centered singular charts.


[Exact near-pair arithmetic and endpoint checker](check-first-box-original-physical-convolution-near-pair.py). The checker covers the raw integer identities and numeric margins; the tensor convolution is proved separately in (1)–(4).
