# Goldbach minor arcs: native mixed cusp and full upper quotient comparisons (2026-12-19)

Continuation of [native factor returns and unanchored partners](2026-12-19-native-factor-returns-and-unanchored-partners.md). All results retain the specified fixed target $A$ and their true original labels. The frozen minor-arcs lemma and its Lean formalization remain open.

- **Two right primes:** the original large-prime factor is replaced by a short convolution and a long integer factor, still with the actual $p,s,X,Z$. In the resulting mixed-cusp representation the entire continuous spectrum and the listed old-origin cuspidal sectors are bounded. The ordinary all-large-prime signed contribution is not estimated. An exact Fricke switch on the same uncut wave and new physical estimates for the alternate geometries permit selecting three local sign conditions without changing the original value apart from normalization and the proved error.
- **Three right primes:** the actual translated major arcs can be evaluated in the true original dual difference. The seven missing-right-prime pages cancel on the same original source; the jointly primitive $b$ and near-full $e$ signed wave remains. A separate same-target shift-energy estimate allows only a polylogarithmic exceptional set of genuine shifts; the original zero shift is not excluded from that set.
- **First box:** both right columns can be replaced by independently truncated Möbius weights without changing the actual $e$. On each of the true and rough-left sources, its own low conductor is paid first; one can then compare their complete high outputs, not assert either is small. Six explicit factor conditions can also be removed from the full unsplit physical discrepancy. The genuine original all-prime shape need not meet those conditions; the ordinary full conductor is still open. Moving either physical right column in two independent mixed-cusp realizations separately pays the exact origins without a retained left prime, including the entire continuous spectrum. The two remaining complete outputs are compared only via their common initial first moment.

## I‑56：不动真 e 的两张自由右表、同一真商的双中心和整低波

