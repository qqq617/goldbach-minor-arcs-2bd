# Exact conductor omissions in the genuine unit ell frequencies

In the exact shifted linear comparison of 89999ff9, inherited from the factored primitive ell parent, restrict to the actual unit frequencies
\[
                 v=\nu+s j/\delta,\qquad (v,j)=1,\qquad j=dp .
\]
The smooth \(p\) is still composite or prime, \(d\) is a true prime, \((d,p)=1\), \((A,j)=1\), and \(\delta\mid p\) is the genuine signed divisor tag with \(\delta\le A^{.10}\). This note projects the **right Kloosterman coefficient** as a function on the complete group of unit \(v\bmod j\), before evaluating it in the original linear sample. In particular the actual g-packet \(H_p(v)\), the signed \(\delta\)-weights, the original \(\nu\)-arch, and the shifted \(s\) labels are not projected or replaced. The exact decomposition below removes the d-principal part and the p-character conductors \(f=p/m\) with \(m\ge A^{.0054}\). It does not bound the small-\(m\) primitive remainder, or a quadratic shift-energy sector.

## 1. Exact surviving conductors on the full unit group

For a modulus \(q\), write \(S_q(v,C)=\sum_{x\bmod q}^{*}e_q(vx+C\bar x)\). With \(\chi\) a character of its unit group, a normalized multiplicative Fourier coefficient in the first index contains the factor
\[
  \frac1{\varphi(q)}\sum_{v\bmod q}^{*}e_q(vx)\overline{\chi(v)}
               =\frac{\chi(x)}{\varphi(q)}\tau_q(\overline\chi),
                \qquad x\ {\rm a\ unit}.
\]
At \(\pi^e\parallel q\), a local character of conductor \(\pi^a\) with \(1\le a<e\) gives zero: for each unit residue modulo \(\pi^a\), the lift sum against the additive phase at unit \(x\) vanishes. A principal local character gives \(c_{\pi^e}(x)\), which is \(-1\) for \(e=1\) and zero for \(e\ge2\). These are exact local statements including \(\pi=2\). By CRT every possibly nonzero character at \(p\) is induced from a primitive character at \(f=p/m\), where \(m\) is a squarefree unitary divisor of \(p\): \((m,p/m)=1\). Conversely this characterization is used only as a necessary condition, allowing an empty primitive space at some small \(f\).

Let \(\Pi_d\) denote the principal projection on the d-coordinate, and for each such \(m\) use the complete \(\Pi^{(p)}_{p/m}\) onto characters of that exact p-conductor. It is the full multiplicative unit mean on the m-coordinate followed by the exact primitive-character projection on \(f\). The projections are defined before sampling and commute between d and p. Let the small and large projections on the p-coordinate be the sums over \(m<D_0\) and \(m\ge D_0\) respectively, with \(D_0=A^{.0054}\). On the actual right coefficient \(\mathcal G_j(v)\) their sum is the identity when \(v\) is a unit modulo \(j\). Thus the exact unit coefficient splits into
\[
       \Pi_d\mathcal G_j
      +(I-\Pi_d)\Pi^{(p)}_{\rm large}\mathcal G_j
      +(I-\Pi_d)\Pi^{(p)}_{\rm small}\mathcal G_j .
\]
Every term is evaluated on precisely the same original unit \(v=\nu+s j/\delta\), with the same real and integer weights. This is a decomposition of a linear term, not use of projection as a contraction in a restricted sample.

## 2. The full d-principal term

