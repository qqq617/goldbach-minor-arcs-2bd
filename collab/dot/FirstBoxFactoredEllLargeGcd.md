# Large actual additive gcd in the shifted factored ell table

This is a **linear sector of the exact shifted ell-dual**, for the genuinely integer smooth \(p\) and the true prime \(d\). It uses the unmasked regular both-active terms of 89999ff9 and the primitive fourth-moment input of 20244d41. On this table the sector
\[
                (v,p)\ge A^{.0054},\qquad v=\nu+s j/\delta
\]
is a negative power relative to \(N^2S^3\), the same linear target. At \(\delta=1\), this is the ordinary gcd of the genuine \(\nu\) with \(p\). At higher tags it is the gcd of the **shifted** frequency, not the unshifted \(\nu\). This is not a physical \(p\)-selector, not a sector of the separately expanded quadratic \(h+h_g\) energy, and does not estimate the small-gcd dense covariance.

## 1. Exact reduction at a true frequency gcd

Keep \(j=dp\), \((d,p)=1\), \((A,j)=1\), \(\delta\mid p\), \(s\bmod\delta\), \(R=rr'\), and \(B=b_r r'-b'_{r'}r\). The right primes are distinct, units at \(j\); the signed nonzero \(b_r,b'_{r'}\) and the two smooth right weights are unchanged. In the genuine Kloosterman sum write \(C=-AB\overline R\bmod j\). For each actual \(v\) put
\[
 a=(v,p),\quad
 a_0=\prod_{\substack{\pi^e\parallel p\\\pi^e\mid a}}\pi^e,\quad
 a_1=a/a_0,\quad J=j/a_0=a_1 j_0,\quad j_0=j/a,\quad w=v/a .
\]
All gcds are of integer representatives, or equivalently of their residues. Both signs of \(v\) are allowed, and \(v=0\) was excluded by the genuine both-active axes. Here \((a_0,J)=1\), and every prime of \(a_1\) divides \(j_0\), because it occurs at a strictly partial prime-power valuation of \(v\) relative to \(p\). No squarefree assumption is made.

CRT at \(a_0,J\) gives \(c_{a_0}(B)\,S_J(v\overline{a_0},C\overline{a_0})\), because \(a_0\mid v\), and the local second coefficient is \(B\) times a unit. At a partial prime power \(\pi^e\parallel J\), suppose \(j_\pi=\operatorname{ord}_\pi(a_1)>0\) but \(b_\pi=\operatorname{ord}_\pi(B)<j_\pi<e\). In that local factor first divide out \(\pi^{b_\pi}\); the reduction of units is onto with fibers of size \(\pi^{b_\pi}\). In modulus \(\pi^{e-b_\pi}\) the first coefficient is divisible by \(\pi\) and the second is a unit. On each last-digit fiber \(x+\pi^{e-b_\pi-1}t\), the inverse is \(x^{-1}-\pi^{e-b_\pi-1}t x^{-2}\) modulo \(\pi^{e-b_\pi}\), so the fiber sum is zero. This applies to \(\pi=2\) too, since \(e-b_\pi\ge2\). Hence the whole original summand vanishes unless \(a_1\mid B\). On this remaining support, reduction of units from \(J=a_1 j_0\) to \(j_0\) has fibers of size \(a_1\), so
\[
 S_j(v,C)=a_1 c_{a_0}(B)
     S_{j_0}\!\left(w,-A(B/a_1)\,\overline{a_0R}\right).
\]
The reduction treats \(a_1\) by actual divisibility and not by taking a nonunit inverse. It does not assume \(B/a_1\) is a unit at \(j_0\). Expand the true Ramanujan factor as \(\sum_{t\mid a_0,\ t\mid B} t\mu(a_0/t)\).

## 2. The right array lifts to full units

