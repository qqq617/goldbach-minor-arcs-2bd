# #478 corrected c>1, u=1: signed principal exterior character in the genuine high third spectrum

Use only the [corrected full-period third Poisson](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md), in its actual \(u=(c,J_1)=1\) arm; here c may be \(>1\). Retain the original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one, no auxiliary/trivial terminal, same balanced smooth dyads, true \(\delta b<A^{.002000}\), opened internal d and genuine \(e,c,g_0=ec\), four distinct actual true prime labels, and both nonzero original h and shifted \(\ell\). This pays a **principal exterior character projection** defined below, with the genuine gates \((\nu,c)=1\) and \(t_1,t_2\nmid\Theta^\sharp\). It does not pay nonprincipal characters, \(u>1\) high frequencies, or the broad unmarked high pair. No unproved nontrivial-nebentypus bound is used.

## 1. Exact α integration and exterior residue

Keep \(Q=s t_2|J_1|,\ D=r t_1,\ L=rs t_1t_2,\ \varsigma=\operatorname{sgn}(J_1)\), \(A_e=A_b/(de)\), \(k=c k_0\), \(\varkappa=e(\alpha+c n)\), \(a=J_1+k_0\alpha\). At fixed α unit modulo c let \(\gamma=\overline{\alpha t_1t_2}\pmod c\) as in the exact lift, and carry the corrected linear term \(B_0=\varsigma s t_2\ell\gamma K_0\). Before broadening the modulus \(u=1\) and \((k_0,J_1)=1\) give \((Q,k)=1\). The one complete Kloosterman from (1) of the corrected note is literally
\[
 e_Q(\bar k(B_0-\nu a))\,S_Q(\nu\bar k,A_0-B_0\bar k a).
\]
Scale the first argument by the unit to get
\[
 S_Q(\nu,-\varsigma A_e\Theta^\sharp\overline{D c^2}),
   \qquad \Theta^\sharp=c\,d h b L_\beta t_1t_2+\ell rs.
\]
For the second argument calculation use \(c L_\alpha+\gamma\alpha t_1t_2=1\) and \(\bar k a=\bar k J_1+\alpha\bar c\pmod Q\); the former \(\bar k J_1\) component is annihilated by the \(s t_2\) factor of \(B_0\). This keeps the true \(\Theta^\sharp\) **independent of α**. It is nonzero and a unit at r and s from the original h units.

In the exterior \(e_Q(\bar k(B_0-\nu a))\) keep the factor \(e_{s t_2}(-\varsigma\nu\bar k)\) independent of J₁. Additive reciprocity in the remaining \(B_0\) factor together with the original \(e(-\ell\gamma A_e/(cJ_1))\) gives \(e_c(-\ell\gamma A_e\overline{J_1})\) (valid for both signed J₁). Reciprocity in \(e_Q(-\nu\alpha\bar c)\) gives \(e_c(\varsigma\nu\alpha\overline{s t_2}\,\overline{J_1})e(-\nu\alpha/(cQ))\). In the true n Fourier integral change \(n+\alpha/c=\varkappa/(ec)\), which is precisely its existing normalized \(\varkappa\)-coordinate, not a broadening of n. Its positive phase \(e(\nu\alpha/(cQ))\) cancels the latter real factor **exactly**, even when it individually has large derivatives. The remaining exterior is
\[
       e_c\big((a_0\alpha+b_0/\alpha)\overline{J_1}\big),\qquad
       a_0=\varsigma\nu\,\overline{s t_2}\pmod c,\quad
       b_0=-\ell A_e\,\overline{t_1t_2}\pmod c .
\]
All arithmetic inverses here are at fixed legitimate moduli. Terms \(c=1\) use the ordinary zero residue convention.

