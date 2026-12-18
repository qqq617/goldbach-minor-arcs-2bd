# Bandlimited exact whole-q return with four genuine physical digits

This is a new **linear** sufficient comparison for the original physical part of the sampled first box, at fixed \(b,g,e,G,J,K\) and a genuine four-color assignment. It starts before any local q-Haar split, any response cut, or any original x-primitive sector. It pays the full removal of the four real reciprocity phases by the original nonzero-class fourth moment, then uses a Schwartz periodizer to kill every nonzero **integer shift** of the true short rational digit sum. The resulting signed divisor-weighted Kloosterman sum is not bounded here. This is not a new mask in the earlier positive same-w or q-pooled spectator norms.

Let \(g=(A,d)\), \(w=d/g>1\), \(W=N/g\), \(A'=A/g\), \(G=g/e\) with \(e\mid g\), \(J_0=J/G\), \(Q=S/b\), and \(C_w=A'\overline{be}\bmod w\). Thus \(C_w\in U_w\) on the original gate. The original synthetic on \(d\nmid A\) and literal \(d\mid A\) zero have already been handled before this comparison, as in the [whole q-lift](FirstBoxFactoredEllOriginalWholeFiberGRH.md). We use the small-g scope \(g\le A^{.00275}\) to simplify scale checks, and the actual \(b\le A^{.0054}\). Retain the true signed \(n_0\) dyad and its cap \(\xi_w(n_0)\); it is independent of x. All inverse-digit hats \(\psi_{i,p}(u/K)\) have the fixed smooth support/derivative bounds of that source, with original right exclusions.

## 1. Exact periodization of the unchanged whole lift

The exact physical linear block is
\[
 \sum_w\frac{P_*\mu(e)}{ew}\sum_{\substack{q\asymp Q\\(q,A)=1}}
 w_q(q/Q)\sum_{\substack{x\bmod c\\(x,w)=1}}
 N_w(x)\prod_i Z_i(c,x),\quad c=qw,
\]
where \(N_w(x)=\sum_{n_0\ne0}\xi_w(n_0)e_w(C_w n_0\bar x)\) and
\[
 Z_i(c,x)=\sum_{\substack{p\in\mathcal P_i\\p\nmid c}}\ 
           \sum_{u\ne0}\psi_{i,p}(u/K)e_c(ux\bar p).
\]
The scalar from the original q-divisor lift is already canceled at this point exactly as in the whole-fiber note: there is no further \(q^{-1}\) here. In particular there is **no** x/q primitive condition, and no remaining x-dependent cap except the gates in the displayed periodic expression. The physical scalar, left caps, and genuine w gates are unchanged.

Choose a real even Schwartz \(\omega\) on \(\mathbb R\) with smooth compact Fourier transform (convention \(\hat\omega(t)=\int\omega(y)e(-ty)\,dy\)) supported in \((-1/2,1/2)\) and identically 1 on \([-1/4,1/4]\). Then \(\sum_{j\in\mathbb Z}\omega(y+j)=1\) for all real y by Fourier series, with absolute convergence. Every factor in the displayed original x-sum is periodic modulo c; thus we first replace its entire x-sum, unchanged, by the sum over integer x with weight \(\omega(x/c)\). No positivity of \(\omega\) is needed for this exact linear identity. Since \(w>1\) and \((x,w)=1\), \(x\not\equiv0\bmod c\), including on every copied representative and both signs. In particular B=0 is not created if the same total output is instead viewed in its physical t-return. We used no periodicity assertion on an individually decomposed local Haar term.

## 2. Strict bound for the real reciprocity phases

For every original true right p,
\[
 e_c(ux\bar p)=e_p(-u x\bar c)\,e(ux/(pc)).
\]
In the **already periodized periodic-product identity**, replace the four right tables by the bare prime phases \(e_p(-u x\bar c)\), one at a time by telescope. These bare tables need not be periodic modulo c: they are only used on the integer lift, never re-identified with a sum over representatives. There is no reason to first remove a local q mean: we start with the whole original uncentered right product. This avoids any harmonic term in the new linear difference.

