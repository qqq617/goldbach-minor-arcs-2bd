# True prime-column sixth trace: complete three-canceled-right cycle

In the true original-prime comparison (064dfb78 and 1e6452c6), restrict all three rational right primes to cancel from the phase as in 0cd9eb01. The **whole** resulting signed cycle, at the scale \(C^4\), is
\[
  \ll A^\epsilon C^4\frac{H^6}{S^3}
           \sqrt{\frac S{HN}}
       \ll C^4 A^{-.055445+\epsilon}.
 \tag{1}
\]
No left rational prime cancellation, modular-zero predicate, or small-arc restriction is made. This removes exactly the three-canceled-right gate in the true distinct-three right-prime residual. The complement where even one right denominator survives, the mixed integer outer extension, and D8 are not addressed.

## 1. Fix actual rows, then use the full phase of one canceled edge

A true level is \(c=ur\asymp C=NS\), with true primes \(u,d_X,d_Y\asymp N\) and \(r,p\asymp S\); left and right ranges are disjoint. At fixed \(u\), an actual row has \(u-d_X=\ell_X g_X>0\), \(g_X\ll F\), and \(\ell_X\asymp P\). There are at most \(A^\epsilon N\) actual rows at fixed \(u\), regardless of \(r\). In the cycle the three true \(d\)'s, and the three true \(\ell\)'s, are pairwise distinct. The proof allows arbitrary repetitions of \(g\)'s and of numerical short digits. The denominator of a row is always a unit, as are \(A\) at the true left and right primes and the original right-column prime \(p\) at \(ur\).

For two such rows put \(D=d_Xd_Y\) and
\[
 W=g_Xd_Y a-g_Yd_X b,\qquad 0<|a|,|b|\ll_{\log}H .
\]
On the selected \(p\mid W\) gate, \(W\ne0\), because reducing a putative zero modulo \(d_X\) contradicts \(d_X\nmid g_Xd_Y a\). Let \(G_0=(g_X,g_Y)\), \(G=\max(g_X,g_Y)\); \(G_0\) is coprime to every relevant true prime since \(G_0\ll F\). Thus \(p\mid W\) is exactly
\[
 U'a-V'b=p\tau,\qquad
 U'=g_Xd_Y/G_0,\quad V'=g_Yd_X/G_0,\quad \tau\ne0.
 \tag{2}
\]
Here \((U',V')=1\) by primality and distinctness of the left \(d\)'s, and \(0<|\tau|\ll_{\log} T\), where \(T=GHN/(G_0 S)\). The retained true \(p\ne r\) phase of this edge is exactly \(e_{ur}(A G_0\tau\overline D)\). The short weights and prime support at the chosen common mode depend on \(p\) and its own digit, not on \(r\); no uniform estimate for a mode with an arbitrary \(r\)-dependent right support is asserted. Fixed forbidden primes are simply omitted.

We may pool every true \(p\) in (2), including an artificial \(p=r\) term **evaluated only by the reduced unit-denominator phase** \(e_{ur}(A G_0\tau\overline D)\). Write the resulting edge as
\[
 \widetilde L_{XY}(r)=\sum_{\tau\ne0}c_{XY}(\tau)e_{ur}(A G_0\tau\overline D),
 \tag{3}
\]
where \(c_{XY}(\tau)\) is the actual signed sum of the digit cap products on (2). No nonunit \(\bar p\bmod ur\) is evaluated in this definition. The subtracted \(p=r\) correction \(J_{XY}(r)\) is controlled below. Write \(L_{XY}=\widetilde L_{XY}-J_{XY}\) for the complete edge with the original \(p\ne r\) gate.

## 2. Uniform short lattice at a genuine prime column

