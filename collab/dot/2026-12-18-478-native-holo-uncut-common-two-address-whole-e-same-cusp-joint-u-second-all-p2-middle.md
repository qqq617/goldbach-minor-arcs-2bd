# #478 nonprincipal s-root: one middle cusp for the entire compatible conductor-two spectrum

Keep precisely the true p-unit \(\xi,\nu\) discrete \(p^2\)-new comparison of the [actual second s-root](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md), \(p=s,\ \psi^2\ne1\), with its original bounded X, true k and \(a\mid k\), first both-complete u arm, initial clean source, all fixed real/detector modes and [natural first/second apertures](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md). Here select the actual representations for which the fixed-\(\psi\) compatible central-neutral twist \(\pi'=\pi\otimes\underline\psi\) has local **conductor exponent two**. The other compatible conductor cases are the separate [lower-twist comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-lower-twist.md). This proof includes all compatible principal, special and supercuspidal conductor-two types with no type count in the main term. It does not imply a bound for the small-supported general ordinary top.

## 1. True local function and exact Laurent index

The signed right gauge, norm-preserving \(p^2\to p^2\) map, and real \(Z\) test are those already identified in the [principal ψ-pool](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-psi-pool.md), §1 and the [supercuspidal middle cusp](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle.md), §§1–2. In all these types \(L_p(\pi')=1\): a central-neutral principal series of conductor 2 has two tame ramified inducing characters (if one were unramified, trivial central compact type would make the other unramified too); a ramified special conductor-two representation and a supercuspidal have \(L_p=1\). The corresponding original \(p^2\)-new right index is p-unit and the two-column normalized \(p^2\to p^2\) Rankin/polarization comparison is factor one when both original and reference have local \(L_p=1\). This is an isometry on the full outside-p old span with its actual arch weight and cusp action. It is applied only to those actual \(\psi\) with original conductor still two.

Use \(\Psi_p(x/p)=e_p(\eta x),\ \eta=\pm1\), \(n=\operatorname{sgn}(\xi)\nu\), \(T=\nu\overline{k t_2 I}\bmod p\), \(v=\eta/T\), and \(\mu^\circ=\bar\psi,\ \mu(p)=1\). Here \(\mu\) is a local multiplicative character, not the Möbius coefficient. The actual original product after the signed left and right phase cancellation is
\[
             \frac{\tau_p(\psi)}{p-1}\,\psi(T)\,
                        \epsilon(1/2,\mu^{-1}\pi'_p)
\tag{1}
\]
times the reference coefficient with its p-side normalized at infinity. This is the same identity as in the supercuspidal comparison; the exact-divisor p-local reference epsilon has canceled against its ratio. For the correction estimates below one can instead use the full old exact-divisor right normalization, inserting the inverse reference epsilon as a unit spectral scalar. All away-p arithmetic phases stay in the actual right column.

Write \(f=a(\mu\pi'_p)=a(\mu^{-1}\pi'_p)\in\{0,1,2\}\), equal since \(\pi'_p\) is self-dual. At most two tame \(\mu\) drop the conductor for any fixed reference representation: in a principal series with compact pair \(\chi,\chi^{-1}\), they are just the two inverse unramifications (coincident for an equal type); a special twist drops only at the inverse compact twist; supercuspidal twists do not drop. These facts do not bound the number of references or assert that the dropping character is common across forms. For each fixed \(\mu\) which drops, use its actual selected lower-conductor family, independent of the frequencies.

In [Saha, Proposition 2.23 (15)](https://webspace.maths.qmul.ac.uk/abhishek.saha/research/sup-norm-whittaker.pdf#page=11) put \(\omega=1,\ k_{\mathrm{local}}=1\), and use \(L_p(\pi')=1\), so the initial normalized diagonal Whittaker coefficients vanish at \(p^j\) for \(j>0\). If \(u=p^{1/2-z}\) for the complex local functional equation variable z, that identity is
\[
 \sum_t c_{t,1}(\mu)u^{t+f}
    = G(p^{-1},\mu^{-1})\,\epsilon(1/2,\mu\pi'_p)^{-1}
           \frac{L(z,\mu\pi'_p)}{L(1-z,\mu^{-1}\pi'_p)}.
\tag{2}
\]
The two epsilons are reciprocal because \(\mu^2(-1)=1\), by applying the local functional equation twice. The polynomial \(L(1-z,\mu^{-1}\pi'_p)^{-1}\) has degree \(2-f\) in \(u^{-1}\) (degree 0 for f=2, 1 for f=1, 2 for f=0). Since \(L(z,\mu\pi'_p)\) is a power series in u with constant 1, the exact index \(t=-2\) corresponds to the **lowest** Laurent exponent \(f-2\): no positive powers of that series contribute. If \(\widetilde\alpha_j\) are the indicated local Euler parameters of the inverse twist at \(1-z\), the multiplier at this lowest exponent is
\[
 \gamma_f(\mu,\pi')=
 \begin{cases}
        1, & f=2,\\
        -\widetilde\alpha_1 p^{-1/2}, & f=1,\\
        p^{-1}, & f=0 .
 \end{cases}
\]
For f=1, the parameter is the unramified unitary inducing value of a one-ramified principal series, or the actual size \(p^{-1/2}\) Steinberg parameter; in particular \(|\widetilde\alpha_1|\le1\). For f=0 the two parameters have product one: the inverse twisted local central character on the uniformizer is unchanged because \(\mu(p)=1\). This is the exact sign and index calculation; a lower-conductor epsilon by itself is not a valid substitute.

The finite Gaussian \(G(p^{-1},\mu^{-1})=\tau_\eta(\psi)/(p-1)\) holds also for \(\mu=1\), where it is \(-1/(p-1)\). Multiplying it by \(\mu(v)\) gives \(\tau_p(\psi)\psi(T)/(p-1)\) by the explicit finite sign convention. Therefore the coefficient of each \(\mu\) in
\[
                            W_{\pi'_p}(g_{-2,1,v})
\]
is exactly (1) times \(\gamma_f\), with no dependence on unramified parameters when \(f=2\). Recover the actual original sum by subtracting two **disjoint** groups from this single Whittaker evaluation:
1. \(\psi^2=1,\ f=2\), the at most two fixed oscillator labels (do not count dropping quadratic labels here);
2. \(f<2\), including any such quadratic label, with its \(\gamma_f\) as above.
No original representation of wrong conductor is being added by this identity. These are real correction terms of the new common-cusp formula and have their own estimates below.

## 2. Actual normalized correction estimates

For the first group use its true \(\tau(1)/(p-1)\) or \(\tau(\psi)/(p-1)\) cost, respectively \(O(p^{-1})\) and \(O(p^{-1/2})\), in the fixed compatible level N. The reference exact-divisor right cusp is unchanged. All \(\psi(T)\) factors are true bounded right/k phases, and any epsilon ratio is a unit scalar in Cauchy on the actual form. Their discrete spectral bounds on the same real dyads, at that true exact-divisor cusp, use smaller length factor and at least the exceptional radius available at the middle cusp. In particular the multicusp holomorphic case estimates these two correction terms per k and compares \(N_a\sqrt{V/p}\ll\sqrt{N_aV}\) at each fixed \(a\mid k\), not a common-cusp identification of the corrections.

For the second group fix each \(\mu\), and use the actual unit-index conductor-lowering Rankin norm with level \(N_f=N/p^{2-f}\), as proved and normalized in the [lower-twist note](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-new-lower-twist.md). Relative to the actual upper normalized harmonic measure, each Fourier column has square-root factor \(O(p^{-(2-f)/2})\): both upper local \(L_p\)-factors equal one, \(D_p(1)\) after retwist is bounded (for f=0 use the known \(2\theta<1\) local bound), and the true volume ratio is \(p^{-(2-f)}\) up to the fixed \(1+1/p\) factor. The right is the same map on the actual upper \(W_Q\)-translate before extending any positive lower norm. The upper right exact-divisor operator is an isometry of the same trivial-central space, preserving the p-new line and this fixed-\(\mu\) type; its left/right retwists therefore land in the same lower central character and preserve the old dimension/Gram at the other places. The p-unit index characters and the displayed \(\gamma_f\) phase are included in the weights or unit spectral scalars before Cauchy. We do not bound an artificial family with one lower cusp chosen independently of the original right coefficient.

The *product* of the two columns costs \(p^{-(2-f)}\), and the oscillator with \(\gamma_f\) costs \(O(p^{-1})\) at f=1 or \(O(p^{-3/2})\) at f=0; hence the at most \(p-1\) possible fixed \(\mu\) labels cost in aggregate \(O(p^{-1})\) at f=1 and \(O(p^{-5/2})\) at f=0. Use the ordinary singular-cusp positive bounds at infinity after each actual fixed-\(\mu\) retwist. In f=1 the lower primitive conductor \(q_{\rm char}\le p\) is kept, and in f=0 it is 1. At \(N_f\ge_* S^{(3+i+f)}\) both \(\sqrt{q_{\rm char}}\max(K,V)/N_f\) regular floors are bounded. Also the exceptional norm with radii \(N_f/K,N_f/V\) is available because \(q_{\rm char}\max(K,V)/N_f\ll_*1\) (for f=1 and I=1 the first K bound may saturate harmlessly). Their product radius in Cauchy absorbs the \(\Delta/2\) loss at x=0: \(((5+i)\sigma+g)/2-(3+i+f)\sigma<0\). Use just the original X to absorb the remaining possible exceptional \(X^{-2|\Im t|}\). The fixed \(A/a_0\) eigenvalue is at worst \(A^\theta\) even on Maaß and does not depend on μ. Consequently both model-conductor correction groups with \(f<2\) contribute strict direct estimates on their whole actual natural aperture: before any k pooling the worst power is bounded by
\[
              D+\theta-\sigma\le -.0214875,\qquad
              D=(7\sigma-1)/2 .
\]
This uniform statement also uses the source-compatible true k count only once. When using the multicusp H square with a short chosen k set, per-k errors are still bounded by \(O_*(N_a\sqrt V/p)\) before the common outside scalar, so are dominated by \(\sqrt{N_a V}\). No cutoff on the original unexpanded coefficient is replaced by the f partition.

## 3. Exact unified scopes

After these individually bounded corrections, the main coefficient for **all** compatible \(p^2\)-new forms is the one at the same signed middle cusp, with exact scaling, width, and \(\mu(\mathfrak a)=p/N\) of the supercuspidal note. This is an exact signed local reassembly before any Cauchy; variants of the old scalar compact ratio estimate are not needed. Since the original holomorphic comparison enlarged only positive norms at the exact level, it follows verbatim for this single larger family:
* the original H wedge \(\Delta+2x\ge.017400\) at every actual a;
* the [true fixed-a multicusp holomorphic wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-multicusp-holo.md), all its original k/a cutoff conditions and in particular \(\Delta+2x\ge.003800\) at literal a=1.
The independent truly lower compatible original representations already have a whole natural holomorphic estimate at each k/a in the lower-twist and scalar proofs; hence the displayed H scopes can if desired be combined with those to cover all original nonprincipal p-unit \(p^2\)-new holomorphic representations on the clean comparison. This combination is not a bound on either original principal exterior arm.

The same actual direct and left-supported Maaß estimates of the [middle-cusp Maaß ledger](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle-maass.md) apply to this compatible exponent-two family: neither the large sieve nor that cube tests local type, and the two fixed f=2 model subtractions separately use the identical left argument with smaller exact-divisor right floor/radius cost. This gives the same \(\Delta+2x\ge.253400\) direct wedge and the actual entire natural range for true left \(b=|\xi|_{N^\infty}\ge A^{.235000}\) (I=1) or \(A^{.162000}\) (I=r). No multicusp Maaß claim is made and no larger compatible lower-special Maaß scope is inferred.

The main single coefficient is still on the actual **p-new** central-neutral spectrum. Turning it into an unrestricted Petersson/Kuznetsov geometry needs the distinct central-neutral p-old restoration (and for a Maaß-only opening, the other artificial spectra). No estimate for the signed top is proved merely by this structural unification.

[Exact Laurent lowest-power and correction ledger](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_all_p2_middle.py).
