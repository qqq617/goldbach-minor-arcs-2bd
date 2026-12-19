# Exact modular return of the unfolded signed Fourier divisor kernel

**Scope.** This is a structural alternative inside the genuine coprime projective-dual comparison, not an estimate of the original signed high table. Use the exact [whole antisymmetric divisor interface], with \(X=M/(CV),\,Y=C\) and the \(CV\) scalar unchanged. New conclusions are a pointwise negligible family of rational arcs for the complete generating function *without a separate global axis subtraction*, and an exact compact-height Kloosterman return for the whole function. No Kloosterman or Fourier minor-arc saving is asserted.

## 1. Change the generating function before making any arc cut

At one paired Gaussian scale \(a=2^j\), retain the actual entire antisymmetric \(W_a\) of the input, including its \(a^{-11}\) weight, and define
\[
 \Theta_{a;X,Y}(\alpha)=\tfrac12\sum_{m,n\in\mathbb Z}
         W_a(m/X,n/Y)\,e(\alpha mn).
\]
The \(m=0\) and \(n=0\) rows are **included** here. They are independent of \(\alpha\). On the actual coprime primitive table \(\Delta=\kappa q'-\kappa' q\ne0\), so the full-circle Fourier coefficient at \(\Delta\) is identical to that of the previous axis-subtracted generating function. This is a change of the whole Fourier representation, not removal of the old axis contribution on a restricted subset of the circle. No artificial \(\Delta=0\) tuple or h-unit inclusion–exclusion is needed for this change. A subsequently restricted arc integral always retains the new \(\Theta\), not a termwise comparison with the old arcs. Fixed nonzero determinant restrictions may be retained in a subsequent *pointwise* arc estimate.

Write \(L=\sqrt{XY}\), \(y=L^{-2}\), \(\eta=\sqrt{X/Y}\). For reduced \(\rho/b\) with \(b>0\) and \(\alpha=\rho/b+\beta\), put
\[
 T=\beta XY,\quad D_T=\sqrt{1+T^2},\quad
 \beta^\natural=-\frac{T XY}{b^2(1+T^2)},\quad
 \alpha^\natural=-\bar\rho/b+\beta^\natural,\quad L^\natural=bD_T/L .
\]
The exact signed two-dimensional Poisson and antisymmetry give
\[
 \Theta_{a;X,Y}(\rho/b+\beta)
 =\frac{XY}{bD_T}
        \Theta_{a;\,\eta L^\natural,\,L^\natural/\eta}(\alpha^\natural).
 \tag{1}
\]
For \(b=1\) use \(\bar\rho=0\bmod1\). To check all scalars, completing the two coordinates gives the finite factor
\[
 \sum_{m_0,n_0\bmod b}
 e_b(\rho m_0n_0+k m_0+\ell n_0)=b\,e_b(-\bar\rho k\ell).
\]
This leaves \(XY/b\) from the Poisson periods \(b^2\). In normalized Gaussian coordinates \(x/a,ay\) the complex covariance is \(C_T=\begin{psmallmatrix}1&-iT\\ -iT&1\end{psmallmatrix}\). With simultaneous signed Fourier variables \(\chi,\omega\),
\[
 \int_{\mathbb R^2}(v^2-w^2)e^{-\pi(v^2+w^2)+2\pi i(Tvw-\chi v-\omega w)}\,dv\,dw
 =
 -\frac{\chi^2-\omega^2}{D_T^3}
 \exp\!\left[-\frac{\pi(\chi^2+\omega^2+2iT\chi\omega)}{D_T^2}\right].
 \tag{2}
\]
This follows by differentiating the Gaussian transform: the diagonal terms of \(C_T^{-1}\) cancel, and the difference of the squared linear terms is \((1+T^2)(\chi^2-\omega^2)\). For the first \(a\)-orientation \((\chi,\omega)=(aXk/b,Y\ell/(ab))\), and the reflected orientation inverts \(a\). Their product is \(XYk\ell/b^2\) in both, so the real correction \(\beta^\natural\) is the same. The combined factor after \(XY/b\) is \(D_T^{-1}\) and a minus; its new coordinate widths before exchange are \(bD_T/X,\,bD_T/Y\). Finally exchange \(k,\ell\) in the whole sum: the \(\alpha^\natural k\ell\) phase is unchanged and the same \(W_a\) is antisymmetric. This cancels the minus and gives the preserved aspect ratio in (1). In particular the complete residue factor b has not been lost.

Consequently
\[
 F_{a,\eta}(z)=\sqrt{\Im z}\,
    \Theta_{a;\,\eta/\sqrt{\Im z},\,1/(\eta\sqrt{\Im z})}(\Re z)
\]
is invariant under \(\mathrm{SL}_2(\mathbb Z)\). In (1) the relevant matrix is
\(\begin{psmallmatrix}-\bar\rho&(\bar\rho\rho-1)/b\\b&-\rho\end{psmallmatrix}\) and \(\Im(\gamma z)=1/(L^\natural)^2\). Invariance follows either from these matrices and translation or by the exact \(b=1\) inversion and translation generators. The parameter \(\eta\) has not been averaged, changed, or replaced by a dyadic constant.

## 2. Pointwise truly negligible rational arcs

