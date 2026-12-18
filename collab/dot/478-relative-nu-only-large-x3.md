# #478 clean unraised holomorphic ν-only return: large regenerated argument

Take exactly the clean same-sign full-level holomorphic ν-only return of [the small-coordinate/gcd proof](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97), with its original \(\kappa\) transform, same smooth \(B,N_1\) input, true \(k,h\), four original primes, original unit/old restorations and actual \(W\) range. In particular \(d_1=e=w=1\), \(0\le-\log_A B\le .003500\), \(A^{-.000500} V\le N_1\le A^{.000225}V\) and \(W/(S^6/N_1)\in[A^{-.000250},A^{.000250}]\). Here only the **regenerated full Petersson** geometry at modulus \(c=NL\) with
\[
 X_3=\frac{\sqrt{AMW}}{NL}\ge A^{.003000}
\]
is considered. This sector is strict in the original physical normalization, with worst exponent \(-.0004125\) before freely small powers. This is not a cutoff on the old mixed cusp, a projected new spectrum, or the original \(B\). The moderate and small regenerated \(\kappa=2\) components and the fourth projective degree remain open.

## 1. Actual joint two-variable arch and exact stationary shell

As in the one-sided proof use \(D=M v,\ n'=W u\) with \(u,v>0\) on fixed compact real annuli; in this section \(u,v\) are real integration variables, not the later integer h lift. The smooth joint amplitude \(\psi(u,v)\) at each fixed tuple, k and transformed even \(\kappa\) is the original \(\dot\phi(\kappa)\) input after the literal right Voronoi, with all allowed smooth modes still attached. Its normalized \(j\)-th derivatives have the \(O_*(A^{.000500j})\) envelope of the small-coordinate proof (the right Voronoi Bessel argument at this \(W\) is \(O_*(A^{.000125})\)). This bound is for the amplitude **before** multiplying by the returned \(J_{\kappa-1}\); no derivative of that large argument is included in it. The original first spectral argument \(X_1\) and not \(X_3\) allows the same \(\kappa\le A^{.000225}\) cutoff and common \(A^{.001000}\) harmonic/arch allowance of that proof. Its same-cusp diagonal \(n'=AD\) is absent on exactly the stated \(W\) dyad.

