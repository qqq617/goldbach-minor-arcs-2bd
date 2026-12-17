# #478 widened address energy: signed small digit h on the actual neutral zero-Poisson arm

Work in the finite-root expression of the [full projective matching](2026-12-17-478-native-holo-uncut-common-two-address-projective.md) after separating its complete constant and infinity corrections, as in the [static-ray note](2026-12-17-478-native-holo-uncut-common-two-address-static-rays.md), but before imposing any static-ray mask. Scope: original weight two, unit physical b, formal \(d_{\rm phys}=E=1\), trivial terminal/no auxiliary and original Hecke divisor one. In the **new** two-Hecke chart fix \(\delta=b=1\), so \(A_b=A\). This pays the exact **neutral zero Poisson term** below, only for \(0<|h|\le A^{.006000}\) in the genuine digit Fourier expansion. It does not pay the other neutral Poisson modes, larger h, or a differently masked primitive energy.

## 1. Balanced actual smooth chart and cofactor identities

Use actual smooth dyads with
\[
 X_1\asymp S^3,\quad X_2\asymp G S^2,\quad Z_0\asymp1\ (Z\lesssim1),\quad
 W_0^2\asymp A G S,\quad J_0=W_0/S .
\]
The last relation follows from \(Z_0=\sqrt{A X_1X_2}/(S^2W_0)\). Use actual per-address smooth dyads \(|J|,|J'|\asymp J_0\), \(|W|,|W'|\asymp W_0\), and the genuine address shift \(j-i=\Delta k\) on \(|k|\asymp G\), with \(k\ne0\). Use smooth nonzero dyads \(|h_2|\asymp W_0/G\), \(|\varkappa|\asymp W_0/(SG)\). All signs are allowed consistent with the actual array. These are smooth pieces of the original arch; no replacement of the original Hankel test is made. Retain the arithmetic subfamily
\[
 (J,J')=1,\quad (J,k)=1,\quad (k,A)=1,\quad
 J'\equiv J\pmod{|k|},\qquad J'-J=k\varkappa .
\]
Here \(J=J(i),J'=J(j),W=W(i),W'=W(j)\) are the actual two address forms; \(W'-W=k h_2\), \(J W'-J'W=kA\). Calling the digit primes \(r,s\), and the actual neutral primes \(t_1,t_2\), use the finite digit roots \(x=-W/J\pmod r,\ x'=-W'/J'\pmod s\), with \(r\nmid J\), \(s\nmid J'\) and \(x_0\) their CRT root mod \(rs\). If working in the preprojective chart with the original two extra **unit** root gates, they also impose \(r\nmid W,s\nmid W'\). For this result use the full-projective finite-root expression after its whole constant/infinity corrections, which has no such extra W unit gate. One must not simply smooth a hard root-unit predicate at \(r,s\). The projective matching reduction justifies this finite-root choice with its own already paid constant and infinity-axis corrections.

For signed h let \(v\equiv h x_0\pmod{rs}\) be any integer lift and set
\[
   z=(vJ+hW)/r,\qquad z'=(vJ'+hW')/s,\qquad
   sJ z'-rJ' z=h k A.
\]
This gives the **exact** phase at fixed original labels
\[
 e_{rs}(h x_0)
   = e_{sJ}(-h k A\,\overline{r J'})
        e\!\left(-\frac{hW}{rsJ}\right),
\]
since \((sJ,rJ')=1\) exactly on this finite-root arithmetic subfamily with distinct r,s. Moduli with negative J are interpreted by \(e_{sJ}(x)=e(x/(sJ))\). This inversion does not split or truncate the h sums in W; the phase independent of W is exactly the displayed inverse fraction. The real exponential is a compact smooth mode in the normalized \(W,J,r,s,h\) variables, since \(|hW/(rsJ)|\ll |h|/S\). The genuine digit factor \(S\widehat W(hS/(rs))/(rs)\) has the same smooth normalization \(1/S\); the notation \(\widehat W\) here denotes the real band-limited test.

## 2. Exact neutral Poisson and its true zero mode

Keep the original neutral divisor weights \(t_1\mid W,\ t_2\mid W'\). They remain distinct, either directly or by one more independent two-color averaging on the neutral roles (probability \(1/4\) for prescribed different colors of distinct prime labels); the digit and neutral color classes were already disjoint. There is no continuous approximation of these primes. At fixed \(J,J',k\), one has
\[
 W'=(J'W+kA)/J,\quad
 h_2=A/J+\varkappa W/J,\quad
 \varkappa=(J'-J)/k.
\]
The congruence \(W'\equiv W(k)\) follows exactly from the determinant and \((J,k)=1,\ J'\equiv J(k)\), so the integers recovered by the neutral Poisson have the true address shift. Conversely they reconstruct the actual labels and address base; \(h_2\ne0\) by its smooth dyad. Since \((h_2,W)\mid A\) and \((k,A)=1\), open the original left/right common gcd \((h_2,W)=(h_2,W')\) by \(\sum_{d\mid A,\ d\mid W,W'}\mu(d)\). Here \(d\) is this divisor of A, not an original physical d. With \(W=d t_1 f,\ W'=d t_2 f'\), the exact remaining integer equation is
\[
       J t_2 f'-J't_1 f=kA/d .
\]
As true primes are units of \(kA\), the original neutral gates imply \(t_1\nmid J,\ t_2\nmid J'\); impose these exact individual masks before Poisson. With \((J,J')=1\) and distinct neutral primes, \((Jt_2,J't_1)=1\). Hence summing f is exactly a single arithmetic progression modulo \(t_2|J|\), with residue \(- (kA/d)\overline{t_1J'}\); f′ is the exact integral quotient. Neither neutral prime is erased.

The actual real weight in this sum is smooth on \(W\) scale \(W_0\), hence on f scale \(W_0/(d t_1)\). To check derivative costs before separating anything, substitute the above formulas for \(W',h_2,\varkappa\) into all actual arch weights. With variables normalized by \(W_0,J_0,W_0/G,W_0/(SG),G,S\) as appropriate, every occurrence of \(k A/(J W_0)\) and \(A/(J(W_0/G))\) is bounded with all normalized derivatives, because \(W_0^2\asymp A G S\) and \(|J|\asymp J_0,\ |k|\asymp G\). The two parent Poisson arguments are similarly bounded with derivatives by \(X_1/S^3\asymp1,\ X_2/(G S^2)\asymp1\). The smooth profiles come from the actual compact normalized arch functions and earlier absolutely summable modes; the right common address cutoff can originally be taken smooth and identically one on its true interaction support. The integer divisibilities, true prime color sets, \((J,k)=1\), \(J'\equiv J(k)\), coprimality, finite root gates, and f progression are all discrete conditions, not approximated smooth. Original outer enclosing Fourier apertures are inactive on these fixed compact internal dyads up to the already paid tails. There is no static-ray condition during this Poisson, nor a hard near-real restriction on an individual W hidden in the test.

Poisson in f is therefore exact before discarding any mode. Its **zero mode** is
\[
 \frac{W_0}{d\,t_1\,t_2\,|J|}\int_{\mathbb R}
               \mathscr F\big(w;\ \text{normalized actual other labels}\big)\,dw .
\]
Here \(\mathscr F\) contains the unchanged digit real phase \(e(-hW/(rsJ))\), digit real test and actual arch weights on the two addresses; factors outside the real test may be handled equivalently. The arithmetic progression residue disappears only in this zero mode, after it has been enforced exactly. Since \(J_0=W_0/S\), after extracting the digit \(1/S\) the displayed prefactor is \(1/(d S^2)\) times compact bounded ratios. Expand the smooth normalized integral in the real \(J/J_0,J'/J_0,r/S,s/S,t_1/S,t_2/S\) ratios. It has uniformly summable fixed derivative bounds as just checked (polynomial mode losses from earlier real expansions are absorbed by their fixed-order smoothness); the actual discrete prime sets and tags are unchanged. Now sum t1,t2 separately, each with its genuine normalized \(1/S\), signed mode weight, unit \(t_1\nmid J\) or \(t_2\nmid J'\), and exact separate color. Each resulting coefficient is \(O_*(1)\) in its own J variable. A harmonic \(\sum_{d\mid A}1/d\ll A^{o(1)}\) pays the d sum, without dropping the \(1/d\) from the real zero mode. This comparison handles actual h,k fixed signed values and the true normalized address kernel \(\widehat\Phi(k/G)/G\) with bounded \(\ell^1\) mass.

## 3. Signed bound on the short h neutral-zero arm

The remaining digit sum is now exactly of Kloosterman-fraction type with positive integers \(m=r|J'|\), \(n=s|J|\) of size \(N_*=O(W_0)\), multiplier \(\vartheta=\pm h k A\), and independent actual coefficient sequences once the \(J\equiv J'\pmod{|k|}\) residue has been fixed. For fixed signs the phase is \(e_n(\vartheta\overline m)\); the sign incorporates the two original signs of J,J′. The condition \((m,n)=1\) captures precisely \((J,J')=1,\ r\ne s,\ r\nmid J,\ s\nmid J'\) within the separated digit sums. The extra \((J,k)=1\) and the matching signed residue are imposed in the individual sequence supports. At a fixed m or n the arithmetic prime factorizations are divisor-bounded. Over all the matching residue classes Cauchy gives
\[
 \sum_a\|\alpha_a\|_2\|\beta_{\pm a}\|_2
 \le
 (\sum_a\|\alpha_a\|_2^2\sum_a\|\beta_a\|_2^2)^{1/2}
 \ll_* N_* .
\]
There is no \(|k|\) tax or appeal to equidistribution of the prime coefficients.

Apply [Pascadi, *Sums of Kloosterman fractions and applications*, Corollary 4.9](https://arxiv.org/html/2611.34917#S4): for arbitrary coefficients on positive integers up to \(N_*\), any nonzero integer \(\vartheta\) and \((m,n)=1\), its bound after the two coefficient norms is
\[
 N_*^{1+o(1)}
 \left(N_*^{-1/12}
           +|\vartheta|^{1/32} N_*^{-1/8}
           +|\vartheta|^{1/2}N_*^{-1}\right).
\]
No small-\(\vartheta\), prime-level, Ramanujan, or common level-spectrum hypothesis is added. The case \(h=0\) is absent by the exact u discrepancy; \(k\ne0\) is the disjoint address shift and all \(\vartheta\ne0\). Combine the norms and sum \(|h|\le H^\flat=A^{.006000}\) absolutely **after** this actual signed estimate. Let \(\beta=.006000\), \(g=\log_A G\), \(\omega=\log_A W_0=(1+g+\sigma)/2+o(1)\). Relative to the true widened energy scale \(S W_0B_\varkappa\asymp S A\) (also \(P=O(1)\) here), the three exponents are
\[
 g+\beta-\omega/12,\qquad
 g+\beta-\omega/8+(1+g+\beta)/32,\qquad
 g+\beta-\omega+(1+g+\beta)/2.
\]
Over the actual independent 64 original corners and the endpoints \(f_g-.001000\le g\le f_g\) the maxima in units of \(10^{-6}\) are \(-176941/12,\ -221529/32,\ -73153/2\). They are all strictly negative. Even Cauchy-pairing this error with the other full trivial widened norm costs at most the conservative common .001492 before applying half that saving, leaving strict exponent \(-126041/(64\cdot10^6)\). The hard cutoff on the small digit **frequency h** is independent of the neutral f smoothness; it occurs within this valid exact nonzero-frequency expression. The claim is only the neutral zero arm with those actual source conditions. In particular the remaining nonzero neutral modes carry both signed prime tags and their actual second fraction, and are not estimated by this argument.

[Exact cofactor, progression, and corner checker](check_478_uncut_common_two_address_neutral_zero.py).
