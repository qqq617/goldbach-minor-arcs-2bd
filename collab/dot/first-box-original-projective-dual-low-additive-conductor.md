# A strictly small additive-conductor packet in the exact unfolded dual

**Scope.** Apply this only to the coprime cross term of [the exact whole-ray antisymmetric dual]. On the original \(I\)-56 closed frame, its literal additive conductors \(l\le A^{.563000}\) are strictly paid on the actual determinant band
\[
 |z|\ge A^{-.012000},\qquad z=\Delta/(XY),\quad
 \Delta=\kappa q'-\kappa'q,\quad X=qq'/(CV),\quad Y=C .
\]
Here \(l\) is the additive Ramanujan conductor in the exact complementary-divisor identity, not a primitive projective conductor, the original Möbius label, or a selector in the signed high \(h\)- or \(n\)-table. Small \(z\), large \(l\), the original overlap/ray corrections and the genuine signed unit-\(v\) covariance remain separate. The result gives a strict component of the ambient projective comparison, not its closure.

## 1. Exact coefficient and full Gaussian envelope

Keep the same \(C V\) scalar from the exact dual. On \(\Delta\ne0\) one can write each paired antisymmetric real weight as
\(f(x)g(y)-g(x)f(y)\), with even Gaussian factors, and switch the second divisor. Insert the exact \(1_{m\mid\Delta}=m^{-1}\sum_{l\mid m} c_l(\Delta)\). Its additive-conductor coefficient for the given paired \(f,g\) is
\[
 K_l^{f,g}(z)=\frac1l
   \left[\frac lX\sum_{k\ge1}\Phi_z(lk/X)
         -\frac lY\sum_{k\ge1}\Phi_z(lk/Y)\right],
 \qquad
 \Phi_z(t)=\frac{f(t)g(z/t)}{t}.                              \tag{1}
\]
The integral \(\int_0^\infty\Phi_z(t)dt\) is the **same** in the two terms; it cancels at the same determinant and for the same pair of Gaussian factors. No Euler-projective tail is present in this additive expansion. This calculation does not switch at \(\Delta=0\), which is absent on genuine coprime primitive pairs.

For scale \(a=2^j\) in the actual radial pair, the partially transformed Gaussian is an antisymmetric sum of two separable pairs, each with coefficient \(2\pi a^{-11}\) including the \(2^{-12j}\) original weight. In each pair either \(b=a\) or \(b=a^{-1}\) and
\(\Phi_z(t)=b^{-1}\varphi_z(t/b)\), with one of
\[
 \varphi_{1,z}(u)=u\,e^{-\pi(u^2+(z/u)^2)},\qquad
 \varphi_{2,z}(u)=|z|^2u^{-3}e^{-\pi(u^2+(z/u)^2)},\qquad u>0 .
\]
Extend by zero to \(u\le0\); this is smooth for \(z\ne0\). Put \(z_*=\min(1,|z|)\). Both satisfy
\[
 \|\varphi_{i,z}^{(N)}\|_1\ll_N z_*^{-N},\qquad
 \sup_{s>0}s\sum_{k\ge1}|\varphi_{i,z}(ks)|\ll1.             \tag{2}
\]
For the first derivative bound, factor \(u e^{-\pi u^2}\) and the smooth \(e^{-\pi/(u/|z|)^2}\) with bounded derivatives. For the second, scale \(u=|z|w\) in the factor \(|z|^2u^{-3}e^{-\pi(z/u)^2}\); all derivatives of \(w^{-3}e^{-\pi/w^2}\) are integrable, and the remaining Gaussian has bounded derivatives. The first Riemann sum is dominated by \(u e^{-\pi u^2}\); the second after the same scaling is dominated by \(\min(w^2,w^{-3})\).

