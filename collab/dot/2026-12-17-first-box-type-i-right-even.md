# Type I: literal reduced-right even-scale witnesses

Status: in the **true-unit** short-left fourth comparison of 643c98cf, pays the whole inclusive quartic union admitting an even pairing modulo the **entire** reduced right modulus \(R_0=R/D\), for arbitrary odd \(R_0\). The same result pays its exact intersection with the earlier modular-u witness union, so they may be removed together from the nonzero \(\ell\) modes. It does not assert a cutoff for separately chosen prime-by-prime right pairings, nor estimate the generic both-unpaired signed bulk. No frozen theorem.

### 1. What is bounded, and the exact aggregate left subtraction

Fix a smooth true-unit Selberg cell from 643c98cf, with \(bD\rho^2<A^{.0031}\), \(S=V/b\), \(c_0=uR_0,\ \kappa_D=S/\sqrt{c_0}\). The retained table is
\[
 T_D(z,x)=\kappa_D\sum_m a_m K_u(B_u m z) K_{R_0}(B_R m x),
 \qquad B_u=\bar b\,\overline{R_0}^{\,2},\qquad z=x_u .
\]
The output \(x\) ranges over right units with weight \(\varphi(R)/(R\varphi(R_0))\le1/R_0\), and \(m=\nu_0 h_0\) has the true short convolution coefficients of that note. The sum uses the original complex modes, the two conjugate slots of \(|T_D|^4\), and no further cuts on its coefficients. Define
\[
    L_r(z)=\sum_{m\equiv r\;(R_0)}a_m K_u(B_u m z),\qquad
    B(z)=\sum_{r\bmod R_0}|L_r(z)|^2.
\]
On a witness pairing \(m_1\equiv m_2,\ m_3\equiv m_4\pmod{R_0}\), the paired right factor is \(K_{R_0}(B_R r x)^2\). Classical Weil gives \(O_*(1)\) for this factor at **every** \(r,x\), since the first Kloosterman argument is 1; it need not be a unit in the second argument. For conjugate pairs the witness sector is exactly the square of a sum of \(K^2|L_r|^2\); for same-sign pairs it is the analogous modulus square of a sum of \(K^2L_r^2\). The all-right-equal overlap is also bounded pointwise by \(O_*(B(z)^2)\) by summing \(|L_r|^4\). Exact inclusion-exclusion for the three witnesses is their sum minus twice the all-right-equal sector. These absolute bounds are **for the complete literal witnesses**, not arbitrary restrictions within them.

For this exact union, the aggregate of \(\ell\)-Poisson frequencies other than zero equals the original short smooth \(\ell\)-weighted sum minus its \(j=0\) complete unit-\(z\) mean with factor \((P/u)\widehat\omega(0)\). Bound each term by the corresponding positive fourth of \(\kappa_D B(z)^{1/2}\). This does **not** bound any individual left mode by a positivity argument. Nonzero multiples of \(u\) in the \(j\) index are in the rapidly decaying tail as before. The additive right unit weight is independent of \(x,z\) throughout this argument.

### 2. Exact reversal of a single local factor

For this positive \(B^2\) bound alone restore the full smooth \(\nu_0\) including the omitted u-axes. The normalized difference in \(\kappa_D\|L_\cdot(z)\|_2\) is at most the \(\ell^1\) coefficient mass
\[
 O_*\!\left(\frac{S H(1+b/(\rho D))}{uD\sqrt{R_0}}\right),
\]
using \(K_u(0)=-1/\sqrt u\), the actual short \(\nu_0\) cap for its u-multiples, and \(H/D\) h labels. The zero mode is included; this restoration also absorbs rapid \(\nu_0\) tails. Uniformly it is a fixed power below \(\sqrt{VH}\), so its fourth contribution is harmless at the original target after the divisor-level sum per \(R\). No signed claim is made for the restored terms.

