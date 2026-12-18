# A long bare projective rectangle and one sparse spectator with unrestricted auxiliary characters

This is an additional strict wide-j sector of the [short-centered marked two-table comparison](FirstBoxFactoredEllMarkedCenteredWaves.md). Inside **both spectator factors nonprincipal**, it allows the **entire active auxiliary spectrum** if one spectator factor is restricted to a fixed menu of at most \(A^{.0750}\) nonprincipal q-dilation characters per actual prime of that slot. It is independent of the [small auxiliary menu](FirstBoxFactoredEllMarkedWideJAuxSparse.md), which instead keeps both spectator spectra full. No remaining dense spectator-by-auxiliary term is inferred. The analytic input below is a new variant of #515/#516, not a claim that their stated ordinary aspect permits this use unchanged.

## 1. Bare long-rectangle fourth moment

Let the genuine prime range be \(p\asymp S\), with arbitrary fixed exclusions, and \(H\le S^{1-\epsilon_0}\) a true signed nonzero digit envelope. Fix a common aspect \(Z\ge J_a=S/H\). For smooth, uniformly bounded prime-dependent caps (with the fixed needed derivatives), set
\[
 U(c,x)=\sum_{p\asymp S,\ p\nmid c}\sum_{u\ne0}
                         \phi_p(u/H)e_p(u x\bar c).
\]
The following bound is on the bare prime orientation, not on a moving real reciprocal cap. In the scale range of the application \(C Z\gg S^2\), \(C\ll S^2\), \(C Z\ll S^4\), one has
\[
 \sum_{\substack{c\asymp C,\ |x|\ll CZ\\c\nmid x}} |U(c,x)|^4
      \ll_* L_0 C^2 (S H)^2
                     \left(1+\frac{S^2}{C}\sqrt{\frac{J_a}{Z}}\right),
       \qquad L_0=Z .
\]
Bounded real-range constants and sufficiently small subpower truncations are allowed. In particular the floor with the weaker \(S^2/C\) is valid. No primitivity of x at the whole c is required. The same statement holds for Schwartz digit hats at scale H by initially cutting a sufficiently small power tail above H and controlling the given tails; the effective \(H\ll S^{1-\epsilon_0}\) has slack. One may equivalently prove the following estimates with the harmless \(A^\epsilon\) expansion at every step.

To prove it, first work without copying in a smooth positive majorant \(W(c/C,x/(CZ))\). Positively enlarge the sum with \(c\nmid x\) to the domain deleting **only** the integer lines \(x=\ell c,\ |\ell|\ll_*J_a\), up to the explicit small-power tail needed in digit Poisson. These omitted lines are absent in the original domain. Far integer lines may be included in this enlarged **positive** fourth moment; do not claim equality with the original or separately apply a signed Poisson transform to the complement of a different line set. The enlarged domain still omits \(x=0\).

