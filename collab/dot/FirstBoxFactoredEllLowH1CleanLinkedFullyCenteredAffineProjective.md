# Affine projective Poisson on the native fused all-unit two-packet source

This is an **exact transform, not a bound**. Scope: the [fully centered all-distinct two-packet constant interface](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredTwoPacket.md) with literal \(s=\kappa=1\), all true right labels units at the fused signed \(B_*\), and \((B_*,d)=1\). No moment estimate is imported. In particular no assertion is made for integral dual slopes or on shifted digit tables in an unverified moment theorem.

Write \(B=B_*\), \(M=q p_a p_1p_2=qP\), and \(w_0=C\nu\bmod d,\ 0\le w_0<d\), with \(C=A'h\overline{be z_{\rm L}}\) in the actual source. The exact shared residue in the two-packet interface may be written by additive orthogonality modulo \(|B|\). Together with its **actual** \(d\)-phase it gives the single complete clock
\[
 \frac1{|B|}\sum_{t\bmod |B|}
      e_{dB}\!\left((d t+w_0)
       \left(\rho\overline q-\sum_i k_i\overline{p_i}\right)\right).
 \tag{1}
\]
Indeed \(dt+w_0\) runs through the full residue modulo \(B\) as t runs over the actual complete |B| line, and is fixed \(w_0\) modulo d. CRT gives the exact two-packet condition and its signed d-phase, for either sign of B, without any independent x or q enlargement. Bars inside (1) are inverses at \(dB\). The exterior scalars \(dP/E\) from cofactor fusion and \(P/X\) from the v-Poisson cancel with \(X/P\) exactly as in the source; only the displayed clock factor \(1/|B|\) is newly written here.

Relative angle inclusion–exclusion can use true Fourier twists, so the active \(k_i\)'s stay in their original possibly shifted smooth windows and are nonzero modulo their primes. The anchor digit \(\rho\) remains in its **actual right-translated** K window from the compact annulus, represented using the bounded \(s_L,s_R\) modes of the two-packet identity. In this note split exact \(\rho\bmod q\) zero and nonzero. Only the **nonzero** part is the four-character projective product below. No centered short \(\rho\) cap at zero is inserted.

## 1. Exact affine phase with no residual modular real shift

Use the periodic t line in (1) with the smooth periodizer
\[
                     \omega\!\left(\frac{t+w_0/d}{B}\right).
\]
It gives exactly the same complete t sum, since increments of \(|B|\) change its argument by an integer and \(\sum_{j\in\mathbf Z}\omega(x+j)=1\) for every real x. **The \(w_0/d\) offset here is essential** to keeping the true real coordinate in the next step. Set \(y=t+w_0/d\). Per true right prime, additive reciprocity gives
\[
 e_{dB}((d t+w_0)\lambda\overline p)
   = e_p(-(d t+w_0)\lambda\overline{dB})\,
                      e\!\left(\frac{y\,\lambda}{Bp}\right)
\]
with the actual orientation \(\lambda=\rho\) or \(-k_i\). The real product depends on \(y/B\) and the true \(\mathcal F=\rho/q-\sum k_i/p_i\), with \(\mathcal F\) in the actual \(\asymp K/S\) signed annulus (up to the fixed magnitude constants). It is smooth in the normalized y-coordinate, not a multiplier of any prime label. All original real factors can be separated with the same true smooth \((s_L,s_R)\) modes and normalized \(B/E,y/E\) modes, leaving a common signed smooth weight \(W(B/E,y/E)\) at each mode. The exact factor \(E/|B|\) is included in that smooth weight; its outside \(1/E\) is retained. The weight and the split packet coefficients then have **no dependence on the finite representative \(w_0\)** except through the explicitly displayed affine y coordinate. Original d- or \(\nu\)-real caps can stay in their original outer modes; this does not assert the same after an arbitrary \((B,\nu)\) mask.

At \(p=q\) or \(p=p_i\), define \(f_p(x,z)\) on the projective line by \(e_p(-\lambda z\bar x)\) for \(p\nmid x\) and 0 at infinity. Here in this part \(p\nmid\lambda\) holds for all four labels, including the genuine q digit. Extend it by zero on the zero vector mod p. This is exactly the primitive local component: its finite slopes have mean zero and its infinite value vanishes. Its radial multiplicative units act trivially. Put \(f_M=\prod_{p\mid M}f_p\), with the original packet coefficients outside at fixed digit labels. Thus (1), after real separation, has a true affine lattice expression with finite factor \(f_M(d B,d t+w_0)\); its intrinsic zero outside the finite p-lines **enforces the actual right B units**. No independent prime averaging or smoothing has been performed.

Open the remaining exact \((B,d)=1\) by \(\eta\mid d,\ B=\eta b_1\) with \(\mu(\eta)\). For every such \(\eta\), \(d,\eta\) are units at all primes of M. The finite normalized (forward) Fourier transform at \((A',C')\) of \(f_M(d\eta b_1,d t+w_0)\) at modulus M is
\[
 \widehat K_M(A',C')
       =\frac1M\,e_M(C' w_0\bar d)\, f_M(-\eta C',A').
 \tag{2}
\]
For explicit signs, put \(x=d\eta b_1,\ z=d t+w_0\). The forward exponent \(-A'b_1-C't\) becomes \(C'w_0\bar d-A'\overline{d\eta}x-C'\bar d z\). The remaining phase is the symplectic character \(\det((-C'\bar d,A'\overline{d\eta}),(x,z))\) with convention \(\det(v,u)=v_1u_2-v_2u_1\). The exact finite identity at the product of true primes gives M times \(f_M\) of this symplectic vector, by direct prime additive orthogonality (equivalently pinned #571(1)); multiplication of both coordinates by the unit \(d\eta\) gives \((-\eta C',A')\). Combined with normalization \(M^{-2}\) this proves (2), including its factor \(1/M\), not \(1/M^2\). The lattice sample after real separation still weights \(W(\eta b_1/E,(t+w_0/d)/E)\). Ordinary 2D Poisson, writing the signed integer dual as the character numerator minus the corresponding multiple of M in each coordinate, therefore provides the exact arch and scalar
\[
            \frac{E^2}{\eta M}
       \widehat W\!\left(-\frac{E A'}{\eta M},-\frac{E C'}{M}\right)
                    e\!\left(-\frac{C'w_0}{dM}\right)
                    e_M(C'w_0\bar d)\,
                    f_M(-\eta C',A').
 \tag{3}
\]
The already extracted \(1/E\) is outside (3); the arch scales \(A'\asymp_* \eta M/E,\ C'\asymp_* M/E\) are upper apertures, not assertions of lower support. The real translation factor in (3) and the finite affine shift combine **exactly**:
\[
       e_M(C'w_0\bar d)\,
                    e\!\left(-\frac{C'w_0}{dM}\right)
                         =e_d(-C'w_0\overline M).
 \tag{4}
\]
This is integer additive reciprocity at actual units \((d,M)=1\), so **no small residual real \(w_0/d\) factor** is being passed through the later \(\nu\)-Poisson or silently majorized inside a signed sum. A periodizer in \(t/B\) without the \(w_0/d\) shift would not give (4) in this manner.

## 2. Which axes remain

The output is zero whenever any true right prime divides \(C'\): its first coordinate is then on infinity (or zero), where the relevant \(f_p\) was exactly zero and \(\eta\) is a p-unit. In particular \(C'=0\) is absent. The **zero slope** \(A'=0\) and general integral slopes \(A'\in\eta C'\mathbf Z\), however, are not excluded by (2). They are genuine finite rows, and using a moment theorem that excludes them without a separate calculation would be invalid.

At \(\rho\equiv0\bmod q\) the original q factor is only the real q-digit coefficient and \(1_{q\nmid B}\), not a primitive additive q-component. One can split \(1_{q\nmid B}=1-1_{q\mid B}\) exactly and use modulus \(P=p_a p_1p_2\) for the other three factors; the extra branch replaces \(B=\eta b_1\) by \(B=q\eta b_1\). This is a separate three-prime transform, with the same affine method and changed \(A'\) aperture, not a permitted insertion of a constant q component into the four-prime bound.

For the exact nonzero q-digit part of (3)–(4), the genuine \(C'\) is a unit at \(M\). If using the original signed \(\nu\)-completion at a fixed dual record, its original d-carrier is \(d\mid be z_{\rm L} M\,j\pm A'h C'\), nonzero by any of the surviving real primes in M. But no quantitative bound on the dual moment, on the \(\eta\) family, or on integral directions follows from this carrier alone. The present identity preserves the actual four prime labels and all shifted digit coefficients and leaves those analytic steps expressly open.
