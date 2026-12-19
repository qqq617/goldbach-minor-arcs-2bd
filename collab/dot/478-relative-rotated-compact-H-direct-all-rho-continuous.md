# Analytic annex: all actual outgoing radii in the direct second continuous term

This extends only the exact second continuous comparison and mixed Young lift proof of the companion [bounded-radius continuous comparison](478-relative-rotated-compact-H-direct-ordinary-continuous.md), in its clean original fixed frame, full h and \((\lambda,T)=1\), true positive natural \(m'\), no \(m'\) unit assumption. The result is uniform for *all* genuine outgoing smooth \(C\asymp C_1\) dyads with \(\rho=\sqrt{A\ell/W}/C_1\), not just bounded \(\rho\). It introduces no additional discrete or holomorphic estimate and no cut on the original source.

At fixed genuine \(m',L,k,\kappa'\), the actual outgoing same-sign second plus test is, up to the already controlled old joint real amplitude independent of x,
\[
 \phi_\rho(x)=\psi_{m',L}(x/\rho)\,J_{\kappa'-1}(x),\qquad x\asymp \rho.
\]
Indeed in the genuine full \(R'\)-Voronoi/re-Petersson [normalization §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/ae532a59b17395cf08522b3e984fb2f10e396129/collab/dot/478-relative-rotated-compact-H-one-sided-short-j.md#L35-L39) the only real outgoing C dependence is the C dyad and this full Petersson factor. The exact \(C/C_1=4\pi\sqrt{(m'/M')(|L|/\ell)}/(x/\rho)\) makes \(\psi_{m',L}\) smooth compact positive with all fixed normalized derivative bounds uniform. Keep the old compact \(C_{\rm old}\) inner integration before its older outer Bessel, as in the direct proof, giving fixed polynomial harmonic moments in \(\kappa'\). No cutoff in actual x is inserted other than the native C dyad.

Write the literal kernel of [Pascadi (3.18)](https://arxiv.org/html/2404.04239v3#S3.SS3) as
\[
 B_t(x)=\frac{\pi}{2i\sinh\pi t}(J_{2it}(x)-J_{-2it}(x)).
\]
By [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9), [10.27.4](https://dlmf.nist.gov/10.27.E4), [10.27.6](https://dlmf.nist.gov/10.27.E6), take \(K_{2it}(\lambda+ix)\) and \(K_{2it}(\lambda-ix)\) with \(\lambda>0\) and use their principal branches, then let \(\lambda\downarrow0\). This gives
\[
 B_t(x)=-2\lim_{\lambda\downarrow0}
       \int_0^\infty e^{-\lambda\cosh u}\cos(x\cosh u)\cos(2tu)\,du .
\]
Indeed \((K_{2it}(ix)+K_{2it}(-ix))/2=\pi i(J_{2it}-J_{-2it})/(4\sinh\pi t)\). The removable value at \(t=0\) follows from this same Abel formula. At real t, split both cosines into the four literal phases \(\pm x\cosh u\pm2t u\); each second derivative is of size at least x and has fixed sign. Van der Corput on finite intervals uniformly bounds primitive oscillatory integrals by \(O(x^{-1/2})\), and monotone Abel weight \(e^{-\lambda\cosh u}\) has variation and initial value at most 1. Thus
\[
   |B_t(x)|\ll x^{-1/2}\quad(x\ge c>0,\ t\in\mathbb R)
\]
uniformly as \(\lambda\downarrow0\), including t=0. This is the plus kernel, not a Kontorovich–Lebedev replacement and no real t smoothness at zero is assumed beyond this actual identity.

Put \(D=x\partial_x,\ \mathscr L=D^2+x^2\), symmetric in \(dx/x\). The Bessel equations give \(\mathscr L B_t=-4t^2 B_t,\ \mathscr L J_{\kappa'-1}=(\kappa'-1)^2 J_{\kappa'-1}\) and \([\mathscr L,D]=-2x^2\). For \(x\asymp\rho\ge1\), \(|J_\nu(x)|+x^{-1}|D J_\nu(x)|\ll (1+\nu)^C x^{-1/2}\) for the integer \(\nu=\kappa'-1\); use the integer-order Fourier-circle representation and its differentiated stationary bound when \(x\gg(\nu+1)^2\), and the trivial integral bound in the remaining \(x\le O((\nu+1)^2)\) after the indicated polynomial order allowance. Applying \(\mathscr L^M\) to \(\psi J_\nu\) always leaves \(C_M(x)J_\nu(x)+E_M(x)D J_\nu(x)\), with finitely many fixed \(D\) derivatives of these coefficient functions bounded respectively by \(\ll_{\kappa',M}\rho^M,\rho^{M-1}\). The induction follows immediately by replacing \(D^2J_\nu=(\nu^2-x^2)J_\nu\): the only higher factor \(x^2\) is multiplied by \(E_M\), and the next coefficient of \(D J_\nu\) uses \(D C_M\). Explicitly, the coefficients satisfy \(C_{M+1}=(D^2+\nu^2)C_M-2x^2 E_M+2(\nu^2-x^2)D E_M\) and \(E_{M+1}=2D C_M+(D^2+\nu^2) E_M\), with \(C_0=\psi,\ E_0=0\). Thus each \(\mathscr L\) costs \(\rho\), not \(\rho^2\), and compact support gives no boundary term. It follows that
\[
 |\widehat{\mathcal B}_{\phi_\rho}(t)|
 \ll_{\kappa',M}\rho^{-1}(1+t^2/\rho)^{-M},
 \qquad
 \int_{\mathbb R}|\widehat{\mathcal B}_{\phi_\rho}(t)|
             (1+|t|)^\varepsilon\,dt
 \ll_{\kappa',\varepsilon}\rho^{-1/2+\varepsilon}
 \qquad(\rho\ge1).
\]
The \(\kappa'\) constants are fixed polynomials for the chosen orders and summable against the actual old rapid transform, not discarded from the source.

Now use the same fixed-t Young inverse Gram, right unit and full left (including its genuine old dilation supports) in the bounded-ρ continuous manuscript. The real normalization \(|\zeta(1+2it)|^{-2}\ll_\varepsilon(1+|t|)^\varepsilon\) and the level-one divisor factors introduce only the stated harmless t weight and polynomial-height divisor factors. The exact normalized continuous bound is
\[
 \ll_* \frac{H(1+\ell/Q)}{P'\Xi}
       \begin{cases}
            \rho(1+|\log\rho|),&0<\rho\le1,\\
            \rho^{-1/2+\varepsilon},&\rho\ge1.
       \end{cases}
\]
For the first line use the already verified literal small-plus estimate in the clean original test (after its outgoing small-x J factor). Number of \(\rho\ge1\) dyads is logarithmic from positive integer C, and even their geometric decay is available; the small range is summable with the displayed factor. If one prefers first a finite polynomial C cutoff, use the already justified ordinary Weil tail in the underlying spectral-independent geometry. In either order the full second continuous contribution on the source is \(O(A^{-.399000})\) relative to the same native comparator, with the original .003700 plus .001000 reserve and no extra large-\(\rho\) loss. No holomorphic or Maaß bound follows merely from this real kernel estimate: their genuine spectral count up to \(t\asymp\sqrt\rho\) is not the fixed-t Young measure.

[Formal coefficient recurrence checker](check_478_compact_H_all_rho_commutator.js) tracks monomial degrees only, not the analytic Bessel estimates.
