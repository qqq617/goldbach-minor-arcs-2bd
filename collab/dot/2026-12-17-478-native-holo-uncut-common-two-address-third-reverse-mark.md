# #478 c=1 opposite single neutral mark: exact address reversal before third Poisson

Use the [nonclean c=1 cusp and crossed neutral-prime comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-c1-nonclean.md) and [corrected zero term](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md) in their same original weight-two, unit physical b, formal physical \(d=E=1\), no-auxiliary/trivial-terminal and original Hecke-divisor-one balanced chart. Keep the same actual \(\delta,b,d,e=g_0\), \(c=1\), h and shifted \(\ell\) nonzero. This pays the **whole pre-third** term whose genuine \(\Theta\) has \(t_1\mid\Theta,\ t_2\nmid\Theta\), with all h and full effective numerator. It does not take a cutoff on any previously completed \(\nu\), and does not pay the doubly marked term.

At fixed signed original pair \((J,W),(J',W')\) we have \(J'-J=k\varkappa,\ W'-W=k h_2,\ h_2J-\varkappa W=A_b\). Interchange the addresses, the true paired digit-prime roles \(r,s\), and the paired neutral roles \(t_1,t_2\), and use \(-k\) for the address difference. Then \(h_2,\varkappa\) are unchanged and \(h_2J'-\varkappa W'=A_b\) exactly. The original common gcd is unchanged since \(W'-W=k h_2\), so its Möbius divisor d is the same. The \(g_0,e,\delta,b\) tags are unchanged. The true individual root and neutral unit gates simply interchange. Also \((J_1,k)=(J_1',k)=1\), from the common true primitive pair and \(J_1'\equiv J_1\pmod{k}\). No independent selection of a new arithmetic row is needed.

The exact neutral determinant divided by \(e\) is
\[
       J_1t_2 f'-J_1't_1 f=kA_e,\qquad
       W=d t_1 f,\quad W'=d t_2 f'.
\]
The valid progression \(f=f_a+t_2J_1 j\) (with signed step) has
\[
  f'=f'_a+t_1J'_1j,\qquad
  f'_a=(J_1't_1 f_a+kA_e)/(t_2J_1)\in\mathbb Z .
\]
The reversed progression has exactly the same integer j parameter. Choosing a different canonical residue on the reversed side shifts j by an integer and leaves its individual Fourier mode unchanged, including for negative J or J′. At fixed j the original real weight is pulled back under the same affine change; it keeps the actual signed k-weight, real original phase and coefficient modes, with no claim that the two abstract arrays were equal or complex conjugates. Their two balanced address windows and real derivatives simply exchange; \(|J|,|J'|\asymp J_0,\ |W|,|W'|\asymp W_0\) and \(|k|\asymp G\) give the same uniform bounds. The Poisson prefactor in the integral over this common j has the same measure on both sides; using either individual W as normalized coordinate only makes the corresponding exact affine change.

For a fixed h the two original digit Fourier phases are the same CRT root modulo rs with its unchanged coefficient \(S\widehat{\mathscr W}(hS/(rs))/(rs)\). In the two canonical reciprocal expressions the respective real phases have the **same linear slope in j**, because \(W/J\) and \(W'/J'\) both have slope \(d t_1t_2/e\). The two constant products of real and arithmetic phases coincide at \(j=0\) by the exact original digit identity on the genuine integral progressions. Thus the full real integrands coincide after pullback for all real j, not just on the integers. Individual neutral Fourier frequency \(\ell\), with the signed progression convention, is therefore unchanged. Also \(\beta\) depends only on \(rs,\delta e\); \(L_\beta\) and
\[
  \Theta=d h b L_\beta t_1t_2+\ell rs,\qquad
  \Theta/(rs)=\ell-\ell_*
\]
are unchanged. This is the moment to impose \(t_1\mid\Theta,\ t_2\nmid\Theta\): it is now exactly the single **second-neutral** mark in the reversed labels. The true prime colors may exchange roles, but remain fixed true prime supports and require no smooth completion.

Reperform the third Poisson in the reversed orientation. Its new \(Q=s_{\rm new}t_{2,\rm new}|J_{1,\rm new}|\) and Fourier variable need not agree with the old ones. The corrected zero and the whole natural nonzero V bound for the single \(t_{2,\rm new}\)-mark apply, with the same original smooth tails and \(S A_b\) normalization. The latter has worst native exponent \(-.0167528046875\), prior to the independent zero comparison (which is also strictly paid). This proves exactly the stated **pre-third** single-mark term, and no assertion about a subband selected in one orientation after third Poisson.

[Exact reversed progression and rational digit-phase checker](check_478_uncut_common_two_address_third_reverse_mark.py).