Poisson in (1) and (2), together with exact cancellation of the zero integrals, bound the bracket for a given scale \(a\) by
\[
 O_N\!\left(\min\left\{1,\left(\frac{a l}{\min(X,Y)z_*}\right)^N\right\}\right).
\]
Indeed the two normalized steps are \(l/(Xb)\) and \(l/(Yb)\), both at most \(a l/\min(X,Y)\), and the nonzero Fourier samples are controlled by (2). Sum \(a^{-11}\) times this bound over powers of two, with \(N>11\), to obtain for the **whole exact Gaussian mixture**
\[
 |K_l(z)|\ll \frac1l
 \min\left\{1,\left(\frac{l}{\min(X,Y)z_*}\right)^{11}\right\}.       \tag{3}
\]
This handles all original real-scale tails; no new truncation of the radial weight is used. An equivalent definition obtains \(K_l\) by expanding the divisor equality in the paired real tests before summing scales. The absolute estimates just given justify that order.

## 2. Actual size ledger

Set \(I=S_i,\ K=HI,\ Q=I^2,\ C=NS_o,\ V\asymp Q/K\), and \(E=I^2H^2\) for the actual full count of \((q,\kappa)\) labels. At fixed q there are \(O_*(H^2)\) true digit pairs and bounded multiplicity; use their actual common coefficients, including any hard κ cut. For a moving \(p'\)-digit mask use the same exact finite inclusion–exclusion as in the [positive projection]; take the quadratic inequality between its four projected IE terms before opening the pair, so each resulting comparison has the same term in both copies. On an auxiliary term freeze the actual \(p'\) and retain \((q,p')=1\) as a fixed coefficient test. After the true additive permutation and a fixed common reciprocity Fourier mode (whose coefficients depend only on \(\kappa V/q\) and that mode), the packet is common over the enlarged \(c\)-lift. For each freeze both copies have \(E_{p'}\ll_*E/J_o\), hence \(\sum_{p'}E_{p'}^2\ll_*E^2/J_o\). This only improves the \(E^2\) bound and gives no positivity to a separate signed IE term. No old signed \(p'\)- or low-κ deletion is moved through the dual.

For \(L_0=A^{.563000}\) and \(|z|\ge A^{-.012000}\), (3) with the exact Ramanujan divisor expansion gives
\[
 \left|\sum_{l\le L_0} c_l(\Delta)K_l(z)\right|
 \ll_* \left(\frac{L_0 A^{.012000}}{\min(X,Y)}\right)^{11}.
\]
Indeed \(\sum_{l\le L_0}|c_l(\Delta)|/l\le\sum_{e\mid|\Delta|}\sum_{k\le L_0/e}1/k\ll \tau(|\Delta|)(1+\log L_0)\), with the true nonzero determinant. Multiply by the exact \(CV\) dual scalar and the \(O_*(E^2)\) actual coefficient pairs. In the ambient positive norm, divide by the true lift multiplicity \(\asymp V\) and by \(c\asymp C\) for the coefficient Parseval normalization. The factor \(\sqrt C\,P\sqrt{DG}\) of the positive projection is at most \(C\sqrt N\) (here \(D=C/P,\ G\ll N/P\)); no additional factor of the ray modulus is present. Thus this component's absolute contribution at the sufficient-bound scale, relative to \({\cal B}=N^2I^2S_o\), is bounded by
\[
 \frac{C\sqrt N\,E}{{\cal B}}\,
 \left(\frac{L_0A^{.012000}}{\min(X,Y)}\right)^{11/2}.
\]
On the original exact closed corners, \(\log_A X\ge.641560\), \(\log_A Y\ge.619670\), and \(X>Y\) throughout; the displayed exponent is at most \(-.011320\). This is \(O(A^{-.010}{\cal B})\) with sufficiently small fixed soft losses. The restricted packet is paid in the exact dual sum even if its sign is unfavorable; no comparison or smallness of the remaining conductor tail is asserted.

[the exact whole-ray antisymmetric dual]: first-box-original-projective-dual-antisymmetric-conductors.md
[positive projection]: first-box-original-native-smooth-high-positive-n-projection.md
[Finite and corner checker](check-first-box-original-projective-dual-low-additive-conductor.py).
