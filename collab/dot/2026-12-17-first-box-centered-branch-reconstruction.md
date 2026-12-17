# First-box 56: reconstructing the marked-unit #517 residual from the output-projected m variance

This is an exact decomposition of the genuinely nonzero comparison after [the original sampled physical centering](2026-12-17-first-box-physical-marked-variance.md) and [the two marked output-principal removals](2026-12-17-first-box-physical-output-principal.md). Every local correction below has a power saving. The sole term left is **the original raw marked-unit #517 phase** with both genuine left residue equalities, not a new bound on that term. This reconstruction explains exactly where the physical output-activity route loops back to the previously isolated raw residual. It does not import old signed masks through a projection.

## 1. Exact nonzero local Fourier expansion and branches

Use true \(\ell=D_5P_0j_0\), the actual two true distinct marked primes coprime to \(A,j_0\), \(u,d\asymp N\), \(p,r\asymp S\), actual \(u\ne d,\ p\ne r\), and the same original prime and smooth \(m\) weights. All true left and right primes are coprime to \(A\), and \(P\ll N\ll S\). The same-left/right terms and complete means were already accounted separately in the preceding output comparison.

For \(s=D_5,P_0\), set \(\delta_s=1_{u\equiv d\;(s)}\). On the true unit fiber the output-projected factor is the exact polynomial
\[
 J_{s;u,d}=\delta_s K_{s,u}
                          -\frac{K_{s,u}+K_{s,d}}{s-1},
 \qquad K_{s,x}(t)=1_{t\equiv x\;(s)}-\frac1{s-1}.
\]
After \(t=A/m\), extend each \(K_{s,x}\) by zero at nonunit \(m\). Its normalized additive zero coefficient is exactly zero, and with the positive Fourier sign its coefficient at a nonzero \(h_s\bmod s\) is
\[
              \frac1s\left(e_s(h_s A\bar x)+\frac1{s-1}\right).
 \tag{1}
\]
The latter follows by the unit Ramanujan sum \(\sum_{m\bmod s}^{*}e_s(h_s m)=-1\). In the original \(m\)-Poisson at \(\ell p r\), \(h_s=k\,\overline{\ell p r/s}\pmod s\). Therefore the exact nonzero term satisfies \(D_5\nmid k\) **and** \(P_0\nmid k\). We continue to impose these two separate unit conditions, rather than only excluding multiples of their product.

Expand the two \(J_s\)'s and the parentheses in (1). There are a fixed finite number of terms. At each mark, the \(\delta_s K_{s,u}\) choice requires \(u\equiv d(s)\); the alternative \(-K_{s,u}/(s-1)\) or \(-K_{s,d}/(s-1)\) does not enforce that congruence, even if the original row happens to satisfy it. Within either choice, taking the exponential in (1) imposes the corresponding \(m\)-class \(A/\text{left atom}\) at \(s\), and taking its constant term is exactly the formal CRT residue \(m\equiv0\pmod s\) with an additional \(1/(s-1)\) coefficient. This last residue is only a Fourier-expansion identity: it is not an evaluation of the original unit wave at a nonunit \(m\).

For a branch factor \(\ell=v\,a\,b\,d_0\) into pairwise coprime parts as follows:

* \(v\) contains \(j_0\) and those marks taking both a true \(\delta_s\) and the corresponding exponential; they are common actual \(u,d\) residues.
* \(a\) contains exponential marks assigned to \(u\) without a demanded equality, and \(b\) those assigned to \(d\) without a demanded equality.
* \(d_0\) contains all marks taking the Fourier constant, whether or not their \(\delta_s\) was demanded.

Let \(T\) be the product of all marks with **no demanded equality**, namely those from \(-K/(s-1)\). Then the exact left gate implies \(\ell/T\mid u-d\); in particular a demanded equality at a constant mark remains a true constraint. The coefficient after extracting the original \(M/(P S^2)\) is at most \(O((T d_0)^{-1})\) times the permitted original bounded weights and smooth real modes. The \(1/s\)'s in (1) are already part of the original Poisson prefactor \(M/(\ell p r)\): the other \(j_0,p,r\) class contributes the complementary \(1/(j_0 p r)\). No other normalization by a reduced common modulus is made.

