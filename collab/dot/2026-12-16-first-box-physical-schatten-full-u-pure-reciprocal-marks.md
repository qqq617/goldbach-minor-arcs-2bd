# Pure D8: standalone reciprocal representative marks in two corners

Use the unchanged native additive-u Schatten comparison,
on true \(c=uR\asymp C=NS\), \((u,R)=1\), and the original
eight-distinct fully-pure term. Choose one prime role \(p\)
in corner A and one prime role \(s\) in a **different** corner
B. Select exactly the intersection of a mark \(s\mid h\) on
one chosen representative at A and a reciprocal mark
\(p\mid h'\) on one chosen representative at B. Each may
be on its own designated target leg (p at A, s at B) or
on the other leg. For all four placements of those choices,
and for adjacent or opposite corners, the signed intersection
has bound
\[
              \ll L+\sqrt{L M_{\rm nat}},\qquad
      L=A^\epsilon\mathcal V_4(1+H^2/S)(1+S/N),\quad
      \mathcal V_4=N^2 S^7 H^4.
\]
It is a standalone intersection, not a union or an inclusion-
exclusion result for targets in different corners. The target
coefficients in both other native corners are unchanged.

## 1. Actual partial permutations and two-band alternatives

Keep one common eight-color selector and the native two
projectors. At fixed \(p,s\), if a mark is on its designated
target leg (say \(s\mid h_p\) at A), it gives
\[
         X\equiv ps n\bmod c,\qquad h_p=s n,\qquad
         |n|\ll A^\epsilon N/L_p .
 \tag{1}
\]
The true short \(n\) window is much shorter than \(u,R\).
Both p,s are units at c, so these cells are injective
on each coordinate: this is an actual partial permutation.
The entry envelope there is \(L_p|T_i(c,X)|\), with the
remaining singleton its actual unmodified colored table.
The marked B0 term is negligible off zero, since there
its genuine same-lift \(p q n_0=X+c k\ne0\) would have
\(s\mid n_0\) (the other prime is distinct), with true
\(n_0\) scale \(N/H_0\ll s\). At physical \(X=0\) the
actual \(d\ne0\) table is negligible; full-angle and
marked B0 are not estimated separately there.
Thus one uses (1) off zero with arbitrary Schwartz
accuracy in tails; n=0 cannot occur. The same calculation
holds at B if \(p\mid h_s\), with its own cap length.
Conjugations preserve (1), including n sign.

If a mark is on the other leg, sum that actual other
prime via the filtered-cap divisor bound, keeping the
native target prime fixed. The table is now a true double
band at the fixed distinct primes p,s, each at the
actual height and width, with no remaining singleton.
Its marked B0 is again negligible off zero by the same
\(N/H_0\) scale (or could use the true double band).
Thus the [simultaneous fixed-pair estimates](2026-12-16-first-box-physical-schatten-full-u-pure-same-corner-targets.md)
give \(\|B_{ps}\|_F^2\ll A^\epsilon C H^2\) and
\(\sum_{p,s}\|B_{ps}\|_{\rm op}^2\ll A^\epsilon S^2H^4\).
These are the genuine absolute envelope estimates after
the physical masked product, not arithmetic support
claims about a projected coefficient. Use finite real
cap choices and the usual dyadic width factors throughout.

## 2. Two partial permutations

In the two-target-leg arrangement, the two partial
permutations use the **same** grid (1). Sharing one
physical axis forces equal n by shortness and units.
Thus the adjacent unprojected product Gram (either
orientation) is diagonal on its remaining axis.
For the two scale choices put \(J=\max(L_p,L_s)\);
its common n range is \(A^\epsilon N/J\). At a fixed
left coordinate x, the number of labels \((p,s,n)\)
is \(O(A^\epsilon S^2/J)\): x=0 has no n≠0,
and for nonzero x choose n,p and solve for s mod u.
On a fixed right coordinate y the same bound holds
for composite R: for each n,p, s lies in a class
mod \(R/(n,R)\) if it exists, and
\(\sum_{0<|n|\ll N/J}(n,R)\ll A^\epsilon N/J\).
At a fixed off-zero **physical cell** \(X\) there
are \(O(A^\epsilon S/J)\) labels, because
\(ps n=X+c k\ne0\) and each short k recovers both
primes by its nonzero divisors.
Cauchy on the diagonal entry, then the original
off-zero #585 mixed two-table moment of its two
unchanged singleton factors, gives squared Frobenius
\[
 \ll A^\epsilon (L_pL_s)^2(S^2/J)(S/J)
          (1+S/N) C^2 (SH)^2
 \ll L .                                                     \tag{2}
\]
The same calculation for either single table repeated
gives \(O(L)\) for the squared Frobenius of each
unprojected PSD stack \(\sum_{p,s} A_{ps}^*A_{ps}\)
or \(\sum_{p,s} A_{ps}A_{ps}^*\), and similarly B.

## 3. One partial permutation, one double band

Take A partial and B double. Work on the unprojected
adjacent Gram first, with source physical \(X=ps n\bmod c\).
Its B cell \(X'\) shares one physical coordinate with
X. Let \(v\) be the modulus of the other (varying)
coordinate, \(w=c/v\) the modulus of their shared
coordinate, and \(\Delta\) the difference modulo v.
The two actual band representatives of B (one may
only be an envelope representative for its selected
aggregate cap) satisfy
\[
        p\tilde h_p\equiv X',\quad s\tilde h_s\equiv X'\pmod c .
\]
Each has size at most \(O(A^\epsilon c/H_0)\)
in the effective windows. Since \(X'-X=w\Delta\bmod c\)
and p,s are units at c, there are integers
\[
   \tilde h_p=s n+w\ell_p,\qquad
   \tilde h_s=p n+w\ell_s,\qquad
   \ell_p,\ell_s\ll A^\epsilon v/H_0
\]
with congruences \(p\ell_p=s\ell_s=\Delta\bmod v\).
No choice of representatives changes these relations.
For \(\Delta\ne0\), put \(g=(\Delta,v)\); both ℓ's
have gcd g with v, and a nonzero admissible ℓ
forces \(g\ll A^\epsilon v/H_0\). Each ℓ determines
its prime in one class modulo \(v/g\), giving
\(O(1+Sg/v)\ll Sg/v\) candidates. Summing over
\(O(A^\epsilon v/(H_0 g))\) possible ℓ's bounds
each prime choice count by \(A^\epsilon S/H_0\).
Then n is fixed mod v by X and is in a shorter
interval; \((p,s,n)\) has \(O(A^\epsilon S^2/H_0^2)\)
choices per off-diagonal entry. If \(\Delta=0\) use
the simpler \(A^\epsilon S^2/H_0\) bound for the
partial permutation on the fixed coordinate,
via the gcd argument of §2 (it also covers the
diagonal entries with composite R).

For a fixed physical X of A the nonzero divisor
bound gives \(A^\epsilon S/H_0\) labels \((p,s,n)\).
For each label, the available B cells on its
common coordinate are bounded by the affine
slope count \(f_v(p,s;H_0)\) of the lattice note.
Write \(W_v(X)\) for the sum of these positive
counts for the partial labels at that X.
Cauchy at each X followed by the joint shortest
vector bound (in its one-modulus version) gives
\[
 \sum_{c,X}W_v(X)^2
     \ll A^\epsilon C^2(S/H_0)^2(1+S/H_0^2)^2 .
 \tag{3}
\]
In detail the first factor is \(A^\epsilon S/H_0\)
from #labels at X. For each pair \((p,s)\) there
are \(O(A^\epsilon N/H_0)\) possible X's, and
\(\sum_{p,s}f_v(p,s;H_0)^2\ll
 A^\epsilon S^2(1+v/H_0^2)^2\).
The latter follows by dyadic summation of the
shortest-vector tail \(O(A^\epsilon S^2
\min(1,J^2/v))\) in \(1/\ell_v^2\);
the possible logarithm is absorbed. Summing the
\(O(C)\) levels gives (3). In particular one must
keep \(1+S/H_0^2\) for composite right \(v=R\).

An entry of the mixed Gram is a sum with amplitude
at most \(A^\epsilon H^3 |T_i(X)|\) over the indicated
labels and B cells. Cauchy using the maximal
\(A^\epsilon S^2/H_0\) count above, then Cauchy in X
with (3) and the actual off-zero #585 fourth moment
of this single table \(T_i\), gives
\[
 \sum_c\|Q_{\rm unproj}\|_F^2
 \ll A^\epsilon \frac{H^6 S^2}{H_0}
         \big[(1+S/N) C^2 (SH)^2\big]^{1/2}
         C(S/H_0)(1+S/H_0^2)
 \ll L.
\]
The relative factor apart from \((1+S/N)^{1/2}\) is
\((H/S)(H/H_0)^2(1+S/H_0^2)\), a strict small
power at the actual scales. The bounded dyadic
enlargements used in the counts have only fixed
polynomial costs and are summed against the
genuine original Schwartz tails.
If needed for the opposite placement, the
unprojected PSD stack of the partial family is
already covered by (2). That of the double-band
family has summed squared Frobenius
\(\ll A^\epsilon C^2 S^4 H^6\le L\):
its op bound per c is the sum of the individual
op squares in §1; multiply it by the sum of
individual Frobenius squares to bound the square
of the positive stack. This uses exactly
\(\|B_{ps}\|_F^2\le A^\epsilon C H^2\)
before summing fixed p,s.

## 4. Signed projected stack and pairing

For adjacency sharing the right coordinate, the
two left projectors are exterior contractions on
the Gram; nothing is inserted inside its diagonal
or mixed entry calculation. For sharing the left
coordinate, the projected Gram is
\[
   \sum_{p,s} A_{ps}^* B_{ps}
       - \frac1u\sum_{p,s}
          (A_{ps}^*\mathbf 1)(B_{ps}^*\mathbf 1)^* ,
\]
with the exact indicated sign at each true level.
For a partial family
\(\|A_{ps}^*\mathbf1\|^2=\|A_{ps}\|_F^2\)
on the short support, because each column has at
most one physical value. The sum over p,s is
\(\ll A^\epsilon C S^2 H^3/H_0\) per level,
by its off-zero physical label count \(S/H_0\)
and ordinary full single-color Parseval.
For a double-band B family,
\(\|B_{ps}^*\mathbf1\|^2\le
 A^\epsilon f_u(p,s;H_0)\|B_{ps}\|_F^2\)
before projection, by Cauchy on the allowed rows
in each column. Summing p,s gives
\(\ll A^\epsilon C S^2 H^2\), since \(u/H_0^2\ll1\).
Frobenius Cauchy for the rank sum, its exact
\(1/u\), and \(O(C)\) levels give at most relative
\(A^\epsilon(H/H_0)^2/N\) in all cases containing
a partial family. If neither is partial both
are double-band: use the projected stack operator
sum and aggregate Frobenius sum directly, as at
the end of §3, giving \(\ll L\) without splitting
the projection. These arguments also cover
the transpose and conjugate adjacency.

For opposite marked vertices use the two PSD
stack energies and Frobenius Cauchy as in the
native seven-absorption lemma. A true orthogonal
projector between the two factors is bounded by
the identity in PSD order, and exterior contractions
decrease Frobenius. PSD order also decreases
the Frobenius norm of a positive stack. Thus
the unprojected energy estimates above are valid
for the actual required PSD stacks without
equating an unprojected trace to a projected one.
All these estimates are squared Gram measures on
the original weighted levels. The remaining two
native colored corner factors use the unchanged
original-weight fourth-norm argument with the
same common coloring. This gives the asserted
\(L+\sqrt{L M_{\rm nat}}\) bound.

Neither the two-corner reciprocal factorization
nor the composite \(\Delta\) recovery imposes an
extra cutoff on an unmarked corner. They cannot
be applied term-by-term to arbitrary further marks
in a union over two different target corners.


[Exact native grid, composite recovery, and signed left-rank checker](check-full-u-pure-reciprocal-marks.py).
