# Two reduced corners: opposite Frobenius/operator pairing

In the same all-n, unamplified, eight-distinct full-grid additive
\(u\) projection as [three reduced](2026-12-16-first-box-physical-schatten-full-u-three-reduced-x.md),
start with four nonzero lifts. Select all-dynamic atoms at the six
local right slots: each is pure additive or vertical; any extra
vertical gates are \(R\)-only (no \(H_i,d_i\)-dependent odd
\(Z\)-constraint). Take exactly two vertical slots in **different
corners**, and at least one pure odd slot in each cluster.
Combine the four signed additive \(u\)-projector pieces exactly.
Then this selected block is
\[
                      \ll A^\epsilon {H^2\over N}\mathcal V_4,
                  \qquad \mathcal V_4=N^2 S^7 H^4 .
\]
Worst relative exponent .015420. This includes PPV/PPV, PVV/PPP
with sole pure odd in PVV, and variants with the reduced corner
odd rather than even. Two odd vertical slots in the same
corner would leave an \(H_i\)-independent cluster, which is
separately annihilated by the
[sole-even result](2026-12-16-first-box-physical-schatten-full-u-sole-even-pure-annihilation-x.md);
it is not counted as two reductions. No fully unreduced
PPP/PPP estimate or unknown-norm absorption is asserted here.

## 1. Exact return for all these placements

Keep the actual full \(X\) omissions and \(PQ/(Df)=\kappa\)
which cancels their scalars before returning to
\(R=\kappa j\asymp S\). Any omitted-prime mask is local to
that slot or global \(u\); the extra vertical \(R\)-gates
are local to their measured slots. At an even vertical
slot, its nonzero \(d\) is a unit at the even right prime
except on negligible Schwartz tails; thus exactly
collapse its full nonzero angle sum. When an odd corner
has a vertical slot, orient its only pure odd as \(p_i\)
by the true whole-angle swap and collapse the \(q_i\)
vertical angle. These identities are for the real
unsplit high-pass hats, with the original \(n\) cutoff
independent of \(d\). No other angle is collapsed.

In a cluster \(i=1,3\), split its odd denominator into
\(D_i=b_o f_o\), odd vertical product \(b_o\) and odd pure
product \(f_o>1\). Set \(b_e=q_{i+1}\) if the even slot is
vertical and 1 otherwise, and \(P_e=D_{i+1}/b_e\).
The actual lift is \(V_i=b_o b_e b\). In the \(n_i\)-Poisson
integral complete the whole \(H_i=u h+\) fixed class progression.
The combined \(h\)-phase of the pure odd slots is
\(e_{f_o}(R b h\,\overline{P_e})\); this follows by cancelling
\(b_o b_e\) against the original right denominators, not
by omitting their vertical conditions. The even pure
phase, if present, is independent of \(h\).
Exact Poisson samples \(n_i=b_o a_i\),
\(P_e a_i\equiv R b\bmod f_o\), with its \(D_i\) Jacobian
cancelling \(1/D_i\). The other numerator becomes
\(n_{i+1}=b_e a_{i+1}\), and exactly
\[
                      P_e a_i-f_o a_{i+1}=R b .
\]
Any surviving pure \(q_i\) \(d_i\)-twist reconstitutes
\(e_{q_i}(n_i d_i\bar p_i)\), by that congruence modulo
\(q_i\). A surviving even pure twist returns
\(e_{q_{i+1}}(-n_{i+1}d_{i+1}\overline{p_{i+1}})\), since
\(D_i n_{i+1}=-R V_i\bmod q_{i+1}\). The fixed \(u\)
phase of each \(H_i\) offset returns by the exact same
reciprocity as in the reduced-prime and three-reduced
proofs, now with \(a_i/f_o\) as the odd fraction.
No \(R\)-inverse or affine change of the real cap is used.

The first-cluster residual is \(e_u(U\lambda_1)\),
the second \(e_u(-t\lambda_3)\), where
\(\lambda_i\) now are the four returned fractions
\(a_i/f_o,\ a_{i+1}/P_e\).
With the old \(u\) phase their sum equals
\(t(\lambda_1-\lambda_4)+j_1\lambda_1+j_2\lambda_2
  +j_2R A_*\bmod u\), where \(A_*=0\) is the true
left alignment and
\(R A_*=\lambda_1-\lambda_2+\lambda_3-\lambda_4\)
in the unit-denominator congruences.
Thus summing \(t,j\) exactly gives the two true full-grid
additive projectors as in those proofs. All retained
fractions are nonzero mod \(u\). An original or inserted
zero \(V_i\) makes the two exact rational fractions in
its cluster equal, so disjoint denominators and short
numerators force both numeric zero, killed by the
combined projection. No such claim is made for an
individual additive rank term.