## 2. Exact oriented projective image for an arbitrary branch

The three congruences for the Fourier representative \(m\) in the branch are
\[
 m u\equiv A\pmod{v a p},\qquad
 m d\equiv A\pmod{v b r},\qquad m\equiv0\pmod{d_0}.
 \tag{2}
\]
All coprimality conditions in their CRT are the original ones. We may swap the two product copies, exchanging \(u,d\) and \(p,r\) together, and correspondingly \(a,b\), with the actual coefficients relabeled. This is a bijection of the signed terms, not a symmetry assumption about the weights. Choose the orientation so that, if there is only one assigned mark it is in \(a\); if there are two assigned on opposite sides, the larger genuine mark \(D_5\) is in \(a\) and \(P_0\) in \(b\). This orientation need not satisfy \(u>d\); all arguments permit either nonzero sign. If there is a constant mark, at most one mark can be assigned and so \(b=1\) in this orientation.

Put \(g'=(u-d)/v\ne0\), choose \(I=\overline{a d p}\pmod{d_0 u b r}\), and form
\[
 m_A=\frac{A(1+v g'a p I)}{u}.
\]
It is an integer and has the two first classes of (2), since
\(m_Au-A=A v g'a p I\) and \(m_Ad-A=A v g'(a d p I-1)/u\).
It also obeys \(m_A\equiv A/d\pmod{d_0}\) by reduction of \(u-d=v g'\). To enforce the third class, choose \(J\equiv-A\overline{d v a b p r}\pmod{d_0}\) and \(m_0=m_A+J v a b p r\). At modulus \(\ell p r\) this gives the exact phase
\[
 \begin{aligned}
 e(km_0/(\ell p r))
 &=e\!\left(\frac{Ak}{u\ell p r}\right)
       e_{d_0 u b r}(A g' k\,\overline{a d p})
       e_{d_0}(-A k\,\overline{d v a b p r})\\
 &=e\!\left(\frac{Ak}{u\ell p r}\right)
                    e_c(k x\bar p),\qquad c=d_0 b u r,\\
 x&\equiv A g'\overline{a d}\pmod{u b r},\qquad
 x\equiv -A\overline{v a}\pmod{d_0}.
 \end{aligned}                                                     \tag{3}
\]
The last local identity uses \(A g'/(a d)-A u/(a d v)=-A/(a v)\). In particular \(x_u=-A/(v a)\) is a genuine nonzero coordinate, using \(v g'=u-d\). The only remaining real arch in (3) and its derivative scale are the original ones, so the real modes give the uniform common caps of 517/516. Every \(p\) in the corresponding actual table has \(p\nmid c\) exactly when \(p\ne r\), because \(u\) and the marks lie below \(S\).

For clarity, forward and inverse multiplicities differ. On fixed logarithmic dyadic mark scales, the forward number of actual \((u,d,\ell,r)\) labels is \(\ll A^\epsilon T N^2 S\). Indeed \(\#\ell\ll P\), and at each \(u,\ell\) the gate \(\ell/T\mid u-d\) gives at most \(O(NT/P)\) possible left values because \(P\ll N\). Original prime labels, exact selectors and finite branch multiplicities stay. For the **inverse** count, \(c\) determines \(u,r\), and \(b d_0\), at divisor level, the mark roles already specified by the branch and the scales disjoint. Then \(c,x\) determine \(v a\) as the single positive representative \(v a< u\) from \(x_u=-A/(v a)\); hence \(\ell=v a\,b d_0\) is determined. Its two true marked factors are unique on the original support, so the branch fixes \(v,a,b,d_0\). Finally \(x\bmod ur\) pins the reduced rational \(g'/d\): multiplying by \(a/A\) is legal, the difference numerator has size \(O(N^2/v)<ur\), and the fraction is primitive since \(d\nmid g'\) follows from \(v g'=u-d\), \(d\nmid u\), and \(d\nmid v\). Thus the inverse label count is \(A^\epsilon\), even if \(v=1\) or a numerator shares a marked prime. No reconstruction via a fictitiously reduced rational denominator \(a d\) is used.

## 3. Each local correction and the exact k-unit condition

Let \(B_c\) denote the dyadic scale of \(b d_0\). Formula (3) and [516 equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md), with the true primes \(p\) and the uniform original digit \(H\), bound the linear normalized branch by
\[
 A^\epsilon\, T^{-1/4} b^{1/2} d_0^{-1/2}
        (H^2/S)^{1/4}\left(1+\frac{S^2}{B_c C}\right)^{1/4}.
 \tag{4}
\]
Here factors in powers denote their dyadic scales. Indeed Hölder uses \((T N^2S)^{3/4}\), inverse multiplicity \(A^\epsilon\), and level \(B_c C\), with outside coefficient \((T d_0)^{-1}\). All actual levels satisfy \(SH<B_c C<S^3\) with fixed margins: \(C\le B_c C\), and the upper exponent is at most \(.29005+.300185+.20006+.0625=.852795<3(.29989)\). Digit \(H<S^{1-\eta_0}\) with fixed slack. If \(b d_0>1\) its scale is at least \(P_0\), hence \(1+S^2/(B_c C)\ll1\). When \(b=d_0=1\) keep the original extra factor, resulting in the upper envelope \((H^2/S+H^2/N)^{1/4}\).

The bound (4) already gives a strict margin for every branch except both true common residues:

* With \(b=d_0=1\), any no-\(\delta\) mark gives \(T\ge P_0\), and the worst linear exponent is \((.015420-.05983)/4=-.0111025\).
* With a constant mark, the chosen orientation has \(b=1\), \(d_0\ge P_0\), and the worst exponent is at most \(.005285/4-.05983/2=-.02859375\), even with \(T=1\).
* Opposite assigned marks give \(a=D_5,b=P_0,d_0=1,T=D_5P_0\); the bound is at most \((.005285-.199815+.0625)/4=-.0330075\).

To apply (4) without positing a new digit mask inside 516, first bound each algebraic branch on the **unrestricted nonzero** smooth digit cap. Then subtract its exact \(P_0\)-multiple subseries, and use that \(D_5>H A^\epsilon\) once the original rapid tail is truncated (the discarded tails are negligible throughout). This is ordinary inclusion–exclusion on the original smooth digit. For the \(P_0\)-multiple subseries put \(k=P_0j\ne0\), so the digit is \(H/P_0\). Separate the new smooth \(P_0\)-scale exactly as in the true marked quotient; no discontinuous selection of \(j\) is inserted inside the table. If \(P_0\nmid c\), replace \(x\) by \(P_0 x\) at the same level. At each image select \(P_0\) first at \(O(P_0)\) dyadic cost, then invert this unit and use the above original recovery. The digit reduction \(P_0^{-1/2}\) in (4) more than pays the added \(P_0^{1/4}\) fiber cost. If \(P_0\mid c\), replace \(c\) by \(c/P_0\) and take \(x\) modulo that level. Upon specifying the hidden \(P_0\) at \(O(P_0)\) dyadic cost, \(u,r,x\bmod ur\) are known from the reduced image; the inverse recovery only needed this original component and the level's mark factors, not the lost \(x_{P_0}\). The level gets a \(P_0^{-1/2}\) factor and the digit another \(P_0^{-1/2}\); the fiber and possible increase of \((1+S^2/C_{\rm level})^{1/4}\) each cost at most \(P_0^{1/4}\). The reduced level is still at least \(C\), and \(p\) is original and larger than the removed mark. These ratios strictly improve (4). Thus the bounds apply to the actual simultaneous marked-unit \(k\) selector, with no transfer of a mask through a positive moment. The original \(k=0\) is excluded in every branch.

When \(T=d_0=b=1\), both marks must have taken the genuine \(\delta_s K_{s,u}\) exponential choices; \(v=\ell\), and (2) is the original pair of true distinct hits, with \(u\equiv d\pmod\ell\). Formula (3) becomes exactly the original marked-unit #517 phase. Every other local output correction has been paid on this same signed linear comparison. This is a reconstruction of the already-isolated native marked-unit residual; it does **not** give cancellation in that genuine term or show that old covariance windows survive any physical projection. If using a proved native raw-source selector after this reconstruction, apply it to the reconstructed raw phase itself, with the original prescribed scope.

[Exact branch CRT, orientations, recovery and corner checks](check-first-box-centered-branch-reconstruction.py).
