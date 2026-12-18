# Supplement: positive principal right-prime conductor cutoff through .326

Scope: strengthen only the positive \(D_2\)-principal divisor term of the preceding primitive-lattice estimate, retaining the same valid pre-square units, true amplifier gates, signed digit caps, and the true \(D_2\nmid Ag\) branch. The earlier estimate already pays \(f\le A^{.302}\); this supplement pays \(A^{.302}<f\le A^{.326}\) in the same units, not any new physical reciprocal mask.

Fix the actual \((c_0,g,s,t,a,b)\), one of the four activity profiles and its true \(p_X\)-class modulo \(Q\asymp GP^{r_*}\), and one common mode as before. The first character column is the weighted product \(pD_1\) where \(p=p_X\sim X\) is a **genuine prime in that single class**, \(D_1\asymp D\) is the smoothly enlarged integer, and both are units modulo \(c_0\), hence modulo \(f\). No smoothing of the primes or alteration of the \(p\)-class is used. All mode weights are bounded with the original summable mode norm.

The squared coefficient energy after reducing \(pD_1\bmod f\), without its character Parseval factor \(\varphi(f)\), is at most
\[
      O_*\!\left(\frac{XD}{Q}
                \left[1+\frac{D}{f}+\frac{XD}{Q f}\right]\right).       \tag{1}
\]
To prove this, take absolute values of products of the bounded mode weights and count actual ordered collisions \(p d-p'd'=f j\), \(d,d'\asymp D\). Exact equality \(j=0\) costs \(O_*(XD/Q)\): all integer products have divisor-level multiplicity, and the first record count is \(O_*(XD/Q)\). When \(p=p'\), its retained unit condition gives \(f\mid d-d'\) and costs \(O_*(XD/Q\,(1+D/f))\) including all possible endpoints. For distinct primes and \(j\ne0\), there are \(O_*(XD/f)\) nonzero signed possibilities for \(j\), without a \(1\) endpoint: if the actual integer difference window is smaller than \(f\), none occur, and otherwise the count of its nonzero multiples of \(f\) is at most twice its radius divided by \(f\). Fixing \(p,p',j\), the equation pins \(d\) modulo \(p'\), because \(p,p'\) are distinct primes; \(d'\) is then fixed. Its count is \(O_*(1+D/X)=O_*(D/X)\) by the strict \(D\gg X\) separation, whether or not the actual other real gates allow that record. Finally there are \(O_*(X/Q)\) choices of either prime in the actual class, independently as an upper bound, since \(Q\ll_*F P\ll X\). Thus this collision type contributes \(O_*((X/Q)^2(XD/f)(D/X))\), which is exactly the last term in (1). All arguments hold for composite \(f\); only the original \(p,p'\)-unit gate is used for the same-prime branch. Character Parseval therefore supplies the same first column as before with (1) in place of the coarser bound.

The second column, the true \(u=J/(kD_2)\) quotient with its ambient-primitive lattice and exact fold, is unchanged. The \(D_1=d_*D_2\) correction still fixes \(D_2\) first and has the \(p\)-only energy \(\varphi(f)X/Q\) since \(f\gg X\) on this new conductor band. Its \(\sqrt D\) Cauchy from divisor-level counts on actual \(D_2\)-digits restores at most \(\sqrt{XD/Q}\), so is no worse than using (1) and the previous row bound. No signed projection is enlarged when substituting the improved norm.

After the same \((e,k)\) bound and the true outer normalization \(C D_*S^2/G\), the exact strengthened relative bound at each \(f\) is
\[
 \ll_*\frac{\sqrt{Q(f+D)+XD}}{D\sqrt{XD}}\,
       \sqrt{H(1+DH/(PS))(1+Hf/N)}.                                  \tag{2}
\]
Here \(f\) is the primitive conductor while \(F=N/B\) remains the original analytic scale. To evaluate (2), replace \(Q\) by its valid ceiling \(F P\), which is permissible in this nonnegative envelope alone. Since \(f\gg D\) and
\[
      \log_A\!\left(F P f/(XD)\right)
         \ge .302 + .25995 - .5625 + .018
         = .017450
\]
up to the prescribed losses, the first square root is \(\ll_*\sqrt{F P f}\). Both terms \(DH/(P S)\) and \(Hf/N\) have positive exponents through the new conductor band. Using \(\rho=\log_A f\), the exponent of (2) now simplifies exactly to \(h-.5+\rho\) via \(h=x+y+d_{\log}+q-1\). Its maximum for \(\rho\le .326\) is \(.172660-.5+.326=-.001340\). This strict upper bound holds for every gate profile of this actual chart. The positive \(D_2\)-principal term of higher conductor and the actual nonprincipal \(D_2\) term remain open.

[Finite product-residue and correlated exponent audit](check-first-box-inverse-positive-conductor-326.py).
