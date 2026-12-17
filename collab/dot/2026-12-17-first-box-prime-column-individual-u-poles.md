# True sixth trace: both individual modular-\(u\) vertex cancellations

Use the unchanged true first-box prime-column sixth comparison (064dfb78), with the exact rational-conductor and mixed rectangular selector framework of ec084227 and 6511de6e. At true level \(c=ur\), \(u,d_X\asymp N\) are actual left primes, \(p,q,r\asymp S\) actual right primes, \(S/N\) is a fixed power, and the original row is \(X=A g_X\bar d_X\bmod c\), \(u-d_X=\ell_X g_X>0\) with \(g_X\ll F=N/P\), \(\ell_X\asymp P\). Keep all original units, including \(p\ne r\), and actual nonzero short digit caps (\(0<|a|\ll_{\log}H\)) after the arbitrary-power tail. Let \(C=NS\). Write \(M_6=\sum_c\|K_c\|_{S_6}^6\) for the unchanged positive sixth comparison. 

This proves that any nonempty selection of *individual* \(u\)-phase zero predicates at alternating row/column vertices is affordable by \(\eta M_6+O_\eta(C^4 A^{-\delta})\), and can be combined with the earlier rational and individual \(r\) predicates. The summed pole or a general global modular zero remains outside this reduction. Neither proof uses a prime Kloosterman sum input.

## 1. Right \(u\)-refinement: exact phases and rank-two quadratic lock

Refine the actual columns with the local label \(t_u=a g_X\overline{d_X}\bmod u=-a\overline{\ell_X}\bmod u\). Let \(K^{C,u}\) have columns \((p,t_u)\) and unchanged rows \(X\), and \(B^{C,u}=K^{C,u}(K^{C,u})^*\). With two distinct true \(d_X,d_Y\) on an edge set
\[
 W^d=g_Xd_Y a-g_Yd_X b,\qquad W^\ell=\ell_Ya-\ell_X b,\qquad D=d_Xd_Y .
\]
The column gate is exactly \(u\mid W^d\), equivalently \(u\mid W^\ell\) by the original units and \(W^d=u(g_X a-g_Y b)-g_Xg_YW^\ell\). The numerator \(W^d\ne0\) on the short nonzero digits, by reduction at \(d_X\). On the gate, \(k=W^d/u\) is a nonzero integer of size \(O_{\log}(FH)=o(r)\). The actual phase reduces to
\[
                       e_r(A k\,\overline{D p}).
 \tag{1}
\]
Hence both \(k\) and \(\lambda=k\bar D\bmod r\) are units.

Use a single common digit cap without losing any allowed \(p\)-weight: a smooth family \(\psi_p(a/H)\) is separated by its uniformly decaying digit Fourier expansion; each coefficient depending on \(p\) is a diagonal column multiplier on the **entire** matrix \(K^{C,u}\), through the original \(p\) identifier, and its supremum is extracted by contraction. The \(\ell^6_c(S_6)\) norm triangle over these modes handles all derivative losses by taking sufficiently many derivatives. One may use the full prime interval for the common-cap norm by genuine *positive column inclusion*, or keep any fixed prime subset. No signed Gram entry is asserted to increase upon dropping a phase or a \(p\)-weight. In a common mode (1) yields the pooled function 
\[
                   P_r(\lambda)=\sum_{p\ {\rm true},\ p\ne r}e_r(A\lambda\bar p),
 \qquad \sum_{\lambda\bmod r}|P_r(\lambda)|^2\ll A^\epsilon S^2,
 \tag{2}
\]
by Parseval: \(p\asymp r\asymp S\), so each residue mod \(r\) has \(O(1)\) true representatives. Fixed forbidden primes may remain omitted. There is no artificial \(p=r\) term.

