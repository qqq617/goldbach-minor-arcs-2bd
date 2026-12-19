# Unconditional two fixed local characters in the widened smooth-\(\ell\) Gram

**Scope.** This is a strict subpacket of the primitive-\(\kappa\), distinct-inner, all-three-local-nonprincipal comparison in [the smooth-\(\ell\) rerun]. For each genuine fixed outer \((u,p',V',g)\) fix **one** nonprincipal unit character at \(u\) and **one** at \(V'\), independent of the inside labels and of the selected \(a\) frequency. The actual \(p'\)-local nonprincipal kernel remains unrestricted. The pair can be the two quadratic characters, but no quadratic-character assumption, GRH, or prime averaging is used. The estimate holds on the complete \(a\) sum with or without the native hard \(|\kappa|>A^{.527000}\) cut. It also holds on one literal interval of \(a\) inside \(|a|<c/2\) with the same cutoff, and hence on the high-\(a\) complement of the small band in the widened rerun. It does not bound the sum over arbitrary many character pairs or transfer to the original signed \(d\)-prime Gram.

## 1. Exact return of the local projected kernel

Keep \(c=up'V'\), \(d=u-\ell g\), \(r=p'V'\), with the original \(A\)-units, \(g\) a unit at \(c\), and the exact \(d\)-unit condition. At a fixed positive row and \(t\mid c\) write
\[
 w_i=h_i\overline{s_i}\pmod t,\qquad
 L_t=Ag\,\overline{d(c/t)}\pmod t.
\]
The physical kernel there is \(e_t(L_t(w_1-w_2))\) on unit \(w_1-w_2=\kappa\bar q\bmod t\). Its fixed nonprincipal local multiplicative character component at \(t=u,V'\) is
\[
 \frac{\tau_t(\bar\chi_t)}{t-1}\,
          \chi_t(L_t)\,\chi_t(w_1-w_2).
 \tag{1}
\]
Use unit characters extended by zero at zero. Indeed Fourier expansion of \(e_t(z)\) on \(z\in\mathbb F_t^\times\) gives the scalar \(\tau_t(\bar\chi_t)/(t-1)\) with the convention \(\tau_t(\chi)=\sum_{x\bmod t}\chi(x)e_t(x)\). The exact \(p'\)-nonprincipal term on its unit argument is
\[
 e_{p'}(L_{p'} w_1)e_{p'}(-L_{p'} w_2)+\frac{1}{p'-1}.
 \tag{2}
\]
Retain the explicit inequality \(w_1\ne w_2\bmod p'\); at the two fixed characters the other two \(\kappa\)-unit gates are already enforced by zero extension. At primes where \(d\) is nonunit the whole physical kernel is zero. These projections act on the finite unit-\(B\) Kloosterman argument before weighting and commute with the finite Fourier transform in \(\ell\). At \(a_t=0\) the Kloosterman factor \(S_t(0,B')=-1\) is independent of unit \(B'\), so every involved local nonprincipal factor is **exactly zero** there. Thus the complete \(a\) sum is already unit-\(a\). Inverting the complete transform in (1) of [the smooth-\(\ell\) rerun] gives precisely the product of (1)–(2) on the original enlarged \(\ell\) rows; no omitted \(a\)-axis is restored. Local CRT scalars are the displayed \(c/t\) units.

## 2. Actual injectivity and the signed operator

Put \(m=uV'\) and \(\chi=\chi_u\chi_{V'}\) via CRT. The normalized additive Fourier transform of the convolution \(x\mapsto\sum_y\chi(x-y)F(y)\) diagonalizes it with multipliers \(\sum_z\chi(z)e_m(-bz)\). At a prime \(t=u,V'\) the latter has size \(\sqrt t\) on unit frequencies and is zero at zero: all nonzero local frequencies have identical magnitude by changing variable, so ordinary finite Parseval gives \(\sqrt t\) from the norm of the \(t-1\) unit values. Hence the counting-measure operator norm is \(\sqrt m\). The absolute product of the two scalar factors in (1) is \(\sqrt m/[(u-1)(V'-1)]\). Their product with the operator norm is \(m/[(u-1)(V'-1)]\ll1\).

For each inside slot, pool the genuine supported digit-denominator pair \((h,s)\) by \(h\bar s\bmod m\). The actual gates include \(0<|h|\ll_*H\), \((h,s)=1\), and \((s,c)=1\). A residue collision implies \(m\mid hs'-h's\); its absolute size is \(O_*(HS_i)<m\) by the true \(.012315\) gap from [the native second Gram]. Thus the two reduced signed fractions coincide, hence \(s=s'>0\) and \(h=h'\). Each \(s=pV\) has unique actual ordered prime roles. On each fixed row the real two-slot coefficient is the product of one-slot coefficients (the two actual smooth hat/chirps); any chosen exterior cutoff stays outside this product. No commonness across different outer \(\ell\)'s or primes is required in the following pointwise norm. Formula (2) consists of two separable inside coefficients of bounded size. In particular an arbitrary bounded one-slot coefficient or retained actual interval is harmless. Each pooled side has squared norm \(O_*(HS_i)\) by injectivity.

The inside exclusions \(p_1\ne p_2,\ V_1\ne V_2\) and \(w_1\ne w_2\bmod p'\) are kept by exact inclusion–exclusion over their three complementary equality tests. For any subset of equality tests, group both sides by the tuple of the specified equal labels. For fixed label tuple use the same convolution bound, then Cauchy over the tuple; the two sums of squared energies are still bounded by the original one-slot energies because they are disjoint partitions. This transfer also handles the empty tuple. The precise finite product outside the distinctness mask is just the displayed ratio kernel on all pairs of individual allowed slots; one does not assume \((\kappa,q)=1\) on an artificially inserted overlap. (Every \(s_i\) remains a \(c\)-unit, so that ratio kernel is defined.) Thus, with no \(\kappa\)-size cutoff, the bound per actual outside position is \(O_*(HS_i)\). There are \(O_*(N^2S_o)\) outside positions. Relative to \(N^2S_i^2S_o\) the bound is \(O_*(H/S_i)\).

## 3. Literal hard large-difference predicate

The same conclusion with a somewhat weaker power holds after imposing the actual \(|\kappa|>K_0=A^{.527000}\). Partition the left \(s_1\) interval into integer bins of width \(B=\lfloor A^{.150000}\rfloor\) and let \(s_*\) be a bin's lower endpoint. For \(\kappa>K_0\) the true predicate is \(h_1>(K_0+h_2s_1)/s_2\). Replace only the occurrence \(s_1\) in that **predicate's right side** by \(s_*\), keeping every phase, digit, residue, and actual arithmetic coefficient unchanged. The other ray uses the reflected inequality with \(-K_0\). In each ray the endpoints differ by \(O_*(HB/S_i)<1\). For fixed \(s_1,s_2,h_2\) the discrepancy thus affects at most \(O(1)\) true \(h_1\)'s. On these discrepancy terms take absolute values: per row there are \(O_*(H S_i^2)\) records, each of size \(O(m^{-1/2})\) from (1) and bounded (2). The normalized bound is \(O_*(H/\sqrt m)\).

For the binned predicate, within a left bin order the rows by the signed integer \(h_1\). At fixed right slot the allowed \(h_1\)'s form a terminal or initial interval. Its disjoint binary decomposition has \(O(\log A)\) nodes and at most one node per scale (or two for a general interval). At each scale of this decomposition, group the left slots by their row node and the right slots by their selected node. The group Cauchy argument of §2 applies to these groups simultaneously with the equality label tuple, with bounded total energy on the right and no overlap on the left within a level. At each bin the normalized convolution scalar is still \(O(1)\), and the bound is \(O_*(H\sqrt{S_i\#\{s_1\text{ in the bin}\}})\). Cauchy over all \(O(1+S_i/B)\) bins gives \(O_*(HS_i\sqrt{1+S_i/B})\) per outer row. After normalization this gives \(O_*(H/\sqrt{S_i B}+H/S_i)\). Nothing about the signs of entries in a triangular mask is assumed.

## 4. Literal interval cuts in the actual \(a\)

For the full \(a\)-sum no replacement of the original positive real weights was needed. To restrict to a consecutive interval \(I\subset(-c/2,c/2)\) of genuine Fourier integers, fix each row's \(W\) as in [the smooth-\(\ell\) rerun], with its exact real two-slot factors. By the one-dimensional Poisson identity the finite Fourier transform of the periodized samples \(W(\ell_0)\) at residue \(a\) is \(\sum_{j\in\mathbb Z}\widehat W(a/c+j)\). For \(a\in I\) all \(j\ne0\) terms are negligible after all polynomially many labels: \(|a/c+j|\ge |j|/2\), and the \(P\)-scale smooth weight, with its original real modes, has arbitrary decay. This is the only alias removed. Inverting the literal multiplier \(1_I(a)\) therefore gives, up to this negligible error, the exact weighted finite pairing with the kernel of §§1–3 at independent residue \(\ell\), and multiplier on each original \(\ell_0\)-sample
\[
       D_I(\ell-\ell_0)=c^{-1}\sum_{a\in I}e_c(a(\ell-\ell_0)).
\]
Its residue \(\ell^1\)-norm is \(O(\log(2c))\) by the elementary geometric progression bound. On each \((\ell_0,\ell)\), the genuine real weights are still evaluated at the **same** original \(\ell_0\) in both copies, not at \(\ell\). The phase uses \(d=u-\ell g\bmod c\), and is zero when this new \(d\) residue fails the unit test. The estimates in §§2–3 use no size restriction or recovery claim about this new \(d\), only the true units and the digit-frequency injection modulo \(uV'\), which is unchanged. Thus sum the absolute Dirichlet multiplier after the signed inside estimate, with only a logarithmic loss. Unions of boundedly many intervals use the same assertion. The complete \(a\) sum minus the symmetric small band gives the hard dense complement as well. No interval cut is passed across a different positive enlargement.

On the native frame, the controlling hard-cut exponent \(H/\sqrt{S_i B}\) is at most \(-.0711075\) (see checker), the discrepancy exponent \(H/\sqrt{uV'}\) is at most \(-.0948825\), and \(HB/S_i<1\) by a fixed power. A conservative relative bound \(O(A^{-.069})\) survives fixed sufficiently small soft losses, for one chosen character pair per outside record on the stated scope. The genuinely dense many-character covariance remains open.

[the smooth-\(\ell\) rerun]: first-box-original-native-smooth-l-poisson-a-axes.md
[the native second Gram]: first-box-original-native-primitive-second-gram.md
[Finite checker](check-first-box-original-native-smooth-l-fixed-two-characters.py).
