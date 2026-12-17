# Smooth-p opposite variance: the artificial old-left-prime p axes

Use the positive opposite-prime norm \({\cal M}\) of [the native smooth-p comparison](2026-12-18-first-box-native-opposite-smooth-p.md), with its actual three-active lift comparison as in [the later low-lift note](2026-12-18-first-box-native-smooth-p-low-lift.md). The original \(p\) is a true prime of size \(S\); the \(p\) that appears below is the subsequently enlarged smooth **integer**, not a prime. This is an exact unit cleanup for that comparison and no estimate of its generic high-lift discrepancy.

At every fixed original \((\ell,t,k,p,u)\), split the actual row packet \(D_{p,u}(r)\) into the summands with \(d\mid p\) and their complement, using the same original \(d\equiv t\bmod\ell\), \(d\ne u\) and actual weights. Write \(X=X^{\rm bad}+X^{\rm good}\) using the unchanged phases and p-gates. In particular \(p\) is still omitted if \(u\mid p\) and the \(r\) summand is zero if \(r\mid p\). These are two literal tables with the same \(W\) and the same nonnegative p cap. The triangle inequality for the square roots of the corresponding norms is exact:
\[
 \left|\sqrt{\mathcal M}-\sqrt{\mathcal M_{\rm good}}\right|
                 \le \sqrt{\mathcal M_{\rm bad}} .
\]

Since \(S\ll N^2\) with large fixed slack, an artificial integer \(p\) in this compact containing interval has at most one distinct prime divisor \(d\asymp N\). In particular there is at most one actual AP \(d\mid p\) at fixed \(p,u\), independent of \(r\). At fixed \((\ell,t,k,u)\), the number of p integers admitting such a \(d\) is
\[
  \le \sum_{\substack{d\equiv t\,(\ell)\\d\ne u}}\!
          O(1+S/d)\ \lesssim\ F S/N
\]
by actual cardinality and \(N\ll S\). The opposite \(r\) sum of the bad packet is at most \(A^\epsilon S\) by absolute count, and the true \(u\) range contains \(O(F)\) in the AP. Therefore the norm of all those terms is
\[
 \mathcal M_{\rm bad}\lesssim P^2K\,F^2 S^3/N .
\]
Relative to the sufficient squared target \(P^2F^3S^3/K\) its ratio is
\[
 \frac{K^2}{N F}\le A^{-.012315+o(1)}
\]
at precisely the old exponent corner \(\sigma+3q-2\le-.012315\). This counts **all** opposite \(r,r'\) and both left packets in the triangle, rather than imposing an unproved signed overlap subtraction. Original true \(p\)'s already satisfied \(d\nmid p\): the cleanup concerns the enlarged norm only.

### Compatible diagonal, strip and high-lift setup

The positive opposite-prime diagonal/strip can also be bounded directly for the good row table: its shell second moment in p is bounded by twice that of the unmodified local \(D_{p,u}(r)\) plus twice that of its bad one-label difference. Per fixed \((\ell,t,k,u,r)\) these are \(O_\epsilon(A^\epsilon SF)\) by the original completion, and \(O_\epsilon(A^\epsilon FS/N)\) by the bad-p count, respectively. Thus the opposite matched/short-strip arguments and constants remain valid before Poisson.

After expanding the good row square, each surviving opposite pair has the extra exact **integer** gate \((p,D_{\rm L})=1\), \(D_{\rm L}=[d,d']\), on top of \((p,c)=1\). It is independent of \(k,w,n,s\) at fixed true original left and opposite right labels. Thus the same common \(k\)-Poisson and the same actual shifted weight apply. In the saved small-\(n\) proof the true p still divides the same nonzero integer \(AB+c n\); this extra gate only decreases that divisor count. The truncated uniform scalar count only uses \(\sum_{p\asymp S}w_p(p/S)/p=O(1)\), also valid with the extra gate. At every individually allowed p the completed uniform scalar still vanishes **exactly** by the band condition \(W(0)=0\) and \(p/K\) outside its fixed support. Therefore all the old small-lift bounds can be re-paid with this exact gate, leaving the same signed high-lift divisor discrepancy but now with \((p,cD_{\rm L})=1\). The p weights are still the actual smoothly extended integer weights; no prime sieve or independent replacement has been used for this step. If needed, the extra gate alone is the exact at-most-four-term finite divisor expansion \(\sum_{a\mid D_{\rm L},\,a\mid p}\mu(a)\), since \(D_{\rm L}\) is a product of one or two distinct true left primes.

[Exact arithmetic checker](check-first-box-native-smooth-p-left-unit.py).
