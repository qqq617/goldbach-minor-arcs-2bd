# The shifted even-pure integer ray: a square-Gram estimate

Use one dependent cluster in the precise sense of
[even-pure Z hybrid](2026-12-16-first-box-physical-schatten-full-u-even-pure-z-hybrid-x.md):
odd pure \(p\), odd vertical \(q\) with that actual \(Z\)-gate,
and even pure \(q_e\); returned \(R\asymp S\) is unamplified.
Use the same positive full-grid additive \(u\)-projection,
all original numerators, exact shared-\(X\) transformation
and four combined additive projector terms. This note
bounds the **deleted even integer-ray subtable**
\(C_\theta T_{q_e}\) of
[both-even-pure noninteger](2026-12-16-first-box-physical-schatten-full-u-both-even-pure-noninteger-x.md),
where \(\theta=\gamma/q\). For either cluster orientation
its left Gram \(K_{\rm ray}\) satisfies
\[
 \sum_{u,R}\mathop{\mathrm{Avg}}_{\text{actual signed shifts}}
       \|K_{\rm ray}\|_F^2
              \ll A^\epsilon (H^2/N)\mathcal V_4,
                   \qquad \mathcal V_4=N^2 S^7 H^4 .
\]
There is no shift average for \(u\nmid R\). For \(u\mid R\)
the measure on \(s\bmod u\) is exactly the common physical
shift average of the hybrid proof; the **square is inside**
this average. No claim about a fully unreduced cluster
or arbitrary other activity follows.

## 1. Exact ray split and fixed cap modes

Use the true \(h\)-resummation of the even-pure hybrid,
with its local \(R/Z\) restrictions, signed representative
\(\gamma\) and exact \(1/q\) gamma coefficient. In the
shifted even digit table, integer \(a_e/p_e\) can only
be zero: \(|\gamma|\le(q-1)/2\) and the genuine short cap
reads \(a_e+p_e\gamma/q\). Thus the table is exactly
\(C_\theta T_{q_e}\) with \(C_\theta=\sum_{p_e}\psi_{p_e}(p_e\theta)\)
(the even conjugation is transported throughout).
All nonzero contributions here have \(|\gamma|\ll H A^\epsilon\).
The \(q_e\) table is the **unchanged** single-prime cap
at its short digit, and its zero digit vanishes by the
true high-pass. If splitting either high cap into its
two ordinary smooth modes, omit that zero digit in
both modes, where their original zero values cancel.
In the odd **full-d** part the q-digit is the exact
\(-\gamma\), and the p-table is likewise the actual
unchanged single-prime high-pass at its other short
digit. Its zero digit \(a=0\) is absent.
The odd \(d=0\) subtraction is a separate term, bounded
below; it is not silently left out of the nonzero-angle
table.