Use the centered containing digit box on the lattice \(\ell_Y a-\ell_X b\equiv0\bmod u\), of determinant \(u\) since \(\ell_X,\ell_Y\ll u\) are units. In rank two, the box contains \(O_{\log}(H^2/N)\) pairs. At fixed actual \(u,r\), Cauchy in these pairs for each edge bounds its squared value by \(A^\epsilon(H^2/N)\sum |P_r(\lambda)|^2\) over the valid digit pairs of that edge. To sum this last expression over rows, fix \(g_X,g_Y,a,b,k\) and the residue \(\lambda\ne0\bmod r\). We have, with both coefficients units at \(r\),
\[
 (g_X a)d_Y-(g_Y b)d_X=u k,\qquad
                      d_Xd_Y\equiv k/\lambda\pmod r .
 \tag{3}
\]
Substituting the first relation into the second gives a genuine nonzero quadratic in \(d_X\bmod r\), with leading coefficient \(g_Y b\ne0\bmod r\). It yields at most two residue pairs and \(O(1)\) actual representatives per residue, since the true \(d\)-interval is shorter than \(r\). Then the original \(\ell\)'s, if they meet every gate, are fixed. The size of \((g_X,g_Y,a,b,k)\) is \(O_{\log}(F^3H^3)\) choices; this upper count does not alter the signed coefficients. By (2), the squared Frobenius norm of the rank-two part at a fixed true level is \(\ll A^\epsilon F^3 H^5 S^2/N\). Its operator norm is bounded by \(A^\epsilon SH^2\), using the pointwise edge bound \(A^\epsilon SH^2/N\) and the true row count \(A^\epsilon N\). Thus its global Schatten-three cube mass relative to \(C^4\) is \(A^\epsilon F^3H^7/N^4\), worst exact exponent \(-.007850\).

## 2. Right \(u\)-refinement: two separate rank-one cases