Apply exact additive Parseval in the \(r\) residue. For \(\gamma\bmod R_0\), open only the \(u\) Kloosterman factor, and Poisson the full smooth \(\nu_0\):
\[
\begin{split}
 &\kappa_D\sum_m a_m^{\rm full} K_u(B_u mz)e_{R_0}(\gamma m)\\
 &\quad=\sqrt{R_0}
   \sum_{\substack{h_0\ne0,\ t\asymp S:\\
                   t\equiv \gamma u h_0\;(R_0),\;(t,u)=1}}
     \psi(Dh_0/H)W(t/S)e_u(\bar b\,\bar R_0 z h_0\bar t).
\end{split}                                                        \tag{1}
\]
Indeed the opened root \(a\ne0\bmod u\) imposes
\(t\equiv B_u R_0 z h_0\bar a \pmod u\), which determines \(a\) uniquely because \(h_0\) and \(z\) remain units at \(u\). The root phase becomes the one displayed. The ratio of Poisson amplitude to the preceding \(u\)-normalization is \(\kappa_D(c_0/S)/\sqrt u=\sqrt {R_0}\). Thus Parseval's \(1/R_0\) exactly cancels the squared right amplitude in (1). In particular the resulting comparison for \(\kappa_D^2 B(z)\) is the sum of squared inner terms over **all** \(\gamma\), with no imposition that \(\gamma,h_0,t\) be units at \(R_0\).

### 3. Composite h and γ gcds, reduced F₀, and large numerator apertures

