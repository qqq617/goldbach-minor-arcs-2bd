# #478 plain I=1 H: true projected radial support and small-argument nonleading terms

Keep the exact reopened narrow [plain I=1 holomorphic comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-holo-wedge.md) (actual \(p=s,\ p\nmid C',\ q=pC'\), real K,V,X and k cutoff \(K_k\), no extra masks on \(\xi,\nu\)). Use the very same cut modulus dyad \(C'\asymp Y\), exact h main and literal h=0, and actual \(a\mid k\) summed at divisor cost. The two different gains below belong to the **true projected Bessel** at that geometric dyad. Neither is a new assumption on the original Kuznetsov test, nor a claim at the ordinary projected transition.

## 1. Radial cutoff at large B, with the actual periods

Write \(L_0=\sqrt{AKV}/(p\sqrt R),\ R=r t_2,\ B=L_0/Y\) as in the reopened comparison. At a fixed actual \(C'\sim Y\) the argument of the projected Bessel in normalized positive coordinates \(x=|\xi|/K,\ y=|\nu|/V\) is \(b\sqrt{xy}\), where
\[
                  b=\frac{4\pi\sqrt{AKV}}{q\sqrt R},\qquad q=pC'.
\]
The two true integer periods are \(r q,\ t_2 q\). In the fixed same-sign holomorphic relative branch, the normalized Fourier phases have coefficients
\(\lambda=2\pi\,(\pm j)K/(r q),\ \mu=2\pi\,(\pm\ell)V/(t_2q)\), with the same choice of reflection sign on both. Both the \(4\pi\) and these two \(2\pi\) factors are required; replacing q by the geodesic scale in either Poisson would give a false carrier center.

Use the ordinary angular Bessel integral, with \(e^{-i(\kappa-1)\theta}\) absorbed into its symbol. In a fixed angular partition near the two nondegenerate stationary points it gives the two \(B^{-1/2}e^{\pm ib\sqrt{xy}}\) branches with fixed derivative symbols bounded polynomially in \(\kappa\), and an arbitrarily small power remainder at large B. Away from those neighborhoods integrate by parts. On the actual compact x,y boxes, if \(|\lambda|\) or \(|\mu|\) is not comparable to B, use the corresponding nonstationary normalized variable. For comparable magnitudes put \(x=u w,\ y=u/w\), with Jacobian \(2u/w\) and phase
\[
                u\bigl(\varepsilon b-\lambda w-\mu/w\bigr).
\]
Both u,w are in positive bounded compact sets. If \(\lambda,\mu\) have opposite signs, the ratio derivative is bounded below in magnitude by a constant times B; there is no ratio stationary term. If their signs agree, the stationary point \(w_*=\sqrt{\mu/\lambda}\) is independent of u, with magnitude of the second derivative \(2u|\mu|/w_*^3\asymp B\). If this point is outside a fixed padded compact ratio window, use first derivatives; inside that padding run stationary phase on a fixed smooth chart, allowing the weight to vanish at the critical point when it is outside its true support. This is uniform in both signs of \(\lambda,\mu\) and both Bessel signs.

In the stationary chart use \(\lambda/B,\mu/B\) as compact parameter pair and u in its fixed positive interval. Differentiating the stationary symbols a fixed number of times in u keeps bounded derivatives up to a fixed polynomial in \(\kappa\): the phase at the stationary point has already been factored out, and powers of the Hessian divided by B are uniformly bounded away from zero. Higher symbol terms carry fixed negative powers of B. Equivalently one can use the local smooth Morse change in w (with u only a compact parameter); stationary remainders after N terms and any fixed j u derivatives are \(O((1+\kappa)^{C_{N,j}}B^{-N+j})\) after factoring the leading amplitudes. The original rapid \(\dot\phi(\kappa)\) pays all such polynomial constants, including the actual harmonic factor \(\kappa-1\). In particular retaining \(\kappa\le A^\varepsilon\) suffices with arbitrary fixed power tails, with no assumption \(B\gg\kappa\) at the retained edge. The angular stationary expansion uses fixed angular critical points of \(\sin\theta\) with the order in a smooth amplitude; this is why polynomial \(\kappa\) derivatives are enough.

The remaining radial phase is
\[
             u\bigl(\varepsilon b-2\,\operatorname{sgn}(\lambda)
                                       \sqrt{\lambda\mu}\bigr).
\]
Integrate it by parts arbitrarily often. Including the original angular \(B^{-1/2}\) and ratio \(B^{-1/2}\) gives \(O_*(B^{-1})\) times a rapid tail in that radial coefficient, plus the arbitrarily high-order B remainder. At fixed polynomial high B those tails may be truncated at an arbitrarily small \(A^\varepsilon\) enlargement by increasing the fixed orders first. The surviving signs satisfy \(\varepsilon=\operatorname{sgn}(\lambda)\), and
\[
 \left|b-2\sqrt{\lambda\mu}\right|\ll_*1
       \quad\Longrightarrow\quad
   \left|j\ell-A\right|\ll_* A/B.
\tag{1}
\]
Indeed \(4\lambda\mu=(4\pi)^2 j\ell K V/(r t_2q^2)\), whereas \(b^2=(4\pi)^2 A K V/(R q^2)\), and \(R=r t_2\). On the retained chart \(b\asymp B\) and \(\sqrt{\lambda\mu}\asymp B\); the equivalence is independent of the chosen \(C'\) representative. No rounding of the continuous radial variable u occurs before this stationary calculation. Both j and \(\ell\) are literal nonzero as in the ordinary floor proof.

The full high-B pair volume in that proof was \(\asymp_*A\). Formula (1) replaces it by \(O_*(A/B)\) via integer product/divisor counting, since \(B\ll_* A^{.588}\) even before exploiting \(Y\ge1\) and \(A/B\) is polynomially large. For \(j\ell\ne A\) apply the exact \(C'\mid j\ell-A\) count, all h readbacks and genuine neutral exclusions unchanged. For \(j\ell=A\) there are divisor-many signed pairs and instead \(O(Y)\) real moduli, but \(Y\asymp L_0/B\ll_*A^{.588}/B\), safely below the very same pair bound. This also covers the literal h=0 subtraction, which never uses a p z-lock. All tails in this estimate are harmless on a polynomial B window by fixed derivative orders and polynomial crude bounds on the finite arithmetic ranges. The far \(C'\) tail was already cut by absolute Weil before this localization.

Consequently the actual plain I=1 H dyad with \(B\ge A^{.000500}\) has bound
\[
                  O_*\bigl((K_k/G)\,Z^2/B\bigr)
\]
and worst exponent \(-.000500\) on the genuine natural uncut left/right apertures at \(K_k\ll_*G\), before the small fixed losses. This is a high **projected-argument** bound, not a high original \(Z\) assertion.

## 2. Low B: literal higher orders, not the κ2 leading term

At \(0<B\le1\), keep the same full cutoff before opening the exact original holomorphic sum. For \(\kappa\ge4\) the actual projected \(J_{\kappa-1}(b\sqrt{xy})\) has amplitude \(O_*(B^3)\) and all fixed normalized derivatives with summable polynomial order factors, by its power series and compact boxes. At \(\kappa=2\) make the **exact** geometric split
\[
                     J_1(b\sqrt{xy})
              =\frac{b\sqrt{xy}}2+
                    \left[J_1(b\sqrt{xy})-\frac{b\sqrt{xy}}2\right].
\]
The bracket has the same \(O_*(B^3)\) derivative envelope. In either of these two nonleading parts nothing else changes in the original \(\dot\phi(\kappa)\), Fourier scales, source signs, or old h=0 subtraction. In particular the weight-two leading factor \(b\sqrt{xy}/2\) is **not** replaced by a faster argument or deemed to cancel with h=0. This gives relative bound \(O_*((K_k/G)Z^2 B^2)\) for the two nonleading parts, strictly paying them when \(B\le A^{-.000250}\) on the true natural envelopes. The literal κ2 leading part at low B still has exactly the original physical floor unless separately estimated. The near \(B\asymp1\), near all-equalities edge for any genuine retained weight is not bounded by either strict projected window.

[Exact radial center and endpoint check](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_s_full_plain_I1_radial_holo.py).
