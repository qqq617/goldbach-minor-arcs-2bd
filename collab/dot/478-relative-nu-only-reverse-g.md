# #478 ν-only return: fixed-g artificial graph and its L-ordered tail

This is an exact arithmetic and scalar-convergence seam for the **full four-active** native regenerated holomorphic graph in [the same-test ν-only return](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97) and [its projective comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/3bf77102). It does not prove operator convergence of the uncut \(\kappa=2\) group kernel, a pure shallow estimate, or any result on artificial passive graphs. Use \(Q=rp,T=t_1t_2,N=QT=R'P'\), the actual signed k and h coefficients, original fixed even \(\kappa\), positive \(W,M\) dyads, and \(L>0\) only.

## 1. Exact arithmetic at the true gcd g

In the correctly lifted two-Poisson row put \(c=N L\), \(\iota=P'\overline{P'}_{R'}\bmod N\); \(x=m_0+\epsilon kL,\ y=m_0\), \(X=m_0+\epsilon kL\iota\bmod c\), \(E=(xn_0-A)/L,\ F=(yn_0-A)/L\). The full four flags are \(t_1\mid E,\ t_2\mid F,\ r\mid E-u_h x,\ p\mid F-u_h y\) with \(u_h=Tz\bmod Q\). They imply that \(X\) is a unit at every true prime even if the \(L\)-unit condition was removed: \(X\equiv x\) at \(r,t_1\), \(X\equiv y\) at \(p,t_2\), and each respective flag and determinant \(A\) proves the indicated unit. Since \(X\equiv x\bmod L\), on the **full** artificial graph
\[
 (X,c)=(x,L)=:g\mid A .
\]
Thus \(g\) is prime to \(N\) even if \(L\) shares true primes. Conversely cutting by \((X,c)=g\mid A\) in the finite root congruences recovers precisely this artificial full-flag arm; it does not define a replacement for the later ANOVA subsets.

Write \(L=gL_1,\ c=g c_1,\ c_1=N L_1,\ A=g A_1,\ X=g X_1\) with \(X_1\) an arbitrary unit modulo \(c_1\) in the finite root list. The first lock implies \(m_0=g m_1\) and becomes \(m_1\equiv X_1-\epsilon kL_1\iota\bmod c_1\). The second lock with no inverse of \(X\) is \(Xn_0-A\equiv T L z X\bmod c\). Dividing this *integer congruence* by g gives, exactly,
\[
 n_0\equiv A_1\overline{X_1}+T L z\bmod c_1 .
\]
In particular the coefficient here is the **original** \(T L z\), not \(T L_1 z\); this is where the g in the eventual D-comb is essential. To see the two directions directly, multiplying back by g and taking the CRT quotient by L gives the four true flags and the same unique \(z\bmod Q\) on passing rows, including when \(L_1\) shares true primes.

## 2. Reverse Poisson with both signs and the factor g

Use \(e(t)=\exp(2\pi i t)\) and \(\widehat\Psi(\xi,\eta)=\iint\Psi(u,v)e(-u\xi-v\eta)\,du\,dv\). In this convention the *positive arithmetic locks* at the actual forward Poisson enter \(\widehat\Psi(-m_0 W/c,-n_0 M/c)\) with both minus signs. For fixed \(L\) the smooth joint real \(\Psi\) at \(u=n'/W,v=D/M\) contains all the arch, including the \(J_{\kappa-1}(4\pi\sqrt{AMWuv}/c)\) here; no separation of \(u,v\) is required. After \(m_0=g m_1,c=g c_1\) the arguments are \(-m_1 W/c_1,-n_0 M/(g c_1)\). Thus for residues \(\chi,\eta\bmod c_1\),
\[
 \sum_{\substack{m_1\equiv\chi(c_1)\\ n_0\equiv\eta(c_1)}}
 \widehat\Psi\!\left(-\frac{m_1 W}{c_1},-\frac{n_0 M}{g c_1}\right)
 =\frac{g}{W M}\sum_{n',D_1\in\mathbb Z}
 \Psi\!\left(\frac{n'}W,\frac{gD_1}{M}\right)e_{c_1}(\chi n'+\eta D_1).
\]
For example, on a single residue class the usual Fourier comb with argument \(-j a/c_1\) yields \(a^{-1}\sum_n f(n/a)e_{c_1}(\chi n)\). Applying it with \(a=W,M/g\) proves the displayed factor including its sign. Since the forward residue completions were \(W M\), the reverse leaves **g**, not \(1\) or \(g^2\). The positive dyads select the actual \(D=g D_1>0,n'>0\).

Inserting the two residues, the \(n'\) shift is exactly
\[
 e_{c_1}(-\epsilon kL_1\iota n')
     = e_{R'}(-\epsilon k\overline{P'} n'),
\]
with the original signed k and the true CRT idempotent. The \(D_1\) shift is \(e_{c_1}(T L zD_1)=e_Q(g D_1 z)\). Combining it with the original h factor \(e_Q(-\epsilon Tzh)\) and **the original** \(Q^{-1}\sum_{z\bmod Q}\) gives precisely
\[
                       1_{gD_1\equiv\epsilon T h\ (Q)} .
\]
This is the left comb on \(D=gD_1\) and on the unchanged genuine signed h weight. Because \(g\) is a unit at \(Q\), it can equivalently be written \(D_1\equiv\epsilon T h\bar g\pmod Q\); it cannot be called the old unshifted comb in \(D_1\). No \(h=0\) is introduced, and no extra factor Q occurs. The remaining \(X_1\)-sum is the full ordinary \(S_{c_1}(n',A_1D_1)\). Finally the factor \(g\) multiplies the original Petersson \(1/c\) to give \(1/c_1\), and its literal argument satisfies
\[
 \frac{4\pi\sqrt{A(gD_1)n'}}{g c_1}
       =\frac{4\pi\sqrt{A_1D_1n'}}{c_1}.
\]
The upstream arch still uses the original real \(D=gD_1\); only this final Bessel is restated with the smaller determinant. All of these manipulations are exact at each positive \(L\), with the joint smooth real test and both signs of \(h,k\).

## 3. What the tail proves and does not prove

The resulting fixed-g scalar series is ordered by \(L_1=L/g>0\), the same as ordering by the actual original \(L\) for that fixed g. It has an ordinary absolute Weil tail: the retained positive \(n',D_1\) dyads are finite, \(|S_{c_1}(n',A_1D_1)|\ll_\varepsilon c_1^{1/2+\varepsilon}\sqrt{(n',A_1D_1,c_1)}\), the gcd is at most \(n'\), and \(J_{\kappa-1}(4\pi\sqrt{A_1D_1n'}/c_1)\ll_* \sqrt{A_1D_1n'}/c_1\) for sufficiently large \(c_1\). Hence the absolute bound per \(L_1\), after the reverse Poisson, is a polynomial-in-the-fixed-apertures constant times \(c_1^{-3/2+\varepsilon}\). The same holds for any bounded full \(L\) dyadic cutoff when rewritten as that cutoff evaluated at \(g L_1\). For a retained divisor \(d\mid(x,L)\) in the exact artificial unit IE, sum these fixed-g tails over \(g\mid A,\ d\mid g\), at divisor multiplicity. This justifies the actual **positive-\(L\)-ordered** scalar series on the full four-flag graph, including the artificial d terms and their genuine Weil tails.

It does not justify absolute summation over raw matrices before the reverse Poisson, spectral operator convergence of the conditional weight-two group coefficient, any real cusp-tail interchange, or inclusion of \(L=0\). In a completed pure comparison the triangular \(L=0\) axis must be handled separately and has no original Petersson term. Nothing here is applied to a masked newspace, a passive projective arm, or the open four-degree covariance.

[Exact finite signed locks, inverse phase and normalizer checker](check_478_relative_nu_only_reverse_g.js).