# The normalized shifted Kl₂ pair operator on arbitrary odd moduli

Status: a local estimate, independent of the analytic application in eac18ca2. The result alone does not split any signed Type I Gram or prove its generic covariance. In particular, any use of Selberg's identity, true \(\ell\) Fourier modes, or positive divisor-profile splitting belongs to a separate argument.

For odd \(q\ge1\), write
\[
 K_q(z)=q^{-1/2}S_q(1,z),\qquad
 F_{q,\delta}(m,x)=K_q(mx)\overline{K_q((m+\delta)x)} .
\]
The unnormalized counting-\(\ell^2\) operator with rows \(m\bmod q\), columns \(x\bmod q\) satisfies, uniformly in \(\delta\),
\[
              \boxed{\ \|F_{q,\delta}\|_{2\to2}
                         \ll_\epsilon q^\epsilon\sqrt{q\,(q,\delta)}\ }. \tag{1}
\]
The same bound holds for the same-sign pair, since \(K_q(z)\) is real (conjugate by changing the original Kloosterman variable to its negative). We allow \(\delta=0\), when \((q,0)=q\). Modulus 1 is interpreted as the single tautological entry.

## 1. Normalized stationary phase at \(p^k\), \(p\) odd, \(k\ge2\)

Put \(q=p^k\) and \(\chi_p\) for the quadratic character modulo \(p\). Write \(G_p(a)=\sum_{t\bmod p} e_p(a t^2)\), so \(G_p(a)=\chi_p(a)G_p(1)\) for units \(a\), and \(G_p(1)=\sqrt p\,\varepsilon_p\) with \(|\varepsilon_p|=1\). For unit \(z\) the exact formula is
\[
 K_q(z)=
 \begin{cases}
 \displaystyle\sum_{a^2=z\ (q)} e_q(2a),& k\ \text{even},\\[3pt]
 \displaystyle\varepsilon_p\sum_{a^2=z\ (q)} \chi_p(a)e_q(2a),&
                         k\ \text{odd}.
 \end{cases}                                                       \tag{2}
\]
For \(p\mid z\), the trace \(K_q(z)\) is zero.

Here is the elementary stationary-phase normalization. If \(k=2l\), split the original unit variable into its class \(a_0\) modulo \(p^l\) and the \(p^l\) lifts \(a_0+p^l t\). The linear phase sum vanishes unless \(1-z a_0^{-2}\equiv0\bmod p^l\). Every such root is a unit and uniquely lifts to \(a^2=z\bmod p^{2l}\). Recenter at \(a\), when the phase is \(2a\bmod p^{2l}\) throughout the class. Thus each root contributes \(p^l e_q(2a)\) before division by \(\sqrt q\). If \(k=2l+1\), \(l\ge1\), first vary the \(p^l\) lifts of each class modulo \(p^{l+1}\); this imposes \(1-z a_0^{-2}\equiv0\bmod p^l\). Recenter each surviving root class modulo \(p^l\) at its unique full \(p^{2l+1}\) root \(a\). The \(p^{l+1}\) lifts \(a+p^l t\) have phase \(2a+p^{2l}t^2/a\bmod p^{2l+1}\); the cubic error vanishes even for \(l=1\). Hence the contribution is \(p^l G_p(a^{-1}) e_q(2a)\) before dividing by \(\sqrt q\). For \(z\) nonunit the stationary congruence has no unit solution, in either parity. The same proof handles an empty root set. This also shows that product conjugation in (2) cancels the \(\varepsilon_p\) factor exactly.

## 2. Two root branches and regular change of index

For the rest of the \(p^k\) proof, by (2) we may take \(x,m,m+\delta\) units (all other matrix entries vanish). For square roots
\[
                    a^2=mx,\qquad b^2=(m+\delta)x,
\]
set \(v=a-b,\ w=a+b\). Then \(vw=-\delta x\) and the phase of the product in (2) is \(e_q(2v)\). Because \(p\) is odd and \(a,b\) are units, at least one of \(v,w\) is a unit. Let
\[
                        f_\delta(t)=\frac{(t-\delta)^2}{4t}
                              \qquad (t\in(\mathbb Z/q)^\times).
\]
All contributing \(t\)'s below have \(t\not\equiv\pm\delta\bmod p\), which is just the condition that \(a,b\) be units. On this set \(f_\delta'(t)=(1-\delta^2/t^2)/4\) is nonzero modulo \(p\); for each \(m\), the congruence \(f_\delta(t)=m\) has at most two such roots modulo \(q\), since it is quadratic at \(p\) and all those roots lift uniquely. Thus the matrix pushing an input at \(t\) to \(m=f_\delta(t)\) has norm at most \(\sqrt2\): each column has one entry of magnitude at most 1, and each row at most two of them. This also covers the extra fixed quadratic signs below.

