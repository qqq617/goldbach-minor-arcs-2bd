# #478 clean same-cusp holomorphic chart: actual shared modulus primes and genuinely small nonleading kernels

Continue exactly the [paid clean holomorphic same-cusp chart](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-high-x.md). Thus retain its full original spectral restorations, fixed true \(e=d=\delta=b=1\), original unit physical b and formal \(d_{\rm phys}=E=1\)/trivial terminal/no auxiliary, natural original ν and Θ and natural true dual \(V^\vee\asymp_*L/G\), the actual \(h,\ell\) mode and all original signs. This is only a property of that **full restored same-cusp** holomorphic series, not of an old/new spectral projector under a geometric mask. Write \(L=DP=BC\), \(q=L u\), \(U=J_0/G\), \(u\asymp Y\), and new \(X\asymp U/Y\). The two independent statements are:
1. All actual \(u\) with \((u,L)>1\) pay, including the literal weight-two kernel and its leading part at small X.
2. Independently, at \(X\le A^{-.002000}\) all weights \(\kappa\ge4\) and the literal weight-two nonleading difference \(J_1(x)-x/2\) pay, over all \(u\). The **entire** weight-two leading \(x/2\) series of this small-X cut is retained on \((u,L)=1\), with its original signs, real weights, and arithmetic. No ordinary all-coprime transition estimate is asserted.

## 1. Exact starting comparison and all-argument arch