用前稿 (1856′) 的真实首量 \(\mathcal T(D,V;\omega)\)、原 \(X,Y,Z,T\)（\(T\) 可含两素）、\(d\in[.199815,.20006],\ v=\pi-d,\ q=\pi+\eta\)，\((n,DVeA)\) 的门按原式，即 \((n,A)=(DVe,A)=1\) 并保单位参照。固定 \(A\)，外符号、原 \(\log(n/a)\log(DV)\)、真 \(e=jP\) 的 \(\omega(e)=\mu(e)\) 与原区间均在；对已选的 56 盒，\(\omega\) 也可为预定的除数幂/对数幂表。采用同一独立物理小格、[原 #531](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 各书面输入，不把 [#532](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 的三列同时替换当作此处的两列独立替换。\(L=\log(2A)\)，\(O_*=O_K(AL^{-K})\) 对各固定 \(K\)。

### 1. 较小右素也可完整还原，疑难步内用真素而非任意合数

取 \(U=\lfloor A^{.00040}\rfloor,\ M_U(m)=\sum_{c|m,\ c\le U}\mu(c)\)。有
\[
 \mathcal T({\bf1}_{\mathbb P},{\bf1}_{\mathbb P};\omega)
       =\mathcal T(M_U,M_U;\omega)+O_* .                                  \tag{1863′}
\]
没有给 \(D,V\) 或其短因子另加两两互素门。为证 (1863′)，先用 (1856′) 只换 \(V\)。下证对任意已经固定、独立于 \(D,e,n\) 的右表 \(\beta(V)\)（可为 \(M_U(V)\)）有 \(\mathcal T({\bf1}_{\mathbb P},\beta;\omega)=\mathcal T(M_U,\beta;\omega)+O_*\)。不能逐个指定 \(V,e\) 后把原首量说成小。

先在原真项和完整单位参照两边删去 \(D\) 被某 \(\ell^k>U,\ k\ge2,\ \ell\) 素整除的记录。非零 \(A-n\) 为该幂倍数的真实正人口不超过 \(A\sum_{\ell^k>U,\ k\ge2}\ell^{-k}\ll A U^{-1/2+o(1)}\)，每个母整数再付除数幂。此和中 \(k\le\log_2 A\) 时把素数上包整数，用每次求和的首项 \(U^{-1}\) 及积分 \(O(U^{1/k-1})\)；更大的 \(k\) 无实际命中。参照按 \(1/\phi(DVe)\ll L^{O(1)}/(DVe)\) 和真倍数倒数和亦有幂余。余 \(D\) 中所有指数至少二的整素幂都 \(\le U\)。选**一份**在平方前的确定性分解：

* 有素因子在 \(U<r\le A^{.10100}\) 时取其中最小者 \(g\)，另 \(h=D/g\)，\(g\) 是真素且 \((g,h)=1\)。它只出现一次。择小门可写成 \(g<\min\{r:r|h,\ r>U\}\)，空集取无穷。这里 \(\log_A g\) 可以略大于 \(d/2\)，不用互换。
* 若无这样的素，至多一枚 \(>A^{.10100}\) 的素因子（\(d\le .20006<.202\)）。把其余整素幂记作小部 \(m\)；没有大素时 \(m=D\)。若 \(1<m\le U\)，一切截断内的除数正是 \(m\) 的所有除数，\(M_U(D)=0\)；\(m=1\) 时 \(D\) 是真正素数，原两权相同。若 \(m>U\)，按素底数从小到大依次乘**整素幂**，取首个超过 \(U\) 的前缀为 \(g\)，故 \(U<g\le U^2\)，\((g,h)=1,\ h=D/g\)。这条分支里的 \(g\) 不必为素数。首达门为 \(g/(P^+(g))^{\operatorname{ord}_{P^+(g)}g}\le U\) 与 \(P^+(g)<P^-(h)\)，无中素、各素幂大小也可由各自一表检验。

在两非平凡分支内原真素项为零。因 \((g,h)=1\)，确有 \(M_U(gh)=\sum_{c_1|g,c_2|h,c_1c_2\le U}\mu(c_1)\mu(c_2)\)。在两边各保本来的素幂、除数及方向记录；上述有限个比较、\(g h,V,ghV,eghV\) 的真正整数窗按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的端点分离（严格比较在半整数处切），模式一范为固定对数幂，\(\log(DV)\) 亦可拆。于是每行右 \(g,h,V,e\) 的独立权有固定除数幂包络，左短素仍未受调制。取 \(u=\log_A g\) 的倍段。下列标记行中括号为 \((\text{左短积},\text{标记};\text{右内列})\)，其余右因子合入公共模数。
\[
\begin{array}{c|l}
 .00040\le u\le .00300 &(XY,Y;h),\ \text{#532 §3 首移动}\\
 .00300\le u\le .04600 &(YT,Y;g),\ \text{#446 §3 第一行}\\
 .04600\le u\le .05650 &(YZ,Y;g),\ \text{#446 §3 第二行}\\
 .05650\le u\le .05810 &(XT,X;ge),\ \text{#446 §3 第三行}\\
 .05810\le u\le .06030 &(XT,X;\ r=g,\ w=e),\ l=hV,\ \text{#530(1)}\\
 .06030\le u\le .06810 &(XZ,X;ge),\ \text{#446 §3 第四行}\\
 .06810\le u\le .10100 &(XY,Y;he),\ \text{#417(2)} .
\end{array}                                                               \tag{1864′}
\]
首行 \(f=x+y+d-u-q\in[.044215,.047360]\)，\(h_{\rm spec}=2q+f-1\in[.169115,.172260]\)，唯一临界 \(q+f+3y/2=x+5y/2+d-u\le .999835\)，满足 #532 §3 首行继承 #470–471 的**严格**末门。中间四个普通应用见 [#446 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/446-six-remaining-right-factorizations-in-two-boxes.md)。唯一需要 \(g\) 的全部素因子 \(>A^{f+\epsilon_0}\) 的行是 [#530(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/530-a-left-prime-with-one-right-factor-removes-036.md)：第二分支 \(u\le .00080\) 不可能到此，第一分支的 \(g\) 真素，\(u-f\ge .04985\)。\(h,V\) 从未在这行当作真素，只合在 \(l\)。末行 \(f=x+y+d-u-\pi\ge.008715\)；\(2f+h_{\rm spec}-y,\ q+5f/4+y/2,\ q+f+3y/2\) 依次 \(\le-.008820,.7451125,.994635\)。各行保原 \(T\) 为一或两素时的许可数量。故全部合数修正 \(O_*\)，证 (1863′)。

### 2. 两个真除数的各自物理中心，全共同模的小响应作有号扣除

按 (1863′) 展开 \(D=c_1 g a,\ V=c_2 g b,\ c_1,c_2\le U\) 带两枚短 Möbius，**现在的 \(g\)** 是 \(\gcd(D/c_1,V/c_2)\)，\((a,b)=1\)，不再是 §1 的所选因子。记
\[
 Q=e c_1c_2 g^2,\quad \rho_Q(k)=\phi(Q)/\phi(Qk),\quad
 \lambda_Q(f)= {\bf1}_{(f,Q)=1}\mu^2(f)/\phi(f),\quad
 B_{Q,f}(m)=c_f(m)-\lambda_Q(f) .                                       \tag{1865′}
\]
\(c_f\) 为标准 Ramanujan 和；\(f=1\) 时 \(B_{Q,1}=0\)。全体右记录仍守 \((Qab,A)=1\) 及原物理窗，允许 \(a,b\) 与 \(Q\) 有公因。删 \(g>A^{.00010}\) 在原**尚未分波**的真项时按 \(g^2|A-n\) 的 \(O(A^{.99990})\) 个母整数及除数软重，中心按真 \(1/g^2\) 倒数和；故此页 \(O_*\)。以 \(W=W(e,c_1,c_2,g,a,b)\) 表全部上述右记录权、原两短 \(\mu\)、原 \(\log(DV)\)、\(\omega(e)\) 和整硬门；\(\alpha(n)\) 仍是原真四/五左标签和原指定 \(\log(n/a_{\rm left})\)。

对 \(m=(A-n)/Q\in\mathbb Z_{>0}\) 与 \(\Delta_t(m)={\bf1}_{t|m}-\rho_Q(t)\)，有
\[
 \mathcal T=\sum_{\substack{e,c_1,c_2,g,a,b,n\\Q|A-n}}
        W\alpha(n)\,\Delta_a(m)\Delta_b(m)+O_*,\qquad
 \Delta_t(m)=\frac1t\sum_{f|t} B_{Q,f}(m).                              \tag{1866′}
\]
这里两个去均值均非均匀整数的 \(1/t\)。确实，条件于 \(Q|A-n\) 与 \(n\) 遍单位，\(m\) 在 \(\gcd(A-Qm,t)=1\) 的剩余类中均匀时 \(\Pr(t|m)=\rho_Q(t)=t^{-1}\prod_{\ell|t,\ell\nmid Q}(1-1/\ell)^{-1}\)；只是中心的有限定义，并不假设真实 \(n\) 服从它。故 \(t\rho_Q(t)=\sum_{f|t}\lambda_Q(f)\)，Ramanujan 恒等立得。因 \((a,b)=1\)，\(\rho_Q(ab)=\rho_Q(a)\rho_Q(b)\) 即使 \(ab,Q\) 有交也成立。

证明物理式时可先把每个 \(1_{(n,m')=1}/\phi(m')\) 换成 \(1/\phi(m')\)，**仅作为整个原负参照**。每实际 \(n\) 是固定数目 \(>A^{.1393}\) 真素的积；右边按 \(m'=Qab\) 聚好后，其倍数权受 \(\tau(m')^C L^C\) 控，故 \(\sum_{m'\le A, (m',n)>1}\tau(m')^CL^C/\phi(m')\ll A^{-.1393+o(1)}\)。相同论证在下文每张聚好短模表反向还门。记 \(D^0_M={\bf1}_{M|A-n}-1/\phi(M)\)。逐项展开，\(D^0_{Qab}\) 减 (1866′) 左边的双差 integrand（不含 \(W\alpha\)）恰为
\[
 \rho_Q(a)D^0_{Qb}+\rho_Q(b)D^0_{Qa}-\rho_Q(a)\rho_Q(b)D^0_Q .           \tag{1867′}
\]
三模均 \(<A^{.364}\)。对指定模的未出现 \(a\) 或 \(b\)，其真实 \(1/a\) 或 \(1/b\) 调和和与除数矩只损对数幂；\(e,c_i,g\) 均由该模的除数读取，实际 \(e=jP\) 自身表示唯一。因而三份均可用下段的短模 BV 整付，不是对一枚左素点态估计。原 \(X\) 真素、\(YZT\) 实标签及其有序帽在已选同一小格内不看右端 \(M\)。左边比较若再分格，按 (1857′)–(1861′) 的原物理肩与非零 \(A-n\) 的移位除数矩；不许把依 \(n\) 的事后选择带到右模表。

在 (1866′) 的展开中，允许选择**任意** \(|z(e,c_1,c_2,g,a,b;f,h)|\le1\)，它可以看全部右整数标签，但不看 \(n\)。只要支在
\[
             f|a,\quad h|b,\qquad Q f h\le A^{.49990},                  \tag{1868′}
\]
相应的整个有号量 \(\sum W\alpha(n){\bf1}_{Q|A-n}(ab)^{-1}
             \sum_{f,h}z\,B_{Q,f}(m)B_{Q,h}(m)\) 就是 \(O_*\)，这里是对两份**完整 Ramanujan 页**，不是给每个本原加性分子另编权。证明用
\[
 B_{Q,f}(m)=\sum_{k|f} k\mu(f/k)({\bf1}_{k|m}-\rho_Q(k)).
                                                                            \tag{1869′}
\]
右侧常数是 \(\sum_{k|f}k\mu(f/k)\rho_Q(k)=\lambda_Q(f)\)，可由 \(\sum_{d|t}\lambda_Q(d)=t\rho_Q(t)\) 反演。从 \((k,l)=1\)（\(k|f,l|h\)）恢复两份真差，产生共同的 \(D^0_{Qkl}-\rho_Q(l)D^0_{Qk}-\rho_Q(k)D^0_{Ql}+\rho_Q(k)\rho_Q(l)D^0_Q\)，四个参照严格抵掉。固定相应模 \(M'\)，全部右系数之和的绝对包络 \(\ll L^C\tau(M')^C\)。例如第一项先给 \(Q,k,l\) 及 \(e,c_i,g\)（均为 \(M'\) 的除数选择），保 \(k|f|a\)，其实际权合至 \(\sum_{a\ll A,k|a} k\tau(a)^C/a\ll\tau(k)^C L^{O(1)}\)，\(b,l\) 同样。若 \(l\) 没进 \(M'\)，则 \(l\rho_Q(l)\ll L^{O(1)}\)，只须 \(\sum_{b\ll A}\tau(b)^C/b\ll L^{O(1)}\)，不为自由 \(l\) 重买一个人口；双负同理。所有 \(M'\le A^{.49990}\)，截断大系数后还单位门，沿 (1861′) 将 \(M'=r k_0\) 拆本原导子；两移动因子的单位限制分别在真 \(X\)、\(YZT\) 保 \(k_0\) 的孔。同一 \(k_0\) 里两个乘大筛给 \(L^{O(1)}\phi(k_0)^{-1}(r_{\rm dyad}^{-1}+X^{-1/2}+(YZT)^{-1/2}+r_{\rm dyad}/\sqrt A)\)。最末项 \(\le A^{-.00010+o(1)}\)；小导子回原未扭 \(X\) 的 SW。模的系数、\(W\)、\(z\) 可有号；正的是取得该 BV 时的完整范，并非在 \(m\) 上作了 Haar 平均。

所以固定 \(A\) 的原一次量只留同一个 \(e=jP\)、原真左积与该真商的高两波
\[
 f|a,\ h|b,\ Qfh>A^{.49990},\qquad
       (a/f)(b/h)<DVe/A^{.49990}\le A^{.06260+o(1)} .                   \tag{1870′}
\]
二式中间用 \(Qab=e D V\) 的字面等。定 \(g\le A^{.00010}\) 后，(1868′) 含一端 \(f\le A^{.13670}\) 与另一端**整** \(h\)，亦含 \(h\le A^{.23680}\) 与整个 \(f\)（最大 .499885/.499860）。两者的交因为在同一次 (1868′) 中可选而只付一次；上游保持的是已换两右槽的同一首量，不许把低波有号估计任意搬到仍是真 \(D,V\) 的删图。两波均大、特别 \(f=a,h=b\) 的普通同源相关没有证明。

---

## I‑56：原真左源把两份真实右表的全部低导子同时扣到 YT；逐 e 比对余下的整高部

沿用 (1856′)–(1870′) 的固定偶数、已经预选的独立物理盒及真实左 \(XYZT\)，总右模 \(J=DVe,\ q=\log_A J\) 指格的尺度，\(e=jP\) 真长素带原 \(\mu(e)\)。原 \(D,V\) 两右都是真素的表示，和同 \(e\) 下两者都已换成 \(M_U\) 的自由表示，各自都保其实际 \(J\) 与全部单位参照。以下不把两表示的任意子族事后相交。\(n\) 上原权、右硬窗、\(O_*\) 同前。用 [#417 原证明，特别 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)，并借鉴 31.16 两真右素的 different-box 准则 originalmissingprime（06:09:40.181699Z）返回原方差的思路；此处是不同的 \(YT\)/五素实际短列及两份多数有重幂的真商分解。未宣称解析估计已形式化。

### 1. 允许任意整模有号系数的本盒水平，不假定模数本身能分离

设 \(\nu_*=y+t\)。若 \(T=T_1T_2\) 是两枚有原标签的真素，再以 \(\tau=\max(\log_A\mathsf T_1,\log_A\mathsf T_2)\) 定
\[
 \nu_*=\max(y+t,\ x+y+\tau).
\]
这里所有对数是已经划定的左 dyad 的代表，不按一次真实命中再换端。选达到 \(\nu_*\) 的原短列，恒标记 \(Y\)：或 \(Y T\)（二/三枚），或 \(X Y T_{\rm long}\)（三枚）；真左补积不动。记
\[
 D_* = A^{\nu_*-.00001}.
\]
下式对同一左源的任意 \((d,A)=1\)、\(|w_d|\le L^C\tau(d)^C\) 成立：
\[
 \sum_{d\le D_*} w_d\,\sum_{\rm left}\alpha(n)
 \left({\bf1}_{d|A-n}-\frac{{\bf1}_{(n,d)=1}}{\phi(d)}\right)=O_* .       \tag{1871′}
\]
尤其 \(d\) 不必方免；它不必是预先可分的二张模表之积。\(d\le A^{.49980}\) 用 (1861′) 的两短列大筛，按本原导子与额外单位门分组，极短在实际真 \(X\) 用 S–W。超大系数在原真项按 \(d|A-n\ne0\) 的除数高矩、在自己单位参照按调和矩预截。其余逐模尺度 \(D=A^\kappa,\ .49980\le\kappa\le\nu_*-.00001\)，用 #417 的实际方差证明，**不是**用其仅声明 \(\kappa\ge.529,f\ge.00015\) 的方便充分范围。共同外模为 \(d\)、内列为 \(1\)，\(F=A^{f+o(1)},H=A^{h+o(1)}\)，\(f=\nu_*-\kappa,\ h=\nu_*+\kappa-1,\ \sigma=y\)。父尺度独取 \(.55990\le\nu_*\le.57077,\ .25995\le y\le.26005\)，其中 \(T_{\rm long}\le A^{.16067+o(1)}\)。

逐项核：内列 \(1\) 使 \(\delta=1\)，原 #417(3) 的真积、两混及双中心先合共同单位类，\(D/N=A^{-f+o(1)}\)；小导子固定其余一/二短素，在真正 \(Y\) 上作区间 Siegel–Walfisz，共 \(U_1=U_2\) 的 \(1/F\) 及混频 \(A^{1.5\nu_*-1+o(1)}\) 都有幂余。\(0.00001\le f\le.07097<.13938\)（共短素在 \((U,A)=1\) 的差 \(U_1-U_2=d g\) 中须除 \(g\)）；\( .05970\le h\le.14153<\sigma\)。原 §4 可先按同一 \(g\) 的 \(Y\) 类取方，真 \(C\asymp N,\ D'\asymp N/Y\)，\(D'\) 可以为两枚左素积，\(F^2<Y\)；所有位置当 \((d,A)>1\) 时仅由原正范放宽。真实光滑帽与原端点仍取同一预分格。原 §5 四项的指数依次有
\[
\begin{aligned}
 2f+h-\sigma&\le-.047440,&2h-\kappa&\le-.287700,\\
 3\kappa+3.25f-1.75-\sigma/2&\le-.1499225,\\
 \nu_*+1.5\sigma-1+(.25+f/4-\sigma)_+
    +\max(0,(10\sigma-27h)/134,(20\sigma-67h)/134)&\le-.02627511 .
\end{aligned}                                                             \tag{1872′}
\]
末行用其 [#301(1),(8)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/301-the-difference-with-variable-hecke-divisor.md) 的实际两异 \(Y\)；同 \(Y\) 的真 \(G=F\) 最坏且 \(\sqrt{AF}/Y>1,\ \sigma<.314\)。数值仅取 \(\kappa=.49980,\nu_*-.00001\) 与上述两个独立端点（余为仿射函数最大值）；\(1.5\nu_*-1\le-.143845\)。做完原 Cauchy 才给一次量 (1871′)。这样既核了 \(.49980\) 到 \(.529\) 的接段，也允许 \(f\) 确小至 \(.00001\)。

### 2. 非方免右模：完整加性真商页拆成哪些乘性层，逐素幂都有准确票

在两自由表示中，仍记 \(D=c_1 g a,\ V=c_2 g b,\ (a,b)=1,\ Q=e c_1c_2g^2,\ J=Qab\)，按 (1865′)–(1866′) 用 \(g\le A^{.00010}\)。固定 \(f|a,h|b,\ M=Q f h\)，对 \(r|M\) 令
\[
 t_s(r)=\prod_{\ell|s}\ell^{(v_\ell(r)-v_\ell(Q))_+},\qquad s=f,h .
\]
定 \(s|ab,\ t|s\) 时写
\[
 E_{Q,s}(t)=
 \begin{cases}
 s\rho_Q(s)/(s/t),& t>1,\ s/t\text{ 方免},\quad(s/t,Qt)=1,\\
 0,&\text{其他}.
 \end{cases}
\]
\(\Psi_r^M(n)=\sum_{\chi\bmod M,\ {\rm cond}(\chi)=r}\overline{\chi(A)}\chi(n)\) 为**不含概率因子**的整本原族。固定 \((n,M)=1\)，有精确式
\[
 {\bf1}_{Q|A-n} B_{Q,f}\big((A-n)/Q\big) B_{Q,h}\big((A-n)/Q\big)
   = \frac1{\phi(Q)}\sum_{r|M}
     E_{Q,f}(t_f(r)) E_{Q,h}(t_h(r))\,\Psi_r^M(n),                      \tag{1873′}
\]
未命中 \(Q\) 的左边定义为 \(0\)。证明在单位群上开 (1869′)。每个 \({\bf1}_{Qkl|A-n}\) 的第 \(r\) 系数是 \({\bf1}_{r|Qkl}/\phi(Qkl)\)，两混和双中心照减；\((f,h)=1\) 使两个局部系数分开。每边的系数恰
\[
 \sum_{k|s} k\rho_Q(k)\mu(s/k)
     \{ {\bf1}_{t|k}-{\bf1}_{t=1}\}.
\]
\(t=1\) 整体为零。\(t>1\) 时各 \(\ell^\beta\parallel s\) 的局部：若 \(v_\ell(t)=\beta\)，得 \(\ell^\beta\rho_Q(\ell^\beta)\)；若不足，则相邻两值作差，只在 \(\beta=1,\ell\nmid Q\) 可不零，并比全取多付 \(1/\ell\)。得到上式。故 \(\ell|Q,\ell^\beta\parallel f h\) 真要求 \(v_\ell(r)=v_\ell(Q)+\beta\)；\(\ell\nmid Q,\beta\ge2\) 同样不能少一层。一个地方 \(f\) 或 \(h\) 全未伸出的主组严格消失。没有把诱导角色不适用的点当单位。

用 (1873′) 替换 (1866′) 的全部真行时，可以先加 \((n,M)=1\)。说明：开 (1869′) 两份，任一真命中模只会是 \(Qkl,Qk,Ql,Q\)，均除非零 \(A-n\) 故与 \(n\) 互素。若 \(\ell|n,M\)，在活的真模已排除 \(\ell\)。当 \(\ell|f|a\)，真 \(k|A-n\) 的项有 \(\ell\nmid k\)；沿 \(\ell k|a\) 合原 \(k/a\) 权及 \(\tau(a)^C\)，较 (1869′) 的合计多 \(L^{O(1)}/\ell\)（容已给定 \(k\) 的除数幂）。当 \(k\) 未命中、只是中心时 \(k\rho_Q(k)\ll L^{O(1)}\)，直接在 \(\ell|a\) 的调和和同省。对 \(h|b\) 对称；\(\ell|Q\) 不可能。从 \(\ell|n,\ \ell>A^{.1393}\) 的有界多枚真素得幂余。这步适用于原单位权，也适用于先给每个 \((f,h)\) 一枚独立于 \(n\) 的有界数；并不声称对还未定义的非单位字符值补任意数据。

进一步允许每个真实 \((e,c_i,g,a,b,f,h,r)\) 一枚模长 \(\le1\)、不依 \(n\) 或本原族中哪个角色的复权。在 (1873′) 的真实原和中**所有 \(r\le D_*\)** 的总贡献为 \(O_*\)。在 \((n,M)=1\) 上反演
\[
 \Psi_r^M(n)=\sum_{s|r}\mu(r/s)\phi(s)D_s(n)\qquad(r>1),
\]
因为 \(\sum_{s|r}\mu(r/s)=0\)。由 \(1/(ab\phi(Q))\ll L^{O(1)}/J\)、每个 \(E\ll L^{O(1)}\) 且所有右标签在固定 \(J\) 上至多 \(\tau(J)^C\) 次，固定 \(s\) 聚合的绝对系数 \(\ll\sum_{s|J\ll A}(s/J)\tau(J)^C L^C\ll\tau(s)^C L^{O(1)}\)。除去 \((n,M)=1\) 的额外孔时，若 \(D_s(n)\ne0,\ \ell|n,M\) 则必有 \((s,\ell)=1\)；用 \(s\ell|J\) 的同一调和和再省 \(1/\ell\)，随后真命中仍按 \(s|A-n\)，参照按 \(1/\phi(s)\)。于是用 (1871′)，不需 \(M\) 方免也不需自由整数与各短 \(\mu(c_i)\) 互素。对 \(r>D_*\) 展开时，所有 \(s|r,\ s\le D_*\) 也可同样支付，若展开须保持其 \(\mu(r/s)\) 和真实 \(D_s(n)\)。
 
因此未知的核只在
\[
   r>D_*,\quad r|Q f h|J,\quad (a/f)(b/h)\cdot (Q f h/r)=J/r
     < A^{q-\nu_*+.00001+o(1)}\le A^{.00261+o(1)} .                     \tag{1874′}
\]
这是一份**共同**缺陷而非两边各花 .00261。任一 \(>A^{.00262}\) 的素在 \(J\) 中出现多少次，剩余 \(r\) 必须全含。若某左五素盒 \(\nu_*>q+.00002\)，其整余空；该类偏斜五素已有部分旧未切估计，新说法是本模表一致性而非把旧整支再计一次。普通 \(T\) 素的真实 \(.560\) 对 \(.5625\) 仍有正宽度；\(r=J,f=a,h=b\) 不因 (1874′) 消失。

### 3. 两份物理表示在每个真实 e 上的整高部比较

给每套原始右记录（真实两素或自由两整数）也可直接在自身 \(J\) 上展开 \(D_J(n)=\phi(J)^{-1}\sum_{1<r|J}\Psi_r^J(n)\)，非单位 \(n\) 时两侧同零。原真素 \(J=DVe\) 是方免，因为 \(\mu(e)\ne0,\ e<D<V\)；自由 \(J\) 不必方免。以与 §2 同一真实除数反演和 \(\phi(s)/\phi(J)\) 聚合，(1871′) 对两套表示各自付所有 \(r\le D_*\)，仍只允许每个**整** \(r\) 一枚可变复权。未扭的自由表示可选直接高部，或 (1873′) 的双波高部。原真素表示的高部强制 \(DVP|r\)，但可能仅含 \(j\) 的部分；此处不把某个角色的点值当作已估。

精确说，去掉原 \(\mu(e)\)（或把它留在各项均可），按前面已规定的顺序分别记每个真实 \(e\) 的两份**未另加谱掩码的**高部总量为 \(H_{\rm prime}(e)\) 与 \(H_{\rm free}(e)\)；自由端含 \(\mu(c_1)\mu(c_2)\)，采用 (1873′) 或直接 \(D_J\) 展开。则
\[
                       \sum_{e=jP\ {\rm 原窗}}
                  |H_{\rm prime}(e)-H_{\rm free}(e)|=O_* .               \tag{1875′}
\]
这是因为 (1863′)、两套各自的低部和 §2 的额外孔等误差全部允许事先取同一任意 \(|\omega(e)|\le1\)；有限集上选每个差的共轭方向即得。若不纳原 \(\mu(e)\)，此处仍限原有的 \(\mu(e)\ne0\) 支集；固定一个 \(e\) 的相对本行精度并未自动改善。这个比较只连接同一 \(A\)、同一左源与实际全高部，不允许把两边独立挑过的正负角色再作等式。

---

## I‑56：同一真 \(e\) 与两自由右槽上，四/五粗整数自己的 \(YT\) 分布水平

取 (1856′)–(1875′) 的真实 #531(1) 已选整格、固定充分大偶数 \(A\)、\(J=DVe,\ e=jP\) 和完整单位差 \(D_b(n)=1_{b|A-n}-1_{(n,b)=1}/\phi(b)\)。以下用 [#417 §§2–4 的物理首方差](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 及项目书面 [#573(1), \(m=2\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，不假设把 #417 的“标记素数”改成整数后其原谱判据仍真。记 \(L=\log(2A),\ z_0=\exp(L/\log^2(2L)),\ R(v)=1_{P^-(v)>z_0}\)，\(O_*=O_K(AL^{-K})\) 对每固定 \(K>0\)。

### 1. 未投影的同一首量先换源：原小右表和大右表皆不求方免，\(e\) 不动

左表 \(F_4\) 为各真实槽 \(X,Y,Z,T\) 取整数各乘 \(R\)；\(F_5\) 称 \(T=T_1T_2\) 两个标签各乘 \(R\)，其余相同。每张均保 \((n,A)=1\)、原指定槽（可能属于 \(T\) 组的真身份）和原 \(\log(n/a_{\rm left})\)，原硬乘积、排序、\(A-n>0\) 与各自实际窗口。原来 \(T\) 单素且其权只看原 \(T\) 时，替代左源是 \(F_4-\tfrac12F_5^{>}\)，后者另有两因子均 \(>A^{.1484}\) 的真窗，用 \(T_1T_2\) 代原 \(T\)。原来是有两枚具名真素的 \(T\) 时，直接 \(F_5\)，每个原始标签与系数原样保留，不再给其引入 \(-1/2\)。原有重复素幂先在正母据 \(p^2|n\) 另付。统一记这个有号左源为 \(F\)，两个右自由权取 \(M_U(w)=\sum_{c|w,c\le U}\mu(c),\ U=\lfloor A^{.00040}\rfloor\)。则
\[
 \sum_{e=jP}|\mathcal T_{\rm prime}(e)-
                \mathcal T_{F,M_U(D)M_U(V)}(e)|=O_* .                  \tag{1876′}
\]
各侧分别指**未投影**的同一 #531(1) 系数去掉或保留原 \(\mu(e)\)，只在原支持上；真 \(D,V\) 自己或两张独立的整数表各守原窗。此处不引用 #532 已把 \(e\) 也换掉的式 (4)。

先对仍是真左源用 (1863′)；然后在 \(M_U(D)M_U(V)\) 上做 [#448 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 的左修正。\(X,Y\) 即 \(A^{.1336}\)-粗数，\(Z,T\) 单素分别须扣双素修正；从一开始 \(T\) 为已分两槽者各自小于 \(A^{.16068}\)，其指标也是该粗糙权。先将大粗表按一或两枚真素展开以执行修正估计。若 \(Z=r s\) 拆开、\(r\le s\)，取短积 \(Y r\) 标 \(Y\)，公共模 \(Ve\)、内列 \(D\)；\(.1336\le\log_A r\le .145025+o(1)\)，#448 §2 的 #417 三门仍真，后者准非方免 \(D\)，\(V,e\) 只在公共列；\(T\) 是否展开不影响。对于从单素 \(T\) 拆的较小因子 \(r\le A^{.1484}\)，此 56 格 \(d\ge .199815\)。取短积 \(X s,\ \log_A s=t-\log_A r\)，公共 \(V\)、内 \(e,D\)。**不能在此对 \(M_U(D)\) 直接调用方免的 #398(3)。** 如 [#532 §3 第二移动](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 用一般合数 [#307(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md)：设 \(\beta=x+\log_A s+\eta,\sigma=d\)，有 \(\beta+\sigma-q\ge .001315+o(1)\)、\(x+\log_A s+q<.880,\ 2\beta+\sigma<.959,\ 2\beta+q+2\sigma<1.722,\ \beta+q+4\sigma+7/96+4(.25-\sigma)/3<1.89\)。完整周期有 \(X s/V\gg A^{.00130}\) 和真实未调 \(X\)，混合 \(1.5(\beta+d)-1<0\)。首方差内两 \(eD\) 的公因 \(\delta\) 按原真差先付大端；余 \(\delta\le L^C\) 按 \(d_i=(D_i,\delta),\ \delta/d_i|e_i\) 分，保 \((D_i/d_i,\delta/d_i)=1\)，再用 #307(2) 的**合数**零差之外计数。硬 \(D,V,e\) 比较在这之前分离。未支付的等大 \(T_1,T_2\) 可以各作 \(A^{.1336}\)-粗数，两有序副本才取半。在所有余槽依次用 [#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 的 \(z_0<p\le A^{.1336}\) 第一行，把 \(D,V\) 合并为任意除数幂表、与 \(e\) 分开，降低左阈值；步骤同 #532 §4，但不合 \(jP\) 与右自由短因子。这些操作均可预乘同一任意 \(|u(e)|\le1\)。只在原左横截面细分；误肩由原 \(n,|A-n|\) 两个固定阶除数矩，右边其各自整数端照保。对偶取 \(u(e)\) 即得 (1876′)。

### 2. 粗整数短积的原方差：共享先在物理点还，不用 \(z_0>A^\epsilon\)

设 \(N=A^\nu,\ S=A^\sigma,\ M\asymp_{\log}A/N,\ P_0=A^\kappa,\ F_0=N/P_0,\ H=L^C P_0/M,\ D_0=N/S\)，下段取 \(A^\epsilon<F_0,\ 1\le H<S,\ D_0<N\) 且 \(N<A^{2/3-\epsilon}\)。短积 \(U=d_0 s\) 取两个或三个实际粗整数槽之积（\(s\) 可以是两粗整数的整个合积）；\(s,d_0\) 有分离的真实系数和 \((U,A)=1\)，假设其中至少一张含可供小导子均布的一条独立单粗整数区间。本段允许其余左列与模 \(l\asymp P_0\) 有任意有除数幂包络的联合权。时间调制、硬肩先按上段办，不向小导子表随意添高实相。用 #417 §2 的一份 \(l,m\) Cauchy，在放大的非负方中求 \(b_0m=A(l)\) 的所有单位 \(b_0\)。目标为方差 \(MN^2 L^{-K}/P_0\)；标记、平滑、取非零频都在此真实父。内右列为 \(1\) 故 \(\delta=1\)。#417(3) 给真积完整周期 \(1_{U_1=U_2(l)}/l\)、两混/双中心各 \(1/[l\phi(l)]\)，在辅助放宽的 \((A,l)>1\) 亦然。混合项减其周期照 #417 §3 的完整 \(l\) Weil 界，只用 \((U_1,A)=1\) 及有界除数幂，费用比 \(\lesssim A^{1.5\nu-1+o(1)}\)，双中心误差 \(O(A^{o(1)}/M)\)。

周期的单位类方差须为 \(\sum_{l\ll P_0}\sum_{a(l)}^*|\mathcal C_{l,a}-\overline{\mathcal C}_l|^2\ll N^2 L^{-K}\)。证明把实乘积的系数按本原导子 \(r>1\)、\(l=k r\) 聚。固定 \(k\) 先保 \((U,k)=1\) 在原列里（不假 \(k,r\) 互素），故 \(r\sim R\ge L^{B}\) 的乘性大筛给 \(L^{O(1)}\phi(k)^{-1}(N^2/R+NR)\)，二范原为 \(\ll N L^{O(1)}\)。用 \(R\lesssim P_0\ll N A^{-\epsilon}\)、\(\sum_k1/\phi(k)\ll L^{O(1)}\)。短 \(1<r\le L^B\) 固定其余一或两槽，在剩下的真 \(R(s_1)\) 未调区间作 SW，连 \((s_1,kA)=1\) 也可保：只在此步，粗糙筛容斥至 \(K'\asymp_B\log L\) 阶，总标签 \(z_0^{K'}=A^{o(1)}\)。若另有单位孔，以 \(\sum_{a|(s_1,kA)}\mu(a)\) 展开；给定两名，公倍数若非 \(r\) 单位该项为零，否则非主字符在原短段的误差 \(O(r)\)，全部端点误仍 \(A^{o(1)}\)。粗筛尾先用模长 \(1\) 的真区间人口 \(\ll S_1(\sum_{p\le z_0}1/p)^{K'}/K'!+ z_0^{K'}\)，**不用乘 \(\tau(kA)\)**，取 \(K'\) 常数够大。这给每个导子和每个真实 \(k\) 所需的任意负对数，\(\sum_{k}1/\phi(k)\) 后足够。真 \(s=T_1T_2\) 则固定 \(T_1\) 只用 \(T_2\) 或短积另端的独立粗槽。原系数若有有界次平滑对数，分部求和即可。

不同之处是 \(U_1,U_2\) 不再由 \(>F_0\) 的素组成。所有共享一素 \(p>z_0\) 的**真乘积**先在物理点上付款。在正母用 \(2|\alpha_{U_1}\alpha_{U_2}|\le|\alpha_{U_1}|^2+|\alpha_{U_2}|^2\)，两端交换，令第一个系数留全部标签。给 \(m,U_1\) 有 \(0\ne A-mU_1\)（\(U_1>1,(U_1,A)=1\)），从其约数读 \(l\)。每 \(p|U_1\) 与 \(l\) 互素，故 \(U_2=U_1(l),\ p|U_2\) 至多 \(O(1+F_0/z_0)\) 个**整数**，不用给每个 \(U_2\) 再乘 \(A^{o(1)}\)。\(\sum_{m,U_1}|\alpha_{U_1}|^2\tau(|A-mU_1|)\ll MN L^{O(1)}\) 用 \(n=mU_1\)、\(\tau(|n|),\tau(|A-n|)\) 两个真平移高矩；正帽上 \(n\ll A L^{O(1)}\)。完整真周期在同一子集上按 \(M/l\) 和相同整数人口另计。因此相对总费用
\[
           \ll L^{O(1)}(F_0^{-1}+z_0^{-1}).                         \tag{1877′}
\]
含 \(U_1=U_2\)；只删真积和**其自身**完整周期，三份负/正参照不随这项再裁，亦不把 \(A^{o(1)}/z_0\) 当小。

现余 \(c=U_1,\ U_2=d_0s,\ c-d_0s=l g\ne0,\ (c,d_0s)=1\)。只写一符号，另一边交换。故 \((c,g)=(d_0,g)=1,\ (A,c)=1\)，即使 \(d_0\) 的素因子小于 \(g\) 也在；反向由这整式恢复 \((l,c d_0s)=1\)。在 \(m\) 上 Poisson，零频为原真周期，非零相和前因确为
\[
 \frac{M}{l}\widehat\psi(a M/l)\,e(Aa/(cl))\, e_c(Aga\,\overline{d_0s}),
 \quad 0<|a|\le H,\qquad s\equiv c\bar d_0\pmod{|g|}.               \tag{1878′}
\]
每个固定真 \(g,c\) 上 \(x=Ag\bar d_0(c)\) 是真单位；因 \(d_0\ll N/S<c\)，给 \(x\) 至多一个此 \(d_0\)（固定倍常数时至多 \(O(1)\)），不需任一槽为素。在每个 \(g\) 上总样本 \(\ll N D_0\)。先按 \(a/H\) 分离 \(\widehat\psi\) 与实相；\(A H/(NP_0)\ll L^C\)，对 \(l/P_0\) 的有界紧支系数有对数幂变差。\(l=(c-d_0s)/g\) 对 \(s\) 单调，故部分和后只须原 \(s\) 区间上每样本可不同的前缀最大值；不能把 \(l/P_0\) 的点导当成 \(s/S\) 的一致点导。当 \(s=T_1T_2\)，其真实系数（及硬窗的每个前缀）是 \(s\) 的同一张除数幂表，幂余步骤才用 \(A^\epsilon\) 包。

对给定 \(g\)，把 \(s\) 按模 \(|g|\) 分各指定类。以全部 \((c,x)^*\) 上各类的四次和放大真实正四范；该和由在 \(s\) 类上乘独立随机符号的**一份** #573(1) 四矩控制，因为 \(\sum_i|Z_i|^4\lesssim \mathbb E|\sum_i\varepsilon_i Z_i|^4\)。若有每行 \(s\)-前缀，在每一整数二分层对“类 × 节点”同时配独立符号，真正控制 \(\sum_{i,I}|Z_{i,I}|^4\) 后隔层用 Cauchy/Hölder，代价仅固定对数幂。四矩输入 \(\lesssim(N^2+S^3H)(SH)^2\)；没有默取 \(1/g\) 密度。剩余非零的原方差 \(\mathcal R\) 由 Hölder 与 \(M/P_0\) 归一得到
\[
 \left(\frac{|\mathcal R|}{MN^2/P_0}\right)^4
    \lesssim F_0^4\,\frac{H^2}{S}
                    \left(1+\frac{S^3H}{N^2}\right).                  \tag{1879′}
\]
这里 \(O(F_0)\) 个真实 \(g\) 的钱**全付**在正根前；没有把不同 \(g\) 搬到同一标记位置。先取四次根，再返 #417 第一 Cauchy，不能跳过一次根。

### 3. 整个实际低部以本身的新源付款，与原真高部只比完整有号和

在 \(F_4,F_5\) 每个真实物理子盒上（另含从四素拆出的 \(F_5^>\)），有与 (1871′) **相同形状且无需左槽是真素**的界
\[
 \sum_{l\le A^{y+t-.00001}}\omega_l\sum_{F_i}\alpha(n)D_l(n)=O_* ,
 \qquad (l,A)=1,\quad|\omega_l|\le\tau(l)^C L^C.                     \tag{1880′}
\]
先截超大模权，或在幂余范中直接用除数软包。\(l\le A^{.49980}\) 用 (1861′) 的两表大筛，极小本原导子用 §2 已证未调粗整数 SW。也可直接用合数模的角色展开，不需方免。对 \(.49980\le\kappa\le .51000\)，用 PQ originalmissingprime（06:09:40.181699Z）§3 两真整钟的 **Poisson/Hölder 证明**，此处的模允许合数有重幂：在真实粗表先付边界及与 \(A\) 的左孔（实际 \(p|A,p>z_0\) 按两移位除数矩），然后用有限粗筛 \(X_i=\delta_i n_i,\delta=\prod_i\delta_i=A^{o(1)}\)。若 \((\delta,l)>1\) 真与参照皆零；否则令 \(W'\) 为四槽中的 \(T\) 或五槽中的 \(Z\) 的整可 Poisson 长度，\(S'=Y/\delta_Y\)，其余自由槽之积长 \(B=A^{1+o(1)}/(W'S')<l\)。除数软重的乘积位 \(b\) 在 \(l\) 单位时 \(\xi=A\overline{\delta b}(l)\) 注入。完整 \(W'\) Poisson 的零频与自己的单位参照零频相消，非零参照是 \(c_l(a)/\phi(l)\)，\(\sum_{0<|a|\le H'}|c_l(a)|\ll H'\tau(l)\)，\(H'=P_0 L^C/W'\le S'\)。对 \((b,l)\) 的 \(O(BP_0)\) 样本施一份 #573 四范，除以左总整数体积后的四次方至多
\[
 \lesssim P_0^3/(A W'S')+P_0^2(S')^2/(A (W')^2)                    \tag{1881′}
\]
（\(A^{o(1)}\) 吸收有限粗筛的短因子与数目）。四/五槽的两个指数上界分别 \((-.02990,-.05980)\)、\((-.01990,-.03980)\)。本小段可在幂余里合 \(\delta_i\)，不在 §2 的 \(1/z_0\) 项前乘这种损失。

对 \(.51000\le\kappa\le .54000\) 用 (1879′) 的 \(U=YZ,\ s=Z\)；其后至 \(y+t-.00001\) 用 \(U=YT,\ s=T\)（五槽时保真实 \(T_1T_2\)）。这两步在尚未作有限容斥的**粗源**上做，各自的小导子可取真 \(Y\) 槽作粗整数 SW。两四次指数 \(4f+2h-\sigma,\ 4f+3h+2\sigma-2\nu\)，\(f=\nu-\kappa,\ h=\nu+\kappa-1\)，独立端点上界依次为 \((-.009450,-.179400)\)、\((-.019450,-.139400)\)。各段 \(P_0/N\ll A^{-.00001+o(1)}\)，\(H\) 合法、混项均小。于是抵原 Cauchy 后有 (1880′)。

在这个**同一**左源及每套未投影的右表示内，现可按 (1873′) 两侧及其反演扣除所有真正本原导子 \(r\le A^{y+t-.00001}\)。模内所有额外单位孔先在真粗源修：固定 \(p|n,p>z_0\) 和已经命中的 \(l|A-n\)，有 \((l,p)=1\)，各未命中位的权以 \(\sum_{lp|J\ll A}(l/J)\tau(J)^C\ll\tau(l)^C L^{O(1)}/p\) 收，不需右模方免；若从真商两中心的加性页起，\(k|a,p|a,p\nmid k\) 的 \(k/a\) 和亦因此给 \(1/p\)，未入真模的 \(k\rho_Q(k)\) 只费对数幂。实际 \(\sum_{p|n}1/p\le L/z_0\)，再用 \(\tau(n),\tau(|A-n|)\) 两移位高矩与参照的同模调和矩，误为 \(O_*\)。共享右 \(g^2\) 仍在**本源未展开**的 \(g>A^{.00010}\) 上先付。此后才可展开有限粗筛。精确地把 (1875′) 定义的两套未选高总量均用共同的 \(r>A^{y+t-.00001}\)，则
\[
 \sum_{e=jP}\left| H_{\rm all\,prime}(e)-
                         H_{F,\mathrm{two\,free}}(e)\right|=O_* .      \tag{1882′}
\]
\((1876′)\)、各源自身的 (1871′)/(1880′) 与单位孔在同一任意 \(u(e)\) 下一致才得此式。此处没有把三真素合短列带来的额外 \(\nu_*>y+t\) 移给粗源。两自由右+所有粗左的 \(r\) 仍须在 \(J/r<A^{.00261+o(1)}\)；其真实 \(r=J,\ f=a,\ h=b\) 的普通满位仍未估。这不是逐个 \(e\) 相对误差，也不是两源任选相异角色仍可比较。

---

## PQR 真双差在同一个 A 上的完整大弧；全三右素与近满 e 的有号共同余量

取 31.16、truequotient (7) 和 quotienttwodifferences（TD）(1) 的真四左素、三右素和全部原 \(\mu(e)\)，不用 #417、#571–573 或七自由整数替代。\(L=\log(2A)\)，\(O_* = O_K(AL^{-K})\) 对每个固定 \(K>0\)。\(b=p_1p_2p_3\sim B,\ e\in I_b\subset[E,2E]\)，\((eb,A)=1,\ (b,e)=1,\ \mu^2(b)=1\)，只需方免的 \(e\)。\(r=XY,XZ,XW\) 三种选择是分别成立； \(n=rm,\ m\) 为余下的**两枚真素**之积（不是原来记作 \(YZW\) 的三素变量）。\(\alpha(r,m)\) 含真四槽、\((n,A)=1\)、原两乘积硬窗与 \(\log(n/X)\)，\(B_b\) 为可有号的有界对数次原右权，包括不必分离的 \(\beta_{pv}\)。同前只在原可分实格，不加依 \(e,n\) 的任意权。一个给定 \(r\) 的两素名至多常数重，同理 \(m\)；遇原硬窗，在小模 S–W 时固定其余真素直接取区间，在真幂余的大筛式中用 truequotient §1 的半整数硬端共同 Fourier 包（每个模式的乘性扭只在大筛中）。原左、右的共素只能是 \(X\)；在 TD 的四项均可一开始保 \((r,b)=1\)，因为 \(b|A-rm\) 是每项必需，且在该处 \((m,b)=1\) 自动成立。

令 \(j_b\) 是每一右记录事前选的任一整数，\(|j_b|\le A^{.0400}\)，可取 0 或正负；在这一选择后方合左两臂与 \(e\)，不准看每个 \(r,m,e\) 再改 \(j_b\)。写
\[
 M=A-rm,\quad M'=A-r(m+bj_b),\qquad
 {\cal I}(j_b)=\sum_{b,r,m}\!{}' B_b\alpha(r,m){\bf1}_{b|M}
       \sum_{e\in I_b,(e,A)=1}\mu(e){\bf1}_{e|M'} .
\]
撇号保原单位/次序。因 \(b\) 在 \(e\) 单位，这确是 TD 的单个正或负平移命中；零/非零端可单独命中，\(e\) 和 \(M'\) 共享小素可以发生。令 \(Q_0=\max be\le A^{.561298+o(1)}\)，\(K_0=A^{.43860}\)，\({\cal M}\) 为所有最简 \(v/k,\ k\le K_0\) 的圆弧 \(\|\theta-v/k\|\le(4kQ_0)^{-1}\) 的并。取一张固定 \(\Psi\in C_c^\infty(\mathbb R)\)，在 \([-2,2]\) 恒为 1，不要求初始短移后仍有正商。用 \(e(x)=\exp(2\pi i x)\)。在下列圆积分中完整整轴的值就是 \({\cal I}(j_b)\)，其**同一实际大弧**有号部分满足
\[
 \int_{\cal M}\sum_{b,r,m}\!{}' B_b\alpha(r,m)e(-M'\theta)
   \sum_{e\in I_b,(e,A)=1}\mu(e)
   \sum_{t\in\mathbb Z}\Psi(be t/A)e(be t\theta)\,d\theta
   = O_* .                                                             \tag{1}
\]
实际上 \([2{\cal I}(0)-{\cal I}(j)-{\cal I}(-j)]/(2H)\) 对 \(1\le j\le H\) 之和是 TD(1) 的原双差，故该整双差在此原物理弧上为 \(O_*\)，无需两个相差 \(bj\) 的真两素积同时存在。只有在回到 TD 等价式时才加它自己的 \(O_*\!+O(AL^C/\sqrt H)+O(A^{1-.00039})\)；原 \(A\) 从不平均。

### 1. 真大弧只选七个缺大素页，真实小 e 波不截

实际位移 \(|brj_b|\le A^{.988770+o(1)}\)；\(|M'|<2A\)，且 \(M'\ne0\)，因 \(r|A-M'\)、\((A,r)=1,\ r>1\)。对每张真 \(be\) 的 \(t\)-和 Poisson，得 \((A/(be))\sum_{\ell\in\mathbb Z}\widehat\Psi(A(\ell/(be)-\theta))\)。无法与弧心 \(v/k\) 相同的真频率距它至少 \(1/(kbe)\)，克服弧宽后还有 \(3/(4kQ_0)\)；相同的才在 \(k|be\) 时存在，且自身弧内可把实积分补为整轴，第一次遗漏处 \(A/(4kQ_0)\ge A^{.000102+o(1)}\)。各弧不交；由固定任意阶光滑衰减，先留例如 \(A^{10}\) 个近整平移后加远尾，总误可任意负幂。整轴 Fourier 反演准确返 \(\Psi(M'/A)=1\)。故真实弧积分等于
\[
 \sum_{b,r,m,e}\!{}'\frac{B_b\alpha(r,m)\mu(e)}{be}
        \sum_{\substack{c|b,\ d|e\\ cd\le K_0}}c_c(M)c_d(M')+O(A^{-10}).
                                                                         \tag{2}
\]
\(c_d\) 是 Ramanujan 和，\(c_c(M')=c_c(M)\) 只用 \(c|b\)。在本 PQR 边界，若 \(c<b\)，\(cd\le A^{.499592-.166050+.061706+o(1)}=A^{.395248+o(1)}\)，而 \(c=b\) 时 \(cd\ge A^{.499572+o(1)}\)。因此 (2) **恰有全部七个 \(c<b\)，并在每个页上保全部 \(d|e\)**。合 \(d\) 得 \(e{\bf1}_{e|M'}\)。这一分离不是在互相交叠的参数窗上把两次正筛相交；没有说 \(k\) 更大时邻近但不同的真频仍不入弧。

### 2. 同一个移量下，缺任何大素角色都可真实支付

先看 (2) 中每种 \(c\)，在真实 \(b\) 单位 \(n\) 上把 \(c_c(A-n)\) 由 \(t|c\) 的 \(t\mu(c/t){\bf1}_{n=A(t)}\) 展开。其单位群常向为 \(1/\phi(c)\)（\(c\) 方免，\((A,b)=1\)）。其余乘性项的本原导子 \(f>1\) 一定是至多两枚真右素；每个按固定槽分成有限份。由于外因 \(1/b\)，\(t/\phi(t)\ll L^C\)，这些项的外系数可按固定 \(b'=b/f\) 先拿 \(1/b'\)，在 \(f\sim F\) 的和中保 \(O(L^C)/\phi(f)\)。固定 \(b'\) 后 \(r\) 上的 \((r,b')=1\) 是共同源的门，\(f\) 上的单位孔由本原角色本身给（\(f\) 方免）；右系数和选中 \(I_b\) 的位置可随整 \(b\) 改。对原整物理 \({\bf1}_{b|M}\) 的 \(\phi(b)^{-1}\sum_{\chi(b)}\overline{\chi(A)}\chi(rm)\) 作同样分宗，所有 \(1<f<b\) 的系数、单位门与此相同，仅其常向系数为 \(1/\phi(b)\)。

原小位测试在**每个真实 \(e\)** 上准确为
\[
 {\bf1}_{e|M'}={1\over\phi(e)}\sum_{\psi(e)}
       \bar\psi(A)\psi(r)\psi(m+\eta),\qquad \eta=bj_b\bmod e .             \tag{3}
\]
若 \(m+\eta\) 不是单位，这确给 0。先给 \(e,\psi,\eta,b'\) 后，\(\psi(r),\psi(m+\eta)\) 已是两张固定有界表；含 \(\eta=bj_b(e)\) 的选择只留在右权。所有共同实调制可保在两真列。对 \(f\) 的本原角色两次采用[普通乘性大筛](https://doi.org/10.1017/9781009445030.005)，Cauchy 及 \(\sum_{b'}1/b'\ll L^C\)。每个固定 \(e,\psi,\eta\) 的 \(f\) 误差相对 \(A\) 至多
\[
 L^C\{F^{-1}+R^{-1/2}+N^{-1/2}+F/\sqrt{RN}\},\qquad
 R\asymp r,\ N\asymp m,\quad RN\asymp_{\log}A .                            \tag{4}
\]
这里 \(r,m\) 的两素列范各按实际长度开根；确系同一 \(f\) 上的两范。三选 \(R\) 的指数为 .441366–.449178，\(N\) 指数 .550822–.558634，\(F\) 指数 .166050–.333542；四费最坏 \(-.166050+o(1)\)。\(\psi\) 的个数抵 \(\phi(e)^{-1}\)，但逐 \(b\) 的 \(\eta\) 确要再付 \(e\)，所以 \(\sum_{e\sim E}e\le A^{.123412+o(1)}\)，仍有 \(-.042638+o(1)\)。若有人把位移改为依 \(b,r\) 共同后选，此处的真两列不成立。

各 \(c\) 的常向外权为 \(B_b/(b\phi(c))\)，或完整 \({\cal I}\) 的 \(B_b/\phi(b)\)，其绝对和只有固定对数次。给真实 \(r,b\) 后用另两真素的源 \(m\)、模 \(e\le2E\) 做普通卷积 BV，其中心是
\({\bf1}_{(A-rbj_b,e)=1}/\phi(e)\)；因 \(m\) 的两个素都大于 \(e\)，非单位目标的真命中与该中心同零。具体 \(e=fu\)，固定 \(u\) 的两表先补自己的单位孔（此处本已全单位），\(f>L^{C_K}\) 用 (4) 的两剩素长度及 \(F/\sqrt{N}\)（\(.061706-.550822/2<-.2137\)）；\(f\le L^{C_K}\) 则固定一枚真素在另一枚未扭真素的**原硬区间**用 Siegel–Walfisz。因右两序窗此时固定、\(r\) 中两名及 \(X\) 固定，对两剩素而言原 \(m_{\rm old}\) 和 \(n\) 门只是乘积区间。可在 \(e\)-最大单位目标/区间后取绝对再合；\(\sum_{u\le2E}1/\phi(u)\ll L^C\)。每 \(r\) 的误差 \(O_K((A/r)L^{-K})\)，按相同 \(r\) 的真常数重及 \(\sum_r1/r\ll L^C\) 还一次。余常数在 \(I_b\) 上由
\(\sum_{(e,A(A-rbj_b))=1}\mu(e)/\phi(e)\ll_K L^{-K}\)
支付，用 TD(5) 的一致 Mertens 卷积；\(A-rbj_b\ne0\) 且其绝对值 \(\ll A\)。至此证 (1)。额外得 **整个 \({\cal I}(j_b)\) 只剩真 \(b\)-本原项**（不是说此项小）。若不用真实 \(\mu(e)\)，须保刚列明的常向而不能报告 (1) 的全抵消。

### 3. 在同一未扭来源上再付高页的长 Möbius 余因子

令 \(Z_*=\exp((\log L)^4)\)。全原有号移的另一个同时有效的结论为
\[
 {\cal I}(j_b)=
 \sum_{b,r,m}\!{}'B_b\alpha(r,m)
 \frac1{\phi(b)}\sum_{\chi\bmod b}^{*}\bar\chi(A)\chi(rm)
 \sum_{e\in I_b,(e,A)=1}\frac{\mu(e)}e
       \sum_{\substack{d|e\\d>E/Z_*}}c_d(M')+O_* .                       \tag{5}
\]
用 (5) 的 \(2, -1,-1\) 三份直接返 TD(1)；各端仍同一 \(A\)、同一 \(r\) 和两个原剩素槽，不把商数位误作独立钟。由上节已经在完整 \(e\) 命中上扣过所有非本原 \(b\) 项；**以下在留下的本原项自身重付所删 \(d\)**，不以两个不同估计的交免费。

给 \(d\le E/Z_*\)，若 \((d,A)>1\) 或 \(d\) 非方免则该系数为零；否则
\[
 \left|\sum_{\substack{e\in I_b,(e,A)=1\\d|e}}\frac{\mu(e)}e\right|
 \ \ll_K\ d^{-1}L^{-K}.                                                    \tag{6}
\]
写 \(e=dh\)，对 \((h,Ad)=1\) 的真实 \(\mu(h)/h\) 在 \(h\asymp E/d\ge Z_*\) 用 TD(5) 的卷积；坏素 \(p|Ad\) 的绝对 Euler 积在 \(1-1/(2\log L)\) 为 \(L^{O(1)}\)，大卷因子 \(>\sqrt{E/d}\) 的尾与经典 \(\exp(-c\sqrt{\log(E/d)})\) 的 Mertens 误均优于任意 \(L^{-K}\)。固定 \(b,d\) 的实际两个端点可相减，\(\mu(d)\) 只保一次。此处绝不能以整源的 \(A^{o(1)}\) 去乘 (6)。

对单位 \(rm\)，\(b\) 的完整本原和是 \(\prod_{p|b}[(p-1){\bf1}_{p|M}-1]\)，故绝对值不超过 \(\sum_{c|b} c{\bf1}_{c|M}\)。非零 \(M'\) 处 \(\sum_{d\le2E}|c_d(M')|/d\ll L\tau(|M'|)\)，由 Ramanujan 的除数式。对每个 \(c|M,\ c|b\) 写 \(z=M'/c\)。固定 \(r,b,c\) 时真 \(m\mapsto z\) 一一（真素名只常数重），且
\[
 0<|z|\ll A/c,\quad z\equiv A\bar c\pmod r,\quad(Ac,r)=1,\qquad
 \sum_{\substack{0<|z|\ll A/c\\z=A\bar c\ (r)}}\tau(|z|)
       \ll (A/c)\,L^{C}/\phi(r).                                          \tag{7}
\]
最后用 [Shiu, Theorem 1](https://doi.org/10.1515/crll.1980.313.161) 对 \(\tau\)。具体 \(T\asymp A/c\ge A^{.500408+o(1)}\)，\(r\le A^{.449178+o(1)}\)；\(A^{-.01}T\le |z|\ll T\) 逐整倍段有 \(r\le |z|^{.93}\)，满足定余量的真单位进程和短区间条件；较小段用 \((1+A^{-.01}T/r)A^{o(1)}\ll T/r\) 而不是把 \(A^{o(1)}\) 用在全段。两号分别用相应单位类。由于 \(\tau(|M'|)\le\tau(c)\tau(|z|)\)，原本原票在 (6) 后的总绝对预算至多 \(A L^C\sum_r1/\phi(r)\sum_b\sum_{c|b}\tau(c)/\phi(b)\ll A L^{C'}\)，真实\(\beta\)、 \(\log\) 与硬窗都可在此正上界取绝对。故 (5) 成立。其余位要求 \(e/d<2Z_*\)；包括 \(d=e\) 的全活未扭物理有号源，(1) 和 (5) 均不给该源协方差界。

---

## 31.16 原两右素：将未筛大素的整列送回实际混尖点；全连续及若干整离散来自同一次量

固定每个充分大偶数 \(A\)，\(L=\log(2A)\)，\(O_*=O_K(AL^{-K})\) 对每个固定 \(K>0\)。只取 originalmissingprime（06:09:40.181699Z）开头的**原** \(e=j\rho,\ j<A^{.0035},\ \rho>A^{.034}\) 真素分支。\(p<s\) 仍是原来的两枚真素，\(X,Y,Z,W\) 起初也是原四真素；\(n=XYZW\)，\(D_m(n)=1_{m|A-n}-1_{(n,m)=1}/\phi(m)\)。四左槽、\(ps,e,pse\) 的真实窗与幂盒 \(x=.166098\pm.000010,\ y=.275288\pm.000010,\ z=.275554\pm.000010,\ w=1-x-y-z,\ \pi=.499582\pm.000010,\eta=.061696\pm.000010,\ q=\pi+\eta,\ .166050\le\log_A p\le.172850\) 同前；保 \((n p s j\rho,A)=1\)、\(h_0<n<A-h_0,\ h_0=\lfloor A^{63/64}\rfloor\)、原指定位置、\((\log(n/X))\log(ps)\) 和整支外号。这里用 [#417 书面估计](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)，不声称形式化。以下不是 #517 先平方的四内素，也不是把别稿剪过精确导子的权搬来。

### 1. 一次量中的大素变成一列真正平滑的模数

取 \(B=\lfloor A^{.0030}\rfloor\)。在原首量把 \((j,\rho)\) 两标签及其 \(-\mu(j)\) 换成
\[
       a=jc\le B,\quad e=a r,\quad r\ge1,\qquad
             -\mu(j)\mu(c),\quad (a r ps,A)=1.                         \tag{1}
\]
保原 \(e\) 硬窗；\(r\) 不再有任何素性或与 \(a\) 的互素门。若只有题设的 \(\rho>A^{.034}\)，它由 \(e/j>A^{.058+o(1)}\) 自动，故可合成每个 \(a\) 的 \(-(\mu*\mu)(a)\)。若再预分了 \(\rho\) 原倍段，仍按真实 \(\rho=cr\) 保，\(j,c\) 不须合。等式误 \(O_*\)，是相对于整个 (1)，非固定一枚 \(p,s,j\) 的相对量。

确实 \(j>B\) 时以 \(t=j,\ l=ps\rho,\ U=ZW,\ {\rm mark}=Z\) 用 #417(2)。对 \(j\le B\) 写 \(U_j=\lfloor B/j\rfloor,\ M_{U_j}(b)=\sum_{c|b,c\le U_j}\mu(c)\)，在**尚有四真左素**的首量中由 \({\bf1}_{\mathbb P}(\rho)\) 换 \(M_{U_j}(\rho)\)。先以 \(\Lambda_{\rm vM}(\rho)/\log\rho\) 代素指示；额外 \(\rho=\ell^k,\ k\ge2,\ \rho\gg A^{.058}\)，真项用 \(\rho|A-n\ne0\) 的倍数人口与移位除数矩，中心用 \(\sum_{\ell^k>A^{.058-o(1)}}\ell^{-k}\ll A^{-.029+o(1)}\)。因 \(U_j^4\ll \rho\)，Vaughan 的字面卷积给
\[
 \Lambda_{\rm vM}(\rho)-(\log\rho)M_{U_j}(\rho)
 =-\sum_{\substack{i k b=\rho\\ i,k\le U_j,\ ik>U_j}}\mu(i)\Lambda_{\rm vM}(k)
 +\sum_{\substack{i k b=\rho\\ i,k>U_j}}\mu(i)\Lambda_{\rm vM}(k).       \tag{2}
\]
亦可将 \(\mu=\mu_{\le U_j}+\mu_{>U_j}\)、\(\log=1*\Lambda_{\rm vM}\) 代入 \(\Lambda_{\rm vM}=\mu*\log\) 直接验证。在首和取 \(ik,b\)，次和取 \(i,kb\)，令其较小与较大为 \(g,h\)（平手依预定次序）。均是真 \(U_j<g\le\sqrt{\rho}\) 的两整数；\(t=jg,\ l=psh\)，\(.0030+o(1)\le b_1=\log_A(jg)\le(\eta+.0030)/2+o(1)<.0326\)。不把 \(j\) 固定后丢其整人口：它合到真实 \(t\)，各 \(j i\le B,jk\le B,g\le h,jgh\) 的跨列比较及 \(1/\log(gh)\) 均先按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 用真实半格 Fourier/紧档光滑分离；每个 \(l,t\) 的标签重不超过固定除数幂，不把高模式给真标记素。\(p,s\) 仍是原 \(l\) 的真标签。
\[
\begin{array}{c|c|c|rrrr}
 b_1 & U&{\rm mark}&\inf f&\sup(2f+h_{\rm sp}-\sigma)&
 \sup(q+1.25f+\sigma/2)&\sup(q+f+1.5\sigma)\\ \hline
 [.0030,.018]&ZW&Z&.000296&-.106900&.718260&.989980\\
 [.018,.0326]&YZ&Y&.007524&-.086170&.726662&.996409
\end{array}                                                             \tag{3}
\]
这里 \(f=\log_AU+b_1-q,\ h_{\rm sp}=2q+f-1\)，\(\sigma<.279\)。首行也罩 \(j>B\) 时的 \(b_1=\log_A j\)。由 #417(2)（允许内、外模交）整付 (2)。此步因 \(\rho\) 是真素且 \(j<\rho\) 才可从 \(\mu(j\rho)\) 取原 \(-\mu(j)\)；在代换后不伪添 \((r,j)=1\)。

现在**只换真实 \(W,Y\)**，保真 \(X,Z,p,s\) 在位。按 originalfourfree（06:01:30.835550Z）§1，先 \(W\) 的真半素差：取 \(U=XYu,\ {\rm mark}=Y,\ W=uv,\ t=1,\ l=psar\)；再 \(Y=uv\) 的真差，取 \(U=XZu,\ {\rm mark}=Z,\ m=Wv\)，其中 \(W\) 已换成原粗函数。原 (2) 的 \(C_W,C_Y{\bf1}_{\mathbb P}(Z)\) 两行直接适用，完全不需 \(Z\) 双修正。继用 [#402(7)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/402-the-balanced-point-as-an-integer-sum.md) 与 [#480 §5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/480-the-entire-remainder-with-free-integer-factors.md) 把两槽的粗界退到 \(z_0=\exp(L/\log^2(2L))\)；\(ps\) 仍真粗，两右表仍以 \(ps,e\) 独立，\(e\) 现在是 (1) 下真除数级的一表。\(X,Z\) 继续取不除 \(A\) 的真素。仅在两变量实际均粗时，按 \(v|A,\ v>z_0,v|n\) 的移位/调和矩可免去它们的 \((YW,A)=1\)。再作与原稿相同的两份有限容斥 \(Y=\delta_1 y_1,W=\delta_2 y_2,\delta=\delta_1\delta_2\le A^{o(1)}\)，各自有真正紧帽 \(F_i(y_i/T_i)\)，\(T_1\asymp Y_{\rm sc}/\delta_1,T_2\asymp W_{\rm sc}/\delta_2\)。短除数/平滑只在上述次序操作；保每张真实对数、标签及其符号。

此主表示可直接用光滑 \(r\) 帽：在原左端先按 originalfourfree §1 的整母窄肩支付、右端的原 \(e,ps,pse\) 与额外真 \(cr\) 窗在固定 \(p,s,j,c\) 后给 \(r\asymp R_a=E/a\) 的区间，\(E\asymp A^\eta\)。各端磨宽 \(\Delta R_a,\ \Delta=L^{-C_K}\)。在该完整一次式上，固定 \(p,s,j,c\) 其肩的 \(\sum_r 1/(psar)\ll(\Delta+1/R_a)/(psa)\)；真项先按每个 \(psar|A-n\ne0\) 数整数 \(n\) 得 \(O(A/(psar))\)，随后由 \(\tau(n),\tau(A-n)\) 的高矩及 Cauchy 恢复命名与其余权（每个 \(n\) 的总真命中是除数幂）。中心按 \(1/\phi(psar)\) 同样。\(R_a\gg A^{.058}\)，可先选足 \(C_K\)。所得主项完全是新 \(r\) 的原物理光滑帽，不是把证明 (2) 时的任意高实调制留作模数试验。

### 2. 对一般固定 A 的真实互素孔、两份 Poisson 与一枚混尖

写 \(B_0=ps,\ D_b=XZ,\ D=D_b\delta,\ \mathcal Q\asymp B_0 E\)。真 \((psa,A)=1\)。在 \((r,A)=1\) 的原两自由槽行，若 \((D,psar)>1\) 两项均零；其余 \(n=D y_1 y_2\)。把它延到所有 \(r\) 时，明确使用
\[
 1_{(D,m)=1}\left[
    1_{(y_1,m)=1}\,1_{y_2=A\overline{D y_1}\ (m)}
      - 1_{(y_1y_2,m)=1}/\phi(m)\right],\qquad m=B_0 a r .                \tag{4}
\]
只在原 \((r,A)=1\) 断言它等于原差；在非单位人工行其正项仍只可能 \(m|A-n\)。对这张**整物理延拓**以 \(\sum_{h|(A,r)}\mu(h)\) 还门。给 \(h|A,\ h>A^{.00010}\)，固定 \(n\) 的命中标签由非零 \(A-n\) 的除数给出；且 \(h|n\)，合所有实际 \(h\) 的真项 \(\ll A^{1-.00010+o(1)}\)。中心按 \(1/(B_0ar)\)、\(h|r\) 的倒数和同价。删此尾是先在原完整 (4)，不向每个频率/每个谱倒推该省。留下 \(h\le A^{.00010}\)，令 \(r=hR,\ Q_0=B_0ah,\ R\asymp E/(ah)\)。须 \((Q_0,D)=1,\ (R,D)=1\)，**不用 \((R,Q_0 A)=1\)**；特别 \(h\) 与 \(A\) 可共幂。四枚大素必全异：同端/跨端相交非因尺度排除者，在 \((Q_0,D)=1\) 的初始原行确被排除。

在 (4) 对两个实槽整 Poisson（\(\widehat F(v)=\int F(t)e(-tv)\,dt\)）。\((D,m)=1,\ m=Q_0R\)；\(\alpha,\beta\) 分别属于第一、二槽。前因 \(T_1T_2/m^2\)，乘两真帽 \(\widehat F_1(\alpha T_1/m)\widehat F_2(\beta T_2/m)\)，有限核恰为
\[
 S(A\beta\bar D,\alpha;m)-c_m(\alpha)c_m(\beta)/\phi(m).
                                                                         \tag{5}
\]
\(\beta=0\) 的整轴逐格为零；人工 \((A,m)>1\) 时，\(\alpha=0,\beta\ne0\) 是 \(c_m(A\beta)-c_m(\beta)\)，不是假零。\(|\beta|\le K_2\lesssim\mathcal Q/T_2\) 的总 \(\sum|c_m(A\beta)|\lesssim K_2(A,m)\)，由 \((A,m)\le r\ll E\) 得该轴相对 \(A\) 的费用 \(\lesssim E/T_2\)。在双非零上，完整负参考因 \(\sum_{0<|k|\le K}|c_m(k)|\lesssim K\)，相对至多 \(\lesssim 1/(T_1T_2)\)。此处以实际 \(\sum_{p,s,a,h,R}1/m\lesssim1\)（软标尺）还标签。二阶 Gevrey/固定余量允许截各 \(|\alpha|\ll L^{C'}\mathcal Q/T_1,|\beta|\ll L^{C'}\mathcal Q/T_2\)，省意外小值不必改帽。在任一非零双倍档 \(K_1,K_2\)，Weil 给整个几何相对 \(\lesssim K_1K_2/\sqrt{\mathcal Q}\)：\( (\alpha,A\beta,m)^{1/2}\) 仅按真实非零 \(\alpha\) 的 \(d|\alpha,\ d|m\) 合，未假 \(m\perp A\)。所以可同时去实际 \(|\alpha\beta|\le A^{.28050}\) 的所有完整双倍档（跨末肩可按原绝对估计同付），最坏 \(-.000129\)。下面的整谱界独立覆盖全部双波，包含自然端。

由 [Kıral–Young, Prop. 2.6, (2.13)–(2.14)](https://arxiv.org/pdf/1710.00914#page=5)，余下的正核就是 \(\Gamma_0(\mathcal L)\) 从 \(\infty\) 至 \(1/Q_0\) 的 Kloosterman 和，\(\mathcal L=Q_0D\)，真模 \(Q_0R\sqrt D,\ (R,D)=1\)，输入 \((A\beta,\alpha)\)。对应标准 \(1/(Q_0R\sqrt D)\) 时整试验的幅必须乘 \(T_1T_2\sqrt D/\mathcal Q\)，再把 \(\mathcal Q/m\) 收进紧帽。两位不同尖点，\(D>1\)。真 Bessel 自变量的尺度
\[
 X_* \asymp {\sqrt{A K_1 K_2}\over \mathcal Q\sqrt D},\qquad
 K_1K_2\lesssim {\mathcal Q^2\over T_1T_2},\quad
         DT_1T_2\asymp_{\log} A .                                      \tag{6}
\]
使用 [Pascadi, Lemma D、Prop. E](https://arxiv.org/pdf/2404.04239#page=14) 的同号/异号两种真 Kuznetsov，而非一个虚构同尖序列。对于每 \(\alpha,\beta\) 的原完整紧模数帽，其正规化各固定阶对数导数只损 \(L^{O_K(1)}\)，几何支持 \(x\asymp X_*\)，\(A^{-O(1)}\le X_*\lesssim A^{o(1)}\)。实谱与独立 hol 的变换软有界，大实参数/大权按该帽和 Bessel 方程任意多次下降；真互补 \(t_f\) 允许 \(1+X_*^{-2|\Im t_f|}\)，只用 \(|\Im t_f|\le7/64\)。同号有 hol，异号没有；两符号的 Maaß、连续及真实部分 \(W_D\) 均按原公式在位。

### 3. 普通高带也有效的估计：所有连续，及保留大素起源的整类

记 \(\mathcal B=p s X Z,\ m_0=ah\delta\le A^{.00310+o(1)}\)，\((m_0,\mathcal B)=1,\ \mathcal L=m_0\mathcal B\)。令一个 cuspidal 新起源在四枚不同大素中保留的积为 \(T|\mathcal B\)；其在 \(m_0\) 部分的精确导子 \(t_0|m_0\) 不限。令 \(M_b=\mathcal B/T,\ D_f=(M_b,XZ)\)。\(\theta=0\) 对 hol、\(\theta=7/64\) 对 Maaß。下式在**一次量相对 \(A\)**、包含整 \(K_1,K_2\) 与所有实际标签的尺度成立：
\[
 \lesssim A^{.00610+o(1)} {\mathcal Q\sqrt{D_b}\over A}
 {T\over\sqrt{D_f}}\min\left\{(A D_f)^\theta,\
        (1+\sqrt A/T)^{1/2}(1+\sqrt{D_f}/T)^{1/2}\right\}.               \tag{7}
\]
右方的尺寸取各自所在 dyad。连续谱同式取 \(T=1,\theta=0\)。这里的 .00610 包含 \(a=jc\) **全人口** .0030 与实际小层 .00310，不假按每模 \(r\) 仍有 \(1/a\) 的旧几何增益。

证明 (7)。于某一 \(t_0T\) 本原形 \(f\) 上，\(T\) 中每个大素保真实 Fricke 号（可取绝）；每个未保的大素 \(\ell|M_b\) 是两维旧复制，裸 Gram 为 \((\ell+1)\left(\begin{smallmatrix}1&b_\ell\\b_\ell&1\end{smallmatrix}\right)\)，\(b_\ell=\sqrt\ell\,\lambda_f(\ell)/(\ell+1)\)。\(W_D\) 只在 \(\ell|D_f\) 交换该两顶点。在两边 Fourier 输入上留原旧指数 \(i_\ell,j_\ell\in\{0,1\}\)，实际要 \(\ell^{i_\ell}|A\beta,\ \ell^{j_\ell}|\alpha\)，分别乘 \(\ell^{i_\ell/2},\ell^{j_\ell/2}\)。由于 \((A,\mathcal B)=1\)，第一孔等于 \(\ell^{i_\ell}|\beta\)。Gram 逆中 \((1-b_\ell^2)^{-1}\ll1\)，另有 \((-b_\ell)^{o_\ell}\)，\(o_\ell=1\) 当且仅当 \(i_\ell\ne j_\ell\mathbin{\rm xor}1_{\ell|D_f}\)。这些是真 tensor 分量，不是独立更换谱权；见 [Petrow–Young §2](https://discovery.ucl.ac.uk/id/eprint/10084823/1/PetrowYoung1.pdf#page=9) 以及此前 leftorigins §1。大小谱截至 \(A^\epsilon\) 后再合尾，所有以下软因子可取任意小的固定幂。

小层不能假方免。对 \(t_0|m_0\) 使用 [Blomer–Milićević 的旧类正交化，见 Young §8.5](https://arxiv.org/pdf/1710.03624#page=26) 或 [arbitrary-level hol, Prop. 2.2](https://link.springer.com/article/10.1007/s40993-017-0091-9)：旧单位向量是 \(\sum_{d|g}\xi_g(d) f|V_d,\ g|m_0/t_0\)；\(|\xi_g(d)|\ll_\epsilon (m_0T)^\epsilon\)。原 \(f\) 从 \(t_0T\) 归一到 \(m_0T\) 的体积因子至多 1。小层 \(W_\delta\) 在该旧空间酉，只需按两组旧坐标取绝，项数软。\(d\) 处真实 Fourier 系数仍为 \(\sqrt d\,1_{d|n'}\lambda_f(|n'|/d)\)，两端 \(\sqrt d\) 合至多 \(m_0\)。不需 \(A\perp m_0\)。例如先除大端标签 \(b|\beta\)，小复制 \(d|A(\beta/b)\) 后令 \(r_d=(d,A)\)：实际 \(\beta/b=(d/r_d)k\)，新指标正是 \((A/r_d)|k|\)。另一端同理且不用 \(A\)。所有正负号均分开在非零档。

用 [uniform Rankin–Selberg, Assing–Blomer–Li §7.2](https://www.sciencedirect.com/science/article/abs/pii/S0001870821005156) 的 \(\sum_{n\le K}|\lambda_f(n)|^2\lesssim K\)。按上述真实倍数先缩短两个档，再对实际 \(A'=A/r_d\) 写 \(\lambda_f(A' k)=\sum_{v|(A',k),(v,t_0T)=1}\mu(v)\lambda_f(A'/v)\lambda_f(k/v)\)。这是 Hecke 反演，坏素处按本原的完全乘性，不假 \(k\perp t_0T\)。因此两端非零 \(\alpha,\beta\) 的完整绝对和给 \(K_1K_2\prod_{\ell|M_b}\ell^{-i_\ell-j_\ell}\) 乘软多份 \(|\lambda_f(A'/v)|/v\)，并可舍去小复制缩短的额外好处；无倍数的档真为空。这里 Bessel 已用 (6) 的统一包，故绝不把 \(f\)-有关的 \(\alpha,\beta\) 点值当独立参数。把大复制两个 \(\sqrt{\ell}\) 和 Gram 并回后，除共同 \(M_b^{-1}\) 外，尚有
\(\prod_{\ell|M_b}\ell^{-(i_\ell+j_\ell+o_\ell)/2}|\lambda_f(O)|,\ O=\prod_{o_\ell=1}\ell\)。
在翻转处 \(i_\ell+j_\ell+o_\ell\ge1\)，未翻处若 \(o_\ell=1\) 则 \(\ge2\)。置 \(O_0=O/(O,D_f)\)，故这一份最多 \(D_f^{-1/2}O_0^{-1}|\lambda_f(O)|\)。

真谐测度下，在本原级 \(t_0T\) 可只对 \(\lambda_f(A'/v)\lambda_f(O)\) 用两种界。逐点 Ramanujan 界（hol 为 Deligne，Maaß 为 Kim–Sarnak）与一次 \(n=1\) 谐测度和，给 \((A D_f)^\theta\)；\(O_0^\theta\) 由 \(O_0^{-1}\) 吸收。或用 [Pascadi Lemma G](https://arxiv.org/pdf/2404.04239#page=17) 在 \(\infty\) 的两个**固定指标**平方，Cauchy 后给 (7) 第二项：\(A'/v\perp T\)，故 \((t_0T,A'/v)^{1/2}/(t_0T)\le1/T\)；\(O\perp t_0T\)，且 \(O\le D_f O_0\)，其多余 \(O_0^{1/4}\) 也已付。只在 \(v|\!A'\) 的实际软枚举中分别做，不以 \(A\) 为新平均变量。对小实/互补谱上面的 \(X_*^{-2\theta}\) 尚在；\(K_1K_2(1+X_*^{-2\theta})\) 对 \(K_1K_2\) 的两项各单调递增，在真实顶 \(K_1K_2\lesssim \mathcal Q^2/(T_1T_2)\) 时不会多于这个顶的软倍。于是全宽可按自然顶代值，不是删除小频时假其互补无增幅。

大素四标签数 \(\lesssim B_0 D_b\)，\(a=jc\le B\) 至多 \(A^{.0030+o(1)}\) 份，\(h|A,\boldsymbol\delta,t_0\) 等只软多。归还 \(T_1T_2\sqrt D/\mathcal Q\)、\(1/M_b\)、两频真顶及一次量 \(A\)，正给 (7)。对连续，[Young §§8.3–9](https://arxiv.org/pdf/1710.03624#page=21) 的平凡中心特征意味着新诱导对的两个互逆原始字符同导 \(q_\chi\)，新级 \(q_\chi^2|m_0\)：四枚只出现一次的大素全在未分歧旧类。相同归一的 Gram 与上述两端大复制完全相同（Young Lemma 8.3, §8.5），\(|\lambda_{\chi,t}(n)|\le\tau(n)\)。小层部分 Fricke 可能置换一对字符，保其酉范；两份归一第一系数的乘积先在同 \(q_\chi^2\) 的两张原新诱导表用 Cauchy，再由 Lemma G 的 \(n=1\) 全连续票支配，各 \(q_\chi^2|m_0\) 仅软次。实 \(t\) 无互补增幅。故两个符号全部连续取 \(T=1,\theta=0\)，不依赖方免尖点假设。

在真指数盒中，令 \(d=x+z,\ t=\log_A T,\ d_f=\log_A D_f\)。式 (7) 的指数为
\[
 .00610+q+d/2-1+t-d_f/2+
 \min\{\theta(1+d_f),\ \tfrac12(.5-t)_++\tfrac12(d_f/2-t)_+\}.          \tag{8}
\]
对下表各列在原盒取上包（例如分支分别作上界再取较小即可；对 \(T=s=\pi-\iota\)，第二分支在整个盒内 \(t<.5\) 且 \(d_f/2<t\)）。标签相同但真实数值仍遍原整窗。
\[
\begin{array}{c|rrrrrr}
 T&1&p&s&X&Z&pX\\ \hline
 {\rm hol}&-.432602&-.259752&-.099060&-.183440&-.019256&-.010590\\
 {\rm Maa\ss}&-.2749191&-.1020691&-.015831&-.0439251&--&--
\end{array}
\]
因而在原未平方大素首量的真实新混尖表示中，全部连续、六种整 hol 位置与四种整 Maaß 位置（包含其真实互补）已付，二者权重及真整数倍数均未剪，且两种符号只在其实际存在时陈述。低乘积几何在同一场可以另由 (5) 整付，若抽除上述谱则须在同窗也依 (7) 重付。这里保真 \(p,s,X,Z\)，不是首方差中的旧“十五 proper”。一般双高 \(\alpha,\beta\)、含剩余大素的整离散和、特别全四大素的普通原有号项，仍未证。

---

## PQR 固定同一 A 的原商平移能量：只有多对数个例外；全三素本原余量的真实运动分子

沿 translatedarcs (TA，06:18:59.140352Z) 与 quotienttwodifferences (TD) 的同一指定偶数 \(A\)、同一预给原权及所有硬端。\(L=\log(2A)\)，\(O_*=O_K(A L^{-K})\)（每个固定 \(K\)）；\(b\) 为三枚原右素，\(r=XY,XZ\) 或 \(XW\) 单独选其一，\(m\) 是另外两枚真左素之积。记 \(M=A-rm\)，\(r\sim R,\ m\sim N,\ b\sim B,\ e\in I_b\subset[E,2E]\)。沿用 TA 的撇号、\(\mu(e),(\!e,A)=1\)、预给 \(\beta_{pv}\) 可非积及固定原实权。\(j\) 是**共同整数平移**，不是逐 \(b\) 自选。给
\[
 I(j)=\sum_{b,r,m}'B_b\alpha(r,m){\bf1}_{b|M}
            \sum_{e\in I_b,(e,A)=1}\mu(e){\bf1}_{e|M-rbj}.
\]
对每个指定 \(A\)、每个 \(1\le H\le A^{.0400}\) 及固定 \(K>0\)，有一个固定 \(C\) 使
\[
 \#\{|j|\le H:|I(j)|>A L^{-K}\}\ll_K L^{2K+C}.                         \tag{1}
\]
不是改为对偶数 \(A\) 取平均。不只原 TD 的有号交叉平均小：即使看到这些实际相关后才在 \([-H,H]\) 选 \(h\) 个平移，其平均绝对值也至多 \(A L^C/\sqrt h+O_*\)。TD 双差的一端单独是真两素积仍计入。**零移可在 (1) 的例外内**；还不能由几乎所有平移小推出原未扭量小。下文还给 TA(5) 剩余的每个大 \(d\) 上实际运动分子的联合范，而不以 (1) 冒充零移点界。均不用 #417、#571–573。

### 1. 先保三素命中与原物理行，再对同一真商的两张频率表取范

由 \(b|M\) 写 \(t=M/b,\ |t|\le T\asymp_{\log} A/B\)。沿 TD 用 \(\lambda_{b,r}(t)\) 保真 \(m\)、序窗与所有原硬窗；定 \(r,t\) 必有 \((t,r)=1,\ bt=A(r)\)，故有贡献的 \(b\) 至多 \(O(B/r)\) 个（含原有序标签的有界重）。\(\sum|\lambda B_b|^2\ll A L^C,\ BT\ll A L^C\)，\(\sum_{r\sim R}1/r\ll1\)。所有活 \(d|e\) 与 \(b,r,m,A\) 互素且方免。展开 \(e\) 的整除指示为 \(e^{-1}\sum_{d|e}c_d(t-rj)\)，定义实际分子 \(k=u r\bmod d\)（\(u\) 是 \(t\) 钟的本原分子）。\(D<d\le2D\) 为一个分档，可同时切固定端点。试验表 \(z_{e,d,k}\) 在同一 \(e,d,k\) 上供所有 \(b,r,m\) 共用，否则 (2) 不适用。物理泛函为
\[
 V_D(z)=\sum_{b,r,t}B_b\lambda_{b,r}(t)
       \sum_{\substack{e\in I_b\\(e,A)=1}}\frac{\mu(e)}{e}
       \sum_{\substack{d|e\\d\sim D}}\ \sum_{k(d)}^* z_{e,d,k}\ e_d(k\bar r t).
\]
它满足
\[
 |V_D(z)|\ll A L^C
 \left(\sum_{d\sim D}{1\over d}\sum_{\substack{E\le e\le2E\\d|e}}{1\over e}
                          \sum_{k(d)}^* |z_{e,d,k}|^2\right)^{1/2}.          \tag{2}
\]
具体，在任意一层互不交 \(e\)-节点 \(I_i\) 上，令 \(C_i(d,k)=\sum_{e\in I_i,\ d|e,(e,A)=1}\mu(e)z_{e,d,k}/e\)；由 \(\sum_{e\sim E,\ d|e}1/e\ll1/d\)，\(\sum_i|C_i(d,k)|^2\ll d^{-1}\sum_{e\sim E,\ d|e}|z_{e,d,k}|^2/e\)。对每个真实 \(r\)，在整数 \(|t|\le T\) 作普通加性大筛，\(k\bar r/d\) 是各 \(d\) 真单位频的一次置换，跨 \(d\) 的间距 \(\ge(2D)^{-2}\)。各节点以 \(T+D^2\log(2D)\ll T\) 乘上述能量；按二进树同时容许每个 \(b\) 的原 \(I_b\) 后选，只费固定对数。回原范在每个 \(r,t\) 用 \(B/r\) 人口，最后与同一 \(\lambda B_b\) Cauchy 一次，即 (2)。未对每个 \(b\) 另做一份固定 \(t\) 大筛。

特别取 \(z_{e,d,k}=z_{d,k}\)。按原物理和定义 \(v_{d,k}\) 使 \(V_D(z)=\sum v_{d,k} z_{d,k}\)；复对偶给
\[
 \sum_{d\sim D,k(d)^*}|v_{d,k}|^2\ll {A^2 L^C\over D^2},\quad
 \sum_{|j|\le H}\left|\sum_{d\sim D,k(d)^*}v_{d,k}e_d(-kj)\right|^2
       \ll { (H+D^2\log(2D)) A^2 L^C\over D^2}.                           \tag{3}
\]
第二次在 \(j\) 用的是另一套真正既约频率 \(k/d\)，与第一次的 \(k\bar r/d\) 不混。同一 \(v_{d,k}\) 才可用 (3)，不许依 \(j\) 换原 \(\beta\)、重选原 \(I_b\) 或移动四素实窗。此处系数可在事后对偶测试，绝非先把每个真实有号 \(v_{d,k}\) 换绝对再还原。

### 2. 回全部实际平移（含一端为空）；例外只计整数 j，不计 A

仍用 \(Z_*=\exp((\log L)^4)\)。TA(6) 的低 \(d\le E/Z_*\) 系数是 \(O_K(d^{-1}L^{-K})\)，保共同 \(I_b\) 就可用在物理 \(I(j)\) 的每个固定 \(j\) 上。不要用这个任意负对数去乘平移总数：逐 \(j\) 的低部 \(O_*\) 来自
\(\sum_{d\le 2E}|c_d(t-rj)|/d\ll L\tau(|t-rj|)\)。\(t-rj\ne0\)，且在固定 \(r,b\) 上
\(z=t-rj\equiv A\bar b\bmod r,\ 0<|z|\ll A/b\)；因 \(\lambda_{b,r}\) 的有界多重，对这个单位类使用 TA(7) 的真除数均值，两号分别，得到总绝对质量 \(O(A L^C)\)。\(rH/T\le A^{-.011230+o(1)}\)，无需移动后仍占据一枚真素。此处只一次低部 \(O_*\)，没有其均方的幂界。

记 \(V_{\rm hi}(j)\) 为所有 \(d>E/Z_*\) 档的 (3) 左侧内和之和。每个这种 \(D\) 都有 \(D^2\gg A^{.123372-o(1)}>H\)，按各自 \(D\) 的间距而非统一套 \(E^2\)，故
\[
 I(j)=V_{\rm hi}(j)+O_*\quad\text{对每个 }|j|\le H,\qquad
 \sum_{|j|\le H}|V_{\rm hi}(j)|^2\ll A^2 L^C .                           \tag{4}
\]
只有 \(O(L)\) 个档，在 (3) 后整合。先使第一个误差不到所问阈值的一半，再对第二式作 Chebyshev 即 (1)。任意后选的 \(h\) 个真移用 (4) 与 Cauchy，剩余的点态低部不用乘 \(H\)。这给同一指定 \(A\) 上实际相关必须孤立的必要条件，并非证明真的存在一根大尖峰。

### 3. 在 TA 的全三素本原余项上允许检验运动分子；稠密常向未估

在 TA(5) 的 \(d\sim D,\ d>E/Z_*\) 分量，测试 \(z_{e,d,k}\) 的正确坐标是
\(k=a r b\bmod d\)，\(a\) 是 \(M\) 钟的本原分子（不是每个 \(b,r\) 随便新选 \(a\)）。确切定义 \(V_D^{\rm prim}(z)\)：将 \(V_D\) 中的物理 \(b|M,\ t=M/b\) 替换为单位集上的 \(\phi(b)^{-1}\sum_{\chi(b)}^*\bar\chi(A)\chi(rm)\)，同时将 \(e_d(k\bar r t)\) 换为 \(e_d(k\bar b(A\bar r-m))\)。在真 \(b|M\) 这两相逐点相同。整行先限 \((r,b)=1\)，\((m,b)=1\) 本来真。在这**一份**共同上游，有
\[
 |V_D^{\rm prim}(z)-V_D(z)|
  \ll A^{1+o(1)}\big(D^{-1}+A^{-.104344+o(1)}\big)\ \|z\|_\infty .        \tag{5}
\]
对该比较本身，甚至允许 \(z\) 再随 \(b\) 改，但 (2) 的首项不由此扩大。固定任意 \(e,d,\eta=k\bar b\bmod d\) 后真实两臂是
\(e_d(\eta A\bar r)\) 与 \(e_d(-\eta m)\)，而 \(z_{e,d,b\eta}\) 和真实 \(I_b\) 仅在右权中，平移乘数 \(e_d(-b\eta j)\) 也只在这里。对 \(1<f<b\) 的本原乘性角色，在固定 \(b'=b/f\) 后用 TA(4) 给每个 \(e,d,\eta\) 至多 \(A^{1-.166050+o(1)}\|z\|_\infty\)（合 \(b'\) 只有对数费）。\(\sum_{e\sim E}e^{-1}\sum_{d|e}\phi(d)\ll E\) 而非 \(E^2\)，得到第二项。固定 \(f\) 时仍保原所有真素单位孔、对同 \(b\) 的两个真实外系数不拆。以下真正的乘性常项**也在同一相位测试下重付**，不从 TA 已付未裁行偷扣。

定 \(b\)，其主角色外因 \(B_b/\phi(b)\) 具对数一范。在共同实 Fourier 模式上，左右分别为长 \(R,N\) 的两张有界对数次表；因四个真左素都大于 \(2E\)，对活 \(d|e\) 两表支持在单位。对任一这样的长 \(X_0\) 表 \(\lambda_x\)（两素名有界重）有
\[
 \sum_{\substack{e\sim E\\(e,A)=1}}\frac{\mu^2(e)}e
       \sum_{\substack{d|e\\d\sim D}}\sum_{\eta(d)}^*
       \left|\sum_x\lambda_x e_d(\eta x)\right|^2
    \ll L^C (D^2+X_0)\|\lambda\|_2^2/D .                                  \tag{6}
\]
将 \(x\) 换为 \(A\bar x\bmod d\) 同界。证明：对方免 \(d\)，在单位 \(\eta\) 上乘性 Parseval，导子为 \(f|d\) 的角色给 \(f/\phi(d)\) 乘原模 \(f\) 的 \(|\sum_x\lambda_x\chi_f(x)|^2\)；诱导 Gauss 在各缺素为 \(-1\) 的单位相，在 \(f\) 为模长 \(\sqrt f\)（含 \(f=1\)），且 \(x\) 在所有这些 \(d\) 均为单位，不必补依 \(d\) 变的孔。逆数时只换共轭/单位相。\(e\)-和按固定 \(d\) 费 \(O(1/d)\)，所以每个 \(f\) 的总归一 \(\sum_{d\sim D,f|d} f/[d\phi(d)]\ll L^C/D\)，包括靠近 \(D\) 的单命中。最后用普通本原角色大筛，得 (6)。在本处 \(D^2\ll R,N\)，于是两平方的 Cauchy 给 \(A L^C/D\)；\((r,b)=1\) 与真实命名可留固定 \(b\) 的源中。原多重实窗以 TA 的半整数 Fourier 包分离，只在这有幂余的估计中支付对数费或 \(A^{o(1)}\)，不假任意逐 \(r,m\) 的不可分联合权。由此 (5)。

因此每个 \((e,d)\) 对全真分子所选至多 \(\delta\phi(d)\) 个（集合与大小方向可各异，共同 \(A\) 与预给源可用于选择；不要逐 \(b,r\) 另选），任意 \(|z|\le1\) 的该目录有
\[
 \left|\sum_{D,\ d>E/Z_*}V_D^{\rm prim}(z)\right|
 \ll A L^C\sqrt\delta + A^{1-.061686+o(1)}.                                \tag{7}
\]
确由 (2) 加 \(\sum_{e\sim E,\ d|e}1/e\ll1/d\)，各 \(D\) 合，真实两个筛的交由 (5) 而非假逐子集单调。\(z_{e,d,k}=e_d(-kj)\) 则 (5) 对每个 \(j\) 有相同幂余；\(H\le A^{.0400}\) 时该余量的平方可在 (4) 中一起收费。原两个商端的单位负参照仍按 TD(5)、truequotient(7) 原样分别归还。未给 \(z=1,j=0\) 的未扭硬源任何净幂省。(1)、(7) 均非用不同 \(A\)、不同 \(r\) 的真素池作独立观测。

---

## I‑56：可复合的内右列与粗左列同一次方差；完整模数上六类两边物理剔除

固定原 #531(1) 整格与偶数 \(A\)。沿 (1876′)–(1882′) 的最终版 06:29:36.360973Z，左为真实四/五粗槽或它们在原指定槽、原 \(\log(n/a_{\rm left})\) 下的有号组合 \(F\)，右为 \(M_B(D)M_B(V),\ B=\lfloor A^{.00040}\rfloor\)，\(J=DVe,\ e=jP\) 完全不改。\((n,A)=(J,A)=1\)、整数硬窗与真实单位参照均照旧。这里估计的是**完整未分导子的** \(D_J(n)=1_{J|A-n}-1_{(n,J)=1}/\phi(J)\)，不限 \(r<J\)，不宣称从所付合项再逐个拿走本原 \(r=J\)。记 \(L=\log(2A),z_0=\exp(L/\log^2(2L)),O_*=O_K(AL^{-K})\)。用 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 和项目书面 [#573(1), \(m=2\)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)，未形式化。

### 1. 内右列 \(t\asymp R\) 可以在 \(l\) 上有共同素，左短积也不要求标记是素数

取原一次量的独立实盒，\(U=d_0s\asymp N,\ s\asymp S,\ m\asymp M,\ NM\asymp_{\log} A,\ lt\asymp P_0R\)。\(\alpha_U\) 来自两张物理列 \(d_0,s\) 的分离卷积，\((U,A)=1\)，所有实际左因子 \(>z_0\)（即 \(P^-(U)>z_0\)）；系数、每个整数的标签重以及 \(\lambda_{m,l},\beta_t\) 各有固定除数幂/对数幂包。小导子须有实际的 S–W 列：对 \(1<k\le L^C\) 的本原角色，及诱导所需的额外 \((U,b)=1\)，真 \(U\) 表和为 \(O_{C,K}(NL^{-K})\)，\(b\le A^{O(1)}\)。下面每个应用会指出哪一槽给它，不假任意调制后仍真。记
\[
 C=NR,\quad F_0=N/P_0,\quad H=L^{C_1}P_0 R^2/M,\quad
 q=\log_A(P_0R),\quad w=\log_A(NR),\quad \sigma=\log_A S.                \tag{1883′}
\]
在 \(F_0>A^\varepsilon,\ F_0<S A^{-\varepsilon},\ 1\le H<S A^{-\varepsilon},\ w<2/3-\varepsilon\) 下，若
\[
 6w-2q-2-\sigma<-\varepsilon,\qquad
 5w-q-3+2\sigma<-\varepsilon,                                           \tag{1884′}
\]
则原 \(\sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t D_{lt}(mU)=O_*\)；\((lt,A)=1\) 原门在。此处 \(l\) 与 \(t\) 的权必须可分到上述形式，非给每对任意联合子选。\(R=1\) 包含 (1879′) 的四矩。全右模指数 \(q\) 改为 \(w\) 仅在 \(w=\nu+\log_A R\) 这一个**真有效长度**上出现，不能把内右的 \(\log_A R\) 也添作左标记 \(\sigma\)。

照 #417 §2 对 \(m,l\) 先作 Cauchy，放大的真 \(b_0m=A(l)\) 单位提升，\(\delta=(t_1,t_2),\ j_0=l\delta,\ \mathcal L=l[t_1,t_2]\)。先在实际或完整真乘积按 \(\delta\le L^{C_2}\) 限，三次中心换完整周期的误差照 #417 §3（只用左真单位及除数幂包，混合谱相对 \(\ll A^{1.5w-1+o(1)}\)，双中心 \(\ll A^{o(1)}/M\)）。#417(3) 的真、两混、双中心四份各按本身的 \(\mathcal L,\phi(j_0)\) 权。小 \(\delta\) 的完整单位方差同 (1877′) 前的大筛与本段 S–W，\(P_0L^{C_2}\ll N A^{-\varepsilon/2}\)。\(t_i\) 自己的单位孔也真还：由 \(\sum_{p|t_i,p>z_0}\sum_{U\asymp N,\ p|U}|\alpha_U|^2\ll NL^{O(1)}/z_0\)（写 \(U=pv\) 后用整数除数矩），每个 \(j_0\) 类人口 \(\ll1+N/j_0\)，故删孔差向量的二范平方不超过两者之积。先用内积 Cauchy 可折半该超对数省，仍足。模范数含 \(1/\mathcal L\) 的原权，未另算一遍 \(R\) 人口。

大 \(\delta\)、相同 \(U\) 或两左共享 \(\ell>z_0\) 不需在谱上施假稀度。真正项固定 \(m,U_1\) 后 \(l,\delta\mid A-mU_1\ne0\)；\(U_2=U_1(l\delta)\)，在共享处还有 \(\ell\mid U_2,(\ell,l\delta)=1\)。完成 \(t_i\) 的选数时把 \(\tau(|A-mU_i|)^{O(1)}|\alpha_{U_i}|\) **一并**作 \(2|a_1 a_2|\le |a_1|^2+|a_2|^2\)，再交换副本，按整数数其他 \(U_2\) 为 \(O(1+F_0/\delta)\) 或 \(O(1+F_0/(\delta\ell))\)。完整真周期固定 \(l,\delta,U_1\) 用同人口及 \(\sum_{(t_1,t_2)=\delta}1/\mathcal L\ll1/(l\delta)\)，可先截 \(\beta\) 至对数幂，原尾由移位整除数高矩付。故这些对应误相对 \(MN^2/P_0\) 为 \(O(L^{O(1)}(F_0^{-1}+L^{-C_2}+z_0^{-1}))\)（\(C_2\) 在其前的固定对数税以后选）；大 \(\delta\) 的三个完整参考如 #417 §3 另计。不用 \(A^{o(1)}/z_0\)，也不在删两左共享时一并删负参考。

对余非零差，\(t_i=\delta r_i,\ c_0=U_1,\ c_0-d_0s=l\delta g,\ c=c_0r_2,\ d=d_0 r_1,\ (c,ds)=1,\ g\ne0\)，所以 \((d_0,\delta g)=1\)。真实解 \({\rm e}(a m_0/\mathcal L)={\rm e}(Aa/(c_0\mathcal L)){\rm e}_c(Aga\,\overline{d s})\)，原 \(s\equiv c_0\bar d_0(\delta|g|)\)。可能 \((g,c)>1\)！定原 \(\delta,g\) 后按 \(k=(g,c)\mid g\) 分层，取 \(c'=c/k,\ x=A(g/k)\bar d(c')\) 真单位。额外的 \((s,k)=1\) 只进**同一个 \(g,k\)** 的系数，连 \((s,c')=1\) 才等价于真单位；\(k\) 与 \(c'\) 可交。此时 \(c\asymp C/\delta,\ d\asymp C/(\delta S)\)，由于 \(k\le|g|\ll F_0/\delta\ll S A^{-\varepsilon/2}\)，给 \(c',x\) 后 \(d\bmod c'\) 的实际短代表至多一枚。\(c,d\) 的真实分解仅有除数软重。上述 \(s\) 类、\(s\) 的前缀及 \(g\) 号可随分解；按 (1878′) 将 \(a/H\) 分离，随 \(s\) 单调的 \(l/P_0\) 的正规化变差只付对数幂（含 \(\delta\le L^{C_2}\)）。在全 \((c',x)^*\) 的正四范上，分给所有「真实余类 × 区间树节点」独立符号再取期望，保证连现场前缀也由**一份** #573 四矩 \(\lesssim(C^2+S^3H)(SH)^2\) 控制；不按类数重付。

逐 \(\delta,g,k\) 的样本至多 \(C^2/S\)；Hölder、每个 \(g\) 仅软多 \(k|g\)、至多 \(O(F_0)\) 个 \(g\)，原 \(m\)-Poisson 前系数 \(M/\mathcal L\ll L^{C_2}M/(P_0 R^2)\)，故原方差非零部分
\[
 \left({|\mathcal R|\over MN^2/P_0}\right)^4
       \lesssim F_0^4 {H^2\over S}
                 \left(1+{S^3H\over (NR)^2}\right).                      \tag{1885′}
\]
两式指数正是 (1884′)，先四次根再回原 Cauchy。这份对复合右列、复合标记、非单位 \(g\) 的同父论证与 #573(2) 在右内素的原生样本不同。

### 2. 六个真实物理判据，可在同一原 \(DVe\) 首量依次扣除

对整数 \(b\ge1\) 定义完全乘性的截小素部 \(b[\theta]=\prod_{p^\alpha\parallel b,\,p\le A^\theta}p^\alpha\)。在**原数值** \(X,Y,Z,T,D,V\) 上按下列顺序，如果有一行满足就列入所付集合（不看 \(e\)、角色、差、正负端或被选的两个 \(\mu\) 除数）：
\[
\begin{array}{c|c}
 1&T[.02715]\ge A^{.0128}\\
 2&(XZDV)[.0105]\ge A^{.00361}\\
 3&(XTDV)[.0060]\ge A^{.01361}\\
 4&X[.0223]\ge A^{.0028}\\
 5&Z[.01265]\ge A^{.0028}\\
 6&(YZDV)[.0075]\ge A^{.11361}.
\end{array}                                                              \tag{1886′}
\]
特别第二、三行允许每个单独的因子都没到门槛，而两边素因子的乘积才到。第一行中的真 \(T=T_1T_2\) 可同时用两原标签，不靠有一枚整 \(T\) 素数。

在证明内部写 \(D=c_D d',\ V=c_V v',\ c_D,c_V\le B\)，带 \(\mu(c_D)\mu(c_V)\)；不把这两枚小数各付一次固定人数，均归并入真实外模 \(l\)（不需要 \((c_D,c_V)=1\)）。第二、三、六行中的选因子实际来自 \(d',v'\) 而非不可分的 \(M_B\)；两截除数的总长至多 .00080，故移除它们后这些行的实际可用部至少各有 .00280、.01280、.11280。以下称 \(b=\log_A G\)，所取真实乘积 \(G=G_L G_R\) 来自所指左、右原槽，\(\gamma=\log_A G_L\)，\(0\le\gamma\le b\)。内右列总是 \(t=G_R\)；只选左则 \(R=1\)。别把 \(t\) 误为原左 \(T\)。各行真实选法与 \((U,s)\) 如下：
\[
\begin{array}{c|c|c|c}
 & b&U&s\\ \hline
 1a&[.01280,.02230]&YZG&ZG\\
 1b&(.02230,.02715]&Z(T/G)&Z\\
 2&[.00280,.01050]&YT G_L&T G_L\\
 3&[.01280,.01880]&YZ G_L&Z G_L\\
 4a&[.00280,.01275]&YT G&T G\\
 4b&(.01275,.02230]&YZ G&Z G\\
 5&[.00280,.01265]&YT G&T G\\
 6&[.11280,.12030]&XT G_L&T .
\end{array}                                                              \tag{1887′}
\]
\(G\) 在第一行是 \(T\) 除数，第四/五行是 \(X/Z\) 除数。第六行仅取 \(Y,Z,d',v'\) 的因子，故完整的 \(X,T\) 都在 \(U\) 内。第二、三行分别只从 \(X,Z,d',v'\) 及 \(X,T,d',v'\) 取。\(l=(DVe)/G_R\) 始终保整个 \(e=jP\)，可乘任何同一 \(u(e), |u(e)|\le1\)。

给出不依赖现场有号项的唯一选取。对第 1,2,4,5 行，先看在该行指定供给槽中有无素因子在 \(A^{b_{\min}}\) 与该行小素上限之间；依固定槽序，在首个有者的槽里取最小此素，取一次。否则将各槽的小素部依固定槽序连接，每个槽内部按素数递增（重幂逐次），取乘积首次达到 \(A^{b_{\min}}\) 的前缀；其指数至多 \(2b_{\min}\)，在表中上限内（第 1 行 .0256<.02715）。第 3、6 行小素上限低于目标，仅用首次达到，故最多分别 .0188 与 .1203。若有原 \(T_1,T_2\) 就使用两个原槽的固定顺序，不新造无标的 \(T\) 因数分解。拆开的唯一边界槽，截前部分的最大素 \(\le\) 余部最小素，连「删去最后一个素尚不到阈值」两门已足确定前缀，允许两边恰有同一小素的不同幂。此前其他槽的贡献必须是这些槽的整个相应小素部。每个原记录每个有标 \(c_D,c_V\) 只走一次；所有带号权和原位置不变。

整次首量只作有限个槽间的算术比较。此前各行不满足的条件，因 \(b[\theta]\) 完全乘性，在每个已拆槽上分别计算并保留，然后按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的取整对数有限 Fourier 分离；阈值先取整数，多个相等的素幂不丢。原穿多变量的硬窗先在原真点取 \(1+L^{-C_K}\) 垫片：乘积、给定槽次和 \(n<A-h_0\) 的窄实肩在总整数上用同一 \(\tau(n),\tau(A-n)\) 两移位高矩和中心调和矩支付，如 (1876′)；原独立的槽区间仍为锐窗，加权真对数可分部。若短/长槽被拆，其自己的整范围可用 #306 对其真实两个因子分离。将这些因子分成 \(d_0,s,m,l,t\) 后，各列的整数标签只有固定除数幂，不把小 \(c_i\)、\(G_L,G_R\) 作为逐个付费的外参数。由同一次输出累加全部投影模式，只损固定对数幂。此处亦可在本行原盒上分 \(G\) 的少数阈值与 dyad，兼有前后同素时 (1883′) 明准 \(l,t\) 交。

S–W 细节：1a、2、3、4、5 均留整 \(Y\) 不带上述选取/失败条件；1b 为首行，留整 \(Z\)；额外对数只在真正同一物理区间分部。于是 (1877′) 前的粗单槽 S–W 逐个成立。第 6 行按顺序已知第 4 行失败，写
\(X=X_0 X_1,\ X_0=X[.0223]<A^{.0028},\ P^-(X_1)>A^{.0223}\)。
此前所有关于 \(X\) 的门只看 \(X_0\) 的各截部，不看 \(X_1\)。完整 \(X\) 在本行是 \(d_0\) 或 \(s\) 内的实际标签（可取 \(d_0=XG_L\)），其原物理 \(X\) 区间在固定该列其余因子后只是 \(X_1\) 的一段，**不对该区间在 \(X_1\) 上加高调制**。\(X_1>A^{.1470}\)，且其素因子数（含重）至多 6。这里有直接小导子 S–W：按素因子总数 \(j_1\in[1,6]\) 分，以 \(1/j_1\sum_{p^a|X_1,\ a\ge1}1=1\) 标一素幂；\(a\ge2\) 的大素平方总人口比整 \(X_1\) 长度有固定幂省（按 \(p^2|X_1,\ p>A^{.0223}\)），\(a=1\) 固定余积后只余一段 \(p>A^{.0223}\) 的真素 S–W。\(j_1=1+\Omega(X_1/p)\)，额外 \((p,A b)=1\) 排去 \(O(L)\) 枚，原区间上端点误逐余积远小于该份长度（或先在 \(p\) 的倍段上用 \(p\) 的自然长度）。故保原 \(m,l\) 对偶以前所需的任意负对数；\(\log(X_1)\asymp L\)。短 \(X_0\) 从不借 \(\tau(A)\) 的假对数界，合其倒数只付对数幂。

### 3. 联合尺寸与余下真实来源

按 (1887′) 行序代入 \(w=\log_A U+\log_A R\)，混合行是原基对长度加 \(b\)，不是加 \(\gamma\) 后再重复加 \(b\)。未标边恒 \(M\asymp_{\log} A/N\)，即使第 6 行 \(G_R\) 可远大于 \(G_L\)。用 #531 各闭端 \(x,y,z,t\) 独立取中心 \(\pm.00005,\ q=.5624,.5625\)，并在混行取 \(\gamma=0,b\)，算得
\[
\begin{array}{c|rrr}
&\inf (w-q)&\sup(6w-2q-2-\sigma)&\sup(5w-q-3+2\sigma)\\\hline
1a&.000200&-.002750&-.075700\\
1b&.000250&-.008050&-.143300\\
2&.000200&-.001250&-.088300\\
3&.000200&-.001450&-.100200\\
4a&.000200&-.000500&-.072550\\
4b&.000150&-.002750&-.075700\\
5&.000200&-.001000&-.073250\\
6&.000200&-.002450&-.110300
\end{array}                                                               \tag{1888′}
\]
全表 \(w\le .57285,\ w+q-1-\sigma\le-.15865,\ w-q<.011\ll\sigma\)。取定略小余量以容原整数端点。共享 \(>z_0\)、大 \(\delta\) 与小导子的误为任意负对数，故不把纯幂余硬说成包括它们。

令 \(\mathcal C\) 表示 (1886′) 全部失败，仍为未经分波的真实六数条件。原全真素首量乃至其 (1882′) 同源无切高总量满足
\[
 \sum_{e=jP}\left|\mathcal T_{\rm prime}(e)
   -\mathcal T^{\mathcal C}_{F,M_B(D)M_B(V)}(e)\right|=O_* .
                                                                            \tag{1889′}
\]
这是先用 (1876′) 作整比较，再以 (1883′) 对自由父中各被删**有号首量**估计；\(c_D,c_V\) 的和可在 \(\mathcal C\) 下精确重新合回两份 \(M_B\)，故不是两枚隐去短除数各自不同的事后选择。左边若换成 \(H_{\rm all\,prime}(e)\)，由同一真素父的 (1871′)–(1875′) 仍成立；右边仍是带真实 \(\mathcal C\) 的**完整** \(D_J\)，不声称对右边再作任意导子截断仍可保持差小。在此余上 \(X[.0223]<A^{.0028}\)、\(T[.02715]<A^{.0128}\)，所以除各自这两真实短部份后，分别至多有 6、11 个较大素因子。\(X,Z\) 与 \(D,V\) 的联合小部也受第二行实限，绝非四个互不相关的小门。原四左两右全为真素的最难 56 型仍可全部落在 \(\mathcal C\) 中；没有证明余项、全本原普通相关或冻结命题。

---

## 31.16 原大素一次量：同一双频母的十一枚部分 Fricke 几何，以及三种本地符号的同时选取

固定充分大偶数 \(A\)。记 \(L=\log(2A)\)，\(O_*=O_K(AL^{-K})\) 对每个固定 \(K\)。起点严格是 originallargeprimecusp（简记 CH，06:26:09.132174Z）(1),(4)–(6)：原未平方 \(e=j\rho,\ j<A^{.0035},\rho>A^{.034}\) 大素分支。CH 已将其换成 \(a=jc\le A^{.0030},\ e=ar\) 的平滑整模列、四枚真素 \(p,s,X,Z\)、两个粗左整数 \(Y,W\)。\(B=ps,\ C=XZ,\ \mathcal B=BC,\ p<s\)；\(n=C Y W,\ (A,\mathcal B a)=1\)。\(x=.166098\pm.000010,\ y=.275288\pm.000010,\ z=.275554\pm.000010,\ w=1-x-y-z,\ \pi=.499582\pm.000010,\eta=.061696\pm.000010,\ \iota=\log_A p\in[.166050,.172850]\)。大写素字母兼指该素本身；幂指数/尺度用下标或小写。保原两对真素的权、原 CH §1 的 \(r\) 平滑和原标、原 \(n,A-n\) 窗。初始 \(p=X\) 不在 CH(5) 的单位行；四枚素是彼此不同的标签。下文是**对整个双非零频的同一有号谱和**作变换，不是对任意剪过的 \(\alpha,\beta\) 子窗逐项估计。

### 1. 精确换尖，而不换 Bessel 试验

取 CH 的真实容斥 \(\delta=\delta_1\delta_2=A^{o(1)}\)、\(\mu(h),\ h|A,\ h\le A^{.00010}\)，\((ah,\delta)=1\)。级 \(\mathcal L=ah\delta\,\mathcal B\)，\(D=\delta C,\ Q_0=Bah\)。令 \(\mathcal T_V\) 表示对命名的 \(V|\mathcal B\)（按四素的角色选子积）在 CH(6) 的**同一全部非零 \((A\beta,\alpha)\)、同一原模 \(Q_0R\sqrt D\) 所定的实试验**中，把谱端部分 Fricke \(W_{\delta C}\) 换成 \(W_{\delta V}\)。其余前因、两个 Fourier 帽、各符号、同号的 hol、两号的 Maaß 与连续全部照旧；每一级只作算子替换。真正原一次量为 \(\mathcal T_C+O_*\)。在平凡中心角色的该级，\(W_\delta\) 与 \(W_p,W_s,W_X,W_Z\) 是共同对角化的酉对合；大素一次分歧，不要求小级方免。离散谱在每个特征空间取共同本征基，连续在每个谱参数的有限尖点空间以酉散射归一作同一组正交投影；记其 \(\ell\) 位本征值为 \(w_\ell=\pm1\)。不把旧复制上的 \(W_\ell\) 当作本原形的标量。结论是对任三列预定号 \(\epsilon_X(X),\epsilon_Z(Z),\epsilon_s(s)\in\{-1,1\}\)，
\[
  \boxed{\quad \mathcal T_C =
   8\,\mathcal T_C[\,w_X=\epsilon_X(X),\ w_Z=\epsilon_Z(Z),\
                       w_p w_s=\epsilon_s(s)\,]+O_* .\quad}             \tag{1}
\]
方括号在原同级谱端，是三个**共同**正交投影；原 \(\mathcal T_C\) 本身非正。可均取常数，亦可随给定 \(A\) 选上述单列符号。不许在 \(\epsilon_s\) 中另标记任意 \(p\)，不许标记两频、交换后的模数或一个谱形式。特别 (1) 不断言投影的那一片小。

精确的变换如下，\(\Delta=\sqrt{C/V}\)，
\[
  D'=\delta V,\quad Q'_0=ah\,\mathcal B/V,\quad
  m'=Q'_0 v=m\Delta,\quad v=R/\Delta,\quad
  T'_i=\Delta T_i,\quad r'=h v.                                        \tag{2}
\]
在谱端看，实参数 \(4\pi\sqrt{|A\alpha\beta|}/(m'\sqrt {D'})\) 完全相等；在几何端看，\(v\) 遍新的**正整数**，且 \((v,D')=1\)，原光滑 \(r\) 帽只在实点 \(\Delta r'\) 取值。没有要求原、新两条整数格之间有双射。[Kıral–Young Prop. 2.6，(2.13)–(2.14)](https://arxiv.org/pdf/1710.00914#page=5) 在 Fricke 定标给核 \(S(A\beta\overline{D'},\alpha;m')\)，允许 \(v\) 与 \(Q'_0\) 有公因子。新标准 \(1/(m'\sqrt{D'})\) 乘原 \(T_1T_2\sqrt{D}/m\) 恰是 \(T'_1T'_2/m'^2\)；两帽也是 \(\widehat F_i(k_iT'_i/m')\)。若 \(D'=1\) 同尖，原 \(0<|\alpha|,|\beta|<A^{.4}\) 的有效格没有 \(\alpha=A\beta\)；可先共截该格。恢复余尾只在各自几何上以原帽 \(\mathcal Q/T_i<A^{.30+o(1)}\) 的任意幂下降，所有层和标签至多多项式；谱上对同一有限截写线性恒等即足够。若用通常无独立对角的 inverse Kuznetsov，结论相同。

\(\mathsf Y,\mathsf W\) 表示原两左槽实际尺度。写 \(u=(x+z-\log_A V)/2,\ \mathcal Q'_V\asymp A^{q'},\ q'=\pi+\eta+u\)。若 \(\eta-u<0\) 有固定余量，则 \(r'\asymp A^{\eta-u}/a<1\)；**整几何为空**，不是密度小。对 \(V=1,p,X,Z\) 其各自上界为 \(-.159110,-.072685,-.076066,-.021338\)。每项原 Bessel 全谱合在一处才用空几何。

### 2. 对每个非空整几何重新补它自己的 DC

对于下面的七个非空 \(V\)，\(\Delta\mathsf Y,\Delta\mathsf W\gg A^{.02548-o(1)}\)。仿 CH(4),(5) 逐新行逆回整两频。正项要求 \(y_1'\) 在 \(m'\) 是单位，\(y_2'\equiv A\overline{D'y_1'}\pmod {m'}\)，再减单位中心。人工 \(A\) 非单位行的 \(\alpha=0,\beta\ne0\) 是 \(c_{m'}(A\beta)-c_{m'}(\beta)\)；\(\beta=0\) 真差为零。对双非零另补 \(c_{m'}(\alpha)c_{m'}(\beta)/\phi(m')\)。不把原 \(m\) 的轴界移来：对非零整数频，\(\sum_{1\le |k|\le H}|c_b(k)|\ll H\tau(b)\)，含 \(A\) 时加 \((A,b)\)。连两帽的软尾，新每行这两份费用至多
\[
     A^{o(1)}\,\frac{T'_1T'_2}{m'}
       \left(\frac{(A,m')}{T'_2}+\frac{1}{T'_1T'_2}\right).             \tag{3}
\]
因 \((A,(\mathcal B/V)a)=1\)，\((A,m')\le h(A,v)\)，\(\sum_{v\sim V_1}(A,v)/v\ll\tau(A)\) 对每个非空真倍档成立。\(T'_1T'_2\asymp_{\log} A/(\delta V)\)，\(m'=(\mathcal B/V)ahv\)。四枚大素的倒数和、\(a\) 的加权倒数和、\(h|A\) 与所有 \(\delta_i\) 的软库存，故 (3) 总共 \(O(A^{1-.0254+o(1)})\)。

在这张完整物理差上才把 \(h|A\) 延回全部。各 \(h>A^{.00010}\) 的真命中同时有 \(h|n'\)，\(m'|A-n'\)，其中
\[
              Y'=\delta_1 y'_1,\quad W'=\delta_2 y'_2,\quad
              n'=VY'W' .                                                \tag{4}
\]
\(A-n'\ne0\)（每个非空 \(V\) 有真素因子不除 \(A\)，且原实窗也保留）。给 \(n'\) 后所有真素、\(a,j,c,h,v,\delta_i\) 从 \(n'(A-n')\) 的除数软多次恢复。正量费用 \(\ll A^{1-.00010+o(1)}\)；中心按 \(1/(V(\mathcal B/V)ahv)\) 的真调和和同价，空 \(v\) 档无 \(+1\)。额外要求 \((Q'_0,D')=1\) 与 \((v,D')=1\) 合为 \((m',\delta V)=1\)，只看 \(r'=hv\)，不看 \(h\) 如何选，故 \(\sum_{h|(r',A)}\mu(h)\) 恰复 \((r',A)=1\)。原 \((a,\delta)=1\) 也已含在同门内；(4) 后若 \((\delta V,m')>1\)，新的真正单位中心及命中同为零，可还原各 \(\delta_1,\delta_2\) 的完整系数。其余原大素都与 \(\delta,ah\) 自动互素（量级不同；\(\delta\) 的所有素因子 \(\le z_0\)）。得到两真 \(z_0=\exp(L/\log^2(2L))\)-粗整数 \(Y',W'\) 与
\[
           D_{(\mathcal B/V)ar'}(VY'W'),\qquad
  (A,\mathcal B a r')=1,\quad (a=jc\le A^{.0030}),                     \tag{5}
\]
带原 \(-\mu(j)\mu(c)\)、原所有实帽在 \((Y'/\Delta,W'/\Delta,\Delta r')\) 的值。特别 \(C(Y'/\Delta)(W'/\Delta)=n'\)。可让新 \(Y',W'\) 保 CH 在容斥前所用的无 \(A\) 孔版本。容斥尾在新真项按 \(\omega_{\le z_0}(n')\ge k\) 与真实 \(\tau(n')^C\tau(A-n')^C\) 的高矩；\(\sum_{b\le A,\omega_{\le z_0}(b)\ge k}1\le A(\sum_{p\le z_0}1/p)^k/k!\)。\(k=C_K\log(2L)\) 取大给任意负对数，中心以模数真调和矩同付；不能对每个固定 \(\delta_i\) 后用软幂误差代替负对数。

真实区间不会在切换后变成新的任意标签表。先用 CH §1 的原正肩（包括 \(e,ps,pse,cr\) 以及 \(n,A-n\)），分原素/整数几何倍档并把有端点的紧帽写成原各归一化积的函数，再作 (2)。新槽相对各自倍档的实变元依旧是固定个数正变量的固定实幂积；原相对厚 \(L^{-C_K}\) 的各帽有各固定阶 \(L^{O_K(1)}\) 导数，移到新坐标后相同。保原的素槽/小整数自身硬端；跨列光滑实权在归一化对数坐标 Fourier 分离，只需对数幂的一范。要用 S–W 的槽可在 \(L^{C'}\) 截模式并以更多导数把尾做到任意负对数，新整物理绝对总量 \(\ll A L^{O(1)}\) 由真两移位及模数调和矩；低模式在该一槽用分部求和，真 S–W 只损对数幂。原的恰等标签与不等条件不靠连续磨掉：唯一量级可能碰的 \(p,X\)，需要时按两个素的独立颜色把相异指示写为 4 倍期望 \(1_{p\text{红}}1_{X\text{蓝}}\)（同一个全素着色）。以下用 \(p\) 自身做 S–W 的那段，两池已有严格幂间隔，毋须染色。

### 3. 六个方根以下的态，一个越过方根的态

\[
\begin{array}{c|rrrrrr|r}
 V&psX&sZ&psZ&pXZ&sXZ&psXZ&ps\\\hline
 \sup q'&.449284&.480981&.394556&.478273&.397927&.311502&.532338\\
 \inf\min(y+u,w+u)&.163254&.191551&.108526&.188853&.108507&.025482&.246298
\end{array}                                                             \tag{6}
\]
前六态在 (5) 以 \(N\) 为新 \(Y'\) 槽、\(M\) 为另一整列 \(VW'\)，模为 \(m'=(\mathcal B/V)ar'\)。两边 \(NM\asymp_{\log} A\)，\(N,M\) 各有固定正幂长度。给 \(m'\) 后所有右标签数 \(\ll\tau(m')^C\)；先在实际正/中心用真 \(\tau(A-n'),\tau(n')\) 及调和矩去各权 \(>L^{C_K}\) 的整栏，或对所需的合表示数同法处理；不在 S–W 粗槽上人为加非光滑孔。给 \(VW'\) 的表示数本来也由固定个数大素除数控制。模 \(bf\) 的非主角按本原导子 \(f>1\) 诱导，在两整列分别保与 \(b\) 的互素孔（\(b,f\) 可交）。给 \(b\) 与 \(f\sim F\)，乘法大筛和 Cauchy 后，相对 \(A\) 至多
\[
 \frac{L^{O(1)}}{\phi(b)}
   \left(F^{-1}+N^{-1/2}+M^{-1/2}+\frac F{\sqrt{MN}}\right).
                                                                         \tag{7}
\]
由 \(\phi(bf)\ge\phi(b)\phi(f)\) 和 \(\sum|\alpha_n|^2\ll N L^{O(1)}\)、\(\sum|\beta_m|^2\ll M L^{O(1)}\) 即得；\(F\le A^{.480981+o(1)}\)。大 \(F>L^{C'}\) 合 \(\sum 1/\phi(b)\) 后付净。小 \(f\) 用 \(Y'\) 的粗数 S–W，包括 \((Y',b)=1\)：有限容斥小素及 \(d|(b,Y')\) 后，非主角色完整一周期零，短除数总数/长度 \(A^{o(1)}\)、边界 \(\ll f A^{o(1)}\)；Bonferroni 尾先按同一真 \(Y'\) 的多小素因子人口付，不把边界当相对误给短区。固定 \(bf\)，每个原字符额外外孔仅使上述边界乘 \(\tau(b)\)，多项式大小的 \(b\) 仍给 \(A^{o(1)}\)。小导子对数多、按 \(\sum_b1/\phi(b)\) 还，得六态皆 \(O_*\)。这说明用的是实际粗槽，而不是任意序列都在小模等分布。

最后 \(V=ps\)，此时 \(q'=(\pi+x+z)/2+\eta,\ r_1=ar'\asymp A^{e'},\ e'=\eta-u,\ u=(x+z-\pi)/2\)。在 (5) 右模为 \(X Z r_1\)，左为 \(p s Y'W'\)；\(r_1<X,Z\)。在真 \(p\) 尺度 \(.1703\) 分两段，边界处用同样有余量的任一法。
* \(\iota\le .1703\)：取 \(N=pY', M=sW'\)，\(Q_1=Zr_1,Q_2=X,Q_3=1\)。[Lichtman Prop. 5.2、Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20) 的短列表含一枚真实 \(z_0\)-粗 \(Y'\)，本身支在该粗度，强于该文 \(A^{1/(\log\log A)^3}\)。其 S–W 在每个固定 \(p\) 且 \((p,dq)=1\) 的单位类上由刚证的 \(Y'\) S–W（\(p\) 的有界权可任意）；在 \(q\) 超对数幂时短列每整数的 \(p\) 表示数为绝对常数，直接数进程即可。分组 \(Zr_1\) 和其余列在实际有限标签中至多除数幂，只在不影响 S–W 的列对 \(\tau>L^{C_K}\) 按正源截断。记 \(n_1=\iota+y+u,\ \vartheta=7/32\)。命题四个严格条件的上包依次为
\[
 z+e'-n_1\le-.046118,\quad 2n_1+x\le.999404,\quad
 n_1+q'+4x+\vartheta\le1.832158,\quad
 n_1+q'+4x+2\vartheta(n_1-x)\le1.723020 .
                                                                         \tag{8}
\]
这段不延至整个 \(\iota\) 顶，那里第二式将失效。
* \(\iota\ge .1703\)：取短列仅真素 \(N=p\)，另列 \(sY'W'\)，公共模 \(l=X\)，两内模 \(r_0=r_1,\ s_0=Z\)。大素 \(p\) 此时与 \(X\) 尺度分开；它在原权至多带经光滑分部的对数/实幂，不可用任意有界表代替。[#307 §2 式 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 是一般局部准则，不是套该文标题的 \(17/32\) 整窗。取 \(\beta=\iota+e',\sigma=z\)，
\[
 \begin{gathered}
 f_*=\iota-x\in[.004192,.006762],\quad
 h_*=\beta+\sigma+q'-1\in[.068788,.071418],\\
 \iota+q'\le.705188,\quad 2\beta+\sigma\le.802616,\quad
 2\beta+q'+2\sigma\le1.610508,\quad
 \beta+q'+4\sigma+7/96\le1.971027.                                     \tag{9}
 \end{gathered}
\]
其中 \(\sigma>1/4\)。按 [#532 §3 第二移动](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 的单位解放大、再做第二平方：完整周期用 \(N/l\ge A^{.004192-o(1)}\) 和同一真 \(p\) 的 S–W，混合 \(1.5(\beta+\sigma)\le.808635\)；真大公因按原差付，小公因归约只留内乘积的整孔。本处两内列里 \(r_1<\min Z\)，两份 \(Z\) 真素；若两 \(Z\) 同一枚本就在大公因层。不同则小共因只来自两个 \(r_1\)，亦可照 #532 按其真实因子分配，不假 \(r_1\) 本身方免。\(0<|f|\ll A^{.006762+o(1)}<\min p\)；同短素、非单位原页、\(h=0\) 完整周期及 \(k=0\) 补全按 #276/#307 原顺序用上述有余量的界。余下用 #307(2) 的一般合数重数与 (9)。本段可给 \(X,Z,s\) 任一独立有界表，不能相应地破坏真 \(p\) 的周期。两段皆还 (5) 原单位参照。表 (6)–(9) 由原 \(x,y,z,\pi,\eta\) 两个端点和 \(\iota\) 在各段的两端直接代入线性式得，末位数只表示相应的保守上/下界。

### 4. 合回哪一份原有号量

至此在 CH 的整双频母上，十六种命名 \(V\) 中四种真空、七种 \(O_*\)。特别相对于 \(C=XZ\)，群 \(\langle W_X,W_Z,W_pW_s\rangle\) 除单位以外的七种乘数恰给 \(V=Z,X,1,psXZ,psZ,psX,ps\)。按真实谱代数展开三个 \(2\,1_{\{w=\epsilon\}}=1+\epsilon w\)，每一非平凡项的原外权只多给相应的 \(X,Z,s\) 各一枚符号；(6)–(9) 或空几何仍然适用，遂得 (1)。没有给每个 \(\alpha,\beta\) 单独选符号，没把已去的独立 hol/连续及小级重新假定在任意投影中都小；原完整谱有号量与一张三位符号表的比较，不是最高新级已经抵消。

---

## I‑56：不换真 \(e=jP\)，在同一物理首量内分别移动两条右整数；任意合数旧层的真体积回收

固定 #531(1) 的一张实际 56 整格和充分大偶数 \(A\)。\(D,V\) 原为两枚右素，\(d_R=\log_AD\in(.199815,.20006),\ v=\pi-d_R,\ q=\pi+\eta\le.56250\)；\(e=jP,\ j<A^{.00262+o(1)},\ P\) 是原素，\(e\) 仍保自己的原权、整数窗。\(n=XYZT\)，\(X,Y,Z\) 原是真素，\(T\) 是一枚或原来给的两枚真素；\(x,t=.150,.300\pm .00005\)，两枚时各在 \([.13938,.16067]\) 内至 \(o(1)\)。保 \(A-n>0\)、原指定 \(\log(n/a_{\rm left})\log(DV)\)、真单位及符号；\(O_*=O_K(A\log^{-K}(2A))\)。本稿估**未平方的一次物理量**，不是从其它正父删取的有号子图。使用 (1863′)、(1876′) 的已明列书面输入；另用下给标准原始谱文献。

### 1. 两个自由左槽，两个自由右槽，同一枚原大素 \(P\)

记 \(B=\lfloor A^{.00040}\rfloor,\ M_B(w)=\sum_{a|w,a\le B}\mu(a)\)。保 **\(X,T\) 全部原真素**，不对 \(T\) 作半素修正，也不删除原两槽 \(T_1,T_2\)。把右 \(D,V\) 分别变成 \(M_B(D),M_B(V)\)，再只把 \(Y,Z\) 变成 \(R(y)=1_{P^-(y)>z_0},\ z_0=\exp(\log(2A)/\log^2(2\log(2A)))\)。所得整首量记 \(F(e)\)，原量记 \(F_{\rm prim}(e)\)，均可不含 \(e\) 的外权。则
\[
                 \sum_{e=jP}|F_{\rm prim}(e)-F(e)|=O_*.                 \tag{1890′}
\]
这里先用 (1863′)，再用 (1876′) §1 的**中间步骤**：\(Y\) 素即粗至 \(A^{.1336}\)，\(Z\) 的真实双素修正只取较小者 \(r\le A^{.145025+o(1)}\)，用真 \(Yr\) 标 \(Y\)、内列 \(D\)（准合数）、公共 \(Ve\)；若先写 \(Y\) 的粗数，在这一行仍是实际素。随后 [#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 各仅降低 \(Y,Z\)。全程允许预乘任意单一 \(|u(e)|\le1\)，故所示为 \(\ell^1_e\)，非逐 \(e\) 的相对估计。重复的左大素按 \(p^2|n\) 及真移位除数矩先去，余 \(X,T\) 各原素两两不同，均与 \(A\) 互素。

取 (1890′) 的同一份 \(F\)，选**其中一个** \(\mathsf K'=D\) 或 \(V\) 移动，另一个记 \(\mathsf K\)，保完整 \(M_B(\mathsf K)\)；取 \(\mathsf K'=a r,\ 1\le a\le B\)，权 \(\mu(a)\)，不假 \((a,r)=1\)。\(\mathsf K\) 可以是任意合数、可含素数的高幂。只在该未分频的物理父去 \(P|\mathsf K\)：真项的非零 \(A-n\) 必为 \(P^2\) 的倍数，\(\sum_{P\gg A^{.05982}}P^{-2}\ll A^{-.05982+o(1)}\)；参照的真实 \(1/(e\mathsf K\mathsf K')\) 与 \(P|\mathsf K\) 给同样倒数平方。各系数加实际标签只损固定除数矩或此处的亚幂。不需在移动 \(r\) 上加 \(P\) 的孔。两种移动的这项误分别相对**同一未切 \(F(e)\)**支付。

先在 \(Y,Z\) 真粗时用 \(p|A,p>z_0\) 的真实人口与两移位对数矩放下它们的单位孔；按 [#448 §§3–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/448-integer-rectangles-on-both-sides-of-the-two-boxes.md) 有限容斥 \(Y=\delta_1 y_1,\ Z=\delta_2y_2,\ \delta=\delta_1\delta_2=A^{o(1)}\)，短因子无大素。保原硬窗：左右积端先在原源以 \(\log^{-C} A\) 相对厚的肩夹紧；左肩在 \(n\) 移位除数矩、右肩中定真实 \(e,\mathsf K,a\) 的一个 \(r\)-区间，\(\sum_{\rm shoulder}1/r\ll\log^{-C} A+a/|\mathsf K'|_{\rm sc}\)，正项先定模按 \(A/m\)（\(m\ll A^{.563}\)），再用真实 \(n,A-n\) 的 Cauchy 除数矩归还其它标签。容斥和可在原正肩后再展开，不以 \(A^{o(1)}\) 乘原对数尾。故在任一原整数子盒用两个紧的 \(y_i/T_i\) 帽及移动 \(r\) 的紧帽，\(T_1\asymp_{\log}Y_{\rm sc}/\delta_1,T_2\asymp_{\log}Z_{\rm sc}/\delta_2\)，对数导数成本为固定对数幂；原实对数经拆和保留。不同移动各有自己的 \(r\) 帽，不宣称两种谱试验相同。

令 \(C_b=XT\) 为真实左素积，\(C=C_b\delta\)。原 \((e a\mathsf K,A)=1\)。在 \((r,A)=1\) 的地方，若 \((C,m)>1,\ m=e a\mathsf K r\)，则两个物理项都真零。在扩到非单位人造 \(r\) 时只用
\[
 1_{(C,m)=1}\left[1_{(y_1,m)=1}1_{y_2=A\overline{C y_1}\ (m)}
                  -1_{(y_1y_2,m)=1}/\phi(m)\right] .                   \tag{1891′}
\]
用 \(\sum_{h|(r,A)}\mu(h)\) 还回真实单位孔。\(h>A^\epsilon\) 时正项蕴含 \(h|n\) 且 \(m|A-n\ne0\)，按 \(h|A\) 及实母整数/模的除数读回；中心按 \(h|r\) 的真倒数和，同为 \(O(A^{1-\epsilon+o(1)})\)。在后面的固定数值取 \(\epsilon=10^{-6}\)；其余纯亚幂成本可以任小。余 \(r=hR,\ Q_0=e a h\mathsf K,\ m=Q_0R\)，\((C,Q_0)=(C,R)=1\)，不得添 \((R,Q_0A)=1\)。

### 2. 混合尖点与人工零轴；即使移动 \(V\) 长于 \(Z\) 也合法

按 \(\widehat F(t)=\int F(x)e(-tx)\,dx\) 两次原实 Poisson。若 \((C,m)=1\)，核恰为
\[
 {T_1T_2\over m^2}\widehat F_1(\alpha T_1/m)\widehat F_2(\beta T_2/m)
 \big[S(A\beta\bar C,\alpha;m)-c_m(\alpha)c_m(\beta)/\phi(m)\big].
                                                                        \tag{1892′}
\]
\(\beta=0\) 整轴为零，\(\alpha=0,\beta\ne0\) 是 \(c_m(A\beta)-c_m(\beta)\)，人工页未必零。在 \(0<|\beta|\lesssim\mathcal Q/T_2,\ m\asymp\mathcal Q\asymp_{\log}A^q\)，除数展开得 \(\sum |c_m(A\beta)|\lesssim (\mathcal Q/T_2)(A,m)\)。这里不能粗取 \((A,m)\le\mathsf K'\) 后声称 \(\mathsf K'/Z<1\)：移动 \(V\) 时这不对。定 \(e,\mathsf K,a,h\) 后 \((A,m)\le h(A,R)\)，\(R\asymp R_0\gg A^{.1993}\)（移动 \(V\) 更长）；按 \(d|A\) 和 \(d|R\) 的非零倍数，\(\sum_{R\asymp R_0}(A,R)/R\ll\tau(A)\)，无 \(+1\) 总税。因此相对 \(A\) 的零轴 \(\lesssim A^\epsilon/T_2\)；此处 \(\sum 1/m\) 按真实 \(e,\mathsf K,a,r\) 的调和量，\(XT\) 的原人口与 \(T_1T_2/A\) 抵。非零双频的负项用 \(\sum_{1\le k\le H}|c_m(k)|\le H\tau(m)\) 给 \(\lesssim1/(T_1T_2)\)。上述 \(\lesssim\) 在纯幂余行允许亚幂。两符号都保，最高频用 Gevrey 帽截到 \(L^{O(1)}\mathcal Q/T_i\)。

由 [Kıral–Young Prop. 2.6](https://arxiv.org/pdf/1710.00914#page=5)，正项就是级 \(\mathcal L=Q_0 C\) 上 \(\infty,1/Q_0\) 的相邻尖点，真模 \(m\sqrt C,\ (R,C)=1\)，两个指标 \(A\beta,\alpha\)。标准因子 \(1/(m\sqrt C)\) 下的实试验前因 \(T_1T_2\sqrt C/\mathcal Q\)（余 \(\mathcal Q/m\) 收帽），两非零倍段 \(K_1,K_2\) 的 Bessel 尺 \(X_*=\sqrt{A K_1K_2}/(\mathcal Q\sqrt C)\)。\(\mathcal Q^2/(T_1T_2)\) 为乘积真顶，并有 \(CT_1T_2\asymp_{\log} A\)。两不同尖点无对角。用 [Pascadi Prop. E、Lemmas D,G](https://arxiv.org/pdf/2404.04239#page=14)：实/hol 变换在此范围软有界，大参数有任意阶衰减；互补保 \(1+X_*^{-2|\Im t_f|}\)，\(|\Im t_f|\le7/64\)。对每固定形式以后估计的两项 \(K_1K_2(1+X_*^{-2|\Im t_f|})\) 都随 \(K_1K_2\) 增，故归还自然顶不损额外幂；两个 Poisson 非零符号分别用其真实谱（异号没有 hol）。我们在各个双频壳比较全谱，不用先截两表示的共同几何边。

### 3. 合数 \(\mathsf K\) 的整个旧层；先以真 Fourier 倍数缩短，再以真指数合原模列表

写 \(\mathcal B=P C_b,\ \mathcal L=m_0\mathcal B,\ M_s=j a h\delta,\ m_0=M_s\mathsf K\)。\(\mathcal B\) 方免且与 \(m_0\) 互素：\(P|\mathsf K\) 已从本表示预付，\(C_b|\!C,\ (Q_0,C)=1\)，\(j,a,h\) 真短且 \((P,A)=1\)；\(\delta\) 各素很小。无需 \(M_s\) 与 \(\mathsf K\) 互素。指定一个在 \(\mathcal B\) 真素中保留的子集、其积 \(T_b|\mathcal B\)；其余新起源精确级为
\[
     L_f=T_b\,t_0,\quad t_0|m_0,\qquad
     C_f=C_b/(T_b,C_b),\quad b=\log_A(T_b,C_b),\quad d=\log_A C_b .
                                                                        \tag{1893′}
\]
\(b\) 只数保留的**左**素（不数 \(P\)）；\(d\in[.44990,.45010]\)。若 \(L_f\asymp \mathfrak L=A^\ell\)，则整该档、两侧未剪频的绝对谱费用**相对 \(A\)**满足
\[
 \lesssim A^{2\epsilon}\frac{\mathcal Q\sqrt{C_b}}{A}
   \frac{\mathfrak L}{\sqrt{C_f}}\min\left\{
   (AC_f)^\theta,\
   (1+\sqrt A/\mathfrak L)^{1/2}
   (1+\sqrt{C_f}/\mathfrak L)^{1/2}\right\}.                           \tag{1894′}
\]
取 \(\theta=0\) 对 hol、\(7/64\) 对两种 Maaß，含互补。此处允许每形、每指标和每标签在取绝后的子选；不替不同父逐形配对。对完整连续取 \(T_b=1,\theta=0\)，按其原始诱导级 \(t_0\) 分档。

细证。对固定 \(t_0,T_b\)，从级 \(t_0T_b\) 的单位新向量归到 \(m_0T_b\) 的两端系数乘积，有**真实体积** \([\,\Gamma_0(t_0T_b):\Gamma_0(m_0T_b)\,]^{-1}\le t_0/m_0\)，连 \((t_0,m_0/t_0)>1\) 亦然。在此级对小/合数部分用 [Blomer–Milićević 旧类正交化，Young §8.5](https://arxiv.org/pdf/1710.03624#page=26)（[hol Prop. 2.2](https://link.springer.com/article/10.1007/s40993-017-0091-9)）：每个正交旧基在归一的 \(f|V_s\) 的系数是级的任意小幂；标签个数仅除数软重。\(W_\delta\) 是 \(C\) 的精确 CRT 小部（\((\delta,Q_0 C_b)=1\)），在同一旧空间酉，可在两个真实复制标号 \(s_1,s_2|m_0/t_0\) 分别取绝。未保的大素 \(M_b=\mathcal B/T_b\) 的普适两复制为 \((p+1)\left(\begin{smallmatrix}1&b_p\\ b_p&1\end{smallmatrix}\right),\ b_p=\sqrt p\,\lambda_f(p)/(p+1)\)，其逆的非对角带 \(-b_p\)；\(W_C\) 正在 \(p|C_f\) 处互换。保留大素的真 Fricke 号取绝。若两旧指标占位 \(i,j'\in\{0,1\}\)，按真正 \(p^i|\beta,p^{j'}|\alpha\) 的整倍数缩短，再乘原 \(p^{(i+j')/2}\)。若 \(o_p=1_{i\ne j'\ {\rm xor}\ 1_{p|C_f}}\)，则 \(i+j'+o_p\ge1\) 在翻转处、未翻但 \(o_p=1\) 处 \(\ge2\)；于是除共同 \(M_b^{-1}\) 外，剩 \(\ll C_f^{-1/2}O_0^{-1}|\lambda_f(O)|\)，其中 \(O=\prod_{o_p=1}p,\ O_0=O/(O,C_f)\)；见 [Petrow–Young §2](https://discovery.ucl.ac.uk/id/eprint/10084823/1/PetrowYoung1.pdf#page=9)。

合数部分**不能**将每组 \(\sqrt{s_1s_2}\) 均以 \(m_0\) 粗界。去上段大复制因子后，\(s_1|A\beta_1\) 强迫 \(\beta_1=(s_1/(s_1,A))k\)，\(s_2|\alpha_1\) 强迫 \(\alpha_1=s_2 k'\)，若无非零倍数该壳为空。缩短两次后的损益
\[
       \sqrt{s_1s_2}\frac{(s_1,A)}{s_1s_2}
                \le\sqrt{(s_1,A)}\le\sqrt{h\delta}.                   \tag{1895′}
\]
这里 \((j a\mathsf K,A)=1\)，即便 \(\mathsf K\) 有高幂该不等式也成立。新第一指标为 \(A_1 k,\ A_1=A/(s_1,A)\)。用 [Assing–Blomer–Li §7.2](https://arxiv.org/pdf/2005.13915) 的均方 \(\sum_{n\le K}|\lambda_f(n)|^2\lesssim K\) 与 \(\lambda_f(A_1 k)=\sum_{v|(A_1,k),(v,L_f)=1}\mu(v)\lambda_f(A_1/v)\lambda_f(k/v)\)，实际 \(v\) 占原 \(k\)-档一份 \(1/v\)。这在本原坏素亦真，用其完全乘性；无需 \(k\) 和级互素。大复制和 (1895′) 前所述的档缩短遂是两端**完整**指数的估计，而非强制把 Hecke 值当点态常数。对剩余 \(\lambda_f(A_1/v)\lambda_f(O)\) 的真新级谐测度，一法逐点 Ramanujan/Kim–Sarnak 后以 \(n=1\) 的 Lemma G；或同一新级 \(\infty\) 的两个固定指标各用 Lemma G 再 Cauchy。\((A_1/v,L_f)\le h\delta,\ (O,L_f)=1\)，故这里确可用分母 \(L_f\)，非只 \(T_b\)；\(O_0^{1/4}\) 或 \(O_0^\theta\) 由原 \(O_0^{-1}\) 吸收。小 \(A\)-gcd 的最多又一 \(A^{\epsilon/4+o(1)}\)。有限低参数外用原平滑谱尾，[Pascadi, Lemma D](https://arxiv.org/pdf/2404.04239#page=13)。二维混谱中不假两端新形独立。

关键的现场人口是给定真大素后 \(Z_0=\mathfrak L/T_b\)（常数倍 dyad）：
\[
 \sum_{\mathsf K\asymp K_0}|M_B(\mathsf K)|
   \sum_{\substack{t_0|M_s\mathsf K\\t_0\asymp Z_0}}\frac{t_0}{M_s\mathsf K}
 \ \lesssim\ \frac1{M_s}\sum_{t_0\ll Z_0}(t_0,M_s)
 \ \lesssim\ Z_0/M_s.                                                  \tag{1896′}
\]
这一步在已有幂余时允许固定除数软重。若 \(b_0=t_0/(t_0,M_s)>2K_0\) 则无真实 \(\mathsf K\)，否则不超过 \(O(K_0/b_0)\) 个非零倍数；末步按 \(u|M_s,\ u|t_0\) 不带虚拟 \(+1\)。特别当 \(M_s,\mathsf K\) 共享素幂，不能改用相互独立的小/大原级概率。所有 \(j,a\) 的真 \(1/(ja)\) 由 \(M_s^{-1}\) 还，\(h|A,\delta_i\) 的枚举亚幂。最后在各真实大素的短盒内，\(P,X,T\)（两素 \(T\) 则四个标签）的总数 \(\lesssim\mathcal B_{\rm sc}\)，大复制的 \(M_b^{-1}\) 给 \(T_b/\mathcal B\)；与 \(Z_0\) 合起来恰是 **\(\mathfrak L\)**，不是以整个 \(\mathsf K\) 再乘一层。归还 \(T_1T_2\sqrt C/\mathcal Q\)、两频原顶与一次量 \(A^{-1}\) 得 (1894′)。各 \(j\) 的 \(P\) 池可随 \(j\) 变，仅在固定 \(j\) 时作这次计数。

连续谱真诱导对 \(\chi,\bar\chi\) 的新级 \(q_\chi^2|m_0\)，因平凡中心特征且 \(\mathcal B\) 方免全部在未分歧旧部。按 [Young §§8.3–9](https://arxiv.org/pdf/1710.03624#page=21) 的连续旧类测度，归一第一系数的两因子取 Cauchy，用同级 \(n=1\) 的连续 Lemma G；\(W_\delta\) 允许在对应诱导对之间酉互换。\(|\lambda_{\chi,t}(n)|\le\tau(n)\)；相同的体积比来自基本域或同一 Eisenstein 旧类范比，(1895′),(1896′) 可对所有 \(t_0\) 上包平方新级。因此全连续的 \(\theta=0,T_b=1\) 结论不需删特殊 cusp 或逐字符 LTE。

### 4. 原两张谱余量真正相等到何种精度

在 \(\ell=\log_A \mathfrak L\) 的每个实际档，(1894′) 给指数（除 \(2\epsilon+o(1)\)）
\[
 q-1+\ell+\tfrac12 b+
 \min\{\theta(1+d-b),\ \tfrac12(.5-\ell)_+
                       +\tfrac12((d-b)/2-\ell)_+\}.                    \tag{1897′}
\]
因此任一移动，真实 **hol** 只要 \(\ell+b/2\le.4373\) 整档过（最紧 \(-.00020\)）；两种 **Maaß、含互补**只要 \(\ell+b\le.3748\) 整档过。后者 \(2\ell\ge d-b\) 时至多 \(q-.75+(\ell+b)/2\le-.000100\)；否则至多 \(q-.75+(d+b)/4\)，且 \(b\le\ell,\ b\le.1874\)，故更小。边界切在固定软格时略缩常数余量即可。各条件均对同父全两波，不是取谱后再给 \(\alpha,\beta\) 值随意调权。

两种移动均**付尽所有没有保留任何左真素的 cusp 起源**，即使精确保留右素 \(P\)、实际合数 \(\mathsf K\) 的全部真导子和小层的全部 \(M_s\)。确实 \(b=0\) 时 \(L_f\le\mathsf K\, e a h\delta\)，\(\ell\le .300185+.06250+.00040+\epsilon+o(1)<.36310\)。全连续也落此档。以不看角色的阈值计，单 \(T\) 的原四槽每个 \(\ell\le.2247\) 的 cusp Maaß/每个 \(\ell\le.2998\) 的 hol 均过；两真 \(T_i\) 的原五槽则分别至少到 .2140、.2892（碰到两保留左素须 \(X\cdot T_i\ge A^{.28933+o(1)}\) 或 \(T_1T_2\ge A^{.29995+o(1)}\)）。此处只报实际存在的符号。阈值数字不牵涉平均 \(A\) 或改变原 \(e\)。 

令 \(H_D(e),H_V(e)\) 分别为在两表示中留下的**整未估 cuspidal 和**，具体地各减 (1897′) 上述 hol、Maaß 充分域与全连续，在各自的**完整**原 \(\alpha,\beta\) 与模数试验中做；没有共同的本征行标。则
\[
 \sum_{e=jP}\left(|F_{\rm prim}(e)-H_D(e)|
                +|F_{\rm prim}(e)-H_V(e)|+|H_D(e)-H_V(e)|\right)=O_* .
                                                                        \tag{1898′}
\]
每一份先各取自己所需的 \(u(e)\)，由 (1890′)、(1891′) 的真实物理误和 (1894′) 的绝对预算得，不把两个谱父逐项对接。尤其这**不是**对某个 \(\mathfrak L\) 逐级的等价，亦不能在一个表示中删除另一个表示的低谱配置。含两/三大左素的普通高原级 signed 首量、及原冻结命题，仍未证明。
