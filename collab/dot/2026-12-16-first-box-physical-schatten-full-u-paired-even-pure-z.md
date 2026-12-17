# Pairing the two even-pure dependent clusters in the same full-u norm

Use the unamplified all-n one-axis additive \(u\)-projection,
eight distinct right primes and the four nonzero angle lifts.
In **each** cluster take the odd pure atom, odd vertical with
its genuine \(Z\)-intersection, and even pure atom of the
[even-pure dependent return](2026-12-16-first-box-physical-schatten-full-u-even-pure-z-hybrid-x.md).
Extra local vertical \(R\) gates are allowed. The claimed bound
for this **paired trace block** is
\[
                         \ll A^\epsilon (H^2/N)\mathcal V_4,
                          \qquad \mathcal V_4=N^2S^7H^4 .
\]
It applies only with the four signed full-u terms combined.
This estimate does not cover fully unreduced PPP, an ordinary
one-reduced case, or other right activity/overlap regimes.

## 1. One and the same mixed trace before taking norms

Select the shared-\(X\) omission **slots** once for all four
corners and use the same \(R=\kappa j\) return. Its scalar
\(\kappa\) has already exactly cancelled the omitted coefficient;
keep its sign outside. At most one prime can be omitted on this
unamplified scale. If it is \(u\), use the common indicator
\(u\mid R\); if another slot, keep that slot's local prime-divides-R
condition in its own cluster. Any vertical \(R\) gate is also
local. There is no division by \(R\) in formulating the original
support. Hence an omission never requires selecting different
\(R\)'s or taking an independent alignment in the two clusters.
Use one common ordered eight-color realization, then its exact
constant expectation; the individual Gram square bounds are
uniform in these colors and the stated local masks.

At each \(u,R\), first carry out the exact dependent \(h\)
returns of both clusters. Their shifts \(\gamma/q\) are
independent cluster-local variables, and cancel separately
on their own right edge. Their left reads are retained.
Thus even a shared auxiliary \(q\mid R\) is harmless in its
own right factor (no inverse at R). The \(t,j\) sum is exactly
the same two additive \(u\) projector kernels for the four true
fractions. If \(u\nmid R\), the old alignment \(A_*=0\)
is equivalent to the sum of these two u edges, and the common
trace is the product of the two signed left Grams with the
same \(u,R\). Use the singleton shift \(s=0\) with mass 1.

When \(u\mid R\), all retained right denominators and both
auxiliary \(q\)'s are \(R\)-units (products \(u\) times any
right prime exceed the fixed R support). The independent
\(A_*=0\) is kept **exactly** via the signed common
physical shift identity, with the **same** \(s\bmod u\)
used in both clusters and measure \(1/u\). This identity
follows before any Frobenius estimate from the two actual
right-edge equations and \(R A_*=\lambda_1-\lambda_2+
\lambda_3-\lambda_4\). It is not the product of two shift
averages. In the rare retained-denominator \(R\)-hit cases
the integer edge equation and the actual smaller-modulus
return of the even-pure hybrid preserve a cluster-local
kernel (and these hits cannot coexist with \(u\mid R\)).
The direct one-leg Frobenius bounds already proved for those
hit branches apply to its good and ray coefficient pieces;
no inverse of a hit denominator or false exact matching of
the opposite digits is used.

## 2. The four pairs of even subtable pieces

For each dependent cluster independently make the **exact**
coefficient split of its shifted even table:
\[
     U_\theta^{g}=(T_{p_e}^{\theta}-C_\theta)T_{q_e}
                       -B_0^\theta,\qquad
     U_\theta^{r}=C_\theta T_{q_e}.
\]
The genuine d=0 subtraction stays in \(g\). The dependent odd
d=0 / full-d splitting inside each piece is the same exact
operation as in their separate square estimates.
All resulting \(K^g_{u,R,s},K^r_{u,R,s}\) are left Grams or
signed left kernels, with the counting-measure norms of the
same comparison. Their squares satisfy, separately for each
of the two fixed role/color families,
\[
 \sum_{u,R}\operatorname{Avg}_{s}
            \|K^g_{u,R,s}\|_F^2,\quad
 \sum_{u,R}\operatorname{Avg}_{s}
            \|K^r_{u,R,s}\|_F^2
                        \ll A^\epsilon(H^2/N)\mathcal V_4 .
\]
For \(g\) this is the one-leg square calculation in
[noninteger](2026-12-16-first-box-physical-schatten-full-u-both-even-pure-noninteger-x.md)
(with its genuine nonzero \(X=0\) contribution kept).
For \(r\) this is the one-leg calculation in
[integer ray](2026-12-16-first-box-physical-schatten-full-u-even-pure-integer-ray-x.md),
with its sparse divisor moment on the actual physical diagonal
and exact signed-coset square average. Their bounds hold
**before** optional outside projection on the two left
sides of that leg, so projector contraction is legitimate.
Each may have different cap weights in its two slots.

For each \(a,b\in\{g,r\}\), the actual trace term at fixed
same \(u,R,s\) is the trace pairing of these two selected
kernels, with the prescribed outside additive projections
and orientation. Its magnitude is at most
\(\|K^a_{u,R,s}\|_F\|K^b_{u,R,s}\|_F\) by Frobenius
Cauchy and contraction; conjugation/transposition does not
change the norm. Now sum with the positive underlying level
measure and **same** normalized shift measure, and apply
Cauchy to this product. The result is the product of the
two displayed square bounds to power \(1/2\), hence
\(\ll A^\epsilon(H^2/N)\mathcal V_4\).
In particular for \(u\mid R\) the shift average is
**outside** the product and the two norm squares:
there is no use of a squared average of different shifted
kernels, no cancellation assumed after applying a norm,
and no replacement of a signed alignment by an
independent count.

This pays \(g,g\), both ordered \(g,r\) pairs and \(r,r\)
in the actual paired trace. Sum the finite piece choices,
omissions and common color expectation. The generic
relative exponent is at most \(2h-z=.015420\) at the
worst corner, with the same strict .000580 margin.
The conclusion is a two-cluster bound, not the inference
that a single cluster alone constituted a whole trace
criterion. It does not add the prior raw \(n=0\)
corrections: the all-n one-axis projector here replaces
that bookkeeping exactly.
