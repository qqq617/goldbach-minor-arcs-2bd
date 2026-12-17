# #478 completed rank-one right row: large gcd of the new right index

Use the exact [right η completion](2026-12-17-478-native-holo-rankone-effective-f-right-completion.md), §§1–2, in its original \(\kappa=2\), formal rank-one \(d_{\rm phys}=E=1\), unit b, trivial terminal, no auxiliary, Hecke divisor 1, \(f\perp L\) chart. Keep the same true four primes, actual \(p\)-unit compact left digit, two neutral centers and right unit fibres, original physical \(u+v^\sharp<.001000\), moderate positive Hankel dyads \(A^{-.001000}\le\mu,\lambda\le A^{.001000}\), and \(X<A^{.002000}\). There is **no upper cutoff on the effective conductor m** in this note. Pay the new completed-side selector
\[
                   D=(k,q)\ge A^{.241000},
              \qquad q=m L,\quad m=f/(f,A\gamma).
\]
The k is after the exact right η Poisson. It is not an original \(q_b\) condition, an old spectral-right index cut, a restriction on original b, or a transfer between earlier m selectors. Ordinary large-m small-D, in particular \(k\perp q\), remains open.

## Local bound and actual endpoint

Fix \(f,\gamma,g\) and the true auxiliary unit-IE divisor \(d\mid f_{\perp m}\), so \(d\) is unit q. Put \(n=A\gamma/(f,A\gamma)\), a q-unit. The exact completed kernel is \(S_q(-n\bar d,k)\) with the usual unnormalized Kloosterman sums. All genuine refinements now act on the same completed scalar. If \(v_\lambda(q)=e\ge2\) and \(\lambda\mid k\), the local \(S_{\lambda^e}\) is exactly zero. Indeed partition its unit variables as \(x=x_0+\lambda^{e-1}j\), \(j\bmod\lambda\); the inverse expansion modulo \(\lambda^e\) is \(x_0^{-1}-\lambda^{e-1}j x_0^{-2}\). The inner geometric sum in j vanishes because the first inverse coefficient is unit and the linear coefficient divisible by \(\lambda\), including at \(\lambda=2,e=2\). CRT scale factors are units and do not change these properties. If \(v_\lambda(q)=1\) and \(\lambda\mid k\), the local factor is exactly \(-1\), since unit inversion permutes all nonzero residues. Consequently every nonzero surviving term has \(D\) squarefree with \((D,q/D)=1\), and the standard unit-first-argument bound at the unmarked part gives
\[
                    |S_q(-n\bar d,k)|\ll_* \sqrt{q/D}.
\]
No standalone factor \((q,k)^{1/2}\) is taken, and replacing a marked local factor by its actual \(-1\) needs no additional deletion of signs.

The exact positive real right cap requires \(k\ne0,\ |k|\ll K'=dq/T_\eta\) (or the reflected sign), \(T_\eta=Lf/N_v\). At each fixed D, relax the exact gcd to \(D\mid k\) **after** this local estimate. The number of nonzero multiples in the actual cap is \(O(K'/D)\), with no +1: if \(C K'<D\) it is empty. The front \(T_\eta/(dq)=1/K'\) of right Poisson thus leaves \(D^{-1}\). All g phases are bounded by the original normalized \(O_*(1)\) absolute g mass; no g-period or g derivative estimate is used here. The Bessel front remaining after the two arch evaluations is \(a(X)=\min(X^2,X^{1/2})\) as in the parent. Thus after unit d and exact D tags the bound relative to the fixed \(R_x/\sqrt A\) arch is
\[
                   \ll_* a(X)\sqrt{m L}\,A^{-3(.241000)/2}.
\]
The unit IE uses only divisor-level many actual \(d\mid f_{\perp m}\), with unchanged Möbius coefficients; the ≥.241 D count is only over genuine \(D\mid q\), also divisor-level on the same polynomial-height dyads. The usual finite f tail order from the parent is retained. No d or D is counted as a second independent mass or harmonic measure.

## Actual f dyads and strict corner

For each true prime tuple there are \(O(HM/p)\) pairs \((\ell,j)\) at the exact compact \(\gamma=\ell Q+j p\) (again \(M/p\gg1\)), and at fixed such pair and m, f is m times a divisor of the nonzero \(|A\gamma|\ll A^{1.446}\). Multiplying by the exact \(R_x/(HQ)\) cancels the digit count, as before. On a given f-dyad \(U\) necessarily \(m\ll U\). Use \(\sum_{m\ll U}\sqrt m\ll U^{3/2}\) and the exact scale
\[
   a(F_*/U)U^{3/2}\ll F_*^{3/2}.
\]
For \(U\le F_*\) the left side is \(F_*^{1/2}U\); for \(U\ge F_*\) it is \(F_*^2/U^{1/2}\). Thus the small-X f sums even have geometric decay beyond \(F_*\), and both signs of k are covered. None of this uses the former \(m\le A^{.170000}\) or .190 restrictions.

The same \(\sqrt A\) cancellation and original \(R A\sqrt{KY/A}\) normalization give relative bound
\[
        \ll_* {S^4\sqrt L\over R A}\,
                    F_*^{3/2} A^{-3(.241000)/2}.
\]
For the upper \(F_*\), write \(y=Y/T_{\rm Vor}\) on the original scalar dyads and \(z=M_0/(HS^2)\). The true \(K=FS^2 A^{-u}/z\), \(T_{\rm Vor}\asymp S^4/(Hz)\), and \(AFH=N^2S^2\) give
\[
 F_*\asymp \frac NF\sqrt{\mu\lambda}\,z\,A^{u/2}y^{-1/2}
           \ll_*\frac NF A^{.001500}.
\]
The two Hankel ratios give at most \(A^{.001000}\); \(u+v^\sharp<.001000\) contributes at most \(A^{.000500}\); \(z\lesssim_*1\) already on the original support. Thus the exponent is
\[
 4\sigma+h_0-1+\frac32(\nu-f_{\rm g}+.001500-.241000).
\]
Its exact maximum on the true six independent ±5-millionth corners is \(-4057/(2\cdot10^6)\). Take any fixed technical slack below that margin. In particular any two true primes dividing k automatically satisfy this completed-side selector, but it also includes large composite overlap from m. It does not close the generic high-m signed complement.

[Exact finite and corner checker](check_478_rankone_effective_f_right_large_gcd.py).
