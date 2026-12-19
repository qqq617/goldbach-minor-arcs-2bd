# #478 original-D-unit rotated chart: uncut signed radial Fourier support

This is an **exact identity on the full radial counterpart of a finite sign-paired family of actual affine labels**, not an estimate after the ordinary C cutoff, not an estimate on the remaining negative Fourier half, and not an interchange of limits over all outer arithmetic labels. It applies directly to the [actual primitive full-D-unit rotated chart](478-relative-rotated-full-D-unit-neutral-factors.md) with its original signed h/k, genuine two-Voronoi test, literal neutral defect factors, and harmonic order. It requires no artificial extension to nonunit u or general character assumptions.

## 1. One genuine signed lattice, with its full finite coefficient

Fix actual \((D,\xi)\) with \(\xi\ne0\), use \(D=D_0\) in the parent, and put \(g=(D,\xi)>0\). Empty if \(g\nmid A\). For one sign representative of \((D,\xi)\leftrightarrow(-D,-\xi)\), choose an integer pair \(n_0,C_0\) with \(n_0\xi-DC_0=A\), and put
\[
 n=n_0+(D/g)j,\qquad C=C_0+(\xi/g)j,\qquad
 n_1=n+\epsilon kC,\quad D_1=D+\epsilon k\xi .
\]
Here C is temporarily signed for the **combined** wave. Its positive C rows are the original \(D,\xi\) arm. For \(C<0\) take the original positive-C labels \((-n,-C,-D,-\xi)\), with the same \(k,\epsilon,u\), same prime tuple, same original integer h weight and normalizations. The determinant is still A, \(D_1\) and \(n_1\) negate, and both moving carriers and both neutral carriers negate. All original unit tests are invariant. In particular these are exactly both lattice families in the two signs, not an attempted reflection at the same positive C.

Write \(P(j)\) for the full finite coefficient on this common lattice. It includes the original \(Q^{-1}\sum_{u\bmod Q}^* K_Q(u)\), both actual r,p flags in its summand, the exact two neutral factors \(1_{t_i\mid n_i}-1/t_i+t_i^{-1}1_{t_i\mid D_i}\), and \(1_{(n,C)=1}\). Use \(n,D\) at \(t_2\) and \(n_1,D_1\) at \(t_1\). Every coefficient is periodic in j with a common period
\[
                       \Lambda=N\,\operatorname{rad}(A).
\]
In fact the actual prime flags have their original exponent-one periods in j, and \((n,C)\mid A\) follows from the determinant even with n or C zero. Thus \(1_{(n,C)=1}=\sum_{d\mid A}\mu(d)1_{d\mid n}1_{d\mid C}\) is an exact periodic identity in the two linear lattice entries. This handles shared D,ξ factors and arbitrary repeated primes of C without adding gates. It also uses the literal primitive-u coefficient, not the earlier artificial full-u periodization.

The original two Fourier arguments on either sign are the signed-C expressions
\[
 \alpha=-\frac{W n}{N C}=\alpha_0+\lambda\beta,\quad
 \beta=-\frac{V_D\xi}{Q C},\quad
 \alpha_0=-\frac{WD}{N\xi},\quad
 \lambda=\frac{AW}{T V_D\xi^2}>0.
\]
At \(x=m/W>0,\ y=v/V_D>0\), the genuine final Petersson Bessel is \(J_\nu(4\pi|\beta|\sqrt{\lambda xy})\), with integer odd \(\nu=\kappa-1\); the absolute value follows from the positive actual geometric modulus. Let \(\Psi_0(x,y)\) be the actual compact smooth **joint** profile, before this last Bessel, retaining both initial Voronoi integrals. It does not depend on the output sign of \(D,\xi\). No independence of x,y, reality or positivity of \(\Psi_0\) is assumed. The geometric scalar here has \(1/|C|\); the other displayed \(W,V_D,Q,T\) factors and the common harmonic are outside the calculation.

