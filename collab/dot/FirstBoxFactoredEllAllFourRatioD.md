# A prescribed cross-role ratio modulo the true \(d\) in the four-distinct short ell covariance

Use the actual short comparison and original digit families of b17735f6/ee8e2f03, or either literal v mask in the annex indexed at ce729707. Write \(j=dp\asymp C=NS\), \(d\sim N\) a true prime, \(p\sim S\) an actual auxiliary integer with \((d,p)=(A,j)=1\), and \(\delta\mid p,\ \delta\le A^{.10}\). Put \(L=FS,\ LP\asymp C,\ Z=C/K,\ V=S/K\). Choose one ordered cross role, denoting its prime in the first pair by \(r\) and that in the second by \(s\). In the actual four-distinct term impose
\[
                         s\equiv \eta_j r \pmod d
\]
for a unit \(\eta_j\) prescribed at each outer witness \(d,p,\delta\), independently of right labels, physical coordinates, the frequencies, and the \(\nu\)-shift. The prescription can differ by witness even when \(j\) is the same. All four primes and all signed b-caps remain the original ones. For this sector the relative bound against \(N^3S^6\) is \(O_\epsilon(A^\epsilon K^{3/2}/N)\). It keeps the **full dual h window** and does not rely on a short h estimate.

## 1. Four-color factorization and the exact grouped norm

Use independent uniform four-coloring of the original prime labels, requiring the four different prescribed role colors and taking \(4^4\) times the expectation. For each coloring the opposite two prime sums are therefore genuine independent color-restricted \(T_i(j,A\bar x)\), with no restriction from the marked pair; every repeated tuple is excluded exactly. Keep all original weights and true \(r\nmid j\) gates. The color restrictions are fixed per slot, not computed from \(x,j\) or from the opposite labels. Thus the unit fourth input #522 applies separately on each color. Write \(U_t(x)=\sum_{i=1}^2|T_{i,t}(j,A\bar x)|\) and zero extend at \((x,j)>1\) (or at a prime slot inadmissible for its level). Let \(\mathcal A_j(x)\) be the sum of squared aggregate opposite-color table magnitudes at x. Then
\[
 \sum_{j,x}\mathcal A_j(x)^2\ll_\epsilon A^\epsilon C^2(SK)^2,\qquad
 \sum_t U_t(x)^2\ll_\epsilon A^\epsilon SK.
\]
Here and below \(j\)-sums retain actual \(d,p\) witnesses. The first estimate uses the unit permutation \(x\mapsto A\bar x\) and the fixed-color #522. The second uses \(\sum_t|T_{i,t}|\ll_\epsilon A^\epsilon S\) by the original single-digit Poisson divisor count, and \(|T_{i,t}|\ll K\). Replacing selected-color \(U\)-values by their full positive \(U_t\) later only enlarges positive bounds.

