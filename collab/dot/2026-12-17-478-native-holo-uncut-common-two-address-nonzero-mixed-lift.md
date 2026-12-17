# #478 exact shifted resonance: mixed prime-power lift, with no globally unit J side

Use the same actual balanced finite-root widened-energy **\(\Lambda=0\)** branch and real modes as [the directed small character lift](2026-12-17-478-native-holo-uncut-common-two-address-nonzero-character-lift.md). Keep finite digit roots, distinct true neutral/prime labels, original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one and no auxiliary; true new \(\delta b<A^{.002000}\); genuine \(c\nmid\ell\) with \(c=g_0/e>1\). The true h aperture is as before. This removes the directed \((J_1',c)=1\) condition and proves the union of these two sufficient bounded ranges:
\[
\begin{array}{ll}
\text{I.}& c\le A^{.000700},\qquad H_\flat\le A^{.006000}g_0^{4/3};\\
\text{II.}&\text{any actual }c,\qquad H_\flat\le A^{.006000}e^{4/3}.
\end{array}
\]
They are independent alternatives, **not** a mixed threshold in the two variables. No claim for generic \(\Lambda\ne0\) or a previously masked spectrum is made.

## 1. Prime-power split and actual same-sign phase

Use the exact passing lifted progression and notation of the directed proof, including \(K_0=k_0A_e\), \(h_0=dhb/(\delta e)\in\mathbb Z\setminus0\), \(\ell=h_0t_1t_2\beta\), and \(\gamma=\overline{\varkappa_e t_1t_2}\pmod c\). Its true signed Poisson modulus remains \(t_2 cJ_1\). The paired digit and neutral phases up to, but not using, the directed lift are exactly
\[
  e_{sJ_1}(-K_0h_0 L_{\rm mix}\ \overline{rJ_1'})
  e\!\left(-\frac{\ell\gamma A_e}{cJ_1}\right),
  \qquad
 L_{\rm mix}=(1-\beta rs\gamma\varkappa_e t_1t_2)/c\in\mathbb Z.
\]
This is the same actual neutral f class and lift, not just the corresponding completed mod-c character. The given L expression follows by CRT as before and requires only \((J_1,J_1')=1\) and the original finite digit and neutral unit gates, not directed invertibility at c.

Split \(c=a b_c\) in **whole** prime powers, with \(a\) carrying exactly the primes of c that divide \(J_1'\). Then \((a,b_c)=1\), \((a,J_1)=1\), \((b_c,J_1')=1\); it is not required that either \(J_1\) or \(J_1'\) be a unit at the whole c. At fixed split retain the literal \(\mathrm{rad}(a)\mid J_1'\), \((b_c,J_1')=1\) on that column and the compatible \((a,J_1)=1\) on the other column; there are only divisor-level splits. All actual digit and neutral primes are units at \(c\mid k\), since \(k\) is shorter. Thus \(a r J_1'\) is a unit modulo \(s b_c|J_1|\).

Lift the first displayed phase only from \(sJ_1\) to \(s b_cJ_1\), using
\( b_c L_{\rm mix}=(1-\beta rs\gamma\varkappa_e t_1t_2)/a\)
and the true unit a at that lifted modulus. The result before the second real factor is the main \(e_{s b_cJ_1}(-K_0h_0\overline{a rJ_1'})\) times
\[
 e_{b_c J_1}(K_0\ell\gamma\varkappa_e\,\overline{a J_1'}).
\]
Since \(K_0\varkappa_e=A_e(J_1'-J_1)\), the extra term splits as
\(e_{b_cJ_1}(A_e\ell\gamma\bar a)\,e_{b_c}(-A_e\ell\gamma\overline{aJ_1'})\).
Reciprocity combines the first of these with the original real phase \(-\ell\gamma A_e/(a b_cJ_1)\), giving \(e_a(-\ell\gamma A_e\overline{b_cJ_1})\). This is the elementary exact signed-modulus reciprocity; the inverses at a and \(b_cJ_1\) exist by the actual split. Finally \(\ell\gamma\equiv h_0\overline{rs\varkappa_e}\pmod c\), because \(\ell=h_0t_1t_2\beta\). The **exact** phase is therefore
\[
 e_{s b_cJ_1}(-K_0h_0\overline{a rJ_1'})
   \ e_{b_c}(-h_0A_e\overline{a r s\varkappa_e J_1'})
   \ e_a(-h_0A_e\overline{b_c r s\varkappa_e J_1}).
\]
Both signs of J are valid in this identity. No density factor was changed in this arithmetic lift. In particular the actual neutral Poisson divisor remains \(t_2 c |J_1|\), its actual residual real W phase remains \(e(-hbW/(\delta rsJ))\), and its true \(e/d\) mass persists after both genuine t weights. The real \(|h|b/(\delta S)\) tail and modal smoothness are unchanged from the directed proof.

## 2. Same two finite transforms, new separate sparse packings

Let \(X\) be the c-unit with \(X\equiv J_1\pmod a,\ X\equiv J_1'\pmod{b_c}\). The two small phases are the single
\[
                e_c(-h_0 A_e\,\overline{r s\varkappa_e X})
\]
by CRT, including when one part is 1. Use the exact same multiplicative Fourier expansion over **all** characters mod c with \(\ell^1\le\sqrt{\varphi(c)}\). In the factor \(\chi(X)\), the CRT character factors assign \(\chi_a(J_1)\) and \(\chi_{b_c}(J_1')\) to their own independent columns. The subsequent additive Fourier of \(\chi(\varkappa_e)\), with characters extended by zero on nonunits and \(\ell^1\le\sqrt{\varphi(c)}\), uses the true base \(\varkappa_e=u_2-u_1\) after matching \(|k_0|\)-residues. Thus its zero extension enforces the actual \((\varkappa_e,c)=1\) rather than removing the gcd tag. The true prime and neutral weights are untouched. Total finite mode charge is at most c.

The resulting main fraction has
\[
 m=a r|J_1'|,\qquad n=b_c s|J_1|,\qquad
 \vartheta=\pm K_0h_0=\pm hkAc/(\delta^2g_0^2).
\]
The condition \((m,n)=1\) captures the true primitive J-pair and digit-root units with distinct r,s on the fixed split (a lies solely on the m side, \(b_c\) solely on the n side). All remaining arithmetic split masks are now individual column supports. The same Cauchy over matching signed \(|k_0|\)-residues incurs no \(|k_0|\) cost. Both squared coefficient norm sums use \(O_*(W_0/g_0)\) real labels, not the packed range lengths: before the fixed a or \(b_c\) dilation define the actual prime-integer products \(r|J_1'|\), \(s|J_1|\), each at divisor-level multiplicity, and their ℓ² counting support is unchanged by that dilation. The upper range used in [Pascadi Corollary 4.9](https://arxiv.org/html/2611.34917#S4) is \(N_*=O(M W_0/g_0)\) with \(M=\max(a,b_c)\). Neither a block-diagonal assumption between distinct spectra nor a smooth replacement of prime sets is needed.

## 3. Exact factors and two alternative h scopes

For the actual passing \(h_0\in\mathbb Z\setminus0\), the true \(e/d\) and the nonzero h count \(O(H_\flat d b/(\delta e))\) cancel as before, without an independent +1. The actual three extra factors from mode count, increased upper range and larger multiplier, relative to the earlier \(W_0/g_0\), \(h k A/(\delta^2g_0^2)\) Corollary comparison, are respectively
\[
                     c M^{11/12},\qquad c^{33/32} M^{7/8},
                     \qquad c^{3/2}.
\]
They are all \(\le c^2\), since \(M\le c\). This gives range I with the unchanged \(-13241/(64\cdot10^6)\) strict mixed margin, before arbitrary small derivative slack.

For range II keep the exact factors rather than paying \(c^2\) at fixed g₀. Write \(E_e=\log_A e\), \(C_c=\log_A c\), \(M_c=\log_A M\). Since \(g_0=ec\), the three prior \(g_0\) savings \(-\frac{23}{12}\log_A g_0,\ -\frac{31}{16}\log_A g_0,\ -2\log_A g_0\), combined with the displayed exact factors, are
\[
 \begin{split}
 &-\tfrac{23}{12}E_e-\tfrac{11}{12}(C_c-M_c),\\
 &-\tfrac{31}{16}E_e-\tfrac1{32}C_c-\tfrac78(C_c-M_c),\\
 &-2E_e-\tfrac12 C_c .
 \end{split}
\]
These are genuine exponent factors on the actual n,m frame. Allowing \(\log_A H_\flat\le .006000+\tfrac43 E_e\) adds at most \(\tfrac43 E_e,\tfrac{11}{8}E_e,2E_e\), respectively, leaving nonpositive \(\log_A e\) slopes \(-7/12,-9/16,0\) and retaining all nonpositive c debts. Thus the original strict \(-58041/(64\cdot10^6)\) mixed margin survives for this different all-c h range. The two bounded alternatives may be used independently; this does not retain \(g_0^{4/3}\) in the h bound for arbitrary c. If a passing h-multiple does not exist the selected sector is empty. No estimate on the remaining general \(\Lambda\ne0\) follows from this matched lift.

[Exact mixed prime-power phase and margin checker](check_478_uncut_common_two_address_nonzero_mixed_lift.py).
