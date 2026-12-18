# #478 native original-D-unit return: exact four centered affine factors

This is an exact identity in the clean native **original-D-unit** holomorphic regenerated comparison of [bb588698, §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/bb588698), before its m inversion and before any secondary L Fourier alias. It keeps the same actual W, C, M, N₁ and signed k,h data, literal harmonic factor, and old/ν restorations from that comparison. Do not add the D axes. All independent coordinate/unit restrictions already in that parent are retained. The original n₀ Fourier transform is full. This note does not estimate the resulting signed four-center covariance, its high-v part, or a projected/ANOVA component.

## 1. Original source, finite measure, and prime powers in L

Use \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT,\ c=NL\), distinct true primes, and \(L>0\) in the actual smooth regenerated C dyad. Write \(e_d(z)=e^{2\pi iz/d}\). The same spectral and real tests as in the parent have, after same-cusp Petersson and the first two complete Poissons, the integer locks
\[
 m_0\equiv {\mathcal X}-\epsilon k L\iota,\qquad
 n_0\equiv A\overline{\mathcal X}+TL z\pmod c,\qquad
 \iota=P'\overline{P'}_{R'}\pmod N,\quad z\bmod Q.
\]
Here \({\mathcal X}\) is the original residue unit mod c, not the magnitude of a coordinate. Those complete Poissons have ordinary real amplitudes \(W M\). The Petersson scalar \(1/c\) and the original h-comb factor \(1/Q\) are still separate. Put \(x=m_0+\epsilon kL,\ y=m_0\), and retain the original \((x,L)=1\), \(x\) unit at \(r,t_1\), and \(y\) unit at \(p,t_2\). On the clean subgraph of bb588698 further original x/y restrictions, if present, are retained too; none depends on translating \(n_0\) below.

The locks imply the literal integer affine columns
\[
 E=(x n_0-A)/L,\qquad F=(y n_0-A)/L,\qquad Ey-Fx=\epsilon k A.
\]
To check their exact content even when L shares primes, let \(\varpi^j\parallel L\) for any of the four true primes, allowing \(j=0\). At \(r,t_1\) the first lock gives \({\mathcal X}\equiv x\pmod{\varpi^{j+1}}\), since \(\iota-1\equiv0\pmod\varpi\); at \(p,t_2\) it gives \({\mathcal X}\equiv y\pmod{\varpi^{j+1}}\). Multiplying the second lock by \({\mathcal X}\) and dividing the resulting integer carrier by L leaves just one local condition modulo \(\varpi\). In particular there is no inversion of L mod \(\varpi\) and no extra lift. At prime powers of L outside N the condition is \(x n_0\equiv A\bmod L\); that condition is imposed once *at all* primes of L before the four extra conditions. Consequently the original locks on the stated unit support are equivalent in both directions to
\[
 L\mid x n_0-A,\qquad
 t_1\mid E,\quad t_2\mid F,\quad r\mid E-u x,\quad p\mid F-u y,
 \qquad u=Tz\bmod Q.
\]
The map \(z\mapsto u\) is a permutation of the original Q counting classes. Even at shared L primes the two active r,p congruences determine one class u mod Q, by the original x- and y-unit gates. The original h factor is
\[
 K_Q(u)=\sum_h\omega_H(h)e_Q(-\epsilon h u).
\]
On this source the actual signed smooth h support obeys \(0<|h|<\min(r,p)\). Its separate weight need not be even or nonnegative. The real regenerated \(\Psi\) depends on the first index D, not on an extra h label at fixed D; the true original h weights are in \(\omega_H\). This is the same source on which the full D comb in bb588698 is applied before any hats.

## 2. Translating the full D hat gives both neutral arithmetic centers

Do the following on the original input, not on the later m-integrated expression or on an artificial n₀/E,F truncation. Insert the exact D-unit representative
\[
 {\cal U}_T(D)=\sum_{b\mid T}\frac{\mu(b)}{b}\sum_{\ell\bmod b}e_b(\ell D).
\]
It is the genuine \(1_{(D,T)=1}\) at integer D and has finite coefficient \(\ell^1\) mass at most four. As \(b\mid c\), at fixed \(m_0,L\) this shifts the positive n₀ label in the unmasked real test from \(n_0\) to \(n_0+c\ell/b\). Indeed the Fourier convention is \(\widehat f(\xi)=\int f(t)e(-\xi t)\,dt\); the literal unshifted n₀ argument was \(-M n_0/c\). The e_b mode multiplies by \(e(\ell M t/b)\) in the D-real coordinate \(D=Mt\). All other phases and the m₀ hat are unchanged.

