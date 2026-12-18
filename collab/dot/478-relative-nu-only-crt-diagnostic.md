# #478 clean relative H: one-sided ν return has two distinct CRT roots (diagnostic only)

This checks the actual one-sided ν Voronoi idea on the trivial-character unraised both-active sheet, \(d_1=e=1\). No ordinary bound follows. In particular the proposed \(\lvert x\rvert\)-modulus convolution and each numerical candidate based on it are withdrawn. Nothing here changes the verified previous scopes.

Write \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT=R'P'\). For a fixed even weight and the actual same-sign holomorphic orientation, the negative trace indices reflect simultaneously to positive \(n=|\nu|, AD\). Then the exterior signed k atom is \(e_{R'}(\epsilon n\bar k)\), with the bar modulo \(R'\). The exact-divisor holomorphic Voronoi at denominator \(R'\) switches the first cusp from \(\infty\) to \(W_{P'}\infty\) and gives the phase \(e_{R'}(-\epsilon k \overline{P'}n')\) there. This sign is the same for the conjugate first coefficient (apply the ordinary identity to input \(-\epsilon\bar k\) and conjugate). One may use KMV Appendix A.4 with the determinant-normalized \(W_{P'}\), and the Voronoi scalar \(2\pi i^\kappa/(R'\sqrt{P'})\). After a full legitimate old/axis restoration the same-cusp Petersson modulus would be \(c=N L\). This diagnostic starts from that reopened full trace and does not supply any mask restoration on projected new geometry.

Define the integer \(\iota=P'\overline{P'}_{R'}\) modulo \(N\). It satisfies \(\iota=1\pmod{R'}\), \(\iota=0\pmod{P'}\). The phase lift to \(c\) is exactly \(e_c(-\epsilon k L\iota n')\); it is not \(e_c(-\epsilon k L n')\). In particular it is not legitimate to cancel \(P'\overline{P'}_{R'}\) in a numerator now taken modulo \(N L\).

Open \(S_c(n',AD)\) in a unit \(X\bmod c\). Expand the actual left comb \(D\equiv\epsilon T h\pmod Q\) as \(Q^{-1}\sum_{z\bmod Q}e_Q(zD-\epsilon Tzh)\). Poisson in the actual two independent integer variables \(n'\) and \(D\), each at modulus \(c\), gives the locks
\[
m_0\equiv X-\epsilon k L\iota,\qquad n_0\equiv A\bar X+T L z\pmod c .
\]
The complete residues cancel the two Poisson denominators in these locks, so their real length factors are the actual dual spectral n and D lengths, not those lengths divided by \(c\). The Petersson \(1/c\) and the original comb \(1/Q\) are separate and remain.

Define signed integers \(x=m_0+\epsilon k L,\ y=m_0\), so \(X\equiv x\bmod R'L\) and \(X\equiv y\bmod P'L\); in particular \(x\) is a unit at \(r,t_1\), \(y\) is a unit at \(p,t_2\), and both are units modulo \(L\). The \(L\)-lock is \(L\mid xn_0-A\). On this lock let
\[
E=(xn_0-A)/L,\qquad F=(yn_0-A)/L=E-\epsilon k n_0,\qquad
Ey-Fx=\epsilon k A .
\]
Then the second lock has a solution \(z\bmod Q\) iff \(t_1\mid E\) and \(t_2\mid F\). In that case the unique actual h address \(u=Tz\bmod Q\) satisfies
\[
u\equiv E/x\pmod r,\qquad u\equiv F/y\pmod p.
\]
To see both directions, use \(X=x+\epsilon k L(\iota-1)\), divide \(Xn_0-A-T L zX\) by \(L\), then reduce the quotient modulo \(r,p,t_1,t_2\). This never divides by \(L\) modulo any prime and remains valid if \(L\) shares one of the four true marks.

Only on the further \(p\nmid x\) branch is the h phase equal to
\[
e_Q(-\epsilon h E\bar x)\,
e_p\!\left(hkA\,\overline{rxy}\right).
\]
The second nonconstant factor follows from \(Ey-Fx=\epsilon k A\); it cannot be discarded. On \(p\mid x\) only the stated two genuine CRT residues should be used. For fixed \(L,x,y\), write \(n_0=n_*+Lj\) in the true \(L\) progression. Then \(E=e_*+xj,\ F=f_*+yj\), and the h factor separates as \(e_Q(-\epsilon h j)\) times the paired relative h phases from \(e_*/x\bmod r,\ f_*/y\bmod p\), still with genuine \(t_1\mid e_*+xj,\ t_2\mid f_*+yj\). This is a valid mixed split only, not a bound: completing one modulus without the second t condition and second h residue does not produce the original operator.

An exact finite integer check tested 320 signed twist lifts (all cross-idempotent and all distinguish the erroneous common lift), 466,240 original lock rows, 25,992 passing rows including 12,996 negative x, 96,170 \(t_1\)-only passing counterexamples to conflating the t flags, and 47,504 signed local correction checks. This finite diagnostic uses no analytic bound.
[Finite signed checks](check-478-relative-nu-only-crt-diagnostic.js).