Assume, by swapping the two digit roles and signs if needed, that \(V'\asymp GN/G_0\) is the larger coefficient in (2). At fixed \(\tau\), each pair \((a,p)\) in the origin-centered rectangle \(|a|\ll_{\log}H,\ |p|\ll S\) is a point of the rank-two lattice
\[
          U'a-\tau p\equiv0\pmod {V'},
\]
of determinant \(V'\), and then \(b\) is fixed by (2). Determinant follows directly because \(U'\) is invertible modulo \(V'\). If the origin-centered rectangle contains two independent lattice vectors, the standard two-successive-minima count gives \(O_{\log}(HS/V')\) lattice points in it: in the rectangle norm this is \(O(1/(\lambda_1\lambda_2))\ll HS/V'\) by the product bound for successive minima. If it contains only collinear lattice points, let \(v\) be its primitive generator in the **lattice on that line**. Any retained vector is \(k v\); since \(a\ne0\) its first integer coordinate gives \(|k|\ll_{\log}H< p\), and the second coordinate is genuine prime \(p\), so \(|k|=1\). No affine translated line is treated as primitive. Zero vectors and zero digits do not occur. Thus in either case, with the actual caps,
\[
 |c_{XY}(\tau)|\ll A^\epsilon(1+HS/V')
       \ll A^\epsilon H^2/T,\qquad
 \sum_\tau |c_{XY}(\tau)|^2\ll A^\epsilon H^4/T .
 \tag{4}
\]
The last use \(T\ll H^2 A^{-\eta_0}\) and \(T\gg HN/S\gg A^{\eta_0}\) follows on the simultaneous corners, for example with \(\eta_0=.13\) after cap scale log factors. Independently, the nonzero integer \(W\) for each of \(O_{\log}(H^2)\) digit pairs offers at most \(A^\epsilon\) primes \(p\), giving the pointwise absolute edge envelope \(A^\epsilon H^2\), summed over \(p\).

## 3. True \(r\) mean square at modulus \(D\)

Reciprocity with \((ur,D)=1\) gives
\[
 e_{ur}(A G_0\tau\overline D)
   =e_D(-A G_0\tau\overline{ur})\,
       e\!\left(\frac{A G_0\tau}{urD}\right).
 \tag{5}
\]
On the fixed normalized support \(\tau/T,r/S\), the real phase amplitude is bounded by \(A G_0 T/(N S\,N^2)\ll_{\log}1\), since it is \(O(A G H/(N^2 S^2))\) and \(A F H\asymp_{\log} N^2 S^2\). Fourier-expand in the real \(r/S\) on a fixed compact enlargement using a cutoff equal to 1 on the interval. The resulting common scalar modes in \(r\) are unimodular; their coefficient multipliers on \(\tau\) have summably bounded uniform suprema with at worst fixed log-power cost (integrate by parts). In particular (4) controls each new mode's coefficient \(\ell^2\) norm with the corresponding mode factor. Taking the norm triangle over modes does not require shifting the original right-prime weights or widening any signed expression.

The points of the remaining additive large sieve are
\[
       \theta_r=-A G_0\bar u\bar r/D\bmod1 .
\]
In an arc of length \(1/T\), choose an integer interval \(J\) of length \(O(D/T)\) for its residues, splitting once if the arc crosses the origin. Its occupancy is bounded by the solutions of \(r y\equiv\lambda\bmod D\), \(r\asymp S\), \(y\in J\), \(\lambda=-A G_0\bar u\bmod D\). Here \((\lambda,D)=1,\ S\ll D,\ 1\ll D/T\ll D\). This is the asymmetric short-first-coordinate case of [Pascadi, Lemma 4.4](https://doi.org/10.1017/fmp.2026.10025), where the first center is \(O(S/D)\) and the Dirichlet \(t\)-parameter of size \(\sqrt T\) is needed only for the second center.

For completeness, take any integer \(y_0\in J\) and by Dirichlet choose \(1\le j\ll\sqrt T\) with \(y_0 j\equiv y_1\bmod D,\ |y_1|\ll D/\sqrt T\). For every solution, the nonzero integer
\[
             r\bigl(j(y-y_0)+y_1\bigr)
\]
is congruent to \(j\lambda\bmod D\) and of size \(O(SD/\sqrt T)\). It is nonzero because \(0<j<D\) and \(\lambda\) is a unit. The \(O(1+S/\sqrt T)\) lifts each have divisor-many factorizations recovering the pair \(r,y\); this argument works for squarefree composite \(D\) without any assumption of primality of its extension variable \(r\). We use it only as a positive occupancy upper bound for the actual prime \(r\)'s.

With at most \(Q_0\ll A^\epsilon(1+S/\sqrt T)\) frequencies in every \(1/T\) arc, the additive large sieve on the \(\tau\) interval is \(\ll T Q_0\): by duality, majorize the \(\tau\)-interval by a smooth positive cap and use its rapidly decaying transformed kernel and Schur on intervals of width \(1/T\). Since \(T\ll S^2\), (4) and (5) yield
\[
     \sum_{r\ {\rm true}}|\widetilde L_{XY}(r)|^2
                \ll A^\epsilon S H^4/\sqrt T .
 \tag{6}
\]
This is a positive norm estimate with arbitrary complex coefficients from the actual \(p\)-mode. It is not a prime-to-integer replacement at the level of the signed cycle.

For the restored \(p=r\) term, at fixed true \(p\) each digit \(a\) pins \(b\bmod p\), with at most one lift, since \(p\nmid g_Yd_X\) and \(H\ll p\). Consequently \(\sup_r|J_{XY}(r)|\ll A^\epsilon H\). As \(r\) varies, the nonzero \(W\) for each digit pair recovers only divisor-many \(r\), so \(\sum_r|J_{XY}(r)|\ll A^\epsilon H^2\), and its square mass is \(\ll A^\epsilon H^3\). This is smaller than (6). Thus (6) holds for the actual \(L_{XY}\) as well.

## 4. Actual signed cycle, and exact repeated-right restoration

When the three original right primes are distinct, the known rational denominator equivalence identifies the desired class as \(p_i\mid W_i\) for every edge. Temporarily omit only right distinctness and use the three fully pooled edge functions \(L_{XY},L_{YZ},L_{ZX}\), so each edge still excludes \(p=r\). For each fixed \(u,X,Y,Z\) use the pointwise \(A^\epsilon H^2\) envelope on one edge and Cauchy in the **same** \(r\) on the other two. Their \(T\)'s are individually \(\gg HN/S\), giving
\[
 \left|\sum_{r\ {\rm true}} L_{XY}(r)L_{YZ}(r)L_{ZX}(r)\right|
      \ll A^\epsilon S H^6\sqrt{S/(HN)} .
\]
If a row or pair is forbidden at a genuine \(r\), the same argument can restrict that \(r\) before the positive Cauchy; the actual sample is never replaced in the signed expansion. There are at most \(A^\epsilon N^4\) labels \(u,X,Y,Z\) in total. Division by \(C^4=N^4S^4\) gives (1). This cap estimate uses the signed phase within each edge before taking its squared norm; taking absolute values before summing its \(\tau\) would not give the saving.

Restore the distinctness exactly, by subtracting in the pooled expansion its repeated-prime terms. Those artificial terms are retained with the three literal edge masks, without using a rational cancellation equivalence for repeated primes. At fixed \(u,r\) and actual rows, an individual \(p\)-edge is bounded by \(A^\epsilon H\) from \(b\bmod p\), and its absolute sum in \(p\) by \(A^\epsilon H^2\) as above. The all-equal assignments cost \(A^\epsilon H^4\); a two-equal assignment costs \(A^\epsilon H^5\) by bounding one repeated edge by its per-\(p\) supremum and taking each remaining prime sum in absolute value. These bounds give \(H^5/S^3\) after division by \(C^4\), with exact worst exponent \(-.136880\). The claimed bound uses precisely \(\max(6h-3\sigma+(\sigma-h-\nu)/2)=-.055445\), at the actual simultaneous box corners. Mixed signs of digits, \(\tau\), and the three edge orientations are allowed, and the rational zero is already contained in this paid class. Nothing here pays any right prime surviving in the reduced rational denominator.

[Exact edge phases, lattice and hyperbola audit](check-first-box-prime-column-three-canceled-right.py).