Now reindex the whole integer list by \(n=n_0+c\ell/b\), using the full Schwartz hats so no hard n₀ boundary is moved. Rename \(E=(xn-A)/L,\ F=(yn-A)/L\) for this common new n. The old two columns are \(E-xN\ell/b,\ F-yN\ell/b\); the L congruence is unchanged. Because \(Q\mid N/b\), both original r,p gates and the same \(K_Q(u)\) are unchanged, including primes shared by L. For every \(t_i\mid b\), the coefficient \(xN/b\) or \(yN/b\) is a unit mod that \(t_i\), using squarefree N and its actual x/y unit. Its old divisibility gate prescribes exactly one class of \(\ell\) at that prime. At \(t_i\nmid b\), the old gate is unchanged. The CRT at the primes of b gives one \(\ell\bmod b\) when all unmarked gates pass, and none otherwise. Hence the summed old neutral gates give precisely
\[
 \sum_{b\mid T}\frac{\mu(b)}b \prod_{t_i\nmid b}1_{t_i\mid (E\ {\rm or}\ F)}
  =\left(1_{t_1\mid E}-\frac1{t_1}\right)
   \left(1_{t_2\mid F}-\frac1{t_2}\right).
\]
All real hats here are the **original unshifted** smooth hats on the common n list. The scalar is still \(WM/(cQ)\) behind the original exterior amplitudes; the averaging for each omitted neutral factor has supplied just \(1/t_i\), not a second completion volume. This step is valid also when an artificial term allows an E or F zero; no divisor of zero or newly imposed carrier gate was used.

## 3. Exact r and p centers, and the same two affine waves

At fixed actual \(x,y,L,n\) the r,p means can now be removed exactly in the original \(Q^{-1}\sum_{u\bmod Q}\) measure. If the p flag is missing but the r flag retained, u traverses one r class and a full p period. For each original h, its phase on that progression is a nontrivial p-root sum because \(p\nmid h\). It vanishes. The r-missing case is the same with r,p exchanged. If both flags are missing one can sum either complete prime period; it vanishes too. These are exact per-h orthogonalities and need no h asymptotic or change of \(1/Q\). All facts survive a shared prime of L because §1 divided L in the original locks before deriving the extra prime-level gates. Thus at the same finite measure replace the r,p factors by
\[
 \left(1_{r\mid E-u x}-\frac1r\right)
 \left(1_{p\mid F-u y}-\frac1p\right).
\]

For clarity fix any \(n_*\) with \(x n_*\equiv A\bmod L\) and write \(n=n_*+Lj\), \(E_*= (x n_*-A)/L\), \(F_*=(y n_*-A)/L\). Define \(C_{q,z}(j)=1_{q\mid z(j)}-1/q\) with \(z_1(j)=E_*+xj,\ z_2(j)=F_*+yj\). The two neutral factors are exactly \(C_{t_1,z_1}(j) C_{t_2,z_2}(j)\), and the original h pair is exactly \(C_{r,z_1}(j-u) C_{p,z_2}(j-u)\). The real hat still sees the original common \(n_*+Lj\), not an independently completed \(\tau=j-u\). One may retain the finite measure, or use the exact full-line h Poisson form
\[
 \frac1Q\sum_{u\bmod Q}K_Q(u)f(u)
   =\frac{H}{Q}\sum_{u\in\mathbb Z}\widehat\omega(\epsilon Hu/Q)f(u),
 \qquad \omega_H(h)=\omega(h/H),
\]
for any Q-periodic \(f\) (if a more general \(\omega_H\) is used, replace \(H\widehat\omega\) by its literal real Fourier transform). This keeps both sign lists and all lifts; it is not an arbitrary high/low alias restriction. In particular the h kernel on \(j-\tau\) couples the very same two affine addresses in the two columns. The literal four-entry determinant is
\[
 z_1(j)z_2(j-u)-z_2(j)z_1(j-u)=-\epsilon k A u.
\]
It follows from \(Ey-Fx=\epsilon kA\) and counts no generic signed cancellation. No synthetic triangular term, h=0, or x/y unit transfer across a passive projection occurs.

The accompanying finite checker compares the original shifted n₀ lock *directly* to the divided four conditions, counts the actual unique b-classes, and checks the prime root orbits for all missing flags. In particular it exercises 512 dyads with a repeated power of a true prime in L and both coordinate signs, including examples where only the literal original x/y unit restrictions are met.
