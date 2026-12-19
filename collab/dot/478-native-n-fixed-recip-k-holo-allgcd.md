# #478 reciprocal-k holomorphic return: exact all-gcd left lock

This note extends the [clean reciprocal-k return](478-native-n-fixed-recip-k-holo.md) and its [all-good-joins extension](478-native-n-fixed-recip-k-holo-aux.md) to **all genuine values of \((k,j)\)**. Keep precisely the same restored full beta dyad, same-sign H input, \(.001300\le\eta\le .004700\), actual good \(a,\delta\), and both natural smooth outgoing \(\beta^*,v^*\) dyads. Let \(c=P'j,\ (j,R')=1,\ j>0\) run over its whole original regenerated order. This proves the same \(-.000325\) fixed power for that restored-output component with no \((k,j)\) restriction. Off-natural dual indices remain separate, so this is not yet a bound on the whole original unit-beta H comparison. The weaker root-lift reduction obtained by first reducing the left lock modulo c is superseded and must not be used.

## Full periods and the signed k branches

Use the exact two outgoing atoms in the two cited proofs: \(e_k(\epsilon\tilde\beta\,\overline{P'}_k)\) and \(e_Q(\delta u\,\overline{aT}_Q\,v^*)\). Here k is genuinely signed and \(e_k(t)=e(t/k)\) on either sign; all inverses mod k are chosen mod \(|k|\). In particular the first atom arises from the same reciprocity
\(e_{R'}(\epsilon\beta\bar k)=e_k(-\epsilon\beta\overline{R'})e(\epsilon\beta/(kR'))\)
and conjugated cusp Voronoi, with scalar \(B_\beta/(|k|\sqrt N)\); the real last factor is unaltered. No sign choice is taken from a finite \(\alpha\) residue.

At fixed actual j put
\[
 f=(|k|,j),\quad k_0=k/f,\quad j_0=j/f,\quad
 \iota=P'\overline{P'}_k,\quad \tau=(1-\iota)/k.
\]
Here \(k_0\) is signed, \(j_0\) positive, \(\tau\) an integer, \(\iota\equiv1\bmod|k|\) and \(\iota\equiv0\bmod P'\). All true primes are k-units, so these inverses and the later reduction of \(\tau\) at \(P'\) are legitimate. The true positive left period is \([|k|,c]=|k_0|c\), since \((k,P')=1\). Write the Fourier label with **signed** modulus \(k_0c\); this is just a reindexing of its full integer dual list by \(\operatorname{sgn}(k)\) and leaves the usual positive Poisson scalar unchanged. Its Fourier argument is \(-B^*\alpha/(k_0 c)\), with β-dual length \(B^*\) and all signed \(\alpha\) permitted. The full left finite equation is
\[
       \alpha\equiv k_0 z+\epsilon j_0\iota\pmod{k_0c}.
\]
This forces \(\alpha=k_0 x+\epsilon j_0\) with integer x. As an integer
\[
       \alpha-\epsilon j_0\iota=k_0(x+\epsilon j\tau).
\]
Dividing in the **full** congruence \(k_0c\) now yields exactly \(z=z_0\bmod c\), \(z_0=x+\epsilon j\tau\). No loss of period and no root multiplicity occurs for either k sign or for any repeated factor of \((k,j)\). Changing the inverse representative changes \(z_0\) by a multiple of c. The left complete sum is still the entire \(|k_0|c\); multiplying its Poisson prefactor \(B^*/(|k_0|c)\) leaves precisely \(B^*\). Likewise the outgoing right period remains \(rc\) and its amplitude \(V^*\). Thus f neither changes the Petersson \(1/(c\sqrt{R'})\) nor inserts any amplitude or free f count.

## Actual four carriers, including repeated p and \(t_2\) powers

The right full lock remains
\[
 b\equiv r A'\overline{R'z}+t_2j\,\delta u\,\overline{aT}
       \pmod{rc},\qquad A'=A/(a\delta).
\]
Let \(Y=t_1b\). Modulo r it gives \(r\mid aY-\delta j u\). Modulo c, isolate r (a c-unit here) and multiply by \(t_1 z\), to obtain
\[
       z_0\big(Y-j\delta u\,T\,\overline{aT}\big)\equiv A'\pmod c .
\]
This is an integer congruence; the factor \(T\overline{aT}\) is **not** inverted modulo \(t_2\). First reduce modulo j: \(z_0\equiv x\bmod j\), so \(D=(xY-A')/j\) is integral and \((x,j)=1\) from the actual root unit. Divide this exact congruence by j, **before** the true p or \(t_2\) reduction:
\[
 D+\epsilon\tau Y-\delta u\,T\,\overline{aT}\,z_0\equiv0\bmod P'.
\]
Now \(k\tau=1-\iota\equiv1\bmod P'\) and \(k z_0\equiv Z=kx+\epsilon j=f\alpha\bmod P'\). Multiplication by k is by a unit at \(P'\). With \(Y'=\epsilon Y+kD\), the four actual flags are
\[
     t_1\mid Y,\qquad t_2\mid Y',\qquad
     r\mid aY-\delta j u,\qquad p\mid aY'-\delta Z u .
\]
This division is at the exact exponent of each prime in j; it is never division modulo a shared p or \(t_2\). The identities \(ZY-jY'=kA'\) and \(Z(aY-\delta j u)-j(aY'-\delta Zu)=akA'\) give unit Z at \(p,t_2\) and the two active zero exclusions by their opposite prime. The original \(u\) is Q-unit, so \(Y=0\) and \(Y'=0\) are also impossible via their corresponding active flags. For the converse, \((x,j)=1\) and these four flags make \(z_0\) a c-unit and give the mod-c right lock by reversing the division and the p,\(t_2\) CRT, and the mod-r right lock separately. This reconstructs the exact right congruence mod rc; the left congruence follows from the full integer equation above. No inverse of k mod j or a mod j is taken.

## Why there is no hidden gcd cost

At fixed actual k,j, the full left Fourier cap is \(|\alpha|\ll_* A^{.000050}|k_0|P'j_{\rm ap}/B^*\), with the same \(j_{\rm ap}=\max(j_d,J)\). On dividing \(\alpha=k_0x+\epsilon j_0\) the x interval has the exact same width bound \(O_*(A^{.000050}P'j_{\rm ap}/B^*)\) as before, merely a different centre. That centre is fixed by k,j (actual \(f\) is fixed, not summed as a new divisor). In particular \(j_0/k_0=j/k\), so even its centre in x has the identical normalization. This leaves the j list as exactly the same whole natural dyadic count and leaves the Y progression modulo **j**, not a smaller modulus. The original right Fourier cap, unsigned u envelope, four divisor readbacks and all auxiliary endpoint factors are unchanged. The derivative/stationary proof is uniform in the two signed linear Fourier atoms; replacing k by \(k_0\) in their denominators affects the caps as above but not the second derivative in the regenerated angular phase. Thus the same complete-scale scalar argument and exact margin apply to every actual gcd on these natural output dyads.

[Signed full-period and repeated-prime finite checker](check_478_native_n_fixed_recip_k_holo_allgcd.js).

The checker verifies 931,392 exact signed configurations and 1,862,784 converse locks, with 239,040 nontrivial f, 35,520 shared k0,j and both full/reduced-period wrong-root checks for all of the latter, 465,696 negative k, 342,144 repeated p, 312,192 repeated t2, and 7,776 scalar identities. It independently carries the same exact cap margin −1,300/4,000,000.