In each distinct-right leg put \(R=rr'\) and \(B=b_r r'-b'_{r'}r\), with the inherited nonzero short signed digits. Then \(B\ne0\) and \(C=-AB\overline R\bmod j\). The CRT d-factor in \(S_j(v,C)\) is \(S_d(v\bar p,C\bar p)\), and its uniform unit mean in \(v_d\) is exactly
\[
    -\frac{c_d(B)}{d-1}
            =\frac{1}{d-1}-\frac{d}{d-1}1_{d\mid B}.
\]
Indeed \(\sum_{v_d}^{*}e_d(v_d x)=-1\) at every unit \(x\). The p-factor has size \(O_\epsilon(A^\epsilon\sqrt S)\) by composite-modulus Kloosterman Weil, since \(v\bmod p\) is a unit, irrespective of \(B\). For the first term the \(d\)-weight is \(O(1/N)\); for the second fix the original \(r,r',b_r,b'_{r'}\) and recover divisor-many \(d\) from the nonzero integer \(B\), keeping all d-unit restrictions. At fixed \(\delta\) there are \(O(S/\delta)\) available multiples \(p\), \(\delta\) shifts, and absolute \(\nu\)-arch mass \(O(L)\) with \(L=FS\). The prefactor is \(O((L\delta)^{-1})\). Use the absolute bound \(O_\epsilon(A^\epsilon G)\) on the actual g-packet, and sum the harmonic divisor factor. Both terms therefore cost, relative to \(N^2S^3\),
\[
                \ll_\epsilon A^\epsilon G K^2\sqrt S/N^2 .
\]
This is at most \(A^{-.0968025+\epsilon}\) on the enclosing corners. No fixed d or p prime character assertion beyond the actual prime \(d\) is used.

## 3. Exact m-mean, lift, and energy factors

Fix a squarefree unitary \(m\mid p\), put \(q=j/m=df\), and let \(v_q=v\bar m\bmod q\). CRT at \(m,q\) and the full uniform \(m\)-unit mean give
\[
 \frac{\mu(m)}{\varphi(m)}c_m(B)\,
                  S_q\!\left(v_q,-AB\overline{mR}\right).
\]
Indeed for each unit \(x\bmod m\), the sum over unit \(v_m\) is \(c_m(x)=\mu(m)\), and the remaining \(x\)-sum is \(c_m(B)\) since all the extra scalars are units. After this mean apply the primitive-character projection at \(f\), and optionally \(I-\Pi_d\) at \(d\). Changing the unit coordinate by the fixed scalar \(\bar m\) commutes with these character projections. On the complete \(q\)-unit group they are contractions. Expand \(c_m(B)=\sum_{t\mid m,\ t\mid B}t\mu(m/t)\), retaining all terms; the signs are taken absolutely only for the estimate of this already projected component.

For a fixed \(t\), the underlying reduced additive transform has its physical coefficient on \(x\bmod q\) a unit, with right phase \(e_q(-Y_0B\bar R)\), \(Y_0=A\overline{m x}\bmod q\), and the true restriction \(t\mid B\). On imposing the last restriction by a complete average \(t^{-1}\sum_{k\bmod t}e_t(kB\bar R)\), write \(k/t=k_0/t'\) for \(t'\mid t\), including the trivial \(t'=1\) case. Here \(q,t'\) are coprime. CRT lifts \(Y_0,k_0\) to units on \(c=q t'=j/b\), \(b=m/t'\), with
\[
                Y\equiv t'Y_0\pmod q,\qquad
                Y\equiv -qk_0\pmod {t'}.
\]
At each \(t'\), this is a bijection to all \(Y\bmod c\) units. The right requirement \(r\nmid j\) is exactly \(r\nmid c,\ r\nmid b\). If \(D_b(c)\) is the unit \(Y\)-sum of the square of the right product minus its true equal-right-prime part with this fixed extra exclusion \(r\mid b\), Jensen bounds the reduced physical squared norm by
\(t^{-1}\sum_{t'\mid t} D_b(c)\).
All right caps are the unchanged two fixed common real mode families. This step includes the same-right-prime subtraction **before** Jensen; no additional restriction on actual right labels is imposed.

At fixed \(j,\delta\) the shifted arch windows inject into \(v\bmod j\) after the same effective \(\nu\)-truncation as in 89999ff9 (\(L A^\eta=o(j/\delta)\)). In bounding the second squared norm, complete over the entire **unit** group at \(j\), rather than pretending distinct \(v\)'s project to distinct \(v_q\)'s. This contributes exactly \(\varphi(m)\) complete copies of the unit group at \(q\). The square of the scalar \(t/\varphi(m)\), that factor \(\varphi(m)\), reduced additive Parseval \(q\), and Jensen \(1/t\) give the combined coefficient
\[
                       q\,t/\varphi(m).
\]
The primitive-character projection and (if used) the complementary \(d\)-projection are contracted in the complete \(q\)-unit Fourier norm before extending it positively to all additive \(v_q\bmod q\) for Parseval. Thus the final squared energy at each \(t'\) is at most \(O_\epsilon(A^\epsilon j/m)D_b(c)\), since \(t\le m\) and \(m/\varphi(m)\ll_\epsilon A^\epsilon\).

## 4. Pooling and the true cutoff

For each fixed \(m,\delta,t\), the first squared g-packet mass over actual \(d,p,s,\nu\) is \(O_\epsilon(A^\epsilon C_* L G (m,\delta)/m)\), \(C_*=NS\): there are \(O(C_* (m,\delta)/(m\delta))\) actual \(d,p\), \(\delta\) shifts, and the original shifted-window mass \(O_\epsilon(A^\epsilon LG)\) per shift by complete p Parseval. The nonempty lcm divides \(p\asymp S\), so endpoints are included. The unit \(v\) restriction can only reduce this first positive norm, and the arch stays an unshifted \(\nu\)-arch throughout. With the true \(P/(j\delta)\), the second factor above, and \(\sqrt{\sum_{t'} E_{t'}}\le \sum_{t'}\sqrt{E_{t'}}\), the absolute linear bound is
\[
 A^\epsilon\sqrt{NG/F}\sqrt{C_*}
      \sum_{m\ge D_0,\delta,t,t'}
       \frac{\sqrt{(m,\delta)}}{\delta m}
       \left(\sum_{d,p\ {\rm actual}}D_{m/t'}(j/(m/t'))\right)^{1/2}.
\]
For fixed \(b=m/t'\), every \(j=b c\) enumerates only divisor-many \(d,p,m,\delta,t,t'\). Also \(\sum_\delta (m,\delta)/\delta^2\ll_\epsilon A^\epsilon\), and on the multiples \(b\mid m,\ m\ge D_0\) the weight square sum is at most \(A^\epsilon/[b\max(b,D_0)]\). Use the same pinned #522(1) calculation as 20244d41 at \(c\asymp C_*/b\), which lies within \(1\le c\ll S^3\) with slack at the upper endpoint. The caps remain fixed per mode, the right primes \(r\mid b\) are fixed exclusions at fixed \(b\), and the genuine unit \(Y\)'s retain exactly the diagonal-accounted product. Consequently
\[
 \sum_{c\asymp C_*/b}D_b(c)
       \ll_\epsilon A^\epsilon (SK)^2 C_*^2
                      \left(b^{-2}+\gamma\right),\qquad \gamma=SK/N^2.
\]
Cauchy at fixed \(b\) followed by the \(b\)-sum gives relative cost
\[
   \ll_\epsilon A^\epsilon \frac K{\sqrt S}\sqrt{G/F}\,
                  \left(D_0^{-1/2}+\sqrt\gamma(1+\log A)\right).
\]
Both sums at the \(b\)-endpoint follow on splitting \(b\le D_0\) and \(b>D_0\). Their enclosing exponents are at most \(-.0000575\) and \(-.0609475\), respectively. All arch tails and mode and divisor losses can be taken smaller than the strict margins. The projection left over on the genuine unit frequencies combines a nonprincipal \(d\)-character with a p-character whose omitted factor \(m<D_0\). This statement makes no transfer to the high-response or quadratic shift ledger.

[Finite Gauss, CRT lifts, projection normalizations, and exact exponent checker](check_first_box_ell_unit_conductor.py).
