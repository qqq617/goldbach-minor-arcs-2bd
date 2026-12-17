# First box: positive smoothing of both outer left forms in the pooled covariance

This is a GRH-conditional scaffold for [68e915da](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/68e915da), at the same \(W_*=N^2 S^5F^2\). It makes the positive outer \(d',\ell\) caps genuinely smooth, without leaving two prime weights there. It does not estimate the remaining four-right signed term; the unit-row phase is still an arithmetic inverse. No signed term is enlarged after opening, and earlier independent residue/dual selectors are not imported.

## 1. Legal extension at the positive square

Write \(d=d'-h\ell\), \(u_j=d'+j\ell\), \(c_j=r u_j\), and for each of two slots take \((g,d_*)=(j+h,d)\) or \((j,d')\). In 68e915da these are the true prime \(d,d'\) outside a positive square at fixed \(h,d',\ell,r\). Choose smooth nonnegative compact supersets in \(d'/N\) and \(d/N\), each at least one on the corresponding true interval, in addition to the old smooth \(\ell/P,u_j/N\) caps. Keep \(g>0\) and its original bounded weight, all right primes/digits/coefficients and the actual prime \(r\nmid A\) unchanged. The support has \(u_j,d_*,\ell,g<r\) at sufficiently large \(A\).

Define, on every artificially added **integer** pair \(d',\ell\), raw \(X_j(g,d_*)\bmod c_j\) by
\[
 X_j \pmod r = A g\bar d_*;\qquad
 X_j \pmod {u_j}=
   \begin{cases}
    -A\bar\ell,&(\ell,d')=1,\\
    0,&(\ell,d')>1 .
   \end{cases}
 \tag{1}
\]
CRT is allowed since \(r>u_j\) is prime. Its \(r\)-coordinate is always nonzero on the added support. Note \((u_j,\ell)=(d',\ell)\), independent of \(j\). On original true \(d,d'\), the first case always holds and \(X_j\) equals the original \(Ag\bar d_*\bmod c_j\), because \(d_*\equiv-g\ell\bmod u_j\). Every \(j\) on a true admitted outer row already had all these units. The new positive comparison is
\[
 W^{\rm sm}=\sum_{h\ne0,d',\ell,r}
  w_+(d'/N)\,w_-((d'-h\ell)/N)\,W(\ell/P)
 \left|\sum_j b_j(h,d',\ell)
    T(c_j,X_j(j+h,d))\overline{T(c_j,X_j(j,d'))}\right|^2 .
 \tag{2}
\]
The inner \(b_j\) still contains the old smooth \(u_j\)-weight and the same original \(g\)-weights. This agrees with the old inner expression on every original outer row and majorizes its whole **positive** norm. No monotonicity of additions within an existing signed \(j\)-sum is used. In particular no artificial \(j\)-dependent coprimality mask at \(d_*\) is necessary; (1) is an exact chosen extension. It is not a claim that the arithmetic inverse at the unit rows can be replaced by a smooth function.

## 2. Unit-row diagonal image with composite \(d,d'\)

For \((d',\ell)=1\), directly from (1) there are exact relations
\[
  d_*X_j\equiv A g\pmod{c_j},\qquad
  (X_j,c_j)=(A,u_j)=T_0.
\]
The first holds at \(u_j\) by multiplication of \(-A/\ell\) by \(-g\ell\); it does not assume \(d_*\) or \(g\) a unit modulo \(u_j\). The second uses only the unit of \(\ell\) at \(u_j\) and the nonzero \(r\)-coordinate. Fix \(h,c_j,X_j,r\); \(u_j\) is fixed too. If \(T_0\ll r/F\) with the small implied support constant of 68e915da, the modulus \(c_j/T_0\) is larger than \(|g_1d_2-g_2d_1|\) for any two source positions. Dividing the congruence by \(T_0\) and using that \(A/T_0,X_j/T_0\) are units in \(c_j/T_0\) forces \(g_1/d_1=g_2/d_2\) as rationals. This fraction can now have a common scaling. If the unique reduced fraction is \(a/b\), write \(g=v a,\ d_*=v b\). Then \(u_j=d_*+g\ell=v(b+a\ell)\), so **\(v\mid u_j\)**. There are at most divisor-level many \(v\); for each, \(g,d_*,\ell=(u_j-d_*)/g\), \(j\), and the opposite row are recovered. The same holds for both orientations and all divisor-level choices \(r\mid c_j\).

Thus 516's nonzero projective fourth moment applies with the same multiplicity as before even though \(d,d'\) are composite. For \(T_0\gg r/F\), \(u_j\) belongs to divisor-many progressions with modulus \(\gg S/F\), costing \(O(A^\epsilon NF/S)\) integers; the pointwise \(O(A^\epsilon S)\) cap on each table remains true. These are exactly the two diagonal bounds of 68e915da on unit rows, with relative \(H^2/(NF)+1/S\). The all-repeated-right-prime union still costs \(H/S\) by slotwise \(\sum_p|T_p(c,X)|^2\ll A^\epsilon SH\); (1) has nonzero raw \(X\) at \(r\) even on added rows. These conclusions require working on the positive comparison (2) first.

## 3. The nonunit outer rows are a pure-r term, genuinely paid under Dirichlet GRH

If \((d',\ell)>1\), the second case of (1) gives \(X_j=u_j\xi_j\) with
\[
 \xi_j=\frac{A g}{u_j d_*}\pmod r \ne0 .
\]
Consequently \(T(c_j,X_j)=T(r,\xi_j)\) with the same right coefficients: right \(p\)'s exceed \(u_j\) and only avoid the same \(r\) at this composed modulus. Use the following normalized-free, pure-prime second moment:
\[
  \sum_{\xi\in\mathbb F_r^\times}|T(r,\xi)|^2\ll A^\epsilon S^2 H .
 \tag{3}
\]
For a common smooth digit cap \(f(a/H)\) and arbitrary bounded right-prime weights \(\beta_p\), on nonzero \(a,p,\xi\) modulo \(r\), Mellin expansion of \(e_r(a\xi\bar p)\) and multiplicative Parseval give
\[
  \frac1{r-1}\sum_{\chi\bmod r}|\tau(\bar\chi)|^2
 \left|\sum_p\beta_p\bar\chi(p)\right|^2
 \left|\sum_{a\ne0}f(a/H)\chi(a)\right|^2 .
\]
The nonprincipal Gauss size is \(\sqrt r\). Under Dirichlet GRH the smooth nonprincipal integer character sum is \(O(A^\epsilon\sqrt H)\): Mellin inversion and the conductor-uniform \(L(1/2+\varepsilon+it,\chi)\ll_\varepsilon(r(1+|t|))^\varepsilon\) bound give it with the fixed smooth seminorms, treating the negative half by the parity factor. The Mellin weight can reach zero smoothly; on the line of positive real part the endpoint contributions are integrable. Also
\(\sum_\chi|\sum_p\beta_p\bar\chi(p)|^2\ll A^\epsilon S^2\) by Parseval and the \(O(1)\) integers \(p\) in each \(r\)-class on the \(p\sim r\sim S\) interval. This does **not** require GRH cancellation of arbitrary coefficients on primes. The principal Gauss size is \(1\); its term is \(O(A^\epsilon SH^2)\), also in (3). All actual short digits satisfy \(0<|a|<r\) after arbitrary-power tails. For a uniformly smooth family of caps depending on \(p\), separate the normalized digit argument on each compact dyadic interval by a smooth Fourier series, with bounded coefficients at each \(p\) decaying faster than the needed power of the mode. Use the common basis cap's smooth character bound and then the \(\ell^2\) triangle inequality over these modes and Schwartz dyads. Thus (3) persists for the actual common right caps and for any fixed prime coloring. This step uses the actual same cap uniformity as 68e915da, not any artificial dependence on outer rows.

For fixed \((r,\ell,h,j,k)\), the map \(d'\mapsto \xi_j\) for either slot and either group has \(O(1)\) fibers: its defining equation in \(d'\) modulo \(r\) is a genuine quadratic with nonzero leading coefficient when \(\xi_j\ne0\), since \(u_j,d_*\) are monic affine forms in \(d'\). The \(d'\)-interval has length \(O(N)<r\). For the nonunit part of (2), bound two of its four factors pointwise by \(A^\epsilon S\) and use Cauchy in \(d'\) and (3) on the other two factors. In this positive absolute upper one may sum the pure-r extension over the entire smooth \(d'\)-interval when bounding its squares. Thus there is a bound \(O(A^\epsilon S^4H)\) per fixed \((r,\ell,h,j,k)\). Summing these \(O(A^\epsilon S P F^3)\) choices gives
\[
 W^{\rm sm}_{(\ell,d')>1} \ll A^\epsilon W_* (H/N),
       \qquad \max\log_A(H/N)=-.137315 .
\]
This holds even after inserting fixed divisor-level weights from the common outside \((d',\ell)\) condition: if one uses its integer Möbius expansion, every divisor \(\lambda>1\) of both labels is on this explicitly defined pure-r extension, and the number of such divisors per pair is \(A^{o(1)}\). This does not justify reassigning the extension in an individual Möbius term.

The exact remaining comparison therefore has genuinely smooth outer \(d',\ell\) caps, composite allowed \(d,d'\), the unit arithmetic inverse or its harmless piecewise extension (1), and a genuine four-right signed different-\(j\) bulk. Neither smooth outer variables nor the paid pure-r part alone yields cancellation in that bulk.

[Finite unit extension, quadratic fibers and power checks](check-first-box-pooled-right-smoothed-outer.py).
