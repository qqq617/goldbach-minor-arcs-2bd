# Smooth-long Type I: simultaneous short product and digit residues

Status: a paid mixed-residue sector of the **0968df85/ecff2cf2** sufficient physical inverse-row Gram. It is not a bound on the fully unmatched covariance, not a cut of the original signed linear variance, and not a transfer to the independent Selberg/Frobenius or high-pass comparisons.

## Actual Gram and cut

Keep the smooth positive-\(\ell\) enlargement of ecff2cf2, the unchanged left norm of 4c805874, and the common real/imaginary color tables of 0968df85. In particular the bounded right coefficients after the original separation are independent of \(\ell\); all the masks below are independent of \(\ell\) as well. The true \(u\sim N\) is prime, \(R\sim V/\rho\) is allowed to be composite, \((u,R)=1\), and every actual denominator \(s_i\asymp V\) is a unit at \(uR\). The signs of the real/imaginary expansions have been absorbed into the four nonzero short \(h_i\), \(0<|h_i|\ll H\).

Let
\[
 Q_1=s_1s_2,\quad Q_2=s_3s_4,\qquad
 k=h_1s_2-h_2s_1,\quad k'=h_3s_4-h_4s_3,\qquad
 B=kQ_2-k'Q_1.
\]
Keep \(B\ne0\), the right lock \(R\mid B\), and the true \(\ell\)-phase
\(e_u(-A \gamma\,\overline{\ell\delta_0\rho})\), where
\(\gamma=(B/R)\overline{Q_1Q_2}\pmod u\). In particular \(\gamma=0\) is equivalent to \(u\mid B\).

For a fixed primitive signed witness \(0<|a|\le T\), \(1\le d\le T\), \((|a|,d)=1\), let the centered representatives be
\[
 \xi\equiv aQ_1-dQ_2\pmod u,\qquad
 \eta\equiv ak-dk'\pmod u.
\]
Consider the event that there is such a witness with \(|\xi|\le X,\ |\eta|\le Y\), all exactly on the indicated residue caps. For the numerical claim take
\((T,X,Y)=(A^{.040},A^{.0165},A^{.0165})\).
Assign a canonical witness, or bound by all \(O(T^2XY)\) witness-and-residue records **after** the actual signed \(\ell\)-sum. Within the bound one may drop any previous \(\ell\)-independent masks only on the resulting absolute record count. To compose with prior estimates one may first pay the ecff near-determinant band, then its raw-gcd complement cut, then the ac9967c8/a8d61a2f classes and the previously paid d9103a92 short zero-left numerator ratio in successive complements. In particular the zero-axis cases below do not import the full high-pass b7478997 estimate into arbitrary old tables.

## Exact elimination and count

The product lock fixes
\(d s_3 s_4\equiv aQ_1-\xi\pmod u\);
\(d,s_3\) are units at \(u\) since \(T<u\) and the usual cap gates hold. Hence, once \(u\) and all other relevant labels are known, \(s_4\) has \(O(1+V/N)\ll V/N\) possible integer values. Combining both congruences gives
\[
 \Theta
   =ak s_3-h_3(aQ_1-\xi)+d h_4s_3^2-\eta s_3
   \equiv0\pmod u,\qquad
 dB\equiv\Lambda:=\eta Q_1-\xi k\pmod u.
\]
These are identities at \(u\), not extra assumptions or reductions at composite \(R\). Always recover \(R\) from the **full nonzero** \(B\) after determining the four denominator and digit labels. All integers used for divisor counts have polynomial height.

* If \(\Theta\ne0\) and \(\gamma\ne0\), choose \(s_1,s_2,s_3,h_1,h_2,h_3,h_4\) first, recover \(u\mid\Theta\) at divisor level, then choose \(s_4\) in its single AP. This is \(O_*(V^4H^4/N)\) records over all \(Q_1,Q_2\) per fixed \((a,d,\xi,\eta)\).
* If \(\Theta=0\) and \(\gamma\ne0\), choose \(s_1,s_2,h_1,h_2,h_3\) first. Since \(s_3\mid h_3(aQ_1-\xi)\) over the integers, and this dividend is nonzero (\(h_3\ne0\), \(|a|Q_1\gg V^2>X\)), \(s_3\) has divisor-level choices. Then the exact equation gives at most one integer \(h_4\): its coefficient \(d s_3^2\) is nonzero. Allow \(O(N)\) choices for \(u\), then take \(s_4\) in its AP. This costs \(O_*(V^3H^3)\). Neither branch treats raw product values as having a uniform-digit cap beyond these averaged counts.

