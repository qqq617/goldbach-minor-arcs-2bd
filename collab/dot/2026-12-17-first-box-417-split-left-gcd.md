# First-box: a squarefree varying left factor through the marked #417 difference

Status: an independent **true pre-variance coefficient row** in the left Vaughan rerun of d7bdb2d2, not a bound obtained by altering earlier signed right arrays. Use the genuine Type II ordered factor \(a\) carrying \(\mu(a)\), with \(U=Y a\) and \(Y\) a genuine marked prime. Combining the genuine large-gcd slice (separate note) and the small-gcd marked difference below extends the paid \(a\) interval to \([.003200,.046750]\). This does not cover all left decompositions, the original smallest left Type I component, or the balanced prior right Gram. Analytic spectral and moment estimates here are as written in the pinned book, not statements checked in Lean.

## 1. Exact small-gcd phase on the original units

Use the original offzero chart in d7bdb2d2 §3 after the same true/mixed/full-center first-variance ledger. Before any second Cauchy, \(U_i=Y_i a_i\) with both \(Y_i\) genuine marked primes, their accompanying \(a_i\) squarefree (only nonzero \(\mu(a_i)\)), and \(a_i<Y_i\). Thus \(U_i\) are squarefree. Their common \(b=(U_1,U_2)\) divides \(g=(U_1-U_2)/(\ell\delta)\), so \(b\le g\ll F\ll Y_i\): neither genuine marked prime belongs to \(b\). In particular \((b,u d R)=1\) after \(U_1=b u,\ U_2=b d\); the unit at \(R\) follows from both original copies, not from squarefreeness. Write \(d=d_0 p\) with \(p=Y_2\), \(\mathcal L=\ell\delta sR,\ g=b g'\), \(c_0=uR\). Here \(d_0=a_2/b\) is the actual varying small coefficient after division. The old lift has \(b_0=1,\ b_1=b\). It gives **exactly**
\[
 e_{\mathcal L}(h m_0)
 =e\!\left(\frac{Ah}{U_1\mathcal L}\right)
  e_{c_0}\!\left(A g'h\,\overline{b d_0 s\,p}\right)
  e_b\!\left(-Ah\,\overline{\ell\delta\,c_0s}\right).                \tag{1}
\]
In fact \(w=0\bmod b\) implies \(m'_0=A\bar u\bmod b\) in the old lift, giving the last factor; its \(c_0\) component is the inverse of \(b d_0 s p\). For \(b=1\) the last factor is 1.

After the same common bounded smooth-mode separations in #417 §4, the only unsplit \(p\)-dependent local phase is the last factor of (1). At fixed \(u,R,d_0,s,g'\), the ordinary \(p\) condition is one class mod \(\delta g'\), since \(d_0p=u-\ell\delta g'\) and \((d_0,\delta g')=1\). Split this into at most \(b\) classes mod \(b\delta g'\). In any such class with actual \(p\), \(\ell\bmod b\) is fixed from the exact integer quotient, so the last factor of (1) is \(e_b(\theta h)\) with \(\theta\) common in that class. Original forbidden classes are not introduced until the next positive enlargement. In particular no mode \(e_b(\theta h)\) is inserted into the supposed smooth frequency weight of a spectral estimate.

## 2. Positive lift averaging and the marked comparison

Write \(C=NS\), \(P_{\rm mark}=Y\) for the prime scale, \(D_*=C/Y\), \(C'=C/b\), and \(g'\asymp G'=G/b\). The geometric second variable is \(D_{\rm geom}=b d_0 s\asymp D_*\), an **actual multiple of \(b\)**. The original outer context \((g',c_0,D_{\rm geom})\) has only divisor-level multiplicity and at most \(O_*(G' C'D_*/b)\) possibilities. This count is taken before the positive smoothing of \(D_{\rm geom}\); \(D_*/b\gg1\) holds in the frame below. Divisor-level multiplicity follows by factoring \(c_0\) and \(D_{\rm geom}/b\), with all other \(\ell\)-dependence carried by the marked \(p\) classes and the original modes. No right factor or genuine prime is broadened on a signed term.

Apply Cauchy to the \(b\) true \(p\) classes within the fixed outer context. In each positive resulting square enlarge the \(\theta\) of that class to **all** \(\theta\bmod b\) and widen \(c_0,D_{\rm geom}\) with the usual nonnegative weights, retaining the units needed for \(e_{c_0}(A g'h\overline{D_{\rm geom}p})\). After this enlargement define \(W^{(b)}\) by the average \(1/b\) of the \(\theta\) squares, and sum over all the \(p\) classes mod \(b\delta g'\). Thus, in the actual first-variance units,
\[
 |\mathcal R_{b,G}|
 \ll_* \frac{M}{PS^2}\sqrt{\,G'C'(D_*/b)b^2\,W^{(b)}\,}
 =\frac{M}{PS^2}\sqrt{\,G C D_*\,W^{(b)}/b\,}.                     \tag{2}
\]
The two \(b\)'s inside the first square root are respectively the class Cauchy and the conversion of the enlarged full \(\theta\)-sum to its normalized average. The factor \(D_*/b\) is the **original** context count, not the enlarged \(D_{\rm geom}\) square a second time.

Open \(W^{(b)}\). The exact additive average tests \(h=h'\pmod b\). In the two marked positions \(p,p'\) one also has \(p\equiv p'\pmod{b\delta g'}\), hence, with the marks units at \(b\),
\[
             h\equiv h'\pmod b
               \quad\Longleftrightarrow\quad b\mid k=h p'-h'p .
                                                                    \tag{3}
\]
This applies before any signed Kuznetsov comparison, for both same and different marked primes. Consequently the geometric \(D_{\rm geom}\) completion has just the usual **smooth** frequency weights and the literal \(b\mid k\) mask. There is no residual additive twist at \(b\).

In that completion the \(j\)-length is \(C'/D_*=Y/b\) up to log factors. The Bessel argument squared in \(j\sim J,k\sim K,\ g'\asymp G/b\) is
\[
 X^2\asymp_{\log}(G/F)(K/K_0)(bJ/Y)
\]
with \(K_0=H Y\) for distinct primes and \(K_0=H\) for the same-prime \(k=h-h'\) convention. This follows directly from \(C^2\asymp_{\log} A F H\), the \(A g'\) numerator and \(C'=C/b\). In particular \(X\ll_{\log}1\). The small-Bessel loss is at most the original \(((F/G)(K_0/K)(Y/J))^\vartheta\), \(\vartheta=7/64\); the shorter \(\sqrt J\) is harmless. Smooth cut derivatives on the actual normalized scales and the \(j\) Fourier separation are unchanged. There is not an application of the literal original \(J\)-window with a secretly longer Bessel argument.

The exact \(k=j=0\) diagonal, or more generally the \(k=0\) contribution before \(D_{\rm geom}\) Poisson, is \(O_*(G' C'D_*Y H)\) (only \(p=p',h=h'\)). It is therefore \(b^{-2}\) times its stock bound in \(W^{(b)}\). The \(k\ne0,j=0\) Ramanujan argument is the same as #417 §5.1: average \((Ag'k,c_0)/c_0\) over \(c_0\asymp C'\) at divisor cost, and count the actual prime positions by \(O_*(Y^2)\); giving up (3) in the absolute upper bound is harmless. The \(p=p',j\ne0\) argument of #417 §5.2 uses #295 (3) with arbitrary short \(k=h-h'\) coefficients of \(\ell^2\) norm \(\ll H\sqrt K\); the test \(b\mid h-h'\) only decreases that norm. All other lengths or Bessel factors relative to that proof are no larger by the just-computed \(C',J,g'\) geometry. Thus the original relative **squared** exponents from those three branches are respectively \(2f+h-y\), \(2h-q\), \(3q+13f/4-7/4-y/2\), with the additional diagonal \(b^{-2}\) in \(W^{(b)}\).

## 3. The literal \(b\mid k\) on the different-prime #301 second norm

Use \(Q=p p'\), \(P_{\rm mark}=Y\), \(B_*=A g'\), \(D_K=K_0/K\), and the notation of #301 §§2–6, replacing its mark scale \(S\) by \(Y\). Here \(b,g'<Y\), both \(b\) and \(B_*\) are units at \(Q\), and \(b\mid p-p'\). The two elementary counts sharpen to
\[
 \#\mathcal P\ll_*Y^2/b,\qquad
  \sum_{\mathcal P}\|b_k{\bf1}_{b\mid k}\|_2^2
                    \ll_*Y^2 H^2/(D_K b).                         \tag{4}
\]
For the first, count primes by all pairs in one residue mod \(b\), \(b\ll Y\); each distinct pair gives divisor-level \(g'\). For the second, use the exact proof of #301 (2): fixed \(h,h'\) with \(h\equiv h'\pmod b\), fixed nonzero \(k\), integer solutions of \(h p'-h'p=\pm k\) contribute at most \(O(Y\gcd(h,h')/\max(|h|,|h'|))\). Sum \(k\) in its \(\gcd(h,h')\)-multiples and then \(h,h'\). The needed sum of \(1/\max(|h|,|h'|)\) on this residue equality is \(O(H/b+\log(2H))=O(H/b)\), since \(H/b\) is a fixed positive power here. This proves (4) even with the actual coefficient hats.

In the low Maaß primitive-\(j\) branch expand \(R_g(B_*k)\) as in #301, using \(v\mid (B_*,k)\). The first spectral Cauchy in #287 (5) is unchanged except for \(Y^2/b\) by (4), with fixed-index cost \(\mathfrak L\le (1+\sqrt{AF}/Y^2)^{1/2}\). In the second norm, write \(v_0=[v,b]\), \(b_*=v_0/v\). The masked \(k\) are \(k=v_0 m\), and the original coefficient is \(R_g(b_*m)\), where \(b_*\) is a unit at \(Q\). Use the layer-external Hecke identity, valid on the same old/new spectrum,
\[
 R_g(b_*m)
  =\sum_{d\mid(b_*,m)}\mu(d)\lambda_g(b_*/d)\,R_g(m/d).
\]
For \(m=d n\), the actual digit coefficient is \(b_{v' n}\) with \(v'=v_0d\). Thus \(b\mid v'\), \(v'\mid B_* b^2\), and \((v',Q)=1\). The additional scalar cost in the **linear** form is at most \(b^\vartheta A^{o(1)}\) (hence \(b^{2\vartheta}\) in the second norm). All \(v,d\) duplications for a given \(v'\) are divisor-level. The first Cauchy still uses the **original** fixed-index \(B_*/v\); no new \(v'\) is erroneously substituted into that index.

Here are the changes in #301's second norm, normalized as in its (4). 
- For the short \(K/v'\le Y\) branch use the original #287 (7) length factor and the sharpened (4); the \(b^{2\vartheta}\)-free part is \(O_*(1/(D_K b))\). The short \(v\) versions before this change are also bounded that way.
- The temporary \(h=0\) or \(h'=0\) axes in the **long** \(K/v'>Y\) branch cost \(O_*(1/(D_K^2(v')^2))\) per position in that normalized second norm. Indeed the number of axis records is \(O(K/(Yv'))\), and the second #287 (7) length factor is \(O(K/(Yv'))\), while \(H^2\) is the normalization. These are \(\ll 1/(D_K b)\); \(v'\) is only divisor-level per position. The untwisted zero Poisson mode is bounded as in #287 §4 by \(O_*(1/(R D_K v'))\), \(R=Y/H\), also \(\ll 1/(D_K b)\).
- The fixed-\(v'\) long estimates use exactly #283 and #300 with \(v'\) in place of the positive integer \(v\); all hats stay the original smooth ones. The new length \(K/v'\), and \(R=Y/H\), satisfy the same conditions. In particular #300 (1) allows any unit twist at the prime, and the packed length \(M_*=Y^3 v'/K\) remains \(\ll Y^2\) in its long branch. The first estimate of #301 (5) is unchanged after bounding each actual \(v'\) by divisor-level multiplicity. In the second argument of #301 (6), **at a fixed integer** \(v'\sim V\), the same two bounds of its §5 apply, with the actual \(g'\) records divisor-level and \(v'\) a unit at \(p\). On summing over \(v'\sim V\) there are now only \(O(V/b)\) choices (a nonempty \(v'\)-shell has \(V\gg b\)). Both terms in (6) acquire \(1/b\). The same interpolation (weights \(27/67,40/67\)) thus gives the bound
\[
 \ll_* \frac1{D_K b}
       + b^{-40/67}Y^{10/67}H^{-27/67}D_K^{-40/67}
\]
before the factor \(b^{2\vartheta}\) and \(D_K^{2\vartheta}\). The \(\Pi_R=1+Y^{1/4}/H\) factor is bounded in the actual frame. The last term is \(\ll b^{-1}\) after \(D_K^{2\vartheta}\): \(D_K\ge1\) and \((10 y-27h+27\eta)/67<0\) for \(b\le A^\eta\) on the stated frame. This is a bound on the **full** summed norm, not a claim of termwise improvement of a single post-Voronoi trace.

The continuous, holomorphic and nonunit-\(j\) Maaß branches use their original \(\ell^2\) bounds of #301 §3 with both factors in (4), directly acquiring \(b^{-1}\) in the linear bound. In the remaining branch the first Cauchy contributes \(b^{-1/2}\) and the second contributes \(b^{-1/2+\vartheta}\). Thus the different-prime nonzero-\(j\) bound acquires \(b^{-1+\vartheta}\) in \(W^{(b)}\) relative to #417's (4) with its \(\max\) terms, in addition to the *outside* \(b^{-1}\) under the square root in (2). This derivation uses level \(Q=pp'\) throughout; there is no inadmissible new cusp or nonsmooth dual digit twist.

## 4. Split-gcd equality bookkeeping and exact corner range

Work on the actual genuine Type II ordered \(a\)-row in the left Vaughan split of either the genuine \(X\) or the genuine-prime \(T\) branch of the original 56 grid, also valid after the independently justified right small-divisor rerun. All original sign, log, product and unit weights are as in d7bdb2d2 §4. Take
\[
 \omega=\log_A a\in[.003200,.046750],\qquad
 f=\nu-p,\quad \nu=y+\omega,\quad h=2q+f-1,\quad\sigma=q-p,
 \qquad \eta=.013000 .
\]
At the same four independent closed-frame coordinates \(y,q,p,\omega\), put \(G_0=A^\eta\). For the true \(b\ge G_0\) slice use the separate fixed-\(\rho\) comparison (same original array and sample) with (1) of the large-gcd annex: its relative fourth exponents are \(\max(2h-\sigma-3\eta)=-.000165\) and \(\max(3h-2\nu-3\eta)=-.143995\). The complete-period/mixed ledger uses the marked-factor proof, not an arbitrary signed deletion. Here \(f\ge.000090,\ h\le.169535,\ \nu+\sigma\le.607035<2/3\), so all inherited divisor-height and mixed margins are strict.

For the small \(b<G_0\) sharp split, the diagonal uses \(b^{-2}\) in \(W^{(b)}\) and \(b^{-1}\) outside it in (2), so the sum over \(b\) is absolutely convergent. Its squared exponent is \(\max(2f+h-y)=-.001445\). On the Ramanujan and same-prime nonzero branches one may use the \(b^{-1/2}\) outside factor in (2) alone; their relative **linear** worst exponents including the \(b\)-sum are at most \(-.105215\) and \(-.017393125\), respectively. In the different-prime branch the relative linear cost of summing \(b<G_0\) is only \(A^{\eta\vartheta/2}\) from the \(b^{-1+\vartheta/2}\) weights. The \(\mathfrak L\) term is included; the \((10y-27h)_+\) and \((20y-67h)_+\) terms are identically zero (indeed \(10y-27h+27\eta<0\)). Thus the final exact corner is
\[
 \max\left[
  \tfrac12\{q+f+\tfrac32 y-1+(\tfrac14+\tfrac14 f-y)_+\}
                  +\tfrac12\eta\vartheta\right]=-.0001921875 .
\]
The original \(g\)-dyadic sum is only logarithmic, and factors such as \((F/G)^\vartheta\) against the explicit \(G\) in the normalization are maximized at the outer \(G=F\) exactly as in #417. The \(\delta\) truncations, mode costs, and first-variance bookkeeping use their genuine earlier precision and fit the fixed margins. These estimates prove the combined row on this interval; none transfers to a different signed right chart. The balanced left factors, small left Type I factors, and all remaining variable choices still need their own proofs.

[Exact finite projection and closed-frame rational checker](check-first-box-528-split-left-gcd.py).
