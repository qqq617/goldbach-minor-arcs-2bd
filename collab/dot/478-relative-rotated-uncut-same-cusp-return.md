# #478 original-D-unit rotated chart: exact whole uncut same-cusp return

This is an **identity**, not a power estimate. It extends the [finite-label signed radial Fourier identity](478-relative-rotated-uncut-signed-radial-support.md) to the entire ordered uncut geometric return at fixed exterior data and each fixed even harmonic \(\kappa\). It gives the actual same-cusp Petersson difference for the paired nonzero \(\xi\) part. A [separate exact n comb](478-relative-rotated-uncut-zero-xi.md) shows that the literal zero-\(\xi\) axis supplies back precisely its subtracted diagonal. It uses both true neutral factors of the [full-D-unit primitive return](478-relative-rotated-full-D-unit-neutral-factors.md), not an artificial passive replacement, and does not give a bound on a genuine compact C dyad or on restricted four-center pieces with extra C gates.

## 1. Two literal neutral Fourier zeros, then the single pole

Use the sign and notation of the finite-label identity: \(Q=rp,\ T=t_1t_2,\ N=QT,\ R'=rt_1,\ P'=pt_2,\ \nu=\kappa-1\). The signed C lattice combines the two signs of nonzero \(\xi\), taking \(\xi>0\). Put \(g=(D_0,\xi)\), \(w=\xi/g>0\), \(D'=D_0/g,\ A'=A/g\); the nonempty case has \(g\mid A\) and \((D',w)=1\). The determinant is \(n w-D'C=A'\). Expand the exact primitive \((n,C)\) gate by \(d\mid n,C\) with coefficient \(\mu(d)\). A nonzero term necessarily has \(d\mid A'\). Write
\[
 n=d\,\widetilde n,\quad C=d\,\widetilde C,\quad A''=A/(gd),\quad
 \widetilde n w-D'\widetilde C=A'',\quad
 D_i'=D'+i\epsilon k w,\quad
 \widetilde n_i=\widetilde n+i\epsilon k\widetilde C
 \qquad(i=0,1).
\]
Thus \(\widetilde C\) is in one exact class modulo w. In this lattice its step is w and \(\widetilde n_i\) has integer derivative \(D_i'\). All of g,d,A are units at the four true primes.

At neutral \(t_2\) use \(i=0\), and at \(t_1\) use \(i=1\). The exact neutral factor is \(1_{t\mid d\widetilde n_i}-1/t+t^{-1}1_{t\mid gD_i'}\). If \(t\mid D_i'\), the determinant forces \(\widetilde n_i\) to be a t-unit and this factor is identically zero. Otherwise it is an affine t-indicator minus its exact mean on the lattice digit. Every other finite factor is independent of that digit. Hence the joint lattice transform is identically zero if \(t_1\mid\ell\) or \(t_2\mid\ell\). On the other \(\ell\)'s one can keep just the active neutral hit at each t, since each constant has zero local Fourier coefficient. These are exact finite statements **before** any radial Fourier asymptotic and hold with an arbitrary common real test. They require not imposing a further \(t\nmid C\) restriction on the lattice.

Put \(\iota_{R'}=P'\overline{P'}_{R'}\), \(\iota_Q=T\overline T_Q\) (each considered modulo N), and \(\mathscr D=D'+\epsilon k w\iota_{R'}\). For each genuine \(u\bmod Q\) unit, the remaining four actual hits mean:
\[
 \begin{array}{ll}
 p\mid d\widetilde n+gD'u,     & r\mid d\widetilde n_1+gD_1'u,\\
 t_2\mid\widetilde n,          & t_1\mid\widetilde n_1.
 \end{array}
\]
On these digits the two moving hits force \(D'\) a p-unit and \(D_1'\) an r-unit by the determinant, and the neutral D units have just been retained. Equivalently, \(\mathscr D\) is an \(Nw\)-unit and the **one** passing C lift is
\[
 \widetilde C\equiv
     -A''\overline{\mathscr D}
     -g\,\overline d_Q\,w u\,\iota_Q \pmod{Nw}.                           \tag{1}
\]
This is a congruence with integer \(w\), not a division by \(w\) at a true prime. For example, after multiplying the p hit by w using the determinant, the exact condition is
\(D'(\widetilde C+g\overline d_Q w u)=-A''\bmod p w\).
At r use \(D_1'\). At \(t_i\) use \(D_i'\) with no u term. Since \(\mathscr D\equiv D_i'\) modulo the respective true prime **times w**, and is congruent to \(D'\bmod w\), (1) is exactly those four conditions: \([pw,rw,t_1w,t_2w]=Nw\). Thus (1) also holds with arbitrary shared valuations of a true prime in w, with no lost lifts or independent residues. Conversely, this condition gives the original integer \(\widetilde n,\widetilde n_1\) and all four hits. Unit \(D'\) at w is included in the \(Nw\)-unit test on \(\mathscr D\).

In the radial Poisson transform with sign \(e_{Nw}(\ell\widetilde C)\) the normalized finite coefficient is therefore
\[
   \frac{1_{(\ell,T)=1}}{N}\,
       e_{Nw}(-\ell A''\overline{\mathscr D})\,H_{g,d}(\ell),\qquad
 H_{g,d}(\ell)=\frac1Q\sum_h\omega_H(h)\,
          c_Q\bigl(\epsilon h+\ell g\overline{dT}_Q\bigr),                 \tag{2}
\]
where \(c_Q(b)=\sum_{u\bmod Q}^*e_Q(bu)\). Indeed the second term of (1) contributes \(e_Q(-\ell g\overline{dT}_Q u)\) and the literal h comb is \(Q^{-1}\sum_u^*\sum_h\omega_H(h)e_Q(-\epsilon h u)\). Both signs are required. The single \(1/N\) is the finite lattice Fourier normalization; the \(1/Q\) is the actual original finite u measure. The original signed h (including its exclusion of zero and its true real profile) is unchanged.

## 2. An honest positive-integer m readback, also at finite radial cutoff

Insert the same even \(\chi(C/R)\) on the signed C line, with a smooth compact \(\chi\) equal to 1 near zero; positive actual C uses exactly its original value. Put
\[
 t=-\frac{Q C}{V_D\xi},\quad T_R=\frac{Q R}{V_D\xi},\quad
 \lambda=\frac{AW}{T V_D\xi^2},\quad
 \mu_\ell=\frac{\ell g V_D}{N d Q}.
\]
Then the real spacing in the \(\widetilde C\) lattice is \(dQ/(g V_D)\) and its true radial Poisson scalar is \(1/(d w)\), since the initial geometric scalar is \(1/|C|\). Let
\[
 \mathcal H_R(x,\mu)=
 \int_{\mathbb R}\frac{\chi(t/T_R)}{|t|}
   \int_0^\infty \Psi_0(x,y)
       e\bigl(\mu t-(\lambda x+y)/t\bigr)
       J_\nu(4\pi\sqrt{\lambda xy}/|t|)\,dy\,dt .                         \tag{3}
\]
Here \(\Psi_0\) is the same original compact joint x,y test, retaining both original Voronoi profiles, which is independent of \(D',\xi\) before the displayed last Bessel and Fourier factors. The actual factored alpha phase is \(e(W D' x/(Nw))\), with positive sign. Consequently the remaining test in \(z=D'/w\) is
\(G(z)=\int_0^\infty\mathcal H_R(x,\mu_\ell)e(W z x/N)\,dx\).
With \(\widehat G(a)=\int G(z)e(-az)\,dz\), exact real Fourier inversion gives
\[
                      \widehat G(m/N)=\frac{N}{W}\mathcal H_R(m/W,\mu_\ell). \tag{4}
\]
There are only actual positive integer m in the original compact m profile; no new m-length tail was added.

For the arithmetic sum in D', substitute
\(\mathscr D=D'+\epsilon k w\iota_{R'}\) modulo \(Nw\) and complete that true period. The complete root contributes
\[
        e_{R'}(-\epsilon k m\overline{P'})
                           S_{Nw}(m,-\ell A''),
 \qquad S_c(a,b)=\sum_{z\bmod c}^*e_c(az+b\bar z).
\]
The real Poisson factor is \(w/(Nw)=1/N\), canceled to \(1/W\) by (4). Thus, after (2), the exact geometric coefficient at each \(g,d,w,\ell,m\) is
\[
 \frac{\mu(d)}{dW}\frac{1}{Nw}\,
 1_{(\ell,T)=1}\,H_{g,d}(\ell)\,
 e_{R'}(-\epsilon k m\overline{P'})\,
 S_{Nw}(m,-\ell A'')\,\mathcal H_R(m/W,\mu_\ell).                         \tag{5}
\]
The same common outer scalar before \(1/|C|\) and the same harmonic measure as in the original source are unchanged. In particular no \(N\)-unit or small-A-part condition on w was inserted. Keeping the original full compact x support is what makes (4) the exact m readback, not an asymptotic root count.

## 3. Legitimacy of the full ordered uncut passage

For a finite \(R\), the initial positive C series is finite and the two first Poissons are absolutely convergent individually at each C. At fixed \(g,d,w\), both (3) and the D Poisson may be justified by obtaining (3) as a Fourier convolution of its uncut transform with \(T_R\mathcal F_+\chi(T_R\cdot)\). The uncut transform from the signed radial identity is zero for \(\mu\ge0\), and for \(\mu<0\) is
\[
 -2\pi i^{1-\nu}J_\nu(4\pi\sqrt{|\mu|\lambda x})\,
       \int_0^\infty \Psi_0(x,y)J_\nu(4\pi\sqrt{|\mu|y})\,dy.            \tag{6}
\]
This identity applies pointwise at fixed x, with the actual joint y test, and carries the original positive-exponential t Fourier convention. In particular, for any finite number of x derivatives, the absolute bound at fixed exterior data is
\[
                      O_{A,\mathrm{ext},L}(w^{-\nu}(1+|\mu|)^{-L}).
\]
To see this, use the small-argument Bessel series and ordinary derivative estimates to extract \(\lambda^{\nu/2}\) at cost a polynomial in \(|\mu|\) for the compact-x derivatives of the left J. Then use the self-adjoint y Bessel operator \(-\partial_y y\partial_y+\nu^2/(4y)\) on the compact joint y test enough times to pay any such polynomial and get arbitrary decay. This also shows smooth compact x support in (3). With \(\tau=\min(1,T_R)\), the convolution has at \(\mu_\ell\) the uniform-in-\(R\) bound
\[
                  |\mathcal H_R(x,\mu_\ell)|
                          \ll_{A,\mathrm{ext},L}
                          w^{-\nu}\tau(1+\tau|\ell|)^{-L}.               \tag{7}
\]
For \(T_R\ge1\) use the uniform weighted \(L^1\) norm of the narrow convolution kernel; for \(T_R<1\) retain its prefactor \(T_R\) and use the uncut Schwartz decay in \(\mu\). The constants in (7) are allowed to depend on the fixed A, labels and \(\kappa\). This is not a subpower derivative claim.

Now apply the ordinary Weil bound to \(S_{Nw}\) in (5), using
\(\sqrt{(m,\ell A'',Nw)}\le\sqrt{A''}\sqrt{(\ell,Nw)}\).
The literal neutral zero in (2) removes \(\ell=0\) for **every** \(R\). For \(L>2\),
\[
 \sum_{\ell\ne0}\tau(1+\tau|\ell|)^{-L}\sqrt{(\ell,Nw)}
 \le \sum_{e\mid Nw}\sqrt e\sum_{j\ne0}\tau(1+\tau e|j|)^{-L}
 \ll \sum_{e\mid Nw} e^{-1/2}.
\]
The last inequality integrates the decreasing function at nonzero multiples, with no extra endpoint term. Thus (5), summed over \(\ell,m\) in absolute value after this completion, is \(O_{A,\mathrm{ext},\eta}(w^{-\nu-1/2+\eta})\). The series in w converges for any fixed sufficiently small \(\eta>0\), uniformly in the expanding radial cutoff at fixed exterior data. The g,d sums are finite. This gives dominated convergence to (6), not an interchange in an unordered original raw matrix sum. At finite \(R\) one can first group \(g,w\), use the absolute D' and \(\ell\) convergence at each fixed w, then use this w domination. On the original side the full uncut positive C ladder before the first two Poissons converges by Weil and the small-argument Bessel bound for the finite m,v ranges, with the fixed-data tail \(O(C^{-\nu-1/2+\eta})\). Thus the expanding cutoff is the literal full geometric counterpart. It does not prove anything about imposing the previous compact C cutoff afterwards.

The literal \(\xi=0\) axis stays separate: \(C\mid A\) there and its n-Fourier series is individually absolutely convergent. A C=0 extension sample in a \(d\) leaf is not an original geometric row. At \(C=0\), \(\xi n=A\) and all its \(d\mid n\) extension samples have the same real value \(\lim_{t\to0}|t|^{-1}\iint\Psi_0 e(-\alpha_0x-(\lambda x+y)/t)J_\nu(4\pi\sqrt{\lambda xy}/|t|)\), scaled by the common \(Q/(V_D\xi)\). The finite d sum cancels all these unless \(|n|=1,\ \xi=A\) in the paired convention. Subtract that possible sample exactly once. Its D series converges as in (4) or by x–Fourier decay in (6). On the actual tight W,\(V_D\) dyads even that sample vanishes: \(\lambda=W/(T V_D A)\ll A^{-.878495}\), so \(y=\lambda x\) is off the positive compact support. The real y phase in the large-argument Bessel expansion has no saddle there, giving zero limit. The explicit once-only subtraction does not need this final tight-support observation.

## 4. Exact \(\infty\)-to-\(\infty\) Petersson difference

In the paired nonzero-\(\xi\) uncut result let \(\ell=-L<0\). Then
\[
      |\mu_\ell|\lambda x=\frac{A''L m}{N^2 w^2},\qquad
      |\mu_\ell| y=\frac{(gL/d)V_D y}{Q^2 T}, \qquad x=m/W.
\]
These are the literal final geometric J scale and the remaining right Hankel scale, respectively. In particular the real number \(gL/d\) need not be assumed integral; the spectral index in the geometric Kloosterman/Petersson column is the integer \(A''L\). The right profile depends on \(g,d,L,m\) and the unchanged original harmonic, but is independent of w. Since \(-2\pi i^{1-\nu}=2\pi i^{-\kappa}\), the w sum in (5) is exactly the normalized same-cusp [Petersson geometric difference, Eq. (2.8)](https://pure.mpg.de/rest/items/item_3252519_1/component/file_3252520/content#page=12)
\[
  \Delta_{\kappa,N}(m,A''L)-1_{m=A''L},\qquad
  \Delta_{\kappa,N}(m,n)
   =1_{m=n}+2\pi i^{-\kappa}
     \sum_{w\ge1}\frac{S_{Nw}(m,n)}{Nw}
            J_{\kappa-1}\!\left(\frac{4\pi\sqrt{mn}}{Nw}\right).
\]
The new diagonal is kept as an explicit subtraction in this nonzero-\(\xi\) chart, not inferred absent from the old cusp chart. The [separate zero-\(\xi\) identity](478-relative-rotated-uncut-zero-xi.md) proves its termwise cancellation when the literal axis is included. The other factors are precisely \(\mu(d)/(dW)\), \(1_{(L,T)=1}H_{g,d}(-L)\), \(e_{R'}(-\epsilon k m\overline{P'})\), and the actual right Hankel integral in (6), with the same exterior scalar. Absolute convergence at fixed data after (5) justifies moving the w sum inside the \((m,L)\) expression. This same-cusp realization is at the actual level N, with no abstract identification of different level spectra. Its coefficient \(\mathcal H_R\) at finite \(R\) is instead the convolution in (7), not this pure Bessel product. Therefore the exact realization introduces no power saving for the compact/high-h signed problem by itself.

## 5. Independent whole-spectrum sign check by one exact inverse Voronoi

The literal full-spectrum identity after including the zero-\(\xi\) axis also has a short check which uses no radial continuation. Before opening any C in the original b-leaf, the two columns are at \(\infty,W_{T/b}\infty\), and the second is \(a_{f,W_{T/b}}(A v)\) with additive phase \(e_{Qb}(-v\bar U)\), \(U=(T/b)(zb+\ell_b Q)\). Use the inverse good-Hecke identity at \(A\) and write \(v=d v_1\) on its \(d\mid v,A\) summand, with the true coefficient \(\mu(d)\lambda_f(A/d)\). The atom at denominator \(Qb\) is now \(-d\bar U\), still primitive. Its exact-divisor complement is \(T/b\); applying Voronoi once to the right column restores \(\infty\), since the determinant-normalized Atkin–Lehner involution squares to the identity here. The dual phase at integer \(D\) is
\[
      e_{Qb}\!\bigl(-D\overline{(T/b)(-d\bar U)}\bigr)
          =e_{Qb}\!\bigl(D\bar d(zb+\ell_b Q)\bigr).
\]
Thus the Q factor is \(e_Q(D\bar d\,z)=e_Q(D\overline{dT}\,u)\), giving exactly the joined \(H_d(D)\) with its original h sign. The b factor is \(e_b(D\bar d\,\ell_b)\), whose sum over \(\ell_b\bmod b\) units is \(c_b(D)\) by the true unit substitution. With the original additive unit-IE coefficients the four b slots therefore recombine to \(1_{(D,T)=1}\), independently of d.

The original compact variable is now \(v_1=d^{-1}b V_D y\); its exact measure is \(bV_D/d\), and the inverse Voronoi Bessel argument becomes \(4\pi\sqrt{(D/d)V_D y}/(Q\sqrt T)\). Hence the actual compact joint profile is retained, with right Hankel sampled at \(D/d\). The new right Voronoi scalar is \(2\pi i^\kappa\sqrt b V_D/(d Q\sqrt T)\), canceling the original \(b^{-1/2}\) on the right. This matches the coefficient of the \(\infty\)-to-\(\infty\) spectral row after summing the g factors in the [large-product annex](478-relative-rotated-uncut-large-d.md): writing \(D=gL\), the reconstructed \(a_f((A/d)D/g^2)\) sum is \(\lambda_f(A/d)a_f(D)\). In particular both explicit signs, the full \(\Delta\) (not \(\Delta-1\)), and the \(1/d\) factor are independently reproduced. This short whole-spectrum check neither proves the individual compact-C Poisson formula nor supplies a power estimate; it does not remove the significance of the exact nonzero-\(\xi\) ordering or move new \(g,d\) masks through the original mixed-cusp spectrum.

[Signed g,d residue comparison, shared-prime powers, neutral Fourier zeros, and exact m-phase checker](check_478_relative_rotated_uncut_same_cusp_return.js).