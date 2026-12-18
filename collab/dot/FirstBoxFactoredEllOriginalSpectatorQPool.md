# Pool the actual q witnesses in the spectator-weighted variance

This is an exact stronger sufficient comparison for the [original spectator variance](FirstBoxFactoredEllOriginalSpectatorVariance.md), plus three **strict scoped terms**: the fully equal term of the new variance (including equality of q), a same-active-product equal-modular-slope cross, and a same-q equal-modular-slope cross with one shared active prime. It leaves the genuine aggregate covariance open. No response or other output-dependent mask is used inside q; the original local-principal corrections and comparison boundaries are unchanged.

## 1. Exact permutation and the same original q scalar

Keep the genuine \(g,e,G,J,b\) and cap modes, fixed coloring, ordered spectator \(P_s=p_3p_4\), active \(R_s=p_1p_2\), \(m=P_sR_s\), \(Q=S/b\). As in the parent x-Poisson proof, \(h=R_s\eta+P_s k\) with \(0\le\eta<P_s\), and \(E_{P_s}(q\eta), E_{R_s}(qk)\) use the actual centered digit arrays \(D_p\). Every original \(q\) is a unit at its true right primes, \((q,A)=1\), and \(q\asymp Q\). Permute the finite spectator coordinate by
\[
 s=q\eta\bmod P_s,\quad 0\le s<P_s,\qquad
 \lambda=(q\eta-s)/P_s,\quad t=R_s\lambda+q k .
\]
Then \(\ell=qh=R_s s+P_s t\) is an **actual integer**, \(E_{R_s}(qk)=E_{R_s}(t)\), and the original real arch \(\widehat W(qh/m)\) is precisely \(\widehat W(s/P_s+t/R_s)\), independent of q in these labels. Conversely, at fixed \(P_s,s,R_s,t,q\) with the actual q-unit gates and \(q\mid\ell\), take \(\eta=s\bar q\bmod P_s\) in the prescribed interval and \(\lambda=(q\eta-s)/P_s\). Then \(k=(t-R_s\lambda)/q\) is integral because \(P_s(t-R_s\lambda)\equiv\ell\bmod q\), and we recover the original h and short j. The spectator coefficient is exactly \(E_{P_s}(s)\), with no remaining q-dependence. The active zero removal gives \(s\in U_{P_s},t\in U_{R_s}\) on live outputs, hence \((\ell,P_sR_s)=1\) and in particular \(\ell\ne0\).

