# #478 shifted nonzero neutral resonance: true small coupled product numerator

In the [same actual balanced lifted nonzero chart](2026-12-17-478-native-holo-uncut-common-two-address-nonzero-gcd.md), keep all original weights and distinct true digit/neutral prime roles. Use \(e=(g_0,\varkappa)\), \(\tau=(g_0,k)\), the simultaneous progression \(Q=t_2|J|/e\), the exact signed resonance
\(\Lambda=\delta e\,\ell-d t_1t_2 h b\beta\), and the true nonzero digit frequency \(0<|h|\le H_\flat\); the result below is on the actual shifted \(\ell\ne0\) expansion before optional other spectral masks. No large effective gcd assumption is needed.

Define its integral coupled product numerator
\[
          R_*=\frac{\Lambda rs+d h b t_1t_2}{\delta e}.
\]
This is an integer by the exact canonical inverse \(\beta rs\equiv1\bmod\delta g_0\), since \(e\mid g_0\). It is unit at both true digit primes: \(h\) is a unit there, \(d,\delta,e,b\) have primes supported on A, and the neutral labels \(t_1,t_2\) are distinct from them. In particular \(R_*\ne0\). The genuine selected sector is
\[
             0<|R_*|\le B,\qquad H_\flat B\le S^2 A^{-.006000},\qquad
             H_\flat\ge1.
\]
If \(B<1\) no integer passes.

The integer product \(\Lambda rs\) is nonzero on this sector. In fact if \(\Lambda=0\) then \(\delta e\mid dhb\) since both neutral primes are units there. Thus \(R_*=(dhb/(\delta e))t_1t_2\) is a nonzero integer multiple of \(t_1t_2\), with magnitude \(\gg S^2\), impossible at \(B\le S^2 A^{-.006000}\). This argument does not use a divisor-bound at zero, nor assume that the actual neutral frequency \(\ell\) itself is small.

At fixed true \(k,g_0,e,d\), then \(h,t_1,t_2\) and integer \(R_*\), factor
\[
            \Lambda rs=\delta e R_* -d h b t_1t_2
\]
to recover the true \(r,s\) and signed \(\Lambda\) at divisor-level cost. The original \(\beta\) and the unique possible \(\ell\) then follow exactly. No prime label is moved off the actual real modes and the same earlier polynomial tails apply. The actual \(J,J'\) spacing count is at most \(O(J_0^2\tau/(g_0^2 |k|))\) as above (nonzero adjacent difference), the h range has \(O(H_\flat)\) choices, and \(R_*\) has \(O(B)\) choices, without extra endpoints. The true digit/neutral prefactor is still \(O(e/(dS^2))\), not harmonic mass at a different modulus. Dividing by the same widened energy scale \(S W_0 B_\varkappa\asymp S A_b\), and using \(J_0^2/|k|\asymp A_b/S\), the bound is
\[
     \ll_* \frac{H_\flat B\,e\,\tau}{d g_0^2 S^2}
        \le \frac{H_\flat B}{S^2} A^{o(1)}.
\]
Here \(e,\tau\le g_0\), \(d\ge1\), and all actual \(g_0\mid kA_b,e\mid g_0,d\mid A_b\) choices and original k harmonic weights are handled just as in the lifted count. The relative energy saves .006000; Cauchy-pairing with the other full norm and charging the conservative .001492 debt leaves .001508. For example this includes the whole digit aperture when \(B\ll S A^{-.006000}\), and the small digit aperture \(H_\flat\le A^{.006000}\) when \(B\le S^2 A^{-.012000}\).

For interpretation only, when \(e=g_0\) (in particular when \(\tau=1\)) the neutral f class has its simpler modulus \(t_2|J_1|\) and exact inverse phase \(e_{t_2J_1}(-\ell(kA_b/(d g_0))\overline{t_1J_1'})\). The digit phase from the lifted note has inverse term \(e_{sJ_1}(-h b L_\beta (kA_b/g_0)\overline{rJ_1'})\), with \(L_\beta=(1-rs\beta)/(\delta g_0)\). Combining these two terms on the actual unit modulus \(s t_2 J_1\) gives, by CRT, numerator \(d h b L_\beta t_1t_2+\ell rs=R_*\) and multiplier \(- (kA_b/(d g_0))\overline{r t_1 J_1'}\). This does not treat that numerator as independent of the columns. For general \(e<g_0\) the original neutral progression has an extra genuine lifting part, so the proof uses only the integral **product label** \(R_*\), not a claim that it is the sole numerator of the full phase. The larger-product numerator region remains unestimated.

[Exact product label, small-conductor CRT and normalized margin checker](check_478_uncut_common_two_address_coupled_small.py).
