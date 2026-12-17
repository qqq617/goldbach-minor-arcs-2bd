# Type I: isolate the pure nonsingular elliptic Frobenius trace

Status: normalization annex to f6db182e on the same true-unit, dominant-prime \(Q\) levels with \(B=R_0/Q\le A^{.110}\). Pays the universal \(O(1/Q)\) offset in the **actual all-distinct nonsingular** local trace, using its constant dependence on the four spectral scales. The genuine signed Frobenius trace remains open. This is not a bound for an arbitrary bounded \(O(1/Q)\) function of four scales.

### 1. The offset and the true \(Q\)-dropped table

On a nonsingular instance the local mean of f6db182e is, including its right-unit averaging factor,
\[
 \frac{Q}{Q-1}\left[-\frac{t_Q}{Q}-\frac{2}{Q}
                         -\frac{3}{Q^2}-\frac1{Q^3}\right].
\]
The part other than \(t_Q\) is constant across the four scales, at fixed Q, with absolute magnitude \(O(1/Q)\). Dropping the Q factor from the slot gives the actual auxiliary table
\[
  T^0(X_U)=\kappa_D\sum_m a_m K_U(m X_U\bar Q^2),\qquad U=uB.
\]
The unmasked constant term is \(O(1/Q)|T^0|^4\), with the usual single spectator unit density. In the original all-distinct signed sum we address the restrictions and singular overlap below, rather than inferring a bound on a restricted quartic from this unmasked identity.

Restore the full smooth \(\nu_0\) for this positive bound alone. The old u-axes are negligible as in f6db182e; if the previously authorized positive \(Q\)-axis split was used, also restore its \(Q\mid\nu_0\) labels here. Because \(K_Q\) is **absent**, the latter pointwise restoring error must be bounded after multiplying by \(Q^{-1/4}\) (the fourth root of the explicit constant weight), not by relying on the former \(K_Q(0)\). It is
\[
 \ll_* Q^{-1/4}\frac{S}{\sqrt{uBQ}}\frac{H}{D}(1+uB/S).
\]
Relative to \(\sqrt{VH}\), the two terms are smaller by a fixed power, with enclosing maxima \(-.11502875,-.0145925\). This provides a separate harmless fourth error on both positive left measures, permitting the exact full inversion.

### 2. Exact zero-Q Fourier row and short product support

The exact partial reversal of 6820c896 §2 at **\(\gamma=0\)**, before its Parseval, applies to \(T^0\): the amplitude is \(\sqrt Q\) and the physical long variable satisfies \(t\equiv0\bmod Q\). The same spectator root calculation allows only squarefree unitary \(w=(h_0,B)\), with factor \(\mu(w)\), and gives \(B_1=B/w,\ U_1=uB_1\). Set \(h_0=w h_1,\ t=w Q s_1\); the root phase is
\(e_{U_1}(X_{U_1}\overline{wQ^2}\,h_1\overline{s_1})\).
Here \((h_1,B_1)=1,\ (s_1,U_1)=1\) are actual. The short and long widths in this exact row are \(H'=H/(D w)\) and \(S'=V/(b w Q)\), respectively. In particular this is not the full long scale \(S\).

