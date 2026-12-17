# Paired quadratic trace shifts at arbitrary odd squarefree level

This extends the smooth signed lemma in [522d419f](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/522d419f) from two true prime factors to an arbitrary **odd squarefree** \(c\asymp NS\). The two changes are an exact mixed local-pairing count (small primes need not exceed the shift interval), and a divisor split of the translated \(y\)-interval. It is still just a fixed-parameter signed rectangle bound. It does not estimate any squarefull/proper BP representation component, the generic pooled \(\mathcal E_2\), or the first-box problem.

## 1. Claim and the necessary split at the second coordinate

Let \(c\asymp NS\) be odd and squarefree, with Jacobi character \(\chi_c\). Give \(a,b\bmod c\) with \(a-b\) a unit. Let \(w_x,w_y\) be the same translated smooth \(P\)-caps as in 522d419f, of bounded size and with \(w_x'\ll 1/P\), allowing the already stated subpower common-mode losses. Then, at the same enclosing first-box corners,
\[
 \boxed{\displaystyle
 \left|\sum_{x,y\in\mathbb Z} w_x(x)w_y(y)
                    \chi_c((xy-a)(xy-b))\right|
       \ll A^{-.0075+\epsilon}P^2 .}\tag{1}
\]
No minimum size of a prime divisor of \(c\) is assumed. A shifted \(y\)-interval can contain many nonunits at small primes, so it is not legitimate to discard them by the old two-prime \(O(P)\) error.

Use the disjoint partition \(d=(y,c)\), write \(c'=c/d\), and write \(y=d y_0\). The exact new \(y_0\) support is the correspondingly translated interval of length \(O(Q)\), \(Q=P/d\), with \((y_0,c')=1\). At every prime dividing \(d\), \(xy\equiv0\), so the character factor is exactly \(\left(\frac{ab}{p}\right)\), independent of the summation variables, and it is zero if either residue vanishes there. Since \(c\) is squarefree, \((d,c')=1\), and the other factors give
\[
 \chi_c((xy-a)(xy-b))
    = \chi_d(ab)\,
       \chi_{c'}((x y_0-a\bar d)(x y_0-b\bar d)).
 \tag{2}
\]
The root difference stays a unit at \(c'\); the factors \(d^2\) at its primes are unit squares. Thus no new local principal case is inferred at a prime dividing \(d\).

Put \(\eta=.0075\). Divisors \(d>A^\eta\) cost \(O(A^\epsilon (P^2 A^{-\eta}+P))\), because an arbitrary shifted interval has \(O(P/d+1)\) multiples of \(d\), and \(\tau(c)\ll A^\epsilon\). In particular the \(y=0\) case lies in this cutoff when present. For each \(d\le A^\eta\) the length \(Q\) is a positive power, and set
\[
 T\asymp (c')^{1/6},\qquad B\asymp P A^{-\eta}/T
\]
with integer rounding and a fixed small multiplicative constant. Both ranges are positive powers uniformly. The real caps are unchanged; the amplitude \(w_y(d y_0)\) is an actual translated \(Q\)-cap. The bounds below for this stratum are normalized by \(P Q\), not by \(P^2\).

## 2. Exact local bad-prime patterns in the complete moment

For arbitrary odd squarefree \(m\), unit root difference \(a'-b'\bmod m\), and integers \(1\le t\le T\), write \({\cal F}'(z)=\chi_m((z-a')(z-b'))\). For any fixed \(k\ge1\),
\[
  \sum_{X\bmod m}\ \sum_{Y\bmod m}^{Y\ {\rm unit}}
       \left|\sum_{t\le T}{\cal F}'((X+t)Y)\right|^{2k}
     \ll_{k,\epsilon} (m T)^\epsilon
                       \big(m T^{2k}+m^2 T^k\big).
 \tag{3}
\]
In particular it is not required that \(T\) be below the least prime factor.

Expand the moment into \(2k\)-tuples \(\mathbf t\). At \(p\mid m\), the complete change of variables \((X,Y)\mapsto(X-a'/Y,X-b'/Y)\) is still exactly the same bijection onto distinct local variables. Thus the local sum is the square of the one-variable quadratic character sum of \(\prod_i(Z+t_i)\), minus the diagonal \(U=V\), just as in equation (3) of the cited proof. It is \(O_k(p)\) by Weil unless **each residue occurring among the \(t_i\bmod p\) has even multiplicity**, and \(O(p^2)\) in that bad case. Let \(D\mid m\) be the squarefree product of the local bad primes for the tuple. Its complete contribution in absolute value is \(O_k(1)^{\omega(m)}mD\), by CRT. The fixed-\(k\) factor \(O_k(1)^{\omega(m)}\) is subpower. Small primes at which every value happens to repeat are included in \(D\); none is discarded.

To sum this weight, overcount by all divisors \(D\mid m\) and, at each prime dividing \(D\), all perfect matchings of the \(2k\) slots compatible with local equality. The number of assignments is at most \(((2k-1)!!)^{\omega(D)}\), subpower for fixed \(k\), and divisor multiplicity is likewise subpower. For a fixed assignment, choose \(t_1,\ldots,t_{2k}\) in this order. For slot \(i\), let \(D_i\) be the product of primes in \(D\) for which its assigned partner is an earlier slot. These primes impose one CRT class for \(t_i\bmod D_i\). There are at most \(\prod_i(1+T/D_i)\) choices in all. Exactly \(k\) local partners are later endpoints at each prime, so
\[
       1\le D_i\le D,\qquad\prod_iD_i=D^k .
\]
For \(D>1\), convexity of \(s\mapsto\log(1+T e^{-s})\) bounds its value on \([0,\log D]\) by the chord of its endpoints. Sum the chord using \(\sum_i\log D_i=k\log D\). This proves
\[
 \prod_i(1+T/D_i)\le (1+T)^k(1+T/D)^k
     \ll_k T^k(1+T/D)^k .
\]
The same bound is immediate when \(D=1\). After the exact \(D\)-weight from the complete character ledger, this costs
\[
 D\,T^k(1+T/D)^k
 \ll_k D T^k + T^{2k}/D^{k-1}
 \le O_k(m T^k+T^{2k}).
\]
Multiply by the outside \(m\) and the subpower assignment and divisor factors to obtain (3). In particular matching patterns at different primes are not assumed to agree as rational patterns.

## 3. Asymmetric, shifted collision ledger

For fixed small \(d\) in (2), work modulo \(m=c'\), with \(y_0\) a genuine unit. Choose only \(1\le j\le B\) with \((j,m)=1\), whose count \(J\) satisfies
\[
 J=B\varphi(m)/m+O(\tau(m))\gg B A^{-\epsilon}.
\]
Here \(B\) is a fixed positive power of \(A\), so the possible sieve remainder cannot dominate. Shift \(x\) to \(x+j t\), \(1\le t\le T\), preserving the entire integer sum, and use the exact smooth translation argument of 522d419f. The normalized error is \(O(P Q B T/P)\). No shift is made in the actual \(y_0\)-unit gate.

Group \((X,Y)=(x\overline j,j y_0)\bmod m\), now automatically with \(Y\) unit even when \(m\) has small prime factors. The unweighted multiplicity \(\nu(X,Y)\) satisfies \(\sum\nu\ll B P Q\). In its square, \(j,j'\) fixed, there are two independent congruences
\[
 j' x-jx'\equiv0\bmod m,\qquad j y_0-j'y'_0\equiv0\bmod m.
\]
The integer \(x\)-box has side \(O(P)\); the integer \(y_0\)-box has side \(O(Q)\). Their centers may be arbitrary even after dividing the original \(y\)-interval by \(d\). For each fixed pair \(j,j'\), the first congruence varies over length \(O(PB)\ll m\) and the second over \(O(QB)\ll m\); hence each lifts to \(O(1)\) affine integer line equations. With \(g=(j,j')\), \(J_0=\max(j,j')\), multiply the bounds
\[
       O(1+P g/J_0)\quad\hbox{and}\quad O(1+Q g/J_0).
\]
Each bound counts the actual corresponding two coordinates in their two windows, and it is legitimate to drop the unit restrictions in these nonnegative numerical counts. Both \(\sum_{j'\le j}g/j\) and \(\sum_{j'\le j}(g/j)^2\) are \(O(\tau(j))\) by grouping gcd divisors. It follows that
\[
 \sum\nu^2 \ll A^\epsilon
       \big(B^2+(P+Q)B+P Q B\big)
    \ll A^\epsilon B P Q .
\]
The last simplification uses \(Q\gg1\), \(B<P\); it would not be valid for an arbitrary sub-unit \(Q\), already handled in the large-\(d\) count. At the enclosing corners \(PB\ll m\) holds uniformly by a fixed positive power for \(d\le A^\eta\), and \(QB\le PB\). This is a single joint congruence ledger at the actual reduced modulus, not a product of local prime multiplicity estimates.

Now Hölder with the weight moments and (3), divided by \(J T\), bounds the shifted part by
\[
 A^\epsilon P Q (B P Q)^{-1/12}
             \left((c')^{1/12}+(c')^{1/6}T^{-1/2}\right).
\]
Since \(T\asymp(c')^{1/6}\) and \(c'/(P Q)=c/P^2\), the ratio to \(P Q\) is
\[
 \ll A^\epsilon \left(\frac{c}{B P^2}\right)^{1/12}
 \ll A^\epsilon \left(\frac{c^{7/6} A^\eta}{P^3}\right)^{1/12}.
\]
Thus the original maximum main exponent remains \(-36215/4800000<-.0075\). The shift error is \(O(P Q A^{-.0075})\). Sum the small strata by
\(\sum_{d\mid c}P Q=P^2\sum_{d\mid c}d^{-1}\ll A^\epsilon P^2\), and add the large strata. This proves (1) uniformly for the genuine translates and unit root difference, using only squarefree \(c\).

One can still use (1) on its literal two smooth odd-coordinate trace factor when the prime product there is squarefree. Invoking it at a proper BP divisor requires checking the corresponding exact congruence classes and weight scales separately. Neither that step nor a small-squarefull extension or pooled application is claimed here.

[Finite divisor and congruence checks](check-paired-quadratic-trace-odd-squarefree.py).
