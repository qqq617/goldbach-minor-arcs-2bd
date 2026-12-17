# First-box 56: exact right von Mangoldt split and all nontrivial factorization cells

Status: an independent **linear, pre-variance** reduction of #531's original \(\mathcal T_{56}^{\circ}\), not a mask on either native-J signed or common-digit chart. It pays every true short/long factorized cell of the auxiliary Vaughan expansion except the two Type I components with a very small short label. The remaining smooth-long comparison is explicitly unproved. The frozen pointwise statement is unchanged.

## 1. Original weight and harmless prime powers

In #531 §1 retain the original left slots \(X,Y,Z,T\); \(X,Y,Z\) are genuine primes, \(T\) is one or two genuine primes as in #446 and each allowed \(T\)-prime exceeds \(A^{.13938+o(1)}\). Retain the true prime \(D\), the full original \(e=j_e Q_e\), \(\mu(e)\), the true product window for \(b=DV\), its logarithm, and all endpoint comparisons defining \(\mathcal T_{56}^{\circ}\). Denote the original left integer by \(n=mU\). For each of the regroupings below the difference is exactly
\[
 {\bf1}_{DVe\mid A-mU}-
       \frac{{\bf1}_{(mU,DVe)=1}}{\varphi(DVe)},\qquad (DVe,A)=1.       \tag{1}
\]
In particular these are the actual full denominators, not a product of separate Euler factors. There is no assumed coprimality between the new factors within \(DVe\); \((V,A)=1\) is mandatory and after splitting is the product of the two unit indicators. Any inequalities between \(D,V,e\), or their product bounds, are retained on the same integers. The two-prime ordering \(D<V\) is already separated by the original scales. Outside the genuine prime support, the natural auxiliary extension is (1) with the same product comparisons and \((DVe,A)=1\); there is no need to impose squarefreeness or extra cross-coprimality on auxiliary composite terms. The identity below is termwise in \(V\) on this extension, so these extra terms cancel exactly when they should.

Replace the indicator of a genuine prime \(V\) by \(\Lambda(V)/\log V\). This agrees at primes, vanishes away from prime powers, and on a proper prime power \(V=p^k\) is \(1/k\). The \((V,A)=1\) factor remains. Work on one physical dyadic \(V\)-range of size \(V_*\); \(A-mU\ne0\) since the original left slots are genuine and each is coprime to \(A\), so \(U>1,\ (U,A)=1\). This is also valid before any regrouping by taking \(U\) to be one genuine left prime. Each \(mU\ll A\) has at most a fixed divisor-power and a fixed log-power worth of original labels and weights. At fixed \(D,e,V\), the true count in (1) is at most \(O_*(1+A/(DVe))=O_*(A/(DVe))\), since the entire modulus is \(\ll A^{.5625+o(1)}\). The center has the same upper bound by \(1/\varphi(DVe)\ll_*1/(DVe)\), before any cancellation. Giving up all further restrictions only enlarges these absolute bounds. The other right-label sum is explicitly
\[
 \sum_{D\asymp D_*}\frac1D\;\sum_{e\asymp E_*}\frac{\tau(e)^{O(1)}}e
       \;\sum_{\substack{V\asymp V_*\\V=p^k,\ k\ge2}}\frac1V
 \ \ll_*\ V_*^{-1/2},
\]
since proper powers have cardinal \(O(\sqrt{V_*}\log(2V_*))\) on this range. Thus replacing the prime by \(\Lambda(V)/\log V\) has total absolute cost \(O_*(A V_*^{-1/2})\), a fixed power saving, uniformly in the original windows. The denominator \(\log V\) is retained from now on. The original smooth or partial-summation log weight \(\log(DV)\) is also retained.

## 2. Exact pre-variance identity and the cutoff partition

