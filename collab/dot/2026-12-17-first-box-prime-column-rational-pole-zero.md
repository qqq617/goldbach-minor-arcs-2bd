# True six-survive trace: exact zero of the fourth simple-pole coefficient

Stay in the actual original-prime sixth comparison, after the simultaneous distinct-\(d,\ell,p\) and all-six rational-survival reductions. This is an absolute bound on a **selected signed sector** of that actual trace: the rational coefficient of the pole at zero in the \(r\)-local \(u\)-phase is zero. The same proof also pays an explicitly narrower *modular* sector, with a separate right-divisibility gate. No uniform estimate for an arbitrary modular pole-zero or nonzero wide phase is claimed.

At true level \(c=ur\) the rows are \(X_i=A g_i\bar d_i\bmod c\), with actual \(u,d_i\asymp N\) prime, \(r,p_i\asymp S\) prime, own units, and \(d_i=u-g_i\ell_i\). The \(d_i\)'s, \(\ell_i\)'s, and \(p_i\)'s are each pairwise distinct. The six signed nonzero digits have size \(O_{\log}(H)\), and subscripts are cyclic. Write
\[
  \delta_i=a_i/p_i-b_i/p_{i+1},\qquad
  \xi=\sum_i(g_i/d_i)\delta_i,\qquad
  \nu=\sum_i\delta_i/\ell_i .
\]
These denote ordinary rational numbers. On the true units, the \(r\)-local phase of \(e_{ur}(A \xi)\) is
\[
 e_r\left(A\sum_i\frac{\delta_i}{\ell_i}
        \left(\frac{1}{u-g_i\ell_i}-\frac1u\right)\right).
 \tag{1}
\]
Indeed \(g_i/(u d_i)=\ell_i^{-1}(d_i^{-1}-u^{-1})\). At fixed \((\ell_i,g_i)\) the three nonzero poles \(g_i\ell_i\) are distinct modulo the true \(r\): the integer differences are differences of distinct \(d_i\)'s of size \(O(N)\ll r\), and each \(0<u-d_i\ll N\). The coefficient at zero in (1) is \(-A\nu\bmod r\). The stronger **rational** identity \(\nu=0\), not its modular vanishing alone, is the first sector estimated below.

## 1. Fixed cyclic labels and local divisors

Put
\[
   W_i^\ell=\ell_{i-1}a_i-\ell_i b_{i-1}.
\]
Since \(\ell_i\asymp P\ll p_i\), the rational condition \(\nu=0\) forces \(p_i\mid W_i^\ell\) for all \(i\) by the exclusive prime \(p_i\) in this \(\nu\)-phase. In that divisor-gated class, set \(s_i=W_i^\ell/p_i\), so
\[
        \nu=\frac{\sum_i \ell_{i+1}s_i}{\ell_1\ell_2\ell_3},
                  \qquad |s_i|\ll_{\log} P H/S=o(N).
 \tag{2}
\]
This divisibility is on the *pole coefficient* rational number; it is not a consequence of its modular vanishing. It differs from \(p_i\mid W_i^d\), where \(W_i^d=g_i d_{i-1}a_i-g_{i-1}d_i b_{i-1}\) is the true rational \(\xi\) cancellation numerator. In fact, on these distinct-\(d\) rows the two \(p_i\)-predicates are disjoint: \(W_i^d=u(g_i a_i-g_{i-1}b_{i-1})-g_i g_{i-1}W_i^\ell\). If both are divisible by \(p_i\), then \(p_i\mid g_i a_i-g_{i-1}b_{i-1}\); it is an exact equality since \(FH\ll p_i\). The original condition \(p_i\mid W_i^d\) would then force \(p_i\mid d_i-d_{i-1}\), impossible. All variables used here are units at this true \(p_i\).

At fixed \(u\), each actual \(\ell\) has \(O(F)\) rows (choose \(g\) and then \(d=u-\ell g\)). For a positive upper count one may use this multiplicity while dropping primality restrictions *only as counts*, not as replacements in a signed expression. Two elementary averages used below are
\[
 \sum_{\ell\asymp P}(\ell,m)\ll A^\epsilon P\quad(m\asymp P),\qquad
 \sum_{0<|b|\ll_{\log} H}(m,n b)\ll A^\epsilon H(m,n).
 \tag{3}
\]
The first expands divisors of \(m\) and counts \(O(P/t)\) multiples for \(t\mid m\), since \(m\asymp P\); the second divides by \((m,n)\) and uses \(\sum_{b} (m/(m,n),b)\ll H A^\epsilon\) by the same floor count with no \(b=0\). After allowing \(O(F)\) actual rows per \(\ell\), these bounds give a divisor-level average for one pair gcd and for a product of two gcds sharing an \(\ell\) vertex.

## 2. All nonzero \(W_i^\ell\)

