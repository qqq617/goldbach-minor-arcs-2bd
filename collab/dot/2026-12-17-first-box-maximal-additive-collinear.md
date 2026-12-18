# First-box retained amplifiers: the maximal additive conductor's exact collinear axis

Scope: a strict **maximal-additive-conductor** slice \(q_\nu=c_0\) of the actual \(D_2\)-nonprincipal term after \(D_1\) completion, on the same lawful smooth-integer \(c_0,D_1\) positive rerun with \((c_0,D_2)=1\). This includes **both kernel constituents** of the exact \(D_2\)-nonprincipal projector. It uses no prime-factorization of \(c_0\), no multiplicative-conductor cutoff, and no positivity transfer from an inert-prime or physical reciprocal mask. The genuinely noncollinear large conductor remains open.

## 1. The whole maximal-conductor kernel on the same sample

Keep the original ordinary unequal amplifier \(a\ne b\) stage and the original centered gates. Restore the full signed \(h,h'\) smooth digit sums **before** expanding the local projectors: use 6490794f §§1–2 on the original whole centered square and on the positive same-amp squares separately, exactly as in the inert-prime notes (the extra original \((c_0,D_2)=1\) gate only restricts their positive outer measures). Remove the full restored \(s=t\) contribution by its true reciprocal \(m=0\) divisor slice, also before local projectors. This justifies the present full smooth digit expansion on \(s\ne t\); no individual zero-digit axis is transferred into a signed mask.

Put \(v=c_0,\ p=D_2,\ c=vp,\ J=aht-bh's,\ n=AgJ\overline{p_Xst}\pmod c\). As in the small-additive-conductor note the exact \(D_1\) Poisson prefactor is \(D/c\), the test is \(\widehat W(D\nu/c;h,h')\), and the local kernel is
\[
 S_v(\bar p\,\nu,\bar p\,n)\,
     \left(S_p(\bar v\,\nu,\bar v\,n)
            -\frac{c_p(\bar v\,\nu)c_p(\bar v\,n)}{p-1}\right).
\]
Here \(W\) is the genuine original real test at \(D_1/D\) with its full joint digit caps and phases. This kernel kills \(p\mid\nu\) identically. The maximal additive conductor \(v/(v,\nu)=v\) therefore gives exactly \((\nu,c)=1\), with **the full smooth Fourier window** and no hard extra \(\nu\)-cut. For \(\nu\) unit at \(p\), \(c_p(\bar v\nu)=-1\), so the second local term has the positive coefficient \(1/(p-1)\) times \(c_p(\bar v n)\).

For a unit \(z_0\bmod c\), let \(z_*\bmod c\) be the residue \(z_*\equiv z_0\bmod v,\ z_*\equiv0\bmod p\). The whole kernel is exactly
\[
   \sum_{z_0\bmod c}^{*}e_c(\nu z_0)e_c(n\bar z_0)
    +\frac1{p-1}\sum_{z_0\bmod c}^{*}e_c(\nu z_*)e_c(n\bar z_0).      \tag{1}
\]
The first term is the ordinary CRT product. In the second, the \(v\)-inverse variable is \(z_0\bmod v\) and the Ramanujan variable is \(\bar z_0\bmod p\); its independent running over the true \(p\)-units is exact. The \(\nu\)-factor has no \(p\)-component, which gives \(z_*\) rather than \(z_0\). If \(p\mid n\), including \(J=0\), the original bracket vanishes, and the two unrestricted constituents in (1) cancel there before digit completion. We keep both as the exact sum and make no separate \(p\nmid n\) restriction on either constituent. There is no spurious \(J=0\) residue in the projected kernel.

## 2. Common joint digit Fourier and exact unit-frequency reversal

