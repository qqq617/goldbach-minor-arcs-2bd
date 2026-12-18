# First-box retained amplifiers: a primitive-lattice extension on the positive right-prime divisor term

Scope: the same lawful pre-double-digit-Poisson comparison with \((c_0,D_2)=1\), but now only the **positive** term \(D_2/(D_2-1)\,{\bf1}_{D_2\mid AgJ}\) in the true \(D_2\)-principal factor, with \(a\ne b,\ s\ne t,\ h h'\ne0\). Here \(J=aht-bh's\), and we keep the original \((D_2,A)=1\) gate (the true original right-prime gate used, for example, in 6490794f to exclude \(D_2\mid Ag\)); also \(g<D_2\). Thus **on this actual unit branch** \(D_2\mid AgJ\) is \(D_2\mid J\). Without that original unit gate the calculation below does not handle the \(D_2\mid Ag\) branch. The result extends the \(c_0\) primitive conductor cutoff of the positive part to \(A^{.302}\). Higher conductors of this positive term and generic nonprincipal \(D_2\) remain open. No masks from the later physical reciprocal chart are imported.

## 1. Exact quotient column

Use the same common Fourier modes of the actual \(D_1,D_2,h,h'\) caps as in the negative-companion note (at fixed \(v=c_0,g,s,t,a,b\) with arbitrary bounded \(p_X\)-dependent mode coefficients). Keep every true gate from that note, with \(p_X\) in one residue class modulo \(Q\asymp G P^{r_*}\) for each profile of \(r_*\) active slots, and respective inactive factors \(P^{-(2-r_*)}\). On the truncated signed digits \(|h|,|h'|\ll_*H<\min(s,t,D_2)\) by fixed powers, \(J\ne0\), and the pair \(h,h'\) is uniquely determined by its signed integer \(J\) (first reduce modulo \(s\)). Put \(J_*=P H S\).

At a primitive \(c_0\)-conductor \(f\mid v\), retain its actual primitive \(\eta\), imprimitive \(e\mid v/f\) with \((e,f)=1\), and \(k=v/(ef)\). The coefficient has size \(k\sqrt f/\varphi(v)\), and the exact Gauss condition is \(k\mid J\), since \(Ag\) is a unit at \(v\). As \((v,D_2)=1\) the two divisibilities give the signed integer
\[
                   u=J/(k D_2)\ne0 .
\]
In the formula of the negative-companion note **before summing anything**, \(\bar\eta(J/k)\eta(D_2)=\bar\eta(u)\). This is the cancellation of the variable-prime character in the positive divisor term; in particular no prime GRH estimate at \(D_2\) is used here. The remaining \(\eta(p_XD_1st)\) is unchanged. The factor \(D_2/(D_2-1)\) is a bounded weight on each actual record.

First expand the true \((D_1,D_2)=1\) as unrestricted minus the \(D_2\mid D_1\) correction. In the unrestricted term the opposite column, now common across all \(D_2\)'s in the fixed mode, is the weighted sum of \(\bar\eta(u)\) over the true prime \(D_2\) and two digits on the exact conditions \(J=k D_2 u\), with their smooth mode factors. Divisibility constraints and the actual true prime are always inside this column.

## 2. Weighted primitive bound and folded energy

For fixed \(u\), a label is determined by \((D_2,h)\) via the equation
\[
       a t h-b s h'=k D_2 u .
\]
Since \(a,t,b,s\) are four distinct primes, \(at\) is a unit modulo \(bs\). The lattice of \((x,y)\in\mathbb Z^2\) with \(at\,y\equiv k u x\bmod bs\) has index exactly \(bs\asymp PS\) (surjectivity via \(y\)). This remains true if \(ku\) is nonunit. Actual vectors \((D_2,h)\) are primitive in the ambient \(\mathbb Z^2\) since \(D_2\) is prime and \(0<|h|<D_2\). The actual centered containing box has lengths \(O_*(D),O_*(H)\). Consequently its number of such vectors is
\[
                     O_*\bigl(1+D H/(P S)\bigr).
\]
One proof is to diagonally rescale the containing box to bounded lengths and write its lattice covolume as \(\asymp bs/(DH)\), with all fixed tails in \(O_*\). If the contained lattice vectors span dimension one, the ambient primitive integer vectors on that line are at most a pair of opposite signs. In dimension two take a shortest nonzero lattice vector \(b_1\); it is primitive in the lattice. Parallel rows in its direction have spacing \(\det(\Lambda)/\|b_1\|\) after rescaling. The existence of an independent point in the box gives that spacing \(O(1)\), and \(\|b_1\|\ll1\). Counting rows and points per row yields \(O(1/\det(\Lambda))\). The zero vector contributes nothing. This justifies the bound also in the thin/rank-one case; no random slope assumption is used.

The total number of eligible triples \((h,h',D_2)\) is \(O_*(H(1+H/k))\): each \(J\ne0\) has only divisor-level \(D_2\)'s, and at fixed \(h\) the condition \(k\mid J\) pins \(h'\) to one class mod \(k\), because \(b s\) is a unit modulo \(v\). Therefore the **weighted** integer quotient-column squared mass is at most the product of this raw count and the fixed-\(u\) bound (maximum bounded mode weights may be used). Folding modulo \(f\) at \(|u|\ll_*J_*/(kD)\) adds a factor \(O_*(1+J_*e/(vD))\). Character Parseval bounds the actual primitive second squared norm by
\[
 E_2\ll_*\varphi(f)
      (1+J_*e/(vD))(1+DH/(PS))\,H(1+H/k).
\]
This count uses the exact \(u\) after division by the actual prime \(D_2\); it does not assign independent \(D_2\) multiplicity after folding. The first norm has the same \(p_XD_1\) energy \(\varphi(f)(1+XD/f)\,XD/Q\) as in the negative companion.

For the exact correction \(D_1=d_*D_2\), \(d_*\ll_*1\), first fix \(D_2\); the residual factor \(\eta(D_2)\) from \(D_1\) has unit magnitude, and \(\eta(d_*)\) is bounded. The first norm is now \(p_X\) with squared norm \(\ll_*\varphi(f)(1+X/f)X/Q\). For each fixed \(D_2\) the second norm folds with the **same** \(1+J_*e/(vD)\), times its actual eligible digit count. Over all \(D_2\)'s the sum of those digit counts remains \(O_*(H(1+H/k))\) by divisor recovery from \(J\). Cauchy over the \(O_*(D)\) possible \(D_2\)'s costs \(\sqrt D\); this restores at most the unrestricted \(\sqrt{XD/Q}\) in the first norm, with \(1+X/f\le1+XD/f\). No fixed-\(u\) multiplicity factor is needed in this correction. Thus it is no larger than the same final bound. This is an exact subtraction in the separated modes, not an unsigned replacement of \((D_1,D_2)=1\).

## 3. Frame and numerical range

For \(f\le A^{.302}\), use \(\sqrt f\sqrt{1+XD/f}\ll\sqrt{XD}\) because \(f\ll XD\). After multiplying the two norms by \(k\sqrt f/\varphi(v)\) and noting \(kf/v=1/e\), the combined \((e,k)\) factors are bounded using
\[
 \frac{\sqrt{(1+J_* e/(vD))(1+H f e/v)}}{e}
       \le \sqrt{(1+J_* /(vD))(1+H f/v)} .
\]
The divisor sums in \(f,e\) cost only subpowers. The remaining \(J_* /(vD)\) is smaller than 1 by a fixed power. This bounds the row by
\[
    O_*\!\left(\frac{X D}{\sqrt Q}\,
        \sqrt{H(1+D H/(P S))(1+H f/v)}\right)
\]
with the last \(f\) bounded by the conductor cutoff. The exact same row normalization includes the matched correction. As in the negative note the outer factor \(N S^2 P^{r_*}\) and target \(N X D^2 S^2/G\) give relative bound
\[
    O_*\!\left(\frac{\sqrt Q}{D}
       \sqrt{H(1+D H/(P S))(1+H A^{.302}/N)}\right).
\]
Use \(Q\ll_* FP\). Both \(D H/(P S)\) and \(H A^{.302}/N\) have positive fixed exponents on the closed frame. The relative exponent at the cutoff is exactly
\[
       1.5x+y+1.5d_{\log}+q-1.5+.151
       \ \le\ -.001285 .
\]
Thus the claimed conductor cutoff holds with a strict uniform margin, for both signs of every digit and quotient in this actual chart. Any prior \(c_0\)-low-conductor part may be subtracted using a disjoint conductor subinterval **of this same positive Ramanujan companion**. If earlier notes grouped positive and negative Ramanujan companions together, separate those exact finite projectors first. Neither the \(D_2\)-nonprincipal chart nor the signed high-conductor positive part is removed by this estimate.

[Finite primitive-lattice, exact quotient and corner audit](check-first-box-inverse-positive-principal.py).
