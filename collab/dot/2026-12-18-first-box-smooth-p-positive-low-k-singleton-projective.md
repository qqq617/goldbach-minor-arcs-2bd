# Low \(k\) in the widened smooth-\(p\) norm via singleton projective moments

This note bounds the **positive smooth-\(p\) comparison** of 3fa120f6, rather than extending the already wider low-frequency bound in the original linear sample. In this positive comparison the true outer right prime \(p\) has been broadened to a smooth integer \(p\asymp S\) with \(u\nmid p\), and each summand still has \(r\nmid p\). One may also retain \((p,k)=1\) at the positive enlargement (it is automatic on the original prime \(p\)); this only restricts the nonnegative norm. The argument here does not impose a new \((p,A)=1\) gate or treat the dummy \(p\) as prime.

Let \(K\ge1\) be the scale of a common smooth weight in \(0<|k|\asymp K\). Write
\[
\mathcal M_K=\sum_{\ell,t,u,k,p} W(k/K)w_p(p/S)
 \left|\sum_r X_{p,u}(r)\right|^2
\]
with the true AP packet and normalized weights of 3fa120f6. Here \(\ell\asymp P\), \(u,d\asymp N\) are distinct genuine primes, \(u-d=\ell g\), \(0<|g|\ll F=N/P\), and \(r\asymp S\) is a genuine right prime. The term \(d=u\) is excluded exactly. Original left primes are coprime to \(A\), and \(u<r\), \(d<r\) in the enclosing ranges. The target of the comparison is \(P^2 F^3 S^3/K\).

On \(1\le K\le A^{.0966}\), one has
\[
\frac{\mathcal M_K}{P^2 F^3 S^3/K}
 \ll_\epsilon A^\epsilon
 \left(\frac{K^{3/2}}{\sqrt N}+\frac{K^2}{N}\right).
\]
The worst exponents are \(-.000075\) and \(-.096750\). The estimate allows bounded original right-prime coefficients, rather than needing a theorem for the von Mangoldt coefficient alone. It also covers the literal \(k=\pm1\) endpoints. It provides no reduction for the full-scale signed residual once \(K\gg A^{.0966}\).

## 1. Reciprocity and positive Cauchy

At each true \(d\) slot, the phase in the comparison has the exact alternative expression
\[
e\!\left(\frac{Ak}{u\ell pr}\right)
 e_u(-Ak\,\overline{\ell p r})
 e_r(Akg\,\overline{u d p})
 =
e\!\left(\frac{Ak}{d\ell p r}\right)
 e_{d p}(-Akg\,\overline{u r}).
\]
Reciprocate the \(r\)-phase to \(u d p\), then split off \(u\). The two \(u\)-phases cancel since \(d+\ell g=u\), and the real terms add as displayed. This uses only that \((u,p)=(r,p)=1\) and the true prime units; no \(p\)-inverse modulo \(\ell\) or \(d\) is required.

