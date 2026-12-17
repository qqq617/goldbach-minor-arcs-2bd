# One retained odd Z gate paired with independent PVV

Use the unamplified all-n additive \(u\)-projection comparison,
eight distinct right primes, and four original nonzero angle
lifts. In both clusters select one pure odd additive atom and
two vertical atoms (the other odd and the even right slot).
In exactly one cluster retain the odd vertical \(Z\)-gate
\(q\mid H_i+u d_i\) after orienting that vertical as \(q\);
in the other cluster the odd vertical gate is independent of
\(H_i,d_i\). The even vertical gates are the usual unshifted
ones, and further local \(R\)-constraints are allowed.
Keep the four exact signed additive-\(u\) pieces **combined**.
Then the resulting hybrid block has relative budget
\[
          \ll A^\epsilon {H^3\over S^2}(1+H/N)\mathcal V_4,
                         \quad \mathcal V_4=N^2 S^7H^4 .
\]
This includes all returned divisibilities for the specified
configuration, but is not a general one-reduced-corner or
all-dynamic estimate.

## 1. Exact dependent-cluster physical return

Put the dependent cluster first; use the entire orientation
swap so its pure slot is \(p=p_1\), its odd vertical is \(q=q_1\).
Write \(p_e=p_2,q_e=q_2\) for its even primes. Actual vertical
divisibility is \(v=q q_e b\). The even angle is independent
of its even vertical gate on the genuine nonzero short range,
so its whole sum collapses to \(-W_0\) (with the same negligible
multiples restored as in the earlier proofs). On the dependent
odd angle retain the complete \(d=d_1\ne0\) condition. The
common \(X\) return, \(\kappa\) factor cancellation, local
\(R\)-restrictions, the old \(u\)-alignment and all four
additive masks are the same as in
[full-u four active](2026-12-16-first-box-physical-schatten-full-u-projected-four-active-x.md).
No substitution of an artificial inverse of \(R\) is made.

Write \(H_1=u h-U\) as there. The extra genuine gate is
\[
 {1\over q}\sum_{\gamma\bmod q}e_q(\gamma(h+d-U\bar u))
\]
(use signed representatives of \(\gamma\)). The pure
\(p\)-phase is \(e_p(R b H_1\overline{u p_e})\).
Then exact resummation of \(h\) in the original \(n\)-integral
samples
\[
   n=p\gamma+q a,\quad p_e a\equiv R b\bmod p,\quad
   n_e=q_e(a_e+p_e\gamma/q),\qquad
                     p_e a-p a_e=R b .
\]
The \(D_1\) Jacobian cancels \(1/D_1\) as usual. The **even
real cap** is evaluated at the displayed generally noninteger
\(n_e\); it is not replaced by a nearest integer. The remaining
odd phase equals \(e_q(\gamma d)=e_q(n d\bar p)\).
Indeed the other \(U\) terms are
\(e(U n/(upq)) e_p(-U a\bar u)e_q(-U\gamma\bar u)\),
whose exact reciprocity product is
\(e_u(U n\overline{p q})\). Thus the dependent cluster
frequencies are the actual shifted rationals
\[
             \lambda=\gamma/q+a/p,\qquad
             \lambda_e=\gamma/q+a_e/p_e.
\]
All original cap coefficients (including the true \(d\ne0\)
sum in the odd slot) remain with their factors. The even
Schwartz cap, after summing local \(q_e\)'s, gives weight
\(O(H)\) in \(|a_e+p_e\gamma/q|\ll H A^\epsilon\).
The odd tail is in \(|a+p\gamma/q|\ll H A^\epsilon\).
The independent partner returns two ordinary reduced prime
tables, with its integer relation \(p_4 a_3-p_3 a_4=R c\).

In the old left alignment \(A_*=b/(p p_e)+c/(p_3p_4)\),
one has exactly \(R A_*=\lambda_1-\lambda_2+
\lambda_3-\lambda_4\). With the true total \(u\) phase,
the same \(t,j\) calculation as the three-reduced proof
gives the two full additive projectors after the four
pieces are combined. For \(u\nmid R\) the alignment is
therefore equivalent to the two \(u\) matching conditions.
When \(q\mid R\), there is **no need for an inverse of q at R**:
the surviving right edge is exactly the integer condition
\(p_e a-p a_e=R b\). In the two right-frequency factors use
\(a/p,a_e/p_e\), omitting the common shift \(\gamma/q\)
which cancels on that edge. The left uses the actual
\(\gamma/q\) because \(q\ne u\).

For artificial \(u\mid R\), \(R\asymp S\) implies \(q\nmid R\)
and also rules out any other right prime divisor of \(R\), by
a product of size \(\gg NS\). Thus the fractions are units in
their denominators modulo \(uR\); restore the common shift
in the right label as well, still unchanged on its edge.
Keep the extra alignment by the exact signed average
\[
  1_{A_*=0\bmod u}
     ={1\over u}\sum_{s=0}^{u-1}
      e_{uR}(s(\lambda_1-\lambda_2+\lambda_3-\lambda_4)).
\]
As before this is a common physical shift at every corner,
not an absolute-value replacement. All estimates below are
uniform in the resulting per-label unit shifts.