Complete both digits jointly at their true scale \(H\) retaining the full real \(\widehat W(D\nu/c;h,h')\) weight. At fixed \(z_0\) its two local phase conditions are the same for both constituents of (1):
\[
   y_1\equiv-at R\pmod c,\quad y_2\equiv-bs R\pmod c,
       \qquad R=Ag\,\overline{p_Xst z_0}\pmod c ,
\]
where the second Fourier index is given the same signed convention as in the inert notes. The primes \(a,b,s,t\) are units at \(c\) on the true nonzero centered components, \(Ag\) is a unit at \(c\), and so both peaks are units at \(c\). Their smooth caps are \(O_*(H^2)\) with \(|y_i|\ll_* c/H\). All tail removals in \(y_i\) can use a fixed cap independent of \(\nu\), since the joint normalized real derivatives before Fourier separation are uniform, with rapid decay in \(D\nu/c\) after the \(D_1\)-transform. A sufficiently high order absorbs the polynomial total label count. We restore the entire \(\nu\)-sum for the exact reversal below, keeping these independent \(y\)-caps.

The exact collinear slice means \(bs y_1-at y_2=0\) as integers. Since \((at,bs)=1\), write
\[
  y_1=at z,\quad y_2=bs z,\quad 0<|z|\ll_*c/(P S H),\qquad
                 z_0=-Ag\,\overline{p_Xst z}\pmod c .
\]
Here \(z\) is a unit at \(c\). Both signs of \(z\) are retained. The Kloosterman input \(z_0\), and hence \(z_*\), is unique from this actual peak.

Use the exact Möbius expansion of the full condition on \(\nu\):
\[
                    1_{(\nu,c)=1}=\sum_{\substack{\ell\mid c\\\ell\mid\nu}}\mu(\ell).
\]
It holds also at the artificial integer zero (the full sum of \(\mu(\ell)\) cancels). For each \(\ell\mid c\), write \(\nu=\ell j\) with the full \(j\)-sum. If a constituent of (1) uses \(z^\#=z_0\) or \(z_*\), ordinary Poisson inversion gives
\[
  \frac D c\sum_{j\in\mathbb Z}
    \widehat W(D\ell j/c;h,h')\,e_c(\ell j z^\#)
      =\frac1\ell\sum_{\substack{D_1\in\mathbb Z\\
                                 D_1\equiv z^\#\ (c/\ell)}}
                         W(D_1/D;h,h').                            \tag{2}
\]
This commutes with the joint \(h,h'\) Fourier integral with fixed \(y_1,y_2\); it follows by rapid decay and the compact real support, or by exact Fourier series on the lattice \(c/\ell\). The reversed \(D_1\) is a **nonzero** integer in the true compact positive real \(D_1\)-support. We do not reimpose the original \(D_1\)-unit gate on each auxiliary term of (2), which would break this exact identity. Any accidental nonzero multiples at this step are counted rather than discarded.

## 3. Two divisor reconstructions including the rank-one correction

Fix \(g,s,t,a,b,p_X,z,D_1\) first, with \(D_1\) the returned integer in (2), and set the same fixed integer
\[
                         K=Ag+p_X s t z D_1 .
\]
It is nonzero because \(s\nmid Ag\), even if a smooth digit's zero sample is involved. For the first constituent \(D_1\equiv z_0\bmod c/\ell\) gives \(c/\ell\mid K\). For each \(\ell\) its partner \(c/\ell\) is therefore a divisor-level choice; then recover \(c\), \(p\) as a divisor of \(c\), and \(v=c/p\). All real scales and true gates are checked after recovery. The sum \(\sum_{\ell\ll_*ND}1/\ell\ll_*\!1\) is the only weighted missing-factor cost; no unit \(\nu\)-density has been counted independently.

For the second constituent there are two exact cases, since \((v,p)=1\).
* If \(p\mid\ell\), then \(c/\ell\mid v\) and \(z_*\equiv z_0\) there, so the same \(c/\ell\mid K\) and recovery apply (the extra \(1/(p-1)\) is bounded).
* If \(p\nmid\ell\), then \(\ell\mid v\). The condition \(D_1\equiv z_*\bmod c/\ell\) gives \(v/\ell\mid K\) and \(p\mid D_1\). Thus \(v/\ell\) is recovered divisor-level from \(K\), \(v\) from it and \(\ell\), and \(p\) is recovered divisor-level from the **nonzero** \(D_1\). Alternatively its extra harmonic coefficient \(1/(p-1)\) would suffice to sum the true prime \(p\). The same harmonic \(\ell\)-sum applies.
This is an absolute estimate on **each term of the exact** unit-frequency inclusion-exclusion restricted to this collinear axis, not a comparison of a signed submask with an unrestricted norm.

In either reconstruction use \(O(G)\) \(g\)'s and \(O(S^2/G)\) mark pairs per \(g\) from the unchanged genuine \(g\mid s-t\). Use full \(P^2\) amplifier and \(X\) left-prime counts (no AP density repeated), the real \(D\) count of returned \(D_1\), and \(O_*(ND/(P S H))\) for \(z\) in the true caps. The digit Fourier amplitude is \(O_*(H^2)\). Division by \(C D_*S^2/G=N X D^2 S^2/G\) gives
\[
        O_*(G P H/S)\ll_* FH/S .
\]
The exact correlated worst exponent on the Box-I frame is \(f+h-y=2x+y+2d_{\log}-1\le-.039730\). Thus the collinear axis of **the actual maximal-conductor \(D_2\)-nonprincipal contribution** is paid, not just the first complete kernel in (1). No noncollinear conclusion follows.

[Finite exact two-kernel, returned divisibility and corner checks](check-first-box-maximal-additive-collinear.py).