On each actual IE multiple \(k\mid v\), \(q=j/k\), use \(v=k n\) and the exact latter annex: the \(s\)-shift sum (the shift label is not the prime \(s\)) supplies \(\delta\mid h\), and the residue orbit is \(x'=x+h+\ell q\bmod j\) with \(\ell\bmod k\) and weight \(\delta L\widehat W(Lh/j)/k\). This holds even if \(k\) does not divide the shift \(s j/\delta\). For no v-mask, \(k=1\); for the literal double-active mask the usual four IE terms apply, and for the literal unit mask the terms have coefficients \(\mu(k)\). The absolute Schwartz tail beyond \(|h|\ll PA^\eta\) is negligible after this exact identity. AM–GM on the two aggregate opposite factors, then reversal \((x,h,\ell)\mapsto(x+h+\ell q,-h,-\ell)\), bounds the signed contribution at fixed colors by \(\delta L\) times two positive forms \(\sum_{j,x}\mathcal A_j(x) W_{\eta,k}(j,x)\) summed over allowed k, with the second form using the inverse prescription \(\eta_j^{-1}\) and reversed roles. Use a symmetric h-window, and use the same estimate for each form. In the ensuing positive bound write
\[
 W_{\eta,k}(j,x)=\sum_r U_r(x)\frac1k
         \sum_{\substack{|h|\ll PA^\eta\\ \delta\mid h}}\ 
           \sum_{\ell\bmod k}\sum_{\substack{s\\s\equiv\eta_j r\ (d)}}
                U_s(x+h+\ell q).
\]
It is important that this reversal does not preserve \(\eta_j\) unless it is self-inverse.

Put \(B_0=1+S/N\). Cauchy over the divisor-many k, then over r with \(\sum_r U_r^2\ll_\epsilon A^\epsilon SK\), reduces the \(W^2\) estimate to the square of the three inner sums for each r. Each d-residue contains \(O(B_0)\) eligible r. Regroup r by its image \(\eta_j r\bmod d\) **before** opening this square. Once the square is open the two neighbor primes satisfy \(s\equiv s'\pmod d\), independently of \(\eta_j\). One may sum over all residue classes in this positive step. Complete the x-sum positively, translate by the first \(h+\ell q\), and take \(\alpha=h'-h\), \(m=\ell'-\ell\bmod k\). Each \(\alpha\) has \(O_\epsilon(A^\epsilon P/\delta)\) witnesses (\(\delta\ll P\)), and each m has exactly k witnesses, so the weight is \(1/k\), not 1. Hence
\[
 \sum_{j,x}\Big(\sum_k W_{\eta,k}(j,x)\Big)^2
 \ll_\epsilon A^\epsilon SK B_0(P/\delta)
   \sum_{j,k}\frac1k
   \sum_{\substack{|\alpha|\ll PA^\eta\\\delta\mid\alpha}}
   \sum_{\substack{s,s'\\s\equiv s'\ (d)}}\sum_{x,m\bmod k}
       U_s(x)U_{s'}(x+\alpha+m q).
\]
Here \(x\) runs over all residues modulo j; only the two displayed physical unit coordinates are kept by zero padding. Extending positive sums here introduces possible \(s=s'\) and is intentional, not a restriction on the original signed four-distinct sector.

## 2. The exact two-lift count

Poisson on the two original b-digits in this last bound has weight \(K^2\) and signed physical lifts \(z,z'\) of size \(\ll Z A^\eta\). Their hats and Schwartz tails are bounded absolutely only in this positive comparison. At the original units,
\[
 X=s z,\quad Y=s'z',\quad
 x\equiv A/X,\ x'\equiv A/Y\bmod j,\qquad
 D=A(X-Y)-\alpha XY .
\]
Both X and Y are nonzero as integers; every inverse is at a true unit. The orbit condition is exactly \(q\mid D\), with exactly one m modulo k if it holds. No role inversion or conjugation changes these lifted congruences. It suffices to bound the weighted total number of lifts by
\[
 O_\epsilon\!\left(A^\epsilon\, B_0 S
        \left[(P/\delta)Z^2+(P/\delta)(C/\delta)+(C/\delta)Z\right]\right).
\]
For \(s=s'\) this is the weighted same-prime count in the literal annex, with no \(B_0\) needed. For \(s\ne s'\) the following cases are exhaustive.

* **\(D\ne0,\ d\mid q\).** Put \(\Delta=A(z-z')-\alpha s z z'\). From \(s'\equiv s\bmod d\), \(D\equiv s\Delta\bmod d\), so \(d\mid\Delta\). If \(\Delta\ne0\), fix \(s,\alpha,z,z'\). Recover d as a divisor, and choose \(s'\) in its true d-class with \(O(B_0)\) possibilities. Now recover q from \(D\ne0\), and \(k\) costs only \(\sum_{k\asymp C/q}1/k\ll1\), including the smallest nonempty endpoint. This gives \(S(P/\delta)Z^2 B_0\) at subpower cost. If \(\Delta=0,\ \alpha\ne0\), then \((s\alpha z+A)(s\alpha z'-A)=-A^2\) gives divisor-many lifts for fixed \(s,\alpha\). Restore \(O(N)\) d, then \(O(B_0)\) \(s'\) at the actual d; again recover q from \(D\ne0\) and use the harmonic k count. The total \(S(P/\delta)N B_0\) is smaller since \(N\ll Z^2\). If \(\Delta=\alpha=0\), one has \(z=z'\). Choose \(s,s',z\), then \(d\mid s-s'\ne0\) at divisor cost, and recover q from \(D\ne0\). The bound \(S^2 Z\) is smaller than the main count since \(S\delta/(B_0PZ)\ll F\delta/Z\).
* **\(D\ne0,\ d\nmid q\).** As \(j=dp\) and \((d,p)=1\), \(d\mid k\). Choose \(s,s',\alpha,z,z'\), recover \(d\mid s-s'\ne0\) and \(q\mid D\), both at divisor cost. At fixed d,q the relevant \(k\) contribute \(\sum_{k\asymp C/q,\ d\mid k}1/k\ll 1/d\), by writing \(k=d k_0\), including a bounded nonempty endpoint. Thus \(S^2(P/\delta)Z^2/N\ll S B_0(P/\delta)Z^2\). This harmonic factor, not a generic density for d-residues, pays when the orbit has lost its d-lock.
* **\(D=0,\ \alpha\ne0\).** At fixed signed \(\alpha\), use \((\alpha X+A)(\alpha Y-A)=-A^2\), recovering X,Y and then \(s,s',z,z'\) divisor-wise from the nonzero X,Y. Restore \(O(C/\delta)\) actual levels with witnesses (keep \(\delta\mid p\)); \(\sum_{k\mid j}1/k\ll_\epsilon A^\epsilon\). Each residue orbit is still unique. This is smaller than the displayed second term and does not impose \(d\mid q\).
* **\(D=\alpha=0\).** Now \(X=Y\), and \(s s'\mid X\) as distinct actual right primes. At fixed actual d choose \(s\) and \(O(B_0)\) \(s'\) in its d-class, then \(O_\epsilon(A^\epsilon Z/S)\) signed common multipliers (\(Z/S=N/K\gg1\)). Use \(O(C/\delta)\) actual total d,p before those choices, with the same divisor k sum. This costs \((C/\delta) B_0 Z\); the orbit is actually \(m=0\). This bound uses both the distinctness in this branch and the unchanged true \(\delta\mid p\).

These are absolute counts on the **grouped W-square**, not an assertion that an arbitrary further mask can be moved across the factorization. All recoveries are from nonzero polynomial-size integers; all lift and h signs are retained. Reinserting \(K^2\), the first section gives
\[
 \sum_{j,x}\Big(\sum_k W_{\eta,k}\Big)^2
 \ll_\epsilon A^\epsilon B_0^2 C^2 S^2 K(P/\delta)^2
                     \left(1+\frac{K^2}{C\delta}+\frac KP\right).
\]
With the opposite #522 and prefactor \(\delta L\), the claimed ratio is \(B_0K^{3/2}/S\ll K^{3/2}/N\). The worst exponent is \(-.0609475\). The dropped factors \(K^2/C\) and \(K/P\) have maxima \(-.284765,-.109580\); \(N/Z^2\) and \(F\delta/Z\) have maxima \(-.584950,-.309765\) at the stated \(\delta\) bound.

## 3. Exactly permitted finite families

One may prescribe up to \(A^{.0608}\) units at every outer witness, independently of the two right pairs and coordinates. Deduplicate and enumerate them at that witness (zero-pad inactive enumeration indices). For the **same designated cross role** the resulting ratios are disjoint in every original term, because r is a unit modulo d; summing the individual bounds gives a strict exponent \(-.0001475\) before subpower losses. For example take all unit residues \(a/b\bmod d\) of nonzero signed integers \(|a|,|b|\le A^{.0304}\), with the constant endpoint counts harmless. The prescription must precede all right sums and the h-window. No ratio depending on h, x, or other right labels, and no union over different roles with unchecked intersections, is claimed. This sector does not settle generic large quotient ratios or dense all-four covariance and is independent of the small determinant, short h, and weighted shift-energy comparisons.

[Exact witness and corner checker](check_first_box_ell_allfour_ratio_d.py).
