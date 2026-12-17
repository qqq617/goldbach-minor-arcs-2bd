# #478 shifted shared-prime modifier: sum all moved cusps as one induced Poincaré packet

Continue the [exact moving-cusp third-frequency comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-small-shift.md), with its original weight two, unit physical b, formal physical d=E=1, trivial original Hecke divisor/no auxiliary/terminal, balanced arch, true nonzero h/shifted ℓ/full-period ν, and neutral-unmarked Θ. Keep the original \(c=c_Rc_E,\ u\mid c_R\), \(r_R=c_R/(c_R,\ell A_e)\), \(w=r_R/(r_R,u)>1\). The result here is the whole remaining shifted \(w\)-range at the scale shelves in §4, with neither the fixed small-w cap nor the [square-root polygon](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-shift-polygon.md). Higher dense Θ/ν dyads and marked Θ are not asserted. This uses a single genuine vector-valued Poincaré norm, not orthogonality of arbitrarily different moduli or independently chosen cusp spectra.

## 1. One common group, exact gauges, and the projected seed

Use the labels of the exact moving-cusp chart, in particular \(R=D c_E^2,\ W=s t_2c_Ru d_{k_0}i,\ (R,W)=1,\ w\mid W\), and set \(N'=RW,\ N=N'w\). At each fixed original exterior tag, character and dyad, the original left column stays at infinity of \(H=\Gamma_0(N)\). The moved right columns are at the actual cusps \(a/W\) of H, with unit labels \(a\bmod w\) and the scalings
\[
  \tau_a=(a,b_a;W,Rd_a),\quad \det\tau_a=1,\quad
  \sigma_a=\tau_a\operatorname{diag}(\sqrt R,1/\sqrt R).
\]
At the larger group \(G=\Gamma_0(N')\), fix the analogous \(\tau_0=(1,b_0;W,Rd_0)\) and \(\sigma_0\); this is its exact Atkin–Lehner cusp. Its scaling is a normalizer of G: the integer numerator is \((R,b_0;WR,Rd_0)\) of determinant R, and conjugating a matrix in \(\Gamma_0(RW)\) gives integral entries and lower-left still divisible by \(RW\) (the inverse gives the same). Thus \(\sigma_0^{-1}G\sigma_0=\Gamma_0(N')\) in the exact chosen scaling.

