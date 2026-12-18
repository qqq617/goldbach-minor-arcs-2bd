# Lower h=1: pool the actual z as well in the exact primitive left Fourier norm

This is an **unweighted** extension and simplification of the [exact composite primitive left norm](FirstBoxFactoredEllLowH1PrimitiveAdditiveLeftNorm.md). Start on the same original flat-unit centered small-\(\delta\) parent at the original high \(J_0\), true \(h=1\) and \(A^{.1600}\le B\le A^{.2903}\), dominant signed \(|c|\asymp C=C_*:=b S^2K/B\). All actual four distinct prime gates and real modes are unchanged. The reconstructed left coefficient divided by \(J_0\), with **all genuine z pooled**, satisfies
\[
              \sum_{m,c} |\mathscr L(c,m)|^2
                      \ll_* C S^4 B J_0 .                       \tag{1}
\]
Here \(m=rr'pp'\) is the true right product (bounded multiplicity per integer) and the square has **no right digit weights**. This is geometric and uses no GRH on the left square itself. At \(B\asymp W\) it agrees with the natural older \(C S^4 WJ_0\). Below the wavelength it keeps B, not W and not a triangle over the growing \(W/B\) z interval. It does not bound the high-weight right-digit covariance or give full lower-content closure.

## 1. Keep the original additive phase, before real reciprocity

