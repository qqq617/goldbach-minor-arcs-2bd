# Two even-pure dependent clusters: both noninteger-digit pieces

Use the exact all-n, eight-distinct, unamplified additive
\(u\)-projector comparison. **Each** cluster has odd pure \(p_i\),
odd vertical \(q_i\) with its actual \(Z\)-gate, and even pure
\(q_{i+1}\), as the dependent side of
[even-pure hybrid](2026-12-16-first-box-physical-schatten-full-u-even-pure-z-hybrid-x.md).
Retain the four original nonzero angles and the four signed
additive \(u\) terms combined. In each returned **shifted even**
table select only its following exact linear piece:
full-angle product with the shifted \(p_{i+1}\)-digit
integer ray deleted, minus its genuine zero-angle table.
Then the paired contribution is
\[
                  \ll A^\epsilon (H^2/N)\mathcal V_4,
                      \qquad\mathcal V_4=N^2S^7H^4 .
\]
The deleted integer-ray factor is a separate signed term, not a
discarded error. This note does not estimate a mixed good/ray
or ray/ray pairing. This is an atomic split after the physical
return, not deletion of a coordinate from the physical grid.

## 1. Exact atom split, and its actual value at X=0

On either dependent cluster use exactly the \(h\)-resummation
and even shifted cap of the hybrid proof. At fixed \(q,\gamma\)
the shifted even table is, up to a unit multiplicative phase
and the prescribed conjugation,
\[
     U_\theta=T_{p_e}^{\theta}T_{q_e}-B^\theta_0,
                                  \qquad \theta=\gamma/q .
\]
Here \(T_{p_e}^{\theta}\) has its actual cap at
\(a+p_e\theta\), \(T_{q_e}\) the ordinary true high-pass cap
at its own digit, and \(B^\theta_0\) its actual zero-angle
table. The exact integer ray of the shifted \(p_e\) table is
\(a=0\): with the signed \(|\gamma|<q/2\), shifted support
\(|a+p_e\theta|\ll H A^\epsilon\ll p_e\) gives no other
integer \(a/p_e\). Let \(C_\theta\) be the sum of this zero
integer digit over \(p_e\). Its size is \(\ll S\) and it
vanishes outside \(|\gamma|\ll H A^\epsilon\) by support.
Write exactly
\[
       U_\theta=U_\theta^{\rm good}+C_\theta T_{q_e},
       \qquad U_\theta^{\rm good}
                 =(T_{p_e}^{\theta}-C_\theta)T_{q_e}-B^\theta_0 .
\]
Thus \(B^\theta_0\) stays in **good**; the \(d\)-split does not
move a frequency restriction through a physical angle mask.
At the physical \(X=0\), the *true* \(U_\theta\) is negligible
because its Poisson representatives are zero and hence in the
subtracted \(d=0\) angle (the orbit phase there is 1).
After the digit split we **do not** claim the same for good:
\(|U_\theta^{\rm good}(0)|\ll S^2 H\), by its explicit
negative ray value plus negligible tail. On a full coprime
level this is one physical class. Its aggregate square over
\(O(C)\) levels is \(O(C S^4 H^2)\). On a shifted \(u\mid R\)
coset it occurs only on the zero coset, with multiplicity \(u\);
its squared contribution is at most \(O(u S^4 H^2)\).
Both are included below, not thrown away by distributing
a frequency mask at \(X=0\).

## 2. Shifted mixed moment with the true short aperture

The fixed-\(\theta\) table \(T^\theta_{p_e}-C_\theta\) has
prime denominators \(p_e\sim S\), with noninteger digit
labels in their shifted intervals of length \(O(H)\).
Its coefficients, including any **fixed** color/prime weights
and the two smooth cap scales with zero digit removed from
each, do not depend on level or sample. In the generic
retained-unit subcase no omitted-prime condition filters such
a table: its even external retained prime could only be
omitted by actually dividing \(R\), and those hit cases are
handled separately below; pure active slots are not omitted.

