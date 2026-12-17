# First box: one-table E2 comparison and exact local contrast selectors

This is an alternative sufficient comparison obtained by *positive* domination from the same-orientation moment in [eb4bfa3c](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/eb4bfa3c). Its signed selectors are imposed on the actual two digit fractions of its own second moment, not on the completed \(d\)-frequency of the previous four-slot comparison, the old pooled \(W\), or native \(D_8\). It does not estimate the dense complementary term.

## 1. The positive second-moment entrance and exact phase

Work in a fixed original common mode of [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md), with the usual arbitrary subpower losses. Each true right prime slot \(p\asymp S\) retains its bounded coefficient and original smooth digit cap (including either already authorized cap scale). The coefficient \(b_{r,p}(a)\) is independent of \(d,g,\ell,u\) in the common mode; it may depend on the true \(r,p\), notably omitting \(p=r\) and the fixed forbidden primes. The effective support is \(0<|a|\ll A^\epsilon H\), with rapid tail errors taken before the arithmetic below. No \(a=0\) is added. The bounds are uniform for the actual bounded prime coefficients, not a use of GRH for arbitrary weights.

On the real containing ranges \(u,d\asymp N,\ell\asymp P,g\ll F=N/P,\ r\asymp S\) with \(r\) a true prime not dividing \(A\), put
\[
 d=u-g\ell,\quad (u,\ell)=1,\qquad
 X\bmod ur:\quad X_u=-A/\ell,\quad X_r=Ag/d .
\]
Treat the other original sign in its prescribed orientation. In the chosen ranges \(d,u,\ell,g\) are positive, ultimately smaller than \(r\), with \(g\ne0\); \(p,q\) likewise exceed \(u,d,\ell\). The scalar weights are fixed smooth containing caps \(w_u(u/N)w_d(d/N)w_\ell(\ell/P)w_g(g/G)\), with \(g\) in a positive dyadic shell \(G\le O(F)\), and an outer bounded \(w_r\) is harmless. Cover the genuine \(g\ne0\) range by positive smooth dyadic caps at the earlier positive step. All estimates below are uniform in \(G\), with only logarithmically many shells; we never insert \(g=0\) or smooth a hard boundary inside a signed sum. These caps can be chosen before any new signed masks, by positive domination exactly as in eb4bfa3c. They do not change the actual unit condition \((d,\ell)=1\), which is equivalent to \((u,\ell)=1\) even for the integer-enlarged \(u,d\). All inverses of \(d\) are at \(r\), not at possible composite \(u\).

Write
\[
 T_{ur}(X)=\sum_{p}\sum_{a\ne0} b_{r,p}(a)e_{ur}(aX\bar p),\qquad
 \mathcal E_2=\sum_{u,r,g,\ell}^{(u,\ell)=1} w_u w_d w_\ell w_g w_r\,|T_{ur}(X)|^2,\qquad
 E_*=N^2S^3=(NPSF)S^2 .
\]
In the one-orientation positive \(\mathcal Z\) of eb4bfa3c, one \(g_i\)-group may be bounded pointwise by \(O(A^\epsilon S^2)\), since \(X_r\ne0\), and its unused \(g_i\) has \(O(F)\) choices. Hence \(\mathcal E_2\ll E_*A^{-\eta}\) for the actual retained table would suffice for the corresponding \(\mathcal Z\ll Z_*A^{-\eta}\), since \(Z_*=FS^2E_*\). This step discards no signed term of \(\mathcal E_2\), and does not require any earlier noncommuting selector. Original fixed-mode extraction and the positive group comparison occur first. The actual diagonal \(p=q\) in \(\mathcal E_2\) is \(O(A^\epsilon E_*H/S)\) by the same pointwise \(\sum_p|T_p|^2\ll A^\epsilon SH\); remove it as a full block, so below \(p\ne q\).