Use exactly the earlier primitive reconstruction through its signed formula (1), **before** its c reciprocity. Denote
\[
 w=f j_v q_0m_0,\quad q_0=H d,\quad T=fj_v m_0H,\quad w=T d,\quad c_1=c/f.
\]
The original inducing cofactor \(m_0\) is squarefree and a \(q_0\)-unit; \(f,j_v\) need not be coprime to \(q_0\). The proper primitive divisor d and y-unit tag a satisfy \(a\mid w,\ (a,d)=1\), hence \(a\mid T\) even if T and d share primes. The Gauss product is \(\mu(m_0) q_0\chi(-1)c_{m_0}(z)\), with true \(z\ne0,(z,q_0)=1\) and signed \( |z|\ll_* W/(fB)\). Complete the y progression with the genuine analytic profile; its \(\nu=0\) pedestals cancel at each original fixed \((f,j_v,q_0,m_0,w,z)\) by
\[
  \frac{\varphi(d)}d\sum_{\substack{a\mid w\\(a,d)=1}}\frac{\mu(a)}a
    = \frac{\varphi(w)}w,\qquad
       \sum_{d\mid q_0}\mu(q_0/d)=0 .
\]
None of these artificial individual terms has its principal removed on its own. Keep only \(\nu\ne0\) thereafter, width \(V\asymp J_0 a/T\) up to the unchanged Schwartz tails. Signed \(\nu,z\), all original Archimedean modes, the f/c scaling, \((c_1,w/f)=1\), and \((A'be,w)=1\) are kept literally. At fixed \(f,j_v,m_0,H,a\) the original additive c₁ phase is
\[
 e_d\!\left(\nu A' c_1\overline{a be z m}\right),
 \qquad \text{normalized weight } \ll_*
                 (B/W)\frac{f\,|c_{m_0}(z)|}{m_0 a}.           \tag{2}
\]
The transform sign is the same as before (one may replace the signed \(\nu\) representative by its negative together with the test). Right prime digit coefficients and the genuine integer-x modes are outside this left square. Real smooth factors in \(c_1/(C/f)\) have the same bounded seminorms after the fixed separated modes, at the actual lower B scales: \(v\asymp B, |a_0|\ll_*A_*, |c|\asymp C_*\) keep the original real arguments at bounded scale. No smooth weight is imposed on an arbitrarily selected w family.

Group \(s=(z,m_0)\) (divisor-level) and write \(z= s u_z\), signed nonzero \(u_z\), of width \(U_z=W/(f B s)\). At the true d gates \((s u_z,d)=1\); it is not assumed that z is an \(m_0\)-unit. By squarefreeness, \(|c_{m_0}(z)|\le s\). Work at fixed \(f,j_v,m_0,H,a,s\). Take the same pointwise divisor Cauchy over \(f\mid c\) in the final aggregation, and now over the actual unit-opening tags \(g_1\mid(c_1,w/f)\) and \(b_1=(g_1,d)\) before the c₁ square. Write \(c_1=g_1 u_c\), and \(g_F=(g_1,j_vm_0H)\), \(g_D=g_1/g_F\). Then \(g_F\mid j_vm_0H,\ g_D\mid d\) and \(b_1\ge g_D\). All these operations are on the entire unweighted positive square. Only there may one omit the independent gate \((c,m)=1\); \(m,d,d'\) remain in the exact inverse unit domain (each right prime exceeds both w's). The smoothing majorant in c retains its true length \(C/(fg_1)\) after the divisor line.

## 2. True nonzero Fourier terms cost only the averaged order of \((\ell,[d,d'])\)

For a pair of original records \(d,z,\nu\) and \(d',z',\nu'\), use **original** additive c₁ phases from (2). Put \(D_0=[d,d']\). In the c₁ square the transformed line \(c_1=g_1 u_c\) is completed modulo \(D_0\), not modulo a variable reciprocity factor involving \(z,z'\). Its exact Fourier congruence, up to a uniform choice of \(\ell\) sign, is
\[
  \ell\,a be\,m
     \equiv A' g_1\bigl( \nu(D_0/d)\bar z
                         -\nu'(D_0/d')\bar z'\bigr)\pmod {D_0}.
 \tag{3}
\]
The lifts of \(\bar z\bmod d,\ \bar z'\bmod d'\) are independent; the factors \(D_0/d,D_0/d'\) make them well-defined modulo \(D_0\). In particular z is **not** inverted modulo d′. The exact \(a,be,m,A'\) are \(D_0\)-units; \(g_1\) may share factors with \(D_0\). This formulation keeps the actual sign and real phases with the original Fourier test; there is no post-reciprocity real remainder to discard.

The c completion has factor \(C/(f g_1)\) and Fourier length \(R_\ell=D_0 f g_1/C\), with the actual Schwartz tails. At every nonzero \(\ell\), (3) is a linear congruence for true m in an interval of size \(S^4\), hence has at most
\[
         O(S^4(\ell,D_0)/D_0)
\]
integer m there (or none). The possible \(+1\) is absorbed since \(D_0\ll W^2\ll S^4\), including \(D_0=1\). Bounded ordered prime factorizations preserve this bound. For any positive Fourier aperture \(L_\ell\), \(\sum_{0<|\ell|\le L_\ell}(\ell,D_0)\ll_*L_\ell\) by expansion into divisors of \(D_0\); for \(L_\ell<1\) it is empty. Smooth tail summation therefore costs \(O_*(S^4)\) per original \(d,d',z,z',\nu,\nu'\), the \(C/(fg_1)\) canceling \(R_\ell\). This is why no extra loss from a potential least common multiple of z and z′ is incurred.

Count d,d′ at \(W/(Tg_D)\), \(\nu,\nu'\) at \(J_0 a/T\), \(u_z,u_z'\) at \(U_z=W/(f B s)\), none requiring divisibility by the other record's effective denominator. Multiply by the actual square of the upper weight in (2), namely \((B/W)^2 f^2s^2/(m_0^2 a^2)\). After summing \(g_D\) with \(g_D^{-2}\) and divisor tags \(g_F,b_1\), the off squared term is
\[
                    \ll_* S^4(WJ_0)^2/(m_0^2 T^4).         \tag{4}
\]
This proof need not distinguish rational equalities at \(\ell\ne0\); it bounds *all* those Fourier terms by actual residue classes.

## 3. Zero Fourier term: exact rational pooling, and every wrap

For \(\ell=0\) in (3), divide the common \(b_1=(g_1,d)=(g_1,d')\), put \(d_1=d/b_1,\ d_1'=d'/b_1\). The fixed \(g_1/b_1\) is a unit at both smaller denominators, and s and \(A'\) are as well. Thus the exact condition after removing fixed scalars is
\[
        \frac{\nu \overline{u_z}\bmod d_1}{d_1}
            \equiv \frac{\nu'\overline{u_z'}\bmod d_1'}{d_1'}\pmod1 .
 \tag{5}
\]
This includes the trivial unit class modulo 1 when it occurs. Let \(R\asymp W/(T b_1), V\asymp J_0 a/T\), as actual d₁ and signed nonzero \(\nu\) scales. Assume first \(V U_z\) less than a sufficiently small fixed multiple of R, with the actual smooth effective support factors. Write \(d_1=\gamma D_1,\ d_1'=\gamma D_1'\), \((D_1,D_1')=1\). Reducing (5) modulo these disjoint factors forces \(D_1\mid\nu,\ D_1'\mid\nu'\). If \(\nu=D_1 n,\nu'=D_1' n'\), then \(\gamma\mid n u_z'-n' u_z\). The exact real bound on this integer is \(O(VU_z\gamma/R)<\gamma\) on the stated short part, so the equality is literal. Thus \(\nu/(d_1 u_z)=\nu'/(d_1' u_z')\) with full signed representatives. Packing \(\delta=d_1 u_z\) with \(0<|\delta|\ll_* R U_z\) costs only divisor multiplicity; no lower bound on \(|u_z|\) is needed. At fixed \(\delta,\nu\ne0\), its reduced denominator gives \(O_*( R U_z (\delta,\nu)/|\delta|)\) possible signed packed denominators, each with forced numerator. Then \(\sum_{0<|\nu|\ll_*V}(\delta,\nu)\ll_*V\tau(|\delta|)\) and \(\sum_{1\le D\ll_*RU_z}\tau(D)/D\ll_*1\), giving \(O_*(R U_z V)\) equal pairs (including divisor-level unpacking).

On the complementary wrap part \(V U_z\gg_*R\), keep (5) modulo 1; do not assert rational equality there. For fixed \(d_1,u_z,\nu\), reduced denominator \(d_1/(d_1,\nu)\) must divide \(d_1'\), giving \(O((d_1,\nu))\) choices at its actual scale. For each \(u_z'\) (at most \(O_*(U_z)\) choices) the matching \(\nu'\) is in one residue class modulo \(d_1'\), with \(O_*(1+V/R)\) true choices, both signed and including integer aliases. Summing the gcd gives \(O_*(R V U_z^2(1+V/R))\). Nonzero \(\nu\) and \(u_z\) were exact before either case. If one effective aperture is below 1 and no original nonzero integer is present, only its decaying tail remains; one can enlarge effective apertures by subpower for all these estimates.

For the no-wrap bound, multiply \(R V U_z\) by \(S^4 C/(f g_1)\) and the square of (2). Before summing \(g_1,b_1\) this is
\[
             \ll_* C S^4 B J_0 \frac{s}{m_0^2 a T^2 g_1 b_1};
\]
use \(g_1,b_1\ge g_D\). For the wrap bound the extra factor is \(U_z(1+V/R)\). Since \(V U_z\gg_*R\) forces \(a b_1\gg_* f B s/J_0\), summing \(g_1,b_1\) with the harmonic weight \(1/g_1\) bounds this contribution by
\[
          \ll_* C S^4 B J_0\,\frac{1}{m_0^2 T^2}
            \left(\frac{W J_0}{f^2 B^2 s}+\frac{J_0}{f B}\right).
 \tag{6}
\]
The use of the s-tag and then signed joint u_z is essential: treating the original Ramanujan \(c_{m_0}(z)\) as a generic weight of size W/B at arbitrary z would not yield the square-root pooling. Here its exact pointwise bound \(s=(z,m_0)\) is summed at divisor level; s may be as large as \(m_0\), which costs only \(\sqrt{m_0}\) on the no-wrap squared norm root. Neither squares nor signs of different s have been identified.

Finally Minkowski over the fixed \(j_v,m_0,H,a,s\) tags in the f-row is subpower, using \(T=fj_vm_0H,\ a\mid T,s\mid m_0\); the largest no-wrap root factor is \(\sqrt{s}/(m_0\sqrt a T)\), summable in \(m_0\) and harmonic in \(j_v,H\). Sum f after the pointwise divisor Cauchy. The off-to-natural ratio from (4) is \(W^2J_0/(CB)\), of exponent at most \(\,3z-\frac32\sigma-q_*\le-.142085\), since \(CB=bS^2K\). The wrap ratios in (6) have \(WJ_0/B^2\) of upper exponent \(2z+\sigma-q_*-2\beta\le -.002115\) at \(\beta=\log_A B\ge .1600\), and \(J_0/B\) smaller. All derivative and tail losses can be chosen within the smaller fixed gap. This proves (1) on the stated real B and c gates. It is still an unweighted Fourier variance: the original three right signed digit waves have not been put inside the square and their genuine covariance remains open.
