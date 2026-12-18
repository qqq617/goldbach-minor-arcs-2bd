> **Withdrawn as an estimate for the actual signed trace.** The reduction to the same cusp below omits the surviving Atkin–Lehner eigenvalue at the retained level `ℒ`, after peeling the missing prime. These calculations concern only the hypothetical sign-free return and do not control the original `b=1` leading term. Do not use this file to close any sector of that term. The earlier, separately scoped geometric components of the positive Cauchy square are unaffected.

# Signed fixed-index return: nonunit reduced cofactors and all inactive right primes

This is an addendum to 501fdad2, in the same original **linear** \(b=1\) fixed-index return after genuine new-projector restoration. It uses exactly that signed Bessel cap, the actual \(\mathcal L=t s_1s_2\) triple of surviving right primes, and the original physical and synthetic columns. In this return the following disjoint contributions are strict:

1. All three \(\mathcal L\)-primes active, the primitive geometric character has nonprincipal square, and its **reduced** cofactor dyad \(\Sigma\) below has \(\Sigma\ge A^{.0568}\). This includes full nonunit inputs, under Dirichlet GRH.
2. All three active and globally quadratic primitive character, **all** reduced cofactor dyads including nonunit inputs.
3. At least one true \(\mathcal L\)-prime inactive, **all** reduced cofactor dyads and input strata.

The h-cut below is on the exact expanded Gauss coefficient, with both named g divisors. It is not an extension of the old physical cut \(s\asymp S_0\) to arbitrary nonunits, nor a transfer to the old positive moving square. The three-active, nonquadratic, shorter **reduced** cofactor and \(b>1\) remain open.

## 1. Exact full-input expansion, including overlap