Unitize \(h_1\) by finite Möbius \(a\mid B_1\), \(h_1=a h_2\), \(H''=H'/a\). Its phase contracts exactly to modulus \(U'=uB_1/a\), with the *same* reduced unit coordinate \(X'\) and smooth direct table
\[
 A(X')=\sum_{\substack{s_1\asymp S'\\(s_1,U')=(s_1,a)=1}}
                 W(s_1/S')\sum_{h_2\ne0}\psi(h_2/H'')e_{U'}(X' h_2\overline{s_1}).
\]
At each fixed \(a,w\) the \((s_1,a)=1\) gate is common in the coefficients. Spectator contraction maps unit \(x_B\) uniformly to unit \(X'_{B_1/a}\) with its normalized density at most \(1/(B_1/a)\); u stays a nonzero unit dilation of the genuine left inverse row. The finite Möbius splits occur inside the positive fourth and cost only divisor level per original R. The weighted contribution is \(Q^{-1}(\sqrt Q)^4=Q\) times the fourth of \(A\); this Q factor is retained.

If \(H''\ge S'\), Poisson the actual smooth h₂ cap. Outside a negligible tail the active terms require an integer product \(s_1 t_2\equiv X'\pmod{U'}\), \(0<|s_1t_2|\ll_* U' S'/H''\). Because \(X'\) is a unit, product zero never occurs. Each X′ has at most divisor-level many factorizations of all its possible integer products in this range, since \(S'/H''\le1\) (small fixed tail enlargement can be absorbed). The active unit set has size \(\ll_* U' S'/H''\), and amplitude \(\ll_*H''\). The subtracted h₂=0 term has size \(O(S')\); its fourth on all classes is likewise bounded by \(U'(H'')^3 S'\). Thus the full unit fourth per modulus is \(\ll_* U'(H'')^{3}S'\). If \(H''<S'\), use #573 for the fourth over the unit moduli \(U'\le N B_1/a\). Its secondary term is harmless since \((S')^4\ll N^2\) under the true .110 and low \(bD\rho^2\) caps. This gives \(\ll_* (NB_1/a)^2(S'H'')^2\). Empty digit or denominator cells are omitted. Both uses enlarge the actual \(\ell\) by injectivity only in this positive bound; the \(j=0\) complete weighted term is also bounded.

At fixed \(D,B,w,a\), \(Q\asymp V/(\rho DB)\), and there are \(O(Q)\) candidates even after broadening primes to integers in this positive step. After removing the common divisor-profile losses and dividing by \(\mathfrak B=NP(V/\rho)(VH)^2\), the two terms are respectively
\[
       \ll_* \frac{F H}{V bD^4 B w^4 a^3},
       \qquad
       \ll_* \frac{F B}{(V/\rho)b^2 D^2 w^5 a^3}.
\]
Indeed the first uses \(Q^2 N^2(H'')^3 S'\), the second \(Q^2N^2(B_1/a)(S'H'')^2\). Sum \(B\le A^{.110}\) and the displayed D,w,a decays to obtain \(FH/V+F A^{.220}\rho/V\) up to divisor/log losses. After the true \(W_\rho\) normalization the respective corner exponents are \(-.0710575,-.03745\).

### 3. All-distinct restriction on the constant, and the output

To remove the constant on the actual distinct tuple set, apply the **same equality graph contraction** of 1a258a32 with \(K_Q\) removed from each slot, integrating in the measure weighted by \(1/Q\). The both-fixed slot norm still uses injection \(J_D<uQ\) and is \(\ll_*VH\). The Q-pair norm is exactly \(\kappa_D^2\mathcal B_Q\); its positive squared bound only improves by the \(1/Q\) weight. For the u-pair squared norm apply the same shift expansion, but with the right operator on the odd spectator B. In the nonconstant u part the coefficient grouping modulo \(uB\) costs \(1+J_D/(uB)\) in squared norm; after the explicit weight \(1/Q\) this is bounded by \(1+J_D/(uR_0)\ll1\). Its zero-shift term uses B rather than \(R_0\) and is no larger. In the z-independent constant part the right grouping costs \(1+J_D/B\), whose factor \(1/Q\) bounds it by \(1+J_D/R_0\); again the right shift sum uses the smaller B. Thus both u-pair terms on either true positive measure obey the same \(L_u\) budget as 1a258a32. The full \(|T^0|^4/Q\) budget was proved above. All graph intersections are therefore bounded by the maximum of \(1,L_u,L_Q\) and that full budget via the exact four-slot contraction and Hölder, with no new full \(F\) loss. Finite inclusion-exclusion gives the constant on the all-distinct tuple set. The singular subintersection of this constant is paid by f6db182e's exact root relation and grouped coefficient argument (which used only an \(O(1/Q)\) local bound). Hence the nonsingular all-distinct offset is removed as well.

The statement throughout is the aggregate nonzero left modes (true short smooth \(\ell\) sum minus its complete unit-u mean). The signed remaining term is exactly the pure Frobenius trace \(t_Q/(Q-1)\), up to its sign convention, against the actual u inverse phase and smooth hν convolution. Nothing here estimates that trace.

Finite checker `python -B collab/dot/check_first_box_type_i_cubic_offset.py`: 4,596 contracted spectator unit cases, 51 short-product support settings, and exact enclosing corner normalization including the weighted restoring error.