Write \(U_0=V_0=A^{.001}\) (integer floors may be used). The elementary Dirichlet convolution identity is
\[
 \Lambda
 =\mu_{\le U_0}*\log-\mu_{\le U_0}*\Lambda_{\le V_0}*1
       +\Lambda_{\le V_0}
       +\mu_{>U_0}*(\Lambda_{>V_0}*1).                             \tag{2}
\]
Indeed \(\Lambda=\mu*\log\), \(\log=\Lambda*1\), and \(\mu*1=\mathbf1_{\{1\}}\). This is used in the original linear weighted summand, not after its variance. The isolated \(\Lambda_{\le V_0}(V)\) is identically zero on \(V\asymp A^{v}\), \(v\ge.29989\).

In the last term put \(V=a n_1\), with independent weights \(\mu(a){\bf1}_{a>U_0}\) and \(\sum_{b\mid n_1,b>V_0}\Lambda(b)\); the latter is bounded by \(\log n_1\). Both actual factors exceed \(A^{.001}\) and their product is unchanged. Every such term is covered by §3. In the first two terms put \(V=a n_1\); their weights are respectively \(\mu_{\le U_0}(a)\log n_1\) and \((\mu_{\le U_0}*\Lambda_{\le V_0})(a)\), the latter with minus sign and the smooth \(1\) column. First-term \(a\le U_0\), second-term \(a\le U_0 V_0\). On \(a\ge A^{.0005}\) their smaller actual factor falls under §3. Integer truncations at \(A^{.0005}\) or at \(U_0,V_0\) can be kept exactly; the overlap in the table absorbs the \(o(1)\) dyadic representative adjustment. In all expansions \(1/\log V\), the \(DV\) parent window and log, \(\mu(e)\), the same factor units at \(A\), and the full center (1) are unchanged.

The only unpaid expression from (2) is the following **actual small-divisor Type I** linear sum, one difference of two usual terms:
\[
 \sum_{a<A^{.0005}}\ \sum_{n_1\asymp V_*/a}
 \frac{\mu_{\le U_0}(a)\log n_1-
    (\mu_{\le U_0}*\Lambda_{\le V_0})(a)}
      {\log(a n_1)}
 \;(\text{same original other labels and weights})\;
 \left({\bf1}_{D e a n_1\mid A-mU}
       -\frac{{\bf1}_{(mU,D e a n_1)=1}}{\varphi(D e a n_1)}\right).
                                                                    \tag{3}
\]
Here \(V=a n_1\), all original parent windows and unit conditions are retained, and \(a\) has only the indicated fixed small size. In a rerun of its first variance, \(n_1\) is an actual smoothable integer \(1\) or \(\log\) column on **both** right copies, not a genuine prime. This identifies a different sufficient smooth-long problem but does not estimate it.

## 3. Coverage of all actual factorizations

Write \(V=V_1V_2\), elect the smaller dyadic factor as \(V_1\), put \(w=\log_A V_1\), and denote the whole \(V\) scale by \(v\). For degree two identities sorting the two chosen labels merely defines a choice of plan: it does not replace their original ordered weights, which may differ. If scales are equal either order is allowed, with \(w\le v/2+o(1)\le .1502\). On the first-box #531 closed frame we may use the independent enclosing endpoints
\[
\begin{gathered}
 y\in[.25995,.26005],\quad z\in[.28995,.29005],\quad t\in[.29995,.30005],\\
 d\in[.199815,.20006],\quad v\in[.29989,.300185],\quad
 \eta\in[.06245,.0625],\quad q\in[.5624,.5625].
\end{gathered}
\]
In the true grid \(q=d+v+\eta\); no correlation is needed to bound the affine expressions below using those independent enclosing ranges. In a plan, \(\nu=\log_A U\), \(P_*=\log_A\ell\), \(f=\nu-P_*,\ \sigma=q-P_*,\ h=2q+f-1\).

