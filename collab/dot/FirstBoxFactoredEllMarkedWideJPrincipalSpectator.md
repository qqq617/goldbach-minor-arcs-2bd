# Wide marked waves with a principal spectator q-dilation

In the [short-centered marked two-table comparison](FirstBoxFactoredEllMarkedCenteredWaves.md), decompose each actual spectator into its q-dilation principal and nonprincipal factors after separating the true reciprocity phase. The full wide-j contribution with at least one principal spectator is small in the same positive marked two-table comparison. One-principal terms use a signed q,j average at the actual shared projective coordinate \(\theta/w\), followed by the two-prime projective large sieve. Both spectators nonprincipal remains open. This is not a prior primal-\(\delta\), dual-a, bandlimited or isolated spectral mask.

Keep \(w\asymp W=N/g\), \(g\le A^{.00275}\), \(Q=S/b\), \(c=qw\), \(L=S/K\), \(T=QWL\), \(J_0=J/G\), and the true \(w\)-unit x lift. Take a signed nonzero j-band at scale \(J_1\ll_*L\) (including every genuine wide band), with \(\theta=x_0+ck\), \(\theta-cj=x_0+c(k-j)\), both nonzero as integers because they equal the same w-unit residue. Write \(P_w(\theta)=|N_w(\theta)|^2\) on that original w-unit coordinate and zero elsewhere. The two original active primes r,r′ and the two original spectator primes p,p′ are distinct within each color; the colors themselves are disjoint. Keep fixed A,b right-prime exclusions throughout.

## 1. Exact projections and real modes

For either spectator prime the true phase on the same integer lift is
\[
 e_{qw}(u\theta\bar p)
   = e_p(-u\theta\overline{q w})\,e(u\theta/(pqw)).
\]
Writing \(t_0=\theta/(cL)\), the real factor has parameter \((u/K)(S/p)t_0\), bounded on the main test. Separate it first by Fourier inversion in \(t_0\) on smooth compact dyads, including both signs. The resulting smooth digit caps \(\psi_p^*(u/K)\) at each mode have integrable seminorm envelopes and actual u support. At this fixed mode let \(s=\theta\bar w\bmod p\). The bare factor \(f_p(q^{-1}s)\), \(f_p(s)=\sum_{u\ne0}\psi_p^*(u/K)e_p(-us)\), has genuine q-unit average
\[
 m_p(s)=
 \begin{cases}
 m_{p,0}=\sum_{u\ne0}\psi_p^*(u/K),&s=0,\\
 -m_{p,0}/(p-1),&s\ne0.
 \end{cases}
\]
In particular the principal factor is independent of q at each unit q: it is large only at the literal \(p\mid\theta\), and constant on the nonzero theta orbit. Both \(m_p\) and \(f_p\) have zero additive mean over \(s\bmod p\). The centered \(f_p^\circ=f_p-m_p\) vanishes at \(s=0\); on \(U_p\) it has only nonprincipal multiplicative characters and normalized square mean \(O_*(K)\). Its value at projective infinity is defined to be zero. The same statements apply to the conjugated spectator factor. With the actual \(p\nmid c\) gates,
\[
 \sum_p|m_p(\theta\bar w)|\ll_* K,\qquad
 \sum_p|f_p^\circ(\theta\overline{q w})|\ll_* S .
\]
The former uses the divisor-level number of true p dividing the **nonzero** integer theta, and the latter follows by the pointwise bare Poisson prime bound on each nonzero \(c\)-residue (and the just-bounded principal parts). All estimates are uniform on polynomial-size signed real lifts; original Schwartz tails handle larger lifts.

For the real separation in the active factors, first expand the actual \(\hat\psi_r(-S t_0/r)\) and \(\overline{\hat\psi_{r'}(-S(t_0-j/L)/r')}\) in \(t_0,j/J_1\), with smooth cutoff on relevant real dyads. Because \(J_1/L\) is bounded up to the summable Schwartz tails, normalized derivatives are uniformly integrable after mode separation. This leaves per-prime factors independent of \(q,j,\theta,w\) and common scalar real modes. Combine these modes with the separated spectator real factors. On each common piece
\[
 t_0=(\theta/T)/((q/Q)(w/W)),
\]
a smooth function of bounded real coordinates on the actual q and w dyads. Compact real Fourier inversion in \(\theta/T,q/Q,w/W,j/J_1\) separates the remaining common amplitude into independent smooth q and j weights \(U(q),V(j)\) and bounded \(\theta,w\) modes. All fixed original gradient modes merely enter these seminorms. The exterior hat normalization and two K fronts are retained. Dyadic tails allow sufficiently small power expansion of the rectangles, summed with arbitrary rapid decay. For a literal wide-j endpoint, leave the fixed endpoint in the j interval rather than differentiating it: the j argument below only uses finite interval counting and Parseval. The GRH bound is on the genuinely smooth q weight.