Use the original reciprocal-modulus factor, four signed integer Poissons, the pointwise \(k=0\) removal and the literal integral of the preceding proof. In particular the outside factor is \(G/J_0\); before prime averaging, at fixed u and retained indices the prefactor is
\[
                  \frac{V^\vee T}{G S\,L u}\asymp \frac{S^2}{G^2 u}.
\]
The actual transverse weights are \(w(\sigma_0 k/G)\), \(\mathcal W(j/S)\) with true \(k\ne0\), \(|k|\ll_*G,\ |j|\ll_* S\). No j=0 deletion. Set \(M_X=\max(1,X)\). Smooth integration by parts in the original positive \((\nu'/V^\vee,\theta/T)\) integral gives, up to arbitrarily small subpower allowances, the necessary \(|H|\ll G Y M_X,\ |J'|\ll S Y M_X\) and hence \(|J|\ll_* S Y M_X\). At \(X\ge1\) the actual large-argument ratio/radial argument gives bound \(O_*(X^{-1})\) on its surviving integral. For bounded X this means \(O_*(1)\); if \(\kappa^2\) is not below a subpower X, the trivial bound covers the same \(O_*(X^{-1})\) allowance with the original weight tail. At \(0<X\le1\), the literal power series on the fixed normalized compact box gives \(O_*(X)\) for every \(\kappa\ge2\), \(O_*(X^3)\) for \(\kappa\ge4\), and \(O_*(X^3)\) for \(J_1(x)-x/2\). These estimates remain true after the fixed derivative operations in the compact variables needed for the cap; the \(\kappa\)-factors are summable with the original holomorphic test. In the last assertion the **exact** \(x\) is \(4\pi X_q\sqrt{vw}\) in the preceding integral, not a frozen dyadic constant.

For tail bookkeeping truncate u once at a sufficiently large fixed polynomial height. In the original same-cusp series on the true compact \(V^\vee,T\) dyads, Weil with the simple \(n'\)-bound for the gcd and the small-argument factor \(O_\kappa(U/u)\) make \(\sum_{u>A^C}\) arbitrarily small after choosing a fixed C large enough; the unchanged analytic weights cost only polynomial factors. This also applies to the exact weight-two \(x/2\) piece separately on its small-X range (and to \(J_1-x/2\)), so both subsequent geometric divisions are legitimate. All carried integers used below are now of polynomial height. Original Mellin mode tails, Gaussian/Schwartz frequency tails and spectral tails are controlled at fixed derivative orders as in the preceding proof, not by creating an arbitrary hard mask before Poisson.

## 2. Actual shared u prime, including all zero profiles

Use the exact labels and CRT congruences of the preceding four-coordinate comparison. They hold even if \(u\) shares any primes with L, because \(\gcd(Du,Pu)=\gcd(Bu,Cu)=u\) literally. In particular
\[
     H'=H+uk,\qquad J'=J+uj,\qquad
   r,s,t_1,t_2\mid C_{00},C_{10},C_{01},C_{11}\ \text{respectively},
   \quad C_{ij}=(H_iJ_j-A)/u
\]
where \(H_0=H,H_1=H'\) and \(J_0^{\rm ind}=J,J_1^{\rm ind}=J'\). Fix the first true prime \(p\mid(u,L)\) in the order \((r,s,t_1,t_2)\) and its incident corner. For each specified \(p\sim S\) there are \(O(Y/p)\) choices of \(u\asymp Y\) divisible by p whenever the range is nonempty (the integer \(+1\) is absorbed since \(u\le2Y\) and \(p\mid u\)). Fix u,H,k,j first. The exact unit at its incident \(H_i\) is known from \(H_i\equiv y\) modulo \(Du\) or \(Pu\). Thus the marked condition is the **strong** progression
\[
                 J_j\equiv A\,\overline{H_i}\pmod{p u}.
\]
It is not merely a class mod u and does not divide by p modulo u. The dyadic bound on J, or its translate \(J_j=J+ju\), gives at most \(O_*(1+S M_X/p)=O_*(M_X)\) possibilities including the endpoint. If all four carriers are nonzero, the remaining three true primes are divisor-many after reading the actual three signed integers. In total this zero-free count is
\[
  O_*\left(\sum_{p\sim S}\frac{Y}{p}\cdot (G Y M_X)\cdot G\cdot S\cdot M_X\right)
              =O_*(G^2 S Y^2 M_X^2).
\]
In particular the prime's Y/p density has only canceled the number of specified prime choices. The saving is the extra marked J progression, not two independent uses of the same density.

When a carrier is zero, ignore the shared-u restriction only for this positive count, and factor the literal \(H_i J_j=A\) first (A nonzero, actual signed product). For a single zero one true prime is free, there are \(O(Y)\) u and \(O_*(GS)\) k,j, giving \(O_*(G S^2 Y)\). Two same-column zeros would imply \(u k J_j=0\) and are impossible. Two same-row zeros require \(j=0\), have two free true primes and no j sum, and again give \(O_*(G S^2Y)\). Opposite zeros require \(kj\ne0\) and fixing the product factors and k,j determines u from
\[
   \epsilon_1 kJ_j+\epsilon_2 jH_i+\epsilon_1\epsilon_2 k j u=0
\]
with the orientation signs from the two corners. This gives \(O_*(G S^3)\) with its two truly free primes; no triple zero can occur. The other primes are always recovered from their nonzero carriers. These counts also hold in \(Y\gg U\) (no use of a high-X near-product bound here). On the shared-u shell \(Y\ge cS\) by existence of its marked prime, and \(M_X\ge1\); hence both zero-profile counts are absorbed by \(O_*(G^2 S Y^2 M_X^2)\) with room. This removes no zero carrier by a divisor bound for zero.

Use the genuine four-prime averaging factor \(S^{-4}\), original outside \(G/J_0=1/U\) and the exact integral prefactor above. The shared-u contribution per dyad is
\[
 O_*\!\left(\frac1U\frac{1}{S^4}\frac{S^2}{G^2Y} G^2 S Y^2M_X^2
        \min(X,X^{-1})\right) =
 \begin{cases}
 O_*(S^{-1}),&X\le1,\\
 O_*(S^{-1}),&X\ge1
 \end{cases}
\]
using \(Y/U\asymp1/X\) in both cases. For the literal small-X \(\kappa=2\) leading piece its same \(O(X)\) arch estimate gives the same result. This has native maximum \(1492/10^6-\sigma/2\le -144661/(2\cdot10^6)\) before the arbitrarily small fixed allowances. Prime tuples are only counted under their actual labels and the title is an exact u-mark, not a generic coprime transition claim.

## 3. Independent clean small-X nonleading payment over all u

Now \(u\asymp Y\gg U,\ M_X=1\), and there is no shared-prime assumption. Count actual signed H,J in their ranges \(O_*(G Y)\), \(O_*(S Y)\). For \(HJ-A\ne0\), read u as a divisor of that actual carrier before reading the four primes from their nonzero \(C_{ij}\), with \(O_*(G S)\) k,j choices. This costs \(O_*(G^2 S^2 Y^2)\) for the zero-free count. The same four zero profiles just audited are \(O_*(G S^2Y+G S^3)\), absorbed since \(Y\gg U\gg S\). No unrelated near-product restriction from large X is used. Thus on the \(\kappa\ge4\) kernels and on the exact weight-two difference \(J_1(x)-x/2\) the relative contribution is
\[
 O_*\!\left(\frac1U\frac{S^2}{G^2Y}\frac{1}{S^4}
            G^2 S^2 Y^2 X^3\right)=O_*(X^2).
\]
At \(X\le A^{-.002000}\) the native half and +.001492 give \(-.000508\) before allowances. The full weight-two small-X series has been split **after** the exact same-cusp Petersson reconstruction and its convergent c tail: the remaining kernel is literally \(x/2\) on every such small-X entry, originally paired with \(S_{Lu}(n',A\Theta)\) and the true k/Θ weights. The shared-u part of that retained kernel was proved in §2. No bound is implied for its generic \((u,L)=1\) part, for the central coprime transition, or for other dual frequency dyads.

[Exact shared-prime and normalized corner checker](check_478_uncut_common_two_address_whole_e_same_cusp_shared_u_small_x.py).