Cauchy in the genuine \(d\) packet costs \(O(F A^\epsilon)\). For each resulting position \((k,\ell,t,u,d,p)\), absorb the real arch as a bounded-variation multiplier in \(r\) on its genuine dyadic support. Indeed \(Ak/(d\ell pr)\ll K/H\) throughout the box, and its derivatives under \(r/S\) on compact support are uniformly bounded; the inherited real modes have the same bounded-variation cost after summation. Right coefficients independent of the position remain in the prime table and may have a fixed logarithmic envelope. Partial summation therefore costs at most the inherited subpower and passes to the \(\max_I\) appearing in [516(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md), with \(I\) a genuine right-prime interval. Splitting the original supports into a fixed number of dyadic intervals is harmless. Any additional factor on \(k,p\) already chosen at the positive stage only removes terms from this bound.

## 2. Scale \(p\) by its exact \(A\)-content

Fix \(b=(p,A)\mid A\). Put \(p=b p_1\), \(Q=d p_1\), \(A_1=A/b\). The exact reduction of the \(d p\)-phase is
\[
e_{d p}(-Akg\,\overline{u r})
=e_Q(-A_1 kg\,\overline{u r}).
\]
Here \(A_1\) is a unit modulo \(Q\) since \(d\nmid A\) and \((A/b,p/b)=1\); \(u\) is a unit by the positive comparison's retained gate. The right-prime exclusions are exactly \(r\nmid b\) and \(r\nmid Q\). For this fixed \(b\) remove \(r\mid b\) from the prime table once and for all, and let the second gate be the usual projective table gate. It is not necessary to compare signed sums with a varying extra \(r\)-mask.

For \(b\) greater than a sufficiently small fixed multiple of \(N\), discard this entire positive sector by direct counting. There are \(O_\epsilon(S A^\epsilon/N)\) such \(p\): for each possible divisor \(b\mid A\), count \(O(S/b+1)\) multiples, with \(b\ll S\). Use the pointwise \(O(SF A^\epsilon)\) bound for the original AP packet, without first opening it. The normalized bound is \(O_\epsilon(A^\epsilon K^2/N)\).

For each remaining \(b\), the new modulus scale \(C_b=NS/b\) has \(S\ll C_b\ll S^3\), with the constant lower seam chosen to meet the exact lower bound in 516 across the fixed dyadic decompositions. The number of sampled positions is
\[
\ll K P N F(S/b)=K N^2S/b,
\]
since \(t\) is determined by \(\ell,u\), and the remaining left prime is in that progression. Their projective angle is
\[
x=-A_1 kg\,\overline u\bmod Q.
\]
It is nonzero modulo \(Q\) because \(d\mid Q\), \(d\nmid A_1\) and \(0<|k|,|g|<d\); \(d\) being prime, \(d\nmid kg\). The fourth-moment input allows a nonprimitive nonzero \(x\).

## 3. Joint sample multiplicity and singleton test

For fixed \(Q,x\) and \(b\), there are divisor-many \((d,p_1)\). Fix one such pair. The vector \((u,kg)\) is primitive in ambient \(\mathbb Z^2\): \(u\) is prime and neither of the two nonzero factors \(k,g\) reaches it in absolute value. It lies in the lattice
\[
x U+A_1 J\equiv0\pmod Q
\]
of index \(Q\), in a centered box of sides \(O(N)\) and \(O(KF)\). In rank at most one the ambient primitive vectors number at most two. In rank two rescale the box to fixed size: both successive minima are then bounded, so the standard lattice-point bound and Minkowski's second theorem give \(O(1+ N K F/Q)\). This proves a bound \(O(1+KF b/S)\) in both ranks. For each vector, the split \(kg=k\cdot g\) has divisor-level multiplicity, and \(\ell=(u-d)/g\), \(t=u\bmod\ell\) are recovered exactly. Signs of \(k,g\) cost a bounded number. Thus the total multiplicity at a projective point is \(O_\epsilon(A^\epsilon(1+KF b/S))\). This is a **joint** count over all \(k\) in the shell, not a sum of separate \(k\)-wise fourth-moment applications.

Apply 516 with its frequency length equal to **1**, not \(K\). A fixed smooth cap of a real variable, supported in \((1/2,3/2)\) and equal to 1 at 1, makes the only integer slot \(h=1\). Right-prime coefficients can multiply this cap consistently, since they are fixed on the table for this \(b\). All \(k\)-dependence has already been put into the projective coordinate \(x\). Therefore the scale conditions \(1\le H_{\rm test}=1\le M_{\rm test}\asymp S\), \(H_{\rm test}\le S^{1-\epsilon_0}\) and \(S H_{\rm test}\le C_b\le S^3\) are satisfied with the seam specified above, and commonness is exact. The fourth moment on the complete nonzero table is
\[
\ll_\epsilon A^\epsilon C_b^2 S^2(1+S^2/C_b).
\]
Cauchy on the sampled square, including the previous \(F\) factor, yields
\[
\mathcal M_{K,b}\ll_\epsilon A^\epsilon
 F\sqrt{K N^2 S/b}\, C_b S
 \sqrt{1+S^2/C_b}\sqrt{1+KF b/S}.
\]
Since \(S/N\) is a positive power and \(b\ge1\), the normalized bound is
\[
\ll_\epsilon A^\epsilon
   \frac{K^{3/2}}{\sqrt N\,b}\sqrt{1+KF b/S}.
\]
The \(b\)-function decreases for \(b>0\), and \(KF/S\ll1\). Sum only divisor-many \(b\) of \(A\), and add the crude large-\(b\) term. The strict endpoint follows from \(3(.0966)/2-.28995/2=-.000075\). All harmless subpower losses can be taken below this margin.

The existing original linear bound obtained by replacing \(H\) by a short \(K\) in #517 has wider low-frequency reach. It is a different norm and is neither claimed nor needed here.

[Exact arithmetic checker](check_first_box_smooth_p_positive_low_k_singleton.py).