Use the forward Fourier convention \(\widehat f(\xi)=\int f(x)e(-\xi x)\,dx\). With the positive congruence labels \(m_0,n_0\) of the full \(n',D\) Poissons, the Fourier arguments are
\[
 \alpha=-m_0 W/c,\qquad \beta=-n_0 M/c.
\]
Both signs are kept below; this simultaneous sign convention leaves the product \(\alpha\beta\) unchanged.
The dimensionless integral is
\[
 I=\iint \psi(u,v)J_{\kappa-1}(4\pi X_3\sqrt{uv})\,e(-\alpha u-\beta v)\,du\,dv .
\]
Use the [integer-order integral](https://dlmf.nist.gov/10.9.E2) or its exactly equivalent full-period version with phase \(2X_3\sqrt{uv}\sin\theta\) in \(e(x)=e^{2\pi ix}\), amplitude \(\exp(-i(\kappa-1)\theta)\) and normalized \(d\theta/(2\pi)\). Set \(u=\rho t,\ v=\rho/t\), so the Jacobian is \(2\rho/t\) and the phase becomes
\[
 \rho\big(-\alpha t-\beta/t+2X_3\sin\theta\big).
\]
When either \(\lvert\alpha\rvert\) or \(\lvert\beta\rvert\) is larger than a fixed multiple of \(X_3\), direct differentiation in the corresponding original real \(u\) or \(v\) gives arbitrary Fourier tails. In the bounded multiple regions, outside fixed angular neighborhoods of \(\theta=\pm\pi/2\) the angular derivative is \(\gg X_3\), with amplitude derivative bounded by \(A^{.000225}\). Near those two points, if the signs are unlike or a frequency is too small compared to \(X_3\), one original real derivative is \(\gg X_3\). After fixed enlargements of the compact \(t\) range, remaining t pieces without a candidate saddle are nonstationary in t. These arguments are uniform on compact positive \(u,v,\rho,t\), also for saddle points outside the actual smooth support. They give arbitrary fixed power tails (including summable tails in larger \(\alpha,\beta\)) since \(X_3\ge A^{.003000}\) is larger by a fixed power than every normalized derivative rate.

The only possible local saddles have
\[
 |\alpha|,|\beta|\asymp_* X_3,\quad s=\operatorname{sgn}\alpha=\operatorname{sgn}\beta,\quad
 t_*=\sqrt{\beta/\alpha},\quad \theta_*=\varsigma\pi/2,\quad\varsigma\in\{+1,-1\}.
\]
The two separate second derivatives in \(t,\theta\) are both \(\asymp X_3\) in magnitude. The transverse saddle phase is \(\rho\Phi_*\) with \(\Phi_*=2(\varsigma X_3-s\sqrt{\alpha\beta})\). Both angular saddles are included here; the opposite angular sign is removed only by the radial step below. In an enlarged fixed compact patch around both saddles, use the exact quadratic change in each separate variable: take the signed square root of the absolute phase difference divided by \(X_3\). It has uniformly bounded derivatives and Jacobian there by the respective nonzero normalized second derivatives. Thus the local two-variable integral is exactly a Fourier-Gaussian integral with phase \(\rho\Phi_*+\rho X_3 Q_\pm(z)\), where \(Q_\pm(z)=\pm z_1^2\pm z_2^2\), and compact amplitude \(b_\rho(z)\). The original \(2\rho/t\), the angular weight, smooth local cutoffs and the actual joint amplitude all occur in \(b_\rho\); it has all fixed mixed derivatives \(O_*(R^j)\), \(R=A^{.000500}\). The term \(\kappa-1\) is a bounded-rate angle derivative in this statement, not a missing harmonic factor.

With the stated Fourier convention the exact Gaussian identity for the two transverse variables (first Abel-regularize if desired) expresses this as
\[
 e(\rho\Phi_*)\,\frac{\zeta}{X_3\rho}
       \int_{\mathbb R^2} \widehat b_\rho(\xi)\,
          e\!\left(-\frac{Q_\pm(\xi)}{4X_3\rho}\right)d\xi ,
 \qquad |\zeta|=1/2.
\]
This also handles a candidate saddle just outside the support, by the very same compact extension. To bound its symbol and all fixed \(\rho\) derivatives, use
\[
 \int |\xi|^{2a}\left|\widehat{\partial_\rho^j b_\rho}(\xi)\right|d\xi
       \ll_{a,j,*}R^{2a+1+j}.
\]
Indeed Cauchy with \((1+|\xi|^2/R^2)^{-1}\) has \(L^2\) norm \(O(R)\) in two dimensions. Plancherel on the other factor uses only the derivatives through \(2a+2\) with the corresponding \(R^{-2}\) scale on the two highest orders. Differentiation of the Gaussian multiplies a moment by \(X_3^{-a}\); \(R^2/X_3\ll1\). Consequently the symbol after the saddle phase costs \(O_*(X_3^{-1} R^{j+1})\) at normalized derivative order \(j\); the whole local integral costs \(O_*(X_3^{-1} A^{.000500})\). The inverse square root in each of the angle and ratio directions is counted once, with no pointwise nonstationary replacement of this saddle.

Integrate in the compact radial variable \(\rho\). If \(\varsigma\ne s\), then \(|\Phi_*|\ge 2X_3\) and the whole transverse saddle is radially negligible. At \(\varsigma=s\), repeated integration by parts yields arbitrary tails beyond \(|\sqrt{\alpha\beta}-X_3|\ll_* A^{.000700}\), with a .000200 gap over the actual derivative rate. The two complete Poisson sums keep their full real amplitudes \(W,M\) from the preceding proof. Thus the surviving shells, for either physical sign, are
\[
 |m_0|\asymp_* X_*=\sqrt{AM/W},\qquad
 |n_0|\asymp_* Y_*=\sqrt{AW/M},\qquad
 |m_0 n_0-A|\ll_* A^{.000700} A/X_3 .
\]
For the last assertion the exact identity is \(\alpha\beta/X_3^2=m_0n_0/A\). There is no extra square-root or missing \(2\pi\) in this product. All discrete labels before the tails have polynomial caps; the arbitrarily long Fourier tails are summable with the same integrations. The argument is an estimate on the actual smooth profile, not truncation of the original spectral test.

## 2. Converting the two real shells to the true mixed lattice count

On a dyad \(L\asymp C\), \(C_{\rm nat}=\sqrt{AMW}/S^4\) and \(X_3\asymp C_{\rm nat}/C\). Put \(x=m_0+\epsilon kL,\ y=m_0\) and use the corrected two-root CRT, with the literal \(P'\overline{P'}_{R'}\) idempotent in the n' Poisson lift. The true k shift is smaller than the first aperture: \(G C/X_*\ll_* A^{.000775}/X_3\), by the actual \(W,Q,T\) scales. Thus at fixed \(k,L\) the x count is \(O_*(X_*)\), not \(O_*(X_* X_3)\). Once x is fixed, \(m_0=x-\epsilon kL\) is a fixed nonzero integer; the product shell restricts \(n_0\) to an interval of length \(O_*(Y_* A^{.000700}/X_3)\), centered at \(A/m_0\) with the appropriate sign. It is in the true unique AP \(n_0\equiv A\bar x\pmod L\); this matters even at an integer endpoint. The AP has
\[
 O_*\!\left(1+\frac{Y_* A^{.000700}}{X_3 L}\right)
   = O_*(S A^{.000725})
\]
choices since \(Y_*/(X_3 L)=N/M\asymp_* S\) up to the .000025 physical M ledger. No sign of either shell is dropped.

Keep the true signed integer h-lift \(u_h=Tz\bmod Q\) with periodized coefficient, using \(\sum_{u_h}|\mathrm{weight}|\ll_*S^2 A^{.000100}\) exactly as in the earlier CRT proof and with the same \(h=0\)-free smooth test. At fixed \(k,x,L,n_0,u_h\), recover all four primes as divisors of \(E,F,E-u_h x,F-u_h y\), all genuine nonzero integers on the true gates. Explicitly \(E=0\) would force \(x n_0=A\) and \(t_2\mid-\epsilon k n_0\), contradicting that \(t_2\) is prime to \(Ak\); the opposite case uses \(t_1\). A zero \(E-u_h x\) would force \(x(n_0-u_hL)=A\), so the other carrier would be \(-\epsilon k(n_0-u_hL)\), forbidden at \(p\); the opposite case uses \(r\). Thus this recovery takes only divisor cost, including \(u_h=0\), with no assumption about repeated true primes in \(L\) or a pair of generic gcds. The raw count at fixed k on this dyad is
\[
 O_*(X_* C S^3 A^{.000825})
\]
before the real double integral amplitude. This expression includes the two genuine shell lengths: all x candidates use the first full aperture, and the second interval gains its justified radial width before the integer AP endpoint. With the regenerated \(1/(NC)\) there is a cancellation of the C count, not a second gain from it.

## 3. Exact scalar and ray margin

The preceding holomorphic conversion is \(S/(J_B S^4 G)\) before the new \(\nu\) Voronoi factor \(N_1/(R'\sqrt{P'})\). Retain \(W M\) from the two complete residues, \(1/(NC)\) from Petersson and \(1/Q\) from the original D comb. Sum the actual \(O_*(G)\) k count once. The factor multiplying the raw fixed-k envelope is \(O_*(N_1 W M/(J_B C S^{12}))\), before the displayed stationary amplitude. Consequently the exact ratio is at most
\[
 O_*\!\left(\frac{M}{S^3}\frac{X_*}{J_B}\frac{W N_1}{S^6}
       \,X_3^{-1}A^{.000825+.000500+.001000}\right)
 =
 O_*\!\left(B\frac{M}{S^3}\sqrt{\frac{N_1}{V}\frac{W N_1}{S^6}}\,
       X_3^{-1}A^{.002325}\right).
\]
The last equality in scales uses \(J_B=\sqrt{AMV}/(S^3B)\) and \(X_*=\sqrt{AM/W}\); it retains actual W in the two places it occurs, not a rounded natural-dual amplitude. The independent true maxima \(M/S^3\ll_*A^{.000025}\), \(N_1/V\le A^{.000225}\), \(W N_1/S^6\le A^{.000250}\) cost .0002625 in total. Thus at \(X_3\ge A^{.003000}\) the worst strict exponent is \(-.003000+.002325+.0002625=-.0004125\). Choose aggregate freely small dyadic and tail slack below .000100. All signs, old/axis restorations of the parent, and the stage where the modulus selection is legal were kept; no conclusion is made on a masked projected spectrum or on a general low-argument test.

[Exact product, AP and scalar budget checker](check_478_relative_nu_only_large_x3.js).