Take one exact eight-color partition simultaneously. The
same finite probability factor keeps distinctness. At fixed
\(R,q,\gamma\) the dependent cluster has a matrix product
\(A_{q,\gamma}B_{q,\gamma}^*\) on the two left coordinates,
with right index being the full right residue. The two
corner weights factor: all dependence on the static
auxiliary \(q,\gamma\) is now fixed. Right kernel weights
\(R\) are in this matrix product, and the two left projectors
are the actual global ones. Summing these products with
weight \(1/q\) defines the dependent cluster Gram. The other
cluster has its ordinary product of two reduced tables.
All local omission/vertical masks remain slot-specific
at each fixed \(R,q,\gamma\). The selected trace is the
trace of these two left Grams (possibly with a transpose
according to ordering); it is bounded by the product of
their Frobenius norms. This is not a claim that an
\(H\)-dependent term is an undeformed prime-denominator
corner on its own.

## 2. A shifted-prime degree bound

For \(p\asymp S\) prime, modulus \(B\ll S\) (as here
\(B=u\) or \(R\)), any real \(\theta\) and fixed residue
\(\lambda\bmod B\), the number of labels
\[
       |a+\theta p|\le K,\qquad a=\lambda p\bmod B,\qquad
                         a/p\notin\mathbb Z
\]
is \(O(K S/B)\), uniformly in \(1\le K\) and \(\theta\)
in the actual ranges. If \(B\le 20K\), each \(p\) has
\(O(1+K/B)=O(K/B)\) labels, so use the trivial count.
Otherwise use Dirichlet approximation to
\((\lambda+\theta)/B=A_0/b+\delta\), with
\(1\le b\le Q=\lfloor B/(10K)\rfloor\),
\((A_0,b)=1,\ |\delta|\le1/(bQ)\).
In the application \(Q\ll S/H\ll p\); more generally
the constant in \(Q\) can be decreased by a fixed factor
depending on the upper bound for \(B/S\), so \(Q<p\).
Writing \(a=\lambda p-Bk\) gives
\[
                   |b\delta p-m|\le bK/B,\qquad
                            m=bk-A_0p .
\]
If \(m=0\) then \(b\mid p\), impossible for \(1<b<p\);
for \(b=1\) it makes \(a/p=\lambda-B A_0\) integer,
excluded. Thus any solution has \(|m|\ge1\), forcing
\(|\delta|\gg1/(bS)\) since \(bK/B\le .1\).
The count of \(m\) is \(O(1+b S|\delta|)\).
Each \(m\) pins \(p\bmod b\) and confines it to an
interval of length \(O(K/(B|\delta|))\).
The product is \(O(bS|\delta|+KS/B)=O(KS/B)\),
also treating \(\delta=0\) (then there are no such
\(m\)). This is a deterministic prime-label degree
lemma, not an equidistribution assertion. It applies
with the true \(\theta=\gamma/q\), and in the shifted
left/right coefficient matrices one may subtract an
integer-class shift of \(\theta\) at the corresponding
invertible modulus without changing the count.

## 3. Dependent Gram: noninteger and integer rays

First take the retained primes \(p,p_e\) coprime to \(R\).
The signed odd \(d\ne0\) coefficient splits as full \(d\)
minus its true \(d=0\) piece. In the full \(d\) term the
single q-slot original short digit is \(-\gamma\):
indeed \(n=q a-p(-\gamma)\), and its true original compact
short digit is unique modulo \(q\). Thus \(|\gamma|\ll H\)
in that term, and the remaining p-slot is the original
single-prime coefficient at \(a\) (of bounded size), with
**zero at \(a=0\)** by the true unsplit highpass.
The \(d=0\) subtraction has coefficient \(O(H/S)\)
per label, over all \(\gamma\), and its actual real cap
has \(|a+\gamma p/q|\ll A^\epsilon H\).

For noninteger \(a/p\), different labels in a fixed
shifted table have \(|a p'-a'p|\ll A^\epsilon H S\),
since the true shifts cancel. When \(u\nmid R\),
congruence in both axes forces equality rationally;
noninteger labels with prime denominators then coincide.
Thus the odd matrix has
\(\|A_{\rm full}\|_F\ll A^\epsilon\sqrt{C S H}\),
and the \(d=0\) term has the same bound times \(H/S\).
In the even table with coefficient \(O(H)\), use the
shifted-prime degree lemma: row degree
\(O(A^\epsilon H S/u)\) and column degree
\(O(A^\epsilon H)\). Schur in the Fourier coefficient
matrix gives
\(\|B_{\rm noninteger}\|_{\rm op}\ll
 A^\epsilon\sqrt C H^2\sqrt{S/u}\), where \(C=uR\asymp NS\).
