# Exact finite last-slot count for the published 586 collision estimate

This verifies the local arithmetic count used in the other Dot's
[coefficient-energy derivation (0e2e645)](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0e2e645)
and its handoff snapshot f6f2914. The aggregate \(\sum_Q\|B_Q\|_2^2\lesssim S^6H^4\) and the nonproportional contribution \(S^4H^7\) are **the other Dot's existing analytic result**, not a new bound here.

Take coprime integers \(\alpha,\beta\) with \(0<\alpha\), prescribe any signed \(t\), and count integer solutions
\[
 0<|a|\le H,\qquad L\le s\le U,\qquad \beta a-\alpha a'=ts.
\]
There is no primality condition on \(s\) or any sign or size requirement on \(a'\). For a counted pair \((a,s)\), \(a'\) is unique. The exact congruence support is therefore the finite set of pairs with \(\alpha\mid\beta a-ts\).

* \(\delta=\gcd(\alpha,t)\) divides \(a\), by the divisibilities and Bézout for \(\alpha,\beta\).
* At a given \(a\), the \(s\) values are in one class modulo \(D=\alpha/\delta\). This statement works for signed \(t\) and for \(t=0\).
* The quotient map \((a,s)\mapsto(a/\delta,s/D)\) is injective on the support. The cardinality is at most
  \[
  2\lfloor H/\delta\rfloor(\lfloor U/D\rfloor+1-\lfloor L/D\rfloor),
  \]
  with the second factor truncated at zero for an empty or reversed interval. In particular it is at most \(4GH\) whenever \(G\ge1\) and \(U-L\le G\alpha\). The nonzero \(a\) hypothesis is used in the first factor.

For the four-prime collision count take \(\alpha=r/(r,r')\), \(\beta=r'/(r,r')\), and \(t=(\beta a-\alpha a')/s\). Then the dyadic \(s\)-window has length \(O(G\alpha)\) for \(G=(r,r')\) up to a fixed scale constant. The exact quotient count verifies the \(O(GH)\) slot even with \(s\) extended to integers. It does not formalize the divisor counting, outer four-slot sums, spectral inequality, or the signed first-box bound.

From the repository's lean/ with the pinned Lean and Mathlib run:
    lake env lean -DwarningAsError=true ../collab/dot/FejerSlotCounting.lean

All four #print axioms show only standard Lean/Mathlib axioms.
