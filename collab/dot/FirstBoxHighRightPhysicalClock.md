# A complete physical tuple with a large primitive clock

This is a **different decomposition of full physical tuples** in the \(w_G\)-majorized high-right comparison of 98600ec6. Use the same \(u,A,g,t\) conditions, two original distinct right primes, actual b-Poisson hats, and fixed common modes. No mask from the integrated dual rays of 14e5bacb, short \(J\), or short left or right additive lifts is imposed. One may carry the literal geometric \(z,z',h\) subsets independent of \(g,n\), including the wide one-pole geometry.

Fix a physical tuple \(u,r,r',z,z'\) with \(z'=z+uh\), \(u\)-units \(z,z'\), \(r\nmid z\), \(r'\nmid z'\), and put
\[
 R=rr',\qquad x_0=A\bar z\bmod u,\quad 0\le x_0<u,\qquad
 Y=(x_0z-A)/u,\quad Y'=(x_0z'-A)/u.
\]
Here \(A\) is a unit at \(u,r,r'\). Let a large matched direction be a primitive pair \(j_0,n_0\) with \(n_0>0\),
\[
 \begin{gathered}
 u\mid j_0+x_0n_0,\quad r\mid z j_0+A n_0,\quad r'\mid z'j_0+A n_0,\\
 L_0=\min\!\left(\frac{uS^2}{G|j_0|},\frac{uS^2}{T n_0}\right)
                    \ge A^{.1763},\qquad T=NS,
 \end{gathered}
\]
the first ratio being infinite for \(j_0=0\). A tuple is tagged if it admits such a pair. On these exact tuples we pay the entire nonconstant high-right correction with power saving. The remaining term is the exact finite real clock given below; in particular it vanishes when \(n_0\) exceeds the upper support of \(|g|\), including continuously resonant slopes for which no actual multiple lies in the two supports.

## 1. Unique primitive clock and the local formulas

Let \(\mu_0=(j_0+x_0n_0)/u\). The integer vector \((n_0,-\mu_0)\) is primitive since any common divisor of \(\mu_0,n_0\) divides \(j_0,n_0\). It belongs to the true primal lattice
\[
 \Lambda=\{(g,n)\in\mathbb Z^2:
        gY+n z\equiv0\pmod r,\quad gY'+n z'\equiv0\pmod {r'}\}.
\]
Indeed \(u(\mu_0 z-n_0Y)=z j_0+A n_0\), and the same at \(z'\). Both congruences independently have surjective \(n\)-coordinate modulo their distinct primes, so \([\mathbb Z^2:\Lambda]=R\). If there were two such large directions their primitive vectors would have determinant \(O(S^3/(G A^{.3526}))=o(R)\), since \(n_0\ll S/A^{.1763}\), \(|\mu_0|\ll S^2/(G A^{.1763})\), and \(G\ge1\). The determinant is a multiple of \(R\); hence it vanishes and the sign convention \(n_0>0\) makes the pair unique. In particular \(n_0<u,r,r'\).

Use additive coefficients \(f_r(c)=\sum_a\gamma_r(a)e_r(ac)\) for the exact high-right multiplier before the complete right sums in 98600ec6. Write each factor as the constant 1 minus the low bump; the bump coefficients have uniform supremum \(O(C_0/S)\) and bounded \(\ell^1\) envelope by 2a3f5b81. After summing the right \(c,c'\), a fixed pair \(a,a'\) gives the actual translated lattice
\[
              gY+(n+a)z\equiv0\pmod r,\qquad
              gY'+(n+a')z'\equiv0\pmod {r'} .
\]
The plus signs agree in the two shifts because the opposite factor and its additive coefficients are conjugated together. The \(r r'\) from the two finite sums cancels the two b-Poisson denominators, leaving \(K^2\) times the original prime weights and b-hats. Throughout \(t=gx_0+u n\); the weights are exactly \(w_G(g/G)w(t/T)\), with the compact signed \(g\)-support away from zero.

For a supported lattice point let
\[
 M=\mu_0g+n_0n=\frac{j_0g+n_0t}{u}.
\]
Then \(|M|\ll S^2/L_0\), both signs included, and
\[
  M\equiv-n_0 a\pmod r,\qquad M\equiv-n_0a'\pmod {r'},
               \qquad M\equiv\mu_0g\pmod{n_0}.
\]
No unit at \(h\) is needed; these formulas include \(h=0\).

## 2. Actual finite clock and pay the shifted pieces

For \(a=a'=0\) we have \(R\mid M\), so \(M=0\). Since \((\mu_0,n_0)=1\), precisely
\[
          g=k n_0,\quad n=-k\mu_0,\quad t=-k j_0,\qquad k\in\mathbb Z .
\]
The exact base scalar on this whole tuple is therefore
\[
             \sum_{k\in\mathbb Z}
                   w_G(k n_0/G)\,w(-k j_0/T).
\]
This is finite, nonnegative, and is zero whenever there is no actual common multiple in the supports. In particular \(k=0\) is excluded by \(w_G(0)=0\); \(n_0>\sup\{|g|:w_G(g/G)\ne0\}\) makes the contribution zero regardless of real resonance. The physical hats and prime weights multiply this scalar and were not made nonnegative.

For a low term at \(r\), fix the other label \(a'\) first; the opposite one-low term is identical with the roles switched. The allowed \(M\)'s are in an interval of length \(O(S^2/L_0)\) on an \(r'\)-progression, of length \(O(1+S/L_0)\), so each residue class modulo \(n_0\) occurs at most \(O(1+S/(L_0n_0))\) times because \((r',n_0)=1\). The actual signed \(g\)-interval selects \(O(\min(G,n_0))\) such classes through the injective multiplier \(\mu_0\bmod n_0\) (if \(n_0=1\) this means the unique class). Each \(M\) has \(O(1+G/n_0)\) possible \(g\)'s, with \(n\) unique, and determines one \(a\bmod r\) since \(n_0\) is a unit there. This also applies when \(G<n_0\) or \(S/(L_0n_0)<1\); neither count is replaced by a fractional density alone. Multiplying by the coefficient supremum \(C_0/S\), and the bounded \(\ell^1\) norm on the other side, gives
\[
                  \ll \frac{C_0G}{S}
                             \left(1+\frac{S}{L_0n_0}\right)
\]
for the total shifted scalar, using
\(\min(G,n_0)(1+G/n_0)\ll G\).
These estimates are on the actual compact \(g,t\) geometry, not a completion in \(g\) with a removed primality or unit test.

## 3. Normalization, true zero cases, and scope

For a dyad \(L_0\asymp L\) and \(n_0\asymp W\), we have \(W\ll S/L\), and \(j_0\) has \(O(uS^2/(GL))\) choices. The \(u\)-condition gives one residue \(z\bmod u\), since \(n_0\) is a unit at \(u\) and the condition \(j_0+x_0n_0=0\bmod u\) also forces \(j_0\) to be a unit. The common Schwartz tails permit \(O_\epsilon(A^\epsilon V)\) choices of \(z\) in this class and \(O_\epsilon(A^\epsilon V)\) choices of \(h\). When both divided lock integers are nonzero they recover both right primes divisor-wise. This count uses the original right prime weights only through their bounded envelope. Combining the \(K^2\) prefactor, both hats and the shifted-scalar estimate gives normalized cost at most
\[
 A^\epsilon
 \frac{K^2\,N(N S^2/(G L))\,W V^2}{N^2S^3}
       \frac{C_0G}{S}\left(1+\frac{S}{LW}\right)
 \ll_\epsilon A^\epsilon\frac{S C_0}{L^2}.
\]
The inherited outside \(F\) has canceled on both sides. The supremum exponent for \(L\ge A^{.1763}\) is \(-.000115\).

If \(z j_0+A n_0=0\), then \(|z|\mid A n_0\) and \(j_0\) is fixed by \(z,n_0\); likewise with \(z'\) in the opposite orientation. Every translated lattice has at most one \(M\) representative in the fixed \(O(R/L)\) interval, and then \(O(1+G/W)\) points. Use the full bounded additive \(\ell^1\) envelopes rather than the shift saving. For one zero there are \(O_\epsilon(A^\epsilon N W V S)\) outer choices, allowing the prime on its zero side free and recovering the other by a nonzero divisor. If both vanish, \(h=0\) because \(j_0\ne0\) on that event, and both right primes may be free, giving \(O_\epsilon(A^\epsilon N W S^2)\) choices. Including the physical \(K^2\), their normalized costs are respectively
\[
       \ll_\epsilon A^\epsilon \frac{K(W+G)}{NS},
       \qquad \ll_\epsilon A^\epsilon \frac{K^2(W+G)}{NS}.
\]
They are strict at the enclosing corners since \(W\ll S/A^{.1763}\) and \(G\ll F\); the worst exponents are at most \(-.313515\) and \(-.160780\). No artificial zero \(z,z'\) or nonunit local inverse has been used.

Conversely, any supported point of the constant-constant physical piece automatically has a large matched primitive direction: write \((g,n)=k(n_0,-\mu_0)\) with \(n_0>0\) and primitive vector. The factor \(k\) is a unit at \(u,r,r'\) because \(|k|\le|g|\ll u,r,r'\). Thus \(j_0=u\mu_0-x_0n_0=-t/k\) and \(n_0=g/k\) satisfy all three divided locks. They are primitive since \((u,n_0)=1\), and \(L_0\asymp S/n_0\gg S/G\). In particular the base physical term on the untagged complement is zero; this observation alone is **not** a bound on that complement's shifted terms.

This proof concerns the whole physical tuple, including **all** its joint duals. It must not be imposed as an additional mask on an already integrated large ray or on the previous short-shear deletion. It leaves the genuine signed finite-clock term when an actual \(k\) exists and does not bound the full first box.

[Finite primitive lattice and signed-clock checker](check_first_box_high_right_physical_clock.py).
