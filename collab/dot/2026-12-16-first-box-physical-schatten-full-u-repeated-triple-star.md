# True-level one-axis triple star (3,1,1,1,1,1)

Use the same full-grid additive \(u\)-projection and true
coprime level broadening as
[fourfold star](2026-12-16-first-box-physical-schatten-full-u-repeated-four-star.md).
Take the angular \(d\ne0\) table at every corner **before**
any shared \(X\)-Poisson. A right prime \(p\) appears in three
corners; the other five slots are distinct singleton primes.
Here we estimate only this specified multiplicity-3 layout:
\[
       \ll A^\epsilon(1+S/N)(H/H_0)^3
                           {N\over H^2}\mathcal V_4,
                   \qquad \mathcal V_4=N^2S^7H^4 .
\]
The worst relative exponent is a positive .003510 cost against \(\mathcal V_4\), leaving a .012490 margin under the allowed .016 multiplier.
The true retained \(R\)'s are integers with \((u,R)=1\);
no artificial \(u\mid R\) level belongs to this pre-transform
argument. This does not transfer the general repeated
budget or a different one-/two-axis projected trace.

## 1. Actual angular parts and uniform mixed p bands

Fix a common six-color partition of the single shared \(p\)
role and the five other right roles; average with exact
factor \(6^6\). In a p-corner take the singleton sum in
its own matrix. The true physical angular table off zero
is \(T_p T_i-B_{0,p,i}\) with actual original caps and the
actual same-lift term. At physical \(X=0\) the nonzero-angle
table itself is negligible (both short representatives are
then zero), so exclude this point in both displayed terms
and add only the negligible actual value back. The unshared
corner \(D\) is the same angular difference for two other
singleton sums; use the same physical zero exclusion.
Thus no true same-lift term is declared negligible away
from zero. Its signed contribution is included below.

Use the common \(m=\lceil H_0\rceil\) box partition in the
uniform p-CRT grids \(\theta_x,-\theta_y\) of the full
coprime level. Each block has \(O(C/m^2)\) entries. An
ordinary p cap \(G_{p,L}\) at either true scale has a
Schwartz p-band at this \(m\), and may be bounded in
amplitude by \(H\). Its band difference \(j\) has at most
\(A^\epsilon(S/m)(1+|j|)\) eligible p at each off-zero
physical \(X\), by the true divisor \(p\mid X+c k\ne0\).
The same-lift p-angle part also has this p band:
in its true representative chart
\(p q n=X+c k\) and \(\theta_p=q n/c\bmod1\), with the
short \(n\)-scale \(N/\max(L_p,L_q)\). The fixed p
amplitude after summing q is \(A^\epsilon L_pL_q\) with
Schwartz tail at the band, because p pins the short k
class and q,n divide the resulting nonzero integer.
This is the argument of fourfold star; it works at the
common smaller box width, so the same \(S/m\) envelope
applies uniformly here. Exact high-pass/constant and
mixed real caps are split only where already allowed
by the physical identity.

