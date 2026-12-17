# The factored primitive ell-pole and two genuine dual axes

Start with the factored primitive parent of dd16b3de. The result below uses **another positive enlargement of that parent** and is a sufficient signed comparison for it. The \(d\)-slot remains a true prime; \(p\) is the actual auxiliary smooth integer, and no estimate here assumes it prime. The genuine both-active dual still remains.

## 1. Positive tuple support, smoothing, and unit padding

At fixed real mode and signed dyad \(0<|g|\asymp G\ll F\), reclock the actual factored positive sample as \(t=dp,\ u=d+\ell g\). Enlarge from each supported \((u,g,t)\) to the sum over its available \(d,p,\ell\) witnesses only in the **nonnegative squared norm**. The true \(d\asymp N\) prime is an \(A\)-unit, \(p\asymp S\) is the auxiliary integer, and \(\ell\asymp P\). Retain \((p,Ag)=1\), \((p,\ell)=1\), \((t,u)=1\), and the right summand gates \(r\nmid p\). The \(g\) is automatically a unit at \(d\) (nonzero and smaller than \(d\)). Thus \(t\) remains an \(Ag\)-unit.

Now in this positive tuple sum enlarge the \(\ell\)-coordinate to an entire smooth positive interval at scale \(P\), with a smooth cap on \(u=d+\ell g\asymp N\), retaining the stated integer unit gates. The composite \(u\)'s introduced by this enlargement are lawful: \((u,t)=1\) is still explicitly kept, so the original modular inverse is defined; all positive \(u\asymp N\) are smaller than right \(r,r'\asymp S\), hence are units at these right primes. One does not need \(A\) to be a unit at the enlarged \(u\). The raw b-Poisson count of dd16b3de still works: \(t z-Ag\) never vanishes since \(t>1\) and \((t,Ag)=1\), and the actual \(z\)-class modulo \(u\), even a nonunit class, has \(O_\epsilon(A^\epsilon V)\) effective lifts. Each nonzero integer \(tz-Ag\) recovers divisor-many right primes. In particular \(\sum_r |U_r(t)|\ll_\epsilon A^\epsilon S\) and each slot separately is \(O_\epsilon(A^\epsilon K)\), uniformly on these new tuples. These facts also hold when the \((p,\ell)\)-gate is relaxed for an artificial divisor term below.