In the artificial \(u\mid R\) case the same degree bound
gives one extra \(\sqrt H\) in the odd Frobenius
bound (mod \(R\) collision bucket), with the same op
estimate; exact common shift preserves the bounds.
Now \(\sum_{q\sim S}1/q\ll1\). Sum the \(H\) possible
\(\gamma\)'s of the full term, or \(S\) of the \(d=0\)
term with its \(H/S\) coefficient. Both give
\[
                  \|K_{\rm dep,nonint}\|_F
                           \ll A^\epsilon C S H^{7/2}/\sqrt u
\]
on unit levels, at most \(\sqrt H\) more on artificial
ones. This uses the actual signed splitting, not absolute
values of a physical d cap before reconstitution.

If either side has an integer ray \(a/p\) (or \(a_e/p_e\)),
the signed representative \(|\gamma|\le(q-1)/2\) and
the shifted short cap imply that ray is zero, and
\(|\gamma|\ll A^\epsilon H\). The other side then has
its numerator \(O(A^\epsilon H)\), and right orthogonality
forces it to be zero as well (its retained prime is an
\(R\)-unit in this paragraph). Therefore no noninteger/
integer cross is present. The full \(d\) side vanishes at
this \(a=0\); only the \(d=0\) side remains, whose
integer coefficient after summing p's is \(O(H)\),
and the even integer coefficient is \(O(SH)\).
Their common left frequency is \(\gamma/q\), and the
coefficient per \((q,\gamma)\) **after** \(1/q\) is
\(O(H^2)\) before the \(R\) right kernel. In each left
residue \(\gamma/q\bmod u\), there are \(O(A^\epsilon
H S/u)\) such labels, with total \(O(A^\epsilon SH)\).
Counting-measure additive orthogonality on the two left
coordinates therefore gives square norm
\(\ll A^\epsilon C^2 S^2H^6/u\), smaller than the
noninteger bound. This includes the surviving dependent
lift-zero ray: \(b=0\) forces \(a/p=a_e/p_e\)
exactly and hence both integer zero before their common
shift. The independent partner's own lift zero is
killed by the full projector as before. If a selected
configuration requires subtracting an inserted zero,
the same separate integer-ray estimate applies.

## 4. Retained-p hits and final normalization

If returned \(R\) is divisible by the dependent \(p\) or
\(p_e\), the exact right integer equation—not any inverse—
forces its own numerator to be a multiple of that prime.
The signed \(\gamma\) shift gives absolute numerator
\(<p\) or \(<p_e\), so that numerator is 0. Its own cap
then forces \(|\gamma|\ll A^\epsilon H\), but the other
numerator need **not** vanish: it is a multiple of the
bounded integer \(R/p\) or \(R/p_e\). Keep this as a
local mask on the other factor. The hit prime is a
divisor of \(R\) with \(O(1)\) choices; the two cannot
both hit, nor can \(u\mid R\) here.
If the odd \(p\) hits, its full-d term vanishes at \(a=0\)
and the \(d=0\) coefficient is \(O(H/S)\), giving a
left single-character norm \(O(\sqrt u H/S)\).
The other left vector has \(L^2\)-norm
\(\ll A^\epsilon S H^2\) by the left degree bound and
its \(O(H)\) coefficients; its integer mode contributes
at most \(\sqrt u S H\le S H^2\).
With the exact right weight \(R\), summing
\(q^{-1}\) and the \(O(A^\epsilon H)\) possible
\(\gamma\)'s gives a bound \(\ll A^\epsilon R\sqrt u H^4\).
If the even \(p_e\) hits, its single left norm is
\(O(\sqrt u H)\) and the other left vector
\(\ll A^\epsilon S H\) (bounded coefficients and
the same degree/integer bound).
This gives \(\ll A^\epsilon R\sqrt u S H^3\).
Both are smaller than \(C S H^{7/2}/\sqrt u\).
If a retained prime hits in the independent cluster,
its ordinary exact edge equation forces its short
numerator 0 and the combined projector kills it.
A hit of the dependent shared \(q\) alone causes no
difficulty by §1; the shift was omitted from both
right labels, not inverted. Removing a right-prime
factor does not change the \(u\) read of any fraction.

For the independent reduced cluster the same Schur and
Frobenius product bounds give
\(\|K_{\rm ind}\|_F\ll A^\epsilon C S H^{7/2}/\sqrt u\),
and at most \(\sqrt H\) more on \(u\mid R\).
Thus Frobenius Cauchy on the left Grams, over \(O(NS)\)
ordinary levels, gives \(H^3/S^2\) relative to \(\mathcal
V_4\); over \(O(S)\) artificial levels it gives
\(H^4/(NS^2)\), because \(R\) is on its true \(u\)
progression. The normalized exact common-shift and
common-color averages cost no additional scale.
This estimate is only for the specified paired
hybrid and makes no inference to further \(H\)-dependent
gates or an arbitrary all-dynamic mixed table.

[Exact checker](check_first_box_physical_schatten_full_u_hybrid_z_pvv_x.py) audits shifted labels and arithmetic R-hit supports.
