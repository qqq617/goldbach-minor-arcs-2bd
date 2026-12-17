# #478 shifted shared-prime moving cusps: whole neutral marks at natural height

Continue the original exact [full CRT chart](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-reduced-modifier.md), [moving-cusp Hecke decomposition](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-small-shift.md), and [induced right packet](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-induced-packet.md). Keep original weight two, unit physical b, formal physical d=E=1, trivial initial Hecke divisor/no auxiliary/terminal, balanced real scales, genuine nonzero h/shifted ℓ/nonzero full-period ν. In this note \(w=r_R/(r_R,u)>1\) is the actual shifted shared-prime case; there is **no** upper cutoff on w. Write \(p=t_2,\ P=t_1\). We prove the three true neutral-marked masks \(p\mid\Theta^\sharp,\ P\mid\Theta^\sharp\) (one or both), with all h, natural V and full \(T_*=eT/d\), retaining neither a ν-unit nor A-unit assumption. No extra result on both-unit dense Θ is claimed. This is a separate marked-spectrum proof, not a bound on marked terms removed from a positive unmarked norm.

Use \(R=D c_E^2,\ W=s p c_Ru d_{k_0}i,\ N=RWw,\ N'=RW,\ C=Wq\); \(P\mid R\) and \(p\mid W\) each exactly once from their true prime labels, although p may divide the modulus C to a higher power. Both are prime to \(c_E c_R d_{k_0}i w\) and to the relevant A numerator (they are original true unit primes). Every exact shifted modifier and exterior character is kept on the actual original \(\Theta^\sharp,\nu\). The inverse Kloosterman index, before the sign convention change, is \(-\operatorname{sgn}(J_1)A_e\Theta^\sharp\overline R\). Canonical lower class on actual right y is \(y\equiv d_a q\pmod w\), where \(d_a=(aR)^{-1}\pmod w\) for scaling \(\tau_a=(a,b_a;W,Rd_a)\). As before a movable numerator label determined by these classes is never frozen independently of the actual outer cusp. The nonzero signed \(J_2\) orientation and ν Fourier arch are unchanged by every index reindexing below.

## 1. True raw p mark

If \(p\mid\Theta^\sharp,\ p\nmid\nu\), the local raw Kloosterman at \(p^b\) vanishes for \(b\ge2\). At fixed other CRT components the y-class and character only depend on moduli prime to p; translating the last local digit leaves the inverse part unchanged and sums the ν unit character to zero. At \(C=pC_1,\ p\nmid C_1\) the p-factor is exactly −1. In the complementary CRT change take \(y=p y_1\pmod{C_1}\). This removes the p factor from the right phase and gives left index \(-\operatorname{sgn}(J_1)A_e(\Theta^\sharp/p)\overline{R p}\) there. The new geometric data are \(R_+=Rp,\ W_+=W/p,\ N\) unchanged. The right y-class becomes \(y_1\equiv(d_a/p)q\pmod w\), the actual same numerator label a at the new cusp since \(d_{a,+}=(aRp)^{-1}\). The \(\chi_R\) factor changes by the fixed unit \(\chi_R(p)\) and \(\chi_E(C)\) by \(\chi_E(p)\); using the exact new multiplier \(\chi_R(aRp)\chi_E(C_1/W_+)\) matches these factors (with any fixed representative phases explicitly absorbed at that label). The original \(\Theta^\sharp\)-coefficient, including its r_R,w and Gauss masks, is retained on the original \(a,\Theta^\sharp\). The raw modulus and arch argument both reindex exactly: geodesic modulus divides by \(\sqrt p\), numerator product does likewise in its square root, and the original geometric prefactor gains \(p^{-1/2}\). The left fixed B numerator divides by p but the actual level remains N, so its regular fixed floor improves by \(p^{-1/2}\) and exceptional compensation by p in its square. Its right packed floor is unchanged. These are one scalar gain and one distinct fixed-index comparison, not a density claim. This pays the p-unit ν arm for either p-only or double mark.

If \(p\mid\nu\ne0\), the p-only mark uses the actual ν-density \(p^{-1/2}\) in the original packet, with neither a level change nor a second p gain. In the squared gcd norm this is the nonzero count with divisor \(p\,j\,a_0\), where \(a_0\mid c_E/f_\psi\) and \(j\) is outside the original \(p\)-level. The same reasoning applies to the P-only \(P\mid\nu\) mark.

For the **double mark** with \(p\mid\nu\), write \(C=pC_1,\ \nu=p\nu_1,\ \Theta^\sharp=p\Theta_1\). Exact physical y reduction gives fiber factor p for \(p\mid C_1\), p−1 otherwise, multiplying the true unit Kloosterman at \(C_1\), with both indices divided by p. The local y/character restrictions at the other primes descend unchanged since p is prime to their moduli. The scalar multiplier from \(\chi_E(C)\) is the fixed \(\chi_E(p)\); in the lower chart \(W_-=W/p\) the actual numerator label is a because \(C_1/W_-=q\). Thus the \(p\nmid C_1\) term is represented by the full lower trace minus its actual subfamily \(p\mid C_1\), both with coefficient \(1-1/p\) after the original \(1/C\) factor; the separate original \(p\mid C_1\) term has coefficient 1. On the latter subfamily, to use the higher level \(W\) at \(C_1\), the numerator label is \(a/p\bmod w\), since \(C_1/W=q/p\) and the required \(d_{a,-\mathrm{sub}}=p d_a\bmod w\). Converting uses the actual fixed label factor \(\chi_R((a/p)_{\rm rep}R)\) and \(\chi_E(C_1/W)\), so after multiplying by their inverses the original \(\chi_R(y)\chi_E(C)\) and all cusp-dependent exterior coefficients are exactly recovered (the initial a is recovered by multiplying by p). There is no assumption that characters of two arbitrary integer representatives agree modulo a larger conductor than w. Dividing both indices by p and the geodesic modulus by p keeps the actual \(Z\) and neutral hats; \(\Theta_1\) merely indexes the original \(\Theta^\sharp=p\Theta_1\) arch. The exterior phases on ν and the \(c_E\) Gauss weights on \(\nu=p\nu_1\) stay in that column, with squared gcd weight unchanged since p is a \(c_E\)-unit.

The actual/subtraction \(p\mid C_1\) higher-level rows take the square-root density from \(\nu_1\), one left numerator division at fixed level, and unchanged right length (or better). The full lower \(N/p\) rows are handled below. The exact finite completion uses the same real \(C_1\) dyad before estimating either piece; it does not import cancellations from a signed cutoff.

## 2. Opposite P mark on the same nonexact cusp

This applies on the original P-only branch or the full double-mark lower trace from §1. Let the current level be \(N_1=P N_b\) with current \(R=P R_0\). For P-divisible \(\Theta\) and P-unit right Fourier n, the fixed left \(M\) is P-divisible. At P-new the local component has conductor exponent one and unramified central character, hence is an unramified Steinberg twist, giving \(P^{-1/2}\) upon removing the first genuine P power from its normalized fixed coefficient. Any additional removal only helps both sieve and exceptional factors. All P-new holomorphic and Maaß forms are covered at this level; continuous has no new exponent-one P fiber with unramified central character.

For P-old use the genuine two lifts \(f_0=f,\ f_1=f|a_P,\ a_P=\operatorname{diag}(\sqrt P,1/\sqrt P)\) of the base spectral fiber at \(N_b\), in the same character. The normalized complex conjugate-first Gram is the one in [the exact original u=1 neutral comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-neutral-marks.md):
\[
       G=(P+1)(1,m;\bar m,1),\qquad
       m=\sqrt P\,\overline{\lambda_f(P)}/(P+1).
\]
This uses the true index P+1 and trace of the second lift down \(\sqrt P\,\bar\chi(P)T_P^\chi\). It holds for the actual complex multiplier, holomorphic and Maaß oldforms, and normalized Eisenstein wavepackets at the unramified added prime. Neither old vector is replaced by an absolute or a real projection.

Here the right normalization can be proved directly without an exact-cusp Atkin–Lehner move. The old f₀ at \(\sigma_a=\tau_a\operatorname{diag}(\sqrt{P R_0},1/\sqrt{P R_0})\) is the old base scaling using the same \(\tau_a\) and width \(R_0\), followed by \(a_P\). Its right coefficient at the P-unit n is exactly zero. For the second lift,
\[
 a_P\sigma_a=(a_P\tau_a a_P)\operatorname{diag}(\sqrt{R_0},1/\sqrt{R_0}),
 \qquad
 a_P\tau_a a_P=(P a,b_a;W,R_0d_a).
\]
The latter matrix is integral of determinant 1 and defines the precise base cusp \(P a/W\) at width \(R_0\). Its argument has no dilation in this base coefficient. The label \(a\mapsto P a\bmod w\) is a genuine permutation and we choose these very representatives in the base packet. Its constant term, if any, is only n=0 and never appears at the actual right n. The original moving-join right index and masks are retained before this exact permutation; since j and Θ's unramified factors at the higher level are P-units, the P-unit right index remains the exact support for both signs.

Thus the original mixed old kernel is the true conjugate-left, right-unit map
\[
 \frac{
   (\sqrt P\,\overline{R_{\infty,f}(M/P)}
         -\bar m\,\overline{R_{\infty,f}(M)})
       R_{Pa/W,f}(n)}
   {(P+1)(1-|m|^2)} .
\]
Both lifts use the original \(\sqrt{|n|}\rho\) convention and associated holomorphic Γ measure; the \(\sqrt P\) on the left is from the actual scaled Fourier coefficient. The original normalized unramified recursion at P on \(R(M)\) splits the second term into fixed indices \(M/P\) and, when meaningful, \(M/P^2\), both with coefficients \(O(P^{-1/2})\). The P-base may have complex character; the phases in this recursion are the same base-character phases as in the exact Gram proof. The infinity fixed square and exceptional compensation are no worse after level drop: the upper gcd and fixed index each lose P while level loses one P. The right induced packet remains the one over the exact base level \(N'/P\) with width \(R_0\), so its length floor alone can grow by P. There is no extra cusp count or cross-level spectral orthogonality asserted. This is applicable in the actual marked source because one already joined Θ's **outside-high-level** primes; (1)–(3) of the induced proof estimate the original right coefficient vector without needing to redo that join at the lower level.

For P-only use these new/old estimates when \(P\nmid\nu\), and the true \(P\mid\nu\) density otherwise. For the P-old estimate take a thick/thin split \(\mathcal B T_*/S^3\ge A^{-.012000}\) or its actual complementary dyad, with \(\mathcal B=V/(GS^2)\). In the first use the unweighted (right and left) exception with arch overhead at most \((7/64)\cdot .012000\); in the second use the exact thin cap \(T_{\max}=\min(.443100,g+5\sigma-.012000-v)\). This is not a new mask inside the spectral packet.

## 3. Lower p trace of the double mark

Write \(p^\alpha\parallel\Theta^\sharp\) on the original label. At \(\alpha\ge2\), true lower ramified \(B_-=B/p^\alpha\); the remaining \(p^{\alpha-1}\) is outside the reduced level and joins the right product by the actual coprime Hecke formulas. The lower-level dₖ conditions are unaffected by this p removal, and both cusp characters on the p part are unramified. With \(x=\log_A(T/B)+(\alpha-1)\sigma\), the original \(\Theta^\sharp\) occupancy is at most \(\min(x-\sigma,H+(x-3\sigma)_+)\). The right floor is the original shift at x: \(V\) divides by p, p leaves the base level, and the product length gains \(p^{\alpha-1}\), exactly included in x. In the fixed term \(B_-=A^{\log T-x-\sigma}\), losing p from the level and retaining the other marked prime P in the gcd give the marked \(+\sigma\) shift in the square-root fixed floor, i.e. effective mark number 2 in the one-half exponent. The same arithmetic gives the corresponding exceptional floor with effective mark count 2. The true \(p\)-density factor is \(p^{-1/2}\); here \(p\) may divide the later j at the lower level, but the length is genuinely \(V/p\) in complete \(\nu_1\), so \(O((V/p)/j)\) nonzero multiples is exact. The original Θ gates give \(\sigma\le x\le T_{\max}-2\sigma+\mathfrak d-\mathfrak e\).

When \(\alpha=1\) set \(x=\log_A(T/B)\); the same level-drop and numerator accounting give the effective mark count 2, with ordinary occupancy. For \(P\mid\nu\) there are two genuine densities p and P; for \(P\nmid\nu\) use the additional P-new or P-old factor in §2 on the actual lower level. In all cases p and P are prime to the c_E squared gcd weights; coprime divisor j at P permits the additional P-norm density when it is used. Thus all lower p branches are paid at their true original three-prime label coordinates, with no counting of the same gain twice.

## 4. Exact induced ledger

Use \(z_E,z_R,z_u,z_w,z\) as in the induced proof, replace \(z_w\) only by \(z_R-z_u\), and retain its actual product floor \(-2z_E-z_R-z_u\); the other terms are unchanged except those just derived. The relative exponent to check on each legal branch is
\[
 z_E+z_u/2+z_w+
 \tfrac12\left[5\sigma-1+\chi_0+\beta_V+C_*(x)-\omega\sigma
   +(v+x-(4-\lambda)\sigma-2z_E-z_R-z_u)_+
   +(\tfrac12(1-\chi_0+T_{\max}-x+(\iota-\zeta)\sigma)
                       -4\sigma-\tfrac12 z)_+\right]
 +\tfrac7{64}E.
\]
Here \(\lambda=1\) only after a P-old drop, \(\iota=1,2\) is the effective marked count, \(\zeta=1\) only when p division saves one p from the numerator while retaining the level, and \(\omega\) counts the actual square-root gains above. \(C_*=\min(x,H+(x-2\sigma)_+)\) unless \(\alpha\ge2\) is reindexed, when it is the \(\min(x-\sigma,H+(x-3\sigma)_+)\) just derived. \(E=(1-\chi_0-\beta_V-x-(5-\iota+\zeta)\sigma-z)_+\) except for the thick P-old cap .012000. Use the exact P-old thin cap in §2. For the high p powers the occupancy breakpoint is \(H+\sigma\), and the lower endpoint is \(\sigma\); otherwise the endpoint 0 and breakpoint H serve. The same original d/e normalization and two 1-Lipschitz occupancy extension payments apply to the precise x ranges with \(T_{\max}-\iota\sigma\) endpoint. The check uses the genuine \(z_R,z_E,z_u\) vertices, the natural true ν v interval, and the thin extra v endpoint \(g+5\sigma-.012000-.443100\).

| source branch | worst native numerator /\(256\cdot10^6\) |
|---|---:|
| p-only, ν p-unit rotation | −10572050 |
| p-only density; or P-only density / P-new | −3780260 |
| double p-unit rotation; or higher \(p\mid C_1\) including subtraction | −3780260 |
| double full lower p trace, \(\alpha\ge2\) | −6435020 |
| double full lower p trace, \(\alpha=1\), additional P-density or P-new | −6437990 |
| double full lower p trace, \(\alpha=1\), P-old | −5135934 |
| P-only P-old thick | −1209664 |
| P-only P-old thin | −427244 |

Native debt .001492 is included once. This gives the whole actual neutral-marked, genuinely displaced shared-prime spectrum at natural V and full effective \(T_*\); the unmarked dense high branch is not estimated by it.

[Exact nonexact-cusp rotations, P-old base scaling and signed corners](check_478_uncut_common_two_address_third_induced_neutral_marks.py).
