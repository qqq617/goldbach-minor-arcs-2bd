# First-box reciprocal peaks: the whole true double-divider quotient

Scope: the exact ordinary, centered, unequal-amplifier double-Poisson comparison of 6490794f, with the unit \(c_0\) retained before the lawful positive widening as in corrected d0534eb7. The entire true nonzero band \(ab\mid m\) is paid, all four active/inactive gate combinations, without bounding the reduced quotient by a new artificial short range. This extends only the earlier short double-divider band inside that comparison. The one-divider and ordinary \(m\) types are not included.

## 1. Exact normalized first position, including inactive gates

Use the same \(c=c_0 D_2,\ P_0=p_X D_1,\ k_s=(c_0-p_Xs)/g>0,\ k_t=(c_0-p_Xt)/g>0\). Keep the exact full digit hat when inverting as in d0534eb7, with the same old tail and zero-axis restoration. For genuine reciprocal peaks,
\[
 \begin{gathered}
 c y_s+Aga=P_0s u_s,\quad c y_t+Agb=P_0t u_t,\quad
  b y_s-a y_t=P_0m,\\
 m'_s=(aA+k_sD_2 y_s)/(p_Xs),\quad
 m'_t=(bA+k_tD_2 y_t)/(p_Xt),\\
 c_0m'_s-aA=D_1 k_s u_s,\qquad
 b s u_s-a t u_t=c m .
 \end{gathered}
\]
The integer positions \(m'_s,m'_t\) are those of the original \(\psi\)-caps, of size \(O(PM)\). We use only the lawful broadened smooth \(c_0,D_1\), retain \((c,P_0)=1,\ (c_0,A)=1\), and keep the true prime \(D_2\nmid Agab\).

For \(m=ab r\ne0\), \((a,b)=1\) gives \(y_s=a z_s,\ y_t=b z_t\); \(z_s-z_t=P_0r\). Then **even in the inactive branches**
\[
            m_s=m'_s/a,\qquad m_t=m'_t/b
\]
are integers of size \(O(M)\). Indeed \(m'_s\) is an integer and its defining numerator is divisible by \(a\) because \(a\mid y_s\), while \(p_Xs\) is a unit at \(a\); similarly on the \(t\) side. No unit of \(a\) modulo \(D_1\) is used. Likewise the last equation above gives \(a\mid u_s\) and \(b\mid u_t\) since \(s,b\) are units at \(a\) and \(t,a\) at \(b\). In particular
\[
              c_0m_s-A=D_1 k_s(u_s/a).
\]
The left integer is nonzero: \(c_0>A^c\) for a fixed \(c>0\), and \((c_0,A)=1\). Thus \(u_s\ne0\) and the first divisor choices below are real.

## 2. Recover the amplifier labels on their actual gate types

Choose \(c_0,m_s\), \(O(NM)=O_*(A)\) choices, then use the first identity.

* **Active first gate:** \(k_s=a\ell_s\). Choose \(D_1,\ell_s\) as divisors of the nonzero \(c_0m_s-A\). This fixes \(u_s=(c_0m_s-A)/(D_1\ell_s)\), **independently of \(a\)**. Since \(a\mid u_s\), recover the actual \(a\) at divisor multiplicity; only then set \(k_s=a\ell_s\). This is not a bound on an arbitrary factorization of \(k_s\).
* **Inactive first gate:** choose \(D_1,k_s\) as divisors of the same integer via \(u_s/a\). Enumerate at most \(O(P)\) actual \(a\)'s, whose genuine centered amplitude on this branch is \(O(P^{-1})\) (zero on a nonunit \(c_0\)). Thus the weighted count is still divisor-level. In particular this branch starts at the true integer \(m_s\), not all \(O(PM)\) values of \(m'_s\).

Choose the actual \(g\) in its \(G\)-shell, and recover \(p_X,s\) from \(p_Xs=c_0-g k_s>0\) by divisor enumeration, discarding only impossible size choices. The original reconstructed-position identity divided by \(a\) says
\[
             p_Xs\,m_s-A=k_sD_2 z_s .
\]
This nonzero integer (since \(p_X\nmid A\)) gives \(D_2\) by divisor enumeration and \(z_s\) exactly. All units and actual cap restrictions remain on the reconstructed labels.

Choose the true **signed** \(r=m/(ab)\) in its full nonzero aperture \(|r|\ll_* S/(P H)\), which follows from both short \(y\)-caps and \(a,b\asymp P\). This interval is a fixed-power length, so the same upper bound covers integer endpoints. Set \(z_t=z_s-P_0r\). The true \(t\) is a divisor of the nonzero \(c z_t+Ag\) (use \(P_0t\mid b(c z_t+Ag)\) and \(b<t\)); nonzeroness follows from the true \(D_2\nmid Ag\), for either sign of \(z_t\) or \(r\). For each fixed \(t\) the active \(b\)-labels divide the nonzero \(c_0-p_Xt\) by the actual \(bg\)-gate, and are divisor-level. The inactive \(b\)-labels can again be listed in absolute value with their \(O(P^{-1})\) centered amplitudes. This is all four combinations on the same centered measure, not an estimate discarding the principal intersections. \(y_t=b z_t\) is then fixed, and the remaining original guards are just restrictions of this absolute enumeration.

## 3. Full-band normalization

The weighted label count is
\[
                         \ll_* A\,G\,\frac S{P H} .
\]
The two original completed hats have amplitude \(O_*(H^2)\). Since \(D_*=C/S\), in exactly the usual \(C D_* S^2/G\) units the ratio is
\[
  \ll_* \frac{A G^2 H}{P C^2}
          \asymp_{*}\frac{G^2}{P F}
          \ll_* \frac{F}{P^3}
          \le A^{-.006240+o(1)} .
\]
Here \(C^2\asymp_* A F H\) in the original frame and \(G\ll F/P\). This handles the full width of \(r=m/(ab)\), not just the previously paid \(A^{.04}\) piece. To use disjoint priority, leave out previously paid \(m=0\) and the old short double-divider band; the new absolute enumeration holds for the remaining labels as well. In either case the other divisibility types are not moved or widened.

[Exact four-profile reconstruction and correlated corners](check-first-box-reciprocal-full-double.py).