Freeze \(u,r\), three rows, and all digits except \(a_i\). Both \(W_{i-1}^\ell,W_{i+1}^\ell\) are then fixed nonzero, allowing only divisor-many choices of the corresponding two right primes. Thus their \(s\)'s are fixed. Rational \(\nu=0\) now fixes the integer \(s_i\) by (2), if it exists. With \(m_0=(s_i,\ell_{i-1})\), the exact relation
\[
       s_i p_i=\ell_{i-1}a_i-\ell_i b_{i-1}
\]
gives a single \(p_i\) progression modulo \(\ell_{i-1}/m_0\), since \(s_i/m_0\) is a unit there. It is empty unless \(m_0\mid\ell_i b_{i-1}\), and otherwise contains
\(O(1+S(\ell_{i-1},\ell_i b_{i-1})/P)\) candidate primes. For each \(p_i\) the missing digit is recovered from the exact equality, not a modular lift. Do not count divisors of a vanishing \(W\).

By (3) average over the still frozen digit \(b_{i-1}\) along with the other four digits, then over the row labels. There are \(O(C)\) true levels and at most \(A^\epsilon N^3\) row triples per level. Hence total normalized by \(C^4\) is
\[
       \ll A^\epsilon\frac{H^5}{S^3}(1+S/P)
       \ll A^\epsilon H^5/(P S^2).
 \tag{4}
\]
The exact worst exponent \(5h-q-\sigma\) is \(-.099010\).

There is a **separate** modular version with the same count: already require \(p_j\mid W_j^\ell\) for all \(j\), and all \(W_j^\ell\ne0\). Impose \(\nu\bmod m\in\Omega\), \(m=u\) or \(m=r\) true prime, where \(|\Omega|\le B\) and \(\Omega\) is fixed before choosing \(p_i,a_i\), possibly after all of the other frozen variables above. The denominator and coefficient \(\ell_{i+1}\) in (2) are units since \(P\ll m\); each chosen residue fixes \(s_i\bmod m\), hence the unique signed \(s_i=o(N)\). Repeat the same positive upper count, now \(B\) times (4). In particular this pays the **gated** single modular zero \(\Omega=\{0\}\) on either axis, not the unrestricted axis.

## 3. One, two, or three zero \(W_i^\ell\)

If \(W_i^\ell=0\), its exact digit equality has only
\(O_{\log}(H(\ell_i,\ell_{i-1})/P)\) nonzero digit pairs: after reducing the ratio, both are the same nonzero integer multiple of fixed primitive integers. This statement may be below 1 and then the count is zero. The corresponding true \(p_i\) is free at cost \(O(S)\). All nonzero \(W_j^\ell\) under the divisor gate give divisor-many primes independently once their own digits are fixed.

* Exactly one zero: the other four digits cost \(H^4\); the one gcd factor averages by (3). The normalized mass is at most \(A^\epsilon H^5/(P S^2)\) even without further imposing (2).
* Exactly two zeros: rational \(\nu=0\) is impossible, and the gated modular zero is also impossible by \(|s_j|<m\) and (2). For the gated general modular window, one can instead upper count this case without the window: two free primes, two unpaired free digits, and two gcd factors sharing a row vertex. The second row-average observation after (3) yields normalized \(A^\epsilon H^4/(S P^2)\), with exact worst exponent \(-.213875\). 
* All three zeros: all three primes are free; the digit product is at most \(A^\epsilon H^3/P^3\) times the triangle product of three pair gcds. Its summed value over \(\ell_1,\ell_2,\ell_3\asymp P\) is \(\ll P^4(\log(2P))^3\). To see this, set \(t=(\ell_1,\ell_2,\ell_3)\), \(\ell_i=t m_i\). The three pair gcds \(d_{ij}=(m_i,m_j)\) are pairwise coprime because \((m_1,m_2,m_3)=1\). Thus each \(m_i\) is a multiple of \(d_{ij}d_{ik}\). At fixed \(t,d_{12},d_{23},d_{31}\) the count is at most \(O((P/t)^3/\prod d_{ij}^2)\); all three products must fit the \(O(P/t)\) sizes. The weight is \(t^3\prod d_{ij}\), giving \(O(P^3/\prod d_{ij})\). Sum the three harmonic series and over \(t\ll P\). This upper bound permits all \(\ell\)'s, hence applies in particular with the true distinctness kept. The \(F^3\) row multiplicity and \(N=PF\) now give normalized \(A^\epsilon H^3/P^2\), with worst exponent \(-.066425\).

Thus the actual rational zero of the pole coefficient in (1) costs \(C^4 A^{-.066425+\epsilon}\) in the original six-survive trace. The separately gated modular axes as stated also have a fixed saving, with no assertion about a modular zero on the complementary \(p_i\nmid W_i^\ell\) support. The nonzero simple-pole interaction and the generic fully active six-vertex trace still remain.

[Exact pole coefficient, modular and corner audit](check-first-box-prime-column-rational-pole-zero.py).