Put \(t=1/\beta=-Q C/(V_D\xi)=t_0-sj\), where \(t_0=-Q C_0/(V_D\xi)\), \(s=Q/(gV_D)>0\). Define
\[
 F(t)=\frac1{|t|}\iint \Psi_0(x,y)e(-\alpha_0 x-(\lambda x+y)/t)
                     J_\nu(4\pi\sqrt{\lambda xy}/|t|)\,dx\,dy
 \quad(t\ne0).
\]
The true uncut j test is \(f(j)=QF(t_0-sj)/(V_D|\xi|)\), since \(1/|C|=Q/(V_D|\xi||t|)\). An unweighted \(d\beta\) extension would not be this test.

## 2. The two exact half-integrals

Use the positive-exponential Fourier sign \(\mathcal F_+F(\mu)=\int F(t)e(\mu t)\,dt\). For fixed positive x,y set \(\sigma=\lambda x+y,\ b=4\pi\sqrt{\lambda xy}\). The contribution before \(\Psi_0 e(-\alpha_0x)\) is
\[
H_\nu(\sigma,b,\mu)=
\int_0^\infty J_\nu(b\beta)
  \{e(\mu/\beta-\sigma\beta)+e(-\mu/\beta+\sigma\beta)\}\,\frac{d\beta}{\beta}.
\]
Both halves are absolutely integrable at zero and infinity because \(\nu\ge1,\ b>0\). Their exact sum is
\[
 H_\nu(\sigma,b,\mu)=
 \begin{cases}
 0,&\mu\ge0,\\
 -2\pi i^{1-\nu}J_\nu(4\pi\sqrt{|\mu|\lambda x})
                    J_\nu(4\pi\sqrt{|\mu|y}),&\mu<0 .
 \end{cases}                                                        \tag{1}
\]

