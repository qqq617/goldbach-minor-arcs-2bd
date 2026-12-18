# Signed complementary-modulus average in the active moving-column Gram

This is a signed sector of the **same positive same-cusp Maaß comparison** as 65cb9c22 for the one-missing leading term. It retains the moving pooled right column \(g_{\mathcal L}(R)\) at its actual level \(\mathcal L=t s_1s_2\), and Dirichlet GRH. It addresses an all-three-level-active part, by a genuine signed sum in the complementary integer modulus, despite the column varying in t. The current statement is confined to the true unit stratum \((nR\,n'R',c)=1\), nonquadratic primitive characters and the stated conductor/cofactor corridor; the remaining moving square is open.

## 1. Actual coefficient and exact primitive/imprimitive factorization

Keep one genuine separated square from 65cb9c22, with fixed level \(B\mathcal L\) (possibly \(B<b\)), \(B\mid b\), \(y=nR\), \(y'=n'R'\) and the actual short smooth n-cap \(f(n/J)\), \(J\ll_\varepsilon A^\varepsilon F\). The right aperture is \(Y\ll_\varepsilon A^\varepsilon S T\) as there. All original q/r pooling and any pre-existing right divisor support remain in \(g_{\mathcal L}(R)\), which is not assumed common across levels but is independent of the *geometric complementary variable* \(l\). The same-sign test is the finite pinned 005c cap, and \(c=B\mathcal L l\asymp JY/Z\). The small-Z tail where \(Bl\) can meet \(\mathcal L\) is discarded as in 65cb9c22 by the geometric \(Z^D\) cutoff; here \((Bl,\mathcal L)=1\). Fixed sign choices do not change the argument. We start with the **whole true unit stratum**, not a projection that commutes with the previously paid nonunit strata.

In this stratum expand \(S_c(y,y')=S_c(1,yy')\) into multiplicative characters. Restrict to characters nonprincipal at all three actual level primes. Each such nonzero Gauss term has a primitive character \(\chi\) modulo \(M=\mathcal L w\) inducing the character at c; write \(c=Ms\), so \(Bl=ws\). Nonzero imprimitive Gauss factors require **squarefree s and \((s,M)=1\)**. For example, prime by prime unmatched higher lifts at conductor-supported factors give zero, and on outside factors only the squarefree principal Gauss \(\mu(s)\) survives. By CRT the exact Gauss-square coefficient is
\[
 \frac{\tau_c(\chi_{\mathrm{ind}})^2}{c\,\varphi(c)}
   =\frac{\tau_M(\chi)^2}{M\varphi(M)}
                  \frac{\mu(s)^2\,\chi^2(s)}{s\varphi(s)} .
\]
The inherited factor \(\overline\chi(yy')\) is independent of s, since the character is extended with the **separate** true unit condition \((yy',s)=1\) and retains both M-unit gates. CRT units or signed y only supply the same unit phases and do not alter this division. Under the chosen expansion \(|\tau_M(\chi)|^2=M\). Only \(\chi^2\ne1\) as a character of \(U_M\) is treated here. This is automatic if one of the actual level primes has a nonquadratic character, but we do not infer it merely from all three being nonprincipal. A globally quadratic character is explicitly not paid by the following signed average.

Fix w and a full smooth s-dyad \(s\asymp S_0\), with \(S_0\asymp JY/(M Z)\) for nonempty blocks. The exact B-divisibility requires \(B_0=B/(B,w)\mid s\). Insert the two real unit indicators by Möbius on \(s\):
\[
 1_{(y,s)=1}1_{(y',s)=1}
 =\sum_{d_1\mid s,\ d_1\mid y}\mu(d_1)
    \sum_{d_2\mid s,\ d_2\mid y'}\mu(d_2),
       \qquad D=[B_0,d_1,d_2]\mid s.
\]
If D is not squarefree or meets M this arm of the exact Gauss coefficient vanishes. No unit guard on s was broadened in reaching this sum.

## 2. Signed s-correlation and the growing log test

Separate the geometric \(\Phi_Z\) in its single compact logarithmic product coordinate, now with \(-2\log(s/S_0)\) as its third term. The actual c-dyad cutoff has the form \(W_c(c/(JY/Z))\). After fixing M and \(S_0\asymp JY/(MZ)\), this is \(W_c((MS_0 Z/(JY)),s/S_0)\), a bounded smooth s-cap with uniformly bounded scaled derivatives. Multiply it by the chosen smooth s-dyad and a fixed compact padding if needed; none of these caps depends on n, R, or the Mellin mode. Write \(\xi\) for the one log Fourier mode, so the s-variable contributes \((s/S_0)^{-2i\xi}\), up to the fixed Fourier convention. At each fixed \(\chi,\xi,D\), the resulting remaining s-sum satisfies
\[
 \left|
   \sum_{\substack{s\asymp S_0,\ D\mid s\\(s,M)=1}}
     \frac{\mu^2(s)\,\chi^2(s)}{s\varphi(s)}(s/S_0)^{-2i\xi}\,W(s/S_0)
 \right| \ll_\varepsilon A^\varepsilon S_0^{-3/2}D^{-1/2}
\]
uniformly in the actual polynomial-sized labels and modes. Indeed put \(s=D u\), \(U=S_0/D\), \(\psi=\chi^2\) (with its zero padding on M-nonunits), and retain \((u,D)=1\) from the exact squarefree condition. The remaining Dirichlet series of \(\mu^2(u)(u/\varphi(u))\psi(u)1_{(u,D)=1}\) equals \(L(z,\psi)\) times the absolutely convergent local correction
\[
   \prod_{p\nmid DM}(1-\psi(p)p^{-z})
                   (1+(p/(p-1))\psi(p)p^{-z})
     \prod_{p\mid D}(1-\psi(p)p^{-z}).
\]
On \(\Re z>1/2+\varepsilon\) the infinite product is bounded by convergence of \(\sum_p(p^{-1-\Re z}+p^{-2\Re z})\), and the D-factors cost \(A^\varepsilon\). The actual \(\psi\) is globally nonprincipal, possibly imprimitive; its imprimitive Euler factors at the true modulus remain included. Smooth Mellin and Dirichlet GRH therefore give \(O_\varepsilon(A^\varepsilon\sqrt U)\), uniformly in the translated imaginary Mellin argument. The fixed D-portion of \(s/\varphi(s)\) costs \(A^\varepsilon\); \(s^{-2}\) contributes \(S_0^{-2}\), yielding the display. The bounded nonempty \(U\) cases are trivial, and a nonempty dyad has \(U\gg1\) up to absolute constants. There is no appeal to a long interval independent of the actual divisibility step, or to sharp summation over partially truncated dyads.

For \(Z\ge1\) the geometric log Fourier transform here satisfies the **stronger weighted bound**
\[
        |\widehat F_Z(\xi)|\ll_{D_1,\varepsilon}
                 A^\varepsilon Z^{-1}(1+|\xi|/Z)^{-D_1}.
\]
Use the actual pinned 005c geometric profile \(x^{-1/2}\sum_\pm e^{\pm i x}a_\pm(x)\), \(x\asymp Z\); over the compact log variable \(u\) the second derivative of \(\pm Z e^{u/2}-c\,\xi u\) has uniform size Z, regardless of \(\xi\). Second derivative van der Corput gives \(Z^{-1/2}\) in addition to the original \(Z^{-1/2}\) amplitude. For \(|\xi|\gg Z\), integrate by parts in the full phase to obtain the displayed tail, using only scaled derivatives of \(a_\pm\) after extracting \(e^{\pm ix}\). For \(Z\le1\), the original bounded log derivatives give \(O_{D,D_1,\varepsilon}(A^\varepsilon Z^D(1+|\xi|)^{-D_1})\). All parts with modes outside a fixed polynomial range are negligible by these tails. This separation is in the actual growing log test, not a bounded-derivative approximation to \(e^{ix}\).

## 3. Divisibility and Mellin spacing in the true right column

In side i of the matching \(d_i\mid nR\), put \(a_i=(d_i,R)\), \(g_i=d_i/a_i\), so \(n=g_i n_0\). For fixed divisor labels the short factor is a smooth coefficient at length \(J/g_i\), with its original n-range and any log mode; all true allocations affecting R stay in the actual column. As \(\chi\) is nonprincipal, Dirichlet-GRH smooth cancellation here is \(O_\varepsilon(A^\varepsilon\sqrt{J/g_i})\) on every nonempty progression. This uses the actual M-unit character on \(n_0\) and uses no incomplete additive χ bound.

The remaining right character sum at fixed \(a_i,g_i\) is a Mellin polynomial in \(R/a_i\), with coefficients the actual \(g_{\mathcal L}(R)\) restricted by \((R,d_i)=a_i\). If \(a_i\) shares a prime with M this term vanishes; otherwise \(\chi(a_i)\) has unit modulus. After replacing the right coefficients by their true squared norm bound on multiples of \(a_i\), use character orthogonality and log spacing within an \(R/a_i\) residue modulo M. Indeed \((R/Y)^{i\xi}=(R/a_i)^{i\xi}(a_i/Y)^{i\xi}\); the latter factor is common and does not enter the norm. Character Parseval on \(R/a_i\bmod M\) now compares only right representatives whose difference is a multiple of M. Distinct representatives in the \(Y/a_i\) dyad have log separation at least a constant times \(a_i M/Y\) by the derivative of log, and for any interval I,
\[
 \frac1{\varphi(M)}
 \sum_{\chi\bmod M}\int_I
 \left|\sum_{R\equiv0(a_i)}
       G(R)\,\overline\chi(R/a_i)(R/Y)^{i\xi}\right|^2 d\xi
   \ll (|I|+Y/(a_iM))\sum_R |G(R)|^2 .
\]
This follows, for example, by a Gaussian majorant of the interval after character orthogonality: the transformed Gaussian row sum is bounded by its central size \(O(|I|)\) plus the reciprocal separation. In each exact arm \(G\) includes the stated gcd restrictions, dropped only on the nonnegative right side. There is no uniform assumption on the shape or prime-label dependence of \(G\). With the weighted \(\widehat F_Z\) just proved, this yields the factor
\[
   O(A^\varepsilon\min(1,Z^D))
                  \left(1+\frac{S_0}{J a_i}\right)
\]
in that squared right norm: for \(Z\ge1\) the interval length is \(O(Z)\) with rapidly summable tails, while \(Y/(MZ)\asymp S_0/J\); for \(Z\le1\) the interval length is \(O(1)\) and the same upper factor suffices. The two signs of the Mellin mode have identical norm. The use of integrated log spacing before a right absolute value is essential to avoid a spurious factor \(Z/J\) on large-Z dyads.

Cauchy over the actual \(\chi,\xi\) after the signed s-sum uses \(|\tau_M(\chi)^2/M|=1\) and the two just-established separated n and right bounds. Since \(D^{-1/2}\le(d_1d_2)^{-1/4}\), the two outer divisor sides can now be bounded independently. On one side its bound, apart from \(A^\varepsilon\min(1,Z^{D/2})\), is at most
\[
 \sqrt J\sum_{g\ll J} g^{-3/4}
       \sum_{a\ll S_0}a^{-1/4}
          \left(1+\frac{S_0}{Ja}\right)^{1/2}
                   \|g_{\mathcal L}\,1_{a\mid R}\|_2
 \ll_\varepsilon
   A^\varepsilon J^{3/4}
       \left(S_0^{1/4}+\sqrt{S_0/J}\right)\|g_{\mathcal L}\|_2.
\]
Here \(d_i=a_i g_i\), a nonempty n-division gives \(g_i\ll J\), and \(d_i\mid s\) gives \(a_i\ll S_0\). In the last inequality the sum of the squared right norms over a is at most \(A^\varepsilon\|g_{\mathcal L}\|_2^2\) by **actual divisibility of each R**; use \(\sum a^{-1/2}\ll S_0^{1/2}\) and \(\sum a^{-3/2}\ll1\) for the two summands. The orthogonality count sees the true R indexing after the r-pooling; it cannot be repeated with a synthetic independent q column without repaying the norm.

## 4. Strict signed corridor

The signed contribution for fixed w and one compatible \((Z,S_0)\) dyad, relative to \(J\|g_{\mathcal L}\|_2^2\), is consequently
\[
       O_\varepsilon(A^\varepsilon)\min(1,Z^D)
       \left(\frac{\sqrt J}{S_0}
                    +\frac1{\sqrt{J S_0}}\right).
\]
Each fixed w uses its actual complementary modulus \(Bl=ws\); no free extra l or t count is inserted. Summing all complete smooth s dyads with \(S_0\ge A^{.060}\) and the actual \(w\le A^{.020}\), including the ordinary logarithmically many Z-dyads and their true compatibility, costs at most \(A^{-.010+\varepsilon}\) relative to the same packed square (\(J\ll_\varepsilon A^\varepsilon F\), \(\log_A F\le .027835\), and \(J\gg1\) on a nonempty n-dyad). One may choose a smooth dyadic partition and assign full blocks to this corridor; there is no unsmoothed frequency or divisor selector smuggled into \(W\).

This is a genuine signed complementary average under Dirichlet GRH, with the original level-dependent second column at each actual level. The full-conductor complementary regime, the globally quadratic \(\chi^2=1\) sector, the separate nonunit reduced strata, and the fully new cusp remain open. No conclusion of a small complete moving Maaß square or a complete missing-one leading bound follows from this partial corridor.

[Gauss and dyadic-spacing checker](check_first_box_ell_sampled_complementary_character_average.py).
