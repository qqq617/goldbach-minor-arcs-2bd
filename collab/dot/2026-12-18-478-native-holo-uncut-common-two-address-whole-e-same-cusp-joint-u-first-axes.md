# #478 joint-u completion: the three full first local residue corrections

Keep the exact initial two-Poisson source and the genuine initial restrictions (1) of [the joint-u comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-small-alias.md). This note pays the entire three local u-residue correction arms of its first completion (r-zero, s-zero, both zero), each with the whole true \(\xi\) sum, all exterior modes/weights, and its exact sign. Neither a first \(\xi\)-mask nor any subsequent second \(\nu\)-mask is carried through the argument. The conclusion allows replacing the exact original clean comparison by its **whole both-completed first arm**, at the stated absolute error. It does not estimate that remaining arm's generic frequencies.

## 1. Exact inverse completion with a true shared u

In the parent, Poisson u is performed after the exact additive detector of \((u,A t_1t_2)=1\). At r and s, prior to subtracting the local residue \(u=0\), the completed local sum consists of every \(u\bmod p\) except the pole \(u=-A\overline{N_i}\bmod p\), with the actual local weight
\[
                        e_p(h c_p J/(u+A\overline{N_i})).
\]
Here \(i=0\) at r, \(i=1\) at s, and \(c_p=\overline{C/p}\) with \(C=rs\). The pole is different from 0. Thus the three correction arms in the exact product expansion correspond, after inverting the **full** u Poisson separately in each arm, to \(r\mid u\), \(s\mid u\), or both, with the non-specified p still having only its pole excluded. The additive detector exactly restores \((u,A t_1t_2)=1\) in each case. The kept initial conditions on \(J,N_0,N_1\) in (1) are independent of whether r or s divides u, and remain literal. In particular the two real hats and the original h test are unchanged. Poisson inversion here is over all its signed aliases, with the parent Schwartz tails and fixed real shifts retained until inversion.

To verify these artificial residue terms are the actual corresponding **shared-u** arithmetic source, reconstruct \(H_0=(A+uN_0)/J,\ H_1=H_0+uk\), integer \(J=(N_1-N_0)/k\), and the unique y with
\[
 H_0\equiv y\pmod{D u},\qquad H_1\equiv y\pmod{P u},
 \qquad D=rt_1,\ P=st_2.
\]
Even if \(u\) shares a digit prime, these two moduli have gcd u, lcm Lu, because \((D,P)=1\). They agree modulo u. The actual \((u,A)=1\) gives both H's and J units at u, while \(t_i\mid N_i\) gives the original neutral units. At p=r,s the pole exclusion is exactly the \(H_i\) unit condition since the actual J and \(N_i\) are p-units. Hence y is a unit modulo Lu. The neutral tests give \(J\equiv A\bar y\pmod{B u}\), \(B=t_1t_2\), by combining the two neutral prime congruences at \(t_i u\) (gcd u, including the exact common base). This is the original source relationship, not a new condition at another u modulus.

Write \(b=(J-A\bar y)/u\bmod C\) in the exact first two Poissons. At its digit prime p, use the **strong original** \(H_i\bar y\equiv1\pmod{p u}\). The integer identity
\[
 H_i b \equiv \frac{H_iJ-A}{u}
                 - A\frac{H_i\bar y-1}{u}
         \equiv N_i\pmod p
\]
proves \(b\equiv N_i\bar H_i=J/(u+A\overline{N_i})\pmod p\) even at \(p\mid u\); no division by a p-nonunit u modulo p takes place. At \(u=0\bmod p\) this is exactly \(J N_i/A\), the literal phase from the removed local residue in the parent's expansion. The signs of the three arms are the original inclusion-exclusion signs \(-,-,+\); we bound each independently in absolute value after this witnessed inverse completion.

## 2. Reopen the actual h test and count

The original h-column is all genuine \(h\ne0\) with \(\widehat{\mathcal W}(hS/C)\). Exact Poisson, choosing its sign so \(J'=J+u j\), gives the reflected \(\mathcal W(-j/S)\) on \(j\equiv-b\pmod C\) and the separate literal subtraction \(-\widehat{\mathcal W}(0)\). The four actual integer conditions are
\[
 t_1\mid N_0,\quad t_2\mid N_1,\quad
 r\mid M_0,\quad s\mid M_1,\qquad M_i=(H_i J'-A)/u.
\]
The latter follow from \(J'\equiv A\bar y\pmod{Cu}\) and the corresponding strong \(H_i\) congruence at \(p u\), in both directions. Every initial restriction (1) depends on \(H_i,J,k,u,N_i\), not h, so it remains exactly in this four-variable comparison. No arbitrary frequency selector has been preserved between the two completions. The real arch is \(O_*(\min(1,X))\), with \(|H_i|\ll_*G U_0,\ |J|\ll_*S U_0,\ |k|\ll_*G,\ |j|\ll_*S\) on the same bounded-X dyad, all by the original smooth modes and tails. The j factor is \(C/S\asymp S\) on the positive Poisson term only.

For each arm choose its designated \(p=r\) or \(s\) dividing u (choose one in the both-zero arm). Summing this true prime choice and positive \(u\asymp U_0\) multiples costs \(O(U_0)\), since a nonempty dyad has \(p\ll U_0\). For fixed \(u,H_0,k,j\), the marked digit requires the actual strong progression
\[
                  J'=J+u j\equiv A\,\overline{H_i}\pmod {p u}.
\]
This is a single class in the true \(J\) aperture, of count \(O_*(1)\). When both \(M_i\ne0\), all remaining three primes are recovered at divisor cost from \(N_0,N_1\) and the unmarked digit carrier; \(N_i\ne0\) already from (1). Count \(O_*(G^2 S U_0^2)\) before the original prime average. If one \(M_i=0\), factor the signed nonzero product \(H_i J'=A\) first; then \(u,k,j\) determine both H's and J. Allow one free digit prime \(O(S)\), and recover the other primes via true nonzero carriers. This costs \(O_*(G S^2 U_0)\), absorbed on this natural dyad. Both \(M_i=0\) are impossible since \(k\ne0\) and \(u k J'=0\) would contradict \(H_iJ'=A\ne0\). This directly rederives the relevant shared-u absolute count, including the only possible zero profiles under the initial clean restrictions.

The separate h=0 subtraction has **no** j factor or digit condition. Choose p and its u multiples (total \(O(U_0)\)); the H,k choices cost \(O_*(G^2 U_0)\); J from its actual u-class in length \(O_*(S U_0)\) gives \(O_*(S)\); independently read \(t_1,t_2\) from their nonzero carriers, and allow the other digit prime free \(O(S)\). The count is \(O_*(G^2 U_0^2 S^2)\). No h=0 estimate from a coprime-u chart has been imported.

Before normalized prime average \(S^{-4}\), the literal outside/two-Poisson scalar is \(S/(G^2 U U_0)\). Multiply the positive j count by its additional \(C/S\asymp S\), and use the h=0 count without it. In either case the absolute result is
\[
                     O_*\left(\frac{\min(1,X)U_0}{S U}\right)
                     \ll_* S^{-1}.
\]
This pays each entire local residue correction with the exact original two-Poisson data. It gives no estimate on an arbitrary submask of the inverse-completed ξ series, on a new second-alias mask placed in those correction arms, or on the generic weighted remainder of the both-completed first arm.

[Finite shared-u strong phase and CRT checker](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_first_axes.py).
