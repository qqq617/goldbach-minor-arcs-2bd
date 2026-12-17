# True-level one-axis repeated lattice layouts

On the same true-level full-grid one-axis comparison as
[the repeated stars](2026-12-16-first-box-physical-schatten-full-u-repeated-three-two.md),
let \(c=uR\asymp C=NS\), with \(u\asymp N\) prime,
\(R\asymp S\) integer and \((u,R)=1\). All retained right primes
are units at \(c\), and each pair consists of distinct primes.
Keep the actual \(d\ne0\) angular table and the full additive
\(u\) projection at each corner, **before shared-X Poisson**.
This note pays the occurrence pattern \((2,2,2,1,1)\), and the
double-edge subclass of \((2,2,1,1,1,1)\) (both repeated
primes occur at the same two corners). All signs/orientations
and true mixed high-pass cap scales are allowed.

Write \(\mathcal V_4=N^2S^7H^4\). The bounds are respectively
\[
 \mathcal V_4 A^\epsilon(1+H^2/S)(1+S/N)^{1/2},
 \qquad
 \mathcal V_4 A^\epsilon(1+H^2/S)(1+S/N).
\]
The worst relative exponents are positive costs \(+.0103525\)
and \(+.015420\), below the \(+.016\) allowance. In the first
pattern only the triangle plus isolated corner needs the
\((1+S/N)^{1/2}\) factor. These are entire indicated traces,
not subtraces with some rational-equality or angular masks
re-inserted. No estimate of an artificial noncoprime \(R\),
other repeated layouts, or the fully distinct trace is made.

## 1. Composite right level in the shortest-vector average