The two genuine real Poisson integrations now have no other dependence on α. Their neutral phase retains the exact shifted label \(\ell\), with
\[
       \Theta^\sharp/(rs)=\ell-\ell_*,
       \qquad \ell_*=(d t_1t_2 h b/(\delta e))(\beta-1/(rs)).
\]
Thus the normalized true numerator variable is \(e\Theta^\sharp/(dS^3)\), exactly as in the nonclean c=1 comparison. The \(\varkappa\) integration, original balanced compact arch, actual prime weights and earlier real modes are otherwise unchanged. The true \(\ell\ne0\) and h unit gates are exterior integer selectors. All actual \((\alpha,c)=1\) classes are present: the definition of e is this condition, and after it the actual right primitive pair and right prime gates were already enforced by \((J'_1,Q)=1\) inside the completed kernel; there is no α-dependent extra hard aperture after the change back to \(\varkappa\).

We may consequently sum α first, and on \(J_1\) units modulo c project the resulting exterior function onto its principal multiplicative character. The exact coefficient is
\[
 b_{\rm pr}(a_0,b_0)=\frac1{\varphi(c)}
      \sum_{\alpha,t\bmod c}^{*} e_c(a_0\alpha t+b_0 t/\alpha)
   =\frac1{\varphi(c)}
      \sum_{\psi^2=1}\tau_c(\psi,a_0)\tau_c(\psi,b_0),
\]
where \(\tau_c(\psi,u)=\sum_x^*\psi(x)e_c(ux)\). For the second identity set \(u=\alpha t,\ v=t/\alpha\); the number of lifts is the number of square roots of \(uv\), equal to \(\sum_{\psi^2=1}\psi(uv)\). This projection is made in the exact finite residue expansion, not by selecting \(\alpha=0\), replacing a complex phase by its mean in an original real variable, or assuming other χ negligible.

The genuine \((\nu,c)=1\) ensures a₀ is a unit; no condition on b₀ is needed. If \(\psi\) has primitive conductor \(d_\psi\mid c\), then \(|\tau_c(\psi,a_0)|\le\sqrt{d_\psi}\) for a unit \(a_0\) (and vanishes unless the omitted squarefree-prime conditions pass), while for any integer \(b_0\),
\[
 |\tau_c(\psi,b_0)|\ll \tau(c)(c/d_\psi)\sqrt{d_\psi}.
\]
These follow by opening the missing-prime unit condition and completing the primitive sum: the \(j\)-arm requires \((c/(j d_\psi))\mid b_0\), and carries that factor times a primitive Gauss sum of modulus \(d_\psi\). In the a₀-unit sum only the factor 1 case can survive. Since \(c/\varphi(c)\) and the number of quadratic characters are subpower, \(b_{\rm pr}\ll_*\!1\), with **no cost c**. This joint arithmetic coefficient depends on both true exterior integers \(\nu,\Theta^\sharp\) through \(\ell\); no separability is asserted or needed in its \(\ell^2\) estimate.

## 2. Literal untwisted cusp and weighted comparison

Open primes dividing k **outside** c by Möbius only after the rescaling above; write \(d_k\mid k_{\mathrm{outside}\ c}\) for those divisors. The original \((J_1,c)=1\) is exactly \((Q,c)=1\) and stays as a geometric unit condition; the two opposite true prime units give \((Q,D)=1\). Thus the whole genuine artificial modulus set is \(s t_2d_k\mid Q,\ (Q,Dc^2)=1\). By [Pascadi Lemma B](https://arxiv.org/html/2404.04239#S3.SS2) this is exactly the principal-character cusp pair \(\infty,1/(s t_2d_k)\) at full level \(q'=Lc^2d_k\), exact divisor \(D c^2\). The nonsquarefree primes of c cause no difficulty in this principal-character identity; both normalized cusp parameters are \(1/q'\), and there is no cusp diagonal. Neither inverse of k at an artificial d_k prime nor a nonprincipal character is required. The geodesic modulus \(Q c\sqrt D\) gives
\[
       Z^2\asymp(e/d)\,VT/(GS^5),\qquad T\asymp|\Theta^\sharp|.
\]
Here \(Q\asymp S^2J_0/(ec)\); c cancels both from the literal scale Z and from the product of the original third \(L_n\asymp J_0/(Gec)\) and cusp conversion \(c\sqrt D\). With the unchanged \(e/(dS^2)\) digit-neutral coefficient, the true scalar before the norm is \(J_0/(dGS)\). There is no additional α count after its exact mean. The k, d, e, c and Hecke tag choices keep their genuine harmonic/divisor costs. Normalized real and log Fourier separation pays the literal test as in the already proved nonclean c=1 note, using compact \(\Theta^\sharp/(dS^3/e)\), not raw \(\ell\).

At the actual \(B=|\Theta^\sharp|_{q'^\infty}\), extract the same ramified fixed index \(M=A_e B/a\) in the two outside-level Hecke joins. The unmarked gate and genuine r,s units give \((B,rs)=1\), and all four actual prime slots are units of M. Thus
\[
 (q',M)\le c^2d_k,\quad
 \sqrt{(q',M)M}/q'\le \sqrt{A_e B}/L,\quad
 q'^2/((q',M)M)\ge L^2/(A_e B).
\]
The full q′-supported \(B\)-list is subpower, including powers of primes of c. The actual injective numerator map \((h,\ell)\mapsto\Theta^\sharp\) has the same count \(\min(T/B,H_\flat(1+T/(BS^2)))\). The genuine \((\nu,c)=1\) restriction and bounded *joint* coefficient \(b_{\rm pr}\) survive both Hecke joins; for each \(a,j\) divisor packing at the merged index still bounds its \(\ell^2\) norm by divisor-level times \(\sqrt{V/j}\) times the actual restricted numerator norm. This follows by pointwise absolute bound after squaring within the packed index, not a separation of \(b_{\rm pr}\). Summing j by the same Cauchy/divisor bound yields \(\sqrt{V M_\Theta}\), merged length at most \(VT/B\), and level q′ only improves the product-length sieve. The two canonical cusps allow diagonalization outside q′, even for nonsquarefree full spectral bases; for principal-character Eisenstein series any induced character-pair with trivial central character has real unramified Hecke eigenvalues, and the usual normalized cusp trace and sieve apply (cf. [Young §§4 and 8](https://arxiv.org/pdf/1710.03624)). Thus use exactly the unweighted and fixed-index exceptional components of [Pascadi Proposition E and Lemmas D/G/H](https://arxiv.org/html/2404.04239#S3) at the **actual** q′, not a claim about a twisted trace.

Consequently the exact preceding nonclean c=1 unmarked exponent program applies with no new cost: \(T\) there is now the true \(|\Theta^\sharp|\) dyad and the normalized effective cap is \(T_*=eT/d\). The original .001492 debt is counted once. In this true principal spectral projection for \(u=1,(\nu,c)=1\) the following hold:
* all h, full effective numerator, \(0<V\le A^{.213700}\): \(-.00022825\) native;
* \(H_\flat\le A^{.006000}\), full effective numerator, \(0<V\le A^{.284400}\): \(-.0002895\);
* all h, natural V, \(T_*\le A^{.332800}\): \(-.00071775\);
* \(H_\flat\le A^{.006000}\), natural V, \(T_*\le A^{.404500}\): \(-.0002815\).

For these exact corners see the [nonclean c=1 checker](check_478_uncut_common_two_address_third_c1_nonclean.py), rows one, two, four and five (only its unmarked case is invoked). The statement neither relies on nor estimates the other χ in the finite expansion; the general \(c>1\) high spectrum remains open.

[Exact corrected rescaling, reciprocal signs, and α-principal Gauss-product checker](check_478_uncut_common_two_address_third_c_gt1_principal.py).