For the nonzero-left branches the actual \(\ell\) sum contributes \(O_*(\sqrt N)\) by ecff §1. For completeness the original \(\gamma=0\) branches use amplitude \(O(P)\), not a Weil estimate:

* If \(\Lambda\ne0\), choose \(s_1,s_2,h_1,h_2\), recover \(u\mid\Lambda\) at divisor level, then choose \(s_3,h_3,s_4\). The digit lock fixes \(h_4\) uniquely mod \(u\) and hence as an integer since the entire short cap has length \(<u\). Count \(O_*(V^4H^3/N)\).
* If \(\Lambda=0\) but \((\xi,\eta)\ne(0,0)\), then \(\xi\ne0\) and \(k=\eta Q_1/\xi\) as an integer if a solution exists. For fixed \(s_1,s_2\), the ordered first digit pair lies on an affine integer line in the \(H\)-box with at most \(O(1+H(s_1,s_2)/V)\) points. Summing over the actual enclosing denominator box costs \(O_*(V^2)\), by the gcd average. For \(\Theta\ne0\) choose \(s_3,h_3,h_4\), recover \(u\), then \(s_4\) as before: \(O_*(V^4H^2/N)\). For \(\Theta=0\) choose \(h_3\), now recover \(s_3,h_4\) exactly as above, then choose \(u,s_4\): \(O_*(V^3H)\).
* If \(\xi=\eta=0\), the size \(|ak-dk'|\ll TVH<u\) would not hold in this frame and is **not** used. However \(\gamma=0\) is automatic and this exact double-residue witness by itself does not give the short zero-left numerator ratio. For example \(u=19,R=10\), \(s=(33,27,31,37)\), \(h=(3,1,2,-2)\), \((a,d)=(-1,3)\) give all four right residues distinct, \(B=-66120\ne0\), \((\xi,\eta)=(0,0)\), and \(ak-dk'=-456\ne0\). This is an arithmetic counterexample to the origin extrapolation, not an assertion about asymptotic cap coverage. Treat this origin separately as an open subcase unless a truly stronger witness condition is imposed. The paid axis bounds above cover only \((\xi,\eta)\ne(0,0)\).

Thus the stated paid event uses a witness with \((\xi,\eta)\ne(0,0)\). A tuple with some origin witness remains eligible if it also admits a nonorigin witness, which can be selected directly. The origin is not silently omitted from the claimed complement.

## Normalization

Divide the resulting signed right mass by \(\mathfrak B=NP V^3H^2/\rho\); multiply its square root by \(H/(\sqrt{VF}\rho^2)\), \(F=N/P\), to recover the relative \(W_\rho\) bound. The five right ratios, each up to divisor/log-power losses, are \(T^2XY\) times the following:
\[
\begin{array}{c|c|r}
\text{branch}&\text{right ratio without }T^2XY&
 \text{worst normalized exponent at the stated cut}\\
\gamma\ne0,\ \Theta\ne0&\rho V H^2/(P N^{3/2})&-.0004925\\
\gamma\ne0,\ \Theta=0&\rho H/(P\sqrt N)&-.0819775\\
\gamma=0,\ \Lambda\ne0&\rho V H/N^2&-.018265\\
\gamma=0,\ \Lambda=0,\ \Theta\ne0,\ (\xi,\eta)\ne(0,0)
 &\rho V/N^2&-.0946075\\
\gamma=0,\ \Lambda=0,\ \Theta=0,\ (\xi,\eta)\ne(0,0)
 &\rho/(NH)&-.175695
\end{array}
\]
The extrema are on the exact correlated 16 corners of ecff2cf2; every displayed exponent has slope \(-3/2\) in \(\log_A\rho\), so the original dyadic/harmonic aggregation introduces no loss of power. Generally the generic nonzero branch is the controlling one and a uniform choice \(2\log_A T+\log_A X+\log_A Y<.113985\) with fixed margin is sufficient (for the sizes and unit gates used above); no fixed power widening of the stated narrow cap is being suppressed. The generic high-address signed covariance is open, as is the simultaneous origin residue witness without some independent paid condition.

[Exact finite and corner checker](check-first-box-type-i-mixed-short-residues.py): 123,858 residue eliminations (including two explicit nonorigin zero-\(\Lambda\) tests), the literal distinct-local-residue origin counterexample, 1,296 affine digit-pair cap checks and 16 rational corners.
