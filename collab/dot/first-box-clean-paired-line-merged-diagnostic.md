# Clean paired-line centered wave: exact reversion and one relative diagonal

**Scope.** Working diagnostic for the clean regenerated determinant line at central top dyads of [marked ledger], with its genuine four disjoint prime roles. This defines a particular *paired doubly centered* operator after separating normalized real modes. It is not a bound on an artificially enlarged M-line, a proof that all original real weights/seed projections produce this operator, a bound on the original signed no-axis, or a strict bound on the dense term. In particular no \((M,pr)\) restriction is moved through a completion in this note.

## 1. The exact paired centered operator

For the clean unshortened case \(d=d_f=e_1=b_0=b=f_0=1\), take the actual \(t=ag\asymp F\), \(\eta\asymp N\) and \(z\asymp B\), with \(K=s\eta+t z\asymp N\), \(s=\pm1\). Take the clean bottom-row unit restrictions allowing the following inverse chart: \((\eta,z)=1\), \((t,\eta p p')=1\), \((\eta,p r p'r')=1\), \((K,p p')=1\). Allow the signs with the corresponding reflected compact modes; no mean over bottom-row unit defects is implicit. Choose \(C_0\) with \(C_0z\equiv-A\bmod\eta\), put \(L_0=(A+C_0z)/\eta\), and set
\[
 C_j=C_0+\eta j,\quad L_j=L_0+zj,\quad D_j=s C_j+t L_j,\qquad J=D^2/H.
\]
At \((c,t)=1\) the clean two-Poisson recovery gives \(\eta L-Cz=A\), with shift \(j'=j-M\), and gates \(r'\mid C_j,\ p'\mid D_j,\ r\mid C_{j'},\ p\mid D_{j'}\). This identifies the exact affine pair without replacing either carrier by a residue representative inside its real cap.

Define the centered one-side test for any one finite compact smooth mode by
\[
 \mathcal G_{p,r}(\eta,z)=
 \sum_{j\in\mathbb Z} W_{p,r}\!\left(\frac{C_j}{\eta J}\right)
 \Bigl(1_{r\mid C_j}-\frac1r\Bigr)
 \Bigl(1_{p\mid D_j}-\frac1p\Bigr).
\]
Here \(W_{p,r}\) is the actual type of smooth top-row mode in the normalized determinant coordinate (compact support and fixed bounded derivatives, harmless small-power soft factors); a separated real M-kernel gives shifted \(W_{p,r}(u)e(\rho u)\), \(W_{p',r'}(u)e(-\rho u)\) for the two sides, integrated against its genuinely smooth real Fourier coefficient. Common \((\eta/N,z/B,t/F)\) modes can be carried outside, with bounded derivatives in their own real variables. For a sharp original M-unit gate or a projector whose real Fourier amplitude still depends on both \(j,j'\), no application of this separated model is asserted. In particular restricting either prime coefficient to one of four disjoint role sets is permitted, but a bounded arbitrary prime weight is not subsequently declared smooth in its prime variable or eligible for a GRH first moment.

For \(q=pr\) let \(j_*\) be the paired CRT root. Its two congruences are
\[
 j_*=-C_0/\eta\ (r),\qquad
 j_*=-C_0/\eta-At/(\eta K)\ (p).
\]
Expand the two centers. Their finite additive characters restrict the Poisson index to \((h,pr)=1\), and ordinary j-Poisson gives the **exact** multiplier \(J/(pr)\), coefficient \(\widehat W_{p,r}(hJ/(pr))\), and phase \(e_{pr}(h j_*)e(h C_0/(\eta pr))\). In particular j-Poisson's representative factor cancels the real \(e(-h C_0/(\eta p r))\) from reciprocity of the first CRT root. The exact remaining phase is
\[
 e_\eta\!\left(-\frac{A h}{pr z}\right)
 e_p\!\left(-\frac{At h}{\eta K r}\right)
 = e_{\eta p}\!\left(-\frac{A h}{r(z+\eta b)}\right),
 \quad b\equiv s/t\pmod p.
\]
Here inverse notation is at the indicated modulus. For two distinct \(p,p'\), take the same \(b\bmod pp'\) in both waves. The product with one conjugation is exactly
\[
 e_{\eta pp'}\!\left(
 A\left(\frac{p h'}{r'}-\frac{p' h}{r}\right)
                    \overline{z+\eta b}\right),                \tag{1}
\]
with the true \(J^2/(prp'r')\) multiplier and the two actual smooth hats at \(hJ/(pr),h'J/(p'r')\). Since \(pr/J\asymp H\ll D\) by a power, softly truncate to signed \(0<|h|,|h'|<\min(p,r,p',r')\), with arbitrary original Schwartz tails in this centered operator. Its reference volume for the sum over \((\eta,z)\) and the two waves is \(N B J^2\); \(D^4\) prime label count and the two \(J/D^2\) multipliers explain why summing all retained \(h,h'\) absolutely costs \(H^2\) relative.

There is an exact reversion: \(t(z+\eta b)\equiv K \pmod{\eta pp'}\). Thus the single-wave phase is also \(e_{\eta p}(-At h\,\overline{rK})\), and full reciprocity gives \(e_{rK}(At h\,\overline{\eta p})\,e(-At h/(\eta p r K))\). The last real argument has size \(O_*(1)\) on the true scales. Those are exactly the two native prime/divisor roles and the original short \(h\)-aperture with \(v=K,\ w=\eta,\ v-s w=t z\). Repeating both j/M completions therefore does not generate an independent, shorter signed problem.

## 2. The genuine η-local diagonal in this centered operator

At four distinct actual primes, define \(\Delta=p r h'-p' r' h\). It is a nonzero signed **integer**: if it were 0, the prime \(p\) would divide \(p'r'h\), impossible by distinctness and \(0<|h|<p\). This argument does not require either \(h\) sign to be positive. If the \(\eta\)-local phase of (1) has zero numerator, then \(\eta\mid A\Delta\), since all four retained prime denominators are units there. Thus at fixed real modes and fixed true signed labels, \(\eta\) now has only divisor-many positive values (no divisor of zero is counted). The paired centered mass on this actual local diagonal is
\[
 \ll_* B D^4 H^2\frac{J^2}{D^4}=B J^2 H^2
\]
relative \(H^2/N\), whose exact worst closed-frame exponent is \(-.064780\). It is not an equality of the two prime pairs or either single centered gate.

If instead \(g_\eta=(\eta,A\Delta)\ge A^{.355}\), every such \(\eta\) is a nonempty multiple of a divisor \(c_g\mid A\Delta\), \(c_g\ge A^{.355}\), \(c_g\ll N\). Therefore the total count is \(\ll_*N A^{-.355}\) after summing the **actual fixed** nonzero polynomial-height integer's divisors. The upper bound uses true nonempty multiples, not an artificial \(+1\) continued beyond the \(\eta\) dyad. This gives relative \(H^2 A^{-.355}\), worst \(-.009680\). It includes the preceding diagonal when both descriptions apply, not a second payment. These are scoped restrictions of the exact centered operator just defined, and are not subtractions from any unproved artificial M extension.

## 3. The non-diagonal bottleneck and exact auxiliary size check

At fixed good \(\eta,p\), \(b=s/t\bmod p\), the map \((r,z)\mapsto r(z+\eta b)\bmod \eta p\) on actual prime \(r\sim D\) and fixed smooth \(z\)-interval of width \(B\) has collision energy \(O_*(DB)\). Indeed equality implies \(rz-r'z'=\eta k\) with \(|k|\ll DB/\eta\ll p\) (the actual exponent of \(DB/\eta\) is \(\log_A D-\log_A F\)); the \(p\) equation fixes \(k=-b(r-r')\pmod p\), hence at most one compatible small \(k\) up to harmless dyad constants. For distinct prime \(r,r'\) the resulting integer line has \(O(B/D)\) positions (actual \(B\gg D\)); for equal primes, \(z\) is injective in its short interval. This is a genuine pooled multiplicative energy fact. It does not make inverse z-samples additive-regular at the \(H\)-Fourier aperture.

For example at prime \(\eta\) and true remaining nonzero local \(\eta\)-numerator, q-vdC step \(p\) keeps its local CRT phase and unit gate fixed while exposing the residual \(\eta p'\) pair. The usable shift count is \(B/p\) (which is shorter than both \(\eta,p'\)); each nonzero shift gives distinct poles at active residual primes. Smooth completion gives the residual square-root \(\sqrt{\eta p'}\) in the correlation by the usual nondegenerate complete linear/rational sums. This is only a fixed-label gain \((B/\sqrt{\eta p'})^{1/2}\), not a bound on the actual \(h,h',r,r'\) covariance.

Alternatively, in (1) Poisson z at \(Q_0=\eta pp'\) exactly yields the completed trace with \(k\ll_*Q_0/B\), prefactor \(B/Q_0\), and factor \(e_{Q_0}(-k\eta b)\). At fixed \(k\), the \(p,p'\) Kloosterman factors split into one per side; the \(\eta\)-trace is a convolution \(\mathsf S_\eta(u-u',k_\eta)\) with operator norm \(\le\eta\), by inverse Fourier. Each \(h/r\) is injective modulo \(\eta\) on the true short support at fixed p, since any nonzero determinant \(h r'-h'r\) has size \(O(DH)\ll \eta\) and \(h,r\) are primitive. This gives a valid nontrivial structural bound, but absolute \(k,p,p'\) summation leaves relative \(F H\), positive. In fact \(\sum_{x\in U_\eta}e_\eta(k_\eta\bar x)\widehat a_{k\bmod p}(x)\overline{\widehat b_{k\bmod p'}(x)}\) is the actual mixed Fourier covariance left by this order. Square-rooting the entire \(\eta pp'/B=F D^2\) \(k\)-range *would* save \(D\sqrt F\) and barely beat \(F H\); square root only across \(\eta\), or across the two right primes, does not. Fixing \(k\bmod pp'\) has only \(F\) many true quotients and gives back the inverse aperture of \(z\) of size \(B\). No generic sign claim is made here.

[marked ledger]: first-box-switched-full-level-marked-double-poisson.md