Follow the Newton real/imaginary decomposition and repeated-prime bound in primary [#515](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/515-a-fourth-moment-for-projective-prime-sums.md), retaining the actual real shapes. The repeated-prime square costs \(C^2 Z(SH)^2\); fixed c has length \(CZ\gg S^2\) in x so the two-prime periods complete positively. This use of the repeat bound is allowed even on the full rectangle. For a four-distinct product the finite primitive phase has squarefree modulus \(m\asymp S^4\). Apply [#514 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/514-projective-poisson-summation-away-from-integral-slopes.md) with aspect **Z**, deleting the same true lines \((1,\ell)\), \(|\ell|\ll_*J_a\), on both sides. The scalar is \(C^2Z/m\); dual widths \(D=m/(CZ)\le_*S^2,\ X=m/C\gg S\). The physical fourth is bounded by the repeat envelope plus the distinct sum. In the distinct sum the line error after summing genuine prime tuples is
\[
 \ll_* S^4 J_a H^4 + C^2 Z J_a H^4
       \ll_* S^7 H + C^2 Z(SH)^2.
\]
Here each deleted line costs \(O(H^4)\) per actual tuple; the line count is \(J_a\), not Z. These errors are exactly the line-subtraction costs from the two pole terms of #514, multiplied by the original rectangle volume. They do not require a sign for omitted and restored line pieces of the fourth.

At the dual point the one-digit Poisson only probes line integers \(|\ell|\ll_*S/H=J_a\). After the omissions the divisor carrier \(x-\ell c\) is never zero, so the pointwise dual sum of absolute prime slots is \(O_*(S)\). Zero first coordinate contributes nothing under the true prime-unit gate. Separate the common \(m/S^4\) log Fourier mode exactly as in #515; the real windows in \(D,X\) are uniformly Schwartz. The same dual second moment proof applies at these actual widths: for r≠r′ the nonzero right numerator \(u r'-u'r\) is a unit at the two primes, so Poisson in x gives a nonzero \(v\) of size \(O_*(S^2/X)\) with \(v c\equiv u r'-u'r\bmod rr'\). Each c-count is \(O_*(1)\) since \(D\ll_*S^2\), and same-prime terms follow by complete x periods. Therefore the dual mean is \(O_*(S H(1+S H S^2/(D X)))\). This proof may restore the removed lines in the positive second moment only after the pointwise bound. Multiplying by the pointwise \(S^2\) and the Poisson scalar gives the distinct contribution
\[
        \ll_* S^7 H+C^2 Z(SH)^2 .
\]
Thus this is the complete uncopied enlarged moment. No real phase with derivative growing like \(Z/J_a\) was inserted: it is a bare prime-orientation estimate.

For copying choose \(\kappa=\max(1,S^2\sqrt{J_a/Z}/C)\). With nontrivial \(\kappa\) take products \(k=i j\) of two positive factors \(\asymp\sqrt\kappa\). Each factor is strictly below the original right primes in the actual range (\(\sqrt\kappa\ll S/\sqrt C\)), so no right p-unit gate changes. There are \(\gg\kappa\) ordered copies \((kc,kx)\) of every original pair, with divisor-many preimages; the bare phase and the nonzero class test \(c\nmid x\) are preserved. Thus only **one** factor \(\kappa\) is divided back. The enlarged rectangle has scale \(C_1\asymp\kappa C\), unchanged Z, with \(C_1\ll S^2,\ C_1 Z\gg S^2,\ C_1 Z\ll S^4\) on the actual scales. Using the uncopied bound there gives \(\kappa C^2 Z(SH)^2+S^7H/\kappa\), yielding the claimed floor by the choice of \(\kappa\). This re-copying uses all nonzero residues and is not a primitive-sample substitution.

## 2. Exact full active j train with a smooth wide partition

Start from the exact short-centered marked product at the true \(q,w,\theta=x_0+ck\); the other active lift is \(\theta-cj\). Fix both actual spectator multiplicative q projections after separating their true real reciprocity phases, as in the [principal spectator](FirstBoxFactoredEllMarkedWideJPrincipalSpectator.md) proof. Both are nonprincipal; on one designated spectator prime use a fixed subset \(\mathfrak X_p\) of at most \(M_0\le A^{.0750}\) of those nonprincipal characters. The menu is independent of q,w,theta, both active prime labels and the opposite spectator label. The right masks \(p\nmid c\) are kept (or imposed automatically by zero extension on that prime's characters).

Use a smooth wide partition at j scales \(J_1\gg A^{.0064}\), \(J_1\ll_*L\) (the smooth transition of size \(O(A^{.0064})\) is covered by the already verified bounded narrow selection on the short-centered representation). Thus no hard first j endpoint creates a false short Fourier transform. As before separate the actual active real tests in \(\theta/(cL), j/J_1\), with per-prime factors and integrable envelopes, then separate the shared dependence on q,w,theta. At a fixed mode the active \(r'\) j-train has a genuine smooth signed weight \(V(j/J_1)\) independent of q,w,theta and moving spectator prime labels; bounded normalized r′ factors may remain. Phase conventions use the same theta for both spectator factors. The other active r-sum is detached pointwise by
\(\sum_r |1_{r\mid\theta}-1/r|\ll_*\!1\) on the true nonzero theta. Retain its actual q-unit gate inside this bounded coefficient at fixed q,w,theta, with no attempt to average that factor as a prime sum. The r=r′ exclusion is corrected below.

At each actual retained active prime \(r'\nmid c\), complete the j passage on its exact congruence. Ordinary Poisson in j gives
\[
 \sum_{j\in\mathbb Z} V(j/J_1)
      (1_{r'\mid\theta-cj}-1/r')
 =\frac{J_1}{r'}\sum_{\ell:\ r'\nmid\ell}
       \widehat V(J_1\ell/r')e_{r'}(\ell\theta\bar c).
\]
The integration sign is immaterial to the estimate; with the convention above it is as shown. Crucially the \(1/r'\) subtraction cancels **every** \(\ell\equiv0\bmod r'\) because its own ordinary Poisson has precisely those aliases, including \(\ell=0\). The true digit scale is \(H=S/J_1\), with genuine rapid tails in \(\ell/H\); \(\ell\ne0\), and the remaining \(r'\)-multiples are already excluded, not discarded by an arbitrary weight. On the true effective range \(|\ell|\ll_* H<r'\) there is no other forbidden multiple. The factor \(J_1/S\) is exact with bounded prime weight \(S/r'\). At \(J_1\ge A^{.0064}\), H has a fixed gap below S and this is exactly the bare long-rectangle table of §1. Use \(Z=L\), or \(Z=\max(L,J_1)\) when harmless effective tails give \(J_1>L\); the ratio is a subpower envelope. The theta wave length remains \(T\ll_*C_0 L\) with its true signed tails. No real conversion with large parameter \(L/J_1\) is needed.

## 3. Sparse actual spectator and the full j-train pairing

At one mode the designated spectator's nonprincipal Mellin coefficient at \(\chi\) is a prime Gauss scalar divided by \(p-1\) times a genuinely smooth signed u-character sum of length K. By Dirichlet GRH for that nonprincipal prime character,
\[
                    |b_{p,\chi}|\ll_* \sqrt{K/S}.
\]
This is a **digit** GRH sum with fixed smooth normalized cap; no smooth prime-weight assumption is needed. For \(\theta=0\bmod p\) the nonprincipal projected factor is zero and uses the character zero extension. At fixed actual q,w the designated sparse table is thus \(\sum_{p,\chi\in\mathfrak X_p} b_{p,\chi}\chi(\theta)\bar\chi(q w)\), with the actual q-unit gate automatic. Apply the standard dual Dirichlet large sieve in theta at each q,w, using its Gauss/additive spacing normalization as in [small auxiliary menu](FirstBoxFactoredEllMarkedWideJAuxSparse.md). It has factor \(T+S^2\ll_*T\) since \(T=Q W L\gg S^2\), and coefficient norm \(O_*(M_0 K)\). Therefore the first squared piece is \(O_*(QW T M_0 K)\). The menu is fixed before q,w,theta and opposite prime or digit labels, so enlargement of this **positive** theta norm needs no mask commutation. No upper bound on an originally masked spectral norm on a variable prime tuple is presumed.

For the opposite factor, apply the new bare moment of §1 to the full active train at H and the other spectator's true prime sum at K separately, via Hölder on their product squared. The latter's finite principal subtraction has pointwise \(O_*(K)\) by the genuine nonzero-theta divisor test, so is harmless in its fourth. For both tables \(c=qw\asymp C_0=QW\) has divisor-many preimages, \(c\nmid\theta\) by the original w unit, and \(C_0L\gg S^2\). Their product squared bound, with the exact active \(J_1/S\) front, is
\[
       \ll_* L C_0^2 S K J_1(1+S^2/C_0).
\]
This estimates all Fourier modes of the active j-train, including unrestricted auxiliary order, not just its sparse \(\omega\) projection. Both opposite right prime sums retain their original q gates. Exterior theta,w modes are bounded after separation, and left \(P_w(\theta)\ll_*J_0^2\) on its true support. Taking Cauchy and restoring the original two K fronts gives a ratio to the natural marked squared bound \(Q^2W^2J_0(SK)^2\) at most
\[
       \ll_* J_0\sqrt{M_0 J_1/S}\sqrt{1+b g S/N}
       \ll_* J_0\sqrt{M_0/K}\sqrt{1+b g S/N}.
\]
At \(M_0=A^{.0750}\) the worst squared corner is \(-.00056875\) (volume \(-.00971125\)), as in the independent auxiliary-menu calculation, but with sparse **spectator** menu instead. Any strict tail/truncation loss can be kept below this margin.

## 4. Exact within-color equality subtractions

The preceding factorization temporarily extends the two right prime pairs independently, then subtracts their exact equalities (with the exact overlap once). It never reintroduces a q-multiple of an actual right prime. The two spectator colors in the original construction are the two slots of the same genuine spectator color; the active color is disjoint. Each original within-pair repeat is separable as follows at the unchanged theta,x residue.

For equal active \(r=r'\), since \(r\nmid c\) and \(0<|j|\ll_*L<r\), both hits at \(\theta,\theta-cj\) are impossible together. The absolute centered product summed over the equal prime is \(O_*(1/S)\), by one harmonic times a true divisor or two harmonic factors. After \(K^2\), the same L representatives and \(J_1\) shifts, this is \(O_*(K^2 L J_1/S)\). The opposite spectator sum is pointwise \(O_*(S)\); the menu spectator at most \(O_*(M_0\sqrt{SK})\) by the individual \(b_{p,\chi}\) bound. Thus this restoration ratio to the natural squared bound is \(\ll_* (J_1/L) M_0 \sqrt S/K^{3/2}\). At .0750 it is at most \(A^{.0000275+o(1)}\), still strictly small after the original linear normalization.

For equal spectators \(p=p'\), the menu table is pointwise \(O_*(M_0\sqrt{K/S})\) per prime, while the summed true other nonprincipal slots are \(O_*(S)\) by the bare one-digit prime-divisor estimate. Keep the exact p unit gates (both factors vanish on the bad orbital inputs). The active absolute envelope is \(O_*(K^2 L J_1)\). Hence the equal-spectator ratio is \(\ll_* (L J_1/S)M_0\sqrt{K/S}\le A^{.001275+o(1)}\). The intersection is bounded by either compatible correction estimate. In both calculations the left mass is its genuine \(O_*(Q^2W^2J_0)\) by Parseval over the unchanged x fibers, and the real theta representatives are counted only in the stated L factors. No zero theta or erroneously independent representative shift is used.

Even with the larger repeat bound, restoring the actual unmarked #516 comparison gives worst linear exponent \(-.008700+.001275/2=-.0080625\), leaving ample strict margin. This pays the full genuine wide auxiliary spectrum only on the stated sparse spectator menu. A dense menu in both spectator groups is outside this result; neither unrestricted q-dilation nor a general many-character bound follows.