Where
\[
 b\sqrt{1+(\beta XY)^2}\le A^{-\sigma}\min(X,Y)/a
 \tag{3}
\]
for any fixed \(\sigma>0\), both transformed real Gaussian coordinate widths in both orientations are \(\le A^{-\sigma}\). The origin contributes zero to \(W_a\), and the entire remaining lattice sum in (1) is \(O(a^{-11}\exp(-c A^{2\sigma}))\). The prefactor \(XY/(bD_T)\) and all authentic h, q, q′ ranges are polynomial, so these arcs are arbitrarily power-small on this comparator, without any Poisson in h or a prime count. This encompasses denominator up to roughly \(A^{.573670-\sigma}\) uniformly over \(a<A^{.046000}\), and wider exact offsets than \(A^\epsilon/(XY)\) when permitted by (3). At \(a=1\) the denominator range can reach \(A^{.619670-\sigma}\) close to zero offset. The earlier large real scales can instead keep their independent whole-scale tail estimate. There is no signed claim about the complementary part of the circle. In particular ordinary Farey proximity alone does not imply (3) because the real \(D_T\) factor is essential.

## 3. A compact-height Kloosterman return retaining the true determinant

Fix a smooth nonnegative \(\chi_0(t)\), zero for \(t\le3/4\), one for \(t\ge17/20\). Write \(\Gamma_\infty\backslash{\rm PSL}_2(\mathbb Z)\) using primitive bottom rows up to simultaneous sign and put
\[
 \mathfrak p(z)=\sum_\gamma \chi_0(\Im\gamma z).
\]
The usual fundamental domain has maximum orbit height \(\ge\sqrt3/2>17/20\), so \(\mathfrak p(z)\ge1\). The sum is locally finite, periodic, and modular invariant: at \(z=x+it\) it only has \(|c|\ll t^{-1/2}\) and \(|cx+d|\ll\sqrt t\). For \(t\ge3/4\) and \(x\) modulo one these bounds allow \(O(1)\) bottom rows uniformly, and for \(t\ge4/3\) only the identity row remains. Thus on the truncated compact range \(t\in[3/4,4/3]\) all fixed derivatives of \(1/\mathfrak p\) are bounded. Define the actual periodic Fourier coefficients
\[
 T_{a,\eta,v}(t)=\int_0^1
     \frac{\chi_0(t)}{\mathfrak p(x+it)}F_{a,\eta}(x+it)e(-vx)\,dx.
\]
These vanish for \(t\le3/4\). They include the true transformed axes and can depend on the authentic \(\eta\); no formal deletion of their \(v=0\) is made. At fixed \(t\ge3/4\), each actual \(m,n\ne0\) term has Gaussian bound \(\exp(-c\,t|mn|)\) from the product of its two normalized arguments, independent of the orientation and aspect ratio (reserving half the Gaussian to absorb the polynomial). The axes are constant in x before the partition. For a one-coordinate width \(U\), \(\sum_{n\ne0}(n/U)^2e^{-\pi(n/U)^2}\ll U\) uniformly down to \(U<1\), by Gaussian decay there; after the factor \(\sqrt t\) their total and every fixed x-derivative of the compactly partitioned expression are \(O_*(a^{-11}(1+a\eta+a/\eta))\). Above \(4/3\) the partition is one, so nonzero \(v\) comes from a true \(mn=v\) and decays exponentially in \(t|v|\). Thus all fixed Fourier mode tails in v are absolutely summable with parameter loss at most polynomial, and can be cut at a sufficiently small fixed soft power with arbitrary error. Rapid v decay on the compact range follows by differentiation in x, not by a bound on individual prime tuples.

On the original line \(z=\alpha+i y\) one has \(y<3/4\), so the identity bottom row is absent. Expand the exact identity
\[
 F_{a,\eta}(z)=\sum_\gamma
 \frac{\chi_0(\Im\gamma z)}{\mathfrak p(\gamma z)}F_{a,\eta}(\gamma z)
\]
and unfold \(\alpha\bmod1\) into \(\alpha=\rho/b+\beta\) for each primitive numerator and \(\beta\in\mathbb R\), including all integer translates. With \(S_b(r,s)=\sum_{\rho\bmod b}^*e_b(r\rho+s\bar\rho)\) **unnormalized**, the exact \(\Delta\ne0\) coefficient becomes
\[
 L\sum_{1\le b\le 2L/\sqrt3}\;\sum_{v\in\mathbb Z}S_b(-\Delta,-v)
 \int_{\mathbb R}
 T_{a,\eta,v}\!\left(\frac{y}{b^2(\beta^2+y^2)}\right)
 e\!\left(-\Delta\beta-\frac{v\beta}{b^2(\beta^2+y^2)}\right)\,d\beta .
 \tag{4}
\]
The b cutoff uses \(3/4\), the full genuine support threshold. The β support is \(|\beta|\ll1/(bL)\). These are not deleted old major arcs: (4) results from a genuine partition of unity on normalized modular heights. At \(\lambda=b/L\), \(t=bL\beta\), \(z_\Delta=\Delta/(XY)\), the real argument in \(T\) is \(1/(\lambda^2+t^2)\), and the phase and complete scalar become
\[
 -\lambda^{-1}\left(z_\Delta t+\frac{vt}{\lambda^2+t^2}\right),
 \qquad L\,d\beta=dt/b.
\]
Thus (4) exhibits a true finite \(v\)-aperture, a \(1/b\) integration prefactor, and an unreduced signed determinant \(\Delta\) in the finite Kloosterman factor. A termwise Weil bound is not a closure and none is inferred. In particular the compact \(b\asymp L\), \(v\) ordinary signed comparison, and the exact \(v=0\) projection weighted by the true \(\eta\), are still mathematical tasks.

[whole antisymmetric divisor interface]: first-box-original-projective-dual-antisymmetric-conductors.md
[Finite residue and Gaussian checker](check-first-box-original-projective-dual-axis-free-modular-return.py).
