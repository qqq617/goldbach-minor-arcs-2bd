# Native opposite smooth-p variance: all nonprimitive p-completion frequencies

Use the **original unmasked** [native smooth integer-p opposite variance](2026-12-18-first-box-native-opposite-smooth-p.md), before the optional \(d\mid p\) unit cleanup, k-dependent conductor selection, or k-Poisson lift cuts. This is a separate exact spectral decomposition on the genuine wide opposite-prime branch. The three p-completion axes \(u\mid\nu\), \(r\mid\nu\), and \(r'\mid\nu\) are all power-small in the same normalized sufficient comparison. The resulting wide unit dual \((\nu,u r r')=1\) is not estimated.

## 1. Exact CRT and smooth p-Poisson

Retain an actual \((\ell,t,k)\) with its original effective nonzero \(K\)-band, a true \(u\equiv t\bmod\ell\), distinct true opposite primes \(r,r'\), and the inherited wide condition \(r\not\equiv r'\pmod u\) (the previously paid wider residue strip may also be taken out since it depends on these labels only). In the two opposite packets \(d,d'\ne u\) are still the true left primes of the same AP, with \(g=(u-d)/\ell,\ g'=(u-d')/\ell\). Set \(c=u r r'\), and put
\[
 B_u=-Ak\,\bar\ell\,(\bar r-\bar r')\pmod u,\qquad
 B_d=Akg\,\overline{u d}\pmod r,\qquad
 B'_{d'}=Akg'\,\overline{u d'}\pmod{r'} .
\]
At the \(r'\) component the original signed conjugation uses \(-B'_{d'}\). Thus
\[
 \Theta\overline{rr'}= B_u\ (u),\qquad
 \Theta\overline{u r'}=B_d\ (r),\qquad
 \Theta\overline{u r}=-B'_{d'}\ (r')
\]
defines the exact \(\Theta\pmod c\). All three are nonzero since \(r-r'\not\equiv0\pmod u\), \(g,g'\ne0\) with \(|g|,|g'|\ll F\ll r,r'\), and the original \(Ak\) is a unit at these actual levels. The smooth integer p-extension has precisely \((p,c)=1\) in this widened term, from the true \(u\nmid p,\ r\nmid p,\ r'\nmid p\) summand gates. There is no primality requirement on artificial p.

Write \(\gamma_p=A(1/r-1/r')k/(u\ell p)\) for the old real phase and use \(\omega(y)=w_p(y)e(\gamma_{Sy})\) on its fixed compact positive \(p/S\) interval. All remaining right and left mode weights stay outside this single p-completion; in particular \(\omega\) depends on \((\ell,k,u,r,r')\) but **not** on \(d,d'\). The original bound \(AK/(NP S^2)\lesssim A^{o(1)}\) makes its normalized derivatives subpower, hence
\(\widehat\omega(\nu S/c)\lesssim_J (1+|\nu|S/c)^{-J}\), with an arbitrarily small power loss uniformly. For each tuple exact Poisson on the complete unit p-residues gives
\[
 \sum_{p:(p,c)=1}\omega(p/S)e_c(\Theta\bar p)
 =\frac{S}{c}\sum_{\nu\in\mathbb Z}\widehat\omega(\nu S/c)
  S_u(\nu\overline{rr'},B_u)\,
  S_r(\nu\overline{u r'},B_d)\,
  \overline{S_{r'}(-\nu\overline{u r},B'_{d'})}.
 \tag{1}
\]
Here \(S_q(a,b)=\sum_{x\bmod q}^{*}e_q(a x+b\bar x)\). The CRT factors in the first entries are inverses exactly as shown; the conjugation of both signs in the last factor is simply a convenient encoding of its actual sign. There is a single prefactor \(S/c\asymp 1/(NS)\), and full effective dual length \(c/S\asymp NS\). The comparison does not widen any of the genuine \(r,r',d,d',u\) prime supports.

For each fixed \((u,r,\ell,k)\), \(B_d=Ak\,\bar\ell(\bar d-\bar u)\pmod r\), with distinct true \(d\)'s in the AP giving distinct nonzero residues (they are \(<r\)). An analogous statement holds at \(r'\). Consequently for any unit \(\lambda\bmod r\), positive complete additive Parseval gives
\[
 \sum_{j\bmod r}\Big|\sum_{d}\alpha_d' S_r(\lambda j,B_d)\Big|^2
   =r\sum_{x\bmod r}^{*}\Big|\sum_d\alpha_d' e_r(B_d\bar x)\Big|^2
   \lesssim r^2 F .
 \tag{2}
\]
Completion of the remaining units in the last sum to all additive residues is only a positive bound using this prime-label injection. For a single \(S_u(\lambda j,B_u)\), the analogous full sum is \(\ll u^2\). On intervals or weighted tails of size \(T\) the complete-period bound may be multiplied by \(O(1+T/q)\) at its modulus \(q\); Schwartz dyadic sums in (1) keep this uniform. These Parseval estimates require no distribution of the actual right prime levels.

## 2. The three signed zero-component sectors

**The \(u\) component.** Write \(\nu=u j\). Then \(S_u(0,B_u)=-1\) exactly, and the arch in (1) is rapidly decreasing for \(|j|\gg S\). Each of the two genuine opposite d packets satisfies (2) with length \(\asymp S\) and its respective level \(\asymp S\). The two have independent d weights but the same \(j\), so Cauchy bounds their weighted product summed over \(j\) by \(O_\epsilon(A^\epsilon S^2F)\). With \(S/c\) this is \(\lesssim SF/N\) for each actual \((u,r,r')\), including \(\nu=0\). There are \(O(FS^2)\) such labels at the fixed \((\ell,t,k)\). The resulting bound \(\lesssim S^3 F^2/N\) per native slot contributes, relative to \(P^2 F^3 S^3/K\),
\[
                 K^2/(N F)\le A^{-.012315+o(1)} .
\]

**A right component.** For \(r\mid\nu\) write \(\nu=r j\), effective \(|j|\lesssim N\). Now \(S_r(0,B_d)=-1\) exactly for every actual \(d\), so its signed d-sum is at most \(O_\epsilon(A^\epsilon F)\) and no assertion of cancellation in that unmodulated d-sum is needed. The remaining \(u\)-Kloosterman has \(j\)-second moment \(\lesssim N^2\), and the actual \(r'\)-packet has \(j\)-second moment \(\lesssim S^2F\), by (2) since the interval length \(N\) is no larger than the prime \(r'\asymp S\). Their Cauchy product is \(\lesssim NS\sqrt F\), with the same uniform weighted tails. Multiplication by \(F S/c\) gives \(\lesssim F^{3/2}\) for each \(u,r,r'\), hence \(\lesssim S^2 F^{5/2}\) per native slot. The ratio is
\[
    \frac{K^2}{S\sqrt F}
       \le A^{-.0085825+o(1)},\qquad
    2h-\sigma-\tfrac12 f
       =\tfrac32 z+\tfrac12\sigma+\tfrac52 q-2\le-.0085825 .
\]
Here \(z\le.29005,\ \sigma\le.300185,\ q\le.5625\) are exactly the old enclosing corners. The \(r'\) case is the same with the two genuine opposite roles interchanged, including the conjugation from (1).

For the union use a disjoint partition, for example first \(u\mid\nu\), then \(u\nmid\nu,\ r\mid\nu\), finally both previous exclusions and \(r'\mid\nu\). The bounds are valid on any inherited subset of the corresponding \(j\)-sum by the positive Parseval factors after Cauchy; there is no unsigned inclusion exercise on the original covariance. In particular \(\nu=0\) belongs to the first sector and is not counted again. The actual previously paid \(r=r'\) and modular strip are separate from this wide three-active calculation. The final original wide frequency target here is the fully signed (1) with \((\nu,u r r')=1\); restrictions on k-Poisson lifts or \(d\mid p\) do not automatically commute with this spectral split.

[Exact arithmetic checker](check-first-box-native-smooth-p-nonprimitive-frequency.py).