The q factor from x-Poisson is still the **original q**, extracted as \(Q(q/Q)\) with its actual \(w_q(q/Q)\). It stays inside the q sum multiplying each true divisor witness with the same \(A\)-unit, original q-scale and full right-prime gates; no q scalar is replaced by a permutation average. The true left phase is
\[
 S_w\!\left(n_0,\frac{A'}{be}\frac{h}{P_sR_s}\right),
       \qquad h=(R_s s+P_s t)/q\in\mathbb Z.
\]
The division by q is **integer division before reducing modulo w**, since q need not be a w-unit. Here \(P_sR_s\) is a genuine w-unit as before.

Thus the entire linear term in this mode is \(Q\sum_{P_s,s}E_{P_s}(s)L^{\rm pool}_{P_s,s}\), where \(L^{\rm pool}\) contains the actual q scalar and sums \(q,w,n_0,R_s,t\) inside, retaining \(P_*/(ew)\), the original d,n cap, and the real arch above. Set
\[
 {\cal V}_{q}=\sum_{P_s,s}|E_{P_s}(s)|\,|L^{\rm pool}_{P_s,s}|^2 .
\]
With the exact centered \(\ell^1\) digit norms, \(\sum_{P_s,s}|E_{P_s}(s)|\ll_*S^2K^2\). Hence the new Cauchy bound is \(Q S K\,{\cal V}_{q}^{1/2}\), and the strict sufficient target is
\[
             {\cal V}_{q}\ll_* A^{-.0108} C^4(SK)^4/(S^2Q^2K^2).
\]
There is no additional Q in the first factor. This moves the true q sum inside the variance; it does not assert that unequal q terms are diagonal or small.

## 2. Fully equal including q is strictly paid

Take the fully equal original labels \((q,w,n_0,R_s,t)\) in the new square. For each fixed actual q the spectator permutation is a bijection; the fully equal variance quantity is bounded by **the same** \(S^4K^4 P^2J_0/e^2\) as in the parent proof. In particular that proof used exact nonzero \(\ell=qh\), actual divisor multiplicity, and \(\|D_p\|_1,\|D_p\|_2\) of the centered digit coefficients, including the full harmonic corrections. It did not require a sparse-support substitution for s. The new Cauchy prefactor, however, is \(Q S K\), not \(Q S\sqrt Q K\). Thus the fully equal contribution relative to \(C^2(SK)^2\) is at most
\[
 \ll_* \frac{P\sqrt{J_0}\,Q K}{e N^2 S}
      \ll_* \frac{K}{b N\sqrt F\,e\sqrt G}.
\]
The enclosing worst exponent is \(\sigma/2+3q_*/2-z/2-1=-.1511325\) at the worst corner, with summable logarithmic \(b^{-1}\) even for the unweighted sample-bound sum. In the actual original linear use \(b^{-1}\) weights the square root of the sample bound, so this term is strict there a fortiori. The term with q unequal is not part of this payment, even if some other labels agree.

## 3. Same-R, same-w, genuine distinct angles with equal modular value

First record the exact generic spectator lock in a cross **before any sum**: at the same \(P_s,s\),
\[
 P_s\mid R_s'\ell-R_s\ell',\qquad
          \ell=R_s s+P_s t,\quad \ell'=R_s' s+P_s t'.
\]
In particular \(P_s\mid R_s' q h-R_s q'h'\) in integer variables, with no claim that it divides the same difference without the q factors. The true active t support is \(|t|\ll_*R_s\) because \(0\le s/P_s<1\) and the original \(\widehat W(s/P_s+t/R_s)\) is Schwartz; both signs occur. A full number of periods in \(t\bmod R_s\) incurs only \(A^{o(1)}\) with the actual tails.

Hold the same \(P_s,s,R_s\). The rational slopes \(h/(P_sR_s)\) are reduced, since \(h=\ell/q\) is a unit at \(P_sR_s\). More generally equality of two such slopes at fixed \(P_s,s\) forces the same active product and same h by the reduced denominator; then \(q h\equiv q'h\equiv R_s s\bmod P_s\). Since h is a true \(P_s\)-unit from the spectator zero removal and \(q,q'\ll S<P_s\), this forces \(q=q'\), hence \(t=t'\). With the fixed color roles each active product has its original bounded labels.

Select in the exact new square the terms with the same active \(R_s\), same true \(w\), distinct actual \((q,t)\ne(q',t')\), and equal left modular argument. Because \(A',b,e,P_s,R_s\) are genuine w-units, this is precisely \(w\mid h-h'\). The previous injectivity shows \(h-h'\ne0\), so recover w divisor-wise **before** taking the n₀ and n₀′ sums. This works with \(q,q'\) sharing factors with w as before. At fixed recovered w the complete Weil product and
\(\sum_{n_0\ne0,\ |n_0|\asymp J_0}\sqrt{(n_0,w)}\ll_* J_0\) give an upper bound \(P^2 J_0^2/(e^2 W)\) including the two exact \(P_*/(ew)\) factors. The gcd bound follows by divisor expansion using only genuine nonzero n₀; a nonempty integer interval has \(J_0\gg1\) up to cap constants.

For fixed \(P_s,s,R_s,t\), the genuine q witnesses are divisor-many since \(\ell\ne0\). After replacing the remaining coefficient by its absolute value, use
\[
 \sum_{P_s,s,R_s} |E_{P_s}(s)|
       \left(\sum_{|t|\ll_*R_s}|E_{R_s}(t)|\,\tau(|R_s s+P_s t|)\right)^2
       \ll_* S^4 K^6
\]
by complete CRT over the same actual s and t, with the centered \(\ell^1\) bounds for both products. This is not a claim of uniform sparsity of t. It includes all signs, all q gates still valid or positively relaxed, and all harmonic corrections of the genuine active coefficient. Applying the new Cauchy front to the absolute bound for this sector gives relative
\[
 \ll_* \frac{Q K^2 P J_0}{e N^2 S\sqrt W}
      \ll_* \frac{K^2}{b N^{3/2}\sqrt g}.
\]
The worst exponent is \(z/2+2\sigma+2q_*-2\le-.129605\), and the harmonic sample b-sum is harmless. This bounds one actual **signed variance sector** by its absolute value; it is not a norm for an arbitrary entrywise mask. Same true rational slope with unequal n, unequal modular slopes, unequal w, and \(R_s\ne R_s'\) remain outside this particular estimate; the next section treats one specified part of the latter.

## 4. Same q, same w, one shared active prime and true modular equality

This is a separate sector: \(R_s\ne R_s'\) share exactly one actual right prime, \(q=q'\), \(w=w'\), and their true modular w arguments coincide. Fix \(P_s,R_s,R_s',t,t'\) first. The integer
\[
                           \Delta_t=tR_s'-t'R_s
\]
is **nonzero**. Indeed on live active terms \((t,R_s)=(t',R_s')=1\) by the exact zero output removal of each centered slot. This holds even if the active coefficient at some unit comes entirely from the compensating harmonic, not a physical digit spike. Equality of the two reduced rationals \(t/R_s,t'/R_s'\) would force equal denominators, excluded here. A live common \(q\) divides \(\Delta_t\), since \(q\mid R_s s+P_s t,\ R_s's+P_s t'\), and \((q,P_s)=1\). At the same actual w,
\[
 R_s'h-R_s h' = P_s\Delta_t/q
\]
as an integer. Equality of the modular left slopes gives \(w\mid R_s'h-R_s h'\), and hence \(w\mid\Delta_t\) after multiplication by q and using \(P_s\) a w-unit. Again there is no need to suppose q is invertible at w. Both q and w can therefore be recovered divisor-wise **before summing s**. Since these ratios are distinct this is a genuine cross.

At each true recovered q, the condition \(q\mid R_s s+P_s t\) puts \(s\in[0,P_s)\) in one progression modulo q. The step q is a unit at both spectator primes. Complete at **one** spectator p: the other centered slot is bounded pointwise by \(O(1)\), and along this AP each residue modulo p occurs \(O(1+P_s/(q p))=O(b)\) times. The exact spectator weight thus sums to
\[
          \sum_{\substack{0\le s<P_s\\R_s s+P_s t=0\ (q)}} |E_{P_s}(s)|
              \ll_* b\sum_{v\bmod p}|D_p(v)|\ll_* bK.
\]
This includes both centered harmonic pieces and uses no two-prime completion nor independence of s and the active slopes. The remaining true q and w gates and the smooth real support may be dropped only in the positive upper bound after this recovery.

There are \(O(S^2)\) spectator products and \(O(S^3)\) ordered active pairs of products sharing one prime. In the effective real support \(|t|\ll_*R_s,\ |t'|\ll_*R_s'\), use the two exact active \(\ell^1\) bounds \(O_*(K^2)\) each. Thus the weighted combinatorial count is \(\ll_* b S^5 K^5\). The same selected-w Kloosterman product factor from §3 is \(P^2J_0^2/(e^2 W)\), including the actual two nonzero-n sums. The pooled-q Cauchy factor therefore gives relative
\[
 \ll_* \frac{Q\sqrt b\,S^{-1/2} K^{3/2} P J_0}{eN^2\sqrt W}
        \ll_* \frac{\sqrt S K^{3/2}}{\sqrt b\,N^{3/2}\sqrt g}.
\]
The worst power is \(2\sigma+\tfrac32q_*-1.5\le-.055880\) on the original box, still at most \(-.053180\) even after the unweighted sum of \(b^{-1/2}\) over the original range. In particular it is strict in the actual harmonic b-linear comparison. Distinct active products without a common prime are not included (their product count changes), and this argument does not cover unequal q with one shared active prime.

[Finite q permutation, true angular injectivity, and integer corners](check_first_box_ell_original_spectator_q_pool.js).