For the main full-d odd part, first split the \(p_e\)
cap in \(C_\theta\) into its two ordinary high-pass
scales \(J\in\{H,H_0\}\). At each scale extract the
smooth \(y=S\theta/J\) mode of that **actual** \(p_e\)
cap sum. Its compact support and all fixed derivative
norms in \(y\) are \(O(S)\), including arbitrary
permitted original prime weights and fixed role colors.
Its Fourier coefficients are \(S b_{R,\zeta}\), with
\(|b_{R,\zeta}|\ll_A(1+|\zeta|)^{-A}\); a local
level scalar such as a retained \(R\)-mask may stay in
these outside coefficients with no growth. A common
fixed smooth support in \(y\) can be retained for each
mode (equal to 1 on the true support), so no long
\(\gamma\) interval is introduced by this separation.
Sum the modes absolutely at the end. At each mode
the only \(\gamma,q\) factor on the left kernel is now
\[
  W_u(\rho)=\sum_{q\sim S}{S\over q}
       \sum_{\gamma\bmod q}
           \psi_q(-\gamma)\,
           \chi\!\left({S\gamma\over q J}\right)
           e\!\left({\zeta S\gamma\over qJ}\right)
           e_u(\rho\gamma\bar q),\qquad \rho=x-x' .
\]
The signed representatives for \(\gamma\) may be summed
as short integers. True local filters on \(q\), including
\(q\mid R\) or its omission, are permitted here.
Split its genuine q cap in the same finite ordinary
scales if needed. The effective short length is
\(\min(J,L_q)\), and differentiation of the extra mode
is bounded on that scale by fixed powers of \(1+|\zeta|\).
Thus the standard off-zero single-prime divisor bound
[#585 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
applies literally to this actual cap:
\[
 |W_u(\rho\ne0)|\ll A^\epsilon(1+|\zeta|)^B S,
                   \qquad |W_u(0)|\ll A^\epsilon S H .
\]
This is a pointwise bound, not an aggregate moment on an
arbitrary cap depending on \(u\).

The remaining full-d main Gram kernel in each mode is
\(W_u(x-x')L_R(x,x')\), up to \(b_{R,\zeta}\).
Here \(L_R\) is the right Gram of the two unchanged
single-prime p and \(q_e\) matrices (coefficient size 1),
with denominator of the latter sign incorporated in its
digit \(b\). Their two right modes agree exactly when
\(q_e a+p b=R k\) for an integer \(k\). The common
\(\gamma/q\) shift cancels in this right matching.
The two numerators in \(L_R\) are true short nonzero
\(a,b\), with distinct prime denominators, independent
of the \(p_e\)-sum in \(W\).

## 2. Off-diagonal and odd zero-angle ray term

For retained units, the ordinary single-prime op and
Frobenius estimates (the reduced estimates with
coefficient 1 instead of \(H\)) give
\[
                \|L_R\|_F\ll
                          A^\epsilon C S H^{3/2}/\sqrt u,
                           \qquad C=uR\asymp NS.
\]
They follow from degree \(O(H S/u)\) in a left bucket,
\(O(H)\) in a right bucket, and ordinary rational label
injection for \(u\nmid R\). On \(u\mid R\), exact signed
physical shifts are taken as in the hybrid, and the
Frobenius bucket can cost \(\sqrt H\) more; op is
unchanged. Off the diagonal \(x=x'\), multiply by the
literal bound \(O(S)\) for \(W\) above. Aggregating the
squares gives relative \(1/H\) on ordinary levels;
artificial \(u\mid R\) contributes an extra \(H\)
but has \(1/u\) fewer \(R\)'s. Thus it is smaller too.

For the odd \(d=0\) subtraction in the ray,
\(|\gamma|\ll H A^\epsilon\) still holds from the even
shifted digit. Its odd coefficient is \(O(H/S)\)
per label. The even constant shifted-p sum gives
coefficient at most \(S\) in the remaining q digit
table (which has zero original digit absent).
On noninteger odd labels use the earlier shifted-prime
op/F bounds; right orthogonality excludes any odd
integer ray here when retained primes are \(R\)-units:
its right unshifted value is zero, whereas the other
digit is nonzero and \(O(H A^\epsilon)\ll R\).
Thus after \(q^{-1}\) and the genuine \(O(H)\) gamma
values its Gram bound is
\(\ll A^\epsilon C S H^{7/2}/\sqrt u\) and
\(\sqrt H\) larger on artificial cosets.
The squared relative budgets \(H^3/S^2\) and
\(H^4/(NS^2)\) are harmless. This separate subtraction
is not part of the main diagonal saving.

## 3. Sparse weighted moment on the diagonal

At a physical diagonal \(x=x'\) the common gamma
shift cancels, and \(W_u(0)\ll SH\). For a fixed
returned integer \(R\), define
\[
 F_R(z;u)=\sum_{\substack{D=pq_e\\0<|k|\ll H A^\epsilon}}
            \Psi_R(D,k)e_u(z k\bar D),\quad
 \Psi_R(D,k)=\sum_{\substack{\text{own }p,q_e\text{ slots}\\
                              q_e a+p b=R k}}
                          \psi_p(a)\psi_{q_e}(b).
\]
Conjugations and signs of the retained actual caps are
included as appropriate. Original unit restrictions
depending on \(R\) may be retained in these fixed-\(R\)
coefficients; \(u\)-unit restrictions are exactly the
standard condition on \(D\) in the moment (both its
prime factors exceed the prime \(u\) on this scale
anyway). For each ordered \(p,q_e,R,k\), the equation
determines \(a\bmod p\), hence at most one short \(a\)
and one \(b\). At most two orders per \(D\) cost a
constant. **Only nonzero** \(q_e a+p b\) is used for
the divisor count: if it were zero, distinct primes
would force both short digits zero, excluded by the
two true high-pass caps. Thus \(k\ne0\), and \(k\)
is shorter than both factors of \(D\), so primitive.
Counting \(R\) as a divisor of the actual nonzero
integer for each \((p,q_e,a,b)\) gives
\[
             \sum_R\sum_{D,k}|\Psi_R(D,k)|^2
                       \ll A^\epsilon S^2 H^2 .
\]
This is sharper than summing arbitrary coefficients
of size 1 over all \(R,D,k\).

For clarity the weighted \(m=1\) moment used here
follows with this **actual energy input** from
[#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)
by the \(m=1\) representative construction of
[#573](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md).
At fixed \(R\) keep \(\Psi_R(D,k)\) as the coefficients,
rather than replacing their energy by \(S^2H\).
The representative factor is \(V\asymp S^2/H\);
the real reciprocity factor is removed by the same
bounded-scale modes since \(|k|V/D\ll1\).
Each \(k\ne0\) is a unit on both factors of \(D\),
so primitive projection and exact local Parseval
give \(E_D\ll\sum_k|\Psi_R(D,k)|^2\) in each
absolute mode, with a uniform integrable envelope.
Apply #571 to these actual energies with
\(T^2\asymp N^2 V\), modulus cap \(\asymp S^2\);
divide by the \(V\) representatives.
All levels here have u prime and \(z\ne0\) means a
true unit; this gives
\[
      \sum_{u\asymp N}\sum_{z\bmod u}^{*}|F_R(z;u)|^2
           \ll A^\epsilon (N^2+S^2H)
                                  \sum_{D,k}|\Psi_R(D,k)|^2 .
\]
The cap arrays are fixed **per \(R\)** and independent
of \(u,z\); there is no weighted #585 claim with
an arbitrary sample-dependent cap.

For \(u\nmid R\), \(L_R(x,x)=R F_R(R x;u)\)
and \(x\ne0\) maps bijectively to nonzero \(z\).
Multiply the two displayed bounds by \(O(R^2 S^2 H^2)\)
for the square of the Gram amplitude including \(W(0)\).
Relative contribution is at most
\[
                   S H/N^2 .
\]
For the single physical row \(x=0\), do not use a
nonzero-\(z\) moment. At fixed \(R\), the true right
matching of two short prime tables has
\(O(A^\epsilon S H^2)\) pairs by the right residue
bucket \(O(H)\). Thus \(|F_R(0;u)|\ll A^\epsilon S H^2\).
Counting **one row** and the levels gives
relative \(H^2/N\). This physical row computation
is not a statement about the even table's physical
\(X=0\) value or its separately subtracted d=0 angle.

## 4. Nonunit signed coset and remaining R hits

When \(u\mid R\), retain and average the **actual** common
physical shift \(s\bmod u\) as in the even-pure hybrid.
For a mixed trace, first use Frobenius Cauchy at each
fixed \(u,R,s\), then Cauchy over the positive
\((u,R,s)\) measure. It suffices to bound the sum of
**squares** of a ray Gram with the actual \(1/u\)
shift measure; no cancellation of a sum of different
shifts is asserted. On its diagonal \(x=x'\), the
ordinary \(x\)-phase is now 1 because \(u\mid R\),
and the common shift contributes exactly
\(e_u(s k\bar D)\) on the same true R match.
The gamma shift still cancels across the cluster,
so \(W_u(0)\) is unchanged. There are \(u\) identical
diagonal positions \(x\), cancelling the \(1/u\)
**outside** their squared values. Therefore the
signed-shift diagonal square sum is bounded by
\[
 \sum_{\substack{u,R\\u\mid R}} R^2 |W_u(0)|^2
                     \sum_{s\bmod u}|F_R(s;u)|^2 .
\]
For \(s\ne0\) apply the same weighted moment and
nonzero-\(q_e a+p b\) energy count (the restriction
\(u\mid R\) can be dropped therein by positivity).
For \(s=0\) use the same crude single-coordinate
bound as before and retain the actual \(S/u\)
count of returned \(R\) multiples if needed.
This closes the artificial diagonal without
replacing an exact alignment by an assertion
about absolute Fourier coefficients.

If returned \(R\) hits a retained prime, treat the
same actual rank/short-modulus branches as in the
even-pure hybrid. For explicit compatibility, a hit
of odd pure \(p\) forces its digit \(a=0\) and the
full-d cap vanishes; the \(O(H/S)\) odd zero-angle
coefficient is retained, with the actual other
integer slice \(R/p\mid m\). A hit of an even
denominator prime \(\ell\) forces \(m=\ell m'\);
split the remaining retained labels at bounded
\(R/\ell\) rather than inverting \(\ell\).
The ray coefficient at that **fixed** hit slot is
bounded at its true shifted aperture, so the same
direct two left \(L^2\) bounds \(\ll SH\) after
cancelling \(\ell\) apply; \(u\mid R\) cannot occur
simultaneously. This gives
\(\|K_{\rm hit}\|_F\ll A^\epsilon R S^2H^3\),
whose aggregate squared relative budget is \(H^2/N\).
A hit of the shared auxiliary q alone needs no
right inverse, exactly as in the hybrid.
These counts maintain all true local masks and
do not use cancellation across retained-hit sectors.

All scalar-mode averages are absolute with rapid
coefficient envelopes. Each displayed square budget
is smaller than, or equal to, \(A^\epsilon H^2/N\).
This proves the ray self-bound separately from the
noninteger-piece argument.

[Finite phase and exponent checker](check-full-u-even-pure-integer-ray.py).