For distinct right primes \(p,q\) unit at \(c\), put
\[
 \Lambda_v=\{(a,b):a q-b p\equiv0\bmod v\},\quad
 \ell_v=\min_{\Lambda_v\setminus0}\|(a,b)\|_\infty,
 \quad v=u,R.
\]
This lattice has index \(v\) even if \(v\) is composite.
A translated square of side \(O(B)\) in a coset has
\(\ll (1+B^2/v+B/\ell_v)\) points: choose a shortest
lattice vector, extend to a basis, and count parallel
lines then points per line. For any slope lattice of
index \(v'\), its origin-centered square of side \(O(S)\)
has \(\ll1+S^2/v'\) points **primitive in the ambient
\(\mathbb Z^2\)**. Indeed, if the successive-line separation
is larger than the diameter, only the central line can
meet it, contributing at most two ambient primitive
vectors. Otherwise the preceding count is \(O(1+S^2/v')\):
the separation is \(\asymp v'/\ell\), and
\(\ell\ll\sqrt{v'}\). Both statements hold for any slope
lattice in this argument.

For \(\ell_u\le L\) with \(L\ll\sqrt u\), the shortest
chosen direction fixes \(p/q\bmod u\), with \(O(L^2)\)
choices, each coordinate nonzero mod \(u\). For
\(\ell_R\le M\), \(M\ll\sqrt R\), write the shortest
chosen direction \((a,b)=m(a',b')\), with
\(\gcd(a',b')=1\), \(m>0\), and \(d=(m,R)\).
Then \(a'q-b'p=0\bmod R/d\), and both \(a',b'\)
are units at \(R/d\): if a prime divisor of \(R/d\)
divides either, then since both \(p,q\) are units it
divides the other, contradicting primitivity.
There are \(O((M/d)^2)\) directions for fixed \(d\);
a contributing \(d\) is \(\le M\) (multiplicities in
\(m\) do not change the fixed slope). Thus \(p/q\)
is pinned modulo \(R/d\). For both directions
we count the \(O(1+S^2d/(uR))\) ambient primitive
\((p,q)\) in their combined slope lattice, using
\((u,R)=1\); for one direction use the relevant
single modulus. Since \(S^2/(uR)\gg1\), summing
\(\sum_{d\mid R}1/d\le A^\epsilon\) yields
\[
 \#\{(p,q):\ell_u\le L,\ell_R\le M\}
 \ll A^\epsilon S^2
          \min(1,L^2/N)\min(1,M^2/S).
 \tag{1}
\]
When either threshold exceeds its square root use
only the other direction; the single-modulus counts
just proved give (1) there too. Actual right coefficients
remain at their original primes; only this upper counting
bound relaxes ambient primitive points.
Integrating (1) or dyadic summation, for arbitrary common
widths \(B_u,B_R\ge1\),
\[
 \sum_{p,q}\prod_{v=u,R}
        (1+B_v^2/v+B_v/\ell_v)
 \ll A^\epsilon S^2
         (1+B_u^2/u)(1+B_R^2/R).                 \tag{2}
\]

## 2. Actual angular pair stack

For fixed \((u,R)\) and one pair of actual caps, write
\(U_{pq}=T_pT_q-B_{0,pq}\) off physical \(X=0\). The
actual \(d\ne0\) table at \(X=0\) itself is negligible:
both genuine short Poisson lifts then vanish. Thus the
two terms on the right alone are restricted to \(X\ne0\)
before projection. See the [fourfold-star identity](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md)
for the exact same-lift formula and tail justification.
We show that, with a positive bound \(L_p(c)\) independent
of orientation and of other slots,
\[
  \max\left(\left\|\sum_q U_{pq}U_{pq}^*\right\|_{\rm op},
             \left\|\sum_q U_{pq}^*U_{pq}\right\|_{\rm op}\right)
   \le L_p(c),\qquad
  \sum_p L_p(c)\ll A^\epsilon C S^2 (H^2/N)(1+H^2/S).
 \tag{3}
\]
The same is true after the additive \(u\) projection:
insert its PSD contraction between the factors, and use
the exterior contractions. For a shared slot that varies
in the first position rather than the second, relabel the
right pair and its corresponding caps. Each of the
finite true cap choices may be bounded simultaneously.

For the **unrestricted** ordinary product \(T_pT_q\),
write the full two-axis frequency matrix \(M_{pq}\) for
the two short digit labels on the two primes. Each
unit multiplier in its CRT coordinate is a permutation,
and physical Fourier inversion is unitary on each axis
with overall matrix scalar \(\sqrt c\). The Schur bound on
\(M_{pq}M_{pq}^*\) expands an entry of the first row as a
short digit label \(\xi_u\) in its fixed coset, \(O(f_u)\)
choices, and for each label picks the second label with
equal \(R\) coordinate, \(O(f_R)\) choices, where
\(f_v=1+H^2/v+H/\ell_v\). The adjoint stack has the same
bound by exchanging axes; column sums follow by Hermitian
symmetry. A minus sign in one short digit merely reflects
its interval. Phases and weights are bounded by the actual
cap envelope, and this includes scalar zero subtractions
in the definition of each full ordinary \(T_p\). Thus
one may use \(c\sum_q O(f_u f_R)\) in \(L_p(c)\) for this
part. By (2), its sum is the RHS of (3), since \(H^2>N\)
throughout the range. To restrict this ordinary matrix
to off-zero cells subtract its single physical origin
entry. Its rank-one stack contributions have total
at most \(O(S^2 H^4)\), dominated by (3). This
rank-one origin removal is made **before** the additive
projection, not from its rephased matrix.

For \(B_{0,pq}\) on \(X\ne0\), let \(J=\max(L_p',L_q')\)
for its actual cap lengths (primes in corresponding
fixed scale roles). The two angles have simultaneous bands
\(\|\theta_p\|,\|\theta_q\|\ll 2^j/J\), each with
arbitrary Schwartz dyadic tails. In fact the genuine
representatives give \(pq n=X+c k\), with
\(|n|\lesssim N/J\), and both angles are \(q n/c,p n/c\bmod1\).
The pointwise amplitude is \(\ll A^\epsilon L_p'L_q'\le
A^\epsilon J^2\), with the asserted tails; use the
nonzero integer \(X+c k\) and one k class modulo p,
as in the linked formula. The two angular windows on
a row or column are on the independent uniform \(p,q\)
CRT grids for the same \(v=u\) or \(R\). Fix the other
axis. Counting the new coordinate is exactly the affine
slope lattice count with width \(2^j v/J\) in each
grid, with modular wrap split into a bounded number of
intervals (or a polynomial in \(2^j\), harmless).
Schur for the positive band entry majorant bounds
its squared operator norm by
\[
 A^\epsilon J^4
   \prod_{v=u,R}(1+v/J^2+(v/J)/\ell_v).
\]
Sum tails with ample decay. Using the sum of these
individual squared op bounds for the stacked B0 matrix
is legitimate on either side. Its total over \(p,q\)
by (2) is
\[
 \ll A^\epsilon S^2 J^4(1+u/J^2)(1+R/J^2)
 \le A^\epsilon S^2(H^2+u)(H^2+R).
\]
This is the same budget as (3), since \(c\asymp uR\).
In particular the factor \(R/H_0^2\) is not assumed
\(\le1\); we use the same-lift amplitude at its actual
\(J\), not \(H^2\) at both cap widths. Combine the
ordinary, origin and B0 stacks by the PSD inequality
\((A+B)(A+B)^*\preceq2AA^*+2BB^*\), also for adjoints.
This proves (3) with all off-zero and projection
conventions kept.

## 3. Frobenius corners and layout summation

Use the same bounded expectation over a single ordered
color assignment for the distinct right roles. All
singleton colors may be summed in their own corner
first; distinct roles cannot occupy the same prime.
Complex conjugation and transpose orientations are
fixed per layout. Square energies of an actual angular
corner (after contraction if appropriate) in the
following three types are:
\[
 \begin{array}{c|c}
 \text{aggregated labels along with }(u,R)&\text{square energy}\\
 p\ \text{one fixed prime, one singleton collective slot}
   &\ll A^\epsilon C^2(SH)^2\\
 p,t\ \text{two fixed primes}
   &\ll A^\epsilon C^2(SH)^2\\
 \text{neither fixed (two singleton collective slots)}
   &\ll A^\epsilon(1+S/N)C^2(SH)^2 .
 \end{array}                                                   \tag{4}
\]
For the first two ordinary products use
\(\sum_p|T_p|^2\ll A^\epsilon SH\) off zero and
ordinary full single-color Parseval, or that pointwise
bound twice; for the last use canonical
[#585](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
off-zero \(m=2\) at modulus scale \(C\) and fixed caps
(the true levels have divisor-level multiplicity).
For B0 use \(A^\epsilon S (L_p' L_q')^2/J\) for the
pointwise fixed-prime square sums, or, for a free
corner, the pointwise \(A^\epsilon SH\) and total
\(A^\epsilon C SH\) per-level L1 bound.
These are the true nonzero-divisor B0 counts in
the fourfold-star note. No two cap coefficients
depend arbitrarily on the modulus or point.

If \(A_q,B_q\) share q, (3) gives at each level
the mixed trace bound \(\sqrt{L_p(c)L_t(c)}
\|U\|_F\|V\|_F\) with the two remaining matrices,
when their other labels are \(p,t\).
For adjacent vertices this is the stacked op bound
for \(\sum_q A_q B_q^*\) or its adjoint orientation;
for opposite vertices use Frobenius Cauchy on the
two factors such as \(A_qU^*\), \(B_q V^*\).
The argument is on the signed trace; no absolute
expansion of the projection kernel or equality
of the two cap matrices is needed.

There are three graphs on four vertices with three
repeated-prime edges, each vertex of degree at most
two and no loops.
* **Path:** corners \(U_p,A_{pq},B_{qt},V_t\).
  Sum \(q\) by the mixed trace bound, then
  Cauchy in \(p,t\) separately and in \((u,R)\).
  The two end energies are the first line of (4).
* **Triangle and isolated:** corners \(A_{pq},B_{qt},
  U_{tp},V\). Keep both \(p,t\) until after the q stack.
  Cauchy in \(p,t\) separately as a joint pair,
  using \(\sum_{p,t}L_p L_t=(\sum_pL_p)^2\);
  then Cauchy in \((u,R)\) uses the second and
  third lines of (4).
* **Double edge and single edge:** corners \(A_{pq},
  B_{pq},U_t,V_t\). Stack now on the **pair** \((p,q)\)
  using \(\sum_p L_p\) in both op bounds exactly
  as above. Cauchy in \((u,R,t)\) uses two first
  lines of (4).

These are all placements including diagonal instances,
since a single prime never occurs twice at one corner.
With just a repeated double edge and two isolated
vertices, use the last argument with both end energies
the final line in (4). In all cases multiplication of
(3) and the roots of the indicated total energies
gives the stated \(\mathcal V_4\) ratios. There is no
separate insertion of rationally equal or distinct
slots: the entire repeated family at these true
levels is estimated on its own matrix trace.

The [companion checker](check-full-u-repeated-lattice.py) verifies composite reduction,
affine angular-grid congruences, multigraph layouts
and exact parameter corners. It is not a substitute
for the asymptotic lattice/stack proof.