| \(w\) range | genuine left \(U\) | new common \(\ell\) | method |
|---|---|---|---|
| \([.00045,.0112]\) | \(T\) (one or two genuine primes) | \(V_2\) | #528 |
| \([.0107,.013]\) | \(Z\) | \(V_2\) | #528 |
| \([.0122,.058]\) | \(Y\) | \(D V_1\) | #528 |
| \([.050,.0865]\) | \(Y\) | \(V_2\) | #528 |
| \([.085,.112]\) | \(Y\) | \(D\) | native J, first inner mark \(R=e\), filled second mark \(B=V_1\) |
| \([.104,.1502]\) | \(Y\) | \(e V_2\) | #528 |

The intervals overlap with fixed room and cover every relevant smaller factor, including the Type II endpoints. They can be assigned by first applicable row in disjoint physical subboxes. All comparisons are made before any square, using the same exact finite mode separation of #306 §4 invoked by #531. Products put in \(\ell\) are simply grouped into a divisor-bounded outer weight \(\lambda_{m,\ell}\) (allowed jointly with \(m\)); products in the complementary inner column are grouped into its divisor-bounded weight, after separating the true parent comparisons. Log weights and \(1/\log(V_1V_2)\) have uniformly bounded normalized derivatives or are handled by partial summation; the finite product-window modes retain actual endpoints. Coincidences of new factors need not be discarded: #528 and J allow shared prime divisors between the two main right columns and arbitrary integer inner labels. The only left short products used are true primes or the allowed genuine \(T\).

In the J row the whole \(t\)-column is \(e V_1 V_2\), with the two **actual** decompositions \(t=e\cdot(V_1V_2)\) and \(t=V_1\cdot(e V_2)\). At the fixed pre-square separated modes each original label and its weight is the same in the two representations; one groups the complementary integer labels in each case. The first small factor has the genuinely separated \(e\) weight (including its original \(\mu\) and original \(e\)-support). The second \(b,r\) weight may be joint as in J; no virtual divisor of a true prime is used. The original exact \(b=DV\) window is not confused with J's fill mark \(V_1\).

For #528 the required margins are \(f>0,\ 2h-\sigma<0,\ 3h-2\nu<0\). On the five indicated rows the respective lower \(f\) and upper last two quantities are
\[
\begin{array}{c|rrr}
 A&.000215&-.001090&-.191020\\
 B&.000465&-.019290&-.195620\\
 C&.001890&-.004415&-.000995\\
 D&.009765&-.005790&-.005120\\
 F&.001265&-.004540&-.001370 .
\end{array}
\]
On E let \(\rho=\eta,\lambda=w\); \(f\ge .05989\), and the three J upper bounds
\[
 h+\rho+\lambda-\sigma,\quad 2h+\rho-\sigma-\lambda,\quad 3h-2\nu-2\rho
\]
are respectively \(-.00295,-.014715,-.089295\). The auxiliary upper \(f<.1336\) and \(\nu+\sigma<2/3\) also hold in every row. This exhausts all actual Type I/II factor cells other than (3) using the stated book inputs, without changing the frozen statement or claiming (3).

Checker: `python -B collab/dot/check_first_box_vaughan_right_split.py`.


[Exact convolution and corner audit](check_first_box_vaughan_right_split.py).
## 4. Exact simplification of the remaining Type I coefficient

For the untreated range \(a<A^{.0005}\), both Vaughan cutoffs are inactive in \((\mu*\Lambda)(a)\) and in \(\mu_{\le U_0}(a)\). The log derivation of \(\mu*1={\bf1}_{\{1\}}\), together with \(\Lambda*1=\log\), gives \((\mu*\Lambda)(a)=-\mu(a)\log a\). Therefore the numerator in (3), divided by \(\log(a n_1)\), is exactly \(\mu(a)\). The unpaid original linear comparison can equivalently be written with the genuine truncated divisor weight \(\sum_{a\mid V,\ a<A^{.0005}}\mu(a)\) on the integer long factor, retaining the original \(\log(DV)\), windows, unit gates and full center. This identity removes no analytic error and does not bound the smooth-long remainder.
