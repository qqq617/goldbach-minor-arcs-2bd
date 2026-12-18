# Sparse primitive f-modes in the genuine factored ell sample

Use the original linear shifted comparison 89999ff9, its primitive moment 20244d41, and the complete unit-conductor decomposition 0394d7f9. This statement concerns only actual unit \(v=\nu+s j/\delta\) on \(j=dp\), \(d\) a true prime and \(p\) the smooth auxiliary integer. Keep the exact signed \(\delta\mid p\) and the actual right-prime and digit coefficient \(\mathcal G_j(v)\). For each actual \(d,p,\delta\), and each retained small omitted factor \(m<A^{.0054}\), let \(f=p/m\) and select at most \(X\) primitive characters of \(f\), with \(m\) squarefree and unitary at \(p\) as in that decomposition. This selection may depend on \(d,p,\delta,m\) and the common real modes, but not on \(s,\nu,g\), any right digit/prime slot, or the d-character. For each selected f-character one may further restrict the d-character to any preassigned subset of its nonprincipals. All projections are made on the **complete** unit coefficient before evaluating it in the unchanged sampled linear sum. First remove the indicated original squarefull and divisor-tag sectors in their entirety. On the remaining original unit sample, the specified sparse projection has a strict relative saving for \(X\le A^{.2948}\). The preliminary bounds are for the original whole sectors, not for arbitrary character projections within the discarded sectors. The dense complementary spectrum is not estimated.

## 1. Two exact preliminary linear restrictions

Set \(C_*=NS\), \(L=FS\). Work first on the genuinely small signed tags \(\delta<A^{.0054}\) since larger tags in the original regular compare are paid by 20244d41 (and the original raw estimate for tags \(>A^{.10}\)). These are existing linear restrictions, not shifted-energy restrictions. At a positive first Cauchy step in the same signed linear comparison, one can also pay the entire actual \(p\)-sector
\[
                 {\rm sf}_{\ge2}(p):=\prod_{\pi^e\parallel p,\ e\ge2}\pi^e
                               \ \ge D_*=A^{.0108}.
\]
Every such \(p\asymp S\) has a squarefull divisor \(D\ge D_*\). Squarefull integers up to \(Y\) number \(O(\sqrt Y)\) by their representation \(a^2 b^3\), \(b\) squarefree (sum \(O(\sqrt Y/b^{3/2})\)); hence \(\sum_{D\ge D_*,\ D\ {\rm squarefull}}D^{-1}\ll D_*^{-1/2}\), by dyadic summation. The integer p-count is \(O(S D_*^{-1/2})\), since nonempty divisors are \(O(S)\) and the actual multiples count includes the endpoint. Ignore \(\delta\mid p\) only for this count. At each exact tag and actual \(d,p\), there are \(\delta\) shifts and first packet mass \(O_\epsilon(A^\epsilon LG)\) per shift, so the first square is \(O_\epsilon(A^\epsilon C_*LG\delta/\sqrt{D_*})\). The second square stays at most the exact \(\mathcal M_\delta\) of 89999ff9/20244d41, by original shifted injectivity followed by completion; sum \(\mathcal M_\delta\ll_\epsilon A^\epsilon N^3S^5K^2\) using divisor multiplicity. With \(P/(j\delta)\asymp1/(L\delta)\) and \(\sum_{\delta\le A^{.10}}\delta^{-1}\ll\log A\), the relative cost is
\[
            \ll_\epsilon A^\epsilon \frac K{\sqrt S}\sqrt{G/F}
                                      \,D_*^{-1/4}.
\]
Its worst exponent is \(-.0000575\). This proof permits arbitrary subsets of the indicated p-sector in the first norm. We do not remove larger omitted conductors \(m\) on a squarefull-clipped table by referring to a hidden cancellation: their separate linear bound in 0394d7f9 is uniform after any p-subset (only positive first-mass and complete second-mass majorizations were used there). The full d-principal term is likewise paid there even with the restrictions. The new sparse estimate uses only the remaining actual \(p\) with \({\rm sf}_{\ge2}(p)<D_*\), \(\delta,m<A^{.0054}\), and d-nonprincipal.

## 2. Exact additive window completion after fixing the selected characters