For a retained pair of digits define
\[
 Q=pq,\quad n=aq-bp\ne0,\quad
 \mu=a/p-b/q=n/Q\bmod ur,\qquad t=\mu\bmod u,\quad \nu=\mu\bmod r .
\]
All right denominators are true units (or omitted). The exact phase is
\[
 e_{ur}(X\mu)
 =e_{ur}\!\left(-\frac{A\mu}{\ell}\right)e_r\!\left(\frac{A\nu}{\ell d}\right)
 =e_u\!\left(-\frac{At}{r\ell}\right)e_r\!\left(\frac{Ag\nu}{u(u-g\ell)}\right).
 \tag{1}
\]
To check the first equality at \(r\), the first factor has local numerator \(-A\nu/(u\ell)\), and adding \(A\nu/(\ell d)\) makes \(Ag\nu/(u d)\) by \(u-d=g\ell\). At \(u\) only the first factor remains. The equality also works when \((A,u)>1\).

## 2. The entire principal r-contrast

On \(\nu=0\) we have \(r\mid n\); put \(k=n/r\ne0\), so (1) is exactly
\[
 e_u\!\left(-A k\,\overline{\ell p q}\right).
\]
At fixed \(u,g,r,p,q,a,b\), all non-unit issues in \(\ell\) are exactly \((\ell,u)=1\); \(p,q,r\) exceed \(u\) and \(d\) is a unit at \(r\) on the unchanged cap. The retained \(\ell\)-weight is uniformly smooth at scale \(P\), since \(gP/N=O(1)\), also when \(w_d((u-g\ell)/N)\) is retained. Complete \(\ell\) at the genuine possibly composite \(u\). The classical Kloosterman bound and uniform smooth Poisson give \(O(A^\epsilon\sqrt{u}\sqrt{(u,Ak)})\), including the zero Fourier mode. No restriction on \(\ell\) other than the actual unit gate and the smooth caps is inserted into this completion.

Before summing \(u\), fix \(p,q,a,b\). The nonzero integer \(n\) of polynomial height has divisor-many possibilities for the true \(r\mid n\); \(k\) is then fixed and nonzero. For each such \(k\), divisor floors give
\[
 \sum_{u\asymp N}\sqrt{(u,Ak)}
 \le \sum_{v\mid Ak,\ v\ll N}\sqrt v\sum_{\substack{u\asymp N\\v\mid u}}1
 \ll A^\epsilon N.
\]
Thus the principal piece has absolute value
\[
 \ll A^\epsilon F N^{3/2} S^2 H^2
 = A^\epsilon E_*\,\frac{F H^2}{\sqrt N\,S}. \tag{2}
\]
It is not necessary that \(A\) be a unit at the broadened \(u\). Principal modes cut by an arbitrary \(\ell\)-dependent mask are not inferred from (2).

## 3. Sparse nonzero r-contrasts by completing an actual d-wave

For each fixed \((r,\ell)\), let \(I_{r,\ell}\subset(\mathbb Z/r)^\times\) have size at most \(M_r\), independent of \(u,d,g\). Retain only \(\nu\in I_{r,\ell}\). Fix \(r,\ell\) and a selected \(\nu\). Change \(g\) to \(u=d+g\ell\), an exact correspondence with \(u\equiv d\bmod\ell\) and the same \(w_g\). Separate the smooth dyadic \(w_g((u-d)/(G\ell))\) by Fourier inversion directly at scale \(G\ell\). Its Schwartz Fourier envelope is uniformly integrable, irrespective of \(G\). The factor \(w_\ell w_r\) stays outside. For a fixed real mode \(\theta\) and \(\rho\bmod\ell\) unit, (1) now splits into
\[
 D_\rho(\nu)=
 \sum_{d\equiv\rho(\ell)} w_d(d/N)e(-\theta d/(G\ell))
        e_r(A\nu/(\ell d)),
\quad
 U_\rho(\nu)=
 \sum_{u\equiv\rho(\ell)} w_u(u/N)e(\theta u/(G\ell))
      \sum_{\substack{p,q,a,b\\\mu_r=\nu}}
          b_{r,p}(a)\overline{b_{r,q}(b)}\,e_{ur}(-A\mu/\ell).
\]
Take a separate sum over \(d,u\) in their caps. The second factor is \(O(A^\epsilon FSH^2)\): for fixed \(p,a,b\) its nonzero \(b\bmod r\) forces \((a/p-\nu)q=b\bmod r\) to pin \(q\bmod r\) or to have no solution, and there are \(O(1)\) possible lifts \(q\asymp S\). There are \(O(F)\) values of \(u\) per residue \(\rho\).

