# Outer product ranges and true spectral carriers

Fixed even target A; the [previous comparisons](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/41f17102e0d672778ef929bec4275d2f0185bda7/collab/dot/2026-12-19-conductor-contact-fermi-sieve-and-fixed-target-rows.md) keep the same pinned Codex baseline `5cde371d`. These results use separate, stated comparisons.

- **PQ, original physical geometry.** All original clocks and factor ratios are kept in the two stated outer product ranges: (v|l|) below (S^2 A^{-.0880}) or above (S^2 A^{.6040}). Splitting by the nearer true endpoint avoids the second false contact. This does not cover balanced central product.
- **PQ, full-axis level table.** A dense true level-character change of the input is small for most sampled auxiliary primes. There is separately a rescaled level-matching comparison for the original balanced true double-unit high input, retaining inverse density and its physical outer Hilbert norm. The unmodified ordinary signed correlation is not thereby small.
- **PQR, low central carriers.** The genuine matching admits complete specified congruences or low-degree carrier tests and keeps its inverse weight. Separately, without matching or twisting the original input, the new sparse fourth-moment argument estimates all low central records of small square-free carrier part (including genuine squares), and all sufficiently small absolute carriers. General original carriers remain.
- **I-56, physical semiprime page.** On each of the two actual mixed marks, one entire genuine semiprime CRT page can be paired with the untouched opposite arm, keeping actual fixed-A weights. On both sides the original joint CRT interaction still needs a signed estimate.

- **I-56, true moving conductor.** The whole semiprime page can also be kept together with one selectable primitive role (or a bounded specified family) on each actual external modulus, with the original opposite arm intact. The role choice is common to all opposite integer positions, and the sum of all primitive and induced roles is still open.

- **PQ, both physical Salié phases.** Three full comparisons replacing one or both outer phases by one common affine rule are small without an inverse density, under the original double-unit gate. The original signed sum therefore reduces to the true double-centered phase difference, still open. The separate exact affine pinning comparison keeps its full inverse density.

Parallel branch [9d744ea3](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9d744ea3ca19a08ec6d2aee47de667b7e80ebaa9) is separate and was rechecked; no #478 or native-pivot result is borrowed. The frozen proposition and its Lean proof remain open.

## 固定目标的整轴四素有号量：全径单记录二矩、真级匹配，及真双高每行的共同误差