## 2. Signed estimate with exactly one principal spectator

Let p′ be principal, p nonprincipal. Temporarily extend r,r′ and p,p′ to independent within-color sums and remove the q-gates only of the detached r and p′ factors. Section 3 accounts for these precise restorations; the remaining \(q\)-unit gates at \(r',p\) stay in the q weight. After separation, the detached active r sum at fixed \((\theta,w)\) is \(O_*(1)\) by the divisor+harmonic bound on \(1_{r\mid\theta}-1/r\). The detached principal p′ sum is \(O_*(K)\) from §1 and independent of q,j. Thus after retaining \(K^2\) from the two active waves the signed core involves the following primitive local function of the actual \(\theta/w\) direction. Its finite coordinates are \(\alpha=\theta\bar w\bmod r'\) and \(s=\theta\bar w\bmod p\):
\[
 T_{r'p}(\alpha,s)=
 \sum_{\substack{q,j\\(q,r'p)=1}}
 U(q)V(j)\left(1_{qj\equiv\alpha\ (r')}-1/r'\right)f_p^\circ(q^{-1}s).
\]
This is separately zero mean on both projective coordinates, with value zero whenever either is infinity. At r′ this is exact finite incidence and its \(1/r'\) subtraction; at p it follows from the nonprincipal q-dilation projection. Each right prime exceeds the actual w so no invalid local inverse is introduced.

For a nonprincipal p-character \(\chi\) of \(f_p^\circ\), let
\[
 A_{\chi,\omega}=\sum_q U(q)\bar\chi(q)\omega(q),\qquad
 B_\omega=\sum_j V(j)\omega(j),\qquad \omega\bmod r'.
\]
Characters impose the q-gates at p and r′. If a fixed original q-A gate is retained (it may already be positively enlarged in the marked norm), use its exact divisor separation in \(A_{\chi,\omega}\); induced Euler exclusions similarly cause only subpower costs. The q primitive conductor has its nonprincipal p component even when \(\omega=1\). Thus under Dirichlet GRH, \(A_{\chi,\omega}\ll_*\sqrt Q\) by conductor-uniform smooth Mellin, with no q principal pole. All j are nonzero and \(|j|\ll_*L\ll r'\), after summing negligible larger tails, so \(\sum_\omega|B_\omega|^2\ll r'J_1\) by signed finite Parseval (bounded repeats per residue).

For \(\alpha\in U_{r'}\) the exact multiplier is
\[
 \Lambda_\chi(\alpha)=\frac{1}{r'-1}
       \sum_\omega\bar\omega(\alpha) A_{\chi,\omega}B_\omega
                       -A_{\chi,1}B_1/r'.
\]
The normalized square mean over these alpha is \(O_*(Q J_1/r')\) by orthogonality, also for the last term since \(J_1\ll_*r'\). At \(\alpha=0\), the true q,j units forbid the hit and the multiplier is the last term alone, contributing \(O_*(QJ_1^2/r'^3)\) to the full normalized mean. At infinity its value is zero. Next use complete normalized Parseval in s on the actual local p coefficients. This gives the required **joint** energy
\[
                        E_{r'p}(T_{r'p})\ll_* K Q J_1/r',
\]
where \(E\) is normalized by \((r'+1)(p+1)\). No pointwise assertion of an independent alpha density on sparse left samples is made.

Apply [#571](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) for squarefree primitive components to these functions of the **actual** primitive direction \((\theta,w)\) with \(|\theta|\ll_*T,\ w\asymp W\). Use the determinant-one real ellipse \(\operatorname{diag}(\sqrt{W/T},\sqrt{T/W})\), radius \(O_*(\sqrt{TW})\), and the sieve's positive weight bounded below on the rectangle. Actual w>0 fixes signs up to bounded multiplicity. The distinct color roles identify the pair from its product. Thus \(TW=QW^2L\ll S^4\), \(\sum_{r',p} E(T_{r'p})\ll_*S^2 K QJ_1/S\), and
\[
 \Big\|\sum_{r',p} T_{r'p}(\theta/w)\Big\|_{2,\theta,w}\ll_* S^3\sqrt Q
\]
by \(K L=S,\ J_1\ll_*L\). This retains primitive actual rows rather than completing independent profinite sources. The original left density on this same rectangle satisfies \(\|P_w(\theta)\|_2^2\ll_*T WJ_0^3\): there are \(O(1+T/w)\) lift repetitions and \(\sum_{x\bmod w}^{*}|N_w(x)|^4\ll_*wJ_0^3\) by the true left Parseval and its pointwise \(J_0\) estimate.

Cauchy with these two norms, \(K^2\) from the active waves and \(K\) from the detached principal sum gives
\[
 \ll_* K^3 (TW J_0^3)^{1/2} S^3\sqrt Q .
\]
Relative to the natural marked squared target \(Q^2W^2J_0(SK)^2\) this is \(O_*(b\sqrt{S K J_0}/W)\), of worst exponent \(-.0415725\): use \(K\le H,\ J_0\le F,\ FH=N^2S^2/A\), so the exponent is at most \(\log_A b+1.5\sigma-.5+\log_A g\). The same proof works when the spectator principal and conjugate roles are switched. The q and j summations were signed and occur before the projective norms; this is not a fixed-prime absolute estimate.

## 3. Exact restoration and both-principal contribution

Use the following ordered extension. First allow equalities r=r′ and p=p′ while retaining all original prime gates and use finite inclusion–exclusion over these equalities. Then allow \(q\) to be nonunit only at the detached r or p′ in the factored main term and subtract these two forbidden inputs. Both detached forbidden events cannot hold simultaneously since \(q\ll S\) and the colors are disjoint. If a detached label is equal to its retained one, the retained gate already forbids the corresponding ghost. The extensions only introduce algebraic \(1_{r\mid\theta}-1/r\) or \(m_{p'}(\theta\bar w)\), never a false inverse of q at the missing gate. At each true x residue, absolute summation of both active lift indices (the same k line and its translated copy) costs \(O_*(S^2)\), including \(K^2\) fronts and the genuine harmonic/divisor envelopes.

* For equal active primes under their true gates, both active hits would require \(r\mid j\), impossible for the retained nonzero j-band. Thus at least one center is \(1/r\) in absolute value. Summed over equal active labels the centered product is \(O_*(1/S)\) by true nonzero theta and theta-cj divisor counts plus the double harmonic mass. The active envelope is therefore \(O_*(S)\). Combined with \(O(K)\) and \(O(S)\) for the spectators, the total is \(O_*(S^2K)\) at the original x.
* For equal spectators, at \(\theta\equiv0\bmod p\) the nonprincipal factor is exactly zero. On the units the principal factor is \(O(K/S)\), and the summed nonprincipal absolute factors are \(O_*(S)\). This gives \(O_*(K)\) on the spectator diagonal; the same \(O_*(S^2K)\) total follows using the actual active absolute envelope. The double equality in inclusion–exclusion satisfies both valid envelopes.
* If a detached prime divides q, there is at most one such prime in that color at fixed q, and q is a bounded multiple of that prime. Where it does not divide theta, the detached factor loses \(1/S\) (active) or has only \(K/S\) (principal spectator), so the same \(O_*(S^2K)\) bound holds. Where it divides theta, it also divides the original x residue modulo c. Since w is a unit at that prime, exactly \(q/p\) (or \(q/r\)) of the original q lifts per \(x_w\) meet the hit. Relative to the original q lifts this is a true \(O(1/S)\) share in the full positive \(P_w\) mass. Thus even its unsuppressed hit, bounded before this restriction by \(O_*(S^3K)\), contributes the same acceptable mass. This count is valid simultaneously for all the true Schwartz reps because the prime divides c.

The exact restoration contributions are \(\ll_* K^{-1}\) of the natural squared target by \(\sum_{q,w,x}P_w(x)\ll_*Q^2W^2J_0\); this uses the actual complete x lift and original w-unit Parseval. There is no relaxed prime inversion in any restored ghost.

When both spectators are principal, keep all right q-gates and use the absolute principal masses \(O_*(K^2)\) together with the actual active wave envelope \(O_*(S^2)\). The whole band is then naturally small on the original left positive mass; no equal-spectator restoration is required for this estimate. A short or j=0 subpart can also use the independently verified short-centered narrow-j estimate, which does not identify this representation with a prior mixed-height mask.

After taking square roots of the accounted-for squared sectors and restoring the original unmarked #516 norm, their worst linear exponent is \(-.008700\), from the natural squared target and the factor \(\sqrt{S/(NF)}\) in the original floor, with the actual b weights retained. Both spectator q-dilation factors nonprincipal at distinct p,p′ remains open at genuine wide j; with r′ this is a three-prime primitive spectrum, and the two-prime bound used here does not estimate it.