For the first factor, enlarge the sum over \(\rho\) to *all* residues only in the nonnegative \(\sum_\rho|D_\rho|^2\). This is legitimate regardless of the original unit gate at \(\ell\), and determines \(d'=d+h\ell\) with \(h\ll F\). When \(h=0\) the contribution is \(O(N)\). For \(h\ne0\) the shift \(h\ell\) is nonzero modulo \(r\), since the two genuine \(d\) supports have difference \(O(N)<r\). The completed rational function \(A\nu\ell^{-1}(1/d-1/(d+h\ell))\) has two genuine simple poles at \(r\) with nonzero coefficients; adding an additive Fourier frequency does not change this. The smooth \(d\)-completion gives \(O(A^\epsilon\sqrt S)\) per shift by the Weil bound for this rational additive sum. The \(\theta\)-twists multiply to a constant in the \(d\)-correlation, so no derivative loss \(N/(G\ell)\) is incurred even on short \(g\)-shells. Consequently
\[
 \sum_\rho |D_\rho(\nu)|^2\ll A^\epsilon (N+F\sqrt S)\ll A^\epsilon N,\quad
 \sum_\rho |D_\rho(\nu)|\ll A^\epsilon\sqrt{PN}.
\]
The bound for one \(\nu\) at fixed \(r,\ell\) is \(O(A^\epsilon FSH^2\sqrt{PN})\). Sum the prescribed \(M_r\) residues and the actual \(O(PS)\) outer \(r,\ell\); the relative bound is
\[
 \ll A^\epsilon M_r\,\frac{H^2}{S\sqrt F}. \tag{3}
\]
The selector can vary with \(\ell\) in (3) but excludes zero and cannot depend on \(u,d,g\) in this argument.

## 4. Sparse joint CRT selections, or sparse u-contrasts with unrestricted r-contrast

For each fixed \((u,r,g)\) allow an arbitrary set \(\Gamma_{u,r,g}\subset(\mathbb Z/u)\times(\mathbb Z/r)\), **independent of \(\ell\)**. Let \(m_t=\#\{\nu:(t,\nu)\in\Gamma_{u,r,g}\}\). Include any desired omissions of zero or nonzero residues in the same set. Group the original pair coefficients at every fixed \(t\) into
\[
 \gamma_t(\nu)=\mathbf1_{(t,\nu)\in\Gamma_{u,r,g}}
 \sum_{\substack{p,q,a,b\\\mu_u=t,\ \mu_r=\nu}}
       b_{r,p}(a)\overline{b_{r,q}(b)} .
\]
Weights \(w_\ell w_d\), and any other allowed bounded \(\ell\)-weight independent of the digit/right labels, stay outside these exact coefficients. The tables need no change of coefficients or cut on a single digit.

Two counting bounds on the actual support are uniform:
1. Fix \((t,\nu)\) and the first slot \(p,a\). Then \(b/q\) is fixed modulo \(ur\). Two rational representatives give \(ur\mid bq'-b'q\); its absolute value is \(O(A^\epsilon HS)<ur\). Thus the reduced fractions agree, and the genuine prime denominator and nonzero digit shorter than it fix the same \(q,b\). The bucket is at most \(O(A^\epsilon SH)\).
2. Fix \(t\) but allow all \(\nu\). Given \(p,a,b\), solve \((a p^{-1}-t)q=b\bmod u\). The gcd \(G=(a p^{-1}-t,u)\) must divide nonzero \(b\); the solutions live in one class modulo \(u/G\). Since \(S>N\), the number of \(q\asymp S\) is \(O(SG/u)\), even if first counted as integers. For each fixed \(p,a\), use \(G\le(b,u)\) in surviving records and \(\sum_{0<|b|\ll A^\epsilon H}(b,u)\ll A^\epsilon H\), by divisor floors (the zero digit is absent). Thus the full \(t\)-bucket has at most \(O(A^\epsilon S^2H^2/N)\) records. This argument covers composite \(u\), including \(G=u\) (then no surviving nonzero short \(b\)).

Combining the total mass and max bucket bounds, or the cap on the number of selected coefficients, gives
\[
 \|\gamma_t\|_2\ll A^\epsilon SH\,\sqrt{\min(m_t,SH/N)} .
\]
In (1) the first factor is common at fixed \(t\) and has modulus one on the actual unit \(\ell\)-support. The other factor is the Fourier table \(\sum_\nu\gamma_t(\nu)e_r(\nu z_\ell)\) at
\[
 z_\ell=\frac{Ag}{u(u-g\ell)}\pmod r.
\]
The map \(\ell\mapsto z_\ell\) is injective on the genuine containing support: both \(g,u\) are \(r\)-units, \(A\) is an \(r\)-unit, \(u-g\ell\) is nonzero modulo \(r\), and the \(\ell\) window has length \(O(P)<r\). Use Cauchy in the at most \(O(P)\) actual rows, and Parseval after *positive* enlargement from their distinct \(z_\ell\) to the complete \(r\) field. No assertion is made that the signed sum is unchanged by this enlargement. The contribution at \(u,r,g,t\) costs \(O(A^\epsilon\sqrt{PS}\|\gamma_t\|_2)\). Dividing the total by \(E_*\) proves
\[
 \boxed{\displaystyle
 |\mathcal E_2[\Gamma]|/E_*
 \ll A^\epsilon\,\frac{H}{\sqrt{PS}}\,
     \sup_{u,r,g}\sum_t \sqrt{\min(m_t,SH/N)}. }\tag{4}
\]
In particular this gives:
* up to \(M_u\) prescribed \(t\)-values, with arbitrary \(\nu\)-selectors at each and triple, at relative cost \(O(A^\epsilon M_u H^{3/2}/\sqrt{NP})\);
* any set of at most \(M_{ur}\) joint residue pairs at relative cost \(O(A^\epsilon M_{ur} H/\sqrt{PS})\).
The bound does not assume any smoothness in those selectors. Their independence of \(\ell\), before the physical Parseval step, cannot be dropped.

## 5. Corners, compatible cuts and remaining dense target

In the box write \(z=\log_A N,\sigma=\log_A S,q_0=\log_A(PS)\), \(f=z+\sigma-q_0\), \(h=z+\sigma+q_0-1\), and \(p_0=q_0-\sigma\). Over the enclosing corners \(z\in[.28995,.29005]\), \(\sigma\in[.29989,.300185]\), \(q_0\in[.5624,.5625]\), the exact maxima are:
\[
\begin{array}{c|r}
 \text{factor}&\text{maximum exponent}\\ \hline
 H/S&-.147450\\
 F H^2/(\sqrt N S)&-.112005\\
 H^2/(S\sqrt F)&-.0085825\\
 H^{3/2}/\sqrt{NP}&-.047080\\
 H/\sqrt{PS}&-.128515
\end{array}
\]
Thus \(M_r=A^{.0084}\), \(M_u=A^{.0469}\), \(M_{ur}=A^{.1283}\) are strict example choices (all subpower losses taken sufficiently small). Use (4) as one common envelope if combining two selectors of its own type, by bounding the union's fiber sum by the two corresponding sums. For a simultaneous signed removal of the principal \(\nu=0\), the sparse nonzero r-contrast and such a \(\Gamma\), take \(I_{r,\ell}=I_r\) **independent of \(\ell\)**. The first two events are disjoint and every intersection with \(\Gamma\) is a subset of each of its fixed fibers, with \(\ell\)-independence preserved, so is covered by (4). Apply exact finite inclusion-exclusion to the original signed two-slot expansion, after the full repeated-\(p\) block. Formula (3) separately allows \(\ell\)-dependent \(I_{r,\ell}\) without asserting the joint cut. No positivity for a mixed signed mask is assumed.

The generic complex two-prime sum on the dense complementary contrasts in this sufficient \(\mathcal E_2\) remains open. These cuts are neither additive \(d\)-Poisson cuts on \(\mathcal Z\) nor closures of the old \(W\), original \(D_8\), or pointwise problem.

[Finite algebra and exact corner check](check-first-box-pooled-e2-contrast-selectors.py).