If the centered digit box contains only one primitive lattice line, write its primitive direction \((a_0,b_0)\) with size \(L\) in a dyadic interval and digits \(j(a_0,b_0)\), \(j\ne0\), \(|j|\ll_{\log}J=H/L\). Actual occupied lines have both coordinates nonzero because \(\ell_Y a-\ell_X b\equiv0\bmod u\) and each short coordinate is smaller than \(u\). The lattice primitive generator is an integer pair. Successive minima give \(L\ll_{\log}N/H\). Put \(W_0^d=g_Xd_Y a_0-g_Yd_X b_0\) and \(k_0=W_0^d/u\), nonzero (distinct \(d\)'s) and \(|k_0|\ll F L=o(r)\). Sum the smooth multipliers \(j\) at fixed \(p\) in (1). Its Fourier bound is a peak of width \(1/J\) in \(A k_0\overline{D p}/r\), of amplitude \(O_{\log}(J)\) and rapid decay, plus the actual \(j=0\) correction \(O_{\log}(1)\). Because \(p\asymp S\asymp r\), complete-residue counting as a **positive upper bound on this peak**, and \(1\le J\ll_{\log}H\ll r\), give pointwise edge bound \(A^\epsilon S\). The primal prime supports are unchanged.

* If \(W_0^\ell=\ell_Ya_0-\ell_X b_0\ne0\), fix the two actual labelled pairs \((\ell_X,g_X),(\ell_Y,g_Y)\) and primitive direction. The exact \(u\mid W_0^\ell\) gate recovers divisor-many choices of the **true prime \(u\)**; the true \(d_X,d_Y\) are then determined by their two differences and filtered as originally. At each fixed \(u\) the underlying labelled pairs originally have size at most \(N^2 A^\epsilon\), and the unrestricted ranges of \((\ell,g)\) for this divisor bound have the same size. There are \(O(L^2)\) directions and \(O(S)\) actual \(r\)'s per determined \(u\). Thus global squared Frobenius mass is \(\ll A^\epsilon N^2 S^3 L^2\). The uniform operator bound is \(A^\epsilon NS\); relative mass is \(L^2/N\le_{\log} N/H^2\), with worst exponent \(-.014530\).
* If \(W_0^\ell=0\), then the exact primitive direction is the reduced ratio \(\ell_X/\ell_Y\) (in the orientation \(\ell_Y a_0=\ell_X b_0\)); hence \(t=(\ell_X,\ell_Y)\gg P/L\). At fixed true row \(X\), there are divisor-many \(t\mid\ell_X\); each gives \(O(L)\) values of \(\ell_Y\) and \(O(F)\) actual \(g_Y\)-rows. This is the actual rank-one matrix row degree \(O(A^\epsilon F L)\), in both directions. With pointwise \(A^\epsilon S\), operator and Frobenius counts give normalized Schatten-three mass \((F L/N)^2\ll_{\log}F^2/H^2\), worst exponent \(-.249600\). In this case \(W_0^d\) is nonetheless nonzero by distinct \(d\); no divisor of a zero integer was used.

For equal \(d_X,d_Y\) recover the omitted PSD pinching on the true row labels. Its diagonal is the atom-square mass \(\ll A^\epsilon SH\); block size \(\ll A^\epsilon F\) (in fact only divisors of \(u-d\)), and global trace \(\ll A^\epsilon C^2H\). Hence global cube mass relative to \(C^4\) is \(\ll A^\epsilon F^2H^3/N^2\), worst \(-.066425\). Norm triangle over the dyads, the two rank-one pieces, rank two, and this pinching gives
\[
             \sum_c\|K_c^{C,u}\|_{S_6}^6
                              \ll C^4 A^{-.007850+\epsilon}.
 \tag{4}
\]

## 3. Left \(u\)-refinement: independently average the actual right pairs

Refine a row \(X\) by \(s_u=a\bar p\bmod u\), and write \(G^{L,u}=(K^{L,u})^*K^{L,u}\) on the actual right-prime columns. For distinct \(p,q\) the gate is \(a q-b p=u k\). Then \(k\ne0\) by true prime \(p,q\) and the nonzero short digits, and \(|k|\ll_{\log} HS/N=o(r)\). The exact phase is \(e_r(A k g_X\overline{d_X p q})\). At each fixed true level put
\[
             E(\lambda)=\sum_X e_r(A\lambda\,g_X\bar d_X).
\]
All rows (and multiplicities) are the original ones. For fixed \(g_X\), each residue \(g_X/d_X\bmod r\) has at most one \(d_X\) in its actual range, determining \(\ell_X\). Thus by full \(r\) Parseval
\[
                     \sum_{\lambda\bmod r}|E(\lambda)|^2
                                   \ll A^\epsilon S N F .
 \tag{5}
\]
We need no common-cap reduction for this left proof: the actual coefficients of the underlying digit pairs are bounded by their supplied \(A^\epsilon\)-envelope. 

For the rank-two part, the lattice \(a q-b p\equiv0\bmod u\) has determinant \(u\) and at most \(O_{\log}(H^2/N)\) digit pairs in the centered box. At fixed \(u,k,p,q\), at most one pair gives the exact identity \(aq-bp=u k\) by true distinct \(p,q\) and \(H\ll p,q\). Use Cauchy in the digit pairs before evaluating the edge sum. For each fixed nonzero \(k\), each \(\lambda=k\overline{p q}\bmod r\) has at most \(O(S)\) true ordered pairs \(p,q\): after \(p\) the residue of \(q\) is fixed and has \(O(1)\) representatives in its genuine interval. Thus by (5) the Frobenius square in a level is at most
\[
     A^\epsilon (H^2/N)(H S/N)\,S\cdot(S N F)
                  =A^\epsilon F H^3 S^3/N .
\]
Each edge is at most \(A^\epsilon H^2\) pointwise (number of pairs times \(O(A^\epsilon N)\) rows), so the operator bound is \(A^\epsilon SH^2\). The global rank-two Schatten-three cube mass relative to \(C^4\) is \(A^\epsilon F H^5 S/N^4\), worst \(-.068605\).

In rank one let \((a_0,b_0)\) be the primitive direction on scale \(L\ll_{\log}N/H\), and \(|j|\ll_{\log}J=H/L\) its digit multiples in the containing box. Nonzero \(k_0=(a_0q-b_0p)/u\) satisfies \(|k_0|\ll LS/N\ll r\). The pointwise edge bound \(A^\epsilon N J\) comes from the actual row count. At fixed \(u,r,p\), each primitive direction of size \(L\) pins \(q\bmod u\) and gives \(O(S/N)\) representatives. This supplies an operator bound \(A^\epsilon(S/N)L^2\cdot NJ = A^\epsilon S H L\).

For the Frobenius count use the **second quadratic lock**. Freeze the direction, \(j\ne0\), and \(\lambda_0=k_0/(p q)\bmod r\). For each nonzero \(k_0\) in its true \(O_{\log}(LS/N)\) window, the equalities \(a_0 q-b_0 p=u k_0\) and \(p q\equiv k_0/\lambda_0\bmod r\) are a nondegenerate quadratic in \(p\bmod r\) after substitution: the nonzero short \(a_0,b_0\) are units and the leading coefficient is \(b_0\). There are only \(O(1)\) actual prime pairs for this fixed \(k_0\), since both intervals are \(O(r)\). Now \(j\) is a unit (\(J\ll r\)), so (5) bounds the squared sum in \(E(j\lambda_0)\) over these labelled pairs by \(A^\epsilon (LS/N) S N F = A^\epsilon F L S^2\). Use edge Cauchy in \(j\), sum over its \(O_{\log}(J)\) values and \(O(L^2)\) primitive directions. The squared Frobenius mass per level is \(\ll A^\epsilon F H^2 L S^2\). Combined with the operator bound, the dyadic global relative cube mass is \(A^\epsilon F H^3L^2/N^3\ll A^\epsilon FH/N\), worst \(-.109580\). These computations use true \(r\)-unit \(k_0,\lambda_0,j\), not a bound for a degenerate quadratic. If there is no independent digit direction the rank-one proof applies; empty boxes contribute nothing.

The \(p=q\) diagonal has \(a=b\) since digit differences are short modulo \(u\), with bound \(A^\epsilon NH\) and relative cube \(H^3/S^2\) (worst \(-.142165\)). Norm triangle over the two lattice pieces, dyads and diagonal gives
\[
               \sum_c\|K_c^{L,u}\|_{S_6}^6
                                \ll C^4 A^{-.068605+\epsilon}.
 \tag{6}
\]

## 4. All joint selector types, without assuming commutation of signed masks

Use row subset \(I\subset\{d,u,r\}\) of the three labels \(s_m=a/p\bmod m\), based at actual row \(X\), with \(m=d_X\) for \(d\). Use column subset \(J_0\subset\{p,u,r\}\) of the three labels \(t_m=a g_X/d_X\bmod m\), based at actual right prime \(p\). Each digit atom occurs exactly once with those coordinates. For each row and column identifier its refined spaces have dimension the product of its selected primes (or 1 if none), and the full space dimension is the sum over actual identifiers. This specifies all 64 rectangular types. Every local label is nonzero and unused zero slots may be included.

The unrefined type has the original \(M_6\). Single refinements are exactly the previously verified \(s_d,t_p,s_r,t_r\) and (4), (6). All other types admit the following full table by rules:
* \(|I|\ge2\), any \(J_0\): a row has at most one digit atom because the product of any two distinct selected true primes among \(d_X,u,r\) exceeds \(HS\). Two incident atoms would satisfy \(a p'=a'p\) as integers; true prime \(p,p'\) and short nonzero digits give the same atom. Both \(d_X\ne u\) and disjoint left/right scales are retained. A column has at most \(A^\epsilon NH\) atoms even unrefined. The relative cube bound is \(H^3/S^2\).
* \(|J_0|\ge2\), any \(I\) not already treated: on a fixed column, equality at two distinct primes in \(p,u,r\) forces equality \(g_Xa/d_X=g_Yb/d_Y\) as ordinary reduced rationals, because the product exceeds \(FHN\). This uses original \(p\ne r\) and \(u\) distinct by scales. Nonzero numerator \(|g_Xa|\ll FH\ll d_X\) ensures true reduced prime denominator; hence \(d_X\) and \(g_X a\) are pinned. Then \(g_X\mid u-d_X\ne0\) gives only divisor-many atoms. Row degree at most \(A^\epsilon SH\) gives relative cube \(H^3/N^2\).
* \(|I|=|J_0|=1\): the row degree is \(O_{\log}(HS/N)\) for \(s_d,s_u\), or \(O_{\log}(H)\) for \(s_r\), by fixing the digit and pinning \(p\) mod its indicated actual prime. The single refined column degree is \(O_{\log}(F H)\) for each of \(t_p,t_u,t_r\), by fixing \(g_X,a\) and pinning \(d_X\) mod the corresponding actual prime, with \(O(1)\) left representatives. Thus Schur gives relative mass \(F^2H^5/N^4\) for \(s_d,s_u\) paired to a single refined column, and \(F^2H^5/C^2\) for \(s_r\); worst exponents \(-.341055,-.361325\). In all rules squared Frobenius mass of a matrix is the actual atom-square sum \(O(A^\epsilon NSH)\) per true level, since each refined cell contains at most one short digit.

These rules include all triples on either side and every cross combination. At any chosen subset of original \(u,r\) modular zero vertices use the prescribed residue equality for that specific coordinate. Existing rational-survivor inequalities are enforced by their own literal signed inclusion–exclusion; projected prime distinctness uses the exact original-identifier role colors of ec084227. A scalar local centered rational block of 506b5302 is tensored with the identity on any additionally selected \(u,r\) label at the same actual identifier, and with the same chirp orientation and norm 1. The resulting six alternating rectangular factors with compatible endpoint spaces enforce all selectors exactly. At least one factor is small for every nonempty selected union; global Schatten Hölder and Young apply as in ec084227 and 6511de6e. Finite inclusion–exclusion now pays any local \(u\) or \(r\) individual zero-mask union in the actual fully centered, rational-surviving trace. The truly all-nonzero full interaction still remains, and an equality involving the **sum** of local phase coefficients is not a vertex predicate in this proof.

[Exact phase, quadratic and heterogeneous selector audit](check-first-box-prime-column-individual-u-poles.py).