**Branch \(v\) a unit.** Set \(t=v^2/x\), so \(w=-\delta x/v\) is determined. The two original roots are recovered as \((w+v)/2,(w-v)/2\), giving \(m=f_\delta(t)\) and
\[
       ab=\frac{x}{4t}(\delta^2-t^2).
\]
Here \(x/t\) is a square modulo \(p\) on the root fiber \(v^2=xt\), so the only odd-\(k\) multiplier \(\chi_p(ab)\) is \(\chi_p(\delta^2-t^2)\), independent of \(x\). Consequently the kernel before the regular \(t\mapsto m\) push is a bounded row multiplier applied to
\[
                       \sum_{\substack{v\in U_q\\v^2=xt}} e_q(2v),
                           \qquad U_q=(\mathbb Z/q)^\times.           \tag{3}
\]

**Branch \(v\) a nonunit.** Necessarily \(p\mid\delta\), and \(w\) is a unit. Set \(t=w^2/x\), so \(v=-\delta x/w\) and \(m=f_\delta(t)\) again. The odd-\(k\) multiplier now is \(\chi_p(t^2-\delta^2)\), independent of \(x\) by the same square factor \(x/t\). Put \(y=w/t\); then \(y^2=x/t\) and \(x/w=y\). The kernel before the regular push is a bounded row multiplier applied to
\[
                   \sum_{\substack{y\in U_q\\y^2=x/t}}e_q(-2\delta y).
                                                                    \tag{4}
\]
Conversely (3) and (4), with their declared branch and unit gates, recover the original roots uniquely, so there is no extra factor for the two choices of signs. If \(p\nmid\delta\), (4) is absent. If \(\delta=0\bmod q\), the second branch gives the actual \(a=b\) records, not an artificially discarded stationary axis.

## 3. Mellin norm and CRT

The function \(L_a(z)=\sum_{v\in U_q,\ v^2=z}e_q(a v)\) has multiplicative transform, for any character \(\psi\) on \(U_q\),
\[
                   \sum_{z\in U_q}L_a(z)\psi(z)
                     =\sum_{v\in U_q}\psi(v)^2 e_q(a v).
\]
Thus the multiplicative product and quotient kernels in (3)–(4) have operator norm bounded by the largest magnitude of these Gauss sums, since changing one variable to its inverse is unitary. Uniformly in every character \(\eta\) and every \(a\bmod q\),
\[
            \left|\sum_{v\in U_q}\eta(v)e_q(a v)\right|
                                 \le \sqrt{q\,(q,a)}.                \tag{5}
\]
Indeed if \(\eta\) has conductor \(p^f\), \(f\ge1\), sum over lifts of each reduced unit modulo \(p^f\). It is zero unless \(p^{k-f}\mid a\); if nonzero, the remaining primitive Gauss sum forces \(v_p(a)=k-f\) and has absolute value \(p^{f/2}\) times \(p^{k-f}\). This is exactly the right side of (5). For the principal character, the exact Ramanujan values \(\varphi(q),-q/p,0\) in the three valuation ranges verify (5). In particular exponent \(a=2\) costs \(\sqrt q\), and \(a=-2\delta\) costs \(\sqrt{q(q,\delta)}\).

Combining (3)–(5) and the regular fiber bound proves (1) at every \(p^k\), \(k\ge2\), with an absolute constant. For \(k=1\) and \(\delta\ne0\), use the proved shifted-pair operator of eac18ca2 §1. If \(p\mid\delta\) here, the pointwise Kloosterman bound gives operator norm at most \(4p=4\sqrt{p(p,\delta)}\). Finally CRT writes \(K_q(mx)\) as a product of local \(K_{p^k}\)'s at \(mx\) times fixed unit factors \(\overline{q/p^k}^{\,2}\). Absorb each unit factor by permuting the corresponding \(x\)-coordinate; it is the same factor in both members of the pair. The operator is the tensor product of the local matrices, and the absolute constants cost only \(O(1)^{\omega(q)}\ll_\epsilon q^\epsilon\). This proves (1) for all odd \(q\).

Finite checker: python -B collab/dot/check_shifted_kl2_pair_odd.py. It checks 110 stationary-phase values at \(q=9,25,27,49\), 3,836 regular-fiber table entries, and 126,950 root-pair kernels (21,442 with \(p\mid\delta\)) in the exact cyclotomic quotient. It also checks 11,025 odd CRT gcd factor cases. The operator bound follows from the displayed analytic/finite identities, not by extrapolating the tests.
