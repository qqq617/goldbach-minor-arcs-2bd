# Three true right-prime labels in the switched single-p Frobenius

**Scope.** Same positive Frobenius and subsequent opened square as [the initial comparison], with its two named nonprincipal factors at the actual input prime \(r\) and output prime \(p'\). This is not a bound for an independently masked signed original diagonal, nor a transfer to the ordinary switched-unit \(m\). We pay general \(b\le A^{.596}\) and short signed \(j\) through \(A^{.568}\), with explicit zero-carrier terms and a stronger comparison on a true middle-prime top-congruence class. The generic high relative labels remain open.

## 1. Parent and exact local decomposition

The two actual matrices \(M=(w,\nu;c,z)\), \(M'=(w',\nu';c',z')\) are integral, of determinant \(A\), and have positive primitive top rows. On their compact common real mode,
\[
 w\asymp N,\quad \nu\asymp DB,\quad
 |z|\ll A/N,\quad |c|\ll A/(DB),\qquad
 NDB\,\tau\asymp A,\quad \tau=J/D,\quad \kappa= DB/N .
\]
The bound for \(c\) follows directly from the determinant; the others are the original arch. The primed caps are the same. \(g,g'\asymp G\) are positive units at all three genuine right primes, and \(|\Delta|,|\Delta'|\ll J\) are signed. The new \(s,t\) are independent integers of size \(D\), units at \(r,r',p'\), admitted only in the **full positive** Frobenius before opening. Keep the actual original units on \(a,w,w',A\), all three prime labels distinct, and the same integrated real modes. No post-opening enlargement of a signed prime sum is used.

At \(r\) the input factor is zero if either bottom entry of the relevant matrix vanishes locally: its first orbit is fixed. Otherwise it is the one class \(cs+zag=0\bmod r\) minus \(1/(r-1)\). We may therefore restrict to \(c,z,c',z'\) all nonzero as integers before expanding. A single hit at \(r\) costs \(O(1)\) values of \(s\); a harmonic costs \(O(D^{-1})\) pointwise. At \(p'\) the output is identically zero when \(p'\mid\Delta\) or when \(M\infty\) is fixed. Otherwise it is one class
\[
 w\Delta+ct=0\bmod p'
\]
minus \(1/(p'-1)\); the primed version is independent. Retain the holes before expanding, so a zero hole is never assigned a false hit or divisor. The middle centered factor at \(r'\) is its exact projective hit minus \(1/(r'+1)\). At fixed actual \(s,t\) its hit imposes at most one \(\Delta\bmod r'\): write \(M[s:ag]=[U:V]\); \(t\) is a unit, so if \(U=0\) the hit is impossible, and otherwise it is precisely \(\Delta=-tV/U\). This applies even if \(\Delta=0\bmod r'\). Its harmonic costs \(O(D^{-1})\) independent of \(\Delta\). Thus one complete \(r'\) arm costs \(O(\tau)\) in absolute \(\Delta\)-sum, and after intersecting an actual \(p'\)-hit it costs \(O(1)\): either a literal CRT class at \(r'p'\), with \(J\ll D^2\), or one class at \(p'\) weighted by \(1/(r'+1)\). Inserting instead the \(p'\) harmonic multiplies the \(O(\tau)\) bound by \(O(D^{-1})\). All these estimates are at fixed \(s,t\); we do not count a second density in either.

## 2. Two independent true prime recoveries, including all harmonic companions

For two real \(r\)-hits, eliminating the common \(s\) gives the necessary congruence
\[
 r \mid V_b,\qquad V_b=g'c z'-g c'z .
\]
If \(V_b\ne0\) as an integer, fix \(M,M',g,g'\) and recover \(r\) by divisors of this nonzero integer of polynomial height. After recovery, there are \(O(1)\) eligible \(s\). If either \(r\) arm is harmonic, do not recover \(r\): the sum over \(s\) costs \(O(D^{-1})\) (one hit against one harmonic, or \(O(D)\) terms of two harmonics), and the \(O(D)\) prime-label sum offsets this exactly. These alternatives give absolute aggregate \(O_*(1)\) for the \(r,s\)-labels, uniformly before the remaining estimates at fixed \(s\).

For two real \(p'\)-hits, the common \(t\) yields
\[
 p'\mid E_b,\qquad E_b=cw'\Delta'-c'w\Delta.
\]
If \(E_b\ne0\) as an integer, first fix the matrices, both \(g\)'s and \(r,s\) in their just-counted slots. At fixed \(r'\) and \(t\), choose \(\Delta,\Delta'\) by the two \(r'\) arms, each of charge \(O(\tau)\) with either its hit or its harmonic. Only then recover \(p'\) by divisors of \(E_b\). We may ignore the residual \(p'\) hit conditions in this upper count but never broaden the original unit-gated sum before opening. If either \(p'\) arm is harmonic, keep \(p'\) and intersect the individual hit/harmonic with each \(r'\) arm as in §1. After the \(p'\) sum, the charge is at most \(O(\tau)\) with one hit and one harmonic, and \(O(\tau^2/D)\) with two harmonics. Both are \(O(\tau^2)\). This estimates the original signed finite expansion termwise in absolute value, not an unsigned replacement before positivity.

Consequently outside \(V_b=0\), and outside \(E_b=0\) **in the two actual \(p'\)-hit terms**, these local sums cost \(O_*(D^2\tau^2)\) per ordered matrix pair and fixed \(g,g'\), including \(r,r',p',s,t\): \(r,s\) cost divisor-level, \(r'\) and \(t\) each cost \(D\), and the other marks are in the \(\tau^2\) bound. The order in the mixed \(r\) branch can be read with its \(O(D^{-1})\) absolute \(r\)-factor even when the \(p'\) sieve removes some \(s\); no cancellation or extra density was assumed on \(s\).

## 3. Exact zero carriers, no low relative height needed

**Bottom carrier \(V_b=0\).** Let \(h=(|c|,|z|)\), a genuine nonzero divisor of \(A\). For fixed \(h\), the number of first matrices is \(O_*(A/h)\). If \(h\le \tau\), there are \(O(NDB)\) primitive top rows and at most \(O(1+\tau/h)\) actual second rows: \(h\mid c,z\) puts the integer second-row grid in at most one class modulo \(h\), by Bézout for the top row. If \(h>\tau\), count reduced bottom rows first. Both coordinates are nonzero, so when nonempty their count is \(O((N\tau/h)(DB\tau/h))\), with no added endpoint for either axis. At fixed lower row, compatible top rows progress by its reduced vector and cost \(O(1+h/\tau)\): the actual rescaled norm
\[
 \|(c,z)\|_*=\max(|c|/N,|z|/(DB))\asymp \tau
\]
follows from the compact bounds and \(|w z-\nu c|=A\). These two counts give \(A/h\) in their respective ranges. They do not require either raw coordinate independently comparable to its upper cap.

With \(M,g,g'\) fixed, \(V_b=0\) makes the other bottom row proportional to \((g'c,g z)\). Write \(C=c/h,Z=z/h\) and \(K=(|g'C|,|gZ|)\). Then \(K\mid gg'\) by \((C,Z)=1\); the two genuine \(g\)'s have the same positive dyad. The reduced line vector has rescaled norm \(\asymp G\tau/(hK)\), using the joint norm above. Since the primed bottom norm is also \(\asymp\tau\), its gcd \(h'\mid A\) satisfies \(h'\asymp hK/G\ll hG\). At each \(h'\) and sign there are \(O(1+h'/\tau)\) primed top rows. Summing over \(h,h'\mid A\), the ordered zero-carrier pair count is
\[
 O_*\big(A(1+G/\tau)\big)
\]
per fixed \(g,g'\). On this mask do not recover \(r\). Use one original \(r\)-factor in \(s\) and the other bounded, §1 on both \(\Delta\)'s (at most \(O(1)\) each, for both choices of each center), and \(t\) length \(D\). The genuine three prime sums cost \(D^3\). The squared aggregate is \(O_*(A(1+G/\tau)G^2D^4)\).

**Output carrier \(E_b=0\) with two true \(p'\)-hits.** Work on the complement of \(V_b=0\). The actual \(\Delta,\Delta'\) are nonzero due to the retained output holes. Write \(d=(|c|,w)\mid A,\ C=c/d,\ W=w/d>0\), and similarly \(d'\mid A\). Then
\[
 \frac{c'w}{cw'}=\frac{\Delta'}{\Delta}=\frac{\alpha}{\beta},
 \quad 0<|\alpha|,\beta\ll J,\quad \beta>0,\quad (\alpha,\beta)=1.
\]
The reduced primed column lies in the direction \((\beta W,\alpha C)\). Its positive first coordinate fixes that orientation exactly. Let \(\alpha_0=(|\alpha|,W),\ \beta_0=(\beta,|C|)\). The common content of \((\beta W,\alpha C)\) is exactly \(\alpha_0\beta_0\), since both constituent pairs are primitive. In particular
\[
 \frac{w'}{w}=\frac{d'(\beta/\beta_0)}{d\alpha_0}\asymp 1 .
\]
For fixed \(d',\alpha_0\mid W,\beta_0\mid C\), there are \(O(d\alpha_0/d')\) positive \(\beta/\beta_0\) and \(O(J/\alpha_0)\) nonzero signed \(\alpha/\alpha_0\) whenever the line is nonempty. Each upper bound absorbs the endpoint, by the nonzero integer condition. Thus at most \(O(Jd/d')\) ratio choices remain. The column is fixed for each one, and the determinant progression for \(\nu'\) modulo \(w'/d'\) gives \(O(1+d'\kappa)\) choices; \(\kappa\gg1\) here. Therefore there are \(O_*(Jd\kappa)\) second matrices for fixed \(M\), regardless of any \(b,j\) size and without summing any \(\Delta\)-multiplicity. At fixed \(d\), the genuine \(w\)-multiples, \(\nu\)-cap and \(O(\tau)\) lower grid give \(O_*(A/d)\) first matrices. The total pair count is \(O_*(A J\kappa)\). Now apply the \(r,s\) recovery/harmonic from §2 on \(V_b\ne0\). This time keep \(p'\) and apply §1's \(O(1)\) absolute paired CRT cost for each \(\Delta\), rather than recovering \(p'\). With \(D^2\) true \(r',p'\) labels and \(t\) length \(D\), the aggregate is \(O_*(A J\kappa G^2 D^3)\). Neither of these zero cases had to fake a nonzero divisor or have small relative height.

## 4. Joined actual relative and middle-prime top-residue restrictions

Use [the exact signed top determinant]
\[
 T=w\nu'-\nu w',\qquad b=A/(A,T),\qquad j=T/(A/b).
\]
For \(b>1\), \(j\) is nonzero signed, \((j,b)=1\), \(|j|\ll b/\tau\). At fixed \(b,j\) and first matrix, the actual top grid of \(M'\) has \(O(1)\) choices and the lower grid \(O(\tau)\). Thus for \(b\le B_*\) the general matrix-pair bound is \(O_*(A\max(B_*,\tau))\), including the coincident primitive top row when \(b=1\); for \(b>1,\ |j|\le J_*\) it is \(O_*(A\tau J_*)\), with the \(b\mid A\) sum at divisor level. These counts fix the matrices **before** either \(r\) or \(p'\) is recovered.

For the stronger genuine slice impose just the literal top congruence
\[
 r'\mid W_b,\qquad W_b=g'w\nu'-g w'\nu .
\]
When \(\Delta,\Delta'\) are units, the two middle-slot projective graphs have matrices \(D_{-\Delta}^{-1}MD_{ag}\) and \(D_{-\Delta'}^{-1}M'D_{ag'}\), \(D_x=\operatorname{diag}(1,x)\). Their equality in PGL2 forces that top congruence by comparing the two top rows using \(w,w'\) unit at \(r'\), but it is a strictly broader type of mask and we require no graph equality or \(\Delta\)-unit at \(r'\). If \(W_b\ne0\), recover \(r'\) from already fixed matrices and \(g,g'\), independently of the \(r\)- and \(p'\)-recoveries. The same §2 bound is now \(O_*(D\tau^2)\). No recovery is used if \(W_b=0\): the primed primitive **positive** top row is then uniquely the reduction of \((g'w,g\nu)\). The \(O_*(A\tau)\) pairs at fixed \(g,g'\) can be treated with only one original \(r\)-factor and both \(r',p'\) CRT charges, giving raw \(O_*(A\tau G^2D^4)\) irrespective of \(b,j\). This bound needs no graph equality.

## 5. Return to the original norm and strict statement

The combined outside factor is \(D^{3/2}\) by Cauchy over the three true prime labels inside their squared aggregate, times \(D^{-1/2}\) from the original diagonal amplifier; with \(H^2\) and target \(N^2D^4/P\), multiply the raw square root by \(P H^2/(N^2D^3)\). Use \(PG\ll_*N/B,\ A\asymp_*NBJ,\ HJ\asymp_*D^2\). The correlated exact 32-corner maxima, with \(\tau=J/D,\kappa=DB/N\), are:

| Absolute opened component | Normalized comparison | Maximum exponent |
|---|---:|---:|
| \(V_b=0\) | \(D^3(\sqrt A J)^{-1}\sqrt{1+G/\tau}\) | \(-.126150\) |
| \(V_b\ne0\), two \(p'\)-hits, \(E_b=0\) | \(D^{5/2}(\sqrt A J)^{-1}\sqrt{J\kappa}\) | \(-.037380\) |
| Remaining general \(b\le A^{.596}\) | \(D A^{-1/2} \sqrt{A^{.596}}\) | \(-.001940\) |
| Remaining general \(|j|\le A^{.568}\) on \(b>A^{.596}\) | \(D A^{-1/2}\sqrt{\tau A^{.568}}\) | \(-.002090\) |
| Exact top witness \(W_b=0\) | \(D^3(\sqrt A J)^{-1}\sqrt{\tau}\) | \(-.113580\) |
| \(r'\mid W_b\ne0,\ b\le A^{.796}\) | \(\sqrt{D/A}\sqrt{A^{.796}}\) | \(-.001970\) |
| \(r'\mid W_b\ne0,\ |j|\le A^{.768}\) on \(b>A^{.796}\) | \(\sqrt{D/A}\sqrt{\tau A^{.768}}\) | \(-.002120\) |

For a single application, take the first two rows as disjoint marked terms of the same finite expansion, then its general relative cuts, then the top-congruence rows only in the remaining complement. No squared piece is claimed nonnegative: sum their absolute estimates, leaving the signed remainder on its old local weights, before taking the square-root upper bound on the positive total. In particular the higher \(b,j\) complementary top-residue class and the extreme high \(b,j\) even on the top-congruence slice remain unestimated. The termwise use of divisor-level bounds for the three different genuine primes never assumes that finding one prime gives a density for another.

[the initial comparison]: first-box-single-p-frobenius-small-relative-denominator.md
[the exact signed top determinant]: first-box-single-p-frobenius-top-determinant.md

[Exact finite and corner checker]: check-first-box-single-p-frobenius-three-prime-recovery.py