Choose each p-corner part either a band (ordinary full p
cap times \(T_i\), or its B0 part), or a scalar p digit
times \(T_i\). Write \(\epsilon_i=1\) for the scalar
case. For a fixed band offset the fourth powers of its
block Frobenius norms summed over \((u,R,p,\mathrm{block})\)
are bounded by
\[
   A^\epsilon (1+S/N) C^3 S^3 H^3(H/m)^3
\]
times rapid decay in the offset. Indeed for a full p
cap multiply block area \(C/m^2\), amplitude \(H^4\),
and p multiplicity \(S/m\) by the fixed-cap
[#585](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
fourth moment of \(T_i\) on the **nonzero** physical
\(X\)'s, \(\ll A^\epsilon (1+S/N) C^2 S^2 H^2\).
The B0 version uses \(H^8\) instead of \(H^4 |T_i|^4\)
and just \(O(C^2)\) physical points and levels;
it is smaller by at least \(H^2/S^2\). For the scalar
digit part its aggregated fourth powers are bounded by
\[
                  A^\epsilon(1+S/N) C^3 S^3 (H/m)^2
\]
over all blocks (no band condition), since then there
are \(O(S)\) possible shared p's. A single block
Frobenius is at most \(A^\epsilon\sqrt C S(H/m)\) for
either band part, and \(A^\epsilon\sqrt C S/m\) for
the scalar digit. The inequalities for the B0 part use
\(H^2\le HS\), not a false \(T_i\) factor in its coefficient.
All surviving Schwartz band weights can absorb any fixed
polynomial in the band offsets.

For \(D\) the actual off-zero two-color product has
aggregate squared Frobenius bounded by the mixed
#585 \(m=2\) estimate
\(A^\epsilon(1+S/N)C^2S^2H^2\).
Its B0 sum satisfies the same bound or better:
sup \(O(A^\epsilon SH)\) off zero, total L1
\(O(A^\epsilon CSH)\) per level by its true short m
sum, exactly as in three reduced. Add these two
bounds with the physical zero exclusion maintained.

## 2. Direct forest count with the one-axis projection

Expand the two actual \(\widetilde\Pi_u=I-J_u\) kernels;
the right edges remain plain identities. If \(k\) of
the left edges are \(J_u\), their block restrictions
have op \(\ll m^{-k}\) in the product, since every
row box has \(O(u/m)\) entries. For scalar count
\(E=\epsilon_1+\epsilon_2+\epsilon_3\), fix the surviving
p-band offsets. At the eight endpoint boxes the
remaining relations are the \(3-E\) band edges and
\(4-k\) unbroken projection/identity edges, a forest
because the \(D\) angle always lacks a band edge.
There are \(k+1+E\) components; within a component
all labels follow the fixed modular offsets.
A complete block of one p-angle fixes \(1+\epsilon_i\)
components (if its angle relation is missing, the
external cycle is already broken by \(D\)). Its
multiplicity is at most \(m^{k+E-\epsilon_i}\).
If \(k+E\ge1\), the \(D\) ends lie in different components
and fix two, so its block multiplicity
is \(m^{k+E-1}\). If \(k+E=0\), the existing path forces
the D-box difference to the signed sum of three band
offsets (the shortest representative is bounded by
their absolute sum). In that case its pointwise
possible shared p's are bounded by
\(A^\epsilon S/m\) times the corresponding offset
polynomial, using the actual band aperture; no p grid
is exchanged for another p grid. Thus in either case
the squared D-block sum over configurations is
\[
    \ll A^\epsilon (1+S/N)
          m^{k+E} C^2 S^3 H (H/m)
\]
with the harmless polynomial absorbed by the band tails.

Use two p angles in \(L^4\) over configurations, the
third in \(L^\infty\) and D in \(L^2\), with block
trace bounded by the four Frobenius norms times
\(m^{-k}\). The two p fourth roots together give
\((C^3S^3H^3)^{1/2}(1+S/N)^{1/2}(H/m)^{3/2}\),
times \(m^{(k+E)/2}\), the two corresponding
\(H^{-\epsilon_i}\)'s and offset tails.
For the scalar p digit, the \(m^{-\epsilon_i/4}\)
multiplicity together with its separate constant bound
gives the same \((H/m)^{3/4} H^{-1}\) as used here.
The third p block contributes
\(\sqrt C S(H/m)\,H^{-\epsilon_i}\).
The D square root contributes
\((C^2S^3H)^{1/2}(1+S/N)^{1/2}(H/m)^{1/2}\)
and \(m^{(k+E)/2}\).
Thus \(m^{k+E}H^{-E}\) pays the rank loss \(m^{-k}\)
since \(m\ll H\). Sum the finite masks and all actual
offsets with the rapid decay. This yields
\[
                    A^\epsilon(1+S/N)(H/H_0)^3
                                      C^3 S^4 H^2
\]
as required. With \(S>N\), the exponent simplifies
to at most \(s-2h+.0081\le .003510\).
This true-level proof uses neither the old raw two-axis
projection nor an estimate of a post-Poisson \(R\)-nonunit
component.


[Exact forest and exponent checker](check-full-u-repeated-triple-star.py).