Fix the same dyad and separated mode of 501fdad2. The signed arguments are \(A'>0\) and \(y=\varsigma n'R\), where \(R,n'>0,\ \varsigma\in\{\pm1\}\). Both actual arguments are units at \(\mathcal L\). Its exact geometric modulus obeys
\[
   c/\mathcal L\ll_* N/\sqrt S<\min_{p\mid\mathcal L}p .
\]
Thus every \(\mathcal L\)-prime occurs only to exponent one in c. Take a primitive inducing character \(\chi\bmod M\) of a character at c, \(c=M s\), and define \(\mathcal L_0\) as the product of the actual \(\mathcal L\)-primes where it is inactive, \(\mathcal L_a=\mathcal L/\mathcal L_0\). Precisely \(M=\mathcal L_a w\) with \((w,\mathcal L)=1,\ \mathcal L_0\mid s\). Empty products are one. No squarefreeness of w or of the original s is assumed. The full-input Gauss formula is
\[
    G_c(u,\chi)=\tau_M(\chi)
        \sum_{\substack{g\mid s\\g\mid u}}
              g\mu(s/g)\chi(s/g)\overline\chi(u/g).
\]
Indeed expand the extra s-unit gate by \(d\mid s,\ d\mid x\) in the defining Gauss sum. If d is not M-unit then \(\chi(d)=0\). Otherwise \(x=d v\), and completing \(v\bmod Ms/d\) first along shifts by M forces \(g=s/d\mid u\) and leaves the stated primitive Gauss. The formula holds also for signed u, \(M=1\), and for \((s,M)>1\). Use the exact Mellin identity \(S_c(A',y)=\varphi(c)^{-1}\sum_\chi G_c(A',\chi)G_c(y,\chi)\); there is no conjugation of the second Gauss term, so the cofactor character really is \(\chi^2\).

In an actual pair of summands write
\[
  g_0\mid A',\quad g_1\mid n'R,\quad g_0,g_1\mid s,\qquad
  g=(g_0,g_1),\quad g_0=g a,\ \ g_1=g b_1,\qquad
  D=[g_0,g_1]=g a b_1,\qquad s=D\,\mathcal L_0 h .
\]
Here \((a,b_1)=1\). In particular **no prime of \(\mathcal L\) enters either \(g_i\)**, since both inputs are true \(\mathcal L\)-units. The inactive factor \(\mathcal L_0\) is prime to h and D and \(h\) in the nonzero Gauss term is prime to M. The following identities are then exact:
\[
\begin{gathered}
  \mu(s/g_0)\mu(s/g_1)=
  \mu(D/g_0)\mu(D/g_1)\mu^2(h)
                   1_{(h,ab_1\mathcal L_0)=1},\\
  \chi(s/g_0)\chi(s/g_1)=\chi(a b_1\mathcal L_0^2)\chi^2(h),\\
  \frac{g_0g_1}{s\varphi(s)}
    =\frac{1}{a b_1\,\mathcal L_0\varphi(\mathcal L_0)}
       \frac{D}{\varphi(D)}
       \frac{1}{h\varphi(h)}
       \prod_{p\mid(D,h)}(1-p^{-1}),\\
  \frac{\varphi((M,s))}{(M,s)}=\frac{\varphi((M,D))}{(M,D)}.
\end{gathered}
\]
For the first identity the two fixed ratios are \(b_1,a\); they are prime to \(\mathcal L_0\), which is squarefree. Overlap of h with D from equal prime valuations in the two \(g_i\) is allowed. If \(p\mid M\) shares \(D\), nonzero terms require equality of the two g-valuations there and the entire corresponding s-power in each \(g_i\), as directly encoded by \(\chi(a b_1\mathcal L_0^2)\) and \((h,M)=1\). The reduced arguments \(A'/g_0\), \(y/g_1\) must be M-units, exactly as expressed by the two character factors. None of \((g_i,M)=1\) or \((h,D)=1\) is imposed artificially. The ratios \(D/\varphi(D)\) and the fixed-intersection Euler factor are uniformly bounded by subpower; the h-dependent Euler correction is retained for the signed h-sum.

Including the actual geometric \(1/c\), the remaining outside Gauss factor is \(\tau_M(\chi)^2/(M\varphi(M))\), of absolute size \(\ll_*1/(\mathcal L_a W)\) on \(w\asymp W\). This uses \(\varphi(Ms)=\varphi(M)\varphi(s)(M,s)/\varphi((M,s))\), so no extra power of \(M,w,D\), or \(\mathcal L_0\) is gained by normalization. The fixed factors depending on \(M,D,\chi\) have absolute value \(\ll_*1\) once
\[
                    (a b_1\,\mathcal L_0\varphi(\mathcal L_0))^{-1}
\]
and the outside \(1/(\mathcal L_a W)\) were extracted. The real modulus is now \(c=\mathcal L w D h\); on complete smooth reduced dyads \(h\asymp\Sigma\) one has
\[
          WD\Sigma\ll_* N/\sqrt S,\qquad \Sigma\gg1 .
\]
No hard \(s_0\)-cut dependent on the right summands is needed. For fixed \(D,g_0,g_1\) use the same compact log-mode extraction with this \(h/\Sigma\), \(w/W\), and the actual \(n'/J_*,R/Y\). In particular the projective masks do not differentiate an arithmetic coefficient.

## 2. Allocation, active nonquadratic wedges, and total tag cost

Use the actual \(a_1=(g_1,R)\), \(d_1=g_1/a_1\). Then \(d_1\mid n'\), \(R=a_1 R_0,\ n'=d_1n_0\), and exactly \(n'R/g_1=n_0R_0\); the retained arithmetic right restriction is \((d_1,R_0)=1\), independent of h and of the character. Either \(a_1\) or \(d_1\) may share the inducing conductor, with no invalid scalar division of character values. The right norm is the actual restricted \(\|g_{\mathcal L}1_{(g_1,R)=a_1}\|_2\) before harmless upper bounds; its aperture in \(R_0\) is \(Y/a_1\). Fixed A-supported Möbius labels on n only change its progression by a true lcm as in 501fdad2. No artificial \(R=0\) or \(n'=0\) is introduced.

For all three active, \(\mathcal L_0=1\). If \(\chi^2\) is nonprincipal, apply Dirichlet GRH to the **reduced** h-dyad in \(\mu^2(h)\chi^2(h)/(h\varphi(h))\), with the exact coprimality \((h,a b_1\mathcal L_0)=1\), M-unit behavior, and Euler correction \(\prod_{p\mid(D,h)}(1-p^{-1})\). This is the same smooth Euler proof as 501fdad2 but with a fixed finite local change at primes dividing D (relative to the generic Euler factor the changes are \(1+O(p^{-1-\Re z}+p^{-2\Re z})\) on the same line, with the actual missing factors at forbidden primes instead). Keep the true divisor/character factors depending on \(\chi,w,A'/g_0\) fixed while averaging h. The bound is \(\ll_*\Sigma^{-3/2}\) and uniform in the separated Mellin modes. No cancellation of an arbitrary twisted sequence replaces this GRH sum.

The primitive \(\chi\) is nonprincipal, so the n-sum costs \(\ll_*\sqrt{J_*/d_1}\) with its original inherited smooth cap. The actual right primitive character sum then uses common \(\mathcal L\), spacing \(\gg1/(\mathcal L W^2)\), and argument length \(Y/a_1\); its linear absolute aggregate is \(\ll_*(W+\sqrt{Y/(\mathcal L a_1)})\|g_{\mathcal L}1_{(g_1,R)=a_1}\|_2\) after the above outside normalized Gauss factors. This is the same Cauchy over the primitive family as 501fdad2, taken **after** the h-average. Bound \(d_1,a_1\ge1\) in these saving factors. For the final divisor labels, \(g_0\mid A'\) and \(g\mid g_0\) have subpower possibilities, and \(a=g_0/g\) is then fixed. The sum of \(1/b_1\) is harmonic over the actual polynomial \(b_1=g_1/g\) bounds; for each there are divisor-many \(a_1\mid g_1\). All dyadic choices add at most another subpower loss. Thus the same signed bound is obtained:
\[
         \ll_* \sqrt{J_*}\|g_{\mathcal L}\|_2
              \Sigma^{-3/2}\bigl(W+\sqrt{Y/\mathcal L}\bigr).
\]
Here the cap \(a_1\mid R\) was used only as stated; no count based on a fake progression of q was needed. The same true synthetic per-\(D_X\) bound \(\sqrt{J/D_X}\|g_{\mathcal L,D_X}\|_2\ll_*\sqrt{JE_{\mathcal L}}/D_X\) gives harmonic summation; it does not use the physical q-divisor identity. Since \(W\Sigma\ll_*N/\sqrt S\), the complete reduced dyads \(\Sigma\ge A^{.0568}\) have exactly the already audited normalized exponents \(-.005725,-.012465\). The former has strict margin .000325 against \(-.0054\).

## 3. All-active quadratic and inactive-level branches, including nonunits

For the all-active globally quadratic \(\chi\), use the actual sparse primitive family at every w as in 501fdad2: one \(\mathcal L\)-part and \(O_*(1)\) quadratic w-characters even at the true 2-part. Bound the h-weight absolutely by \(O_*(\Sigma^{-1})\); the unsigned tag sum \(1/(ab_1)\) is exactly the same harmonic sum as above. The n-sum costs \(O(J_*)\), and the packed right linear \(\ell^1\) costs at most \(\sqrt Y\|g_{\mathcal L}\|_2\) (shorter \(Y/a_1\) on restricted caps is allowed but not needed). The genuine fixed-level bound \(\ll_* J_*\sqrt Y\|g_{\mathcal L}\|_2/(\mathcal L\Sigma)\) is uniform in **all** h-dyads, with no quadratic average and no synthetic physical-support substitution. It has relative exponent at most \(-z-\sigma/2+(\log_A K)/2\le-.363725\); this statement now includes nonunit inputs in this different linear chart.

For inactive-level branches, fix the actual subset \(\mathcal L_0\) of \(j\ge1\) missing right primes. This exact disjoint finite choice includes \(\mathcal L_a=1,w=1\), the primitive trivial character case, so do not invoke n-GRH or h-GRH. Bound the n-sum by \(O(J_*)\) and the h-sum by \(O_*(\Sigma^{-1})\), with all the same divisor labels and actual units. Apply the ordinary right primitive large sieve at common \(\mathcal L_a\) as above (allowing reduced fraction \(0/1\) for the trivial character). It gives
\[
   \ll_* \frac{J_*\|g_{\mathcal L}\|_2}
                     {\mathcal L_0\varphi(\mathcal L_0)\,\Sigma}
                  \left(W+\sqrt{Y/\mathcal L_a}\right).
\]
The crucial full right-prime factor is \(\mathcal L_0^{-2}\) up to subpower, from both inducing cofactor denominators at the actual inactive primes, not a synthetic sieve loss. There is no generic independent inactive-prime average. For \(j\) inactive primes, \(W\ll_*N/\sqrt S,\ Y/\mathcal L_a\ll_* KS^j\). In the original relative \(C^2(SK)^2\) units the maximum exponent is
\[
   \max\{(1/2-2j)\sigma,\ -z+(1-3j/2)\sigma+(\log_A K)/2\}.
\]
The worst values for \(j=1,2,3\) are respectively \(-.363725,-.813560,-1.263395\). Per-divisor synthetic terms are summable by \(J_*\le J/D_X\), their \(D_X^{-1/2}\) right norm, and only decreasing apertures. Thus the true entire inactive part is strict, including restoration already covered in 501fdad2. The three-active, genuinely nonquadratic h-dyads below the reduced threshold are still open here.

[Exact normalized divisor, finite full Gauss and corner checker](check_first_box_ell_fixed_index_nonunit_cofactor.js).
