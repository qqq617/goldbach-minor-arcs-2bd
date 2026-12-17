# First box: matching lifted contrasts in the physical pooled four-hit expansion

This concerns the genuinely four-distinct, different-\(j\) term of the pooled comparison [68e915da](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/68e915da), reference \(W_*=N^2S^5 F^2\). It pays an exactly specified subterm in the four-hit Poisson expansion. It is independent of any selector on the original digit-side \(r\)-contrast; no joint removal of those two selectors is asserted here.

## 1. Exact digit Poisson and the distinction from a pedestal

Fix a common original mode, with the same \(\psi_p\) as in 68e915da and its original right coefficient. The exact at-one-slot identity, with \(\widehat\psi(\xi)=\int\psi(t)e(-t\xi)\,dt\), is
\[
 T_p(c,x)
   = H\sum_{\substack{m\in\mathbb Z\\p m\equiv x\ (c)}}\widehat\psi_p(-H m/c)
     -\psi_p(0).
 \tag{1}
\]
Thus a general original four-table product has one four-hit term and 15 terms with at least one zero-digit constant. The statement below bounds the matching-contrast part of the four-hit term only. It neither sets the genuine zero-digit constants to zero nor estimates those 15 other terms for arbitrary caps.

There is a separate lawful high-pass version for the **original signed parent**: on the original true \(g\)-dyads and before any new positive enlargement, remove the low smooth piece \(\psi_p(a/H)\rho(a/H_0)\), where \(H_0=H A^{-.0027}\) and \(\rho\) is a fixed bump with \(\rho=1\) near zero. To bound that piece in the signed parent one first takes the original \(\mathcal R_G\) absolute upper, then uses [554 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/554-completing-every-solution-of-the-congruence.md), with the actual low digit width \(H_0\). The normalized squared factor there is \((G/F)^{3/2} H_0/\sqrt S\), with worst exponent \(-.0000575\), as in [c572b5cf §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c572b5cf2f117a49ceef6baeff8596edd085e5bc). The original arch separation at \(H\) is already made; at the smaller width its mode remains \(\psi_p(H_0 t/H)\rho(t)\), with uniform smooth seminorms in that width, leaving the same outer coefficients and genuine \(g\)-dyadic window. Thus the remaining original signed expression has the combined cap \(\psi_p(a/H)(1-\rho(a/H_0))\) with value exactly zero at \(a=0\). Restart the positive comparison 68e915da on this genuinely modified input, not a replacement inside its already-expanded square. Its two-cap Poisson decomposition is exact; the relevant widths are \(H,H_0\) separately (never claim uniform \(H\)-scale derivatives for their difference). The already proven projective fourth bound and the pooled diagonal/repeat arguments are unaffected by the finitely many cap choices, since every \(H_i\le H\). In this alternative high-pass chart the matching-contrast part below belongs to the whole physical expansion, with no \(-\psi_p(0)\) pedestals.

## 2. True lifted contrasts and counted normalization

