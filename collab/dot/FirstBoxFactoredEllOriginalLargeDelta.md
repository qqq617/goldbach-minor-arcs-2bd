# Original sampled geometry: signed large actual q-fiber gcd at all responses

This is an all-response sector of the **unchanged** a₀=1 [original smooth Fricke physical comparison](FirstBoxFactoredEllSampledSmoothFricke.md). It uses neither a relaxation of \((q,A)=1\) in the signed parent, nor a bound on its independently projected full-new spectrum. For every original \(1\le b\le A^{.0054}\), it bounds the whole sector of true \(\delta=(\theta,q)\) on dyads \(\delta\asymp D\) with \(D\ge A^{.0992}\), uniformly in true \(g=(A,d)\). More generally the argument applies on fixed dyads \(Dg\ge A^{.0992}\) for which \(D\gg J/G\) (with constants giving the required \(\ll D\) digit envelope in #573). Together with [the unchanged middle shell proof](FirstBoxFactoredEllOriginalMiddleDelta.md), all dyads \(Dg^2\ge A^{.0055}\) are paid at all responses; the remaining small dyads with all four high are not addressed.

## 1. Signed table before any comparison

In the original comparison remove literal \(d\mid A\) by the exact \(\widetilde\beta_m\)-mean in k at the original trace, and pay the whole original synthetic correction on \(d\nmid A\) before selecting any geometric labels. Reunite the two physical k sign halves before expanding the true remaining \(\beta_m\). The [pinned pooled coefficient](FirstBoxFactoredEllSampledPooledQ.md) has the sole q factors \((q,Am)=1,\ (q/Q)w_q(q/Q)\), \(Q=S/b\), and the actual four per-prime digit caps independent of q. The original d and h-Poisson weights \(w_d(d/N)\widehat W_h(nP_*/d)\) are outside this coefficient. All original real cap modes are held fixed.

Use the [nonunit identity and exact primitive fiber](FirstBoxFactoredEllOriginalLowResponseGcd.md):
\[
 g=(A,d),\ w=d/g>1,\ W=N/g,\ A'=A/g,\qquad
 e\mid g,\ (e,w)=1,\ G=g/e\mid n,\ n_0=n/G .
\]
The Möbius sign \(\mu(e)\) is external. For genuine n dyad \(J\ll_*F=N/P\) put \(J_0=J/G\); an empty integer dyad contributes zero. The exact lift modulo \(qw\) at \(\Theta=A'\overline{b x_w}\bmod w\) has \(\delta=(\theta,q),\ q=\delta q'\), \((\delta,w)=1,\ \theta=\delta x\) with \(x\in U_{q'w}\). The original prefactor is exactly \(P_*/(e w)\), by the same \(Q(q/Q)/q=1\) identity. The exact n-factor on this fiber has \(e_w(A'n_0\overline{be\delta x})\), and all four right phases descend to \(e_{q'w}(u x\bar p)\). Use independent uniform four-color assignment to extract original distinct roles by the exact probability \(4^{-4}\) (zero on repeats).

At fixed \(g,e,G,D,q',w\), the q-weight is
\[
 W_{q'}(\delta)=1_{(\delta q',A)=1}\,1_{\delta\ {\rm in\ shell}}
                  w_q(\delta q'/Q),
\]
up to bounded genuine real mode factors. It depends on \(\delta,q'\) but **not on \(x,w,n_0\)**. There is no hidden \((q,d)=1\) condition (it was removed in the original positive comparison). The only \(\delta\)-dependence of right slots is the possible exclusion \(p\mid\delta\). First form the all-retained product by using only \(p\nmid q'w\) inside each \(Z_i\) (fixed \(A,b\) exclusions stay in the coefficient). The exact deleted-p difference is paid in §4; it is an additive difference, not an inequality for signed sums with or without the exclusion. Thus for this algebraic piece the \(\delta,n_0\) sums may be performed **before** absolute values in the genuine common factor
\[
 \Xi_{q',w}(x)=
 \sum_{\substack{\delta\asymp D\\(\delta,w)=1}} W_{q'}(\delta)
          \sum_{n_0\ne0}\xi_{g,G,w}(n_0)
               e_w(A'n_0\overline{be\delta x}).
\]
This is why the proof is for **whole all-response** dyads, not an arbitrary mask depending on \(\delta,x\) or an inherited color-low mask.

## 2. Signed fourth of \(\Xi\) and fourth norm of right tables on the same original positions

Write \(Q'=Q/D,\ C'=Q'W\); only \(q'\asymp Q'\) occur. Separate \(\xi_{g,G,w}(n_0)\) in the \(w/W\) coordinate by Fourier inversion on a fixed compact interval bounded away from 0. Indeed \(d=gw\) and \(nP_*/d=(G n_0 P_*/N)/(w/W)\); all fixed derivatives are uniformly bounded or have the same original Schwartz decay in \(J P_*/N\). Insert a fixed smooth cutoff in \(w/W\), integrate the rapidly decreasing modes by the fourth-norm triangle inequality, and absorb the original harmless arch loss. At fixed mode and \(q'\) the coefficient of \((\delta,n_0)\) is bounded and independent of w,x. In particular the possibly hard \((\delta q',A)=1\) is allowed by [primary #573(1), m=2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md).

For each **original** w, the map \(x\bmod w\mapsto A'\overline{be x}\) permutes w-units, since each listed inverse is a genuine unit there. Each w-unit has at most \(q'\) lifts originally in \(U_{q'w}\), even with shared \(q',w\) factors. Only after this step complete the positive fourth across all \(w\ll W\) in the transformed coordinates. With denominator scale D and nonzero digit scale \(J_0\ll D\), #573 gives
\[
 \sum_{q',w}\sum_{x\bmod q'w}^{*}|\Xi_{q',w}(x)|^4
 \ll_* (Q'W)^2(DJ_0)^2
                         \left(1+\frac{D^3J_0}{W^2}\right).
\]
Here \(\sum_{q'\asymp Q'}q'\ll Q'^2\) on every nonempty dyad, and the q′-dependent coefficients are handled at each fixed q′ before summing. There is no completed Xi evaluated at a nonunit A′ or e; the completed ordinary character phase is the one **after** the permutation. This is an actual \(\delta,n_0\) fourth moment, not a claim of independence of the two original variables.

For each \(Z_i(c',x)\), the one-digit divisor argument of [the original sampled cusp §1](FirstBoxFactoredEllSampledCusp.md) gives \(\|Z_i\|_\infty\ll_*S\) on the same \(c'=q'w>1,\,x\in U_{c'}\): Poisson in the nonzero original digit, each active inverse lift yields \(p z=\pm x+j c'\), \(|j|\ll_*(S/K)\), and the carrier is nonzero for every integer j. The omission of the literal digit zero only costs one per prime, hence \(O(S)\). Thus small moduli \(c'\) do not introduce any fake origin.

Also
\[
 \sum_{w,q',x}^{*}\prod_{i=1}^4 |Z_i(q'w,x)|
   \ll_* (C')^2(SK)^2(1+S^2/C')
\]
by four-factor Hölder and the [primary #516 fourth](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md). The divisor multiplicity of \(q'w=c'\) is \(A^{o(1)}\). When the actual modulus scale \(C'\) is below the statement's \(SK\), use precisely the #516 copy proof: take \(i,j\) in a fixed sufficiently small constant multiple of \(S/\sqrt{C'}\), in intervals with fixed positive relative length. If \(C'\ll S^2\) with a sufficiently small fixed constant then this gives \(\gg S^2/C'\) copies, all factors below every true right prime. For comparable or larger \(C'\) apply #515 directly, since \(SK\ll S^2\). A copy sends \((c',x)\) to \((ijc',ijx)\) and preserves each phase and right unit gate exactly; its preimages are divisor-level, and \(0<ijx<ijc'\). Even from an actual \(c'=2\), the copied scale is a fixed multiple of \(S^2\), inside #515's \([SK,S^3]\) with power slack. Divide by the actual copy count, not by its square. The already removed original \(w=1\) is never copied. This step applies only to the positive right-table norm and is not a copying of the \(\Xi\) sample.

## 3. Product of the two true norms and strict exponents

Put \(V_Z=\prod_i|Z_i|\). At fixed \(g,e,G,D\) use Hölder with exponents 4 and 4/3, using \(V_Z^{4/3}\ll_* S^{4/3}V_Z\). Hence the actual signed portion divided by \(C^2(SK)^2,\ C=NS\), is bounded by
\[
 \ll_*\frac{\sqrt J}{F}\frac{\sqrt G}{b^2 D^{3/2}g^2}
        \sqrt{S/K}
        \left(1+\frac{bDgS}{N}\right)^{3/4}
        \left(1+\frac{D^3 Jge}{N^2}\right)^{1/4}.
\]
In particular it is at most
\[
 \ll_* b^{-2}F^{-1/2}\sqrt{S/K}\,U^{-3/2}
       (1+bUS/N)^{3/4}(1+U^3F/N^2)^{1/4},\qquad U=Dg,
\]
since \(J\ll_*F,\ \sqrt G\le\sqrt g,\ ge\le g^2\), \(g\ge1\). No extra summation over \(\delta\) is incurred: its length is inside the \(\Xi\) norm. The true dyad and divisor labels cost \(A^{o(1)}\).

Let \(u=\log_AU\), \(f=z+\sigma-q_*\), \(h_K=\log_AK\ge\sigma/2\). The four terms have b-powers \(-2,-5/4,-2,-5/4\); the worst power bounds after using \(h_K\ge\sigma/2\) are
\[
 -f/2+\sigma/4-3u/2,\quad
 \sigma/2-5z/4+q_*/2-3u/4,\quad
 -f/4+\sigma/4-z/2-3u/4,\quad
 3\sigma/4-3z/2+q_*/4 .
\]
At \(u\ge .0992\) the second is at most \(-.005495\), while the other three are at most \(-.0874975,-.15123750,-.06916125\), respectively (the checker evaluates the correlated endpoints). In particular each b-power is summable without an extra \(A^{.0054}\) factor. The losses in all effective supports and fixed mode integrals may be taken smaller than the .000095 slack against \(-.0054\).

## 4. Exact deleted-prime terms

If one right prime p divides \(\delta\), then \(\delta=p t\) with \(t\ll1\), \(q'\ll1\), and \(D\asymp S\) on this nonempty correction; two such primes cannot divide \(\delta\ll S\). Each color uses disjoint primes, so for that actual p the exact product difference is the single deleted-p digit packet in its color, times the full three other color tables, with the opposite sign. The deleted packet is zero if \(p\mid q'w\) already. Each packet is pointwise \(O(K)\). Keep all original q-A, \((\delta,w)\), A,b unit gates until this identity; they can only reduce the subsequent absolute bound. There are \(O(S)\) choices for p and \(O(1)\) choices of t and q′ per p. Here use \(J_0\) by \(\ell^1\), and apply Hölder with three #573 m=2 factors plus the count of positions, giving a bound for the cubic at most
\[
 \ll_* W^2(SK)^{3/2}(1+S^3K/W^2)^{3/4}.
\]
The front \(P/(eW)\cdot J_0\ll_*1\). After multiplying \(SK\) from the deleted-p count and packet and dividing by the unchanged \(C^2(SK)^2\), the relative bound is
\[
 \ll_* g^{-2} S^{-3/2}\sqrt K(1+g^2 S^3K/N^2)^{3/4}.
\]
The main monomial is smaller than \(A^{-.373}\), and the floor exponent is at most \(2\sigma+\frac54q_*-\frac14z-\frac54\le-.0189925\), using \(h_K\le z+\sigma+q_*-1+o(1)\) and remaining \(g^{-1/2}\le1\). Even an unweighted b-count here retains slack. This correction jointly accounts for every literal right-unit loss; it does not rely on its sign being favorable.

Use one fixed disjoint dyadic partition of the true positive δ label. First pay every outer choice with Dg²≥A^.0055: use the middle-shell note when D≤A^.1215 and this note on its complement. In every remaining shell Dg²<A^.0055, the literal δ is O(A^.0055), hence lies inside δ≤A^.07 with fixed power slack. The old low-response proof works at each fixed g,e,G,δ, so it can be applied there with precisely its own disjoint first-low selector and its already verified delta summation. Thus the only remaining sector **of this sampled physical comparison** is the genuine small δg² shell with all four high responses. No analogous claim is made for another first-box comparison, an isolated spectral newspace, or the whole pointwise target.

[Finite signs, phase, dilation and corner checks](check_first_box_ell_original_large_delta.js).