In (1) positively split the sum in \(h_0\) by \(d=(h_0,R_0)\mid R_0\). For a fixed d write \(h_0=d h_1\), \(t=d t_1\), \(R'=R_0/d\). Every \(\gamma\bmod R'\) now occurs exactly \(d\) times. For each \(\gamma'\bmod R'\), set \(e=(\gamma',R')\), \(R''=R'/e\), \(\gamma' =e\gamma_1,\ t_1=e s_1\). Then \((h_1,R')=1\), \((\gamma_1,R'')=1\), and \(s_1\equiv \gamma_1 u h_1\bmod R''\), so \(s_1\) is a genuine right unit at \(R''\). This includes \(\gamma'=0\) with \(e=R'\) and \(R''=1\), where the sole residue is treated as a unit modulo 1. The correspondence \(\gamma_1\mapsto(u\gamma_1)^{-1}\) is a bijection of units. Its exact effect is to select the ratio \(h_1\overline{s_1}\bmod R''\), with left row
\[
 z'=(b d e^2)^{-1}z\bmod u,\qquad
 S'=\frac V{b d e},\quad H'=\frac H{D d},\quad
 \widetilde\rho=\frac {S'}{R''}=\frac{\rho D}{b}.
\]
In fact the left phase ordinary for that reduced \(F_0\) is \(e_u(\overline{R''}z' h_1\overline{s_1})\), exactly the phase in (1). The extra \((h_1,eR'')=1\) is a gate independent of \(u\) and can remain in the fixed-right-modulus coefficient table. All original common digit and denominator smooth modes survive with their stated new scales; empty nonzero digit/denominator cells are ignored. The reduced \(F_0\) is the ordinary \(F_0\) of 4c805874 §3, for coefficients with the stated extra h gate. Its sum is expanded to all ratio residues only in the positive \(\sum|\cdot|^2\); the nonnegative square then bounds the right unit-ratio-restricted norm. For each \(D,d,e\), incoming \(\gamma\) multiplicity contributes \(d^2\) to \(F_0^2\). All profile splits and triangles before estimates cost divisor level per true \(R\).

In the old F₀ proof, hold \(D,d,e\) fixed before varying \(R''\); \(R=Dde R''\) fixes the original level. The exact nonzero reduced numerator condition \(R''\mid\Delta\) still recovers moving \(R''\) at divisor level, the primitive rational \((Q,k)\) and the conditional short-pair multiplicity are the same elementary ones. The auxiliary \(\alpha,\beta,d_*\) are \(<u\) because \(H'<u,\ H'\widetilde\rho\ll N\); hence the only u-denominator condition in the pre-character additive #578 is precisely \((u,Q)=1\). The actual right restrictions live in the coefficient table at fixed \(R''\). The averaged factorial weights from eac18ca2 §2 apply unchanged after fixing the three outer divisors. The two sample allocations are either the actual short \(\ell\) strip, injective into unit \(z'\), or the full unit z′-set with \(P/u\) weight; the rational diagonal has \(NP\) scale in both, the off-diagonal can be completed in \(z'\) for the nonnegative squared bound.

It is important that \(H'\) may exceed \(S'\) in some e-cells. The algebraic coefficient proof of 4c805874 §3 does not require \(H'\le S'\): the nonzero rational equality uses integer steps, and the nonzero \(\Delta\) proof uses only the actual dyadic nonempty lengths and \(\widetilde\rho H'<u\). The pre-character #578 **does** require short numerator aperture. Here
\[
 \Omega=\frac{H'\widetilde\rho}{(S')^2}
        =\frac{H\rho b\,d e^2}{V^2}
\]
can exceed 1. When it does, split \(k=jQ+k_0\) with centered \(k_0\). The factor \(e_u(j z')\) is outside the table for fixed j, so Cauchy over \(O(1+\Omega)\) integer j blocks and #578 with lift length one give capacity \(\ll_* N^2(1+\Omega)+(S')^4\Omega\). If \(k_0=0\), primitiveness forces \(Q=1\), bounded in the same \(N^2(1+\Omega)\) term directly. For small aperture apply #578 at its genuine reciprocal lift length. In both cases the resulting capacity is bounded by
\[
             \ll_* N^2+ (S')^2H'\widetilde\rho +N^2\Omega .
\]
This wrap correction uses no asserted pointwise short-aperture estimate on a large box.

### 4. Actual budgets and exact intersection of the two witness families

Divide the total right bound by \(B_\rho=NP(V/\rho)(VH)^2\). With fixed \(D,d,e\) the reduced exact diagonal has ratio \((b^2D^3d^3e^3)^{-1}\). The off-diagonal relative ratio is at most
\[
 \frac{\rho}{NPV b^2D^2d^2e^2}
 \left(N^2+\frac{V^2H\rho}{b^3 d^3 e^2}+N^2\Omega\right)
 \left(1+\frac{H^2\rho e}{VDd}\right).
\]
The four terms without the \(N^2\Omega\) correction sum over \(D,d,e\) to at most
\[
 \ll_* N\rho/(PV)+NH^2\rho^2/(PV^2)
            +VH\rho^2/(NP)+H^3\rho^3/(NP).
\]
Only one harmonic e-sum is needed. For the additional \(N^2\Omega\) terms use \(e\ll V/(\rho D d)\) (since \(de\mid R_0\)); summing first \(1\) and \(e\) over that interval gives at most \(NH\rho/(PV^2 b)+NH^3\rho/(PV^2 b)\) after convergent D,d sums. The proof therefore handles **all** composite and rare large e sectors, including modulus one.

To remove both u-even and global-R₀-even from the same nonzero \(\ell\) sum, also bound their actual intersection. Fix one witness on each side, with true complex coefficients kept. Here \(J_D=NbH/(\rho D^2)\gg u,R_0\), \(T_u=J_D/u\ll R_0\) with power slack (using \(bD\rho^2<A^{.0031}\)). A u-pair has exact difference \(u\Delta_i\) with \(|\Delta_i|\ll_*T_u\). For the same right pairing, \(R_0\mid u\Delta_i\) forces \(\Delta_i=0\), so \(O_*(J_D^2)\) records. A crossed right witness forces \(\Delta_1=\pm\Delta_2\) as integers, then matches one base \(m\) modulo \(R_0\), so \(O_*(J_D^2 T_u/R_0)\) records. These are literal counts even at composite \(R_0\) and do not restrict the shift operators. At every retained nonzero \(\ell\)-frequency use the complete reciprocal-twisted \(O(\sqrt u)\) u trace, and the right bounded Weil factors on actual unit output. This gives the respective right ratios
\[
             \sqrt u/(P b^2 D^2),\qquad
             H\sqrt u/(P V b D^3).
\]
The total coefficient mass in \(\ell\) is \(O(1)\), with its superpolynomial j tails. Absolute bounds here permit the finite union of the nine witness intersections (including all overlaps), rather than subtracting unrelated signed estimates.

The correlated enclosing corners of the true sampling factor \(H/(\sqrt{VF}\rho^2)\) times the square roots of these ratios give, respectively: diagonal \(-.011225\); four ordinary offdiag terms \(-.14745,-.1447825,-.0608725,-.058205\); the two wrap terms \(-.221175,-.06839\); the U–R intersections \(-.069845,-.14357\). Thus this removes all **literal global** right even witnesses and all u-even witnesses after computing their intersection; nonzero \(\ell\) modes with both global patterns unpaired remain. No claim is made for different prime factors exhibiting different pairings, or for the old unrelated raw determinant choices.

Finite checker `python -B collab/dot/check_first_box_type_i_right_even.py`: exact root coefficient incidence on 708 transforms, 3,252 composite gcd cases, 15,480 roots and 165 quotient fibers; 16 exact enclosing corners including the wrap costs.