For a fixed \(a,t\), let \(F_{a,t}(j_0,x_0)\) on unit \(x_0\bmod j_0\) denote the right summation with \(a_1\mid B,t\mid B\) and the reduced phase \(e_{j_0}(-[A\overline{a_0 x_0}](B/a_1)\bar R)\). Put the function equal to zero at nonunits. It is an exact right-pair table with the old caps; its additive Fourier transform in \(x_0\) supplies the Kloosterman sum above. Choose any representative \(y_0\) of \(A\overline{a_0 x_0}\bmod j_0\). Then, with the gates interpreted as the corresponding restricted phase,
\[
 1_{a_1\mid B}\,e_{j_0}(-y_0(B/a_1)\bar R)
    =\frac1{a_1}\sum_{k_1\bmod a_1}
        e_{J}\!\left(- (y_0+j_0 k_1)B\bar R\right).
\]
For nondivisible \(B\) the right side is zero by complete additive orthogonality; the left side is defined to be zero. As \((x_0,k_1)\) vary, \(y_1=y_0+j_0 k_1\) gives all the units at \(J\) exactly once. It is crucial here that \(\operatorname{rad}(J)=\operatorname{rad}(j_0)\). For the other gate,
\[
            1_{t\mid B}=\frac1t\sum_{k\bmod t} e_t(kB\bar R).
\]
Decompose \(k/t=k_0/t'\bmod1\) by \(t'\mid t\) and \(k_0\) a unit at \(t'\), including the unique \(t'=1\) class. Let
\[
        b=a_0/t',\qquad c=Jt'=j/b .
\]
Here \(b\) denotes a modulus ratio, not a right digit. Since \(t'\mid a_0\), \(J,t'\) are coprime. The two additive phases combine to \(e_c(-Y B\bar R)\) with
\[
        Y\equiv t' y_1\pmod J,\qquad Y\equiv -J k_0\pmod {t'}.