Here is a full bound for every telescope difference using primary [#516](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) and [#515](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/515-a-fourth-moment-for-projective-prime-sums.md). On \(|x|/c\asymp T\ge1\) (with a low interval also included at \(T=1\)), write \(t=x/(Tc)\). Rewrite each bare phase in the inverse-digit orientation with the opposite real factor. The one telescope error has a real multiplier \(1-e(-ux/(pc))\) times one of the true inverse-digit phases, and each other altered slot has just \(e(-ux/(pc))\). Multiply by a fixed smooth cutoff in t, equal to 1 on the shell. Writing \(u/K\) and \(S/p\) on their fixed compact sets,
\[
  1-e\bigl(-(K/S)T (u/K)(S/p)t\bigr)
 = (K/S)T\cdot 2\pi i (u/K)(S/p)t
     \int_0^1 e\bigl(-v(K/S)T(u/K)(S/p)t\bigr)\,dv .
\]
Fourier inversion in t separates these real factors as actual joint smooth prime-digit hats independent of \((q,w,x)\), with integrable mode bounds for the finitely many hat seminorms needed in #515/#516. The costs at each shell are fixed powers of \(1+T\), carrying \(K/S\) on one factor by this identity; this is also valid at \(T>S/K\). The external real modes \(e(\alpha t)\) have modulus one and are common. The Schwartz weight absorbs those fixed powers and the \(O(T)\) number of integer representatives of each residue per c. Upon applying the positive moment estimates to each separated inverse-digit table, the x-projection is thus the actual original set \(1\le x\bmod c<c\); it does not require \((x,c)=1\). Any further original primitive/nonunit dyad determined by x,q,w alone may be retained or dropped in this **absolute** bound, since the original coprimality with w implies \(x\bmod c\ne0\) in both cases. In particular no false x-zero term has been restored.

At the full c scale \(C_0=QW\), one has \(SK\ll C_0\ll S^3\) throughout the named b,g scope (\(\log_A C_0\ge.58169\), \(\log_A(SK)\le.452920\)). Each c has divisor-many factorizations \((q,w)\); these and fixed original real modes only cause subpower loss. The four right colors are true fixed prime subsets, and the valid \(M=S\) bound of #516 with each common smooth hat applies on all nonzero classes, also the composite or nonprimitive c,x pairs. The original five scalar factors in the bound are
\[
 \ll_*\frac{P J_0}{eW}\,\frac KS\,(QW)^2(SK)^2
                            \left(1+\frac{S^2}{QW}\right);
\]
here the left factor uses only the original \(|N_w(x)|\ll_*J_0\), and four Hölder factors have been multiplied. Dividing by \(C^2(SK)^2\), \(C=NS\), gives
\[
  \ll_* \frac{J/F}{b^2g^2}\frac KS
                    \left(1+\frac{bgS}{N}\right).
\]
The two monomials have worst exponents \(\log_A(K/S)\le-.147450\) and \(\log_A(K/N)\le-.137315\), respectively, with summable \(b^{-2},b^{-1}\). This is a strict linear error, not a term extracted within the old variance. No local principal component or harmonic-output mask is being estimated by unsigned subtraction here: all original four right factors were replaced directly, before their q-Haar decomposition.

## 3. Exact x-Poisson and the single short integer representative

Open the four bare right factors in their actual digits \(u_i\ne0\). With ordered distinct original right primes \(p_i\), put
\[
              m=\prod_i p_i,\qquad U=\sum_i u_i (m/p_i).
\]
Each p_i is larger than the entire digit range for large A. Thus \((U,m)=1\) by reducing at each p_i, and \(U\ne0\). The four prime phases are exactly \(e_m(-U x\bar c)\). Apply Poisson in **the same** integer x at period \(mw\): the real Poisson scalar is \(q/m\), with frequency h and real factor \(\hat\omega(qh/m)\). On the right mod m, the sign gives \(h\bar w-U\overline{qw}\), so the normalized CRT sum contributes \(m\,1_{qh\equiv U\ (m)}\). On the w side invert/scale the genuine unit variable by \(C_w\), retaining
\[
               S_w(n_0,C_w h\bar m).
\]
There is no q inversion at w and no condition \((q,w)=1\). The scalar after right completion is q, not \(q/m\).

The true short digits satisfy
\[
              |U/m|\ \le\ \sum_i |u_i|/p_i\ \ll K/S<1/4
\]
on the actual fixed support. The CRT condition says \(qh/m=U/m+k\) for a genuine integer k. The support and plateau of \(\hat\omega\) impose \(k=0\) exactly and make the remaining Fourier weight one, through both signs of h and U. Consequently the resulting original block, up to the strict error from §2, is exactly the signed sum
\[
 \sum_{\substack{p_i\in\mathcal P_i,\ u_i\ne0}}
 \Bigl(\prod_i\psi_{i,p_i}(u_i/K)\Bigr)
 \sum_{\substack{q\asymp Q,\ q\mid U\\(q,A)=1}}
 q\,w_q(q/Q)
 \sum_{\substack{w\asymp W\\ \text{original }w\text{ gates}}}
 \frac{P_*\mu(e)}{ew}
 \sum_{n_0\ne0}\xi_w(n_0)
        S_w\bigl(n_0,C_w(U/q)\bar m\bigr).
\]
Right \(p_i\nmid qw\) gates are retained (indeed \(q\mid U\) makes each p_i automatically a q-unit, and w is below their range). Both h and U are nonzero, \(|U|\ll S^3K\), and \(\bar m\) is only taken at the actual w. The quotient \(U/q\) is the displayed signed integer, never a division in a composite nonunit residue ring. In the equivalent two-role notation the true representatives are \(s=p_4u_3+p_3u_4,\ t=p_2u_1+p_1u_2\), satisfying \(|s|,|t|\ll SK\), with \(U=R s+P_s t\). No harmonic spike/mean substitution is made inside the previously published positive q/spectator comparison.

This exact short numerator reduction does not estimate its final signed covariance. Any old geometric masks may only be subtracted externally on the original literal whole lift using their old bounds; they are not commuted past the bandlimit identity.