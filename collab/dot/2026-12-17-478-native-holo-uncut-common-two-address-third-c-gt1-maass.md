# #478 u=1 lift: genuine Maaß fixed-index scopes for all even exterior characters

Continue the [corrected \(c>1,\ u=1\) α-summed chart](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-principal.md) and its [all-even-character full cusp normalization](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-holo-cont.md). Keep the same original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one, no auxiliary/trivial terminal, balanced smooth dyads, h and shifted \(\ell\) nonzero. Keep the true \((\nu,c)=1\) and the genuine numerator **neutral-unmarked** gates \(t_1,t_2\nmid\Theta^\sharp\). This Maaß estimate does **not** require \((A,k)=1\). It is an actual bound for the regular and exceptional Maaß pieces of all exterior characters in the specified ranges, not an all-frequency or \(u>1\) claim.

## 1. Same genuine exterior coefficients, twisted cusp normalization

For clarity the exact α-sum has only characters \(\chi=\psi^2\) and coefficients
\(\tau_c(\psi,a_0)\tau_c(\psi,b_0)/\varphi(c)\) with \(a_0=\varsigma\nu\overline{s t_2}\) a unit. Each is bounded \(O_*(1)\) and there are at most c terms. The two real hats and normalized tests are unchanged: \(T_*=eT/d,\ T\asymp|\Theta^\sharp|,\ Z^2\asymp\mathcal B T_*/S^3,\ \mathcal B=V/(GS^2)\). The genuine geodesic modulus \(Q\sqrt{D c^2}\) and all artificial \(Q\) gates from the corrected rescaling are those of the exact level \(q'=L c^2 d_k\). In the canonical scaling \(W_R\) with \(R=Dc^2,\ B_0=s t_2 d_k,\ R B_0=q'\), the reconstructed lower-right entry is \(Q/B_0\pmod c\). Both cusps are singular, \(\mu=1/q'\), and the signed χ multiplier and outside phase are exactly those in the holomorphic/continuous note. There is no extra χ of the summed Kloosterman unit. The original signed h and shifted \(\ell\) and all exterior arithmetic gates are fixed scalar coefficient restrictions during the normalized real mode separation. No further derivative or late restriction of the literal cusp arch is used.

## 2. Exact nebentypus and both outside-level Hecke joins

At infinity use the normalized Fourier coefficient \(R_\infty(n)\) in [Drappeau (4.17), (4.19)](https://arxiv.org/pdf/1504.05549#page=12), i.e. the \(\sqrt{|n|}\) normalization, with the associated \(\cosh\) spectral weight. At \(\mathfrak b=W_R\infty\) this is the coefficient of \(f|W_R\) at infinity. We need its outside-level Hecke eigenvalue in the actual character, not a trivial-character commutation. For \(l\) prime to \(q'\), the standard normalized \(T_l^\chi\) double coset is weighted by \(\chi(a)\) for upper-left entry a of the determinant-l integer matrix in \(\Delta_l\). The normalized \(W_R\) conjugates \(\Delta_l\) bijectively and interchanges a and d modulo c. To check directly, \(W_R=(R,-b;B_0R,Rr_0)/\sqrt R\), \(Rr_0+B_0b=1\); for \(\gamma=\begin{pmatrix}a&b'\\q' c'&d\end{pmatrix}\), the conjugate is integral with lower-left multiple \(q'\), and its upper-left modulo c is \(B_0 b\,d\equiv d\), its lower-right is \(B_0 b\,a\equiv a\). The same conjugation on determinant-one matrices shows the character at \(f|W_R\) is \(\overline\chi\). Since \(a d\equiv l\pmod c\), the Hecke weighting transforms by the **precise** factor \(\overline\chi(l)\). Thus
\[
          \lambda_{f|W_R}(l)=\overline\chi(l)\lambda_f(l)
                           =\overline{\lambda_f(l)},
\]
the last equality from the normalized Hecke adjoint \((T_l^\chi)^*=\overline\chi(l)T_l^\chi\). These exact identities also act on oldspaces, since the correspondence argument is at the actual q′ and does not require primitive newforms.

Put \(B=|\Theta^\sharp|_{q'^\infty}\), \(\theta_0=|\Theta^\sharp|/B\). At infinity inverse Hecke gives
\[
 R_\infty(A_e|\Theta^\sharp|)
       =\sum_{a\mid(A_e,\theta_0)}
           \mu(a)\chi(a)\,R_\infty(A_eB/a)\lambda_f(\theta_0/a).
\]
Only prime-to-\(q'\) factors are moved. In the same/opposite-sign trace the appropriate conjugate left \(\lambda_f\) is the right eigenvalue above, so the right join is
\[
   \lambda_{f|W_R}(\theta_0/a)\,R_{\mathfrak b}(\pm|\nu|)
       =\sum_{j\mid(\theta_0/a,|\nu|)}
          \overline\chi(j)\,
             R_{\mathfrak b}\!\left(\frac{\pm|\nu|\theta_0}{a j^2}\right).
\]
Equivalently one may take complex conjugates of both column identities if writing the dual pairing; the scalar factors in a,j are fixed unit characters. In Drappeau (4.17) and (4.19) the **left** coefficient is conjugated in both formulas and the right coefficient is respectively positive or negative. Thus the right join uses precisely the displayed \(\lambda_{f|W_R}\), including on the exception. There is no claim about Hecke at q′-ramified primes.

On the actual B slice, \(\Theta^\sharp\) is unit at r and s and the neutral gates make it unit at \(t_1,t_2\); thus B is supported on \(c d_k\) and coprime to rs. The actual numerator count is
\(M_\Theta\ll_*\min(T/B,H_\flat(1+T/(BS^2)))\).
The map of \((h,\ell)\) to its signed numerator is injective for the true h aperture; the fixed-h progression at fixed B has step \(B r s\). As in the principal comparison the true packed coefficient per \(a,j\) has divisor-bounded multiplicity and sum of norms over j gives \(\ll_*\sqrt{V M_\Theta}\) by the actual \(V/j\) nonzero count and divisor Cauchy. Its length is at most \(VT/(B a j^2)\). The real modes and the \(\psi\)-Gauss coefficient stay on the actual original indices, including when the index is divided by a or j. All q′-supported B choices cost subpower by Rankin, without using a worst B on both occupancy terms.

## 3. Actual twisted fixed-index theorem and all Maaß pieces

Use [Topaçoğulları, *On a certain additive divisor problem*, Theorem 2.6 and Lemmas 2.7/2.9](https://arxiv.org/pdf/1512.05770#page=9), with the actual primitive character modulus \(q_0=\operatorname{cond}(\chi)\mid c\), at the actual singular cusps of exact \(\mu=1/q'\). These lemmas explicitly allow nebentypus and give the normalized fixed-index regular loss
\[
     1+\frac{\sqrt{c(q',M)M}}{q'},\qquad M=A_eB/a,
\]
and exceptional weight \(X_0^{4\theta_j}\) in the fixed **square**, with \(X_0=q'/\sqrt{c(q',M)M}\). If \(X_0\ge1\) take a fixed multiple of \(X_0\) in Lemma 2.9; otherwise use the unweighted exceptional norm already included in Lemma 2.7 (or the \(Y=1\) estimate in its proof). The Dirichlet-coefficient and height conventions agree with the \(\sqrt{|n|}\rho\) and \(\cosh\) measures in Drappeau (4.17), (4.19). At a fixed normalized real test, Drappeau Lemma 4.4 bounds regular transforms by \(O_*(K^{-3})\) in high real height (with \(1+Z^{3/2}\) absorbed using the actual \(Z\ll A^{O(\varepsilon)}\)); the two height norm factors grow as \(K^2\). Bounded real height includes its even \(t=0\) limit. The exceptional test is \(O_*(\max(1,Z^{-2\theta_j}))\). Cauchy puts the entire compensation from the allowed fixed square on that fixed coefficient, and the other cusp uses the true length sieve including the exceptional forms unweighted. No pointwise \(A^{7/64}\) is inserted as a Hecke loss.

Because \((q',M)\le c^2 d_k\) on the unmarked L-unit gate, \(q'=L c^2 d_k\), and no condition on \(A_e\) at \(c d_k\) was assumed, the two column factors are first bounded with their actual conductor by \((1+\sqrt{q_0A_e B}/(cL))^{1/2}\) and \((1+\sqrt{q_0}VT/(B L c^2))^{1/2}\). Only now enlarge \(q_0\le c\) to get
\[
  \left(1+\frac{\sqrt{A_e B}}{L\sqrt c}\right)^{1/2},\qquad
  \left(1+\frac{VT}{B L c^{3/2}}\right)^{1/2}.
\]
The first follows from the true ramified numerator in the fixed theorem, and the second from the \(\sqrt{q_0}\) factor in the Dirichlet large sieve. The exceptional overhead at the true conductor is at most \(\max(1,q_0 A_bB/(c^2e^2\mathcal B T S^5))^{7/64}\). Again using \(q_0\le c\) gives
\[
              \max\left(1,\frac{A_b B}{c e^2\mathcal B T S^5}\right)^{7/64},
\]
because \(X_0^2\gg c L^2/(A_eB)\) and the true \(Z^2\) is unchanged by the c-lift. This bound remains safe when using the unweighted first coefficient at \(X_0<1\). All selected characters are even; no odd-weight Maaß transform or assertion about exceptional forms with an arbitrary nonsingular cusp is used.

## 4. Native exponent ledger and scopes

The actual scalar remains \(J_0/(dGS)\), relative scale \(SA_b\), and the c exterior characters are charged after the signed estimates. Let \(z=\log_A c,\ \xi=\log_A(T/B),\ u_B=\log_A B,\ H=\log_A H_\flat,\ \sigma=\log_A S,\ v=\log_A V,\ g=\log_A G,\ \beta_V=v-g-2\sigma,\ \chi_0=\log_A(\delta b)\). Also use \(\mathfrak d=\log_A d,\ \mathfrak e=\log_A e\). The relative exponent from the actual factors is
\[
 \begin{split}
 z-\mathfrak d+\tfrac12\big[5\sigma-1+\chi_0+\beta_V
   +\min(\xi,H+(\xi-2\sigma)_+)
   +(v+\xi-4\sigma-\tfrac32 z)_+\\
   {}+(\tfrac12(1-\chi_0-\mathfrak d-\mathfrak e+u_B)-4\sigma-\tfrac12 z)_+\big]
 +\tfrac7{64}(1-\chi_0-2\mathfrak e-\beta_V-\xi-5\sigma-z)_+ .
 \end{split}
\]
If \(t_*=\log_A(eT/d)\le T_{\max}\), use \(u_B\le T_{\max}+\mathfrak d-\mathfrak e-\xi\) in the adverse fixed-index term; \(\mathfrak d\) cancels there exactly. The same earlier d/e ledger now reduces the check to \(\mathfrak d=\mathfrak e=0,\ u_B=T_{\max}-\xi,\ 0\le\xi\le T_{\max}\): the two occupancy/product terms only grow 1-Lipschitz in \(\xi\), their total is paid by the outside \(d^{-1}\), and both spectral-index terms favor increasing \(\xi\) or \(\mathfrak e\). The expression is convex in \(\xi\) on each side of \(H\), and in \(z\in[0,g]\) since \(c\mid k\) and \(|k|\asymp G\). Thus check \(\xi=0,H,T_{\max}\), \(z=0,g\), the v endpoints, true six box coordinates, G slack and \(\chi_0\) endpoints. All actual dyadic constants and natural Fourier tails are within fixed arbitrarily small slack. The original native mixed debt .001492 is counted once after halving the relative gain.

| h aperture | V cap | effective \(T_*\) cap | worst native |
|---|---|---|---:|
| all | natural V | \(A^{.326700}\) | \(-.000236375\) |
| \(A^{.006000}\) | natural V | \(A^{.393000}\) | \(-.002500125\) |
| all | \(A^{.205000}\) | full | \(-.001179375\) |
| \(A^{.006000}\) | \(A^{.270000}\) | full | \(-.004090625\) |

These are Maaß scopes on the fixed actual \(u=1,\ (\nu,c)=1\) neutral-unmarked weighted sum over even exterior characters. Combining with the prior holomorphic/continuous on their common scopes requires **their own** \((A,k)=1\) gate; we do not assert an all-spectrum closure outside that intersection. Dense top regimes and high \(u>1\) remain open.

[Exact twisted Hecke conjugation and rational corner checker](check_478_uncut_common_two_address_third_c_gt1_maass.py).