If \(R\) hits a **reduced retained** prime, that corner's
short numerator is a multiple of the hit prime by the
integer relation, hence zero and killed. If \(R\) hits
one of the two unreduced denominators, that prime likewise
divides the actual short (unreduced) numerator. Orient the
hit prime as \(q\) by the full angle swap on that corner
(conjugated on an even corner). Its \(d\)-phase is now 1,
so the entire nonzero angle sum equals \(-W_0\), giving
an additional prime reduction. Cancelling that prime
preserves the actual rational phase, both \(R\) edge
polynomials and both \(u\) masks. The hit condition is
local to the removed prime. \(R\asymp S\) cannot hit
two distinct right primes and cannot hit a right prime
simultaneously with \(u\) (their products \(\gg S^2\)
or \(\gg NS\) exceed the fixed support). Thus this
is covered by the ordinary three-reduced matrix estimate,
which uses only three reduced tables and one unreduced
table regardless of their placement. \(R\) may hit an
already removed prime without any change to its table.
These distinctions do not invoke a nonunit inverse.

## 2. Actual signed trace and independent unreduced caps

Apply one common eight-color selector to all ordered right
slots, averaging with its exact constant factor. For each
coloring, omitted slot and true vertical \(R\)-constraint,
the surviving matrices factor as reduced corner tables and
full nonzero-angle unreduced corner tables.
A reduced table's effective coefficients have size \(O(H)\)
after summing its bounded removed-prime weights; an
unreduced table retains its **actual signed** \(d\ne0\)
sum. In the generic retained-unit branch an omitted-prime
gate cannot filter an unreduced prime: an active pure slot
cannot be omitted, and an external even retained prime
that is omitted would divide \(R\), already handled above.
Thus the unreduced tables used in the ordinary aggregate
moment have fixed caps and color weights independent of
the level, with only the usual coprime-denominator condition.
No vertical \(R\)-gate occurs in such an unreduced corner.

If \(u\nmid R\), the full alignment \(A_*=0\) is equivalent
to the sum of the two u edges, so the sum is the actual
factored mixed Schatten trace. If \(u\mid R\) retain that
extra alignment **as an exact signed average**, not by
a Fourier coefficient majorant:
\[
   1_{A_*=0\bmod u}
     ={1\over u}\sum_{s=0}^{u-1}
           e_{uR}\big(s(\lambda_1-\lambda_2+\lambda_3-\lambda_4)\big).
\]
It is the common physical shift \(X=R x+u y\mapsto X+s\)
in all four corner tables; their conjugations give exactly
the displayed signs. This preserves the actual \(d\ne0\)
cancellation at \(X+s=0\) in each unreduced corner, and
the unchanged additive projector on \(x\).
Each shifted coset has multiplicity \(u\), as in three
reduced. The trace estimate below is uniform in the
shift, so the normalized average adds no count.

## 3. Two operator norms, not four equal Hölder exponents

Regardless of placement, for the two reduced factors use
operator norms and for the two unreduced use Frobenius:
\[
       |\operatorname{tr}(A_1A_2^*A_3A_4^*)|
       \le \prod_{\rm reduced}\|A_i\|_{\rm op}
                    \prod_{\rm unreduced}\|A_i\|_F .
\]
This is Schatten Hölder with exponents \(\infty,\infty,2,2\),
also valid for the actual row projections.
At \(C_R=uR\asymp C=NS\) the same genuine degree counts
as in three reduced give each reduced op square
\(\ll A^\epsilon C H^4 S/u\), uniformly for either a
unit level or an artificial shifted coset. The unreduced
matrices use the off-zero \(X\) decomposition proved there:
the actual \(U(0)\) is negligible because both short
physical representatives are zero and hence in removed
\(d=0\); do not bound its separate \(T_pT_q\) and zero-angle
parts at zero. On ordinary levels, the exact fixed-cap
#585 off-zero \(m=2\) aggregate plus the true zero-angle
Frobenius bound yields for either unreduced table
\[
            \sum_{u,R}\|U\|_F^2
                \ll A^\epsilon (1+S/N) C^2 S^2 H^2 .
\]
Both tables may have different fixed weights. Cauchy over
levels in this product (not a supremum of both Frobenius
norms) and the uniform reduced op squares give relative
\(H^2/S(1+S/N)\ll H^2/N\).

At \(u\mid R\) the exact \(X+s\) coset shift preserves the
signed off-zero bound, with \(U(0)\) still treated
separately. Each unreduced per-level square is at most
\(A^\epsilon C S^3H^2\): the single-prime \(L^2\) on a
coset uses the mod \(R\) bucket \(O(H A^\epsilon)\),
and the true \(d=0\) coset has at most one short
\(m\equiv s/(pq)\bmod u\) per pair with bounded
Schwartz tails. Thus this is the per-level bound of
three reduced, uniform for each shift. Counting only
\(O(C/N)\) returned levels on \(u\mid R\), the same
two reduced op factors and the two ordinary Frobenius
factors give relative \(H^2/N\). Average the common
shifts, colors and finite omission layouts without loss
of the strict .000580 exponent margin.

[Exact checker](check_first_box_physical_schatten_full_u_two_reduced_x.py) audits the mixed placements and exact R-hit returns.
