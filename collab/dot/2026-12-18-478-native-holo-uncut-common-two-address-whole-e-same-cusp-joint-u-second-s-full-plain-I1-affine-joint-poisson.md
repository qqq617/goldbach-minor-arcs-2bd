# #478 final high-h H edge: exact affine joint Poisson and one scoped common pole

This is structural, not a cancellation estimate. Use the fixed real dyads of the reopened [plain I=1 H](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-holo-wedge.md) source, after the [z-unit hole comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-z-unit-relax.md). Thus the actual all-active determinant graph may be enlarged to nonzero signed z without unit holes at the paid cost there, with no inversion of a new nonunit. The [lower-degree H comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-degree-three.md) concerns the actual unchanged real graph; any affine masks below specify terms of the new formula, not masks moved through that comparison. Throughout keep fixed original spectral sign/modes, true distinct \(r,p=s,t_1,t_2\) and their coefficients, literal nonzero signed k with \((A,k)=1\), and original smooth \(C'\asymp Y\).

## 1. Exact affine and translation chart

At fixed \(j\ne0,D,k\) for \(j\ell-C'D=A\), set \(d_0=(|j|,|D|)\mid A,\ j_0=j/d_0,\ D_0=D/d_0\). Choose \(0\le C_0<|j_0|\) solving \(D_0 C_0\equiv-A/d_0\pmod{|j_0|}\), and \(\ell_0=(A/d_0+D_0 C_0)/j_0\); if \(|j_0|=1\) use \(C_0=0\). Since \((j_0,D_0)=1\), the full signed determinant progression is
\[
       C'=C_0+j_0u,\quad \ell=\ell_0+D_0u,\qquad u\in\mathbb Z.
\]
Set \(v=u-d_0 z\), so \(u\equiv v\bmod d_0,\ u\ne v\), and put
\[
 f_0(w)=C_0+j_0w,\qquad f_1(w)=C_0+k\ell_0+(j_0+kD_0)w.
\]
Then the two neutral addresses are \(C'=f_0(u),\,V_*=f_1(u)\), and the two moving addresses are \(U=-f_0(v),\,F=-f_1(v)\). In particular the exact tuple's two signed profiles use different true prime roles and weights even though their two affine forms agree. Nonunit slopes cannot be silently inverted: \(j_0 f_1-(j_0+kD_0)f_0=kA/d_0\) and the determinant show that at any relevant prime a zero slope has nonzero constant term. Thus the root indicator is identically zero there, not a full residue class.

The real shift \(\delta=C_0/j_0\) gives
\[
 C'=j_0(u+\delta),\qquad \ell=A/j+D_0(u+\delta).
\tag{1}
\]
It cancels no arch or support condition. At fixed prime/real-mode tuple the very same geometric Fourier test is a function \(\mathcal U(u+\delta)\), supported in the true signed dyad \(j_0 x\asymp Y\) with \(\ell=A/j+D_0x\) in the original signed Fourier envelope and original smooth tails. In particular its u aperture is \(O(Y/|j_0|)\), possibly shortened by the actual \(\ell\) test; the lower and upper modulus support inequalities remain inside \(\mathcal U\). The other real coefficient is the exact \(W_H(z)=w_{HS/C}(zH/C)\) in an original nonzero smooth h band with \(C=rp\), as in the [short-h note](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-short-h-common-k.md); its exterior multiplier is H. Thus \(\widehat W_H(h/C)=\frac{C}{H}\widehat{\mathcal W}(hS/C)\chi(h/H)\), including the literal sign. It depends on actual r,p, not on a readback average.

## 2. Exact joint finite coefficients, including auxiliary terms

Put \(Q=rp,\ T=t_1t_2\). For each role prime b let \(c_b(n)=1_{b\mid n}-1/(b+1)\); the same calculation with uncentered indicators is also valid. Define
\[
  P_T(u)=c_{t_1}(f_0(u))c_{t_2}(f_1(u)),\qquad
  P_Q(v)=c_r(f_0(v))c_p(f_1(v)),\qquad
  \Gamma_L(s)=\sum_{w\bmod L}P_L(w)e_L(sw).
\]
Set \(a\) to its actual \(a\mid k\) modulus tag and \(d\) to the exact Möbius leaf of the literal \((\ell,C')=1\) filter. They are coprime because \(a\mid k,(k,A)=1,d\mid A\). In this chart \(a\mid C'\) is either empty or the unique class \(u_a\equiv-C_0\bar j_0\bmod a\): a common prime of \(j_0,a\) would divide \(A/d_0\) in a passing class, impossible. The gate \(d\mid(\ell,C')\) is empty unless \(d\mid A/d_0\); if present choose \(\alpha j_0+\beta D_0=1\) and \(u_d\equiv-\alpha C_0-\beta\ell_0\bmod d\). Then \(C_0+j_0u_d\equiv-\beta A/d_0,\ \ell_0+D_0u_d\equiv\alpha A/d_0\bmod d\), proving sufficiency and uniqueness. Combine into \(u_*\bmod b_0=ad\). The primes of \(QT\) divide none of \(b_0,d_0\); \(a\mid C'\) and \(t_1\mid C'\) remain distinct tags since \(a<t_1\).

To use smooth Poisson on z temporarily sum all integers and separately subtract **the exact \(z=0\) term** in that expanded graph; no h=0 analogy or early cancellation is assumed. At finite real dyads the completed u,z periods are \(b_0 Q T,Q\). In the finite sum at frequencies \(m,h\), change \(z\bmod Q\) to \(v=u-d_0z\bmod Q\). The \(u\bmod Q\) sum gives exactly
\[
             d_0m+b_0 T h\equiv0\pmod Q
\tag{2}
\]
and a factor \(Q\) on passing classes. Thus at fixed exterior labels the *extended* row, before multiplying H, is exactly
\[
 \frac1{b_0QT}
 \sum_{\substack{m,h\in\mathbb Z\\d_0m+b_0Th=0\ (Q)}}
   \widehat{\mathcal U}\!\left(\frac{m}{b_0QT}\right)\,
   \widehat W_H\!\left(\frac hQ\right)\,
   e\!\left(\frac{m\delta}{b_0QT}\right)
   e_{b_0}\!\left(m\overline{QT}\,u_*\right)
   \Gamma_T(m\overline{b_0Q})\,
   \Gamma_Q(-h\overline{d_0}).
\tag{3}
\]
All inverses here have their displayed modulus; for \(b_0=1\) interpret its phase as 1. In particular h in (3) is the original signed h mode, and the coefficients are true phases or local means, not free weights. With nonzero local frequency a unit slope gives the one true root phase; a zero slope gives zero. At zero local frequency the coefficient is \(1/(b+1)\) for a unit slope, and \(-b/(b+1)\) for zero slope and nonzero constant; for uncentered indicators use \(1\) and \(0\), respectively. This gives \(|\Gamma_T|,|\Gamma_Q|\le1\) in either version but does not erase the actual phases. The Arch and prime coefficients remain inside the same tuple's test.

## 3. Literal single-pole subchart, no claim for its complement

Take the genuine leaf \(a=d=d_0=1\), and additionally \((j,kD r p t_1t_2)=1\) and \((j+kD,p t_2)=1\). In the primitive two-frequency arm write \(h_Q=-h\), \(m=h_Q T+h_T Q\) by (2), with \(h_T,h_Q\) local units at their own two primes. Let \(\alpha_Q\bmod Q,\alpha_T\bmod T\) be the exact affine roots in the two directions. Then the two \(\Gamma\) factors in (3) are \(e_Q(h_Q\alpha_Q)e_T(h_T\alpha_T)\). Signed ordinary reciprocity on the r-part of the Q factor gives
\[
 e_Q(h_Q\alpha_Q)
 = e_j(-h_Q A\overline{D Q})\,
   e_p(-h_Q k A\overline{r j(j+kD)})\,
   e\!\left(-\frac{h_Q C_0}{jQ}\right);
\]
the T factor has the identical rule with \(r,p,Q,h_Q\) replaced by \(t_1,t_2,T,h_T\). For example the p bracket is
\(C_0/j-(C_0+k\ell_0)/(j+kD)=-kA/[j(j+kD)]\).
The two real terms cancel the shift phase in (3) exactly. Combining j, p, t2 by CRT, then using \(j+kD\equiv kD\bmod j\), yields the single genuinely shared pole
\[
                   e_{j p t_2}\!\left(
                          -A k m\;\overline{r t_1(j+kD)}\right).
\tag{4}
\]
A negative j uses \(e_j(x)=e(x/j)\) throughout, with inverses modulo \(|j|\); the signed formula is unchanged. This derivation does not hold when \(j+kD\) is a nonunit at p or t2, when the specified \(j,k,D\) units fail, or for the auxiliary \(a,d,d_0\) factors outside this subchart. Those terms still use the exact finite formula (3) or their separate local analysis, not (4). The full h, m and real compact \(Y/|j_0|\) aperture remain exactly those of (3); (4) is neither a fresh norm nor a power-saving estimate on the signed ordinary term.

[Signed determinant, auxiliary CRT and common-pole finite verification](check_478_s_full_plain_I1_affine_joint_poisson.js).