Remove \(d\mid p\) at this positive stage by the raw bound: at fixed \(d\) there are \(O(S/N)\) such \(p\) instead of \(O(S)\), giving ratio \(O_\epsilon(A^\epsilon/N)\) against \(N^2S^3\) after canceling the inherited outside \(F\). No prime property of \(p\) is needed. Thus \(Q=dp\) has coprime factors. The genuine \(r=r'\) diagonal has pointwise bound
\(\sum_r |U_r|^2\ll_\epsilon A^\epsilon K S\)
by the two displayed slot bounds, hence ratio at most \(A^\epsilon K/S\) on the \(O(NGPS)\) positive tuples. Only now open the distinct original right primes \(r,r'\).

## 2. Exact single pole and signed tags

Put \(R=rr'\), \(B=b r'-b'r\) for the actual signed two b-slots, and \(C=-AB\overline R\bmod Q\). Here \(r,r'\) do not divide \(Q\), \(A\) is a \(Q\)-unit, and \(B\ne0\) since the nonzero b's are shorter than every right prime. Put \(a=d\,\bar g_p\) as an integer representative modulo \(Q\), so \(a\equiv0\pmod d\) and \(a\equiv d/g\pmod p\). Then \(g(\ell+a)\equiv u\pmod Q\). Reciprocity of the exact paired phase gives
\[
  e_{uR}(AgB\overline Q)
      = e\!\left(\frac{AgB}{u R Q}\right)\,
                         e_Q(C\,\overline{\ell+a}).
\]
The unit condition on the latter pole is **exactly** \((\ell+a,Q)=1\) since \(g\) is a \(Q\)-unit. The real exponent has scale
\(A G K/(N^2S^2)\ll_{\log}1\).
In normalized smooth variables it is the product of the first right phase
\(e(Ag b/(u r Q))\) and the conjugate of the corresponding \(b',r'\) phase. Split the signs of \(g,b,b'\), extract common real modes on their compact normalized intervals and those for \(u,d,p,r,r'\), and keep the two right amplitudes on their original caps. The mode envelopes are integrable with the inherited subpower losses since the displayed real exponent has bounded scaled derivatives. The remaining left arch is smooth in \(\ell/P\) with a uniform derivative envelope: \(\partial_{\ell/P}(u/N)=gP/N=O(1)\), and the positive \(u\)-cut is supported away from zero. This separation does not assume that either of the actual right amplitudes is constant in its right prime.

Use the exact signed sum \(1_{(\ell,p)=1}=\sum_{\delta\mid p,\ \delta\mid\ell}\mu(\delta)\). For \(\delta>B_0=A^{.10}\), return to the positive sum of raw squares with \(\delta\mid p,\ell\), taking absolute values of the Möbius coefficients there. The unit gates \((Q,Ag)=1\) and \((u,Q)=1\) are retained; \(\ell\) itself need not be a unit at \(p\) in such artificial terms. Since \(\ell\) lies on a nonzero dyadic interval, nonempty \(\delta\) are \(O(P)\), and the \(p,\ell\) counts are \(O(S/\delta)\) and \(O(P/\delta)\). The raw pointwise bound of section 1 gives ratio \(O_\epsilon(A^\epsilon/B_0)\). This estimate is for expanded signed tags and not a physical small-prime selector.

For the remaining exact \(\delta\mid p\), let \(W(\ell/P)\) denote the current smooth ell arch, allowing its fixed left parameters. Complete the genuine \(\ell\)-progression, without a cutoff on its Fourier index before Poisson:
\[
 \sum_{\substack{\ell\in\mathbb Z,\ \delta\mid\ell\\(\ell+a,Q)=1}}
 W(\ell/P)e_Q(C\,\overline{\ell+a})
 =\frac{P}{Q}\sum_{\nu\in\mathbb Z}\widehat W(P\nu/Q)
                 e_p(-\nu\bar g)\,\mathcal S_{Q,\delta}(\nu,C;a),
\]
where
\[
 \mathcal S_{Q,\delta}(\nu,C;a)=
  \sum_{\substack{x\bmod Q\\(x,Q)=1\\x\equiv a\ (\delta)}}
                 e_Q(\nu x+C\bar x).
\]
Indeed \(x=\ell+a\), the Fourier convention is the usual negative sign, and \(e_Q(-\nu a)=e_p(-\nu\bar g)\) exactly. The arch has rapid tails on \(|\nu|\ll Q/P\asymp FS\); in particular sums on a subprogression with step \(L\) have absolute arch weight \(O(1+FS/L)\). The p phase has unit modulus, and its actual \(g\)-dependence is not deleted. The true CRT factorization is
\[
 \mathcal S_{Q,\delta}=
 S_d(\nu\bar p,C\bar p)\,
 \mathcal S_{p,\delta}(\nu\bar d,C\bar d;a).
\]
The parameter \(a\) is a unit modulo \(p\), hence also modulo \(\delta\). No artificial inverse of \(\delta\) at a nonunit is taken.

## 3. Two strict axes, leaving the both-active sum

If \(d\mid\nu\), the first factor is Ramanujan and bounded by \((B,d)\). Expanding the p-restriction in its exact average over additive labels modulo \(\delta\) and applying composite-modulus Weil gives the second bound \(O_\epsilon(A^\epsilon\sqrt p\,\sqrt{(B,p)})\). This uses \((C,Q)=(B,Q)\) due the actual unit gates and is uniform in the additive label. There are \(O(FS/N)\) arch mass in the \(d\)-multiples. Sum the divisor-many \(\delta\)'s and use
\(\sum_{d\asymp N,\ p\asymp S}(B,d)\sqrt{(B,p)}\ll_\epsilon A^\epsilon NS\),
from nonzero \(B\) and the exact elementary divisor bounds on integer counts (keeping the prime \(d\) only decreases them). With the prefactor \(P/Q\) and original \(r,r',b,b',g\) counts, the target ratio is
\[
                        \ll_\epsilon A^\epsilon\, GK^2\sqrt S/N^2 .
\]

If \(p/\delta\mid\nu\), the p-additive phase is constant on the actual \(x\equiv a\pmod\delta\). Invert \(x\) in the restricted Ramanujan sum: \(y\equiv\bar a\pmod\delta\), \((y,p)=1\). Expanding the unit condition with an auxiliary \(e\mid p\), only \((e,\delta)=1\) survives. For such \(e\), the integer progression \(y=e v\) gives zero unless \(p/(e\delta)\mid C\); in that case its magnitude is \(p/(e\delta)\). Thus
\[
 |\mathcal S_{p,\delta}(\nu\bar d,C\bar d;a)|
              \ll_\epsilon A^\epsilon(B,p/\delta).
\]
This is not a uniform Weil estimate with the modulus p artificially lowered. At \(d\) use Weil \(\ll \sqrt N\sqrt{(B,d)}\). There are \(O(F\delta)\) arch mass on these \(\nu\)'s. Crucially, for each fixed retained tag, write \(p=\delta v\) and average \((B,p/\delta)=(B,v)\) over \(v\asymp S/\delta\); this gives \(O_\epsilon(A^\epsilon S/\delta)\), not an estimate with \((B,p)\). The resulting \(1/\delta\) cancels the \(F\delta\) in the dual count. Summing the \(O(B_0)\) retained tags yields target ratio
\[
                        \ll_\epsilon A^\epsilon\, GK^2B_0/(\sqrt N S).
\]
Both estimates use absolute bounds on their indicated sectors, so one can assign the intersection, including \(\nu=0\), to the first axis. At the enclosing corners their exponents are at most \(-.0968025\) and \(-.012005\) for \(B_0=A^{.10}\), respectively. The same-right sector, \(d\mid p\), and discarded large divisor tags were paid at their own positive/absolute stages.

This leaves the actual signed both-active ell-dual expression, \(d\nmid\nu\), \(p/\delta\nmid\nu\), with the original \(B=b r'-b'r\), signed small tags, and genuine \(e_p(-\nu\bar g)\). No old broad tuple or proof of the remaining covariance is asserted.

[Exact finite pole, p-axis arithmetic and corner checker](check_first_box_factored_ell_pole.py).