Here is the adaptation of the canonical
[#573](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
and
[#585](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
proofs needed here. On a reduced unit class \(y\bmod v\),
lift \(y\) to the same \(V\asymp S/H\) consecutive
representatives. Reciprocity has real factor
\[
           e(a y/(p v))
       = e(-\theta y/v)\ e((a/p+\theta)y/v).
\]
The first factor does not depend on the prime and digit
labels of that table, and disappears from its squared
absolute value. In the second, \((a/p+\theta)V=O(1)\)
on the **actual shifted** cap, just as in the unshifted
proof. Expand only this latter smooth real factor in
the normalized real representative variable with the
same uniformly integrable mode envelope from #573.
The finite projective component at every prime uses
nonzero frequency \(a\bmod p\), since the integer ray
has been removed, so it is primitive with value zero
at infinity. There are \(O(1)\) representatives in the
shifted interval per local residue and \(O(H)\) actual
coefficients. Local Parseval thus gives the same \(O(H)\)
mean energy per prime, even if the shifted centre
has magnitude \(\asymp S\). This is not applying #573
to a fake unshifted \(|a|\le H\) condition. Its anisotropic
projective proof applies with this exact common factor
and these same local energies. The second (unshifted)
table is unchanged. For nonunit \(X\), write
\(X=b y,\ C_R=b v\), fix \(b\) and remove primes dividing
\(b\) within each cap, as in #585. The shifted
pointwise bound on \(X\ne0\) also holds:
in the genuine Poisson representative formula the shift
only multiplies each term by \(e(-\theta p h_p/C_R)\);
the divisor lock \(p h_p=X+C_R k\ne0\) and the
same smooth Schwartz tail are unchanged. Deleting the
digit \(a=0\) costs a further \(O(S)\) scalar at most.
Thus the #585 grouping uses exactly the same pointwise
bound, lifting length, ordering of local apertures and
volume factors. It yields
\[
 \sum_{u,R}\sum_{X\bmod uR,\ X\ne0}
     |(T^\theta_{p_e}-C_\theta)(X)\,T_{q_e}(X)|^2
                 \ll A^\epsilon (1+S/N) C^2 S^2 H^2 .
\]
Uniformity is in each **fixed** \(\theta=\gamma/q\);
this moment is not used with an \(X\)- or level-dependent
chosen shift. The genuine \(B_0^\theta\) off-zero
contribution is as in the even-pure hybrid: \(\sup\ll SH\)
and \(L^1\ll C S H\) per full level. With the actual
\(X=0\) contribution of §1 included, the resulting
aggregate Frobenius square of \(U_\theta^{\rm good}\)
has the same \(A^\epsilon (1+S/N)C^2 S^2 H^2\) bound.

For \(u\mid R\), retain the exact signed common shift
of the hybrid. At a fixed physical \(u\)-coset the
unshifted \(q_e\) cap has \(L^2\) square
\(O(A^\epsilon C S H^2)\) (mod \(R\) bucket \(O(H)\)).
The other factor has pointwise \(O(A^\epsilon S)\) on
the nonzero physical classes, including its deleted scalar.
The true \(B_0^\theta\) coset \(L^1\) is
\(O(A^\epsilon u S^2 H^2)\) by one short packet per
\(D_e\) at that class mod \(u\), with \(\sup\ll SH\)
off zero. The additional \(X=0\) square from §1 fits
\(C S^3 H^2\) too. Thus
\(\|U_\theta^{\rm good}\|_F^2\ll A^\epsilon C S^3H^2\)
uniformly in the actual signed shifts. This argument
does not use a full-grid zero drop on the **good**
subtable.

## 3. Pair of good Grams, including the R-hit cases

For each dependent cluster use the exact gamma density
\(1/q\), the same signed odd decomposition (full-d
sparse \(|\gamma|\ll H A^\epsilon\); zero-angle dense
\(O(S)\) with coefficient \(H/S\)), and its actual
Gram in the even-pure hybrid. For the odd noninteger
rays, the proved shifted-prime degree bound gives
op \(\ll A^\epsilon \sqrt C H\sqrt{S/u}\) on the
bounded-coefficient full term. Its zero-angle component
has the same bound times \(H/S\). On ordinary levels
apply Minkowski over the **fixed** \(q,\gamma\) to this
Gram's \(\ell^2_{(u,R)}\)-Frobenius norm and the aggregate
even-good Frobenius above; the optional local \(R\)-mask
of \(q\) can only decrease the nonnegative level sum.
The total \(\sum_{q,\gamma}q^{-1}\) with these respective
odd gains is \(O(A^\epsilon H)\). Thus the aggregate
squared Gram Frobenius, relative to \(\mathcal V_4\),
is \(\ll A^\epsilon (1+S/N) H^2/S\ll A^\epsilon H^2/N\).
For the odd integer ray, the full-d coefficient \(a=0\)
vanishes by its actual high-pass digit. The \(d=0\)
piece has coefficient \(O(H)\) after summing odd primes
and \(|\gamma|\ll A^\epsilon H\); its right-zero even
slice is the true \(m=Rk\) of the hybrid proof.
Deleting \(C_\theta T_{q_e}\) only adds a bounded
coefficient in the same shifted \(m\) aperture.
Thus exactly the same left-residue count and gamma-bucket
argument pay it (relative at most \(H^2/S\)).
At artificial \(u\mid R\) use the fixed-coset even
Frobenius bound of §2 in place of the aggregate unit
one: paired unreduced per-level factor and the \(1/u\)
count of returned levels give the same \(H^2/N\)
square-Gram budget. The odd integer ray is handled as
in the coset hybrid (extra \(\sqrt H\) and level density).

In a retained-R hit of the odd or even denominator,
the direct rank/short-modulus branches of the hybrid
apply to the good even coefficient as well: the removed
integer summand obeys the same per-\((D_e,m)\) boundedness
in the same real shifted cap, and no new local mask
appears. They give \(\|K_{\rm hit}\|_F\ll
A^\epsilon R S^2 H^3\). Its squared sum over the
\(O(NS)\) possible levels, divided by \(\mathcal V_4\),
is \(H^2/N\). Hits of the shared auxiliary \(q\) need
no inverse of \(q\bmod R\); its common shift disappears
in its right match as in the hybrid. Thus both good
Gram budgets are lawful on all the designated return
branches. Cauchy on the two same-norm Grams now gives
the asserted pair estimate. Both deleted even integer
ray terms remain separate and are not priced by this
argument.

[Exact checker](check_first_box_physical_schatten_full_u_both_even_pure_noninteger_x.py) verifies shifted apertures and level budgets.
