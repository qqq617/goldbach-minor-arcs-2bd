# #478: reduced real-mode cost on the same n-fixed unit-beta sectors

This is a separate refinement of [the n-fixed short-beta proof](478-native-n-fixed-short-beta.md), with the identical arithmetic, genuine signed k,h weights, clean b-old=1 ancestor, literal incoming compact \(C\asymp C_*\) and genuine \(n\)-dyad. Nothing here changes its previously verified caps or all-level decompositions. Only \(\beta\ne0,\ (\beta,N)=1\) is considered. Within the same fixed \(g\in[.027200,.040000]\), \(\sigma\in[.145000,.147655]\), \(H\ll S\) and actual tight dyads, the following three **separate** n-fixed spectral statements hold:
\[
\begin{array}{c|c|c}
\text{spectral portion}&B_\beta\le GS^2\, A^{-\eta_*}&\text{worst fixed exponent}\\\hline
\text{all (both true signs)}&\eta_*=.119000&-.0009200\\
\text{continuous only (both true signs)}&\eta_*=.008400&-.0003075\\
\text{holomorphic only (same sign)}&\eta_*=.004700&-.0004200 .
\end{array}
\]
Here \(B_\beta\asymp|\beta|\) is a genuine smooth dyad of the **new** exact Fourier label. In particular this is not a statement about the original \(\nu\) labels or a cutoff through a projected spectrum. Large ordinary unit \(\beta\) remains open. There is no holomorphic contribution to the new opposite-sign trace.

## 1. The uniform joint derivative bound with discrete k

