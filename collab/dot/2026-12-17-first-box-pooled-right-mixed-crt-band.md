# First box: conditional CRT for the full mixed-contrast modulus

Work in the same original pooled, different-\(j\), four-distinct-right covariance of [68e915da](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/68e915da), reference \(W_*=N^2S^5F^2\), with \(F=N/P\). This pays a prescribed residue band of a new full mixed contrast: §3 gives a simple \(A^{.040}\) count, and §4 improves it to \(A^{.068}\) uniformly or \(A^{.090}\) after an exact small-common-gcd split. It is not a bound for the full covariance and is independent of the previously paid ordinary mod-\(r\) contrast or physical lift selectors; no simultaneous subtraction is implied.

## 1. Exact completed character and conditional independence

At each outer tuple \(\omega=(h,d',\ell,r,j,k)\) of the covariance, \(d=d'-h\ell\), \(u_1=d'+j\ell,u_2=d'+k\ell\), \(c_i=r u_i\); write \(v_1=j,v_2=k\), \(x_i^+=A(v_i+h)\bar d,\ x_i^-=A v_i\bar d'\pmod{c_i}\). The raw residues are nonzero at \(r\) and differ by \(u_i A h/(d d')\) modulo \(c_i\), a nonzero multiple of \(u_i\) since \(h,d,d',A\) are units at \(r\). Also both reduce to \(-A/\ell\pmod{u_i}\). Keep all genuine outer gates of 68e915da at this stage.

Put
\[
 D=(u_1,u_2),\quad U_i=u_i/D,\quad L=D U_1 U_2,\quad Q_*=rL.
\]
Since \(\ell\) is a unit at both levels, \(D\mid k-j\ne0\), and \(D\ll F\). Importantly \((U_1,U_2)=1\); no coprimality of \(D\) with either \(U_i\) is assumed. Also \(\gcd(r,u_1u_2)=1\). For the two original right pairs let \(m_i=a_i/p_i-b_i/q_i\) as **rational** representatives (all their denominators are units mod \(Q_*\)). Use the exact selector of
\[
  U_2 m_1-U_1 m_2 \equiv \tau_\omega\pmod {Q_*},
\]
where the prescribed residue can depend on \(\omega\) but not on any of the right labels or digits. Opening the additive delta introduces
\[
 \frac1{Q_*}\sum_{z\bmod Q_*}
              e_{Q_*}(-\tau_\omega z)
              e_{c_1}(z m_1)e_{c_2}(-z m_2).
\]
Thus add \(z\) to every raw argument, with the original two conjugations. Enforce all four prime labels truly distinct by one independent four-color selector and multiply its expectation by \(4^4\). For each fixed coloring the four unrestricted prime sums then factor into actual tables with original caps, and color restrictions independent of the outer tuple.

Write the ordinary integer lifts \(z=t+rD y\), \(0\le t<rD\), \(y\bmod U_1U_2\). Each group depends only on the component \(y_i\bmod U_i\). The additive coefficient likewise splits:
\[
 e_{Q_*}(-\tau_\omega z)
 =e_{Q_*}(-\tau_\omega t)\,
   e_{U_1}(-\tau_\omega\overline{U_2}y_1)\,
   e_{U_2}(-\tau_\omega\overline{U_1}y_2).
\]
This exact equality uses only CRT between \(U_1,U_2\); division by \(D\) modulo either factor is not used. Thus the two conditional group means are independent given \(t\), even with the actual additive weight retained and arbitrary composite \(D\). Bounding their product now ignores only unit-modulus factors.

For either group, at a fixed \(t\), its two shifted arguments continue to differ nontrivially modulo \(r\), so at most one of these slots can ever attain the full physical zero while \(y_i\) varies. That slot can do so at most once because adding \(rD y_i\bmod c_i\) has exact period \(U_i\). At this one \(y_i\) the other slot is nonzero at \(r\). The unconditional product bound from (3) of 68e915da is \(O(A^\epsilon S^2)\) on nonzero arguments and \(O(A^\epsilon H S^2)\) when one argument is zero. Therefore the absolute conditional mean of the product in, say, group 2 is
\[
 O(A^\epsilon S^2(1+H/U_2))=O(A^\epsilon S^2),
\]
because \(U_i\gg N/F=P\gg H\). This handles the true physical origin with the actual nonzero-digit table; it is not a Poisson zero omission. In group 1 use Cauchy and the arithmetic mean to bound its conditional product by half the sum of the two one-table conditional squares
\[
 E(c_i,X,t)=\frac1{U_i}\sum_{y\bmod U_i}|T(c_i,X+t+rD y)|^2 ,
 \tag{1}
\]
weighted in the sum by the common \(1/(rD)\) average over \(t\). Here \(X\) is the raw residue of the specified original slot. All further enlargements below apply only to this **nonnegative** quantity.

## 2. Exact conditional square and admissible positive extension in the short left parameter

Fix \(u=u_i,r,h,j,k,D,t\) and one of group \(i\)'s slots. Its positive integer label \(g\) is \(v_i\) or \(v_i+h\), and its denominator is \(d_*=u-g\ell\). For the fixed table with its own actual color, expand (1). At two right labels \(p,q\asymp S\) with nonzero short digits \(a,b\), write \(n=aq-bp\), \(Q=pq\) (formally \(p^2\) if \(p=q\); this causes no problem with inversion). Complete \(y\) permits exactly \(U_i\mid n\). Then \(n=U_i k_0\), and the leftover phase is
\[
          e_{rD}\big((X+t)k_0\bar Q\big).
 \tag{2}
\]
This identity uses no inverse of \(U_i\) modulo \(rD\). In particular the positive quantity (1) is determined by \(X\bmod rD\), not by a chosen lift to \(c_i=rD U_i\).

This makes the following enlargement legitimate. At fixed \(u,r,h,j,k,D\) retain the genuine \(g>0\), \(D\mid u\), \(D\ll F\), true \(r\) with \(r\nmid A\), original right caps/exclusions and the left containing intervals, and majorize the \(\ell\) weight by fixed smooth nonnegative caps on \(\ell/P\) and \(d_*/N=(u-g\ell)/N\). The latter has support in positive \(d_*\asymp N<r\) and uniformly smooth derivatives in \(\ell/P\) since \(gP/N\ll 1\). Retain \((\ell,D)=1\). For any enlarged \(\ell\), define \(X\bmod rD\) by \(X_r=A g\bar d_* \pmod r\) and \(X_D=-A\bar\ell\pmod D\). It equals the actual projection for all genuine configurations. For added configurations the definition is valid even if \(d_*\) is not prime or \(d_*\) is not a unit at \(u\): \(d_*\) is a unit at \(r\) by its support, and only \(\ell\) must be a unit at \(D\). To realize (1), any lift of this declared residue to \(c_i\) gives the same complete class mean. Thus we may drop the original left prime gates and the relation tying the other level to this value of \(D\) *only now*, after positive domination of (1). We never artificially invert \(d_*\) at \(u\).

For \(k_0=0\) the only true digit equality is \(p=q,a=b\), because the digits are nonzero and smaller than the right primes. Its \(\ell\)-sum is \(O(A^\epsilon P S H)\). For \(k_0\ne0\),
\[
 |k_0|\ll A^\epsilon \frac{HS D}{N}\ll A^\epsilon r\, H/P<r .
\]
Hence all \(k_0\) are units at \(r\). In each residue class \(\ell\pmod D\), the \(D\)-part of (2) is fixed, while its \(r\)-part is
\[
 e_r\!\left(\frac{k_0\bar Q}{D}
                 \left(\frac{A g}{u-g\ell}+t\right)\right).
\]
Its coefficient at the unique simple pole is nonzero: \(r\nmid k_0 D p q A g\), and the progression step \(D\) is a unit at \(r\). Complete the progression variable \((\ell-\ell_0)/D\) mod \(r\) with its actual smooth interval of length \(O(P/D)<r\). The complete additive-twisted sum is \(O(\sqrt r)\) by the single-pole Weil bound, including zero twist, omitting the genuine pole. Smooth completion therefore costs \(O(A^\epsilon\sqrt S)\) per allowed class, uniformly in \(t\), and \(O(A^\epsilon D\sqrt S)\) in total.

The number of off-diagonal short right records with \(U_i\mid aq-bp\) is \(O(A^\epsilon S^2 H^2/U_i)\), even if \(U_i\) is composite. For fixed \(p,a\), let \(d_0=(a,U_i)\). Since \(p\) is a unit at \(U_i\), \(b\) is a multiple of \(d_0\), with \(O(A^\epsilon H/d_0)\) nonzero choices. Then \(q\) is fixed modulo \(U_i/d_0\), with \(O(Sd_0/U_i)\) choices since \(S\gg u\). This is uniform for any fixed color. We obtain
\[
 \sum_{\ell\ {\rm positively\ enlarged}} E(c_i,X,t)
 \ll A^\epsilon\left(P S H+\frac{S^2 H^2 D}{N}\,D\sqrt S\right).
 \tag{3}
\]
The same result follows with fixed polylogarithmic enlarged digit windows after sacrificing \(A^\epsilon\); tails of original common smooth modes can be set at arbitrary positive power with enough decay.

## 3. Normalized cost and scope

Sum over the \(O(A^\epsilon N S F^3)\) choices of \(u_i,r,h,j,k\), and over \(D\mid u_i,\ D\ll F\) at divisor-level expense. The \(t\)-average of (3) is uniform; multiply by \(A^\epsilon S^2\) from the other group. Normalize using \(W_*=N P S F^3 S^4\). Each prescribed outer-dependent full CRT residue costs at most
\[
 A^\epsilon W_*\left(\frac H S+\frac{H^2 F^2\sqrt S}{NP}\right).
\]
The exact corner exponents are at most \(-.14745\) and \(-.0412325\) respectively, the latter by \(3z+\tfrac{11}{2}\sigma-q-2\). Also \(H/U_i\ll H/P\) with upper exponent \(-.10958\), which justified both the origin estimate and the short nonzero \(k_0\) claim. Enumerate any prescribed set of at most \(A^{.040}\) residues separately for each outer tuple. The uniform signed estimate summed over this enumeration retains fixed power \(-.0012325\) before \(A^\epsilon\). No relation between this mixed selector and any old selector has been established; the generic signed four-right covariance remains open.


## 4. Joint \(D\) count: .068 uniformly, or .090 after an exact small-common-gcd split

One may improve the use of (3) without imposing a digit mask anywhere else. Preserve \(D\) as a parameter *before* the final positive enlargement. At fixed \(D\), there are \(O(A^\epsilon N/D)\) choices of \(u_i\) and \(O(A^\epsilon F^2/D)\) choices of \(j,k\), using \(D\mid u_i\) and \(D\mid k-j\ne0\). The \(h,r\) choices are still \(O(A^\epsilon FS)\). These counts hold since \(D\ll F\ll N\), and use two independent commensurability conditions on different variables, not a claimed probabilistic density. They may both be retained when dropping the other constraints on \(\ell\) in (3). In particular a genuinely selected sector \(D\le B\), \(B\ll F\), has for each single mixed residue
\[
 |\mathcal W_{\rm sel}(D\le B)|
 \ll A^\epsilon W_* \sum_{1\le D\ll B}\frac1{D^2}
     \left(\frac H S+\frac{H^2D^2\sqrt S}{NP}\right)
 \ll A^\epsilon W_*\left(\frac H S+
                                    B\,\frac{H^2\sqrt S}{NP}\right).
 \tag{4}
\]
This sums actual \(D\) choices as integers, not as unrestricted divisors after a signed squaring. Uniform \(t\)-averaging at each fixed \(D\) is already in (3). Taking \(B\asymp F\) yields upper exponent \(2z+\tfrac92\sigma-2\le-.0690675\) in the second term, so the unconditional band size \(A^{.068}\) can replace \(A^{.040}\).

There is also a compatible **unprojected** large-\(D\) partition. Before applying any digit selector, take the part \(D>B\) of the genuine pooled four-distinct covariance. Pointwise \(\sum_p|T_p(c_i,x_i^\pm)|\ll A^\epsilon S\) at all its actual unshifted sample rows (nonzero at \(r\)). For each \(D>B\), the same two fixed-\(D\) counts and \(O(P)\) left \(\ell\)'s give \(O(A^\epsilon N P S F^3/D^2)\) outer tuples. Thus this entire *unprojected* large-\(D\) sector is \(O(A^\epsilon W_*/B)\). This is an exact partition by an outside arithmetic label, not an estimate for a digit-selected intersection inside large \(D\). On its complement \(D\le A^{.005}\), (4) pays any prescribed set of at most \(A^{.090}\) mixed residues, since the base exponent of \(H^2\sqrt S/(NP)\) is \(z+\tfrac72\sigma+q-2\le-.0968025\). Large \(D\) then saves \(.005\), and the projected small-\(D\) term saves \(.0018025\) before the arbitrarily small loss. The remaining term is the genuinely signed four-right covariance at \(D\le A^{.005}\) with the selected mixed residues omitted. No intersection with the ordinary mod-\(r\) selector or the physical-lift selector is used.

[Finite CRT, origin, digit-record and corner checks](check-first-box-pooled-right-mixed-crt-band.py).