For \(\mu\ge0\) rotate \(\beta\mapsto-it\) for the first exponential, \(\beta\mapsto+it\) for the second. The actual measure \(d\beta/\beta\) contributes no extra \(i\). The first becomes \((-i)^\nu\int_0^\infty I_\nu(bt)\exp[-2\pi(\sigma t+\mu/t)]dt/t\), and the second gives \(i^\nu\) times the same integral. At the small arc the \(\mu\)-factor is bounded by one; at the large arc \(2\pi\sigma\ge b\) compensates exponential Bessel growth, leaving \(O(R^{-1/2})\) even when \(y=\lambda x\), using the standard fixed-order [sector bound](https://dlmf.nist.gov/10.17). Both contour integrals converge at \(\mu=0\) too; \(\nu\) is odd, so the factors cancel.

For \(\mu=-a<0\) use [Jacobi–Anger](https://dlmf.nist.gov/10.12) in the first half:
\[
 J_\nu(b\beta)=\frac{i^{-\nu}}{2\pi}\int_0^{2\pi}e^{ib\beta\cos\theta}e^{i\nu\theta}\,d\theta .
\]
Insert Abel factors \(\exp[-2\pi\eta(\beta+1/\beta)]\) with \(\eta>0\); set \(s_\theta=\lambda x+y-2\sqrt{\lambda xy}\cos\theta\). The inner integral is
\[
 2K_0\!\bigl(4\pi\sqrt{(\eta+i s_\theta)(\eta+i a)}\bigr).
\]
This follows first for positive real exponential coefficients from [DLMF 10.32.10](https://dlmf.nist.gov/10.32.E10), then by two-variable analytic continuation in their respective right half-planes. The principal square root approaches \(+i\sqrt{a s_\theta}\), not the negative root. For \(z>0\), [DLMF 10.27.8](https://dlmf.nist.gov/10.27.E8) gives \(2K_0(iz)=-\pi Y_0(z)-\pi iJ_0(z)\). On compact positive x,y the bound \(s_\theta\gg\mathrm{dist}(\theta,2\pi\mathbb Z)^2\) controls the logarithmic K0 bound uniformly through the possible tangent; at fixed a>0 it is dominated by an integrable \(1+|\log\mathrm{dist}|\). On the original \(\beta\) side the halves are dominated by absolute J bounds, so the Abel limit is legitimate on both sides. The two half-kernels are conjugate *before* multiplying by any signed \(\Psi_0 e(-\alpha_0x)\). The angular Y0 term has real cosine coefficient and is purely imaginary after \(i^{-\nu}\); it cancels in the pair. The J0 angular coefficient equals \(J_\nu(4\pi\sqrt{a\lambda x})J_\nu(4\pi\sqrt{ay})\) by [the Bessel addition theorem](https://dlmf.nist.gov/10.23.ii) (or two circle expansions). The remaining \(-2\pi i^{1-\nu}\) proves (1). In particular it is \(-2\pi\) at weight \(\kappa=2\).

## 3. Honest Poisson and the scope of the zero

For fixed exterior data, \(F\in L^1(\mathbb R)\): it is \(O(|t|^{-1/2})\) near zero by large-argument J and \(O(|t|^{-\nu-1})\) at infinity by small-argument J. Thus Fubini gives \(\mathcal F_+F\) by (1) integrated against the exact \(\Psi_0 e(-\alpha_0x)\). The resulting transform has rapid decay on \(\mu<0\). One direct fixed-label proof uses the operator \(\mathcal L_\nu u=-(y u')'+\nu^2 u/(4y)\), which by the Bessel equation has \(J_\nu(4\pi\sqrt{|\mu|y})\) as eigenfunction with eigenvalue \(4\pi^2|\mu|\). Apply self-adjoint integration by parts any number of times against the compact smooth joint y profile. No boundary term occurs and the other J factor is bounded. The transform is bounded near zero (and vanishes there by (1)). Consequently all polynomial moments of the transform are integrable, giving the unique smooth representative of F through t=0. This also proves honest Poisson on the j lattice: both original and dual sums are absolutely convergent at fixed affine/exterior labels; the real derivatives of f are integrable by smoothness at the origin and small-argument decay at infinity.

For the exact periodic coefficient use the full \(\Lambda\)-point finite transform. At the original \(1/|C|\) normalization,
\[
 \sum_{j\in\mathbb Z}P(j)f(j)=
 \sum_{\ell\in\mathbb Z}
     \left[\frac1\Lambda\sum_{a\bmod\Lambda}P(a)e_\Lambda(\ell a)\right]
     \frac{g}{|\xi|}\,
     e\!\left(\frac{\ell C_0}{\Lambda(\xi/g)}\right)
     \mathcal F_+F\!\left(\frac{\ell gV_D}{\Lambda Q}\right).
\]
Indeed \(t=t_0-sj\) reverses orientation and gives the exact real prefactor, phase, and sign shown. In particular the full sign-paired uncut contribution has **no frequencies \(\ell\ge0\)**, irrespective of the literal finite primitive-u and neutral coefficients. For \(\xi=\pm A\) a possible \(C=0\) sampling point is not a Petersson term and must be subtracted once in this extension. Otherwise any \(C=0\) lattice point has \(|n|=|A/\xi|>1\), so the exact \(P(j)\) already vanishes by \((n,C)=1\). One may simply retain the sign-invariant \(\xi\ne0,\pm A\) scope for the stated sign selector. The separate \(\xi=0\) axis has no such change of variable.

This is an identity for the **uncut** signed radial comparison at fixed exterior data (or any finite sign-paired family of affine labels, with its own actual outer measure). The negative-frequency Bessel product has, for example, its v scale \(|\ell|gN/\Lambda\) in the same \(Q^2T\) normalization as the original D column; it need not give any gain. The discarded positive half is not a cutoff on the original m/v spectrum, and the identity gives no estimate on a genuine compact C profile. Compact radial multiplication convolves the Fourier half-line and may destroy its exact zero. It also does not justify summing every outer label over an uncut extension in arbitrary order.

[Finite signed lattices, full periods, actual affine hats, and Graf coefficients](check_478_relative_rotated_uncut_signed_radial_support.js).