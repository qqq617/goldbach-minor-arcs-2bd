# Paired quadratic-character cancellation for two smooth trace coordinates

This is a standalone squarefree, unit-parameter signed estimate for the quadratic character appearing in the [Blomer–Pascadi four-step group trace, equations (3.20)–(3.24)](https://arxiv.org/html/2607.24311v1#S3). It does not estimate the entire complete representation kernel, its proper-divisor terms, nonunit even coordinates, the pooled right-prime sum, or the dense first-box \(\mathcal E_2\).

## 1. A uniform smooth shifted-rectangle lemma

Let \(c=u r\) be a product of two distinct odd primes in the true scales \(u\asymp N,\ r\asymp S\). Let \(\chi_c=\left(\frac{\cdot}{u}\right)\left(\frac{\cdot}{r}\right)\), extended by zero on nonunits. Fix \(a,b\in\mathbb Z/c\) with \(a-b\) a unit, and put
\[
 {\cal F}(z)=\chi_c((z-a)(z-b)).
\]
Use real shifts \(x_0,y_0\), and smooth weights \(w_x,w_y\) supported on respective intervals of length \(O(P)\), of sizes \(O(1)\), with \(w'_x\ll P^{-1}\) uniformly. The weights and centers can depend on fixed exterior data but not on the internal shifts below. It suffices also to have these derivative/size bounds with fixed subpower losses, as in a separated original mode.

For integers \(B,T\ge1\) with \(B,T<\min(u,r)\), \(P\ll\min(u,r)\), \(BT\ll P\) and \(P B\ll c\) (with fixed support constants included in the last two inequalities), the argument proves for any fixed \(k\ge1\)
\[
 \boxed{\displaystyle
 \left|\sum_{x,y\in\mathbb Z} w_x(x) w_y(y){\cal F}(xy)\right|
 \ll A^\epsilon P^2
  \left(\frac1P+\frac{BT}{P}
        + (P^2B)^{-1/(2k)}
           \left(c^{1/(2k)}+c^{1/k}T^{-1/2}\right)\right) .}\tag{1}
\]
Here \(B\ll P^2\), automatically in the chosen use. No smoothness is used in the fixed residue parameters \(a,b\), and the shifts of the physical caps can be arbitrary.

### Shift and exact two-coordinate multiplicity

Remove \(y\) nonunit at \(c\) at cost \(O(P)\): each true prime factor cuts at most \(O(1)\) positions in its actual smooth interval. For each \(1\le m\le B\), \(1\le t\le T\), translate \(x\) to \(x+mt\) in the entire integer sum. Replace \(w_x(x+mt)\) by \(w_x(x)\) *after* translating. The sum of their absolute differences is \(O(mt)\) by the stated derivative bound and support union of length \(O(P)\). This gives total normalized error \(O(P^2 BT/P)\), including the edges of every smooth support; no step is applied to a hard moving window. At fixed \(m\), put
\[
       X=x\bar m\bmod c,\qquad Y=my\bmod c.
\]
Then \(Y\) is a unit, \(m\) is a unit on the prescribed interval, and \((x+mt)y=(X+t)Y\bmod c\). Let \(\nu(X,Y)\) count the unweighted eligible \((m,x,y)\). The absolute weights are uniformly bounded, so after grouping the translated expression is at most
\[
 \frac{O(1)}{BT}
       \sum_{X\bmod c,\ Y\bmod c}^{Y\ {\rm unit}}
             \nu(X,Y)\left|\sum_{1\le t\le T}{\cal F}((X+t)Y)\right|.
 \tag{2}
\]
We have \(\sum\nu\ll P^2B\) and \(\sum\nu^2\ll A^\epsilon(P^2B+B^2)\). In fact two triples with given \(m,m'\) collide just when
\[
 m'x-m x'\equiv0\bmod c,\qquad m y-m'y'\equiv0\bmod c.
\]
Choose any real integer representatives in the two translated windows, *without replacing them by unsigned representatives modulo either prime*. Each left side varies over an interval of length \(O(P\max(m,m'))\ll c\) after its perhaps very large fixed shift. Thus each congruence lifts to \(O(1)\) exact integer line equations. On either line the primitive step has one coordinate of size \(\max(m,m')/(m,m')\); the number of solutions in the two windows is \(O(1+P(m,m')/\max(m,m'))\). Multiply the two independent counts; dropping the unit test on \(y,y'\) in this numerical estimate is harmless. Squaring the count and summing \(m,m'\) gives the claimed energy, since for fixed \(m=\max(m,m')\),
\[
 \sum_{m'\le m}\frac{(m,m')^2}{m^2}
       \le \sum_{d\mid m}\frac d m\ll \tau(m).
\]
This is a genuine joint multiplicity estimate at modulus \(ur\); it does not multiply separate marginal occupancies from \(u\) and \(r\).

### Complete paired quadratic moment

For each true prime factor \(p_0\mid c\), the map
\[
 (X,Y)\longmapsto (U,V)=(X-a/Y,\ X-b/Y),\quad Y\ne0,
\]
is a bijection onto \(U\ne V\bmod p_0\), because \(a-b\) is a unit. Locally
\({\cal F}((X+t)Y)=\left(\frac{(U+t)(V+t)}{p_0}\right)\) after removing the unit square \(Y^2\). For a fixed tuple \(t_1,\ldots,t_{2k}\) the local complete sum is exactly
\[
   \left(\sum_{U\bmod p_0}\left(\frac{\prod_i(U+t_i)}{p_0}\right)\right)^2
     -\sum_{U\bmod p_0}\left(\frac{\prod_i(U+t_i)}{p_0}\right)^2 .
 \tag{3}
\]
The second term has modulus at most \(p_0\); it is the excluded \(U=V\), not an asymptotic. By the Weil bound for the one-variable quadratic character, (3) is \(O_k(p_0)\) unless all real \(t_i\) values have even multiplicity, since \(T<\min(u,r)\) prevents local wrap in the equality pattern. In the even case it is \(O(p_0^2)\). There are \(O_k(T^k)\) tuples of the even kind. Chinese remaindering the complete domain, still with \(Y\) unit, gives
\[
 \sum_{X\bmod c,\ Y\bmod c}^{Y\ {\rm unit}}
     \left|\sum_{t\le T} {\cal F}((X+t)Y)\right|^{2k}
      \ll_k c T^{2k}+c^2 T^k .
\]
Changing either factor to a nonquadratic or imprimitive character is not implicit in this proof. Hölder in (2), with weights \((\sum\nu)^{1-1/k}(\sum\nu^2)^{1/(2k)}\) times the complete moment to the \(1/(2k)\), proves (1).

## 2. True scales and the local trace interpretation

In the first-box range use \(k=6\), \(T\asymp c^{1/6}\), \(B\asymp P A^{-.0075}/T\), taking integer floors (both ranges tend to infinity) and a fixed small cap constant. Then \(PB<c\), \(B,T,P<\min(u,r)\) with fixed margins. Write \(p_0^\ast=q_0-\sigma=\log_A P\) and \(c^\ast=z+\sigma\). The main term of (1) relative to \(P^2\) has maximum exponent
\[
 \max\frac{(7/6)c^\ast-3p_0^\ast+.0075}{12}
    =-.00754479166\ldots ,
\]
using the enclosing corners of the existing first box. The shift error is \(O(A^{-.0075})\), and the removed nonunits cost \(1/P\). This is a genuine \(A^{-.0075+\epsilon}\) power, uniform in \(a,b\) and all fixed exterior parameters in the lemma.

In the four-step trace with odd coordinates \(h_1,h_3\) and even coordinates \(h_2,h_4\), write \(\kappa=\bar a_{\rm BP}\) for the parameter of the group representation. The exact matrix trace is
\[
 \operatorname{Tr}=2-\kappa(h_1+h_3)(h_2+h_4)+
                       \kappa^2 h_1h_2h_3h_4 .
\]
Assume the genuine unit conditions on \(\kappa,h_2,h_4\) at this true \(c\), and fix the even coordinates. Put \(B_{\rm tr}=\kappa^2 h_2h_4\) and \(\lambda=-\kappa(h_2+h_4)/B_{\rm tr}\bmod c\). Then
\[
 \operatorname{Tr}=B_{\rm tr}(h_1+\lambda)(h_3+\lambda)
                      +2-B_{\rm tr}\lambda^2 .
\]
The character of \(\operatorname{Tr}^2-4\) is precisely \({\cal F}(xy)\) with \(x=h_1+\lambda,\ y=h_3+\lambda\), because \(B_{\rm tr}^2\) is a unit square and the two root offsets differ by \(4/B_{\rm tr}\) up to sign. The affine lift of \(\lambda\) need not be short and does not affect the multiplicity argument.

The lemma applies to this signed \(h_1,h_3\) sum whenever the literal odd-coordinate weights are smooth at scale \(P\). In particular a smooth left interval majorant centered at \(O(c/P)\) has dual coefficients \(P^{-1}e(-h m_0/c)\widehat W(h/P)\); its normalized autocorrelation gives a smooth \(h/P\) weight with uniform derivative at that scale. To see this, extend the second argument of the autocorrelation to a real variable; termwise differentiation of the absolutely convergent Schwartz convolution costs \(O(1/P)\), including the carrier since \(m_0=O(c/P)\). Fixed separated smooth modes may be treated by their uniform envelopes. Schwartz tails can be truncated with a smooth subpower enlargement and a sufficiently large fixed decay order, with the corresponding \(A^\epsilon\) losses; this is not a hard truncation inside the shift. The three possible additional deleted lines \(h_1=0,h_3=0,h_1+h_3=0\) are \(O(P)\) and cost less than the stated saved bound on these two coordinates. If an odd-coordinate coefficient instead contains an arbitrary arithmetic mask, (1) does not justify shifting that mask.

This signs the paired quadratic part at fixed true squarefree level and fixed unit even parameters. It is not a replacement of \(\rho_c^\circ\) and does not cover the contributions from other divisors in the complete representation kernel, composite \(u\) with squarefull part, or the genuinely pooled right coefficient problem.

[Finite algebra and exact corner checks](check-paired-quadratic-trace-smooth-shifts.py).