Let \(q=j/m=df\), and \(\psi=\chi_d\chi_f\) be the product character modulo \(q\). It is primitive because \(\chi_d\) is nonprincipal at prime \(d\), \(\chi_f\) is primitive and \(d,f\) are coprime. The convention at \(f=1\) is the single trivial character. On the exact right coefficient we first apply the m-mean and the stated character selectors; its coefficients can be written in the basis \(\psi(v_q)\) with \(v_q=v\bar m\bmod q\). These projections depend only on the allowed outer labels. After expanding \(c_m(B)=\sum_{t\mid m,t\mid B}t\mu(m/t)\), let \(U_{j,m,t}(\psi)\) denote the right coefficient, **including** \(\mu(m)\mu(m/t)t/\varphi(m)\). For clarity before the latter scalar, the local Kloosterman Fourier coefficient at each true right phase \(C'=-A B\overline{mR}\bmod q\) is
\[
 \varphi(q)^{-1}\tau_q(\bar\psi)^2\,\psi(C').
\]
This follows by first averaging \(e_q(v_q x)\bar\psi(v_q)\) over unit \(v_q\), then using \(x\mapsto 1/x\). The formula is exact including nonunit \(C'\), since the primitive character is extended by zero and its additive Gauss twist vanishes at nonunit \(C'\). The two Gauss factors are therefore retained as part of the right coefficient, with the original distinct right-prime weights. It is not replaced by a pointwise character sum or by a positive majorant on the sampled right slots.

At each fixed real mode the actual \(g\)-cap is \(a_g\) independent of \(\nu\) (after the common \(g/G\) separation of 89999ff9). The remaining scalar ell cap is \(W_j(\nu/L)\), uniformly Schwartz with fixed-mode derivative envelopes, and it does not depend on \(s\). Constants depending on \(d,p,\delta\) can stay in this cap. For fixed \(j,m,\delta\), put \(z_s=sj/\delta\). With \(\widehat W_j(t)=\int W_j(x)e(-tx)\,dx\), Poisson of the exact \(v\)-sum gives
\[
 \sum_{v\in\mathbb Z}^{(v,j)=1} W_j((v-z_s)/L)
     \psi(v\bar m)e_p(-v\bar g)
 =\frac L j \sum_{h\in\mathbb Z}\widehat W_j(Lh/j)e_j(-h z_s)
        \psi(\bar m)\tau_q(\psi)\,
        \bar\psi((h-d\bar g)\bar m)c_m(h-d\bar g).
\]
Here \(\bar g\) in the local phase can be any inverse modulo \(p\), because changing it changes \(d\bar g\) by a multiple of \(j\). This is an identity by splitting \(v\) into residues modulo \(j\), using the indicated Fourier sign, and CRT at \(q,m\); there are no one-sided sign exclusions. The factors \(\psi(\bar m)\bar\psi(\bar m)\) cancel exactly. The independent selection and the original \(s\)-range now allow \(\sum_s e_j(-h z_s)=\delta\,1_{\delta\mid h}\). The actual \(P/(j\delta)\) multiplies the \(L\delta/j\) factor; since \(PL\asymp j\), the left factor for Cauchy, with all unit phases retained, has size governed by the exact \(\tau_q(\psi)/j\) times
\[
 \sum_{h\equiv0\ (\delta)}
   \widehat W_j(Lh/j)\bar\chi_d(h)
   \sum_{(g,p)=1} a_g\,\chi_f(g)\bar\chi_f(gh-d)
                                    c_m(h-d\bar g).
\]
The possible bounded scalar \(PL/j\) is kept. At d, \(h-d\bar g\equiv h\); at f, multiplication by \(g\) gives \(g h-d\). The cutoff \(|h|\ll P A^\eta<d/2\) may be taken **after** this exact identity with negligible tails by the uniform Schwartz envelopes; signed h representatives are injective modulo \(d\) there. \(h=0\) vanishes by the nonprincipal d-character extended by zero. No h-dependent d-character selection is allowed. Since \(|\tau_q(\psi)|^2=q\) is exact, even when \(f\) is not squarefree, d-character Parseval can be used on the first squared factor: the Gauss phase is canceled only in that square, not in the original sum. A chosen d-subset can simply be enlarged for the first nonnegative square.

## 3. Uniform completed h-correlation at actual composite f

For fixed \(j,m,\delta,\chi_f\), divide the inner coefficients \(c_m(h-d\bar g)\) by \(m\), so they are bounded by 1. The remaining \(h\)-energy we need is
\[
 \sum_{\delta\mid h}|\widehat W_j(Lh/j)|^2
  \left|\sum_{(g,p)=1}a_g\chi_f(g)\bar\chi_f(gh-d)
                         \frac{c_m(h-d\bar g)}m\right|^2
                  \ll_\epsilon A^\epsilon P G/\delta .          \tag{1}
\]
The signed Schmidt/Weil estimate used below is the standard mixed character-sum bound (e.g. the rational-function theorem of [Cochrane and Pinner, §1](https://www.sciencedirect.com/science/article/pii/S0022314X05000983) for nonexceptional bounded-degree prime-field phases). No conjectural character sum estimate is required.

For the diagonal \(g=g'\), bounded weights and the true h-step give \(O_\epsilon(A^\epsilon G(1+P/\delta))\). To estimate unequal \(g,g'\), first split by each compatible residue of \(h\bmod m\); on that progression the normalized Ramanujan factors are actual fixed scalars depending on \(g\) but not on the progression variable. Write \(h=h_0+\lambda n\), \(\lambda=\operatorname{lcm}(\delta,m)\). The smooth n-aperture is \(P/\lambda\gg1\) with bounded derivatives of the rescaled cap; a translate in n causes no Fourier loss. Let \(f_{\rm sq}\) be the full squarefull part of \(f\) and \(f_{\rm sf}=f/f_{\rm sq}\), squarefree and coprime to \(f_{\rm sq}\). Every prime in \(f_{\rm sf}\) has a nonprincipal local character by primitivity of \(\chi_f\). If \(\pi\mid(f_{\rm sf},\lambda)\), its local phase is constant on the progression, possibly identically zero. If \(\pi\mid f_{\rm sf}\) but \(\pi\nmid \lambda(g-g')\), the complete summation with arbitrary additive twist is a mixed Weil sum of the fractional linear ratio \((g'h-d)/(gh-d)\). It has two genuinely distinct simple roots of numerator and denominator because \(g,g'\) and \(d\) are units at \(\pi\). It is not a power for the nontrivial local multiplicative character. The additive twist is either zero or a nonconstant linear polynomial, so this gives \(O(\sqrt\pi)\) in both cases (the zero twist also follows from the invertible Möbius map). Digits where either affine form is a nonunit are precisely the excluded zeros/poles. If instead \(\pi\mid(g-g')\) use the trivial \(\pi\). Use the trivial complete bound at the entire factor \(f_{\rm sq}\), allowing every possible \(\lambda\)-nonunit there. Consequently the complete n-modulus can be taken as
\[
 M_c=f_{\rm sq}\,f_{\rm sf}/(f_{\rm sf},\lambda),
 \qquad
 \max_{k\bmod M_c} |\widehat{\mathcal K}_{M_c}(k)|
       \ll_\epsilon A^\epsilon \sqrt{f f_{\rm sq}}\,
                                  \sqrt{(g-g', f_{\rm sf})}.
\]
Here the Fourier coefficient is the unnormalized complete sum. This uses exact CRT; no assumption that \(\lambda\) is globally a unit. Because \((m,f)=1\), the factor \((f_{\rm sf},\lambda)\) divides \(\delta\), hence \(\lambda M_c\ge f\). In the remaining range \(f\asymp S/m\), \(P/f\ll1\) with power slack. By smooth completion in n the cost multiplying the complete coefficient bound is \(O(1+P/(\lambda M_c))=O(1)\). This controls the zero additive Poisson mode as well as all others and includes a short progression without requiring any artificial unit phase at fixed primes.

Sum over the at most \(m\) compatible \(h\bmod m\) residues. For unequal signed \(g,g'\) in their original cap,
\[
 \sum_{g\ne g'}\sqrt{(g-g',f_{\rm sf})}\ll_\epsilon A^\epsilon G^2.
\]
Indeed expand the square-root gcd by divisors, count \(O(G^2/e+G)\) pairs on \(g-g'\equiv0\pmod e\), and only \(e\ll G\) occur since the difference is nonzero. The entire off-diagonal in (1) is therefore \(O_\epsilon(A^\epsilon\,mG^2\sqrt{S D_*})\). It is \(o(PG/\delta)\) by a strict negative power: \(m\delta G\sqrt{S D_*}/P\le A^{-.0679}\) with the enclosing corners and the harmless cap constants for sufficiently large \(A\). Thus (1) is uniform in \(\chi_f\), in composite \(f\), and in the actual \(g\)-unit deletion. The result uses the signed completion on **both** g's at each fixed h-residue before counting unequal g pairs.

## 4. The sparse norm and pooled normalization

Apply d-character Parseval to the first factor of §2 at each prescribed \(\chi_f\), using (1) and the orthogonality of the actual integer h representatives at d. The \(m^2\) from restoring the Ramanujan weights, \(q/j^2\) from \(\tau_q(\psi)/j\) squared, and \(d\) from d-orthogonality give per \(j,m,\delta\), over all selected \(\chi_f\) and allowed \(\chi_d\), squared mass
\[
 \ll_\epsilon A^\epsilon \frac{d q m^2}{j^2}\,
                      \frac{XP G}{\delta}
             \ll_\epsilon A^\epsilon \frac{m X P G}{S\delta}.
\]
Both the d-selection and the primitive f-space are on complete finite residue groups at this step, not sampled projections. There are \(O(C_*(m,\delta)/(m\delta))\) genuine \(d,p\) with \(m,\delta\mid p\). Taking the first square over them adds total at most \(A^\epsilon N X P G(m,\delta)/\delta^2\). This is valid also with the remaining small squarefull gate, which only decreases that first positive norm.

For the genuine right coefficient at fixed \(j,m,t\), full multiplicative Parseval on \(v_q\) gives squared coefficient norm at most \(\varphi(q)^{-1}\) times the complete unit \(v_q\) square. Now the exact Jensen lift of 0394d7f9 for \(1_{t\mid B}\) gives \(t^{-1}\sum_{t'\mid t}D_b(j/b)\) on the physical \(x\)-square, \(b=m/t'\), with the same diagonal-subtracted right product and fixed prime exclusion \(r\mid b\). Extending only this positive \(v_q\)-norm to all additive residues costs additive Parseval \(q\). The exact scalar already in \(U_{j,m,t}\) then yields
\[
 \sum_{\psi\ {\rm selected}}|U_{j,m,t}(\psi)|^2
    \ll \frac{q}{\varphi(q)}\frac{t}{\varphi(m)^2}
             \sum_{t'\mid t}D_b(j/b)
    \ll_\epsilon \frac{A^\epsilon}{m}
             \sum_{t'\mid t}D_b(j/b).
\]
There is **no** \(\varphi(m)\) lift here: this is an actual coefficient norm on \(q\), not a completed sampled \(v\bmod j\) norm. This proof leaves all exact Gauss factors in \(U\) until invoking multiplicative Parseval, and the conditions on allowed selectors ensure right weights cannot depend on the other side of the Parseval step.

For \(t'\) use the triangle on the square roots of its nonnegative terms. Cauchy at fixed \(m,\delta,t,t'\), then pool at \(b=m/t'\) and \(c=j/b\). At fixed \(b,c\) all possible \(m,\delta,t,t',d,p\) are positive divisors/witnesses of \(j=b c\) of divisor multiplicity. The right \(D_b(c)\) satisfies
\[
 \sum_{c\asymp C_*/b}D_b(c)
     \ll_\epsilon A^\epsilon (SK)^2 C_*^2(b^{-2}+\gamma),
                      \qquad \gamma=SK/N^2
\]
by the exact primitive #522 application in 0394d7f9 on the two frozen right families and their diagonal. The squared first weights at fixed \(b\) now sum as
\(\sum_{m\le A^{.0054},\,b\mid m,\ \delta}(m,\delta)/(m\delta^2)
  \ll_\epsilon A^\epsilon/b\).
Hence the b-cost is \(\sum_{b\le A^{.0054}}b^{-1/2}(b^{-2}+\gamma)^{1/2}\ll1\). The normalized final cost is
\[
    \ll_\epsilon A^\epsilon\,\frac{G^{1/2}K\sqrt{P X}}{\sqrt N S}
    = A^\epsilon\frac K{\sqrt S}\sqrt{G/F}\sqrt{X/S}.
\]
At \(X=A^{.2948}\), its upper exponent \(z+q_*-1+.1474\) has worst corner \(-.000050\); choose all subpower errors below this strict margin. No arbitrary sampled vector, no high-response or h-shift selector, and no bound on the dense unit spectrum follows. The same proof without §3, using the trivial \(G^2\) h-mass, gives the independent lower threshold \(X\le A^{.267}\) without requiring the small squarefull p-gate.

[Exact finite Poisson/CRT and numerical corner checker](check_first_box_ell_sparse_conductor.py).
