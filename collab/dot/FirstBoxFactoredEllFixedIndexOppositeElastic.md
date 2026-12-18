# Elastic true nonquadratic cofactor estimate in the corrected signed Fricke return

This uses the actual \(b=1\) opposite cusp and normalized full-input Gauss expansion of b8b0453e, with the original Fricke sign, modular inverse \(\overline{\mathcal L}\), full nonunit data, and both actual signs. Only \(\chi^2\) nonprincipal is considered. In one whole separated dyad \(w\asymp W,\ h\asymp\Sigma\), retain a genuine set \(\mathscr C\) of primitive \((w,\chi)\) labels of size at most \(O_*(W^2/M)\); \(M\ge1\) is a named positive scale, not an extra conductor factor. The selection may depend on fixed outer \(\mathcal L,A',g_0,g_1\) and dyads, but not on the varying n', R, or h within the signed primitive/Poisson comparison. Write \(D_0=[g_0,g_1]\) in the exact Gauss expansion. Then the named sector is strict if
\[
          D_0\Sigma^{5/2}\sqrt M\ge A^{.142},
            \qquad
          D_0\Sigma^3 M\ge A^{.1566}.
\]
These are simultaneous conditions on the true expanded coefficient labels. They are not a transfer to original h, any old positive square, or a claim about unrestricted broad nonquadratic conductors.

## 1. Keep the two saving factors in their true positions

Use exactly the signed h-average of b8b0453e with its original unit gates, actual s- and D-overlap factors, and primitive nonprincipal square. Its bound \(\Sigma^{-3/2}\) is uniform **after** the fixed smooth log-mode extraction. Keeping the true argument subdivision \(a_1=(g_1,R),\,d_1=g_1/a_1\), the n-GRH costs \(\sqrt{J_*/d_1}\); the right primitive sieve, in \(R_0=R/a_1\), costs \(W^2+Y/a_1\) under the square. This uses only the ordinary additive spacing of the original fractions of denominator \(w\asymp W\); no higher spacing is granted to a sparse family. By Cauchy over precisely \(\mathscr C\), the actual normalized \(\ll_*1/W\) outside Gauss factor now gives
\[
  \sqrt{M}^{-1}\left(W+\sqrt{Y/a_1}\right)
                   \|g_{\mathcal L}1_{(g_1,R)=a_1}\|_2 .
\]
The \(\mathcal L^{-1/2}\) factor is still the real opposite-cusp denominator. Let \(g_0=g a,\ g_1=g b_1,\ D_0=gab_1\). The exact opposite-cusp full-input formula has the tag \(1/(a b_1)\), not a count of the elementary \(s=D_0h\) modes. Consequently the two total factors, besides \(\sqrt{J_*}\|g_\mathcal L\|_2\), are bounded as follows:
\[
\begin{aligned}
  \frac{W}{\sqrt{\mathcal L}\Sigma^{3/2}\sqrt M\ a b_1\sqrt{d_1}}
    &\ll_* \frac{1}{b_1}
           \frac{N}{\sqrt S\,D_0\Sigma^{5/2}\sqrt M},\\
  \frac{\sqrt Y}{\sqrt{\mathcal L}\Sigma^{3/2}\sqrt M\ a b_1
                     \sqrt{d_1 a_1}}
    &\ll_* \frac{1}{b_1}
           \frac{\sqrt K}{\sqrt{D_0}\Sigma^{3/2}\sqrt M}.
\end{aligned}
\]
The first uses the true aperture \(W D_0\Sigma\ll_* NS\). The second uses the actual \(d_1a_1=g_1\), so \(a\sqrt{g_1}=\sqrt{aD_0}\ge\sqrt{D_0}\); no part of the harmonic \(1/b_1\) is charged again. Bound the other factors by the named simultaneous gate after this separation, and sum divisor \(g_0\mid A', g\mid g_0, a_1\mid g_1\) and harmonic \(b_1\). This is legal also when \(D_0\) varies in the expanded Gauss sum, since the pointwise tag inequalities were derived first. Physical \(D_X\) pooling and separately harmonic synthetic terms are exactly the same as in b8b0453e. No physical support claim about the synthetic column is used.

The true normalized envelope contributes \(PS\sqrt J/N^2\), and the two baseline exponents before the two named gate savings are, respectively, at most \(.136275\) and \(.072735\). These follow from the correlated expressions \((q_*-z)/2\) and \(q_*-z+\sigma-1/2\) in the original corner ledger. Thus the two normalized bounds on the stated gate are \(-.005725,-.005565\), both strict against \(-.0054\). The conditions hold throughout any complete smooth selected dyad after harmless fixed multiplicative endpoint changes and subpower costs.

## 2. Three independently valid exact selectors

* With no sparse restriction, \(M=1\). Every actual expanded \(D_0\ge A^{.1566}\) is therefore strict, at **all** reduced h. This \(D_0\) is the true lcm of the two Gauss divisors, not the true A-content selector of an earlier spectral chart.
* Let \(H\ge1\); require the actual modulus w to have an integer \(m\ge H\) with \(m^2\mid w\). In a dyad \(w\asymp W\), the number of such moduli is \(\ll W/H\). Indeed sum the number of multiples of \(m^2\) over \(H\le m\ll\sqrt W\): the \(W/m^2\) series costs \(O(W/H)\) and the integer endpoint contribution \(O(\sqrt W)\) also costs at most that on any nonempty sector. This is a count for **any** such divisor, not one preassigned square or dyadic class. There are at most \(O(W)\) primitive characters per modulus, giving the claimed \(W^2/M\) capacity with \(M=H\). At \(H=A^{.284}\) both parts pay even if \(D_0=\Sigma=1\), and the first bound is \(-.005725\).
* Fix any constant positive integer \(B_*\). Require an actual local factor \(m\ge H\) of the primitive conductor w, consisting of whole coprime prime-power components of w, on which the actual primitive local character has order dividing \(B_*\). For each m this factor has at most \(B_*^{\omega(m)+1}=O_*(1)\) such characters: odd prime-power unit groups are cyclic and the 2-primary unit group has at most two generators. With \(w=m t\) and \((m,t)=1\), the other side contributes at most t characters; over a W-dyad and \(m\ge H\) there are 
\[
          \ll_* \sum_{H\le m\ll W}(W/m)^2\ll_* W^2/H
\]
pairs. Endpoint t bounds are included on nonempty sectors. Count all witnesses m if several occur; this overcounts a positive family only. This is an actual fixed-order restriction on an original primitive local factor, not an assumed conductor shape after a spectral transformation. Again \(H=A^{.284}\) suffices for \(\Sigma\gg1,D_0\ge1\), in particular may include truly nonquadratic local primes. \(B_*\) is fixed, not growing with A.

These examples are independent exact cuts. No extra joint masking with the near-quadratic cancellation in e409dcd5 is needed or asserted. The generic true nonquadratic high response, small reduced h, and small Gauss lcm, when none of these capacity conditions holds, remains open.

[Exact correlated exponent and variable-square-modulus checker](check_first_box_ell_fixed_index_opposite_elastic.js).