At a fixed outer tuple \((h,d',\ell,r,j,k)\), put \(d=d'-h\ell\), \(v_1=j,v_2=k\), \(u_i=d'+v_i\ell\), \(c_i=r u_i\). The two right slots in group \(i\) have the original phase coordinates \(x_i^+=A(v_i+h)\bar d,\ x_i^-=A v_i\bar d'\pmod{c_i}\). Use genuine signed integers \(m_i^+,m_i^-\) from (1), and true right labels \(p_i,q_i\), so
\[
 p_i m_i^+\equiv x_i^+,\qquad q_i m_i^-\equiv x_i^- \pmod{c_i}.
\]
Although group 2 is conjugated in the squared norm, its underlying Poisson congruences are those of the two un-conjugated tables, with complex conjugation then applied to their coefficients. Use the same orientation in both groups:
\[
 T_i=\frac{p_i m_i^+-q_i m_i^-}{u_i}\in\mathbb Z,\qquad
        T_i\equiv \frac{A h}{d d'}\pmod r .
 \tag{2}
\]
This follows because \(x_i^+\equiv x_i^-\pmod{u_i}\) and \(x_i^+-x_i^-\equiv u_i A h/(d d')\pmod{c_i}\). Thus \(T_i\) is not a nearest representative; it is the indicated exact quotient of the actual signed Poisson lifts. Both \(T_i\) are units mod \(r\), since \(h\ne0,\ |h|\ll F<r,\ r\nmid A,\ d,d'<r\). In particular \(T=0\) cannot occur in the equal-lift subset. The common residue also defines the exact signed integer \(M=(T_2-T_1)/r\).

First impose \(M=0\) (or fix any one integer \(M\) in advance). At a fixed choice of \(h,d',r,T_1\), \((d'-h\ell)d'T_1\equiv A h\pmod r\) fixes \(\ell\bmod r\) uniquely. Its short original containing interval admits \(O(1)\) representatives. Then \(T_2=T_1+r M\) is fixed. For each group and each of its two choices of anchor slot let \(x_{0,i}\in[0,u_i)\) be the common residue of both physical x's mod \(u_i\). Write
\[
 p_i m_i^+=x_{0,i}+u_i w_i,\qquad
 q_i m_i^-=x_{0,i}+u_i(w_i-T_i).
\]
Both integers on the right are nonzero: a zero would force the corresponding actual \(x_i^\pm\equiv0\bmod r\), whereas \(A(v_i+h)/d\) and \(A v_i/d'\) are nonzero at \(r\). Either anchor has its class modulo \(r\) fixed by that actual \(x_i^\pm\), and then determines the other anchor via the known \(T_i\). Each admissible anchor pair allows only divisor-level many choices of \(p_i,q_i\), since each must divide its indicated nonzero integer; the two signed \(m_i^\pm\) are then determined. No dropped distinctness or ordering is needed for identities: in upper bounds one may overcount by omitting the four-label distinctness constraint, because this is already the absolute count of this exact subterm.

For all four caps on the scale \(H\), write \(V=S/H\). The apertures \(|m_i^\pm|\ll u_i r/H\) give \(|T_i|\ll S V\) and \(O(V)\) anchor choices per group, taking any fixed anchor. The nonzero \(h\) contributes \(O(F)\), \(d'\) and \(r\) contribute \(O(N S)\), \(j,k\) contribute \(O(F^2)\), and the common (or first) lift \(T_1\) contributes \(O(SV)\); \(\ell\) is fixed as above. Both anchor counts cost \(O(V^2)\). The absolute bound, including all four Poisson amplitudes, is
\[
 A^\epsilon N F^3 S^2 V^3 H^4
   = A^\epsilon N F^3 S^5 H
   = A^\epsilon W_*\,H/P .
 \tag{3}
\]
The exact worst exponent for \(H/P\) is \(z+2\sigma-1\le-.10958\).

For mixed caps or Schwartz tails, give each slot a dyadic factor \(L_i^\pm\ge1\), width parameter \(V_i^\pm=S L_i^\pm/H_i^\pm\), and amplitude \(O_B(H_i^\pm(L_i^\pm)^{-B})\); this includes the bounded innermost shell. Group \(i\)'s lift interval has length \(O(S\max(V_i^+,V_i^-))\); since \(M\) is fixed, their overlap in \(T_1\) has length governed by the smaller of their two maximum widths. Both anchor rounds use the shorter slot width in their own group, \(O(\min(V_i^+,V_i^-))\). The product of these three widths equals the product of the four \(V_i^\pm\) divided by their global maximum. Thus \(S\) times the three widths and all four Poisson amplitudes are bounded by
\[
 A^\epsilon \frac{S^5}{\max_{i,\pm}V_i^\pm}
                      \prod_{i,\pm}(L_i^\pm)^{1-B}
 \;\ll\; A^\epsilon S^4H\prod_{i,\pm}(L_i^\pm)^{1-B}.
\]
This proves (3) uniformly for the true two-scale expansion. Dyadic tails are summed with sufficiently strong fixed \(B\). One can first restrict all four dual widths by a very large fixed power of \(A\), where the nonzero integers used in the divisor bound have fixed polynomial height, and pay the discarded longer Schwartz tails by arbitrary powers directly; no divisor-height uniformity at an unbounded integer is needed.

## 3. An exact small physical contrast band, with complement open

The proof is uniform for each fixed global \(M\). Consequently any predetermined set of \(O(A^{.108})\) integer \(M\)'s (for example the centered small-\(|M|\) window) contributes \(O(A^\epsilon W_* A^{-.00158})\). The full physical complement, with \(|M|\) on the scale \(S/H\), is not paid. In the original unmodified norm the other pedestal-containing products in (1) have not been paid either. In the lawful high-pass alternative all the matching-lift and small-\(M\) assertions are exact parts of the four-hit expansion, with the same actual windows and the original low digits paid beforehand. No bound or free commutation with the original digit-side \(r\)-residue-band selector is asserted.

[Finite phase, selectors and power checks](check-first-box-pooled-right-physical-contrast.py).