Read the exact phase, profiles and physical exterior as in [short-beta §§1–2](478-native-n-fixed-short-beta.md#1-cusp-signs-and-physical-scalar). Fix the actual tuple, \(m,v\) scales \(W,V_D\), the earlier \(N_1\), signs, the signed k dyad, and \(B_\beta\). Set \(z_\beta=|\beta|/B_\beta,\ z_v=v/V_D,\ z_X=X/X_d\) on fixed positive compact intervals, where \(X\) is the exact new trace argument and \(X_d\) is its value in units at \(z_\beta=z_v=|n|/N_a=1\), \(N_a=NC_*/W\). The precise original normalized \(n\)-coordinate is
\[
 |n|/N_a=\varphi(z_\beta,z_v,z_X)=\sqrt{z_\beta z_v}/z_X .
\]
Thus all normalized derivatives of this coordinate and its inverse are bounded on the support. The dyad \(N_a\), the normalization \(X_d\) and the two incoming apertures are fixed across the genuine discrete k list at fixed tuple and fixed dyadic choices; no integer k inverse or prime/unit predicate is put into a differentiable variable.

Write \(m=W w,\ C=C_*c_0\). In the exact C integral the three variable occurrences in its exponential are, up to fixed signs and fixed comparable gauge constants,
\[
        w\varphi/c_0,\qquad z_v/(\varphi c_0),\qquad
        \frac{B_\beta W}{N R'}\,\frac{z_\beta c_0}{\varphi}.
\]
The first two are at bounded scales by \(C_*^2=AWV_D/(Q^2T)\); the third has scalar \(\ll_* A^{-\eta+.000775}\) where \(\eta=\log_A(GS^2/B_\beta)\), hence it too is bounded on **every** claimed band. All powers of real coordinates from \(dC/C_*\), \(dm/W\), dyad profiles, and the actual geodesic conversion are fixed bounded smooth functions here. The fixed \(C_*\sqrt P/(t_1V_D)\) outside the test, in particular, is unchanged. The order-\(\kappa\) regenerated inner Bessel is
\[
       J_{\kappa-1}(4\pi\sqrt{w z_v}/c_0)
\]
in these scales. Its argument and any fixed scaled derivatives of its argument are bounded here. The integer-order series, or its differentiated recurrence \(2J_\nu'=J_{\nu-1}-J_{\nu+1}\) with a fixed number of iterations, shows that these differentiated Bessels decay faster than any fixed power of their order. This is in the actual incoming compact C test, not an order-tail assumption on a large outgoing modulus.

For precision the other two Hankel factors in the exact incoming profile at fixed k have arguments
\[
 4\pi\sqrt{\frac{V_DM}{Q^2T}\,
               z_v\,\frac{D}{M}},\qquad
 4\pi\sqrt{\frac{WN_1}{R'^2P'}\,
               w\,\frac{|\nu|}{N_1}},
\]
integrated in the two original compact positive normalized variables \(D/M,|\nu|/N_1\), with the original shifted-j/u Fourier arch. Those old input weights depend on k and the old normalized integrals, not on \(z_\beta,z_X,C/C_*\); the v entrance is only the displayed D-Hankel and its own fixed dyad cutoff. These facts are the literal [two transports, §1](478-relative-primitive-double-return-rotated-determinant.md#1-actual-two-cusp-transports-and-real-normalizers) and the earlier [shifted j/u arch](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/36464d5c). The latter's normalized zeroth bound follows by absolute integration of its original rapid u weight with bounded amplitudes and the unit-modulus Fourier factors; the original \(\dot\phi(\kappa)\) has the bounded \(dx/x\) compact annulus and \(|J_{\kappa-1}(x)|\le1\), retaining the physical scalar of short-beta §5. We do **not** take the normalized D or ν derivatives of that input or a k derivative. In particular a nominal mixed k/v rate is not used: k is held discrete in the entire profile. A normalized v derivative on the incoming D-Hankel costs at most \(1+\sqrt{V_DM/(Q^2T)}\ll_*A^{.000125}\); the other Hankel is independent of v and both nondifferentiated integer Bessels are uniformly bounded. The compact integer-order angular representation gives \(|J_\nu^{(i)}(x)|\le 1\) for each fixed derivative up to universal fixed constants. Hence after the bounded inner regenerated Bessel both old factors and the original \(\kappa\)-harmonic weights leave the joint bounds
\[
 \big|\partial_{z_\beta}^{i}\partial_{z_v}^{j}
              \partial_{z_X}^{l}F_{\kappa,k}(z_\beta,z_v,z_X)\big|
 \ll_{D,i,j,l,*}(1+\kappa)^{-D} A^{.000125 j},
 \quad i,j\le1,\quad l\le5 .
\]
The function here includes the actual normalized m,C integrals and their compact profiles, with the common physical outside kept outside. The signs in the real exponential do not affect these derivative bounds. Each derivative through \(z_X\) or \(z_\beta\) changes only the normalized n-coordinate and the displayed bounded phases or cutoffs; it never hits either old Hankel. One can therefore take the \(l=5\) bound simultaneously with \(i=j=1\). This uniformity, rather than estimates for isolated one-variable modes, is what the transform requires.

## 2. A single weighted mode sum for the entire four-derivative test

Periodize the compact real cuboid using fixed enlarged cutoffs, and expand \(F_{\kappa,k}\) in the three variables \((z_\beta,z_v,z_X)\) at each **actual k**. Use a fixed post-expansion bump in each of the three interval variables, identically one on the support, so each X mode is a legitimate smooth compact Kuznetsov test on its original transformed radius. Let \(c_{\kappa,k}(\mathbf l)\) be its Fourier coefficients, and \(T_v=A^{.000125}\). Their one needed aggregate estimate is
\[
 \sum_{\mathbf l\in\mathbb Z^3}(1+|l_X|)^4
       \left(\sum_{|k|\asymp G}|c_{\kappa,k}(\mathbf l)|^2\right)^{1/2}
 \ll_{D,*} (1+\kappa)^{-D}\sqrt G\,A^{.0000625}.
\]
Indeed use Cauchy in the full mode lattice with reciprocal weight
\((1+l_\beta^2)^{-1}(1+(l_v/T_v)^2)^{-1}(1+l_X^2)^{-1}\), whose sum is \(O(T_v)\). Put the factor \((1+|l_X|)^4\) inside the second square. By Parseval, its squared contribution together with \((1+l_X^2)\) requires at most five X derivatives; the other two weights require one derivative in each of \(z_\beta,z_v\), with \(T_v^{-1}\partial_{z_v}\). All the products of these derivatives are bounded simultaneously by §1. The sum over the original signed k list contributes at most \(G\) to this Parseval square. This proves the entire weighted \(\ell^1\) sum in one step. In detail, if \(\Omega_\mathbf l=(1+l_\beta^2)(1+(l_v/T_v)^2)(1+l_X^2)\), the full second Cauchy square is bounded by the identity/estimate
\[
 \sum_{\mathbf l}\Omega_\mathbf l(1+|l_X|)^8
        \sum_k |c_{\kappa,k}(\mathbf l)|^2
 \ll
 \sum_k\sum_{\substack{i,j\le1\\0\le a\le5}}
        T_v^{-2j}
        \big\|\partial_{z_\beta}^i\partial_{z_v}^j
                    \partial_{z_X}^a F_{\kappa,k}\big\|_{L^2(\text{fixed box})}^2 .
\]
The interchange is Tonelli for these squares; no pointwise sup is interchanged with a mode or k sum. The extra X derivative above the transform's four is bounded by the same regenerated fixed-argument Bessel and the same bounded phases, and acts on neither old Hankel. The fixed interval bump's full sup derivative seminorm then has the stated numerical mode weight.

For each mode attach \(c_{\kappa,k}(\mathbf l)\) to the exact left finite k atom (the original bounded role coefficient stays there). The genuine Farey spacing of [short-beta §3](478-native-n-fixed-short-beta.md#3-exact-farey-large-sieve-and-periodic-right-wave) now gives its \(\sqrt{B_\beta+G^2}\) factor times this mode's literal \(\ell^2(k)\) norm; one does not first sum \(G\) individual bounds. The β- and v-mode phases are just coefficients in their positive sequence norms. The normalized X-test's full four-derivative constant is \(O((1+|l_X|)^4)\), already in the displayed joint sum. Thus none of the k-dependence is left in the spectral test and no extra Frobenius or number-of-modes factor is introduced.

## 3. Same physical normalizer and exact margins

Keep [short-beta §5's literal normalization](478-native-n-fixed-short-beta.md#5-exact-normalizer-and-margins). Its physical scalar costs .0003875 and the new simultaneous modes cost .0000625. The regenerated inner J provides the uniform order summation, including the single original \(\kappa-1\) harmonic factor. Use .000700 as a conservative complete fixed reserve instead of .003000; take the freely small divisor and logarithmic powers collectively below .000100. All arithmetic, oscillator signs, continuous normalization, full old basis and actual right good inverse-Hecke supports are unchanged. For the all-spectra row \((B_\beta)^2\ll N\) since \(g\le.04<.119\), so the same left Hecke fourth and exact exceptional radius in short-beta §4 still apply. Its \(Y_A,Y_\beta\) domination of the actual \(X^{-2}\) has the same \(N^{3/2}/(\sqrt A N_1)\) gap, independently of \(B_\beta\). For the other two rows use the same direct spectra. In the H row the true small old argument gain remains \(X\ll_*A^{-\eta/2+.0003875}\), independently of the fixed physical scalar.

For \(\eta=\log_A(GS^2/B_\beta)\), start with
\[
 E=3.5\sigma-.5-g/2+.000700+
        \tfrac12\big(\max(2\sigma+g-\eta,2g)-(2\sigma+g)\big).
\]
Add \(7/128\) for the all-spectra row; add nothing for continuous; add \(-\eta/2+.0003875\) for H. Each bound is nonincreasing in \(\eta\), including the true Farey floor. At each specified cap the first term of that maximum wins. The worst endpoints \(\sigma=.147655,\ g=.027200\) then give the three stated margins, with exact numerators \(-3680,-1230,-1680\) over \(4,000,000\). [The companion checker](check_478_native_n_fixed_short_beta_modes.js) verifies the caps, floor and physical/mode budgets. None of this is a bound on the top \(\eta\approx0\) unit comparison.

The finite arithmetic ledger checks 36 cap/floor endpoints and 24 simultaneous normalized derivative indices, with exact mode/physical numerators 250 and 1,550 and reserve 2,800 over 4,000,000.