\]
For each \(t'\) the map \((x_0,k_1,k_0)\mapsto Y\) is a bijection to the units at \(c\), and the right requirement \(r\nmid j\) becomes \(r\nmid c,\ r\nmid b\). In particular the extra excluded primes are fixed when pooling at fixed \(b\).

Let \(D_b(c)\) be the unit \(Y\)-sum of the square of the two actual right tables' product with its identical-right-prime part removed, using \(r\nmid c,r\nmid b\). Fixed common real modes and the genuine prime/digit supports are as in 89999ff9 and 20244d41. In the exact average over \(a_1 t\) pairs \((k_1,k)\), Jensen followed by the two bijections proves
\[
                  \|F_{a,t}(j_0,\cdot)\|_2^2
                     \le \frac1{a_1 t}\sum_{t'\mid t}D_b(c).
\]
After reduced additive Parseval, the square of the scalar \(a_1 t\) is therefore charged as \(j_0 a_1 t\), not \(j_0(a_1t)^2\), for each displayed \(t'\). In particular \(j_0 a_1t\le j\). The right-diagonal subtraction is part of the exact lifted product before Jensen; the lifted sample is primitive even when \(a_1\) and \(j_0\) share primes.

## 3. First mass, pooled fourth moment, and threshold

Write \(L=FS\), \(C_*=NS\). The unshifted \(\nu\)-arch is still the old ell Fourier cap at scale \(L\), not a cap on \(w\). First take effective \(|\nu|\ll L A^\eta\) with a negligibly small error using that genuine Schwartz cap and bounded polynomial summation ranges; take \(\eta>0\) below all seam margins. At fixed \(j,\delta\le A^{.10}\) the \(\delta\) shifted windows are injective modulo \(j\): any collision forces the \(\nu\) difference to be a multiple of \(j/\delta\), so the difference is zero, and then the \(s\)'s agree. Restricting to \(a\mid v\) and passing to \(w=v/a\) preserves injectivity modulo \(j_0\) because congruence of \(w\)'s modulo \(j_0\) implies congruence of \(v\)'s modulo \(j\). The signed wrap and endpoints obey the same statement. Use the exact \(a=(v,p)\) selector before reduction; only after the local identity is established on that selector may the reduced Fourier square be completed over all \(w\bmod j_0\).

At true modulus \(p\) the same \(g\)-packet on \(v=a w\) has period \(p/a\) in \(w\):
\(H_p(a w)=\sum_{(g,p)=1}a_g e_{p/a}(-w\bar g)\).
Signed original \(g\) values occupy an interval of diameter \(O(G)\), or two fixed signed dyads. Inverse classes modulo \(p/a\) have multiplicity \(O(1+Ga/S)\) on this support, including \(p/a=1\) by the constant-phase convention. Inverse residues at this reduced modulus exist because the true \((g,p)=1\) gate is retained. Complete residue Parseval, followed by the \(v\in a\mathbb Z\) count on each translate of the \(\nu\)-window, gives positive mass at most
\[
      A^\epsilon (L/a)G(1+Ga/S)
\]
per \(d,p,s\). There are \(O(C_* (a,\delta)/(a\delta))\) actual \(d,p\) since \(p\) is a multiple of \(\operatorname{lcm}(a,\delta)\), and there are exactly \(\delta\) shifts. Nonempty lcm divides \(p\asymp S\), so the count includes the possible one endpoint. Thus the first squared mass is
\[
 A^\epsilon C_* L G \frac{(a,\delta)}{a^2}(1+Ga/S).
\]
The first mass can enlarge the gcd selector to \(a\mid v\) positively; the completed second energy uses the reduction only on exact \(a\). With the true \(P/(j\delta)\asymp1/(L\delta)\), group by \(a,\delta,a_0,t\) before Cauchy, allowing the sum of square roots over \(t'\mid t\) to bound the square root of their nonnegative sum. Restricting to rows with that actual \(a_0\) can only decrease the displayed first squared mass. At fixed \(a\) the number of possibilities for \(a_0,t,t'\) is divisor-many. By the last section and \(j_0a_1t\le C_*\) up to constants, the linear estimate is at most
\[
 A^\epsilon\sqrt{NG/F}\sqrt{C_*}
     \sum_{a\ge D_0,\delta,a_0,t,t'} 
       \frac{\sqrt{(a,\delta)}\sqrt{1+Ga/S}}{\delta a}
     \left(\sum_{\substack{d,p\ {\rm actual}\\a_0(a,p)=a_0}} D_{a_0/t'}(j/(a_0/t'))\right)^{1/2}.
\]
In this displayed bound \(b=a_0/t'\) is fixed on each summand, so the remaining sum can be regrouped by \(b\) with no change of rows.

At fixed \(b\), \(b\mid a\), every \(j=b c\) in the second factor occurs divisor-many times over the choices of \(d,p,a,\delta,a_0,t,t'\). For each \(b\), apply the two fixed-family #522 fourth moments and the same diagonal estimate of 20244d41, now with the fixed prime exclusion \(r\mid b\) and with \(c\asymp C_*/b\). These are genuine primitive \(Y\)'s. The arbitrary smooth per-prime caps and weights are identical to the separated original modes; they do not vary with \(j_0,c\) or \(Y\). The theorem applies at all these levels, since \(1\le C_*/b\le S^3\), and there is no lower \(SK\) requirement in #522. Therefore
\[
 \sum_{c\asymp C_*/b}D_b(c)
       \ll_\epsilon A^\epsilon (SK)^2 C_*^2 (b^{-2}+\gamma),
             \qquad \gamma=S K/N^2 .
\]
For any \(a\), \(\sum_{\delta\ge1}(a,\delta)/\delta^2\ll_\epsilon A^\epsilon\) by first summing divisors of \(a\). On summing \(a\) on the actual multiples of \(b\), we obtain
\[
 \sum_{\substack{D_0\le a\ll S\\ b\mid a}}\sum_\delta
   \frac{(a,\delta)(1+Ga/S)}{\delta^2 a^2}
     \ll_\epsilon A^\epsilon
         \left(\frac{1}{b\max(D_0,b)}+\frac{G}{Sb}\right).
\]
Cauchy at fixed \(b\) using these last two displays, followed by the sum over \(b\ll S\), proves the normalized linear estimate
\[
 \frac{A^\epsilon K}{\sqrt S}\sqrt{G/F}
 \left(D_0^{-1/2}+\sqrt{\gamma}(1+\log A)
                    +\sqrt{G/S}+\sqrt{G\gamma}\right).
\]
Indeed for the first term split the \(b^{-1}[b\max(D_0,b)]^{-1/2}\) sum at \(D_0\), and for its \(\sqrt{\gamma}\) partner the same split costs at most \(1+\log A\); use \(\sum_{b\ll S} b^{-1/2}\ll\sqrt S\) on the last product. All constants for nonintegral dyads or the prime-period endpoints are harmless. With \(D_0=A^{.0054}\) and the enclosing box of 20244d41, the four exponents are at most \(-.0000575,-.0609475,-.1335825,-.047080\), respectively (logs absorbed). The strict small margin is retained by taking sufficiently small subpower losses.

The estimates are independent of the linear high-response clipping and of the quadratic shifted-energy splitting. In particular the remaining actual short \(v\) energy with \(a<D_0\), including the genuine unit frequencies and dense right-prime sign, is not bounded here.

[Exact CRT, partial-power, alias and corner checker](check_first_box_ell_large_gcd.py).