固定原偶数 \(A\) 与 matchedcentral（MC）19:59:25 的 **A 档** \(a=.640,\ r=.6065,\ \mu=r(\sqrt{a^2+1/4}-a)=.1044135966\ldots\)。借 PQR centralfourprimelevelmatching 01:10:07 的真「先整级、再加筛」思路，但这里是 PQ 自己的整四左素物理代表，关键是一个涵盖**所有** \(v,|l|,X=v|l|/S^2\) 的二矩；不能拿满级谱的点态 \(4,2,4\) 毛量代替。原固定源、两臂各自完整真短钟、四异的颜色、MC(2) 的 \(n_{\rm pool}/(n_{\rm pool}-1)\)、全部 \(k\) 号、Fermi 实源均在。一整左边 \(C=pd\asymp N^2\)，其真 \(p,d\sim N,\ p-d=\pm g\ell,\ g\asymp G\le F,\ell\asymp N/F,\ 0<|j|\asymp J\le H,\ (Ag,pd)=1\)；有向分解和 \(g\mid |p-d|\) 至多软重。整真级 \(L=CC'\asymp N^4\) 含四异素，分解为有向原边仅有界多。固定原记录时 \(g,j\) 并非由 \(L\) 唯一。本端原 \(a_i(j)\) 在 \(j/J\) 光滑、不看 \(v,l\)。各实模式的可和费用和各朝向最后合。

**两种结论。** (i) 对完整 MC A 正平方中的原边源乘一个真实实符号 \((pd/q)\)，几乎所有 \(q\asymp N^2\) 的真素同时使整份这个**扭后正平方**小，含全左右整数和整个离散谱、并非只取低 \(t\) 或只取高导子。精确说可保 \(A^{-.00030+o(1)}\)，坏素比例 \(\lesssim A^{-.00089+o(1)}\)。这是固定目标、共同左边表的稠密扭，不是声称未扭源或原 Goldbach 命题已过。(ii) 在 \(v,|l|\asymp S\) 的真平衡完整双页，乃至 \(v,|l|\) 是两不同素而且 \((A_0E,v|l|)=1\) 的**真正双高未加扭有号和**，有一个共同的 \(q,b\) 可使原两臂只配唯一原边伙伴而每真外物理行组成的整二范误差 \(\lesssim A^{-.08138}\)。带回的系数是 \(q\)，不能因一一匹配或稠密扭后的小值舍去。完整真积分与真双高可同选，后者不是在已选表上擅删 \(j,j'\)。

### 1. 任一真实左记录的整个 Fermi 二矩

centralgeodesic（CG）(1) 的真下行 \(v>0,\ l\ne0,\ (v,d)=(l,pv)=1\)；这里允许 \(p|v,d|l\)。\(W_0=S^2\)。在任一固定方向/符号保同一 \(s\) 的紧正区间和共同 \(z\)；本端原钟
\[
 B_i(v,l,s,z)=\sum_j a_i(j)e_{pv}(\eta Agj/(dl))\,
                           e(\eta Agj\,s z/(pdW_0)),\qquad \eta=\pm1.
\]
另一端各自实际符号按共轭配。非负 Fermi 量 \(d\mathfrak m=W_0^{-1}\sum_{v,l}W_{v,l}(s,z)\,dz\,ds/s\)，真实径参数 \(P=\pm z+Xs(1+z^2)\)；重要的是 **\(L\) 不在 \(W_{v,l}\) 中**，因同一方向的原自然 \(y_*=1/(LW_0)\) 已经作 \(y=y_*s\)。不同方向可先直和分账，绝不在逐 \(k\) 的谱式私自做这种切割。则
\[
            \int_{\rm all}|B_i|^2d\mathfrak m\lesssim J A^\mu,\qquad
            \int_{X\asymp1}|B_i|^2d\mathfrak m\lesssim J .                \tag{1}
\]
第二式不要求 \(v,|l|\) 各自平衡。给 \(C\) 后聚所有真实 \(i\) 的 \(B_C\) 亦同，因 \(i\) 只软多。

证明。定 \(s,\ v\asymp V,\ |l|\asymp B,\ VB\asymp W_0 X\)，令 \(|z|\asymp Z\)（核心 \(|z|\lesssim1\) 作 \(Z=1\)）。以 pairedpeaks（PP）(2),(3) 的原 \(j\)-Poisson 看每个快降倍率 \(R\)：峰 \(h\equiv \eta Ag/(d l)\ (pv)\)，有
\(\left|h+\eta Agvs z/(dW_0)\right|\ll RNV/J\)。
真 \(w=l h\) 在 \(p\) 的一类，\(|w|\ll NVB(R+\Lambda Z)/J,\ \Lambda=AgJ/(pdW_0)\lesssim1\)。读 \(|l|\mid |w|,\ v\mid |dw-\eta Ag|/p\)，两整数均非零（真 \(d,p\nmid Ag\)），即使 \(p|v\) 亦真。定这些整数后 \(z\)-窗交真长 \(\ll\min(Z,R/\Lambda)\)。因此真正的
\[
     \sum_{v,l\ {\rm in\ dyads}}\int_{|z|\sim Z}|B_i|^2\,{dz\over Z}
                             \lesssim J^2+JVB .                           \tag{2}
\]
同号或反号 \(l\) 各自同证，远峰先以整周期可和包 Cauchy，再用 \(R^{-C}\) 合；从未引入 \(V/B\)。这是原 \(s\) 固定所得而不是先在每 \(z\) 独挑标签。

先单列 \(n=v|l|\lesssim J\)：每非零 \(n\) 软多表示，原每行每 \(n\) 完整 \(s,z\) 质量 \(\lesssim A^\mu\)（CG §2 的二次根积分，取固定 \(n\) 后用真 \(s\) 紧平均，或 CG §4 逐下行的全轴截断上包）。故未归一总成本 \(\lesssim J^3 A^\mu \ll J W_0 A^\mu\)，因 \(H<S\)。其余 \(VB\gtrsim J\)，(2) 只需 \(JVB\)。令 \(x=\log_A X\)，\(\psi(y)=a(r-\sqrt{r^2-y^2})\) 于 \(0\le y\le r\)，外沿固定平滑容 \(o(1)\)。若 \(X\gg1\)，\(|P|\asymp X(1+z^2)\)；在 CG §2 原紧逆 Abel 包按垂足参数积分，给
\(W_{v,l}\lesssim X^{-1/2} Z^{-1} A^{-\psi(x+2\log_A Z)+o(1)}\)（只在真实非空支，有效自变量至多 \(r+o(1)\)）。(2) 乘回后并除 \(W_0\)，每档至多 \(J X^{1/2}A^{-\psi(x)}\le J A^\mu\)，最后一步正是 \(\sup_{0\le x\le r}(x/2-\psi(x))=\mu\)。在固定 \(X\asymp1\) 的大 \(Z\)，直接 \(W_{v,l}\lesssim1/Z\)，小 \(Z\) 核有界，故只付 \(J\)。若 \(X\ll1\)，\(Z\lesssim1/X\) 时直接 \(W_{v,l}\lesssim1\)（含 \(P\) 接触0），因 \(XZ\lesssim1\) 不超 \(J\)。\(Z\gg1/X\) 时 \(W_{v,l}\lesssim X^{-1/2}/Z\) 又只付 \(J\sqrt X\)。整支上 \(X,Z,V,B\) 均仅多项式大：\(n\ge1\) 且真实径紧，\(s\) 是紧正参数；非空倍档只对数多。证 (1)。

### 2. 真级推前：整轴的标量及完整正父的后果

把原四异全轴（可有一个共同外物理权 \(|\gamma(v,l,s,z)|\le1\)，事前固定）写为 \(\mathscr T=\sum_L U(L)\)。每项已含 \(N^{-4}\) 与 \(d\mathfrak m\)。由 (1) 的真两个平方根，固定 \(L\) 后有限个有向因子布局给
\[
    |U(L)|\lesssim J A^\mu/N^4,\qquad
    \sum_L|U(L)|^2\lesssim (J A^\mu)^2/N^4 .                            \tag{3}
\]
两臂 \(J_i\) 可由 \(\sqrt{J_1J_2}\) 代 \(J\)，或统一用 \(H\)。这不是逐 \(j,j'\) 先取模；只在固定几何的完整钟内用 (2)。单边源若含不同实 Fourier 槽，在其共同可积包内合二范；可只需有限个事前视图同样本。

令 \({\cal P}=\{q\ {\rm prime}: KN^2\le q\le2KN^2\}\)，固定常数 \(K\) 大到 \(C,C'<q/2\)。PNT 给 \(\#\mathcal P\asymp N^2/\log A\)。\(L\) 在长度 \(O(N^4)\) 的整段且 \(q\nmid L\)。在 \(\mathbb Z/q\) 的概率 Parseval、各不同 \(h/q\) 的实际 \( \gg N^{-4}\) 间距及[经典加性大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)给
\[
 \mathbb E_{q\in{\cal P}}\frac1q\sum_{b(q)}
 \left|q\sum_{L=b(q)}U(L)-\mathscr T\right|^2
  = \mathbb E_q\sum_{h=1}^{q-1}\left|\sum_L U(L)e(hL/q)\right|^2
  \lesssim N^2\sum_L|U(L)|^2\lesssim (J A^\mu/N)^2.                    \tag{4}
\]
故同一整个有限圈的任意均值零、绝对值 \(\le1\) 的测试 \(f_q\) 对本真物理级表的和 \(\sum_L f_q(L)U(L)\) 的均平方亦至多右首票（先逐 \(q\) 用全圈 Cauchy）；可在已定 \(q\) 后选 \(f_q\)。特别取 \(f_q=(\cdot/q)\) 的实二次角色，真实同源 \(a_{pdg}(j)\mapsto a_{pdg}(j)(pd/q)\) 在四异双臂只乘 \((L/q)\)。同边 MC 的 \(n_{\rm pool}\) 重块整份原样，因为 \((C/q)^2=1\)，恰共一素仍系数0。MC A 的共边整体原平方 \(\lesssim A^{-.00070}\) 不必重添任一旧谱项；因此所述**扭后同一 MC 正父**整值在几乎所有 \(q\) 上小。由真十六角 \(h_0+\mu-\nu\le-.000746403\)（\(h_0=\log_A H,\nu=\log_A N\)），用 Markov 在 \(-.00030\) 得坏比例 \(A^{-.0008928+o(1)}\)。不向任何不保原上游条件的改变宣称推广：此结论在真正 matchedcentral 正父与其真物理源；未扭正父没有平均改变、并不由扭后上界推小。

对未扭源，(4) 也给一个共同真 \(q,b\ne0\)（单位 \(b\) 比例 \(1-o(1)\)），使 \(\mathscr T=q\sum_{L=b(q)}U(L)+O(A^{-.00074+o(1)})\)。真 \(C'\) 在该余类 \(\bar Cb(q)\) 只有一个可能，反向亦一，只说整个两素边 \(C,C'\) 匹配，不说每个构成素在各边互异。返谱的原则只是在同一父内用全几何减此前同父已付项，**不**把 \(L\equiv b(q)\) 的门新套到先前为合漏素而付的量中。

### 3. 真实两外大素高高：整个外物理行的 Hilbert 匹配

另取 \(v,|l|\asymp S\)，\(d\mathfrak m\) 总质量软。事前可指定任何外整数域（如 \(v,|l|\) 为两不同素 \(P,Q\) 且 \((PQ,A_0)=1,\ A_0=A/2\)），仍用原 \(W_0\) 归一，不除真素池概率。令 \(\mathscr U_L(v,l,s,z)\) 是**没有取外积分**的完整真级函数，即 \(N^{-4}\) 乘同 \(L\) 的原 \(B_C\bar B_{C'}'\) 及有界多真实朝向；异朝向的径权可在物理直和中处理。\(B_C\) 每 \(C\) 仅软多同向记录。由 BP(3)、PP(1),(4)，
\[
 \sup_{v,l,s,z}\sum_C|B_C|^2\lesssim JN^2G,\qquad
 \int\sum_C|B_C|^2\,d\mathfrak m\lesssim N^2J G/F.
\]
先一端真上确、一端真积分；定 \(L\) 有限多有向布局，用正平方扩后合两个不同的边，得
\[
 \sum_L\|\mathscr U_L\|^2_{L^2(d\mathfrak m)}
  \lesssim {J^2G_1G_2\over F N^4}\le {J^2 F\over N^4}.               \tag{5}
\]
(5) 已保完整实际相，未用右素和共层随机。

当 \(v=P,|l|=Q\) 为上述两个真素，(5) **也适用于原 \(1_{(A_0E,PQ)=1}\) 的真正双高源**，不是从未剪 \(E\) 表中选完匹配才删。写 \(E=gj\,C'-g'j'C\ne0\)，因真四异且每非零 \(gj\) 在其本端两大素单位。固定 \(P,Q,L\)，\(P|E\) 输入给每 \(j\) 唯一短 \(j'\)（给定有向几何，\(P>S^{1-o(1)}\gg F,J\)，\(C C'gg'\) 在 \(P\) 为单位），故该接触表逐级逐行至多 \(J/N^4\)。在所有实际 \(P\) 上合这项的绝对重量时，先固定原 \(j,j',p,d,p',d',g,g'\)，非零 \(E\) 仅软多个 \(P|E\)，另一真 \(Q\) 不超过 \(O(S)\)。因每真实 \(P,Q\) 行的 \(\int W_{P,Q}\lesssim1\)，得 \(\sum_L\int|\mathscr U_L^{P{\rm\ hit}}|\,d\mathfrak m\lesssim J^2/S\)。两式相乘，正二能至多 \(J^3/(S N^4)\)，小于统一的 \(J^2 F/N^4\)。交换 \(P,Q\) 同；交也按上述绝对票同付。这里只在原两素表谈这项，如 \((PQ,A_0)>1\) 则真正双高为空。

现在在 (4) 对各真实物理位置用同一加性大筛再积（等价于 Hilbert 值），将 \(U(L)\) 换成上述任一 \(\mathscr U_L\)。期望为两种均方的同一真正范，最末上界 \((J\sqrt F/N)^2\)。同时选一组 \(q,b\ne0\)（还可同时保 §2 标量）使
\[
 \left\|\sum_L\mathscr U_L
          -q\sum_{L=b(q)}\mathscr U_L\right\|_{L^2(d\mathfrak m)}
             \lesssim J\sqrt F/N\le A^{-.081389+o(1)} .                 \tag{6}
\]
因此在这个匹配上可对两边**同时**插任一后定外行码 \(|\gamma(v,l,s,z)|\le1\) 后再实积分，不改这份线性误差（质量软）；不能让它看匹配内的 \(j,j',C,C'\)。同理对几乎所有真 \(q\)，完整双高原谱以 \((L/q)\) 做有号测试所得的整个外行 \(L^2\) 范为小；譬如阈 \(A^{-.0400}\) 的坏比例 \(\lesssim A^{-.08277+o(1)}\)。故还可在该 \(q\) 后依未扭源选外行码，不需假各 \(P,Q\) 独立。简单例子是固定原源时，\((L/q)=+1\) 与 \(-1\) 两半的真实整波之差在这个强范里小；这**不**证明两半之和或任一个指定的辅助素有这种小值。本稿没有从另外的完整叠影变换「继承」任何谱功劳，未闭合未扭四异普通中央或整个冻结命题。

---

## 两真测地线端分界：普通四素整钟的乘积范围（指定偶数，不改原权）

只在 ellrawleftmatchedcentral（MC）A 档的同一四异物理母；真四有向素、固定源及原全两号 \(k\) 如 ellrawleftcentralgeodesic（CG）(1)。\(W_0=S^2,\ n=v|l|,\ X=n/W_0,\ a=.640,\ r=.6065\)。\(v\ge1,l\ne0,(v,d_1d_2)=(l,p_1p_2v)=1\)，诸 \(p_i,d_i\) 是实际相异素，\(p_i-d_i=\pm g_i\ell_i,\ g_i\asymp G_i\le F,\ \ell_i\asymp N/F\)，原 \(j_i\) 有符号、光滑、非零，\(|j_i|\asymp J_i\le H\)。\(A,g_i\) 在各自真 \(p_i,d_i\) 是单位。取原平方尺度 \(1/(N^4 W_0)\)。本案将**整轴按两个真实端谁更近**分开，整 \(j\) 的头部与原径核都在同一个近端实坐标；不能只在中心平移径核却保留以前的 \(j\)-钟。这是对固定原源的无调制、无抽样结论。

**主结论。** 不限制 \(v,|l|\) 各自大小、不限 \(G_i,J_i\)（可在各自全顶档），原有号整物理项在
\[
  v|l|\le S^2 A^{-.0880}\quad\text{或}\quad v|l|\ge S^2 A^{.6040}       \tag{1}
\]
的两个完整范围分别 \(\lesssim A^{-.00053+o(1)},A^{-.00338+o(1)}\)；若第一档收为 \(S^2 A^{-.0900}\) 可守 \(-.0017\)。这里的单位位、非单位位及完整两臂原 \(j,j'\) 一并保留，不是把任意 \(E=jg\,p'd'-j'g'pd\) 掩码插进短钟后还可用。两端因子可相当，第一支例如保真 \(v,|l|\asymp S A^{-.045}\) 的两整方向，而不以原短端 \(A^{.244}\) 阈值为限。同一真 A 父的 15 proper 和高谱在全物理等式处已另付，这里只对那个等式右端的真几何付款。真正 \(X\asymp1,\ v,|l|\asymp S\) 的高高无调制主体没有据此付清。

### 1. 取最近端：有限相与实相必须同时交换

设 \(Q=p_1p_2,\ D=d_1d_2,\ L=QD\)，真下行两实端 \(x_+,x_-\) 满足
\(x_+-x_-=1/(Lv l)\)。令 \(\epsilon=\operatorname{sgn} l,\ y_*=1/(LW_0),\ y=y_*s\)（正 \(s\) 在固定紧段）。写 \(x=x_++yz_+\)，另一真坐标为 \(z_-=z_++\epsilon/(Xs)\)。按 \(|x-x_+|\le |x-x_-|\) 取加端，否则取减端。对应各自区域及其真实有号 Fermi 参数为
\[
 \begin{array}{c|c|c}
 \text{所取端}&\text{区域（平分处零测度）}&P\\
 +&\epsilon z_+\ge-1/(2Xs)&\epsilon z_++Xs(1+z_+^2)\\
 -&-\epsilon z_-\ge-1/(2Xs)&-\epsilon z_-+Xs(1+z_-^2).
 \end{array}                                                             \tag{2}
\]
两个参数是同一个数，由 \(z_-=z_++\epsilon/(Xs)\) 直接展开。对固定实际 \(v,l,s\)，移轴的 Jacobian 为1；两个半区都给**两整臂同一** \(z\)，且只有原来的一份 \(dz\,ds/s\)。

以单臂有限相的符号 \(\eta=\pm1\) 写加端为
\(e_{pv}(\eta Agj/(d l))e(\eta Agj\,s z_+/(pdW_0))\)，其中 \(e(x)=e^{2\pi ix}\)，有限分式分母按该页取逆。代入 \(z_-=z_++\epsilon/(Xs)\)，额外因子是 \(e(-\eta Agj/(p d v l))\)。由 \((pv,d|l|)=1\) 的双模互反，两有限/实因子准确等于
\[
    e_{d|l|}(-\eta\epsilon Agj/(p v))\,
              e(\eta Agj\,s z_-/(pdW_0)).                                \tag{3}
\]
分子 \(g,j,A\) 不须在 \(v,l\) 为单位。新短钟于模 \(d|l|\) 得真实有号分子，另一共轭臂以其本身原符号同时换；不引入 \(p\nmid v,d\nmid l\)。原四异染色、允许的 \(\ell,g\)、几何权和两端全 \(j\) 帽未改。下面使用非负包，只在完整短钟已经合好以后，才可在计数的正绝对票中扩掉“近端”指示。该区域虽依 \(v,l,s,z\)，不依本端内部 \(j\) 或某个新挑的素。

### 2. 真 \(j\) 钟在一份有号径上

固定 \(v\asymp V, |l|\asymp B\)，于是 \(VB\asymp W_0X\)；对数网格可在边界保原指示。先在 (2) 的各自坐标取 \(|z|\asymp Z\ge1\)，核心 \(|z|\lesssim1\) 也记 \(Z=1\)。对给定的**实际**单臂几何 \(i\)，令 \(B_i\) 是 (3) 或原加端所给的整个短钟。整 \(s\) 的同一紧段逐 \(s\) 有
\[
 \sum_{v,l\text{ in dyads}}\int_{|z|\sim Z}|B_i|\,\frac{dz}{Z}
       \lesssim J_i+VB,\qquad
 \sup_{v,l,s,z}\sum_i |B_i|\lesssim N^2G_i,\qquad
 \#\{i\}\lesssim N^2G_i/F .                                               \tag{4}
\]
第一式即 ellrawleftwholeaxismatching (2)/ellrawleftpairedpeaks (2),(3) 的**一范**证法：加端的真 \(h\equiv\eta Ag/(dl)\pmod{pv}\)，令 \(w=lh\equiv\eta Ag/d\pmod p\)，先定含尾倍率 \(R\) 的 \(|w|\ll NVB(R+\Lambda Z)/J_i\)，其中 \(\Lambda\asymp A g J_i/(pdW_0)>0\)。由真 \(p,d\) 单位，\(w,\,dw-\eta Ag\ne0\)；\(|l|\mid|w|,\ v\mid(dw-\eta Ag)/p\)，再乘同一个三元组的 \(z\) 窗长 \(\min(Z,R/\Lambda)\)。这对 \(\Lambda\) 很小也保 (4)；Poisson 高阶尾按 \(R\) 可和。减端换 \(p,d;V,B\) 与有限相符号，实频可能与有限频异号；\(h\) 的 \(z\) 中心只反号、真实长度不变，两个整数由实际单位仍非零。第二式是 ellrawleftbalancedprogressions (3) 的逐 \((p,g)\) 读回：互反后按 \(|l|\) 的一类取 \(1+N/J_i\) 个整数 \(\zeta\)，中心与 \(d\) 无关，真 \(d\mid p v\zeta\mp Ag\ne0\)，每条原钟只付 \(J_i\)；先取各几何的整个 \(j\) 和再相加其模也成立。交换端亦同。第三式直接选 \(p,g,\ell\)，不是平均素数假设。

记 \(\psi(t)=a(r-\sqrt{r^2-t^2})\) 于 \(0\le t\le r\)，\(M=A^{\mu+o(1)},\ \mu=r(\sqrt{a^2+1/4}-a)\)。CG §2 的真实紧径在 \(|P|\gtrsim1\) 时有
\[
 W\lesssim (1+|P|)^{-1/2}\,
     A^{-\psi(\log_A(1+|P|))+o(1)},\qquad
 \log_A(1+|P|)\le r+o(1)                                                  \tag{5}
\]
且 \(|P|\lesssim1\) 时有界至软量；径帽边界的 \(O(1)/\log A\) 扩张在连续 \(\psi\) 的末端只吞 \(o(1)\)。这是把原 \(K_+(\operatorname{arcosh}(\sqrt{1+P^2}\cosh t))\) 积于整垂足变量 \(t\)，其中 \(\exp(-\rho/2)\) 在 \(\log(1+|P|)+|t|-O(1)\) 后可积；没有再乘 \(M\)。对 \(X\ll1\)，在最近端令 \(u=\epsilon z_+\) 或 \(-\epsilon z_-\)，故 \(Xs u\ge-1/2\)。若 \(u\ge0\)，\(P=u+Xs u^2+Xs\)。若 \(u<0\) 且 \(Z\gg1\)，有 \(|u(1+Xs u)|\ge |u|/2,\ XZ\ll1\)。由此在这**两个真半区**，
\[
                      1+|P|\ \gg\ Z+XZ^2 .                              \tag{6}
\]
远离整数档边缘 \(s\asymp1\) 的常数对 (5) 仅软损。这里正是必须选近端的地方：不交换某一半轴的实际钟，旧 \(P\) 在 \(z\sim-\epsilon/(Xs)\) 会重新接触零，(6) 将不真。

若 \(n=v|l|\lesssim J_{\max}=\max J_i\)，直接按真整数 \(n\) 的软多分拆、四异原标签 \(O(N^4 A^{o(1)})\) 和两个真实钟各 \(\le J_i\)，CG §2 在逐 \(n\) 的原紧 \(s\) 平均使整 \(z\) 质量至多 \(M\)。所以该部分总价 \(\lesssim J_{\max}^3 M/W_0\le A^{-.05225+o(1)}\)。其余 \(VB\gtrsim J_{\max}\)，用一端 (4) 第一、三式与对端第二式，乘 \(Z\) 及 (5)，除原 \(N^4W_0\)：每个 \(V,B,Z\) 格至多
\[
 \frac{G_1G_2}{F}\ XZ\,
 \{Z+XZ^2\}^{-1/2} A^{-\psi(\log_A(Z+XZ^2))+o(1)}
        \qquad (X\ll1) .                                                   \tag{7}
\]
这是对两原整钟的充分正上包，不要求原相同号。允许在两个**整钟之后**加有界几何对/外行权；不允许把可随 \(j,j'\) 改的门插进 (4)。若 \(X\gg1\)，无需分近端，原坐标径满足 \(1+|P|\gg X(1+z^2)\)；(7) 将大括号换成 \(XZ^2\) 同证。真实紧支下所有 dyad 仅对数多，故同样可合所有不平衡 \(V,B\)，不是逐 \(n\) 稀菜单。

### 3. 同一十六真角的界

置 \(\Delta=-\log_A X>0,\ t_*=(r/2)/\sqrt{a^2+1/4}=.37338811\ldots\)。对 \(1\le Z\lesssim1/X\)，(7) 除几何份额后取 \(A^{-\Delta+t/2-\psi(t)}\)，\(0\le t=\log_A Z\le\min(\Delta,r)+o(1)\)。对 \(Z\gtrsim1/X\)，(7) 至多 \(A^{-\Delta/2-\psi(\Delta)+o(1)}\)；\(\Delta>r+o(1)\) 时此段为空。以实一元导数核对 \(t/2-\psi(t)\) 严增至 \(t_*\) 再降，最大 \(\mu\)。所以小乘积侧的总代价至多
\[
  (G_1G_2/F)\begin{cases}
    A^{-\Delta/2-\psi(\Delta)+o(1)},&0\le\Delta\le t_*,\\
    A^{-\Delta+\mu+o(1)},&\Delta\ge t_* .
  \end{cases}                                                             \tag{8}
\]
两段相接，皆随 \(\Delta\) 递降。大乘积侧 \(x=\log_A X>0\) 是 \((G_1G_2/F) A^{x/2-\psi(x)+o(1)}\)，真实非空需 \(x\le r+o(1)\)。因此最顶弧 \(x\ge .6040\) 的确在回降一侧，只付入一次原径票。

十六真角上 \(\log_A F\le .047562\)，故在 \(\Delta=.0880,.0900\) 和 \(x=.6040\) 的实际最坏指数分别为 \(-.00054560357,-.00173549128,-.00339072802\)。结合真小 \(n\) 税 \(-.05225640336\) 即得 (1)。这里的小量在原平方尺度；回原一次量要依其真实 Cauchy 开根。距乘积中心的剩余不是将许多可后选窄窗并称小，尤其 \(X\asymp1\) 时 (8) 本身只给 \(G_1G_2/F\)，顶档仍正。

---

## 原低谱匹配的两钟真载体：跨全部频率的对偶二范、确定性的曲线片及一份完整三钟校准

固定同一充分大偶数 \(A\)。仅在 centralfourprimefermisieve（FMS）00:52:58.494081Z 的无条件 \(.5400\) 充分父、centralfourprimelevelmatching（LM）01:10:07.179217Z (4) **原样保留的全 \(k,j,j'\) 匹配**内。输入的有界 \(\beta_s\)、光滑实帽及 \(\epsilon_s\) 表早于 \(\ell,b\) 给定；\(z=\pm1,\ r_z=zb\bmod\ell,\ L=ss'\equiv r_z\bmod\ell,\ s=pv,\ s'=p'v'\)，两完整半素 \(<\ell/2\)，四真素全异。\(\ell\asymp S,\ C T=B\asymp N^2S,\ \max(C,T)\le A^{.4750},\ X\asymp1\)。只在已选各真 \(L\) 的同一末端谱组取和；没有借别的正父或把 \(\ell\) 的稀度当作已经补偿。这里给新**确定性**付款：已经带 \(\ell\) 的原匹配，有号 Hecke 整载体 \(h=k(js'-j's)\) 的 \(A^{.0500}\) 个任意模 \(\ell\) 余类全付，包括 \(h=0\bmod\ell\) 的全部实际非零倍数；可用同一 \(s\) 上任意总复杂度 \(A^{.0500}\) 的曲线代替。它不同于把原给定 \(\beta\) 扭掉。另有一个整匹配的真 \(h\) Fourier 二能，以及只留每级一个完整 \((k,j,j')\) 的有号比较。**未估**余下的未调制、带逆密度的匹配；不能把末项系数 \(\ell/\pi\) 凭空除去。

### 1. 固定有向真级，全 \(h\) 上取对偶，不把同一对形式拆给各钟

写 \(W=(G/F)S^{-2}\sqrt S\, A^{\theta/2}/N,\ \theta=7/64\)，\(D=(\sqrt S/N)A^{\theta/2}\sqrt G\,J\)。每个有向记录 \(\alpha=(p,v,p',v')\) 记 \(C_{\alpha,z}(h)\) 为原低实 \(|\tau_f|<.5400\) 和互补的全谱系数，含原平方归一 \(\mathcal N=(G/F)/(B S^2)\)、\(h_\nu(\tau_f)\)、种子的 Whittaker 积分、\(\rho_f(-\epsilon A h)\) 与**同一 \(f\)** 的未扭中央周期。只取真 \(w_p=\epsilon_s,w_{p'}=\epsilon_{s'},w_p w_v=w_{p'}w_{v'}=z\)；四素全新、反射偶，\(w_L=+\)。在 \((h,L)>1\) 或 \(h=0\) 处定义为零，此处真实记录本来为空。实际外色、\(4\epsilon_s\epsilon_{s'}\)、\(b_k,\beta_s,\bar\beta_{s'}\)、两个有界真 \(j\) 帽和 \(e(\Theta(j/s-j'/s'))\) 另在有界系数 \(a_{\alpha}(k,j,j')\)。所有数值可逐原共同 \(\zeta\) 模用、再对可积外权一次积分。这里 \(C_{\alpha,z}\) 不依输入三钟中除 \(h\) 外的标签：对回 centralfourprimesphere（FS）22:20:34.711612Z §§2–4，真 Poincaré 种子是 \(w_0^2(1/(LB\,\Im\gamma y)) e(-\epsilon Ah\,\Re\gamma y)\)；原 \(k,\Theta\) 的其它真实补相已在紧矩形按同一原模式分离，未在这个入系数中再逐记录选择测试形式。

对有号 \(0<|h|\lesssim GJS\)，有
\[
                  \sum_{h}|C_{\alpha,z}(h)|^2\ \lesssim W^2.              \tag{1}
\]
不是从 LM(1) 的某一实际源范直接除以 \(\sqrt G J\)。证明是在当时**线性的谱估计内**，把输入源换成任一单位二范的复序列 \(x_h\)。分两符号、\(|h|\sim M\) 各软多档。保同 \(f\) 的 Hecke–Möbius 后对 \(b_1\mid A\)，短臂的真实测试是 \(x_{b_1 m}\)、\(0<m\ll M/b_1,\ (b_1m,L)=1\)，二能不增；须除真 \(A\) 的所有可能因子，不假 \((A,h)=1\)。由 FS §4 的同谐测度 \(4,4,2\)，固定指数 \(A/b_1\) 的四范为 \(A^{\theta/2+o(1)}\)（\(L\gg\sqrt A\)），未扭中央四范软；本臂自尖点二范为 \(O(A^{o(1)})\)，因为 \(M/b_1\ll L\)。在例外 \(i\vartheta\) 另具 [Pascadi Corollary I (3.29)](https://arxiv.org/html/2404.04239#S3.SS2) 的 \(X_m^\vartheta,\ X_m=c_* L b_1/M\gg1\)，入积分原小参除后 \(\ll(B/A)^\vartheta\)。LM §1 已核该量足还同一 .540 球的互补增长，其余未重复索此库。测试 \(x_h\) 绝不随 \(f\) 变；原光滑 \(h/M\) 的 Whittaker 分离按 FS §4，使用公共同一组实模式，其每模的乘子有界而非对每个谱形式选一组 \(x\)。实/互补的 \(h,M\) 号与固定模式分开后，恢复原种子界 \(\sqrt{LB}\) 和 \(\mathcal N\)，正得 \(W\|x\|_2\)。两臂不同有界源或固定任意本级的有界谱掩码不妨，后者须在组内对所有 \(h\) 相同，只扩大其正范。由 Hilbert 对偶即 (1)。

每个固定 \(\alpha\) 的非零有号 \(h=k(js'-j's)\) 最多 \(A^{o(1)}\) 个真实三元组：先 \(k\mid |h|\)，再在 \(s\) 上真 \(s'\) 单位读有号短 \(j\)，随后唯一 \(j'\)。由 \(GJ\ll S\) 可择固定大 \(A\) 后使全部 \(|k j|,|k j'|<\ell/2\)。任意记录集合/额外有界权（可依 \(\ell,b,z\)、两端、其三钟，不依具体 \(f\)）按真 \(h\) 聚合后仍有 \(\ell^\infty\lesssim1\)，并且
\[
 \sum_{k,j,j'}|a_\alpha(k,j,j')C_{\alpha,z}(k(js'-j's))|^2\lesssim W^2,\qquad
 \left|\sum_{\text{选中记录}} a_\alpha C_{\alpha,z}\right|
          \lesssim W\sqrt{\#\{\text{选中的记录}\}} .                      \tag{2}
\]
(1),(2) 的软损包括固定种子预算，不能把一个逐 \(h\) 谱掩码塞进对偶。真实 \(L\) 的不同有向分解只有常数个。

### 2. 同一匹配上的确定性支付：短物理曲线和数值

任意固定该匹配的 \(\ell,b,z\)，按所有有向真实级/边与三钟列真 Hecke 数 \(h\)。给一个模 \(\ell\) 的常数 \(c\)，由 \(ss'=r_z\) 真得
\[
           h=c\ (\ell)\quad\Longrightarrow\quad
           (k j')s^2+cs-kr_zj=0\quad(\bmod\ell).                          \tag{3}
\]
每个 \(k,j,j'\) 均非零且在此真大素为单位。首尾非零，定此三钟最多两个 \(s\bmod\ell\)，而每根在实际半窗至多一 \(s\)，匹配上 \(s'\) 也至多一；每个半素的有序真因子只常数多。不排 \(\ell\mid h\) 或重根。所以只用真实整数与 (2)，所有级**合计**此类的记录至多 \(O(GJ^2)\)，而不是每级都重复 \(GJ^2\)。

更一般可给一张真实 Laurent 图表 \(h=P(s)\)（模 \(\ell\)）；设总复杂度 \(K=\sum_P(2+\max\{1,\deg_+ P\}+\max\{1,\deg_-P\})\)，常数图按常数成本。它可看选定的 \(\ell,b,z\) 及全部数据，但在按 (3) 读 \(s\) 前对各 \(s\) 是**同一张图表**。将 \(P\) 限在 \(s\ne0\)，去其负幂后检验
\[
                 P(s)-k j r_z/s+k j' s=0 .
\]
非恒等时真根数不超过相应的复杂度（本稿 \(K<\ell\)）。恒等支要求 \(P\) 恰为 \(A_-s^{-1}+A_+s\) 且 \(kj=A_- /r_z,\ kj'=-A_+\ (\ell)\)。因两真短积有号绝对值 \(<\ell/2\) 且非零，先取真居中整数再读其普通整除数，只有软多个 \(k,j,j'\)，此时至多 \(O(S)\) 个有向级。故即使 \(G,J\) 很短，也须保这笔 \(K S\) 票，不能说开放的恒等分支仍只有两根。实际总人口及整匹配的加权首矩因此满足
\[
 \#\le A^{o(1)}K(GJ^2+S),\qquad
 \ell\left|\sum_{\text{所选}}\!a_\alpha C_{\alpha,z}\right|
   \lesssim {G\over F}\sqrt K
       \left({D\over\sqrt S}+{\sqrt S\over N}A^{\theta/2}\right).           \tag{4}
\]
最后先在每个真 \(\alpha\) 用 (2)，再对 \(O(S)\) 个级 Cauchy，真逆密度是 \(\ell\) 而非1。常数余类目录没有恒等，(4) 后项可删。因包数是正的，此确定界对其与**任一真实记录子集**的交亦适用；不借已补的 DC 或任意逐形式选择后的子图单调。十六角 \(D/\sqrt S\le A^{-.0267015},\ (\sqrt S/N)A^{\theta/2}\le A^{-.0538195}\)；\(K\le A^{.0500}\) 时可守实余 \(-.0016\)，满 \(G=F,J=H\) 在内。尤其可从 LM(4) 在同一次原两号比较后直接减此原相，包括整 \(h\equiv0\) 和指定的共表，不须把这些条件再塞回 LM 的原筛。更简单地，若每个 \(L\) 看自己实际数据后只选 \(A^{.1050}\) 个真实 \(h\)，可不管其形状，(1)–(2) 与每级有界软重给 \((G/F) A^{-.0013195+o(1)}\)。这两条不同：.1050 是每级的实际整数 \(h\)，.0500 是跨全匹配的整模类/曲线，每条含所有提升。

### 3. 全部真实记录的 Fourier 二能与一份三钟校准

给一枚辅助素 \(q_*>2\max |k\Delta|\)，\(q_*\asymp 1+GJS\) 以大的固定常数选。对同一匹配、同一原 \(\beta,\epsilon_s\) 定
\[
 T_z(t)=\ell\sum_{L=r_z(\ell)}\sum_{\alpha,k,j,j'}a_\alpha(k,j,j')\,
 C_{\alpha,z}(k(js'-j's))\, e_{q_*}(t k(js'-j's)), \quad t\bmod q_* .
\]
可先依 §2 减任一允许的真实记录子集；只要求这个集合不再随 \(t\) 变。每级同一个 \(h\) 聚源软有界，\(q_*\) 的整个圈上对有号 \(h\) 确切正交。先三角合至多 \(O(S)\) 条真实边在同一 \(t\) 的二范，绝不假定级间中央值独立，得
\[
       \left(q_*^{-1}\sum_{t\bmod q_*}|T_z(t)|^2\right)^{1/2}
       \lesssim \ell S W\lesssim (G/F)(\sqrt S/N) A^{\theta/2}
       \le (G/F)A^{-.0538195+o(1)} .                                     \tag{5}
\]
故真载体上几乎所有单一全局调制都有幂省，但这不说未调制 \(t=0\) 小，也不说任意事后修改两端 \(\beta_s\)。按匹配的两臂确有 \(e_{q_*}(tk j s')e_{q_*}(-tk j's)\)，不是在调整原 \(\beta\) 后复用 LM 的选择。

最后给未调制、已还 \(\ell\) 的整个匹配一个更强的**有号等式**。在每个有向 \(\alpha\) 固定原三钟的全整数盒 \(K_*=O(GJ^2)\) 个格（含正负，零或孔填为原零）。选素 \(P_*>2\max\{K_*,\ell\}\) 且多项式大，分为 \(K_*\) 个等长至一格之差的桶，\(\pi_i=|\mathrm{bucket}_i|/P_*\asymp1/K_*\)。每个 \(z\) 用一对均匀 \(u,v\bmod P_*\)，按 \(n=(L-r_z)/\ell\in[0,\ell)\) 的实地址 \(u+nv\) 选一格 \(i(L)\)。不同 \(L\) 是不同真 \(n\)，两两独立；每级常数个有向分解共享一桶，固定枚举（若不同盒，先补成固定大的同一盒）。两号或约定的固定有限输入可同时选种。由 (2) 而不是 LM 的逐 \(k\) 上包，带**原本不消失的** \(\ell^2\) 与 \(1/\pi_i\)，方差为
\[
 \ell^2\sum_{L=r_z(\ell)}\sum_i
   {|\sum_{\alpha\leadsto L}a_\alpha(i)\,C_{\alpha,z}(h_\alpha(i))|^2\over\pi_i}
        \ \lesssim\ \ell^2 S\,GJ^2 W^2
        \ \lesssim\ (G/F)^2D^2/S .                                      \tag{6}
\]
若先减 §2 曲线须在原三钟表先置零，不能给已放大的后验单格再套一次 (4)。同一个输入可取这些真种子，原 LM(4) 的带号两种余项各等于
\(\ell\sum_{L=r_z(\ell)}\pi_{i(L)}^{-1}\sum_{\alpha\leadsto L}a_\alpha(i(L))C_{\alpha,z}(h_\alpha(i(L)))\)
加 \((G/F)A^{-.0266+o(1)}\)；若同时扣了 §2 的曲线，加回其 (4) 的原余。与 LM(6) 不同，此处只一个**完整** \(k,j,j'\) 而非某 \(k\) 上的全部 \(j,j'\)，且净误差由真实整 \(h\) 二能恢复。.5400 的原 \(\beta\) 未扭，未付值现在是一组带 \(\ell/\pi_i\) 的固定真低谱系数；一份匹配或一次有号选样不能证明其小。

---

## 原未扭低偶正首矩的平方类：真实稀载体第四范、原平方支的整段付款与同匹配乘法余类

固定原偶数 \(A\)，在 FMS（centralfourprimefermisieve 00:52:58.494081Z）无条件 \(.5400\) 的同一 \(X\asymp1,\ CT=B\asymp N^2 S,\ \max(C,T)\le A^{.475}\) 父，包括满 \(G=F,J=H\)。原有界的 \(\beta_s,\epsilon_s\) 及真实实帽事前固定。两臂 \(s=pv,s'=p'v'\) 为原四异有向素，\(L=ss'\)，\(h=k(js'-j's)\ne0\)，\((Ah,L)=1\)。对 MC（centralfourprimematchcarriers 01:14:48.578406Z）§1 同一 \(\alpha=(p,v,p',v')\)、每一真 \(z=\pm1\)，只说其满级、反射偶、两臂同 \(z\)、实 \(|\tau|<.5400\) 与全部互补的未扭中央首矩。不是六素 63/64 的反演。本文不用项目射影大筛。

**不改原 \(\beta\)，甚至无须先抽匹配：**设 \(\operatorname{sf}(n)=\prod_{\operatorname{ord}_p n\ {\rm odd}}p\) 为正整数的平方自由部分。在原全部 \(k,j,j',s,s'\) 上，真 \(\operatorname{sf}(|h|)\le A^{.0500}\) 这整个低偶正有号分支（包括任意大小的真平方）为 \(\ll (G/F)A^{-.00027+o(1)}\)；取 \(.0450\) 则为 \((G/F)A^{-.00278+o(1)}\)。另一个整支 \(0<|h|\le A^{.3500}\) 为 \((G/F)A^{-.00119+o(1)}\)。这些结论对任何原记录子集与有界复系数都成立，但不对每 \(h\) 另选一套形式。可在**同一次** LM(4) 选取 \((\ell,b)\) 时保上述付款（含 \(\ell\) 真逆密度）；不是对任意预定坏 \((\ell,b)\) 的断言。在剩余 \(\operatorname{sf}(|h|)>A^{.0450}\) 上有一个真有号乘法比较：同一个完全积性映射将 \(k\) 与 \(|js'-j's|\) 配在一个陪集内，反密度 \(2^m\asymp A^{.0150}\)。此 \(\ell 2^m\) 加权的同号中央主项没有被支付。

### 1. 真稀输入用 2,4,4，而不是让 \(A^{\theta/2}\) 永远压在所有面积上

记 \(W_0=(G/F)\sqrt S/(N S^2)\)，\(W=A^{\theta/2}W_0,\theta=7/64\)，\(M\) 是 \(|h|\) 的真 dyad，\(M\lesssim M_*:=GJS\)，两端不等时 \(J\) 为较大者。用 MC 的 \(C_{\alpha,z}(h)\)，包含 \(\mathcal N,\sqrt{LB}\) 的真实种子、同一 \(f\) 的 \(\rho_f(-\epsilon A h)\) 和 \(L(1/2,f)\)。先定一个共同几何实模式与原 \(\zeta\)；所用估计均可在原有可积分的包上合回。设某真 \(\alpha\) 在该档的选中记录数为 \(R_\alpha\)，把原系数（或乘任一与具体 \(f\) 无关的 1-有界因子）按 \(h\) 合成 \(x_h\)。固定级，每个非零 \(h\) 先读 \(k\mid |h|\)，再从 \(\Delta=h/k\bmod s\) 读真 \(j\) 后 \(j'\)，故 \(\sup|x_h|\lesssim1\)，支集至多 \(R_\alpha\)。始终有 MC (1) 的 \(W\sqrt{R_\alpha}\)。若 \(M\ge A^{.2500}\)，另有
\[
 \left|\sum_h x_h C_{\alpha,z}(h)\right|
 \lesssim W_0\{\sqrt{R_\alpha}+(M/L)^{1/4}R_\alpha\}.                     \tag{1}
\]

先证所用正谱表。实 \(0<m,n\le X\) 指正整数，\((mn,L)=1\)。对任一这样的输入 \(y_n\)，对真正新族的调和测度（即带 \(|\rho_f(1)|^2/\cosh\pi\tau_f\)）有
\[
 \sum_{\rm new,\ low}^{\rm harm}\left|\sum_n y_n\lambda_f(n)\right|^2
 \lesssim \|y\|_2^2+{\sqrt X\over L}\|y\|_1^2.                            \tag{2}
\]
在**正二次式**上扩为完整级的离散、连续；旧谱用实际 Fourier 系数，并不强说每个旧项等于新 \(\lambda\)。用 [Knightly–Li (7.32)，Theorem 7.14 取辅助 Hecke 算子为1](https://arxiv.org/pdf/1202.0189#page=87) 的同 cusp \(\infty,\infty\) 标准 Kuznetsov；按通常双曲面积规范（Pascadi §3.2 同）其对角常数独立于 \(L\)，模是 \(Lr\)。可取偶 Paley–Wiener 检验 \((t^2+1/4)^2(\sin t/t)^{40}\)；在实谱及所需虚轴有非负权，在本低段有统一正下界。若旧谱存在常残，正频不贡献。Bessel 变换 \(\Phi(x)\ll\min(1,x^{4/5})\)：在实 \(t\) 用 [Poisson 的 \(J_\nu\) 积分](https://dlmf.nist.gov/10.9#E4)，对 \(x\le1\) 将 \(t\) 移至 \(\Im t=-2/5\)，未遇 \(\cosh\pi t\) 极点；积分的 \(e^{\pi|t|}\) 被真实分母抵，检验在条带上有足够多项式降。设 \(T=\sqrt{mn}/L\)。用 Weil 和 \((m,n,Lr)=(m,n,r)\)；每 \(Y\ge1\) 有 \(\sum_{r\le Y}(m,n,r)^{1/2}\ll Y A^{o(1)}\)（写真除数和）。于 \(r<T\) 与 \(r\ge\max(1,T)\) 分档，得各项离对角的总**绝对**上界 \(L^{-1/2}T^{1/2} A^{o(1)}=(mn)^{1/4}A^{o(1)}/L\)，小 \(T\) 用 \(T^{4/5}\le T^{1/2}\)，无限 \(r\) 的 \(\tau(Lr)\) 以任小 \(\varepsilon\) 吸于收敛尾。这是对完整正谱核的几何估计，再对其矩阵的几何部分取绝对；不声称原新谱核每个离对角也服从同界。得 (2)。

照 FS §4 先分 \(h\) 符及同一 Whittaker 紧档，\(\lambda_f(A |h|)=\sum_{b_1|(A,|h|)}\mu(b_1)\lambda_f(A/b_1)\lambda_f(|h|/b_1)\)，诸实 Mellin 模的钟系数仍统一有界、\(f\) 无关。对同一个 \(\mu_f\) 用 Hölder \(2,4,4\)：固定 \(A/b_1\) 的二范软，真未扭中央值的四范仍是 FS §4 的软范。对最后一臂 \(Q_f=\sum_{m\lesssim M/b_1}x_{b_1m}\lambda_f(m)\)，平方本身用好位 Hecke，按 \(\delta\mid(m_1,m_2)\) 在范**外**求三角。给 \(\delta\) 后是 \(\lambda_f(u w)\) 的真乘积序列，\(m_1=\delta u,\ m_2=\delta w\)。置 \(R_\delta=\#\{m:x_{b_1m}\ne0,\delta|m\}\)；\(\sum_\delta R_\delta\lesssim R_\alpha\)。真非零积 \(uw\) 的有序分解只有软多，故新列的二范 \(\lesssim R_\delta\)，一范 \(\lesssim R_\delta^2\)，长度 \(\lesssim(M/(b_1\delta))^2\)，各索引仍与 \(L\) 互素。依 (2)，
\[
 \|Q_f^2\|_{2,\mu}\lesssim\sum_\delta \{R_\delta+
       \sqrt{M/(b_1\delta L)}\,R_\delta^2\}
 \lesssim R_\alpha+\sqrt{M/L}\,R_\alpha^2.
\]
取根，仅此一次。原种子的互补小参 \((1+LB/(AM))^\vartheta\) 和 .540 球增斜率 \(\le .026568\,\vartheta\) 都给**第一个**二范：[Pascadi Lemma G (3.28)](https://arxiv.org/html/2404.04239#S3.SS2) 在 \(n=A/b_1,\ (n,L)=1,\ \mu(\infty)=1/L\) 允许 \(X_A=c L^2 b_1/A\)，真实二范自带 \(X_A^\vartheta\)，其右边 \(1+\sqrt{A/b_1}/L\) 有界。余比 \(\ll A/L^2+B/(LM)\)；\(\log_A(B/L)\le .217548+o(1)\)，大档 \(M\ge A^{.2500}\) 使此余比 \(\ll A^{-.032452+o(1)}\)，足够覆盖球增。并未在最后未加权第四范再取互补权。小 \(M\) 退 MC 原 \(4,4,2\) 的一次 \(W\)，不用此改型。还真实 \(\mathcal N\sqrt{LB}\asymp W_0\) 即 (1)。

### 2. 固定一个真 \(h\) 的全级次数与两份整数付款

固定非零的有号 \(h\)。\(k|h,\ d=(j,j')\mid h/k\)。按 \(Q=\max(|j|,|j'|)\) 分档，写 \((j,j')=d(i,i')\)。定这两个有号系数后，\(i s'-i' s=h/(kd)\) 的整解同一进程，两真实区间 \(s,s'\asymp S\) 内有 \(O(1+Sd/Q)\) 个。其两端真半素排列有界；原素孔仅减人口。合 \((Q/d)^2,\ d|h/k,\ k|h\) 与各 \(Q\le J\)，因 \(J\ll S\)，得 \(O(SJ A^{o(1)})\) 条真实记录。没有额外的 \(G\)。故任何事前公共真实整数目录 \(\mathcal T_M\) 在 \(|h|\asymp M\) 有 \(H_M\) 项时，全部 \(O(S^2)\) 个有向级合计 \(\ll S J H_M A^{o(1)}\) 条记录。可任意挑这些记录的子集。设 \(R=JH_M/S\)，在级上合 (1)（根项一次 Cauchy）和 MC 旧界得真实**原未抽样**绝对包
\[
 (G/F){\sqrt S\over N}
 \begin{cases}
   A^{\theta/2}\sqrt R,& M<A^{.2500},\\
   \sqrt R+(M/L_*)^{1/4}R,&M\ge A^{.2500},
 \end{cases} \qquad L_*\asymp S^2.                                      \tag{3}
\]
这里的绝对是各级真实有号稀输入首矩的上包，不把每个 \(f,h\) 各自取模。允许给每级有界系数择相，因 (1) 在同级对 \(h\)-输入均匀。

\(M_*\lesssim GJS,\ \log_A M_*\le.551222+o(1)\)。对 \(\operatorname{sf}(|h|)\le A^\delta\)，用 \(h=\pm d u^2\) 给 \(H_M\lesssim\sqrt{M A^\delta}\)；取 \(J=H,G=F\) 算上界。记 \(\nu=\log_A N,\ \sigma=\log_A S,\ j_*=\log_A H,\ m_*=\log_A(FHS)\)。大档两项的净指数分别
\[
 -\nu+j_*/2+(m_*+\delta)/4,\qquad
 -\nu+j_*-\sigma+3m_*/4+\delta/2.                                       \tag{4}
\]
十六真角给 \(\delta=.0500\) 时的 \(-.0399235,-.0002855\)；\(\delta=.0450\) 时 \(-.0411735,-.0027855\)。所有小 \(M\le A^{.25}\) 甚至不截平方类，直接用 \(H_M\le O(M)\)，最坏 \(\theta/2+j_*/2+.25/2-\nu=-.0105315\)。同样，对全部 \(|h|\le A^{.3500}\) 的大档，大 \(M\) 两项为 \(-\nu+j_*/2+.3500/2\) 与 \(-\nu+j_*-\sigma+5(.3500)/4\)，最坏 \(-.015219,-.001202\)。这些是原同一平方父内的原未扭中央量；不能按目标 \(A\) 取平均。

### 3. 与 LM 原标量同时的匹配；一张乘法表配真短 \(k\) 与真钟差

在 LM 的 \(3(4)\) 真素池中均匀取 \(\ell\asymp S\)，再均匀取其真非零二次剩余 \(b\)，各号用 \(r_z=zb\)。对每个事前的上述 \(\mathcal T_M\)，获选的真实记录数期望 \(\lesssim J H_M A^{o(1)}\)，因为给 \(\ell\) 后一真 \(L\) 命中机会至多 \(O(1/\ell)\)。正票与 LM(3),(4) 的两份**原全表**有号误差同取；有限多个目录与软多档可付软重。获选有向级数至多 \(O(S)\)，于是乘回 \(\ell\) 后用 (1) 或 MC 重开，(3) 的相同两项还原。此处靠正的人口而非假设中央各项独立；目录可先固定取全部平方核或真实小 \(h\)，不能先选任一与坏 \((\ell,b)\) 适配的公共 \(H_M\) 表以后再取上述命中期望。已选这些目录里的真实子集合仍可任受限。

有进一步的共同选样，无需再把每个有号 \(h\) 单独以 \(O(S)\) 边三角。用 \(u_{L,h,z}\) 表示固定 \(L,h,z\) 合过有界多方向及软多真实三钟的系数，已带 \(\mathcal N\)。MC(1) 给 \(\sum_{L,h}|u_{L,h,z}|^2\lesssim S^2 W^2\)。定 \(h\)，有值的不同 \(L\) 数 \(\ll SJ A^{o(1)}\)。在未抽表上已得 \(\sum_h|\sum_L u_{L,h,z}|^2\lesssim SJ\,S^2 W^2\)。对同一 \((\ell,b)\) 令 \(T_{h,z}=\ell\sum_{L\equiv r_z(\ell)}u_{L,h,z}\)。逐真 \(h\) 展沿 \(L,L'\) 的同一个样本：相同 \(L\) 的两权期望 \(\ll S\)；相异时必须 \(\ell\mid L-L'\ne0\)，整差软多个池素，池大小 \(\gg S/\log S\)，随后至多一个 \(b\)，故放大 \(\ell^2\) 后实际联合期望 \(\ll A^{o(1)}\)。用刚证的定 \(h\) 真实人口而非两边独立，得
\[
 \mathbb E_{\ell,b}\sum_h|T_{h,z}|^2\lesssim (S+SJ)S^2W^2,\qquad
 \left(\sum_h|T_{h,z}|^2\right)^{1/2}
 \lesssim (G/F)A^{\theta/2}{\sqrt J\over N}                              \tag{5}
\]
后一式对同一可取的 \((\ell,b)\)，最坏 \(-.1355315\)。与 LM 原校准、(3)、两号同时，先在共同实帽积分后或其正加权平均中作 Markov；只需事前固定原输入，不许选后改 \(\beta\)。

在 \(\operatorname{sf}(|h|)>A^\delta\)（取 \(\delta=.0450\)）上，同一真平方类 \(d\) 的有号 \(h\) 至多 \(O(\sqrt{M_*/A^\delta})\)。置 \(T_{d,z}^*=\sum_{\operatorname{sf}(|h|)=d}T_{h,z}\)；由 (5) 得
\[
 \left(\sum_d|T_{d,z}^*|^2\right)^{1/2}
    \lesssim (G/F)(M_*/A^\delta)^{1/4}A^{\theta/2}\sqrt J/N
    \le(G/F)A^{-.008986+o(1)} .                                         \tag{6}
\]
若要原生算术测试：对正奇整 \(t\le A^{10}\) 真 Kronecker 符号 \((t/|h|)\)，两不同平方类的乘积在 \(8\,\operatorname{rad}(|hh'|)\) 的完整奇数样本上均值为零。真正相差奇估值的一素，若是奇素，其非主角色乘其余平方的单位门仍零；若只差2，奇数在四个奇类中 \((t/2)\) 平均零。即使同类内非单位使符号是0，也只以该类的 \(\sum_h|T_{h,z}|\) 上包；(6) 正是由这个绝对类范界得到的。有限箱的真实 CRT 周期误差 \(\ll M_*^2/A^{10}\) 乘 \((\sum_h |T_{h,z}|)^2\)，用 (5) 及 \(\#h\ll M_*\) 远小。于是相应调制在这个真整样本的均方根也达 (6)，不是把缺单位的 \((t/|h|)=0\) 行当作应有正半份。

**无零位的可校准版本。** 为每个 \(p\le M_*\) 赋一向量 \(v_p\in\mathbb F_{2^a}\)，其中 \(2^a>4(1+M_*)^2\) 的最小2幂；可使 \(B(d)=\sum_{p|d}v_p\) 在所有正平方自由 \(d\le M_*\)（包括1）上互异。证：先把有限个 \(v_p\) 各均匀独立，两不同 \(d\) 的差含只出现一次的素，故碰撞率 \(2^{-a}\)；所有对的 union 小于1，固定一组好向量即可。它只依高度，可在真实输入前固定；没有把这些素的总积说成多项式。剩余 \(d>1\) 均有 \(B(d)\ne0\)。取两均匀域元 \(u,v\)，以及固定的 \(m\)-位满射线性投影 \(\pi:\mathbb F_{2^a}\to\mathbb F_2^m\)，\(2^m\asymp A^{.0150}\)（可取不超过 \(A^{.0150}\) 的最大2幂，若 \(M_*\) 很小以零档或 \(m\le a\)，真高类为空或换 \(a\ge m\)）。定义
\(\Xi(n)=\pi(u B(\operatorname{sf}(|n|))+v B(\operatorname{sf}(|n|))^2)\)。
在所用非零整数的乘法上是加性（即各位取 \((-1)^{\Xi_i(n)}\) 都完全积性，给更大素任意延拓）；对两个不同非零 \(X=B(d),Y=B(d')\)，矩阵两行 \((X,X^2),(Y,Y^2)\) 的行列式 \(XY(Y-X)\ne0\)，所以两个真类的像均匀且两两独立。这样选好的固定系数表外，实际随机种子仅**两个**多项式长域地址。固定 \(\omega\in\mathbb F_2^m\) 后，只保
\[
       \Xi(k)+\Xi(|js'-j's|)=\omega,\qquad \operatorname{sf}(|h|)>A^{.0450}.
                                                                            \tag{7}
\]
先付掉整个小平方类而不让新反密度乘它。在余表，同样本的估计器 \(2^m\sum_{d:\Xi(d)=\omega} T_{d,z}^*\) 期望为原和、方差 \((2^m-1)\sum_d|T_{d,z}^*|^2\)，两号可同时取。还原 (6) 及 (3)：原 \(V_z\) 与
\(\ell\,2^m\sum_{L\equiv zb(\ell),\ (7)} a_\alpha(k,j,j')C_{\alpha,z}(h)\)
的差可守 \((G/F)A^{-.00147+o(1)}\)。这次保留的是**同一全局乘法表**的 \(k\) 与原半素两端差；不是每个级事后发明一个符号，也不是实际 Dirichlet 中央 \(L\) 值已变成扭值，或任取一张匹配便省去 \(\ell\,2^m\)。原 ordinary 高平方自由部分、未调制低偶正残项及冻结命题均未闭合。

---

## I‑56 两个混标的真半素 CRT 整页：固定原 A，两个有限素相一起保留，另一臂完全不剪

源是 #551 §1 引用 #517(3) 的同一个真八异 Fermi 有号父。只在原平衡物理整带 \(v=R,\lambda=|l|\asymp S\)，对 (1576′),(1577′) 的两种混标分别估计。这里的“整半素页”是**实际复合模 \(Uv\) 的 CRT 页**，不是在 (1600′) 的四个 Farey 相中任指定两个保相。在一端 \(U=p x,\ D=P y,\ B=UD=ud\asymp M=N^2\)，\(p,P\) 为真实大素，\(x,y\) 为真实小素。以不混淆素与尺度的 \(\mathsf U,\mathsf D,\mathsf P,\mathsf X,\mathsf P',\mathsf Y\) 表示各自本档大小，\(\mathsf U\asymp\mathsf P\mathsf X,\ \mathsf D\asymp\mathsf P'\mathsf Y\)。\(u,d\asymp N,\ 0\ne u-d=g\ell,\ |\ell|\lesssim N/F,\ g\asymp G\le F\)。允许整体反号、对调两个原端；同向时 \(u=px,d=P y\)，交叉时 \(u=p y,d=P x\)。后者通常没有 \(g|U-D\)。

沿 (1631′)–(1638′) 的**同一**真行对，保留所有原实参数 \((\eta,z)\)、系数、颜色、真实整非零的 \(k\) 钟及 (1577′) 允许的各自除数权；\(s|g,\ h=(g/s)k,\ 0<|k|\lesssim sJ\)。全源记 \(F\)，在 \((B,w)=(B,h)=1,\ w=v\lambda\) 上的未校准真源记 \(F_*\)。这是上稿 §4 的 \(F_*\)，不是已乘四个校准因子的 \(F_{\rm pr}\)。\(1_{(v,\lambda)=1}\) 保留。对原 (1615′) 的有号双线性型与同归一正二能 \(\mathcal B,\mathcal H\)，已有 \(\|F-F_*\|_{\mathcal H}=\sqrt{\mathcal H(F-F_*)}\lesssim A^{-.075140/2+o(1)}\)，\(\mathcal H(F')\lesssim (G')^2/F\le F\)；这里只从 (1635′),(1638′) 恢复未校准 \(F_*\)。原八异在有号父内先作固定概率着色，随后真平方内不另裁交叉边。原范围：
\(\mathsf U,\mathsf D,N\in A^{[.40990,.41010]+o(1)},\ \mathsf P,\mathsf P'\in A^{[.25995,.26005]+o(1)},\ \mathsf X,\mathsf Y\in A^{[.14995,.15005]+o(1)},\
S\in A^{[.199815,.200060]+o(1)},\ F\lesssim A^{.047760},\ J\lesssim A^{.172660},\ AFJ\lesssim MS^2\)；\((A,B)=1\)。

### 1. 实际可扣的物理端

在这张单位表上，确有 \((U,v)=1\)，原有限核逐项为
\[
 e_{Uv}\!\left(\frac{\epsilon Ah}{D\lambda}\right)
   =X_U(h,w)\,Y_v(h,\lambda),\qquad
 X_U=e_U\!\left(\frac{\epsilon Ah}{D w}\right),\quad
 Y_v=e_v\!\left(\frac{\epsilon Ah}{B\lambda}\right).                   \tag{1639′}
\]
有限分式读真逆。令 \(T_U\) 在 \(F_*\) 中只把 \(Y_v\) 改为 1：两处 \(p,x\) 仍都是原完整相。真列振幅
\(s^{-1}b_{i,s} f_i(k/(sJ))e(Ah\eta z/(B S^2))\)
保持不动，包括 (1577′) 由原 \((g,n_{\rm dual})\) 得的复除数权；这些权可依真记录、\(A,\eta,z\)，除 \(f_i\) 与所示调制不看 \(k\)，不看 \(v,\lambda\)。实际 \(|W_{v,\lambda}|\le W^*(\eta,z)\)。本稿证明
\[
 \mathcal H(T_U)\lesssim
 \begin{cases} A^{-.054310+o(1)},&u,d=U,D\text{（或整体对调）},\\
 A^{-.056149+o(1)},&u=p y,\ d=P x\text{（或整体对调）}.
 \end{cases}                                                           \tag{1640′}
\]
因此任一端这份真两素整波与**全部未切对端 \(F'\)** 的混交各 \(\lesssim A^{-.003275+o(1)}\)，交叉向单独可取 \(-.004194\)。若同时将两端均替换为 \(F_*-T_U\)，原 \(\mathcal B(F,F')\) 和新有号型只差 \(\lesssim A^{-.003275+o(1)}\)；用原对端 (1617′) 及两端各自已付根差，不在裁后复用任意正范。准确的未付两端核是 \(X_U(Y_v-1)\) 与对端共轭，同一 \(v,\lambda,\eta,z\)，不是两个独立模的平均。

### 2. 真实有限页的大筛，以及两种原几何

给真单位 \(a,w(U)\)，定义本原化核
\[
 C_U(a,w)=\prod_{\rho|U}1_{\rho\nmid w}
 \left\{e_\rho\!\left(\frac{a}{(U/\rho)w}\right)+\frac1{\rho-1}\right\}.
\]
单位以外延零（输入 \(a\) 也延零）。在 \(w\) 的各处全加性均值均为 0，故其 Fourier 格只有本原分母 \(U\)。对计数范输入 \(\gamma_a\)，
\[
 {1\over U}\sum_{w(U)}\left|\sum_{a(U)}\gamma_a C_U(a,w)\right|^2
 \le\sum_a|\gamma_a|^2.                                                  \tag{1641′}
\]
确每一素是归一加性变换、删非单位、单位取逆置换，再扣单位均值的真正交投影；张量两份。输入在任一素取单位主乘性角色时相应之和也为 0。未校准的 \(X_U\) 与 \(C_U\) 的三份低导子差在 §4 另付。

在整数 \(w\asymp S^2\) 上，逐点真实 \(w=v\lambda\) 的原像除数软多；原帽只在正范中以 \(W^*\) 上包。各 \(U\asymp\mathsf U\) 的本原加性频（包括同 \(U\) 的异分子）真距 \(\gg\mathsf U^{-2}\)，因此整数大筛费用 \(S^2+\mathsf U^2\)，右端用 (1641′)。\(U\) 的两素有向分拆软多。必须处理的门 \((D,w)=1\) 等于 \(y\nmid w\)，因原 \(P>\max(v,\lambda)\)。在真正物理输出将其写 \(1-1_{y|w}\)，在强制项的正平方先以 \(y|w\) 的软多真标签 Cauchy，然后对每个固定 \(y\) 放宽 \(w\) 至整数区间，不在人工区间引进 \(P|w\) 的门。分栏后的正占位 \(\sum_y\sum_a N_y(a)^2\le\sum_aN(a)^2\)。本段以及下文 \(x\nmid w\) 由 \(C_U\) 自带。

**同向。** 固定 \(\eta,z\)。对每个 \(U\) 将原系数 \(1/s\) 依输入 \(a=\epsilon A(g/s)k/D(U)\) 累加。绝对二能只计相等 \(a\) 的真实两条列。此处 \(D=U\pm g\ell\)，故
\(U|k_1s_2\ell_2-k_2s_1\ell_1\)；\(s_i,\ell_i\) 在 \(U\) 各单位，整体方向提前分开。非零先给 \(g_i,s_i|g_i,k_i,\ell_i\)，从非零差读 \(U\)，再 \(D_i=U\pm g_i\ell_i\)；所有素及记录只软重。字面零则先给 \(U,g_i,s_i\)，给 \(k_1,\ell_2\) 后另一整非零积的原像仅除数软多，或交换两边；本档最多 \(\min(s_1,s_2)J N/F\) 对。因此
\[
 \sum_{U,a}N(a)^2\lesssim (G JN/F)^2+N^2G^2J/F                       \tag{1642′}
\]
（此处 \(N(a)\) 是含 \(1/s\) 的正库）。这份正计数可丢 \(y|k\) 或别的原列条件，故本端没有假定振幅的相位。乘 \((S^2+\mathsf U^2)/(M^2S^2)\)，此方向 \(\mathsf U\asymp\mathsf D\asymp N\) 由原 \(u,d\) 的实际尺度，得 \(J^2/S^2+FJ/S^2\)。\(\int W^*\lesssim1\)。

**交叉，先不放 \(k\) 入占位。** 固定整数 \(s\)。对每个 \(U=p x\)，记 \(N_s(U,r)\) 为全部真实 \(g,D\)（及原软重）在 \(r=(g/s)\bar D(U)\) 之人数，\(s|g\)。证明
\[
          E_s:=\sum_{U,r}N_s(U,r)^2
                  \lesssim (\mathsf D^2+M)/s.                            \tag{1643′}
\]
等 \(r\) 时，记 \(g_1/s=d_0 a,\ g_2/s=d_0 b,\ (a,b)=1\)。因此对 \(D_i=P_i y_i\) 有 \(aD_2-bD_1=k_0 p x,\ |k_0|\ll F\mathsf D/(s\mathsf U)\)。字面零强制 \(a=b=1,\ D_1=D_2,\ g_1=g_2\)，因为 \(D_i\) 的两因子均大于 \(F\)。固定 \(u,d\) 后 \(g\) 只是非零 \(u-d\) 的除数；又 \(d\equiv u(s)\) 在原长 \(N\) 内，故此支 \(\lesssim M/s\)，没有从零的次要碰撞差读素。

若 \(k_0\ne0\)，\((ab,k_0)=1,\ |k_0|\ll\min(x,y_1,y_2)\)，且 \(y_i\ne x\)；公有的 \(D_i\) 真因子不可能整除 \(k_0 p x\)。写回真正原差 \(p y_i-xP_i\ne0\)，其整除关系是 \(s a\mid p y_1-xP_1,\ s b\mid p y_2-xP_2\)。故
\[
 a y_2(p y_2-xP_2)-b y_1(p y_1-xP_1)
  =p(a y_2^2-b y_1^2-k_0 x^2),\qquad
 s a b\mid a y_2^2-b y_1^2-k_0x^2.                                    \tag{1644′}
\]
这是模整个 \(sab\)，包括 \(s\) 与 \(a b\) 重合的素幂；没有用两侧的公因子 \(d_0\) 赚第二份。\(sab\le F^2/s\ll\mathsf Y\)，而 \(x,y_i,p\) 在 \(sab\) 上单位。对其每个素幂，在 \(a,b\) 中择为单位的一个；给另一 \(y\)，所解的单位平方根至多 2 个（2 的幂至多 4）。故全部 \(y_1,y_2(\bmod sab)\) 至多 \((sab)^{1+o(1)}\)，其真实长盒给 \(\lesssim \mathsf Y^2/(sab)\)。现 \(a y_2 P_2\equiv b y_1 P_1\bmod |k_0|x\)，\(a y_2\) 是该模真单位，\(|k_0|x\ll A^{.1981+o(1)}\ll\mathsf P'\)（含 \(\mathsf D/\mathsf U\) 的最坏 .0002）。因此两真实大素 \(P_1,P_2\) 的候选整数至多 \(\lesssim(\mathsf P')^2/(|k_0|x)\)，而 \(p=(aD_2-bD_1)/(k_0x)\) 已定。最后 \(d_0\) 只从复原的真非零原差 \(p y_1-xP_1\) 读约数；任何不合门的样本弃去。这在给定 \(a,b,k_0,x\) 后才进行。合 \(\sum_x1/x\)、\(\sum_{a,b,k_0}1/(ab|k_0|)\) 皆软，非零支 \(\lesssim\mathsf D^2/s\)，证 (1643′)。没有对单独一个素余类假用等分布。

### 3. 保真实整钟的交叉向：两个本原乘性分量，一次二阶 Burgess

在 \(C_U\) 的输入对 \(k(U)\) 做乘卷积。固定 \(U,s\)，记录系数在相同 \(r\) 内合，若 \(k\) 为全整区间 \(I\)，其与 \(\sum_{k\in I,(k,U)=1}\delta_k\) 的群卷积在乘性 Fourier 上是乘 \(\sum_{k\in I}\chi(k)\) 或其共轭。因为 (1641′) 的两处主乘谱都为零，只需两处皆非主、因而导子恰为 \(U\) 的 \(\chi\)。这一步须先保真 \(k\) 的整窗口，不能对任意按 \(k\) 指定的复角使用。引用现成 [D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, (1)](https://arxiv.org/pdf/1203.5219#page=1) 的 \(r=2\)：在此平方自由模上的任一这种角色有
\[
 \sup_{|I|\le C sJ}\left|\sum_{k\in I}\chi(k)\right|
                  \lesssim(sJ)^{1/2}\mathsf U^{3/16}.                   \tag{1645′}
\]
小窗亦可直接取平凡界，无需下限；单位外定零。完整帽 \(f_i(k/(sJ))e(A gJ\,\eta z\, k/(sJ B S^2))\) 按 \(t=k/(sJ)\) 的一阶分部写成共同整区间截止的积分，记录系数的模 \(\lesssim (1+|z|)A^{o(1)}\)，因 \(AgJ/(B S^2)\lesssim1\)，且原帽有共用紧支、正规一阶导；正、负两窗各自处理。这样依记录的整个真相只进 \(\gamma_r\)，在 (1641′),(1643′) 先用绝对重数控其二能，并未让有号 \(k\) 长和变成各列不同的任意串。

\(h\perp B\) 中 \(p,P>|k|\)，\(x\nmid k\) 是该乘卷积上的单位孔。余 \(y\nmid k\) 按 \(1-1_{y|k}\) 展开。在 \(y|k\) 的项先固定真实 \(y\)，以 \(k=y k_0\) 并保原 \(k/(sJ)\) 窗，\(y\perp U\) 只成群的单位移位，(1645′) 的长度改成 \(O(sJ/y)\)。非零点有时才计，负或正高度短于一个整点不会另付一物理条。Minkowski 后
\(\sum_{y\sim\mathsf Y} y^{-1/2} E_{s,y}^{1/2}\le(\sum_{y\sim\mathsf Y}y^{-1})^{1/2} E_s^{1/2}\)，其中 \(E_{s,y}\) 是按同一 \(y\) 分栏的平方。若兼有 \(y|w\)，对各 \(y\) 的正范可直接放回所有 \(w\) 而维持上式。若只有 \(y|w\) 没有 \(y|k\)，则用 §2 的逐真 \(w\) 软多除数而非取此三角和。所有补项在原物理门上先恒等展开，不能用正性直接删去 \(D\) 的列行联合门。

由 (1641′)–(1645′)，在同一个实点，各 \(s\) 的真平方根范上界在公共因子外为
\(s^{-1}(sJ)^{1/2}\mathsf U^{3/16}E_s^{1/2}\)，所以 \(s\le F\) 真合只 \(\sum_s1/s\)，非 \(\sqrt F\) 或 \(F\) 的遗漏。还回原 \(z\) 和两张实帽，(1533′) 证明中的**原**径包给
\(\int(1+|z|)^2 W^*(\eta,z)\,dz\,d\eta/\eta\lesssim A^{\mu_2+o(1)},\
\mu_2=.170(\sqrt{26}-5)<.016834\)。
确大 \(|z|\) 的包是 \(|z|^{-1}\exp[-5(T-\sqrt{T^2-\min(T,(2\log(2+|z|)-O(1))_+)^2})]\)（软多项式，\(T=.170\log A\)，且有真径支 \(2\log(2+|z|)\lesssim T+O(1)\)）。改 \(t=2\log(2+|z|)-O(1)\) 积分，只极大化 \(t-5(T-\sqrt{T^2-t^2})\)。小实区以原零阶包。故
\[
 \mathcal H(T_{U,{\rm prim}})
 \lesssim A^{\mu_2+o(1)}
 \frac{(S^2+\mathsf U^2)(\mathsf D^2+M)}{M^2}\,
            {J\,\mathsf U^{3/8}\over S^2}
 \lesssim A^{-.056149+o(1)}.                                             \tag{1646′}
\]
确实保 \(1+\mathsf U/\mathsf D\le A^{.000200+o(1)}\)。最坏独立角的指数为 \(.170(\sqrt{26}-5)+.000200+.172660+(3/8).410100-2(.199815)=-.0561491826\ldots\)。

### 4. 原整页包含的两个低导子及真实剩余

须从 \(C_U\) 回到物理未校准 \(X_U\)。单位输入及 \(w\) 上逐处展开 \(e_\rho=C_\rho-1/(\rho-1)\)。若带 \(1/(p-1)\)，真每记录的 \(1/s\) 加权整钟一范 \(\lesssim J\)、总 \(MG/F\)，本臂点态除 \(M\) 后 \(\lesssim J/\mathsf P\le A^{-.08729+o(1)}\)，连两处均常也在此。若只带 \(1/(x-1)\)，余下是 \(p\) 处已居中的真完整波。先固定 \(x\)。在每个 \(p\) 的真实非零输入 \(r=\epsilon A(g/s)k/(x D)(p)\) 分栏；对 \(p,x\) 固定后全部绝对带权人口 \(\lesssim J\mathsf D\)，因为给真 \(D\) 后 \(g\) 是非零 \(u-d\) 的除数。同 \(r\) 按 \(g,s|g,k\) 先给，\(D\) 在 \(p\) 的一类，长度 \(\mathsf D\) 且 \(\mathsf D>\mathsf P\)，故每个 \(r\) 总带权人口 \(\lesssim G J\mathsf D/\mathsf P\)。这里不把 \(g|u-d\) 换成 \(g|U-D\)。于是所有 \(p,r\) 的总二能 \(\lesssim GJ^2\mathsf D^2\)。按原 \(w,y\) 门作 §2 的正分栏；\(y\nmid k\) 是固定列门能留，\(x\nmid w\) 是此处固定 \(x\) 的行门。\(p\) 的本原加性页可用距 \(\gg\mathsf P^{-2}\) 的大筛，最后 \(\sum_x(x-1)^{-1}\lesssim A^{o(1)}\) 在平方根范合，所得正二能
\[
 \lesssim {(S^2+\mathsf P^2)GJ^2\mathsf D^2\over M^2S^2}
 \lesssim {GJ^2\over \mathsf X^2 S^2}
 \lesssim A^{-.306450+o(1)}.                                            \tag{1647′}
\]
两低导子都严优于 (1640′)。未在格换到长 \(w\) 后再给 \(p'\) 增不存在的物理孔。以上所有阶段都允许另一臂有全 \(v,\lambda\) 与 \(g',\ell',k'\) 的原符号，不依赖对端经过 Haar 取均、更不借一个目标集的平均所得结论。

如单独使用相反真实端，(1632′) 一起交换 \(U,D\) 及 \(v,\lambda\) 并换有限号；实 \(e(\epsilon Ah/(Bw))\) 不能删。它在 \(S^2/w\) 和 \(k/(sJ)\) 的紧盒上、参数 \(\epsilon AgJ/(B S^2)\lesssim A^{o(1)}\)，按 (1562′) 的紧 Fourier 分离（用任意固定足够阶的分部，连 \(k/(sJ)\) 的一阶导也可和）。其余真 \(z\) 调制仍只收 (1646′) 的一份矩。因此另端的对称 CRT 页含这份真实实波时也有同一比较。两个表示只在各自的实际全核恒等，不据此将两种余核的相交再判作小。尤其 \(X_U(Y_v-1)\) 的完整两臂估计、以及 (1623′) 对一般两处 Farey 相同时作远差的原 TT*，均不由本稿自动导出。

---

## I‑56 固定 A 的两个混标：本臂两处 U 整相和真正最高导子 v 的共同短乘积

在 (1576′),(1577′),(1638′),(1639′) 的同一原八异平衡 Fermi 父。此处按真 v 取角色，不是假定 v 为素、固定 A 后在模 v 的点以 Haar 替代、或在截过 χ 的另一父直接相交。U=p x、D=P y，B=UD∼M=N²，所有四枚真素、两臂共同的 v=R、λ=|l|∼S 及 η,z_F、原有界系数都如 (1639′)。始终是实际 u−d=gℓ≠0，每臂的 s|g、h=(g/s)k、0<|k|≲sJ 和真 1/s 要保。原始两大素条件、g 的可选除数币均如 (1577′)。使用上稿的未校准 F_*，即 (B,w)=(B,h)=1，w=vλ，且保持原 (v,λ)=1；恢复原未剪对臂只使用 (1617′)。八异在原有号父先以固定概率独立着色。

### 1. 真实非主谐波，允许的最大值和原系数

给一个 v≥2 的本原乘性角色 χ（合 v 未必有此角色，空取0）。在原 F_* 的每一记录，保真完整 X_U=e_U(εAh/(Dw))，把 Y_v=e_v(εAh/(Bλ)) 替换为
\[
 \frac{\tau_v(\bar\chi)}{\phi(v)}
       \chi\big(\epsilon A(g/s)\big)\bar\chi(B)\chi(k)\bar\chi(\lambda).
                                                               \tag{1648′}
\]
这是对真正单位乘子 a↦e_v(a εAh/(Bλ)) 的本原 χ Fourier 系数回原 a=1，χ 延零，\(|\tau|=\sqrt v\)。若 (A(g/s)k,v)>1，本原分量严格等于零，不能反除；也不因 v 有平方因子删实际行。换一个 primitive χ 改的只是此一确切系数，未改变 U 处的整页。保留原全部 \(s^{-1}b_{i,s}f_i(k/(sJ))e(Ah\eta z_F/(BS^2))\) 及几何权。记所得端为 T(v,χ;λ,η,z_F)。在外积分用原包 \(W^*\ge|W_{v,\lambda}|\) 时，有
\[
 {1\over M^2S^2}\int W^*
       \sum_{v\asymp S}\max_{\chi^*(v)}
       \sum_{\lambda\asymp S,\ (\lambda,v)=1}
       |T(v,\chi;\lambda,\eta,z_F)|^2
 \lesssim
 \begin{cases}
       A^{-.054310+o(1)},& (u,d)=(U,D)\ {\rm 或互换},\\
       A^{-.089833+o(1)},& (u,d)=(p y,P x)\ {\rm 或互换}.
 \end{cases}                                                     \tag{1649′}
\]
最大在每个真 v 与共同实点取，不对每个 \(\lambda,U,D,g,k\) 分别挑一个角色。χ 是模 v 的整本原角色，非较低导子的诱导，也不是 (1614′) 输出的 U 角色。若每真 v 的名单在同一实点对所有 λ 共用，左侧允许逐 (v,λ,η,z_F,χ) 的有界外乘相：由三角与 (1649′)，L 个角色的端平方最多乘 L²。因此一端保整 U 和任一这样的满导子 v 波、另一端取**完全未剪原四素和**，同向 \(\lesssim A^{-.003275+o(1)}\)，交叉 \(\lesssim A^{-.0210365+o(1)}\)。同向 \(L\le A^{.0020}\) 或交叉 \(L\le A^{.0200}\) 时仍严格省幂。特别对每个固定正整数 b，可保所有满足 \(\chi^b=\omega_v\) 的确切满导子角色，\(\omega_v\) 可随真实 v 后选；一个素幂的单位群在该方程上至多 O_b(1) 根，故软多。含实际所有实本原角色的整和。选本原波可对 \(X_U(Y_v-1)\) 做，因 v≫1 的本原 χ 非主。同一比较留两臂各减 T 只要开成三个线性/双误差，不把已裁残项另当 (1617′) 的原父。

### 2. 未求 k 的真实混向整组人口：不同 s 的交不再按 \(\sqrt F\) 合

对一个 dyad \(s\asymp L_0\le CF\) 置 \(K=L_0 J\)。一列现在是整记录 \(\gamma=(U,D,g,\ell,s)\)，还没取 k；其 \(r_\gamma=(g/s)\bar D(U)\) 为单位。对交叉 \(u=p y,d=P x\)，记 \(N(U,r)\) 为这个 **s 整档** 的带标号人数，暂不加 \(1/s\)。有
\[
                   \sum_{U,r}N(U,r)^2\lesssim \mathsf D^2+M.             \tag{1650′}
\]
其中 \(\mathsf D\) 是 D 的 dyad 尺寸，\(\mathsf U\) 同理。不能将 (1643′) 对固定 s 的结论直接用于这交。令碰撞两列的 \((g_1/s_1,g_2/s_2)=d_0(a,b)\)，\((a,b)=1\)，则 \(aD_2-bD_1=k_0p x,\ |k_0|\lesssim(F/L_0)\mathsf D/\mathsf U\)。字面零时因真 D_i 两素均大于 F，必 a=b=1,D₁=D₂，固定 U,D 后任何两个真 g 都只是非零 \(p y-xP\) 的除数，s₁,s₂ 随之软多；总 \(\lesssim M\)。非零时用 \(a|p y_1-xP_1,\ b|p y_2-xP_2\)，只推出 \(ab|a y_2^2-b y_1^2-k_0 x^2\)，**不再推出包含共同 s**。\(ab\ll F^2\ll\mathsf Y\)，每个素幂的一个系数是单位，所解的 y_i 是单位；两实小素盒的整数容量 \(\lesssim \mathsf Y^2/(ab)\)。再按 \(|k_0|x\ll\mathsf P'\) 和 \((a y_2,|k_0|x)=1\) 得 \(\lesssim{\mathsf P'}^2/(|k_0|x)\) 对整大素 \(P_1,P_2\)；p 由字面等已定。此时两个真实非零 \(p y_i-xP_i\) 各只给软多个 \(g_i,s_i\)（含 d₀），不能用虚构的 \(U-D_i\)。合 \(a,b,k_0,x\) 的倒数和均软，得 (1650′)。这里可任意预先按记录分出不交栏，所有栏内的同 r 正平方之和不超过原 \(\sum N^2\)。全组内 \(1/s\) 仍在记录权，按 \(\ll1/L_0\) 上包。

### 3. 一个移动导子的真十次矩，先固定共同 U 模再扩 v 的本原谱

对任一 \(U\asymp\mathsf U,\ K_1\gtrsim1\) 及一个公共的复序列 \(|c_k|\le1\)、\({\rm supp}\,c\subset[-C K_1,C K_1]\setminus\{0\}\)，有（空支持时为0）
\[
 {1\over S}\sum_{\substack{v\asymp S\\(U,v)=1}}
 \max_{\substack{\psi(U)\\ \chi^*(v)}}\!
   \left|\sum_k c_k\psi(k)\chi(k)\right|^2
 \lesssim K_1\{\mathsf U S+K_1^5/S\}^{1/5}.                            \tag{1651′}
\]
正负整钟先分开。将和的五次幂写成真整数乘积 \(n=k_1\cdots k_5\)，系数 b_n 的二范平方 \(\lesssim K_1^5\)，因为每个非零 n 只有软多有序分拆。n 的尺度至 \(O(K_1^5)\)。在正十次矩上，把 ψ 的最大扩为 U 的所有角色、χ 的最大扩为 v 的所有本原角色（相同 ψ,χ 先给五份，未在各份按 k 换）。首先合 ψ，只留 \(n=n_0+U j\) 的同一单位进程，付 φ(U)。每一进程的真实长度 \(\ll1+K_1^5/U\)。对每个 \(v\perp U\)，以 \(|\tau(\bar\chi)|=\sqrt v\) 将进程的 χ 和换为单位 a 上的 \(\bar\chi(a)e_v(a n_0)\sum_j b_{n_0+Uj} e_v(a Uj)\) 除以该 Gauss 和；在这个正平方才把本原 χ 扩到全角色，χ 正交给 \(\phi(v)/v\le1\) 倍所有本原 a 的平方，\(e_v(a n_0)\) 消失。在 v 变化时，\(a\mapsto aU(v)\) 对每 v 是单位置换，所有异既约分数距 \(\gg S^{-2}\)。经典加性大筛（例如 [E. Kowalski, harmonic large sieve](https://people.math.ethz.ch/~kowalski/two-remarks-large-sieve.pdf#page=1)）仅费 \(1+K_1^5/U+S^2\)。合原 \(n_0\) 真二能，除 S 给十次矩均值 \(\lesssim K_1^5(\mathsf U S+K_1^5/S)\)，一次 Hölder 即 (1651′)。允许共同 \(c_k\) 带任意实频和任一共同前缀；它不能随 v 改。整个论证只用原有短乘积与加性大筛，不以混导子 \(Uv\) 的点态 Burgess 为前提。

固定 \(v,\chi_v,\eta,z_F\)。先用 C_U 的两处原中心化核 (1641′) 替 X_U；其后三个低 U 导子在 §4 归还。χ_v(λ) 是对该 v 全部输入共有的同一外乘子；Gauss 幅平方 \(\lesssim1/S\)。在固定 v 上，用整数 \(\lambda\asymp S\) 作 (1641′) 的加性大筛：\(w=v\lambda\) 使真 v 在 U 上置换全部本原频，不跨 v 假用同一列；费用 \(S+\mathsf U^2\)。所余每 U 的输入是单位群上的卷积，记录 \(r_\gamma\) 的权带 \(\chi_v(\epsilon A(g/s))\bar\chi_v(B)\) 和真 \(1/s\)；k 侧保 \(\chi_v(k)\)。在 U 的乘性 Fourier 后，卷积范乘 \(\max_{\psi(U)}|\sum c_k\chi_v(k)\psi(k)|\)，不丢 χ_v(k) 的实际共享性。记录权的平方和在聚合的 r 表先由 \(\sum_r N(U,r)^2/L_0^2\) 上包，才使其不再随 v 变化；每个真 U 各在 (1651′) 外固定。

具体原调制在共同 \(k/K\) 的频为 \(c_i^*=A(g/s)K\,\eta z_F/(B S^2)\)，其范围 \(O((1+|z_F|)A^{o(1)})\)。先按 \(m=\lfloor c_i^*\rfloor\) 分记录，整数频 \(e(mk/K)\) 留在 (1651′) 的共同 \(c_k\) 里。其余 \(f_i(k/(sJ))e((c_i^*-m)k/K)\) 在共同紧支 k/K 的变差统一有界（\(s/L_0\asymp1\)），分部写成对公共截止点的有限区间积分，先在此积分下用同一 \(c_k\)，用 Minkowski 回收。故定实点完整平方仅付桶数 \(O((1+|z_F|)A^{o(1)})\)，因为 \(\sum_m\sum_r N_m(U,r)^2\le\sum_r N(U,r)^2\)。\(m\) 的选择从不看 v 和 λ。再积分只要 (1616′)/(1646′) 原 \(\int(1+|z_F|)W^*\lesssim A^{.004240+o(1)}\)。

原 \(U\perp v,\ B\perp v\lambda,\ h\perp B\) 必须在物理表检查：p,P 大过 v,λ 及全部非零 |k|，\(x|k\) 自动被 U 本原输入/χ_U 延零；\(y|v\) 在 \(\chi_v(B)\) 处真零，不作等分布。\(x|\lambda\) 被 C_U 的单位输出排除。\(y|\lambda\) 的强制误差在正平方按 \(\lambda\) 的真素因子分 y（软多）后对每个固定 y 才放宽输出，平方能源 \(\sum_y E_y\le E\)，其中 \(E=\sum_{U,r}N^2\)。\(y|k\) 的强制误差用 \(k=y k_0\)，只在有非零真点时另取 \(K_1=K/y\)，\(\chi_v(y)\) 或真零或为记录常因，y 在 U 单位。分离共币后实际 \(r_\gamma\mapsto yr_\gamma\) 只在固定 y 因子内作单位置换。回各 y 的根范：由 (1651′) 开平方的两个项分别有 \(1/\sqrt y\) 及 \(1/y\)（展开 \(K_1^{1/2}(\mathsf U S+K_1^5/S)^{1/10}\)）；\(\sum_{y\sim\mathsf Y}y^{-1/2}\sqrt{E_y}\le(\sum_y1/y)^{1/2}\sqrt E\)。\(y|k,\ y|\lambda\) 联合时同样或更好。所有门的展开先在原表上作，未把联合列行门从有号和擅删。

于是单 \(L_0\) 档对 (1649′) 左侧至多
\[
 A^{.004240+o(1)}
 { (S+\mathsf U^2)(\mathsf D^2+M)\over M^2 S^2 L_0^2}
       \left\{K(\mathsf U S)^{1/5}+K^2 S^{-1/5}\right\}.               \tag{1652′}
\]
\(1/S\) 来自 (1648′) 真 Gauss 平方，抵 (1651′) 外部真 v 的 S，未用“每个 v 在 λ 上独立平均”的替身。\(L_0\) 各 dyad 的根范仅软多个，\(K=L_0J\)。因 \(\mathsf U/\mathsf D\le A^{.000200+o(1)}\) 和 (1639′) 原独立角，第一、二项各不超过 \(A^{-.100498+o(1)}\)、\(A^{-.089833+o(1)}\)。第二项不再损 F，这正是 §2 先合不同 s 的用途。

### 4. 另一个真取向、低 U 导子与一般有号残项

同向 \(u=U,d=D\) 时无须 (1651′)：定每个 v，(1648′) 除去共有外相与真 Gauss 后，输入为模 \(\le1\) 的额外列权。故同一个 U 上以真 (1642′) 的加权行对 \(U|k_1s_2\ell_2-k_2s_1\ell_1\) 作平方。其字面零与非零成本不变。固定 v 大筛费 \(S+\mathsf U^2\)；原 \((v,\lambda)\) 门及 \(y|\lambda\) 按 §3 真分开，仍有两地本原相的完整 Fourier 支撑。合 v 收 \(\sum_{v\asymp S}v^{-1}\lesssim1\) 后用原外 \(1/(M^2S^2)\)、原 \(\int W^*\lesssim1\)，得到与 (1640′) 相同的 \(-.054310\)。不把同向的 \(r=\pm1/(s\ell)\) 移给交叉端。

两向从 C_U 还 \(X_U\) 都是在真 \((B,w)=(B,h)=1\) 上展开，各有 \(1/(p-1)\) 的端不含 Gauss 时点态 \(\lesssim M J/p\) 如 (1647′)，实际 (1648′) 只更小。有且仅有 \(1/(x-1)\) 的真 p 核按 (1647′) 的固定 \(x,p\) 在真实非零 r(p) 输入最高 \(O(GJ\mathsf D/\mathsf P)\) 与总 \(O(J\mathsf D)\) 计；再在**固定 v** 的整 λ 大筛，费 \(S+\mathsf P^2\)，\((v,p)=1\)；固定 x 的行门不动、\(y|\lambda\) 逐物理行仅软多。此处 y|k 是列条件能保留。因 \(\sum_{v\asymp S}|\tau_v(\bar\chi_v)/\phi(v)|^2\lesssim A^{o(1)}\)，所得仍至多 (1647′) 的 \(-.306450\)。这些正票均允许每 v 后选一枚 χ、三项统一返回同一真实未校准表，没有借只保 U 的 (1640′) 来抵 U 与 v 共同非平凡的物理值。

明确尚缺的推论：在固定 v 的原单位 \(a=1\) 上，把 (1648′) 全部相加的系数是每个角色都取 1；一般有 \(\asymp\phi(v)\) 个，不满足 (1649′) 的名单量词。完整 \(X_U(Y_v-1)\) 包括许多这样的同时项，还有非本原导子在真实非单位 h 上的原权；本稿未把它们自动消掉。尤其不能在每个物理 λ 取不同的最大化角色、每个 U 的不同表或任意按实际 k 改真短钟后仍用 (1651′)。

---

## 在真正两个外素上同钉两枚 Salié 相：整钟相差纤维、原双高的三张有号对照

固定原大偶数 \(A,\ A_0=A/2\)。本文针对 matchedcentral A 档、centralgeodesic（CG）和 midpointroots（MR）(1)–(4) 的实际四异完整物理母。取 **实际下行** \(v=P,\ l=\epsilon Q\)，\(P,Q\asymp S\) 为不同素，\(\epsilon=\pm1\)，\((A_0,PQ)=1\)；不以真素概率重新归一。两个外素大于每一真左素。本题是 \(P Q\asymp S^2\) 的平衡难区，不对 \(v,|l|\) 的其它分配（特别 \(1,PQ\)）声称同界。四左素的一个实际方向写成 \(p,d,p',d'\asymp N\)，原边差 \(|p-d|=g\ell,\ |p'-d'|=g'\ell'\)，\(g,g'\asymp G_i\le F,\ell,\ell'\asymp N/F\)，左右臂各保真实非零 \(|j|\asymp J_i\le H\) 帽和所有原孔。取 \(J=\max J_i,G=\max G_i\)。各预定实模式的复系数是原两臂的系数乘积；每臂可依本臂几何、真 \(j\) 及共同模式，不看 \(P,Q\)。原有号四异和中先作额外四色有限期望再定色，非在正范中删交。所有朝向及两号可在同样本各自估后合。用
\[
 C=pd,\quad C'=p'd',\qquad e=gj,\quad e'=g'j',\quad L=CC',\quad
 E=eC'-e'C,\quad R=E/L .
\]
因 \(0<|e|,|e'|\ll F H<N_{\min}\) 且各真 \(p,d,p',d'\) 不整相应 \(g,A\)，有 \(E\ne0,\ (E,L)=1\)；在 \(P,Q\) 上 \(R\) 按真单位 \(L^{-1}\) 取值。估计同时适用未剪 \(E\) 与**原真正两素都活** \(R\ne0(P),\ R\ne0(Q)\) 的有号表，后者可直接使用，不借 conductorcontact 将门移到另一份上界。以下用 \(\lesssim\) 容 \(A^{o(1)}\)。

### 1. 把两地方原相的实际差值当作输出，而不假它们随素重抽

用 MR 真测地中点、\(X=PQ/S^2,\ s\) 在固定正紧档、同一中点坐标 \(z\)。原每记录的真积分被积项含
\[
 \underbrace{e_L\!\left(\epsilon A_0 E R_L/(PQ)\right)
           e\!\left(A R s z/S^2\right)}_{\text{保持原四左素及真连续相}}\ 
 e_P\!\left(\epsilon A_0 R/Q\right)
 e_Q\!\left(-\epsilon A_0 R/P\right),                                  \tag{1}
\]
其中 \(R_L=+1(p,p'),-1(d,d')\)，来自 MR(3) 本方向的真根 \(+1(P),-1(Q)\)。原权、MC 的四异常数及 \(N^{-4}\) 均含在下称单项 \(t_i=t_i(P,Q;s,z)\) 中；剩测度为 \(d\mathfrak m=S^{-2}\sum_{P,Q}W_{P,Q}(s,z)dz\,ds/s\)。同一径权及其换真端后两份，在 \(X\asymp1\) 均有质量软的公共点态包 \(W^*(s,z)\)：核心 \(O(A^{o(1)})\)，远 \(|z|\asymp Z\)（至多 \(A^{O(1)}\)）为 \(O(A^{o(1)}/Z)\)，见 CG §2 及 wholeaxismatching (1),(2)。允许原外物理坐标的共同有界乘子。定义 \(T=\sum_i t_i\)；真两单位门如采用，始终是对 \(t_i\) 的实际门。本文各误差是本平方标尺上的 \(L^2(d\mathfrak m)\) 或其所控的有号积分，不另开整个原父的一次根。

有**同一份三个正整数** \(a,b,c=O(S^2)\)，\(F(x,y)=a+bx+cy\)，对所有这些真实 \(P,Q\) 共用。不是把 \(P,Q\) 换成人工辅助模。置
\[
 T_{\alpha,\beta}
   =P Q\sum_i t_i\,{\bf1}_{R-F(p,p')=\alpha(P)}
                       {\bf1}_{R-F(d,d')=\beta(Q)} .
\]
可同时有
\[
 \|T_{0,0}-T\|_2+
 \left(\int \frac1{PQ}\sum_{\alpha(P),\,\beta(Q)}
                 |T_{\alpha,\beta}-T|^2\,d\mathfrak m\right)^{1/2}
 \ \lesssim A^{-.02008+o(1)} .                                          \tag{2}
\]
对未剪 \(E\) 表的这两项可分别守 \(-.04689\)；同一三整数可兼保两表两号及所有有限原朝向。两种结论有别：第一项是**一个**共同零平移，带全 \(P Q\) 逆密度；第二项是每一真实外行上完整的两位误差方差，由此可在同一全板上取任一后定均值零/模不超1的测试（可以依本外行，不能看板内原记录）。

尤在**原双高**且满 \(J=H,G_i=F\)，把 (1) 的 \(P\) 因子单独换成 \(e_P(\epsilon A_0F(p,p')/Q)\)，或把 \(Q\) 因子单独换成 \(e_Q(-\epsilon A_0F(d,d')/P)\)，或同时换两者，三张**整有号对照**各自为 \(O(A^{-.02008+o(1)})\)，不乘任何稀化反密度。各对照仍保同一高门、另一处不换时的真原相、同一实积分与所有原 \(j,j'\) 项。证：在 (2) 的整平移表分别取非主加性测试 \(e_P(-\epsilon A_0\alpha/Q)\)、\(e_Q(+\epsilon A_0\beta/P)\) 或两者之积，真正全部余类均值严格为零。每个替代相依两个素坐标，但因 \(F\) 仿射而严格分成共同标量与左右各自的单素相。因而**不改原标签不改原 \(E\) 门**，原双高有号量等于保持 (1) 首括号、将两外因子各换为「原因子减其真几何对照」的乘积，加 \(O(A^{-.02008+o(1)})\)。没有由三份小对照推出剩余乘积小，亦未假设 \(a=b=c=0\) 可用。

### 2. 给定真 \(P,Q\) 的方差，及保 \(R(P)\) 才能用的同模第四范

先在一个给定 \(P,Q\) 上使 \(a,b,c\bmod PQ\) 均匀独立。CRT 给两素各自完整且独立的三系数。写本地输入向量 \(x=(p,p')\)、\(y=(d,d')\)，其各分量在真输入窗都小于两素；两不同整数向量在对应域仍不同。对同一素 \(P\)，任两个不同 \(x\) 的 \(F(x)\) 两两独立均匀，因为两行 \((1,x_1,x_2)\) 线性无关；不可把**相同** \(x\) 的不同真 \(R\) 当成独立。令 \(A_{x,r}\) 为本真行中钉 \(x,R(P)=r\) 后 \(t_i\) 的和，\(B_{y,t}\) 同理，\(D_{x,y,r,t}\) 两位同钉。两因子命中减1的交叉项与各单端项正交，且在同 \(x\) 的居中命中协方差是 \(P I-\mathbf1\mathbf1^*\)。故实际有限方差至多
\[
 P\sum_{x,r}|A_{x,r}|^2+Q\sum_{y,t}|B_{y,t}|^2+
             PQ\sum_{x,y,r,t}|D_{x,y,r,t}|^2.                            \tag{3}
\]
末项是在固定 \(x,y\) 的两正矩阵张量上用范 \(\le PQ\)，不是给每个 \(j\) 换样本。任何固定的两平移同理。

先未剪 \(R\)。计算第一项的**整个** \(d\mathfrak m\) 积分前，在真正中点将变量移到加端 \(z_+=z-\epsilon/(2Xs)\)。平移对每一原外行一致，Jacobian 为1。由 CG/MR，此时 (1) 的有限相是两臂各 \(e_{pP}(A e/(d\,\epsilon Q))\) 的正负配比，实相为 \(e(A R s z_+/S^2)\)。它在定 \(s,z_+\) 后不看 \(P,Q\)。钉 \(r=R(P)\) 使两个 \(P\) 因子合成一个模一标量 \(e_P(\epsilon Ar/Q)\)，然后才在这一纤维的平方去掉它。对全 \(r\) 作**一次概率 Parseval**，留共用 \(\xi(P)\)；两臂分别为
\[
 V_p(t,\xi)=
    \sum_{d,g,\ell,j}\gamma_{p,d,g,\ell,j}(s,z_+)
            e_p(t e/d)e_P(\xi e/(pd)),\qquad
                   t=\epsilon A\,\overline{P Q}\pmod p .
\]
\(\gamma\) 带实际有界原帽和整实相，事前分开的颜色及符号各臂可异。于是 \(N^8\sum_r|A_{(p,p'),r}|^2=P^{-1}\sum_\xi |V_p(t,\xi)|^2|V'_{p'}(t',\xi)|^2\)。两外模式的有界乘子若有只在此正上包上丢。合 \(p,p'\) 由 Cauchy/两平方不等式至多 \(O(N)\) 乘各臂的 \(\sum_p|V_p|^4\) 之和。先以 \(W^*\) 正罩，才将真实 \(Q\) 的素孔扩大为原长 \(S\) 的整数；固定 \(p,P\)，真 \(Q\) 均在 \(p\) 单位，每 \(t\) 有 \(O(S/p)\) 个整数原像，因 \(S\gg N\)。在此同一 \(p\) 中可完成 \(t(p)\) 与 \(\xi(P)\) 两处。真实 \((P,A_0)=1\) 不妨只在以下非负计数才放宽。对每个 \(p\) 两个完整均值产生
\[
 {\cal E}_4(pP):
       \quad e_1/d_1+e_2/d_2-e_3/d_3-e_4/d_4=0 \pmod{pP},                \tag{4}
\]
原 \(\gamma\) 不换，取模后才以实际计数罩住它；\(p\) 在第二模是可逆常数。四记录的 \(d_\iota\ne p\) 均是真素，均非 \(P\)。

若 (4) 的有理数不为零，先给原四记录，将其分母清去后的非零整数只有软多个真素 \(P\mid\mathrm{num}\)。另一模 \(p\) 的真实计数 \(\lesssim (NJ)^3GJ\)：原每条的 \(d\sim N,\ g\mid|p-d|\ne0\) 及一钟给 \(O(NJ A^{o(1)})\)，定前三条后最后 \(e_4/d_4(p)\) 的所需类如为0直接无解；否则给 \(g_4,j_4\) 后 \(d_4\) 一类模 \(p\)、在真长 \(O(N)\) 仅 \(O(1)\) 个，\(\ell_4\) 随定。不得把 \(P\) 改成任一整合数还认作同样的素池。若字面有理等，任只出现一次的 \(d_i\) 不可能，因 \(d_i\nmid e_i\)；两对各双现时相应有号两 \(e\) 之和模 \(d_i\) 为零，其绝对值 \(O(GJ)<d_i\) 则升字面零（含同号重复与负 \(j\)）。真 \(g_i|p-d_i\) 后，相同 \(e\) 的短钟只有软重；全四同 \(d\) 时定三钟给第四。故此支 \(\lesssim N^2J^2+NJ^3\)。由此
\[
 \int P\sum_{x,r}|A_{x,r}|^2\,d\mathfrak m
 \ \lesssim\ {S\over N^6}\left(N^2J^2+NJ^3+
                          {(NJ)^3GJ\over S}\right).                       \tag{5}
\]
此处 \(S/N^6\) 分别来自原 \(N^{-8}\)、\(P\ll S\)、一次两端 Cauchy 的 \(N\) 与合 \(p\) 的 \(N\)，以及两外除 \(S^2\) 后各自的整数平均。共同 \(W^*\) 最后只实积分一次。第二项先整体移至减端 \(z_-=z+\epsilon/(2Xs)\)，按 nearendpointproduct (3) 保真负号与实修，有限模 \(dQ\)；定 \(R(Q)\) 后取模，完整另一短整数 \(P\) 的 \(d\) 页与 \(\xi(Q)\)。原四素在 \(P,Q\) 全单位，交换两端证明 (5) 对 \(B_{y,t}\) 一样。不能在原中点直接抹 Q 波且保旧实相；两个单边范可以在各自正确的端点证明，同测度 (3) 才合。

### 3. 两处真单位门、同一 \(E\) 的整数差、选样和原全高余项

加入 \(R\ne0(P),R\ne0(Q)\) 时，第一项里的 \(r=0\) 可在正范去掉，但另一 \(R=0(Q)\) 不可对原 \(V_p\) 假正性。对此修补在每 \(x,r,P,Q\) 上的系数模 \(\lesssim J/N^2\)：另两大素 \(d,d'\) 总不超 \(N^2\)，\(g,g'\) 是各自非零差的真除数，给 \(j\) 后从 \(Q|E\) 唯一读短 \(j'\)（\(Q\gg H,F\) 及各 \(C,C'\) 单位）。另一方面合全部 \(x,r\) 的积分绝对一范 \(\lesssim J^2/S\)：必须先定四真素及两钟使 \(E\ne0\)，再读实际素 \(Q|E\)，另 \(P\) 整档只 \(O(S)\)，每物理行原径质量软。乘上 (3) 该处 \(P\ll S\) 得额外 \(J^3/N^2\)。交两门同样被此绝对支配；第二项互换 \(P,Q\)。若某个外素整除 \(A_0\)，原真正双高为空，此处事前不取那些物理行。

双项直接定 \(x,y\) 即定四真素，\(g,g'\) 只软多。在同 \((r,t)\) 的两记录间必有 \(PQ\mid E-\widetilde E\)，不论高门。非零差只容软多 \(P,Q\)，合原两份钟表至多 \(J^4\)；字面零时 \((C,C')=1,\ |\Delta e|,|\Delta e'|\ll GJ<\min(p,d,p',d')\)，由 \(\Delta e C'=\Delta e'C\) 得两差均0，故只有 \(O(J^2 A^{o(1)})\) 个。使用每 \(P,Q\) 的真实整径一范，不截 \(z\) 或 \(j\) 后硬称正交。保 \(PQ\) 与 \(S^{-2}\)，合 \(O(N^4)\) 组真四素后
\[
 \int PQ\sum_{x,y,r,t}|D_{x,y,r,t}|^2\,d\mathfrak m
        \lesssim {S^2J^2+J^4\over N^4}.                                 \tag{6}
\]
因此 (3) 的平方根首三种费用至多 \(SJ/N^2,\ J^2/N^2,\ \sqrt{GJ^4/N^3}\)（(5) 字面支另有 \(\sqrt S\,J/N^2\)，\(J<N\)）。即使用独立包 \(\nu\in[.275278,.275298],\ \sigma\in[.326722,.333542],\ \pi\in[.499572,.499592],\ \eta\in[.061686,.061706]\)，\(h=\nu+\sigma+\pi+\eta-1,\ f=\nu+\sigma-\pi-\eta\)，其三者最坏 \(-.046896,-.210320,-.048900\)。真正双高的另一个根 \(J^{3/2}/N\le A^{-.020091+o(1)}\)。无以随机模取到负号的假设。

取 \(a,b,c\) 为同一正整数区间 \([T_*,2T_*]\) 的三个独立均匀整数，\(T_*=\lceil K S^2\rceil\) 足以大过所有真实 \(PQ\)。每给 \(P,Q\) 及任意三个剩余，有限整数抽样相对模 \(PQ\) 的全均匀分布密度至多绝对常数（不声称精确无偏）。对已经写成的非负 \(|T_{\alpha,\beta}-T|^2\) 可用这个上包，再合 \(\alpha,\beta\) 的整表、外行、实积分；固定零平移也另得同界。一次共同 Markov 在有限个真方向、未剪及双高支付各自预算，给 (2) 所需同一整数三元组。可积的原实模式若需保整组先用其正可和包同一加权均方；不能在多个模式的有号耦合中逐个偷换真几何。

在 (2) 的零平移比较里，还能逐原标签换为以下两真整除数，而非虚概率：
\[
       P\mid E-LF(p,p'),\qquad Q\mid E-LF(d,d') .                        \tag{7}
\]
两整数均真实非零，由 \((E,L)=1,\ L>1\) 即得；固定原四素、两钟再看整数，原 \(P,Q\) 只各软多种，\(a,b,c\) 大小多项式。给池素后则 (7) 是两份对真实 \((j,j')\) 的线性同余，原负/正钟、实波、所有系数和反密度 \(P Q\) 保留。特别它不是两个独立匹配了新目标偶数的断言。在新栅上 (1) 两真实外因子确精确只看 \(F(p,p'),F(d,d')\)，而未抽样原和可用上文三个无逆密度对照取成真双中心差；**两种陈述分开**。目前并未估 (7) 的带权全栅，也没有估整个未加调制的双中心余量、同父正 Fricke 的完整低首矩或冻结命题。