For each a, \(\gamma_a=\tau_a\tau_0^{-1}\) lies in G, with lower-left \(RW(d_0-d_a)\) and **\(\sigma_a=\gamma_a\sigma_0\)**. Their left cosets \(H\gamma_a\) are distinct: \(\tau_a\tau_b^{-1}\) has lower-left \(RW(d_b-d_a)\), and \(d_a=(aR)^{-1}\pmod w\). So tuple of right Fourier coefficients at H is literally the tuple of these coordinates upstairs over the one base cusp, no gauge phase or multiplicity. In any given trace, use the same original multiplier \(\chi=\chi_R\chi_E\) on H. Choose left coset representatives for \(H\backslash G\) containing these \(\gamma_a\). The usual induced vector of f is \(F_j=f|_\kappa\gamma_j\) in weight zero, or \(F_j=y^{k/2}(f|_k\gamma_j)\) in holomorphic weight. Under G its normalized slash acts by the unitary permutation with scalar \(\chi(d_h)\) from \(\gamma_jg=h\gamma_{j'}\). Its squared norm on \(G\backslash\mathbb H\), using unnormalized Haar/Petersson measure, equals the original squared norm on \(H\backslash\mathbb H\). This works also if some of the character factors are principal. No index-volume loss and no division by \([G:H]\) is used.

For every chosen a the unit parabolic at the base cusp satisfies
\[
 \gamma_a \sigma_0 U(1)\sigma_0^{-1}\gamma_a^{-1}
            =\tau_a U(R)\tau_a^{-1}\in H ,
\]
since its lower-left is \(-RW^2\) and its lower-right is \(1+aWR\), a character unit of value 1. These coordinate vectors are therefore fixed by the induced base stabilizer (also by \(-I\), since the character and weights are even). The seed below is supported on these coordinates only; we make no claim about other lifts, and no positivity extends the original signed cusp selection.

Let \(\beta(n)=(\beta_a(n))_a\) be any finite vector sequence, with one prescribed sign and physical \(|n|\asymp P\). The normalized \(\widetilde R_a(n)=\chi_R(a)R_a(n)\) factors of the previous trace can be absorbed into \(\beta_a(n)\); the coefficient norm is unchanged. A supported seed \(s(x,y)=\sum_n e(nx)|n|^{-1/2}h(|n|y)\beta(n)\) is periodic under the base parabolic. The definition also permits h depending on a spectral test bin, but **the shape is common across n** at fixed \(|n|y\); \(\beta(n)\) is unrestricted as a function of n. At a fixed weight use the ordinary induced Poincaré sum of s, with the appropriate unitary slash phase and induced multiplier. For each point, the number of possible nonzero summands on any band \(y\asymp Y\) is
\[
                            O(1+1/(N'Y)). \tag{1}
\]
Indeed choose one lift \(z_0\) in that band; the relative matrices are in \(\sigma_0^{-1}G\sigma_0=\Gamma_0(N')\) modulo the actual unit translations. Both elevations are comparable to Y, so \(|cz_0+d|^2=\Im z_0/\Im(\gamma z_0)\ll1\). Now \(c\in N'\mathbb Z\), \(|c|\ll Y^{-1}\) and for every c the integer d is in an interval of bounded length, even if \(\Re z_0\) is not canonical. A determinant-one primitive bottom row fixes the left-translation class, up to the central sign. This proves (1), including \(Y>1/N'\) and the identity row. It is a bound in the **normalized** base cusp, not in a raw-modulus coordinate.

Pointwise Cauchy in this finite relative sum, followed by exact unfolding, now yields
\[
 \|\mathcal P(s)\|^2
   \ll (1+1/(N'Y))\int_{\mathbb R_{>0}}\int_0^1
           \|s(x,y)\|^2\,\frac{dx\,dy}{y^2}. \tag{2}
\]
Every multiplier here is unitary. The integral has exact Parseval in integer n, including for distinct vectors \(\beta(n)\), and after \(z=|n|y\) equals \(\|\beta\|_2^2\int |h(z)|^2z^{-2}dz\). This is a simultaneous vector norm with actual cross-cusp coefficient signs; it is not the sum of separately truncated scalar traces.

## 2. All spectrum tests and height uniformity

Use the exact expansion and unnormalized spectral measure of [Drappeau §4.1.2 and Lemma 4.5](https://arxiv.org/pdf/1504.05549#page=10). In weight zero its Whittaker is \(W_{0,it}(4\pi z)=2\sqrt z K_{it}(2\pi z)\). Unfolding (2) against an induced original spectral vector brings exactly the pairing of \(\beta(n)\) with \(\sqrt{|n|}\rho_a(n)\), multiplied by the **single** common scalar
\[
                       I_h(t)=2\int h(z)K_{it}(2\pi z)z^{-3/2}dz .
\]
The conjugation is the ordinary complex inner product; thus it gives the same linear coefficient sum on the right column in the trace, with \(\beta\) replaced by its conjugate if needed in the seed. Use the original \(\cosh(\pi t)^{-1}\) in the spectral norm. The Eisenstein wavepackets have the same unfolding on nonzero Fourier coefficients and the true \(dt/(4\pi)\) Plancherel measure; their constant terms vanish under x integration. Bessel's inequality can be applied directly using the isometric induced image of the original L² space, or by first testing compact spectral wavepackets for the continuous part. No rescaled spectral basis at level \(N'\) replaces the actual H spectrum.

For a large real-height dyad \(t\asymp T\), use bins \(|t-\lambda|\le 1/10\), \(h(z)=\eta(z)e^{i\lambda\log z}\), where \(\eta\) is one fixed positive smooth bump in \([1,2]\). From the [NIST Bessel connection formula 10.27.4 and power series 10.25.2](https://dlmf.nist.gov/10.27.E4), on this compact interval
\[
 K_{it}(2\pi z)=\tfrac12\Gamma(it)(\pi z)^{-it}(1+O(1/t))
        +\tfrac12\Gamma(-it)(\pi z)^{it}(1+O(1/t)).
\]
The error is uniform: in each power series the first omitted part is \(O(1/|t|)\) because all factors \(j\pm it\) have modulus at least \(|t|\). In the first term of \(I_h\) the phase on the support has absolute angle variation less than \( (1/10)\log 2\) after a constant phase is removed; its real part gives a fixed lower bound. The other leading exponential has logarithmic frequency \(\lambda+t\), so one integration by parts gives \(O(T^{-1})\) times the common Gamma modulus. Thus for large T throughout the whole bin,
\[
              \sqrt{\cosh(\pi t)}\, |I_h(t)|\gg T^{-1/2},
\]
by \(|\Gamma(it)|^2=\pi/(t\sinh\pi t)\). This is an actual constructive lower window, not a pointwise lower bound on the oscillating \(K_{it}\). The sign \(-t\) has the same \(K\); the same estimates hold for the actual negative signed Fourier column. There are \(O(T)\) bins and \(Y\asymp1/P\) in each. Applying Bessel's inequality and (2) on each bin gives the right squared norm
\[
                      \ll T^2(1+P/N')\|\beta\|_2^2 . \tag{3}
\]
For bounded real t, including continuous t=0, choose a fixed positive test on a sufficiently large compact z-interval. The [real integral 10.32.9](https://dlmf.nist.gov/10.32.E9) gives a uniform positive lower there for \(|t|\) in this bounded set: on a small u-neighborhood \(\cos(tu)\) stays positive uniformly, and for large fixed z the complement is exponentially smaller. Constants depend only on the fixed bounded t interval. Thus the same estimate holds there without any spectral gap. For exceptional \(t=i\theta_j,\ |\theta_j|\le 1/4\), \(K_{\theta_j}(2\pi z)\) is positive from the same real integral, giving a uniform lower with a fixed positive h and \(\cos(\pi\theta_j)\) bounded below. This is the ordinary **unweighted exceptional right bound**, \((1+P/N')\|\beta\|_2^2\); the fixed-index compensation is still placed only at original infinity, not on this right packet.

For clarity, in genuine holomorphic weight k the normalized lifted function is \(y^{k/2}f|_k\sigma_a\), whose n term is \(\rho_a(n)(4\pi n y)^{k/2}e^{-2\pi n y}e(nx)\). Its unfolded test is therefore the actual pairing with \(\sqrt{n\Gamma(k)}\,\rho_a(n)\) times
\[
 J_k=\frac{1}{\sqrt{\Gamma(k)}}\int h_k(z)(4\pi z)^{k/2}e^{-2\pi z}z^{-2}dz.
\]
For large k choose a positive bump of width comparable to \(\sqrt k\) about \(k/(4\pi)\), of height 1 on a fixed fraction of it. Stirling and \(O(1)\) variation of the logarithmic profile there give the normalized kernel \(\asymp k^{1/4}\), hence \(J_k\gg k^{-5/4}\), and \(\int|h_k|^2z^{-2}\ll k^{-3/2}\). Now \(Y\asymp k/P\), so (2) gives the **actual weight-k square** \(\ll k(1+P/(N'k))\|\beta\|_2^2\). For weight 2 and any bounded k choose a fixed nonnegative bump; its normalized integral is strictly positive and the same bound holds with universal constants because only finitely many weights are involved. Summing literal weights of size T gives (3) again. Holomorphic support is only the normal same-sign trace as before. This treatment uses no Maaß estimate for a holomorphic weight.

On both spectral squares the height power is \(T^2\), so the two square roots grow as \(T^2\) in product. The genuine compact normalized tests of the original chart have Drappeau Lemma 4.4 decay \(T^{-3}\) in large real-height dyads, including the holomorphic series; they sum. The right norm has no conductor factor because (1)–(3) are Poincaré bounds for the unitary local packet, not a pointwise Weil sum with a character.

## 3. Apply the packet after the exact moved-cusp join

After the two original unramified joins, keep the exact cusp \(a'=a m/j^2\bmod w\) and true signed digit \(\pm|\nu|\theta_0/(a_1 j^2)\). At each fixed pair and j, the initial a is uniquely recovered from the output a′. Keep its original masks and all unit/Gauss factors. Therefore for a fixed resulting cusp the same divisor multiplicity and \(\sqrt{VM_\Theta J_\psi}\) bound hold as in §3 of the small-shift proof, where \(J_\psi\) is the imprimitive gap of the \(c_E\) exterior character. Squaring and summing over the at most w cusp coordinates gives \(\|\beta\|_2\ll_*\sqrt{wVM_\Theta J_\psi}\); the exact sharing of \(\Theta,\nu\) and the original signed cusp coefficients are preserved in the vector pairing. The summed j Cauchy is unchanged: \(M_j\) counts original Θ with \(j\mid\theta_0/a_1\), \(\sum_j M_j\ll_*M_\Theta\), and true \((j,J_\psi)=1\) gives \(\sum_{\nu:j\mid \nu}(\nu,J_\psi)^2\ll_*(V/j)J_\psi\). There is no extra sum over hidden initial a or counted sequence length. Apply (3) to these product-digit dyads \(P\ll VT/(B a_1j^2)\). The true right square floor is now
\[
                 1+\frac{VT}{B L c_E^2c_Ru},
\]
since \(N'=L c_E^2 c_Ru d_{k_0}i\). It is independent of w by the exact base-cusp normalization, and omitting the fixed \(d_{k_0}i\) here only increases the bound. The new cusp packet costs \(\sqrt w\) in the linear trace; the root-modifier Gauss cost is still \(\sqrt{r_R}\) and the \(c_E\) cost is unchanged. The original fixed infinity norm at H, its exceptional weight, and the real arches remain exactly those in the previous proof; there is no transfer of a spectral bound on the left to the larger group.

## 4. Joint ledger, now without any upper bound on w

Retain \(z_R,z_E,z_u,z_w,z=\log_A c_R,\log_A c_E,\log_A u,\log_A w,\log_A c\) as in the polygon note. The relative prefactor exponent is at most
\[
                        z_E+z_u/2+z_w,
\]
using \(r_R\le u w\) and the genuine \(\sqrt w\) packet cost. The shift in the product-length floor is \(-2z_E-z_R-z_u\). The fixed and exceptional exponents and native normalization .001492 are unchanged from that note. Use only the actual \(z_w\le z_R-z_u\), with **no further upper cap**; the worst choice is \(z_w=z_R-z_u\) because it appears only in the prefactor. At fixed lower bound \(z_u\ge U\), the full domain has \((z_R,z_E)\) vertices \((U,0),(U,g-U),(g,0)\), and \(z_u=U,z_R\) at each. Together with the earlier exact \(d,e\) endpoint reduction and occupancy pieces, all original independent corners are handled by convexity. The margins are for complete true source dyads in this one comparison.

In each row the V caps use full \(T_*=A^{.443100}\); the \(T_*\) caps use natural \(V=GS^2\). Each pair is ordered full h / short h, with short h meaning \(A^{.006000}\).

| lower \(z_u\) | V caps | \(T_*\) caps | exact four native numerators /\(256\cdot10^6\) |
|---:|---|---|---|
| 0 | .213700 / .284400 | .332800 / .404500 | −58432, −74112, −183744, −72064 |
| .010000 | .220000 / .290000 | .340000 / .410000 | −212032, −317312, −222144, −328064 |
| .020000 | .228500 / .299200 | .347800 / .419300 | −84032, −99712, −183744, −97664 |
| .025000 | .232250 / .303000 | .352000 / .423000 | −84032, −93312, −126144, −104064 |

The exact four baseline ranges now include arbitrarily large true w; no w-cap or \((A,k)\), \((\nu,c)\) restriction is used. The larger shelves require the displayed actual arithmetic lower bound on u. Highest original \(V,T_*\) interactions remain open.

[Exact induced gauges, cusp invariance and corner ledger](check_478_uncut_common_two_address_third_shared_prime_induced_packet.py).
