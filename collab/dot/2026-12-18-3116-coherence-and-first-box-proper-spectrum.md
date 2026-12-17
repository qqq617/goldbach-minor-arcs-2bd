# 31.16 的真剪切与普通角色；第一盒固定层的实质谱支付

固定上游 [Codex #588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，续 [03:04 的有理、最短整线与固定层模族](2026-12-18-3116-rational-short-lines-and-fixed-level-hankel.md)。各节只用各自初始的物理正比较和真权。

- **二素 31.16：** 原共同剪切及另一个真素行列式嵌入分别给出完整位置 Gram；可付实际适应的低秩相干分量及规定的有号交，普通高秩有号项未付。
- **三素 31.16：** 全 q=t 的非单位三孔精确回既有未截比较；真单位表逐钟去局地主谱和真实高低响应后，剩四满导子响应、两小素积角色完全匹配和一份短 ℓ 的非主 u 波。固定真分组可付一小素整轴；两个小素都活动时，也可付实际有限度图和真实一侧的最高小池。低素协方差及两侧探针可付指定分量，仍留一个真实较短别名，不推出一般稠密相关小。
- **第一盒：** 在原固定层正上界中付完整连续谱和单位定点的 level-one 旧离散；更强的是在同一个新长位移版本、真实共同单位 z 且 ζ=1 内，连续谱、例外谱与全部真旧层可一道付清。余下满层普通 Maass 谱的同一新形式自配及真实小度的不同形式图已过线；一般大度异谱仍开。不同位移版本不混用谱预算。

冻结引理未证；不声称整体 Lean 形式化。

## 二素：原正父共同剪切后的真实低秩付费

### 真四异整宽核的共同剪切 Gram：据实际数据逐水平任选高维相干投影，可支付连同异侧交，非所有普通位移已相消

沿 detgauss 的未抽正父、单高斯 \(p\)、\(Q\asymp S^2,\ K\asymp SH,\ V=Q/K,\ T^2=QK,\ c=ur\asymp C=NS\)，平方预算 \(\mathfrak C=C^4/H^2\)。新动作是从**原未截**的 (q,n) 系数 Cauchy 事前平均一组真实整剪切，并随后对一边或两边的实际位移秩作估计。不会将此缩放直接附到前稿未经剪切或已经另截的有号剩余。

#### 1. 原正母内的共同位移向量，含平移后的零地址

取 \(D=\lfloor V\rfloor\asymp V\)，\(1\le a\le D<\min(u,r)\)。真实整数矩阵 \(H_a:(q,n)\mapsto(q+a n,n)\) 行列式 1。原钟的每个 \(x=(q_0,n)\) 仍有 \(|q_0-a n|\lesssim Q,\ |n|\lesssim K\)，因 \(D\le Q/K\)；这里 K 已按实际软截选择。故每 a 的 \(p(\sqrt{(q_0-a n)^2/Q^2+n^2/K^2})\) 都在原支有一个统一正常数下界。detprojective (3) 的系数二范 \((SH)^2+O(SH^3)\) 未变，故以 D 个同一原根平方上界的平均作**新的正充分比较**完全合法；原同素真零差仍独付 \(H/S\)。在每个完整本原格正和里改整数变量 \(x=H_a y\)，各 a 的 B、T 于是同一而真实表轮换成 \(F_c\circ H_a\)。对缺物理某一地非主的分量，其 \(E_c\) 在每个模的射影置换下严格不变；按 detprimitive 的真实 \(\ell^2\) Haar (4) 及完整 #571 先 root-Cauchy 重付，或在实际 \(p_{m,T/e}\) 中照下文 (5) 混合重付。因此可以保四地均非主的 \(\nu_c=(I-H_u)(I-H_r)\mu_c\)，而不是假定单有号 \(\Gamma(b+a)\) 移动时任一孔不变。

用逆斜率 \(b=q/n\)。在每个 \(c\) 的两有限坐标先定义
\[
 U_c(b)=\begin{cases}G_{\nu,c}(\bar b),&(b,c)=1,\\0,&(b,c)>1,\end{cases}
 \qquad {\bf Z}_c(b)=D^{-1/2}\big(U_c(b+a)\big)_{1\le a\le D}.
                                                                    \tag{1}
\]
若任一坐标 \(n=0\) 而 q 当地非零，是无穷远，全部向量取零（对应原本原源的零加性坐标）。给非本原整数向量的标准射影延拓照 #567。现在有限 \(b=0(p)\) 的**新**地址一般不零，不能再要求 \((b,c)=1\)；每 a 的原非单位孔在 \(b=-a(p)\) 处准确保留。在完整有限 \(\mathbf F_p\) 合任一坐标，其余固定，(1) 每个分量真和为 0，因 \(\sum_{b_p^*}G_\nu(\bar b)=0\) 加上非单位补零，然后作平移置换。这里 \(H_a\) 也在完整 \(\mathbb P^1\) 固定该无穷点。新的正平方是
\[
            \sum_{y\in\mathcal U}p(|By|/T)
                         \left\|\sum_c{\bf Z}_c([y])\right\|_2^2 .    \tag{2}
\]
方向归一仍以原 \(\mathfrak C\) 衡量。直观上 detgauss (6) 的有限 \(\Gamma\) 变成 \(D^{-1}\sum_a U_c(b+a)\overline{U_{c'}(b+a)}\)；**一个相同的 a** 横贯两边全部四个真素，而非四个独立移位。

#### 2. 真实完备位置 Gram，任意每水平子空间的 Hilbert–Schmidt 节省

设 \(J_c=(u+1)(r+1)\)， \(E_c({\bf W})=J_c^{-1}\sum_{\lambda\in\mathbb P^1_u\times\mathbb P^1_r}\|{\bf W}(\lambda)\|^2\)；记
\[
 L_c(a,a')=J_c^{-1}\sum_{b(c)}U_c(b+a)\overline{U_c(b+a')}.
\]
无穷远皆零，故有限格即完整 Gram。各真对角恰是 \(E_c(U_c)\lesssim N\)，所有 a 相同。若 \(a\ne a'\)，因 \(0<|a-a'|<u,r\)，在 u、r 处的极点 \(-a,-a'\) 都**不同**。打开两端 \(\nu_c\)，它只支在真实单位 y,y′，虽非原窄物理正表但 \(\|\nu_c\|_1\lesssim N\)。每个 p 的完整有限和只在两非极点上，有真相位
\[
   e_p\!\left(\overline{c/p}
          \left(\frac{y_p}{b_p+a}-\frac{y'_p}{b_p+a'}\right)\right).
\]
两个简单极点的残数都非零，连 \(y=y'\) 亦不能约去；按 [Polymath8 原文 Lemma 4.2](https://msp.org/ant/2014/8-9/ant-v8-n9-p.pdf) 的完整有理函数 Weil 界每处 \(O(\sqrt p)\)。两个真实非单位孔正是这两处删除点，未补其无定义值。CRT 与 \(J_c\asymp c\) 给
\[
             |L_c(a,a')|\lesssim N^2/\sqrt c\quad(a\ne a').         \tag{3}
\]
这不是给任意独立有号附权施加 Weil 界，使用的是当前 \(y,y'\) 两个真实单位与 \(\ell^1\) 原量。

任一真正正交投影 \(\Pi_c:\mathbb C^D\to\mathbb C^D\) 可在了解所有实际数据后逐 c 自适应选，秩 \(\le J\)；**一经选定不随该表正在评估的 \(b,x,t\) 或另一外水平 \(c'\) 改**。由 (1)，\(E_c(\Pi_c{\bf Z}_c)=D^{-1}\operatorname{tr}(\Pi_c L_c)\)（按向量/共轭约定转置给同一界）。整个对角用 \(\operatorname{tr}\Pi_c\le J\)，非对角用 Hilbert–Schmidt Cauchy、\(\|\Pi_c\|_{\rm HS}\le\sqrt J,\ \|L_c-\operatorname{diag}L_c\|_{\rm HS}\lesssim D N^2/\sqrt c\)。因此
\[
 \sum_c E_c(\Pi_c{\bf Z}_c)
 \ \lesssim\ CN\,\epsilon_J,\qquad
        \epsilon_J=\frac{J}{D}+\sqrt J\,\frac{N}{\sqrt C}
                   =\frac{J}{D}+\sqrt{JN/S}.                        \tag{4}
\]
后一项不是 \(J N/\sqrt C\)；不假定 \(D\) 个全部近似正交。全 \(\sum E_c({\bf Z}_c)\lesssim CN\) 由真对角；补 \((I-\Pi_c){\bf Z}_c\) 也不增。这个动作包含删去任何 J 个指定共同离散频率，也可按实际 b 观测选择其位移向量的**整个**秩 J 张成空间；各水平无需选相同基。并非只按少数预置小 g 或小 z 而裁行。

#### 3. 对同一实际 e=1 的**全**最短线有号响应，而非把完整 Γ 均方当作在命中上自动均匀

对任意这类外水平向量表 \({\bf V}_c,{\bf W}_{c'}\)（各坐标均保有限逐地零和、无穷为零），记 \(\mathscr L_e({\bf V},{\bf W})\) 为 detgauss (6) 的一份真实完整 t 积分：（注意现在有限 \(b(m)\) **全取**）
\[
 \mathscr L_e=\frac12\int_0^\infty (-2p'(t))
     \sum_{c\perp c'}\sum_{b(m)}
       \big\langle{\bf V}_c(b),{\bf W}_{c'}(b)\big\rangle\,
                  {\bf1}_{e\lambda_b\le t}\,dt,\qquad e=1,u,u'.
\]
逐坐标填孔时若 \(n=0(p)\) 则 \(q=bn\) 迫 \(q=0(p)\)，此处正是 \(\sum_{b_p\in\mathbf F_p}{\bf V}_c=0\) 或另一端同式，含原点；若 \(n(p)^*\)，则 \(b=q/n\) 唯一且允许 b 非单位。在这个完整母的 \(b(m)\) 圈亦可去 detgauss (5) 的 \(-1\)。故同一个 \(\mathscr L_e\) 到任意负幂正是四异有号 \(p_{m,T/e}\) 回原空间的双线性型；不存在各处另选位移或算一笔 \(1/\sqrt V\) 再移门。对适应的 \(\Pi_c\) 亦然：不依 b 的同 c 线性投影保各有限坐标的零均。

每份 \(p_{m,T/e}\) 的真 16 个伸缩型使其双线性绝对值由
\[
 |\mathscr L_e({\bf V},{\bf W})|
   \lesssim (T^2+C^2)
       \left(\sum_cE_c({\bf V}_c)\sum_{c'}E_{c'}({\bf W}_{c'})\right)^{1/2}.
                                                                    \tag{5}
\]
实 e 与各除数按 detgauss §2 逐型 log 调制，以正 P 为大筛包；先合全有序水平用 #571，再分别用 #569 条件共同 u、r 或 #567 单 c 独立扣交。向量值恒用一个公共正交基逐分量调大筛，最后以能量 Cauchy 合分量，不乘 D；调制是只依真实 c 的标量，故与所有 \(\Pi_c\) 可交换。把整个新正 (2) 化为三 \(\mathscr L_e\) 所需单含 r、至少 \(N^2\) 的附加伸缩也单独保持原费用：\(\sum_{c,b}\|{\bf Z}_c\|^4\le D^{-1}\sum_a\sum_{c,b}|U_c(b+a)|^4\lesssim C^2 N^2\)，因 \(G_{H_p\mu}\) 是 \(G_\mu\) 在本地频率的乘法 Haar 置换平均，完整加性四范至多常数倍原 addfourierbridge (1)。每一 \(\Pi\) 或其补逐 b 收缩向量模长。故 detpoisson (2) 的方向占位与四范 Cauchy、共同素的独立扣交对各表仍真，原 \(-.045846\) 各误差在向量母也重付；不是只对未截标量 Γ 用了同一数。这些论据也说明 (5) 作用于 e=1 的全部普通真实远/近水平差合并，不只作用于矮线区域或事前某个 b 窗。

* **双侧同取投影，或以根范去整相干子空间。** (2) 真正正范及每个有号 \(\mathscr L_e(\Pi{\bf Z},\Pi{\bf Z})\) 的归一都 \(\lesssim (H^2/S+H^3/N^2)\epsilon_J\)。\(J\le A^{.040}\) 时十六共角最坏 \(-.002388\)。在正根范距离 (2) 中可先删此部，欲证明原预算只需证明真正补空间的全正范；不把其根误差当成原未知有号量的同规模绝对差。
* **任一侧有投影、另一侧完整或其补的实际有号交。** (5) 仅得这个归一 \(\lesssim (H^2/S+H^3/N^2)\sqrt{\epsilon_J}\)。\(J\le A^{.027}\) 时十六共角最坏 \(-.001077\)，故连同**每份 e，特别 e=1** 的全部正/反混合交与双投影交均在原平方标尺真正付去。这样可在同一 (6) 的各有号核独立留下双补而无须假定以后整体为小。最紧角分别来自 \(2h-\sigma+(.040+\nu-\sigma)/2\) 及 \(2h-\sigma+(.027+\nu-\sigma)/4\)；\(J/D\) 项与 \(3h-2\nu\) 项均另核更小。两张不同真实端帽用各自的真实 Gram，收费不变。

高秩补的 \(D\asymp V\) 位移表仍可占绝大部分能量，尤其 e=1 下大真实水平差普通频的有号 incidence 未过线。(3),(4) 是从两个真局部极点和实际物理质量取得的层内去相干，不把完整圈下得到的单位均方当作对指定最短线事件的独立性。

## 二素：另一个原正父、真素分母与两类有序投影

### 真素分母给乘法 Gram 近正交：整 e=1 比较中，每个平移均可同时付一族相干方向，且能与逐素平移投影有序合用

仍是 31.16 PQ。沿 detprojective、detgauss、detsheargram 的原双钟，\(Q=S^2,\ K=SH,\ V=Q/K,\ c=ur\asymp C=NS,\ \mathfrak C=C^4/H^2\)；这里全取原来的真素数 \(d=u-g\ell\sim N,\ (g,d)=1,\ 1\le g\lesssim F,\ \ell\asymp P=N/F\)。**不使用**在正平方扩大 d 到整数的另一父表，也不预截本原物理源的个别谱。各次可积实模式的原行权只需一致有界（软外因最后根三角）。新入口是允许对真实右方向做素行列式、非整幺的事前嵌入，并把同一几何源在诸乘数间的完整相关追回到原真 d。

#### 1. 非整幺映射的准确本原、原像和价钱

令 \(L=A^{.036}\)，\({\cal P}\) 是 \([L,2L]\) 的辅助素数，\(M=\#{\cal P}=L A^{o(1)}\)；它们小于所有真 u,d,r,s,t。选 \(D=\lfloor V/(3L)\rfloor\asymp V/L\)。每个 \(p\in{\cal P},1\le a\le D\)，把**未合任何 c**的原系数方向嵌为
\[
       (q_0,n_0)\ \longmapsto\ (q_0-pa n_0,\ p n_0)=(q,n).
                                                               \tag{1}
\]
原 \(s\ne t\) 时 \(q_0=st,\, n_0=jt-ks,\ (q_0,n_0)=1\)，不以 s,t 的顺序丢各自有号短 j,k 权。若同素非零差则 \(q_0=s,n_0=j-k\)，仍本原。两种情形皆 \(p\nmid q_0\)，故 \((q,pn_0)=1\)（写作 \((q,n)=1\)）；即使 \(p\mid n_0\) 也成立。\((q,n)\) 在有理射影线的映射可逆：\(n_0=n/p,q_0=q+a n\)，原始方向取模两向而不重复。某个像第一坐标变负并不妨碍按 \(\pm\) 取代表。在固定同一 p,a 时不合不同源；不同 p,a 之间不假射影像互斥，而是独立上界同一个原平方再取**平均**。原同素同刻另按 detdivisor/primitive 的原费用 \(H/S\) 处理；双地本原源本身在 \(n_0=0\) 输出零。

取共同正射线权 \(p_0(t)=\sum_{m\ge1}(2\pi m^2t^2-1)e^{-\pi m^2t^2}\) 如 detgauss；\(K'=2LK,\ T'^2=QK'\asymp L S^3H,\ B'=\mathrm{diag}(\sqrt{K'/Q},\sqrt{Q/K'})\)。在真像 \(|q|\lesssim Q,\ |n|\lesssim K'\) 故 \(p_0(|B'(q,n)|/T')\) 统一有正下界。对每 p,a 先作原系数一次 Cauchy，只在已成为**非负**平方后扩到所有 \(\mathbb Z^2_{\rm prim}/\pm\)（此时可以包括 \(p\nmid n\) 的新增地址）；系数二能量还是 \((SH)^2+O(SH^3)\)。在新逆斜率 \(b=q/n\) 中原 \(q_0/n_0=p(b+a)\)。因此比较是
\[
 \mathscr S'=\sum_{x\in\mathcal U}p_0(|B'x|/T')\left\|\sum_c{\bf Z}_c([x])\right\|^2,\qquad
 {\bf Z}_{c;p,a}(b)=(MD)^{-1/2}U_c(p(b+a)),                        \tag{2}
\]
\(U_c(v)=G_{\nu,c}(1/v)\) 于单位，余处零，\(\nu=(I-H_u)(I-H_r)\mu\) 是**原物理**两 Haar 中心。若 n 在某地零则该地无穷，分量零；否则实际孔 \(b=-a\) 仍无输出，而新 b=0 可有输出。p 是两地单位，故 (1) 在两当地射影上都为置换。未取中心时各个缺素物理 Haar 的真实完整能量与旧表相同；按 detprimitive (4) 配合本式的新 \(T'\) 可独立付去。具体完整双表的归一系数是
\[
      B_*=(T'^2+C^2)CN/\mathfrak C\asymp L H^3/N^2+H^2/S .
                                                               \tag{3}
\]
若一端缺当地，额外 \(\max(N^{-1/2},\sqrt{F/S})\)，仍负幂。不是改写原来的有号远差余项，也没有从 \(\det(1)=p\) 反赚 \(1/p\)。

#### 2. 同 a 的真实乘法 Gram：异 p 的字面比率强迫两枚原素 d 相同

\(J_c=(u+1)(r+1)\)，\(E_c\) 是完整两地射影均方。固定 a，平移 b 后，\(Z\) 各分量原来的不同孔在此时相同，所有非零逆地址在单位群跑全。由于 \(G_\nu(x)\) 在任一当地非单位 x 为零，可**只在这次整圈 Gram**把 \(v=(b+a)^{-1}\) 的单位和补满全部 v，故
\[
 L_c(p,p')={1\over J_c}\sum_{b(c)}U_c(p(b+a))\overline{U_c(p'(b+a))}
 ={c\over J_c}\sum_{x(c)^*}\nu_c(p x)\overline{\nu_c(p'x)} .
                                                               \tag{4}
\]
不依 a。对原 \(\mu\) 的同一内积展开，匹配是 \(p'g_1d_2=p g_2 d_1\bmod c\)，因 \((A,c)=1\)。两真整数绝对值 \(\lesssim L F N\ll NS\)，故就是字面等号。\(d_1\) 是素数且大于每个 p,p′,g；所以 \(d_1\mid d_2\)，二者同一原素 d。若 \(p\ne p'\)，遂 \(g_1=pw,\ g_2=p'w\) 且 \(g_1\ell_1=g_2\ell_2=u-d\) 给 \(\ell_1=p'h,\ell_2=p h\)。固定 c 有 \(\ll (F/L)(P/L)=N/L^2\) 个真有序行对（某范围短于 1 时为空；有界权及原软重照计）。**没有**将原若干 d 分母当成独立端点。若 p=p′ 则仅 \(\|\mu_c\|_2^2\lesssim N\)。

\(D_p:f(x)\mapsto f(px)\) 与两个物理 Haar 投影交换，\(\mu_c-\nu_c\) 正交于 \(\nu_c\)；故从 raw 到 (4) 只损 \(\|\mu_c-\nu_c\|_2^2\lesssim N(1/u+F/r)\)，不是 \(N\) 或其混合根。这里确用 detprimitive (4) 的真 r 单射、u 处至多 F，而非投影后保原素分母。故同 a 的 M 维 Gram 对角 \(\lesssim N\)、非对角
\(\lesssim N(L^{-2}+N^{-1}+F/S)\)。在 16 共角 \(M(L^{-2}+N^{-1}+F/S)\lesssim1\)；Schur 得 \(\|L_c\|_{\mathrm{op}}\lesssim N\)。

现在允许每个真实 \((c,a)\) 选**不同**的秩 \(\le J_p\) 正交投影 \(\Pi_{c,a}\) 于 M 维 p 指标，构成关于 a 块对角的 \(\Pi_c\)。选取可依整个源数据，不得随被求和的 \(b,x\)、阈值或另一个真 \(c'\) 的行而改。由 (4)，在同一完整正能量中只取各 a 的 trace，
\[
 \sum_c E_c(\Pi_c{\bf Z}_c)\lesssim CN\,J_p/M.                      \tag{5}
\]
这是**同时对全部平移 a**的一个结果，无需在 a 之间再取三角或声称不同 p 的完整 b-相位是独立随机；它并不覆盖任意秩 \(D J_p\) 的斜子空间。

还能在本新母中对每个 p 独立选秩 \(\le J_a\) 的 a 空间投影 \(\Omega_{c,p}\)。固定 p、不同 \(a,a'\le D\)，两地真实极点均不同，detsheargram (3) 用 \(y/p,y'/p\)（仍单位）一字不变。故 \(\sum_c E_c(\Omega_c{\bf Z}_c)\lesssim CN\,\epsilon_a,\quad \epsilon_a=J_a/D+\sqrt{J_a N/S}\)。两个块投影不必交换。若要同时抽走它们，用有序剩表 \({\bf Y}_c=(I-\Omega_c)(I-\Pi_c){\bf Z}_c\)：差依次为 \(\Pi{\bf Z},\ \Omega{\bf Z},\ -\Omega\Pi{\bf Z}\)，末项逐 b 收缩于 \(\Pi{\bf Z}\)；**不**对先投后表重新假定 (4)。

#### 3. 回同一真实四异全宽 e=1 和两小素 e，逐项重付扩盒成本

(2) 每分量在任一有限坐标上的真和为零，因 \(b\mapsto p(b+a)\) 是置换。独立于 b 的所有上述投影/补和有序乘积均保；第四矩用 Jensen/逐 b 收缩得 \(\sum_{c,b}\|{\bf Z}_c(b)\|^4\lesssim C^2N^2\)，对任一投影与顺序乘积仍成立。原的未截 d 素分支可用 addfourierbridge 的原四次上界（其计数的非负宽松上包亦适用于真 d）。因而在同一个 \(T'\)：
* 有共同真外素的一切交按 detprojective (4),(5) 的三项真实整平方扣加，归一 \(\lesssim L H^3/N^2+H^2/(NS)\)，最坏 \(-.004182\)。同一正曲线的 4 素 Möbius 伸缩按 detgauss §2 的 \((1+L_u+L_{u'})(1-L_u)(1-L_{u'})(1-L_r)(1-L_{r'})\) 逐型重付；所有含 r 或至少两素的半径 \(R\lesssim T'/S\)，\(R^2/C\lesssim L H/N\ll1\)。detpoisson (2) 两个真实占位与第四矩给 \((H^2/S)\sqrt{L H/N}\)，最坏 \(-.027846\)；同素的独立回付如上。附加真 e 的 log 调制是标量水平相位，可在一个正交基合所有向量分量，不损 MD。
* 四异 \(m=cc'\) 仍 \(m/T'^2\ge A^{.010896+o(1)}\)；例如以 \(e\lambda_b\le A^{.003}\) 分割则第二平行线的间距 \(\gg A^{.0078}\)，另一情况所有非零点皆距 \(\gg A^{.003}\)，高斯尾任意幂小。故 detgauss (6) 及 detsheargram §3 逐地补孔仍成立：\(\lambda_b\) 改成 \(\min_{\Lambda_b\setminus0}\sqrt{(q/Q)^2+(n/K')^2}\)，同一 \(b(m)\) 全有限、同一真实 e 阈值、两边同一 \((p,a)\)。不能把 \(\lambda_b\) 改回旧盒或真线命中当任意 Plücker 取样。
* 每一份 \(\mathscr L'_e(X,Y)=\frac12\int(-2p'_0(t))\sum_{c\perp c',b(m)}\langle X_c(b),Y_{c'}(b)\rangle 1_{e\lambda_b\le t}\,dt\)，\(e=1,u,u'\)，照 detsheargram (5) 有 \(|\mathscr L'_e|/\mathfrak C\lesssim B_*(\sum E_c(X)\sum E_c(Y))^{1/2}/(CN)\)。这是对各真 16 型先做完整 #571，再各自 #569 扣共同素和 #567 补同行；不是正单调删有号 c′。该式用各完整正能量，不假设 (4) 在每个被命中的 b 上依旧逐点成立。

取 \(J_p=A^{.020},\,J_a=A^{.027}\)。任何一端是 \(\Pi{\bf Z}\) 或 \(\Omega\Pi{\bf Z}\)、另一端是完整或任一个收缩表时，(3),(5) 的归一 \(\lesssim B_*\sqrt{J_p/M}\le A^{-.001266+o(1)}\)；任一端是 \(\Omega{\bf Z}\) 时为 \(B_*\sqrt{\epsilon_a}\le A^{-.001077+o(1)}\)。十六角的两紧项分别 \(2h-\sigma+(.020-.036)/2,\ 2h-\sigma+(.027+\nu-\sigma)/4\)；\(J_a/D\) 的容量根最坏 \(-.043468\)，新体积 \(L H^3/N^2\) 单独已负。于是对每个 e，完整 \(\mathscr L'_e({\bf Z},{\bf Z}')\) 与双侧真正有序剩表 \(\mathscr L'_e({\bf Y},{\bf Y}')\) 的有号差均负幂。两侧帽/各自选择可以不同。尤其对第一种投影，一次可取总秩 \(D\,A^{.020}\ge A^{.14740+o(1)}\)，覆盖此前仅靠总秩 \(.027/.040\) 的完整剪切估计不能说明的逐 a 大片段；这里是另一合法的原正比较，勿把两个父表的秩数直接相加。

仍未解决的是两种条件相干均除后的四异 e=1 真大秩有号 incidence（及两份 e 的普通余项）。\(\|L_c\|_{\rm op}\) 给出的本征分散只在完整 b 圈；不能把 (5) 的 \(J_p/M\) 当作无投影的节省，更不能把固定同级的有号全和据此说成已闭。

## 三素：全 q=t 真非单位三孔与普通满导子谱

### 真正整 q=t 的普通乘法谱：三外素逐钟全非主，两小地乘积精确匹配，短 ℓ 留一份真实角色响应

沿 clockproperholes (1)–(4) 的**完整未截** raw 高四钟父。\(N,S,H,F,\ c=ut=urb\sim C=NS,\ t=rb\sim S,\ P=N/F,\ \mathfrak B=N^2 S^5\)；八真内素由原独立颜色实现，单钟真正系数 \(b_i(s,j)=a_i(s)\psi_{i,s}(j/J_i)e(\theta_i j/s)\)，\(|a_i(s)|\lesssim1\)，各非零 j 的实际有号 dyad \(H A^{-.008}\lesssim J_i\lesssim H A^\tau\)。\(\psi_{i,s}\) 对 j 的归一变差与若干导数一致，不要求真实内素系数随 s 光滑。保原模长与 Fourier 模式，不加另外的标签自选门。本稿跨过真正 q=t 的**所有** t 模类，不断言余谱已获全局负幂。

#### 1. q=t 的非单位区域确切等于哪三项，及全单位上逐钟去诱导

令 \(Q(q)\) 表示 clockproperholes (1) 的整项，各自**不含**该处 \(\mu(t/q)\)，保共同外 \(P_w S/t\)、两包原符号及 \(L_u(v)-R_u(v)\)。在 \(Q(t)\) 先用 \(t{\bf1}_{t\mid v}=\sum_{X_t(t)}e_t(\bar u X_t v)\) 打开整正交；u 侧两原物理测度分别是 \(\sum_\ell w(\ell/P)\delta_{X_u=-A/\ell}\) 和 \(P_w/(u-1)\) 乘全单位计数。在 \(X_b=0\) 全合 \(X_r\) 内标签逐项严格得 \(r{\bf1}_{r\mid v}\)，在 \(X_r=0\) 对称，两零处为 1；同一 u 相位仍含原 \(\bar t\)，几何及 \(S/t\) 未变。因此全部 \((X_t,t)>1\) 的有号中心**准确**是
\[
                        Q(r)+Q(b)-Q(1).                              \tag{1}
\]
这三个**未加任何新掩码**的整项已在 clockproperholes 分别以真 \(b\ell,r\ell\) 纤维及零地址分账支付。本稿不要求它们在任意后来频率子集亦小。以下在真 \(X(c)^*\) 的两侧分别近似整个四钟乘积，后将新本原钟按角色的精确定义给非单位补零；这两步和 (1) 才给原完整 \(Q(t)\) 的结论。

写 \(K=SH\)，单钟四矩尺度 \(\mathcal E=C^2K^2\)，按固定真实实模式的钟有 #573 (1) 的 \(\sum_{c,X^*}|U_i|^4\lesssim\mathcal E\)，因为 \(S^4/(S/H)<C^2\)。对每实际 \(p_0\in\{u,r,b\}\)，\(H_{p_0}\) 为**仅对该局部单位坐标的均值**。取 \(d=c/p_0\)，则物理上
\[
 H_{p_0}U_i=
 {p_0\over p_0-1}\!\sum_{p_0\mid j} b_i(s,j)e_d((j/p_0)X_d/s)
 -
 {1\over p_0-1}\!\sum_{s,j} b_i(s,j)e_d(\bar p_0 j X_d/s).
\]
第一和同样合所有真实 s。系数 \(p_0{\bf1}_{p_0|j}-1\) 为单位平均的精确 Ramanujan 系数，不将该投影误当仅有零加性频率。第二项因 \(X_d\) 单位，定 s 后原真短 j Poisson 的非零整数除数证给逐行 \(\lesssim S/(p_0-1)\)（\(Y=\bar p_0X_d\bmod d\ne0\)）。若 \(p_0=u\)，第一项空；若 \(p_0\sim E\) 为真实小素，固定它后把 j 写 \(p_0j'\)，整表的 \(0<|j'|\lesssim H/E\) 及实际 s,j′ 权现在与 \(d,X_d\) 无关。每个 \(X_d\) 在全单位 X 有 \(\asymp E\) 个升举，有 \(O(E)\) 个真 \(p_0\)；先在固定这一素的完整非负四矩调用 #573 对模数 \(O(C/E)\)，然后合。故三份局部主角色投影的各自四矩，除 \(\mathcal E\)，至多
\[
      E^{-2}+\frac{SH}{N^2 E}+
                    \frac{S^2}{E^4 H^2}\ \lesssim A^{-.2129+o(1)} ,   \tag{2}
\]
其中 \(E\ge A^{.166050}\)，对 u 只需末项。原实相 \(\theta p_0 j'/s\) 只是 #573 允许的同一张固定联权。其它 \(H_{p_1}\) 在每个 c 的完整单位 \(L^4\) 都是收缩且彼此交换，所以 \(U_i-\prod_{p_0|c}(1-H_{p_0})U_i\) 的四矩有同一负幂（有界次三角）。留下的正是 c 上每处均非主的本原字符，不要求每个 j 为 c 单位。

#### 2. 完满谱的真实系数及对全部水平的两阶矩

取 \(\widehat U_i(\chi)=\varphi(c)^{-1}\sum_{X(c)^*}U_i(c,X)\bar\chi(X)\)。对本原 \(\chi\bmod c\)，
\[
 \widehat U_i(\chi)=\tau_c(\bar\chi)A_i(\chi)/\varphi(c),\qquad
 A_i(\chi)=\sum_{s,j} b_i(s,j)\chi(j)\bar\chi(s),\qquad
                          |\tau_c(\bar\chi)|=\sqrt c.                 \tag{3}
\]
原真 \(p_0|j\) 的项在 (3) 精确为零，是完整 Gauss 结论，不曾对原一切钟放掉这些行。令
\(B_\theta=(1+|\theta| H/S)^{1/2} A^{O(\tau)}
   \le A^{\frac12\max(0,2h-\sigma+.0006)+O(\tau)}\)。
固定每一份 i 的 s,j 相关实帽，先在正/负 j 分开，于 \(\log(|j|/J_i)\) Fourier 展开基础 \(\psi_{i,s}\)：频系数可随每个实际 s 变，统一可积，故无需 s 的虚假光滑性。再写 \(y=\log(|j|/J_i)-\log(s/S)\)；实波 \(e(\pm\theta J_i e^y/S)\) 乘在真实 dyad 等于 1 的固定光滑截，其 Fourier 的一范 \(\ll B_\theta\)。确用 Plancherel 和 Cauchy 对权 \(1+(\xi/(1+|\theta|J_i/S))^2\)，后者对应一次导数；这一步的最坏 .003667 不能忽略。因此在各阶 \(\ell^{2m}\) 中，由 Minkowski 只损一份 \(B_\theta\)，逐实模式后 A 是两个 Dirichlet 和之积的模：一份在 j 取 \(\chi(j)\)，另一份在 s 取 \(\bar\chi(s)\)。**只在取矩的模内**共轭后一份，变成同向的 \(\chi(|j|s)\)；真实 (3) 的局部 Gauss 与符号不受此改写。各单模式 \(|j|s\lesssim K\) 的整数系数只除数多；m 次方的实际系数 \(\ll A^{o(1)}\)，二能量 \(\lesssim K^m\)。于是
\[
 \begin{aligned}
 \sum_{\chi(c)\ {\rm prim}}|A_i(\chi)|^{2m}
       &\lesssim B_\theta^{2m}(C+K^m)K^m,\\
 \sum_{c\ {\rm 真}}\sum_{\chi(c)\ {\rm prim}} |A_i(\chi)|^{2m}
       &\lesssim B_\theta^{2m}(C^2+K^m)K^m .                         \tag{4}
 \end{aligned}
\]
第一式定 c 后可在非负和纳全字符，原整数积每单位类中 \(O(1+K^m/c)\) 个。第二式须用真本原：对单模式 n 的整系数，写本原 Gauss，再用各模全角色正交上界为 \(\varphi(c)/c\) 倍相应单位 \(a/c\) 的普通加性平方和。跨模是真 \(1/O(C^2)\) 间距的不同既约分数（同 c 真外次序有限）；普通加性大筛 \(C^2+K^m\) 亦由互不相交短区间和三角多项式的一阶导数二范直接得出。本式针对实际同一张与 c 无关的单钟真表；不能在和中任为每个 c 换 \(b_i(s,j)\)。

#### 3. 不逐点声称小：整个大响应和低响应投影在真全域同时支付

令 \(U_{i,\mathcal H}\) 为所有本原且 \(|A_i(\chi)|>K A^{-.0730}\) 的真实投影。按一个幅度 dyad \(|A_i|\asymp Y=K A^{-a}\)（\(a\le.0730+o(1)\)；极顶因原有界 \(b\) 只软超 K），写每真 c 的数量 \(m_c\)。因 \(K^2\gg C,\ K^3\gg C^2\)，(4) 的单 c 四矩与全 c 六矩给
\(m_c\lesssim B_\theta^4 A^{4a}\)、\(\sum_c m_c\lesssim B_\theta^6 A^{6a}\)。
定 c 的投影在完整单位源的上确界 \(\lesssim Y m_c/\sqrt C\)，未归一的二范平方 \(\lesssim Y^2 m_c\) 由真实角色正交。故
\[
 {1\over\mathcal E}\sum_{c,X^*}|U_{i,\mathcal H}|^4
 \lesssim {K^2\over C^3}\, B_\theta^{14} A^{10(.0730)+o(1)}.        \tag{5}
\]
有界对数多 dyad 在四根范三角合。注意两份单 c 的 \(m_c\) 才能提出上确界，最后一份必须用**全 c 六矩**；将三份单 c 界累加没有这个收益。对低响应 \(|A_i(\chi)|<Y_0=A^{.0900}\)，同一真上确界和未归一二范用 \(m_c\lesssim C\)，合 c 后四矩除 \(\mathcal E\) 至多 \(C Y_0^4/K^2\)。主角和两端之外的普通谱记 \(\mathcal O_{i,c}\)，不删任意四元 χ 的交，不把高集合的 L² 误当 S⁴ 收缩。

在每种真实 \(\theta_i,J_i\) 下，以全单位 \(L^4\) 对四项的逐槽替换作 Hölder 和有限次望远镜。原每个完整钟 \(\|U_i\|_4\lesssim\mathcal E^{1/4}\)，因 (2),(5) 的小误差，新普通投影亦然。真实短 ℓ 的每个 \((c,X)^*\) 只 O(1) 权，I* 的 \(P_w/(u-1)\lesssim1\) 亦然，故这里并未向 sparse 权乞一份额外 \(1/F\)。原幅损 \( \mathcal E/\mathfrak B=H^2/S\) 要最后乘一次。真实 16 角上，大响应、高低端真实替换后的有号幅费用分别为
\[
 \begin{aligned}
 \max\big\{2h-\sigma+[\,2(\sigma+h)-3(\nu+\sigma)
  +.730+7\max(0,2h-\sigma+.0006)\,]/4\big\}&=-.0027215,\\
 \max\{2h-\sigma+[(\nu+\sigma)+.360-2(\sigma+h)]/4\}
        &=-.002896 .                                                  \tag{6}
 \end{aligned}
\]
(2) 更小。归一实模式软尾和真实色分拆按原总可积质量合；乘各原外行权仅在其真有界处。此处‘可适应’仅指真正单钟响应 \(A_i(\chi)\) 由各自的实际 θ 和同一表决定，不是任按四份联合掩码选 χ。

#### 4. 两个真小地点对完整匹配，u 的乘积角色必须非主

令 \(\epsilon_i=1,-1,-1,1\)（依原两包共轭也可交换）；\([a]^\epsilon=a\) 或 \(\bar a\)，对角色乘积则 \(\chi^\epsilon\) 用逆。对新整钟 \(U_i^{\rm ord}=\sum_{\chi\in\mathcal O_{i,c}}\widehat U_i(\chi)\chi(X)\)，在非单位 X 自然补零。由 (1) 和逐槽实际有号替换，原完整的 \(Q(t)\) 至已付误差严格等于下述同一全宽比较：
\[
 \sum_{c=urb}\frac{S}{t}\,\varphi(t)
 \sum_{\substack{\chi_i\in\mathcal O_{i,c}\\
        \prod_i\chi_{i,r}^{\epsilon_i}=\prod_i\chi_{i,b}^{\epsilon_i}=1\\
        \Xi:=\prod_i\chi_{i,u}^{\epsilon_i}\ne1}}
       \prod_i[\widehat U_i(\chi_i)]^{\epsilon_i}
        \ \Xi(-A)\sum_{\ell}w(\ell/P)\bar\Xi(\ell).                  \tag{7}
\]
原各外系数照原有界权（原模式内若已提走则为 1）。由于 \(\sum_{X_t(t)}\) 在新表只见真单位，两个实际小素的字符正交就是整 \(\varphi(t)\)；两端 u 单位平均 \(P_w/(u-1)\) 恰且只删 \(\Xi=1\)。这里任何一份 \(\chi_i\) 的三个局部均非主，且其未除 Gauss 的真实响应同时在 \(A^{.0900}\le |A_i(\chi_i)|\le SH A^{-.0730}\)。勿将每份 Gauss 相位替为模长来计算 (7)，勿把‘u 乘积非主’与原加性 \(u\nmid v\) 当作逐项同一门；它们属于等价的不同整谱坐标。(7) 无须先缩选一个外 k、一个 λ 窗或原高标签；但一般四个普通谱与真短 ℓ 的带符号相关仍未控制。

## 三素：固定真分组的一小素全宽积角色

### 普通满导子四谱 (7) 内真正成族的积角色：一整小素全宽、两组任一端，另可付一个预选真 u 角色

沿 clockordinarycharacters (7)，固定该式中四个真有号槽的一种两两分组 \(I\sqcup I^c\)（如原标签 12|34）。令 \(V_I=[U_i]^{\epsilon_i}[U_j]^{\epsilon_j}\)，上标表示原本共轭与否；普通系数的乘积角色为 \(\vartheta_I=\chi_i^{\epsilon_i}\chi_j^{\epsilon_j}\)。另组相同。真尺度 \(c=urb,\ t=rb,\ K=SH,\ C=NS,\ P=N/F,\ \mathfrak B=N^2S^5\)。原八内素各独立颜色，故跨所给两槽 \(s_i,s_j\sim S\) 确互素。所有真实 j、实模式及整数窗保持。这是上篇一般普通 (7) **内部**的子和，不重算已经剥掉的各个 \(\chi_i\) 幅大小。

#### 1. 真物理条件平均后，只把它的一条小素坐标矩做足

取一枚实际小素 p 为 r 或 b，记 \(D\asymp p,\ d=c/p\)（故 u 是 d 的一因子）。\(H_d\) 为在原两个 d 素的乘法单位群上同时作条件均值，保完整的另一个 \(X_p\)。对 \(V=V_I\)，定义不用普通截时的真实能量
\[
     E_p=\sum_{c=urb}{1\over p-1}\sum_{X_p(p)^*}|H_d V(c,X_p)|^2 .
\]
先证明
\[
              E_p\lesssim K^4/(C/D)+D K^2 .                         \tag{1}
\]
彼时并未先用 \(\ell\) 的抽样稀度。展开原两钟而保持原有号 j，用 \(\beta=\pm j_1s_2\pm j_2s_1,\ T=s_1s_2\)。所有系数有界，不依 u,r,b 和 X；\(\beta\ne0\) 因 \((s_1,s_2)=1\) 且 \(0<|j_i|<s_i\)，\(|\beta|\lesssim K\) 并且 \(K\ll C\)。等式 (1) 不要求 \((j_i,s_i)=1\)。真实 d 平均因子 \(c_d(\beta)/\phi(d)=\phi(d)^{-1}\sum_{q\mid(d,\beta)}q\mu(d/q)\)。对至多四个 q 的真素型分别在二根范用三角，置 \(k=\beta/q\)（带号且非零）、\(v=d/q\)、\(q\asymp Q,\ v\asymp (C/D)/Q\)。各实际 \(X_p\) 的加性波为 \(e_p(X_p k/(vT))\)。此时可以在**该类型的非负二次范**把 \(X_p\) 补全，允许原来的真 0 点。完整 p 正交要求 \(p\mid kT'-k'T\)，不要求两个左手柄或各自的 j 相同；\(v^{-1}\) 只作共用置换。即便 q=1，这一步同样成立。单一 q 类型的整系数在合所有 v 的二范平方里至多
\[
                      (Q/(C/D))^2 \cdot O((C/D)/Q)
                         \ \lesssim Q/(C/D).
\]
因 q 的素型固定，余下 v 的真选择不超过该整数范围（有序分配有限）；真颜色不交使内表独立于这些被计的外素。任意不是独立色实现的逐 c 内标签权不在此列。

令 \(L_q=\#\{(s_1,j_1,s_2,j_2):q\mid\beta\}\)，保真标签但上界时可放宽。逐个真实 q 有
\[
                  L_q\lesssim K^2/Q,\qquad
                 \sum_{q\sim Q\ {\rm 型}}L_q\lesssim K^2.             \tag{2}
\]
第一式固定 \(s_1,j_1\)，令 \(g=(s_1,|j_1|)\)，其与 q 互素。\(q k=\pm j_1s_2\pm j_2s_1\) 强 \(g\mid k\)，且 \(k\ne0,\ |k|\lesssim K/Q\)，故 k 候选 \(O(K/(Qg))\)，当上界不足一个整数则无。每个 k 只给 \(s_2\bmod s_1/g\) 一类，在 \(s_2\asymp S\) 至多 \(O(g)\) 个整数，进而 \(j_2\) 确定。合 \(O(K)\) 个真父，便是 (2) 第一式，不以“多数模数均匀”代替。第二式对每个真实非零 \(\beta\) 读其正除数 q；q=1 亦含。

若 \(kT'-k'T\ne0\)，给定 q 和两签名，余 p 只能为此多项式大非零整数的真素因子，故在完整 p 归一之后只除数多。由 (2)，这部分未计 \(Q/(C/D)\) 前至多 \(K^4/Q\)。对 \(k/T=k'/T'\) 的真对角不能如此读 p，需以下整二能量。按两个 \(e_i=(|j_i|,s_i)\asymp E_i\) 固定 dyad，并用二根范三角合软多组。真实 \(s_i=e_i z_i,\ j_i=e_i h_i\)，\(z_1,z_2\) 互素且 \((h_i,z_i)=1,\ |h_i|<z_i\)。给定 q 和同一既约数 \(k/T\)，即给 \(\beta/T=q k/T=\pm h_1/z_1\pm h_2/z_2\)；其既约正分母恰是 \(z_1z_2\)。因此 \(z_1,z_2\) 仅除数多，给定后其模各自 z 的真实 \(h_i\) 也只常数多（有号短窗）。再选两个 \(e_i\) 至多 \(O(E_1E_2)\)；这是已包括真半素失掉一素等情形的点态表示数，不谎称 \((k,T)=1\)。该 dyad 的全部有序原对本身只 \(\lesssim K^2/(E_1 E_2)\)，因为各 \(e_i\) 的真倍数总数 \(\ll\sum_{e\asymp E_i}(S/e)(H/e)\)；其非零 \(\beta\) 又只除数多 q。故合所有 q 的等有理数二能量 \(\lesssim K^2\)，此时才准给全部 \(O(D)\) 个 p。乘回 \(Q/(C/D)\lesssim1\)，得 (1)。实际 p,w 等各槽的整门始终在真正求绝对上包时才可放宽。

#### 2. 原真短 ℓ 上的完整一小素普通积投影，非预选少数角色

对原普通乘积 \(V_I^{\rm ord}\) 取 \(H_d\)，这恰在 (7) 选择 **\(\vartheta_{I,u}=1\)，且另一枚非 p 小素的积角色为 1，而 \(\vartheta_{I,p}\) 完全任意**。还可在每真 c 的该小素单位 Fourier 上施任一事前选择的角色子集正交投影 \(\Pi_{p,c}\)（可依 c，不依 ℓ、X 或内四元）。\(H_d\) 的输出与 \(X_u\) 无关，剩 p 坐标在真实稀样本仍跑完整单位。所以对 \(G_c=\Pi_{p,c}H_d(\cdot)\)，无论原短 \(\ell\) 样本还是 I* 均匀参照，均有
\[
   \sum_{\rm 原行} w\,|G_c(X_p)|^2
     \lesssim \frac{C}{F}\sum_c {\mathbb E}_{X_p^*}|G_c(X_p)|^2.     \tag{3}
\]
这是各 c 的真实 \(\ell\) 质量 \(P_w\asymp P\)、\(X_t^*\) 质量 \(\phi(t)\)，\(P\phi(t)\asymp C/F\)；I* 则为 \(P_w\phi(t)\) 的**另一**总质量，非假在每个 \(X_u\) 同时有稀和均匀的两份省。原的 \(S/t\) 有界。

将 (1) 真用于普通谱：先用 \(\Pi_{p,c}\) 在每 c 的 p 单位 \(L^2\) 正收缩。如果要恢复未经振幅筛的 \(V_I\) 来用第1节，误差在相同完整单位 \(L^2\) 中由 \(H_d,\Pi_{p,c}\) 收缩；(3) 表明回真短行后不比完整单位误差大。对乘积差用逐钟 \(L^4\) 望远镜和 clockordinarycharacters (2),(5),(6)；另一组不论仍普通或恢复原钟，完整单位二范至多 \(C K\)，故在原归一幅收费仍 \(\ll A^{-.00272+o(1)}+A^{-.00289+o(1)}\)，没有将普通幅选后的有号子集直接说成由 (1) 单调控制。也可在恢复前先对不截的另一组使用 #573。由 (1)、(3) 及 Cauchy，恢复的实际该组与另一真整组的原幅上界为
\[
 \mathfrak B^{-1}\sqrt{(C/F)(K^4D/C+D K^2)}\,C K
       \ \lesssim\ {H^3\over NS}\sqrt{D/F}
                        (1+\sqrt C/K)
       \ \le A^{-.038451+o(1)}.                                      \tag{4}
\]
16 共角用 \(3h-\nu-\sigma+(.167492-f)/2\)；\(\sqrt C\ll K\)。所以普通 (7) 的全部一小素输出（不是每模只取一个 \(\vartheta_p\)）连未截的其它两钟均可实付，最终净余按 (6) 的恢复损和 (4) 较弱者。短 \(\ell\) 只在 (3) 的合法一端二范贡献 \(1/F\)，另一端没有获该因子。

固定本篇的一种真分组后，可同时删两边任一端、p 为 r 或 b 的这些全部积轴。**同端**两种小素交只剩全平凡积，可在一份全 p 二范上用常数投影收缩，仍付；选定各 p 子集亦可分交。**两端**各自出现上述一小素轴时，两组 u 乘积均平凡，因此 (7) 限定的 \(\Xi\ne1\) 令交精确空（用原 signed \(L_u-R_u\) 表示就是两端真常数相抵）。其余四个不同符号的槽选择均可作任一固定分组的独立版本，\(\pm\) 已保在 \(\beta\) 中；本篇不把跨不同配对、只共一个槽的多重交自动并起来。

#### 3. 另一真轴：一端全 t 主，u 处可指定一个非主

在每个原 c 任指定一个非主 \(\kappa_c\bmod u\)，不要求为不同 c 的同一字符；仅在此节考虑 \(\vartheta_{I,t}=1,\ \vartheta_{I,u}=\kappa_c\)。其物理投影是 \(\kappa_c(X_u)\) 乘一个常数 \(M_c\)，故模长仍不依原 \(\ell\)，可用 (3) 的质量。对未截的原两钟，u 真 Gauss、t 的真实 Ramanujan 给
\[
 \sum_c |M_c|\lesssim \sqrt N K^2,\qquad \sup_c |M_c|\lesssim K .
\]
第一式对每一份 \(q\mid t\) 先取 u 上界 \(1/\sqrt u\)（若 \(\beta\) 非 u 单位则该项真零），剩余 t 局部绝对包 \((q/\phi(t))1_{q|\beta}\)。给定原 \(\beta\ne0\) 只除数多 q，余 \(t/q\) 的选择 \(O(S/q)\) 正好抵，最后 \(\sum_u u^{-1/2}\lesssim\sqrt N\)。第二式可用 \({\mathbb E}_{X^*}|V_I|\lesssim K\)：每个原单钟在一个固定 c 的归一全 X 二范至多 \(O(K)\) **平方量**，由 \(SH\ll c\) 使 \(j/s=j'/s'(c)\) 必为真有理等号；定 \((|j|,s)\asymp E\) 的 dyad，单个既约数至多 \(E\) 次表示、全部单标签数 \(\lesssim K/E\)，二根合各 dyad 即得。两钟 Cauchy 完毕。故 \(\sum_c |M_c|^2\lesssim\sqrt N K^3\)，一端此轴与另一整组用原尺度所得
\[
       \frac{H^{5/2}}{\sqrt N\,S\sqrt F}\,N^{1/4}
                         \ \le A^{-.0007925+o(1)}.                    \tag{5}
\]
另一端的同类选择可作其自身的上界；若要同时用不同预选 u 角色的两端交，就在两边各取 (5) 的已证正二范再 Cauchy，不能说交在 \(\Xi\ne1\) 下一概为空。若一端为 (4)、另端为 (5)，t 上全平凡迫 (4) 端亦为常数小素投影，两个正二范同理。投影回未经截幅的成本与 (3) 相同：\(|\kappa_c(X_u)|=1\) 且取的本是一维单位 Fourier 射线，所以即使真短 \(\ell\)，其条件均方仍只花同样 \(C/F\) 质量。若实际 \(\kappa_c=1\) 已含上节全主交，不需将其套非主 Gauss。此节单指定 u，不声称可合全 N 个 u 角色；一般在两个小素皆活动的共同积相位和真正短 \(\ell\) 的 (7) 余项仍未解决。

## 三素：真正两个小素活动时的 u 有号稀图

### 两小素都活动的真实共同积相位：每一张全 t 频率里的 u 稠密双向量、真实短 ℓ 十二矩与有号有限度图

直接在 clockordinarycharacters (7)（原四份单钟真满导子且普通响应）做，不先设任何一处小素为主。以下尤其可只取真正 \(\rho_r,\rho_b\) **都非主**的 \(\rho_t\)，或保全部。与 clockordinarypairaxis 的两小公共位无关；新门均可以随这一**整个**小素公共积位置变化。

#### 1. 两份真实向量和不能删的符号

固定一对真实槽的二二分组。选 \(V_L\) 为左两槽按原号的乘积，\(V_R\) 为另外两槽按**原总乘积的共轭号**所组成的乘积，所以原正负安排是 \(V_L\bar V_R\)；每个槽都使用 (7) 的普通单钟。令 \(A_{c,\rho}(\alpha),B_{c,\rho}(\beta)\) 分别为 \(V_L,V_R\) 在实际乘法角色 \((\rho\bmod t,\alpha\bmod u)\)、\((\rho\bmod t,\beta\bmod u)\) 的归一 Fourier 系数。这意味着它们各自是两份原 \(\widehat U_i\) 按指定完成的角色卷积，不是将四份 Gauss 的相位分别随机化或设为绝对值。两小素上的完整单位正交仅真配**同一** \(\rho\)；按 (7) 带号积 \(\Xi=\alpha\bar\beta\)。真实两份全局能量为
\[
 \sum_c\phi(t)(u-1)\sum_{\rho,\alpha}|A_{c,\rho}(\alpha)|^2
    =\sum_{c,X^*}|V_L(c,X)|^2\lesssim C^2(SH)^2,                     \tag{1}
\]
B 同（原两单钟的完整 L⁴ Hölder，普通响应付过才有这个真实矩）。可跨任意 c,ρ 做 Cauchy，或在每份真 \(\rho\) 预定不同掩码；\(\rho\) 是实际积角色，不是某一单钟的单角色。

写 \(P_w=\sum_\ell w(\ell/P)\) 与
\[
      C_{u,w}(\gamma)=\gamma(-A)\sum_\ell w(\ell/P)\bar\gamma(\ell).
\]
原 \(-A/\ell\) 与原非负光滑紧支 w 不变，P=N/F，ℓ 模 u 无复用且单位。于是 (7) 是
\[
   \sum_c (S/t)\phi(t)\sum_\rho\ \sum_{\alpha\ne\beta}
        A_{c,\rho}(\alpha)\overline{B_{c,\rho}(\beta)}
                          C_{u,w}(\alpha\bar\beta).                    \tag{2}
\]
对角 \(\alpha=\beta\) 正是被 \(I^*\) 以 \(P_w\) 减去的真正常数，不从其中再拿一次 1/F。实际外场若已按上游共同可积模式提取，此处只在该固定真模式内计算，再按原准许的总质量合。

对任一非主 \(\gamma(u)\)，先按 \(\ell\bmod u\) Poisson；除 \(\gamma(-A)\) 外，\(C_{u,w}(\gamma)=(P/u)\tau_u(\bar\gamma)\sum_{h\ne0}\widehat w(hP/u)\gamma(h)\)，有号 h 和 \(\widehat w\) 用 \(\int w(x)e(-x\xi)dx\)；h=0 或 u|h 真零。以 \(F_u=u/P\asymp F\)，可在软截 \(|h|\lesssim F A^\tau\) 后任意小误差。在第六次方按六份**真实非零有号整积** \(k=\prod h_i\) 合，其系数至多除数级、总二能量 \(O(F^6 A^{O(\tau)+o(1)})\)，每个模 u 类有 \(O(1+F^6 A^{6\tau}/u)\) 个整提升。真实非主十二矩遂有
\[
     \sum_{\gamma\ne1}|C_{u,w}(\gamma)|^{12}
          \lesssim P^6(u+F^6).                                        \tag{3}
\]
这是 clockoneline (2),(3) 同一 Poisson 权的第十二矩，亦适用 \(|w|^2\) 这一个固定光滑帽。不能偷用 \(F^6<u\) 或假各个 \(C_{u,w}\) 独立。导出 (3) 时 u 不平均，故下文所有池/图可依当前真实 c、\(\rho_r,\rho_b\) 和两组原表。

#### 2. 全边际都保时，直接对真实非主核做有限度图的有号上界

在每个 \((c,\rho)\) 任给一个 u 的左右角色二部图，最大行、列度均 \(\le D\)。不限制它接触的角色总数；可支在 \(\rho_r,\rho_b\) 皆非主的任意实际范围，允许每一处都不同，亦可依固定两向量预选。只有非主边 \(\alpha\ne\beta\) 按 (2) 入核。给定行或列，商字符 \(\alpha\bar\beta\) 是互异的，故 (3)、Hölder 与 Schur 给真矩阵范
\[
 \left\|{\bf1}_{\rm graph}{\bf1}_{\alpha\ne\beta}
             C_{u,w}(\alpha\bar\beta)\right\|_{\ell^2\to\ell^2}
     \lesssim \sqrt P\,D^{11/12}(u+F^6)^{1/12}.                      \tag{4}
\]
允许每边附任意预定模长≤1 权，因该上界是按真实短 ℓ 的带号 Fourier 系数做的绝对 Schur，不是将原 ℓ 先逐项取绝对。合 (1),(2)，须除 \(u-1\asymp N\)，原完整标尺再乘 \(H^2/S\)。因此 \(D\le A^{.1420}\) 的**所有**这些完整图在真原幅成本
\[
 \frac{H^2}{S}\frac{\sqrt P}{N}D^{11/12}(N+F^6)^{1/12}
     \le A^{-.000748333\ldots+o(1)}.                                \tag{5}
\]
两小素真正共同非主时照样成立；其 u 两边各边际仍可遍全部角色，每 θ 行可取事前完全不同的 \(A^{.142}\) 条边。这不等于任将稠密图或图内已付以外的其它有号限制判为小；若附加限制，则须在同一实际 \((\alpha,\beta)\) 图上使其**行列度与系数**仍满足上界，不能带进取 (1) 之前的一张四单钟联合散图。

#### 3. 比有限度图更宽的真一侧截取：另一侧完全无限度

在每个 \((c,\rho)\) 给一个实际 \(\alpha\)-池 \(E\)，最多 \(M\) 个。取 \(a_\alpha\) 支其上而另一整 \(\beta\) 向量不受限（或在 (1) 中先正交收缩该向量）。对该处真实物理函数 \(\sum_{\alpha\in E}a_\alpha\alpha(-A/\ell)\)，其短窗 L² 由完整 Gram \(C_{u,|w|^2}(\alpha\bar\beta)\) 控；对角 \(P_{|w|^2}\ll P\)，非对角用 (3),(4) 的整池度 M。同一 (2) 可直接作卷积算子：u 单位 Fourier 下归一核 \((u-1)^{-1}C_{u,w}\) 是乘上稀样本上的 \(w(\ell/P)\)（平移或倒置仅为单位置换），归一去掉对角是减去常数 \(P_w/(u-1)\) 的乘法算子。因而从 E 到**全部**另一侧的真范不超过
\[
       O\left(\sqrt{\frac{P+\sqrt P\,M^{11/12}
                                  (u+F^6)^{1/12}}{u-1}}
                         +\frac{P_w}{u-1}\right).                     \tag{6}
\]
例如不借对偶语法：将左向量反演到物理 \(X_u\)，先乘真实 w；乘积完整 L² 的平方即 \((u-1)^{-1}\sum_\ell |w|^2|\sum_E a_\alpha\alpha(-A/\ell)|^2\)，用上段 Gram、再与右全向量 Cauchy。另减的均匀矩阵是 \(P_w/(u-1)\) 倍恒等。这里必须保原 w 或 \(|w|^2\)，不把 \(\sum_\ell\) 改全 u 又丢去 1/F。

于是对每个单独的真 \(c,\rho\) 可按数据任意选**整整一侧** \(M\le A^{.1330}\) 项，另一侧所有 β 均同原保。原归一幅乘 (1) 后真正指数
\[
   2h-\sigma+\tfrac12\max\left(-f,\,
      (j_0+\eta)/2 +[11(.1330)+\max(\nu,6f)]/12-\nu\right)
                    \ \le -.001132166\ldots .                         \tag{7}
\]
(5) 的共同角为 \(2h-\sigma+(j_0+\eta)/2+[11(.1420)+\max(\nu,6f)]/12-\nu\)；16 角仍取 \(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0=.166050\) 或 \(\pi/3\)。隐含软损按各严格余量选定。

特别地分别选 A、B 在**此处**真正最大的 M 个系数，各先投掉再作下一步；共同矩形的交由 (6) 把另一端也收缩得到，故是真望远镜，不假任意有号图的子集可放大。再对上文的一个有限度图用 (5)，已投向量各自仍满足 (1)。由此同一满导子、两小处都真正活动且匹配的普通问题可同时只看双方去峰后本身的真实稠密 u 向量：逐元 \(|a_\alpha|\le M^{-1/2}\|A_{c,\rho}\|_2,\ |b_\beta|\le M^{-1/2}\|B_{c,\rho}\|_2\)，以及所选有号图的补。所付部分并非要求整体 \(\Xi=\alpha\bar\beta\) 落入对所有 \(\rho_t\) 通用的一小族。两个分散向量仍可能在短 ℓ 的乘法 Fourier 上相干；(7) 不以逐元平坦作随机性假设，未知大度图/一般稠密配对依然开放。

## 三素：全宽低素协方差与较短物理对角别名

### 真实短 ℓ 的小素伸缩矩阵：普通全宽 u 双谱的单边协方差、两侧非分离交叉和唯一的短行别名

直接用 clockordinaryuoperator (1),(2) 的**原**普通满导子，未另选一个正母。固定任一实际 \(c=ut,\ t=rb\)、同一个真积角色 \(\rho\bmod t\)（可在 r,b 两处全非主）。记该处真实向量为 \(a_\alpha,b_\beta\)，其复物理反演为 \(f(x)=\sum_\alpha a_\alpha\alpha(x)\)、\(g(x)=\sum_\beta b_\beta\beta(x)\)（x 在 \(U_u=\mathbf F_u^*\)）。在本稿 \(\|\cdot\|_2\) 是**未归一**完整 x 计数范数，故 \(\|f\|_2^2=(u-1)\sum|a_\alpha|^2\)。原来的稀处及参照精确为
\[
 {\cal K}(f,g)=\sum_{\ell}w(\ell/P)f(x_\ell)\overline{g(x_\ell)}
       -\frac{P_w}{u-1}\sum_{x\in U_u}f(x)\bar g(x),
 \qquad x_\ell=-A/\ell\pmod u,\quad P_w=\sum_\ell w(\ell/P).          \tag{1}
\]
\(w\) 为原事前固定光滑正帽，支在 \(\ell\asymp P=N/F\)，不同真 \(\ell\) 给不同的单位 x。写 \(k_{\alpha\beta}=a_\alpha\bar b_\beta{\bf1}_{\alpha\ne\beta}C_{u,w}(\alpha\bar\beta)\)，即 (1) 全部真非主边之和，仍有原 \((\alpha\bar\beta)(-A)\)。\({\cal K}[h]=\sum_{\alpha,\beta}k_{\alpha\beta}h(\alpha,\beta)\)；\({\cal K}[1]={\cal K}(f,g)\)。以下每一新权均先由这个真实 Fourier 等式逐项定义，再作物理运算。各行乘回 \(v_c=(S/t)\varphi(t)\) 后由上稿 (1)
\[
 \sum_{c,\rho} v_c\|f\|_2\|g\|_2\lesssim C^2(SH)^2,\qquad
 C^2(SH)^2/\mathfrak B=H^2/S\le A^{.006734+o(1)}.                   \tag{2}
\]
预定任一行子集、每处相异的投影或模长不超 1 的行系数皆可。一旦在该处选定，就不随所求 \(\alpha,\beta\)（显式特征测试除外）、\(x,\ell\) 临时换矩阵。令 \({\cal P}\) 是正素数 \(p\in[L,2L]\)，\(M=\#{\cal P}\asymp L/\log L\)。均小于 u、本项目的任何内素或外素，无需将原 \(\ell\) 设为素。对 u 角色写实际单位向量 \(z_\alpha=M^{-1/2}(\bar\alpha(p))_{p\in\mathcal P}\)。

#### 1. 单边完整幅上的任意矩阵二次探针，并非一个稀角色图

先取 \(L=A^{.0230}\)，故在硬素窗内 \(O(L^2P)<u\)（真实 \(\log_A F\ge.047041\)）。在每个 \((c,\rho)\) 任择复收缩 \(\Pi\) 于 \(\mathbf C^{\cal P}\)。令 \(h_\Pi(\alpha)=z_\alpha^*\Pi z_\alpha,\ d_\Pi=\operatorname{tr}\Pi/M\)。\(S_\Pi\) 为 u 乘法 Fourier 乘子 \(h_\Pi-d_\Pi\)，其在实际物理群的**精确式**为
\[
 S_\Pi f(x)=\frac1M\sum_{p\ne p'}\Pi_{pp'} f(px/p'),\qquad
       \|R S_\Pi f\|_2\lesssim M^{-1/2}\|f\|_2,\quad
       (Rf)_\ell=f(x_\ell)\ \ (\ell\in\operatorname{supp}w).          \tag{3}
\]
对角 \(p=p'\) 在**同一行**确给 \(d_\Pi f(x)\)。证明真短行不等式：把每个 \(\ell\) 先分 \(p\nmid\ell\) 与 \(p\mid\ell\)。第一类对 p 作 Cauchy，再用每个固定 p 的行二范 \(\sum_{p'}|\Pi_{pp'}|^2\le1\)，所得平方不超过 \(M^{-1}\sum_{\ell,p,p'\ne p}|f(-A p/(p'\ell))|^2\)，保 \(p\nmid\ell\)。若两个有理数在模 u 相同，交叉积皆 \(O(L^2P)<u\)，故字面相等；因 p 不除真分母 \(p'\ell\)，非零既约分子给 p，整个分母仅有除数多种 p′、ℓ。所以这部分 \(\lesssim M^{-1}\|f\|_2^2\)。第二类对 p 的 Cauchy 只用实际 \(\ell\) 的除数数，前系数是 \(M^{-2} A^{o(1)}\)。置 \(\ell=p n\)，真地址为 \(-A/(p'n)\)，\(p'n\asymp P<u\)；给定它，p′,n 除数多，p 至多 M 个。故也是 \(\lesssim M^{-1}\|f\|_2^2\)。两正范相加得 (3)，对另一端应用共轭或直接互换 f,g 得同式。软因子下文统一可吸。

据此 \(|{\cal K}[h_\Pi(\alpha)-d_\Pi]|\lesssim (M^{-1/2}+F^{-1})\|f\|_2\|g\|_2\)。第一项在 (1) 真实 w 中用 (3)，第二项仅用全物理单位 Parseval、\(\|S_\Pi\|_{\rm op}\le2,\ P_w/(u-1)\ll F^{-1}\)。它作用在**整整一个原宽谱**，两处小素同一 \(\rho\) 和原 \(\Xi\ne1\) 始终在；另一侧是任意真实全向量或其收缩，不限制行列度。甚至令
\[
 {\bf M}_{c,\rho}=\sum_{\alpha,\beta}k_{\alpha\beta}
                   (z_\alpha z_\alpha^*-I/M).
\]
矩阵迹类对偶允许在每实际行选极分解的收缩、相位亦在该行，于是
\[
       \mathfrak B^{-1}\sum_{c,\rho}v_c\|{\bf M}_{c,\rho}\|_{S_1}
          \lesssim \frac{H^2}{S}(M^{-1/2}+F^{-1})
          \le A^{-.004766+o(1)}.                                     \tag{4}
\]
B 侧同。这里 \({\bf M}\) 是原**有号**权的矩阵，不说有正概率分布。对任一事前或按数据选的半秩正交投影 \(d_\Pi\sim1/2\)，可把未计小误差的原幅换成 \(d_\Pi^{-1}h_\Pi(\alpha)\) 所加权的真幅；另一侧亦可依自己原表这样换，因两乘子各自有界，按次应用 (3)。这不是说未旋转的 \({\cal K}[1]\) 自身为小。

可具体由真实两向量而非举一个抽象投影。在每行令 \(\Sigma_A=\sum |a_\alpha|^2z_\alpha z_\alpha^*/\sum|a_\alpha|^2\)，\(\Sigma_B\) 类同；零端不必处理。取 \(\omega=A^{-.0040},\ J=\lfloor M\omega\rfloor\)，\(\Pi\) 为 \(\Sigma_A+\Sigma_B\) 的 J 个最大特征方向。其 d≤ω。删两边各自全部 \(h_\Pi(\alpha)>2\omega\) 的实际角色：在该真实集合把单边向量换成 \(a_\alpha{\bf1}_{h>2\omega}/(h_\Pi(\alpha)-d_\Pi)\)，二范至多原来的 \(1/\omega\)，再按 (3),(4) 及一次望远镜，付完**整个**带有任意多另一端 β 的删支，归一 \(\le A^{-.000766+o(1)}\)。没有事前假定所删角色的基数。新余向量 \(a',b'\) 相对各自**原**能量的特征协方差真正对所有方向分散：
\[
 \left\|\frac{\sum |a'_\alpha|^2z_\alpha z_\alpha^*}
                         {\sum|a_\alpha|^2}\right\|_{\rm op}
       \ll \omega+J^{-1}\ll A^{-.0040+o(1)}                           \tag{5}
\]
（B 同）。\(\Pi\) 内用每个保留 z 的投影平方 \(\le2\omega\)，补部用原 \(\Sigma_A+\Sigma_B\) 的第 \(J+1\) 个本征值 \(\le2/(J+1)\)；两块通过实际正二范三角合。这比只说每个 \(|a'_\alpha|\) 小不同：它对所有辅助小素线性组合同时成立。可从上稿已去各端最大项的实际向量开始；若还保一个上稿 (5) 已付的有限度图的补，则先在**全部边**执行，再独立用该稿对相同被删/保留的单边掩码与有限度交重新支付。任意未知的共同二端散图不享有 (3),(4)。

#### 2. 真非分离的两侧矩阵探针：不能丢双坏的同素短行

现在可用 \(L=A^{.0460}\)，只需 \(O(LP)<u\)；M 与 z 相应更新。对仍为收缩的 \(\Pi\)，定义两侧的真正非分离权
\[
 h_\Pi^\times(\alpha,\beta)=\frac1M\sum_{p,p'}\Pi_{pp'}\alpha(p)\bar\beta(p').
\]
这是两真实角色向量的矩阵系数（即 \(z_\alpha^*\Pi z_\beta\)），不把相反小素或 \(\rho\) 的两份谱独立随机化。若 \(\Pi\) 不可分、任意高秩，亦同。直接把 (1) 的**稀项**乘入此权，得
\[
 \frac1M\sum_{\ell,p,p'} w(\ell/P)\Pi_{pp'}
             f(px_\ell)\overline{g(p'x_\ell)} .
\]
逐端 \(p\nmid\ell\) 称好，\(p\mid\ell\) 称坏。好向量在 \((\ell,p)\) 的全二能量 \(\lesssim\|f\|_2^2\)：\(p/\ell\) 既约，一个真 \(O(LP)<u\) 交叉乘即射入。坏向量二能量 \(\lesssim M\|f\|_2^2\)，因 \(\ell=pn\) 给同一地址 \(-A/n\)，每 n 至多 M 次。每 ℓ 的坐标投影与收缩 \(\Pi\) 的混合范≤1（共轭/转置不改范），于是好/好费用 \(O(1/M)\)、好/坏与坏/好各 \(O(M^{-1/2})\)，都乘两端真实全二范。这里从未将原 ℓ 总质量错作 M 次均匀平均。

双坏的**非对角**由 \(p\ne p'\) 均为素，将 \(\ell=pp'n\) 严格写回，每一原项正好计一次。此时真权 \(w(pp'n/P)\)、f/g 分别在 \(-A/(p'n),-A/(p n)\)。对 \(n\asymp P/L^2\) 可用光滑 w 在对数变量的统一 \(L^1\) Fourier，将 pp′n 三方分离；若该 n 段无正整点则为空。固定 n、模式，内矩阵 \(\Pi-\operatorname{diag}\Pi\) 范至多 2，两个真向量含模一 Mellin 因子。再以 \(\sum_{p,n}|f(-A/(pn))|^2\lesssim\|f\|_2^2\)（\(pn\asymp P/L<u\)，按非零整数除数还原）及 B 侧同式，真非对角双坏费用 \(O(M^{-1})\)。同素对角则**不能**由以上射入删除：\(\ell=pn\) 给两侧同一 \(x_n=-A/n\)。综之得完整原式
\[
 {\cal K}[h_\Pi^\times]=
  \sum_{n\ge1}\left[\frac1M\sum_{p\in\mathcal P}\Pi_{pp}w(pn/P)\right]
                  f(-A/n)\overline{g(-A/n)}
  +O((M^{-1/2}+F^{-1})A^{o(1)}\|f\|_2\|g\|_2).                      \tag{6}
\]
整单位参照在 \(\alpha=\beta\) 才检测，它的真权 \(h_\Pi^\times(\alpha,\alpha)=h_\Pi(\alpha)\) 模≤1，独立支付 \(P_w/(u-1)\)；不以 (6) 的短 n 假代 Xi 主栏。若要将右侧另中心化，新增均匀项仅 \(O(P/(L(u-1)))\) 倍两范。右侧短行 \(n\asymp P/L\) 是未估实际较短窗，符号与 \(\Pi_{pp}w(pn/P)\) 都必须保。特别**零对角** \(\Pi\) 的整个非分离原幅（α、β 和两小素的共同频率可各自稠密）按 (2) 已付 \(\le A^{-.016266+o(1)}\)。任意 \(\Pi\) 则只称等价到 (6) 的真实对角，并非全小。每处同时选极分解也给精确陈述：把 \(\sum k_{\alpha\beta}z_\beta z_\alpha^*\) 减去 (6) 所给实际短 n 的对角矩阵，合其迹类范数有同样误差。本式可在 (5) 的两端已做**单边**截取后原样应用；若还剩未知双端联合掩码，则没有这份精确展开。

额外可识别的对角检验：若 \(\Pi_{pp}\) 在真素 p 从小到大的前缀和上界 \(M\varepsilon\)，按 p Abel 分部、真实 \(w(pn/P)\) 的一致有界总变差，每一 n 的括号 \(\ll\varepsilon\)。短 n 均单位互异，附加误差 \(\ll\varepsilon\|f\|_2\|g\|_2\)；例如 \(\varepsilon=A^{-.009}\) 时该整幅仍严格过线。无前缀假设保开放的平滑短行。本稿的精确协方差/高秩跨侧反馈均不等于 \(h\equiv1\) 已付；剩余是 (5) 双方真正低素特征分散而仍可在同一短 ℓ 上有符号相干的全宽幅。

## 第一盒：原固定层全部连续 Eisenstein 谱

### 原固定层谱均方的整个连续 Eisenstein 支已付（不是离散 Maass 谱）

在 (668′) 的真实四个符号平方上分别按 (668′) 末段选择相反符号的抬升；这只作根范三角。每个实际 \(s,t,w=\xi u\)、\(v\in[M,3M]\)、全部真 \(w\) 位定点/平均及 \(t\) 位 \(\zeta\)，本文估的均是**经过经典 Kuznetsov 后的连续谱振幅**。实际两端 \(j,k\ne0,(jk,w)=1\)，保留 \(\alpha_j=b_u(j)\) 的真实分离模式、\(\|\alpha\|_2^2\lesssim R,\,\|\alpha\|_\infty\lesssim1\)，\(\beta_k=W(k/K)\Lambda_{s,t,\zeta}(k)\)，\(\|\beta\|_\infty\lesssim L,\ K=tH,\ L=R/H\)。\(\zeta\ne0\) 时 \(\|\beta\|_2^2\lesssim KL\asymp R^2\)：按模 \(t\) 的完整周期 Parseval 及 \(K\gg t\)；\(\zeta=0\) 时 \(\|\beta\|_2^2\lesssim R^2L\)，仍足。全篇软因子为 \(A^{o(1)}\)；实分离模式的外系数有任意阶衰减，高阶导数在软截内可吸。设 \(Q=|Q_0-wv|\asymp wP^2\) 记相应正频率绝对值，真实定点下 \((Q,w)=1\)，但证明亦含不单位 \(Q\)。本文不以 \(p\mid jk-j'k'\) 限制此比较。

#### 1. 每个真实 cusp 交叉系数的层权，含不单位 \(Q\) 和 \(\vartheta=0\)

采用 Fourier 展开为 \(\sqrt y K_{i\vartheta}(2\pi |n| y)e(nx)\) 的系数 \(\rho_{\mathfrak a}(n,\vartheta)\)。标准异号 Kuznetsov 的连续项是 \(O(1)\) 常数乘各 cusp 的 \(\int \check{\mathcal B}_\varphi(\vartheta)\rho_\mathfrak a(j,\vartheta)\overline{\rho_\mathfrak a(Qk,\vartheta)}\,d\vartheta/\cosh(\pi\vartheta)\)（等价的相位约定不影响以下；在实偶的 level 1 系数中同时只留一个与 \(n\) 无关的相位）。\(\check{\mathcal B}_\varphi=C\cosh(\pi\vartheta)\int K_{2i\vartheta}(x)\varphi(x)dx/x\)。可比 [Pascadi, Lemma 3.5/(3.27)](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of-n21/DC9B30CB4824955671C7B018C473863A) 的归一，或直接换 \(\sqrt y K\) 展开。取 \(s_0=1/2+i\vartheta\)。[Young, Theorem 6.1 (6.1) 和 Proposition 4.1](https://arxiv.org/pdf/1710.03624) 对平凡特征、方自由 \(w\) 的各 \(1/f,\ f\mid w\)，给
\[
 E_{1/f}(z,s_0)=
 \frac1{w^{s_0}}\prod_{\rho\mid w}(1-\rho^{-2s_0})^{-1}
 \sum_{a\mid f,\ b\mid w/f}\frac{\mu(a)\mu(b)}{(ab)^{s_0}}\,
             E((bf/a)z,s_0).                                         \tag{669′}
\]
这里 \(N''=w/f,\ (f,w/f)=1\)，原两个 primitive character 必皆平凡。Level 1 的归一系数
\(\rho_1(n,\vartheta)/\sqrt{\cosh\pi\vartheta}=c(\vartheta)\tau_{i\vartheta}(|n|)\)，
\(\tau_{i\vartheta}(n)=\sum_{xy=n}(x/y)^{i\vartheta}\)，\(|c(\vartheta)|\ll |\zeta(1+2i\vartheta)|^{-1}\ll\log^{O(1)}(2+|\vartheta|)\)（原 \(\Gamma(1/2+i\vartheta)\) 的模平方是 \(\pi/\cosh\pi\vartheta\)）。在 \(\vartheta=0\) 逆 zeta 连续取零，不以 \(1/\vartheta\) 加损；两端负 \(n\) 的 level 1 偶系数相同。\(E(Bz)\) 的系数是 \({\bf1}_{B\mid n}\sqrt B\,\rho_1(n/B,\vartheta)\)。左端 \(j\) 真 \(w\)-单位，故 (669′) 唯 \(a=f,b=1\)；右端 \(B=bf/a\) 的门因 \(k\) 真单位等价 \(B\mid Q\)。两端除 \(\cosh\) 后，除仅依 \(\vartheta,f,a,b,w\) 且有界软的系数，实际每项是
\[
 \frac{1}{w a}\,\tau_{i\vartheta}(|j|)
                      \tau_{i\vartheta}((Q/B)|k|),\qquad
 \frac{\sqrt{bf/a}}{w\sqrt{fab}}=\frac1{wa}.                         \tag{670′}
\]
特在原单位定点 \(B=1\)；对非单位 Haar 角亦无层损。所有 cusp 和除数仅常数多。

#### 2. 原两帽的连续二次：本原有理比的真实间距与重数分开

若 \(n\asymp J\)，对任何有限权 \(a_n\) 及 \(U\ge1\) 有
\[
 \int_{-U}^U\left|\sum_{n\asymp J}a_n\tau_{i\vartheta}(n)\right|^2d\vartheta
 \ \lesssim\ J\|a\|_2^2+U J\|a\|_\infty^2 .                         \tag{671′}
\]
这里和下文都只需参数多项式范围；对真实小段、孔、实模式乘子同样成立。将 \(x=e x_0,y=e y_0,(x_0,y_0)=1,\ e\asymp E\) 按倍段。先固定 \(E\)，每个 \(\log(x_0/y_0)\) 只出现一簇，簇平方和的两界是 \(E\|a\|_2^2 A^{o(1)}\) 与 \(J\|a\|_\infty^2 A^{o(1)}\)。第一由簇长 \(O(E)\) 并且给定 \(n=e^2 x_0y_0\) 只有除数多个三元组；第二因 \(x_0y_0\ll J/E^2\)，最多 \((J/E^2)A^{o(1)}\) 簇。两较近不同的既约比，其交叉积 \(x_0 y_0'\asymp x_0'y_0\ll J/E^2\)，整数交叉差非零，故 log 频在 \(\gg E^2/J\) 尺分离（不近的当然满足）。连续大筛给 \(U+J/E^2\)；\(U\) 用第二簇界，\(J/E^2\) 用第一，合段证 (671′)。亦可由光滑直线傅里叶窗与行和直接得同式。

取 \(U=A^{.160}\)。对真 \(|j|\asymp J\) 权应用 (671′)，得 \(JR\)；因为 \(U<R\)，即使真实 j dyad 特短也可用上述整 \(R\) 限。对右端用**level 1 真 Hecke 恒等式**
\[
 \tau_{i\vartheta}((Q/B)|k|)
 =\sum_{\substack{d\mid Q/B\\d\mid k}}\mu(d)
         \tau_{i\vartheta}(Q/(Bd))\tau_{i\vartheta}(|k|/d).
\]
前一因子逐点至多 \(\tau(Q)\)；\(|k|\asymp K_1\) 时其余变量长 \(K_1/d\)，权正是原 \(\beta_{dk'}\)，无任意解耦/对 \(t\mid d\) 假横向均匀。用完整真 \(\|\beta\|_2^2\) 上包这个子集，且 \(U L^2<R^2\)，得
\[
 \int_{-U}^{U} \Big|\sum_{k\asymp K_1} \beta_k
             \tau_{i\vartheta}((Q/B)k)\Big|^2d\vartheta
 \ \lesssim\ K_1 R^2\quad(\zeta\ne0),\qquad
 \ll A^{o(1)}K_1R^2 L\quad(\zeta=0).                               \tag{672′}
\]
符号段各自已固定，负指标用绝对值；可乘任一共同复幂实模式 \(j^{-i\tau/2},k^{-i\tau/2}\) 或模一等项，不改变两个 norm。若取 Mellin 实部产生 \((|j|/J)^{-1/2},(|k|/K_1)^{-1/2}\)，同理。

#### 3. 真 \(K\)-变换先分离再用 (671′)，全 v 一致

令 \(X=4\pi\sqrt{Q J K_1}/(wP)\asymp\sqrt{J K_1/w}\)，仍提原 \(w\sqrt P\)。每 \(j,k\) 的模数平滑使测试函数为 \(\psi(x/X_{jk})\)，\(X_{jk}=X\sqrt{|j|/J}\sqrt{|k|/K_1}\)，\(\psi\) 紧支正半轴、统一可积实导数。在 \(K_{2i\vartheta}\) 的 Mellin 线上取 \(\Re z=1\)；对应因子为 \(X_{jk}^{-1-i\tau}\) 乘 \(\psi\) 的 Schwartz Mellin 和
\[
   2^{z-2}\cosh(\pi\vartheta)
        \Gamma(z/2+i\vartheta)\Gamma(z/2-i\vartheta),\quad z=1+i\tau.
\]
其模有绝对上界：\(\cosh(\pi\vartheta)^2\le
 \cosh(\pi(\vartheta+\tau/2))\cosh(\pi(\vartheta-\tau/2))\)。
故有公共可积 \(\tau\) 后每端准许先真正变成单一 \(\tau\)-模、整体前因 \(O(1/X)\)。这**不**是对 Bessel 只作点态上界后再擅保 j,k 符号。\(|\vartheta|>U\) 的尾任意幂小：正规化换 \(((x\partial_x)^2-x^2)^n\) 到紧支测试函数并除 \((-4\vartheta^2)^n\)；各有限新 profile 的 Mellin 同上，代价 \(\ll (1+X^2)^n/|\vartheta|^{2n}\)，\(X\le A^{.1353875+o(1)}\)。乘除数/对数规模的两系数、整 j,k 多项式数、\(1/X\) 仍可吸尽。小 \(X\) 不移动 Mellin 线/不需排 \(\vartheta=0\)。

在 \([-U,U]\) 做真连续 Cauchy、(671′),(672′)。对每个**真实 v**和真帽有
\[
 |\mathcal E_{\rm raw}(v;J,K_1)|
 \ \lesssim\ \frac{w\sqrt P}{w X}
       (JR)^{1/2}(K_1R^2)^{1/2}
 \ \asymp\ \sqrt{wP R^3}\qquad(\zeta\ne0);                         \tag{673′}
\]
\(\zeta=0\) 的平方多 \(L\)。log 段及实模式均可根三角。用 (668′) 的真实 \(H^2/(w t^2)\) 和完整 \(v\) 平均，定 \(w,s,t\) 的原基准 \(\sum_{p\ {\rm true}} c\asymp wP^2 A^{o(1)}\)（非逐 p、非任意稀标签自己的基准），得其相对平方费用
\[
 \frac{H^2 R}{C}\le A^{-.064335+o(1)}
 \quad(\zeta\ne0),\qquad
 \frac{H^2 R L}{C}\le A^{-.036435+o(1)}\quad(\zeta=0).             \tag{674′}
\]
这甚至不需给 \(\zeta=0\) 再取 \(1/t\)。由每个原正父的 \(v\) 二范三角可从 (668′) 的**充分上界**去掉整个连续振幅（含与未估 cusp 谱的交）；未断言替代线性模和与最初主项严格恒等。一般离散 Maass 谱含全部同层高密度实参数，尚开。非平凡的离散谱不能用 \(\tau_{i\vartheta}\) 或本稿的 \(1/w\) 四 cusp 合冒充。

## 第一盒：原单位定点完整 level-one 旧离散层

### 固定层真离散谱第一次原权支付：整个 level-one 旧空间（合实际两内素与 v，不是逐 q）

只从 (668′) 的**真实单位定点** \(z=A(w), (A,w)=1\) 开始；也适用于固定 \(w\) 后与 \(s,t\) 无关的固定单位 \(z\)。\(\zeta=1\) 是主用。七个原非空平均已有各自的其它比较，不把这里的两个内素类数用于随 \(q\) 改换的角/非单位 \(z\)。真正水平 \(\ell\mid w=\xi u\) 指 Maass 新形式的最小导子，非 \(q=(s,t)\) 的某个素。以下在 (668′) 真四个符号段根范内分别可选异号，令 \(|j|\asymp J,\ |k|\asymp K_1,\ Q=|Q_0-wv|\asymp wM,\ M\asymp P^2\)。每段始终 \((jkQ,w)=1\)。

#### 1. 真旧基与全 p 档的几何作用合到哪里

用未按群指标除掉的常规双曲 \(L^2\) 内积。对 \(\Gamma_0(\ell)\) 的 L² 归一的 Maass 新形式 \(f\)，写 \(h_f=|\rho_f(1)|^2/\cosh(\pi\kappa_f)\) 且 \(\rho_f(n)=\rho_f(1)\lambda_f(n)\) 对正单位 n，负 n 的反射奇偶是一个与指标无关、至多模一的因子。由 [Young §10.1–10.2 (10.3)](https://arxiv.org/pdf/1710.03624) 的 Maass 旧包及 [Petrow–Young §2.2 (2.5)–(2.8)](https://arxiv.org/pdf/1608.06854) 的方自由 Gram，可直接算如下。令 \(m=w/\ell\)，旧列 \(f(dz),\,d\mid m\)，基准指标 \(\nu(m)=\prod_{\rho\mid m}(\rho+1)\)。其 Gram 除 \(\nu(m)\) 是每个 \(\rho\mid m\) 的 \(\left(\begin{smallmatrix}1&\eta_\rho\\\bar\eta_\rho&1\end{smallmatrix}\right)\) 的张量，\(\eta_\rho=\sqrt\rho\,\lambda_f(\rho)/(\rho+1)\)；这是 Atkin–Lehner 分解/Hecke 双陪集内积，与权零实谱同样成立。真两端单位，故只有 \(d=1\) 的未正交列在 Fourier 系数上非零；对完整正交旧基收包后的系数是
\[
 H_{w,\ell,f}\,h_f\,\lambda_f(j)\lambda_f(Qk),\qquad
 H_{w,\ell,f}=\nu(m)^{-1}\prod_{\rho\mid m}(1-|\eta_\rho|^2)^{-1}
            \ll \ell/w.                                               \tag{675′}
\]
真素大且通常的有限素 Kim–Sarnak 界给 \(|\eta_\rho|\ll \rho^{-1/2+7/64}\)。若两 Fourier 系数的约定都有同相而非共轭，仅多一个随 f 的模一相位，可入下文谱权。这里未把某一旧 lift 当作新基，也没有假定 \(h_f\) 对所有 f 都等于 \(1/\ell\)。

\(X\asymp\sqrt{J K_1/w}\)。沿 (673′) 的 \(\Re z=1\) 真 \(K_{2i\kappa_f}\) Mellin 先实分离 \(j,k,Q\)，提出 \(O(1/X)\)，各模式其余谱乘子一致有界，且**不依真实 \(s,t,Q\)**。实谱用 \(T=(1+X)A^\epsilon\) 截断：同 (673′) 的 Bessel ODE 和任高次对 \(|\kappa_f|>T\) 的 \(((1+X^2)/\kappa_f^2)^n\)；谱大筛的单点式（两端指数多项式）保证 dyad 尾任意幂小。例外 \(\kappa_f\in i[-7/64,7/64]\) 在同一 bounded multiplier 内：两 Gamma 实部 \(1/2\pm\Im\kappa_f\) 留开零、\(\cosh(\pi\kappa_f)\asymp1\)。小 \(X<1\) 取 \(T=A^\epsilon O(1)\)，仍带原 \(1/X\)；因此最后保有 \(\ell/J\) 项。普通所用 [Pascadi Lemma 3.9（含例外，亦见文后注）](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of-n21/DC9B30CB4824955671C7B018C473863A) 在 \(\infty\) 对 \(|\kappa|\le T\) 为 \(T^2+Y/\ell\)。以非负性限到 exact 新形式、单位正索引无损，取伴随得其真实对偶。

特别是 (594′) 在固定 u、w 的**全源** \(\alpha_j\) 除可积实模式不依 q；实际的任意外 \(s,t\) 有界标量只在原正比较放宽。设 \(A_f=\sum_{j\asymp J}\widetilde\alpha_j\lambda_f(|j|)\) 含真 \(w\) 单位门及 Mellin 单模。负指标奇偶可提出。除 \(w\sqrt P(\ell/w)/X\) 后，内振幅为 \(\sum_k \widetilde\beta_{q,k}B(Q,|k|)\)，其中
\[
 B(Q,k)=\sum_{|\kappa_f|\le T}^{\mathrm{exact}\ \ell} h_f m_f A_f\lambda_f(Qk),
 \qquad |m_f|\lesssim1.                                               \tag{676′}
\]
共同实模式和符号的剩余有界 \(Q\)-外因可在正二范去掉；\(m_f\) 可依 \(\ell,w,J,K_1\)、实模式、\(\kappa_f\) 但不依 \(s,t,k,Q\)。在所有真 \(s,t,v\) 构成的同一范数先 Minkowski，绝不由每一行随意重选模式。

#### 2. 先在真 \(k\) 表 Cauchy，之后才有 \((wM)^{-1}\) 的全正 \(Q\) 平均

\(\widetilde\beta_{q,k}\) 仍是 (673′) 的真 \(W(k/K)\Lambda_{s,t,\zeta}(k)\) 乘一致有界的模式，\(K=tH\)；故逐原 q 的二范平方 \(\lesssim R^2\)（\(\zeta=0\) 多 L）。在每个实际 \((s,t,v)\) 只用这份 Cauchy 上包原 \(k\) 有号和为 \(R^2\sum_{k\asymp K_1}|B(Q,k)|^2\)；此时 \(t\) 依赖已合法消掉，\(|k|\) 在共同 dyad。现在给定整数 \(Q\asymp wM\)，必有 \(stQ\equiv \pm z(w)\)，真实 \(s,t\sim R\) 形成的正积只 \(O(1+R^2/w)\) 个整数，每积有除数多个两素有序分解；对每真 \(q,Q\) 的 \(v\) 唯一。因 \(R^2\gg w\)，原真实合 \(q,v\) 除 \(R^2 M\) 可以在这张非负表上**一次**换成 \(A^{o(1)}(wM)^{-1}\sum_{Q\asymp wM,(Q,w)=1}\)。有限真实 q 形状/素/实帽取大用原整预算；不称逐 \(q\) 或任意稀 q 自己的预算成立。

#### 3. 真 Hecke 除数和与两次同层谱筛

单位索引给 \(\lambda_f(Qk)=\sum_{d\mid(Q,k)}\mu(d)\lambda_f(Q/d)\lambda_f(k/d)\)。这在真 \(\beta\) Cauchy **之后**才用；真实被 \(t\) 整除的 \(d,k\) 不需再说 \(\Lambda\) 均匀。对各 \(Q,k\) 先以 \(\tau((Q,k))\) 软价 Cauchy，写 \(k=d k_0,\ Q=d n\)，保 \(w\) 单位或在正和放大。固定 \(d,k_0\) 对 \(n\asymp wM/d\) 用 (675′) 中 **原 \(\ell\) 层**谱系数的对偶大筛：
\[
 \begin{aligned}
 \sum_{Q,k}|B(Q,k)|^2
 &\lesssim \sum_{d\ll K_1}\left(T^2+\frac{wM}{d\ell}\right)
       \sum_{f} h_f |A_f|^2
              \sum_{k_0\ll K_1/d}^{(k_0,w)=1}|\lambda_f(k_0)|^2\\
 &\lesssim \frac{wM K_1}{\ell}\,
             (T^2+J/\ell) R.                                         \tag{677′}
 \end{aligned}
\]
具体对偶向量在 \(\sqrt{h_f}\lambda_f(n)\) 的矩阵上为 \(\sqrt{h_f}m_f A_f\lambda_f(k_0)\)，故只有一份 \(h_f\)。Ramanujan **仅平均** \(\sum_{n\le y,\,(n,w)=1}|\lambda_f(n)|^2\lesssim y\) 在此全族一致：非坏素 Euler 系数被非负的 \(L(\sigma,f\times\bar f)\) 逐项支配，取 \(\sigma=1+1/\log A\)，[Li 的无条件凸性界 Theorem 2](https://arxiv.org/pdf/0904.0850) 使该值 \(A^{o(1)}\)，因导子与 \(|\kappa_f|\) 多项式有界且只有简单极点。再合 d，\(T^2\ll wM/\ell\) 即使 \(\ell=w\) 亦成立；不用逐 \(d\) 声称第一项一定小。最后一次原 \(\ell\) 层 \(j\) 谱筛付 \((T^2+J/\ell)\sum|\widetilde\alpha|^2\lesssim (T^2+J/\ell)R\)。

因此在原 \(s,t\) 的一整 dyad 和 \(v\) 平均上的原 raw 谱二范平方有
\[
 \begin{aligned}
 \operatorname{Avg}_{q,v}|\mathcal M_\ell|^2
 &\lesssim \frac{P\ell^2}{X^2}\frac{R^2}{wM}
             \frac{wM K_1}{\ell}(T^2+J/\ell)R\\
 &\lesssim wP R^3\left(1+\frac{\ell}{J}+\frac{\ell K_1}{w}\right).
                                                                        \tag{678′}
 \end{aligned}
\]
原 \(\zeta=0\) 多一份 \(L\)。按 (674′) 恢复真每行 \(H^2/(w t^2)\asymp H^2/(wR^2)\)、\(v\) 的 \(1/M\)、全真实 p 标尺和 q 数 \(R^2\)。**整个 \(\ell=1\) 的旧离散谱、全部真实 \(J,K_1\)** 的相对平方费用
\[
 \frac{H^2R}{C}(1+K/w)\le A^{-.041380+o(1)}
 \quad(\zeta\ne0);
 \qquad \le A^{-.013480+o(1)}\quad(\zeta=0).                        \tag{679′}
\]
此处 \(K/w\) 最坏 .022955，\(\zeta=0\) 可加 .027900，未算 \(1/t\)。这是把该**整个 signed 旧空间振幅**从 (668′) 的同一正根范充分上界中付掉，不是宣称最初 (660′) 等于某个谱切项。更一般各真实导子在 (678′) 右端相对预算 \(A^{-.064335+o(1)}(1+\ell/J+\ell K_1/w)\)，可用于真正满足严格小于 1 的段。满导子 \(w\)、两段同时长时未闭合，\(\xi,u\) 两中间精确新导子亦非全过。

可选只在原 \(\zeta=1\) 的提升：若采用已独审 (637′)–(639′)，固定单位 \(Q\) 时各真实三元组 \((s,t,e)\) 的 \(\bar s e/t\) 在每个 \(1/K\) 弧只除数多，适用于这里**同一个** \(st=\pm z/Q(w)\) 的桶。于每个 q 先对真 e Cauchy（长 L），再对实际桶和 \(k\) 作加性大筛，\(\sum_q|\sum_{e,k}V_e W_k B(Q,k)e(k\bar s e/t)|^2\lesssim LK\sum_k|B(Q,k)|^2\)，一致有界 \(t/R,k/K\) 窗须先实分离，使共同 k 列不依 q。于是 (678′) 合 \(q\) 的结果在这个定点整体还可乘 \(w/R^2\)；不能把这一倍数借给一般 Haar 角或逐定 q。上述 (679′) 不依赖这可选改进而成立。

## 第一盒：同一长位移下真原点的全 proper 旧层

### 同一长抬升下全部真 proper Maass 层已付：缺素从整数 \(Qst\mp A\) 读回，保两边 Hecke 乘积

本稿**重开一张** (667′) 正上界，不拼不同 v 窗的已付分量。固定原物理单位定点 \(z=A,\ (A,w)=1,\zeta=1\)；同样适用于全真 \(s,t,\xi,u\) 使用同一个非零多项式高整数 \(z\) 的单位定点，但须保住真实 \(\zeta=1\) 以调用以下一份原分峰，不从其余原 Haar 借结论。绝非对每 \(c,q\) 任设 \(z_c\)。目标是整个含 \(w=\xi u\) 的原正比较，方自由真素分开，\(\xi\asymp A^{.15},u\asymp R\asymp A^{.2}\)，原预算 \(\mathcal B=\sum_c cR^2\)，soft 仅任意小幂。

#### 1. 另取大 \(M\)，原 p 频的提取不变；在新父重付连续/例外

令 \(m_*=A^{b_0},\ M\asymp P^2 m_*\) 为整，固定 \(b_0\) 足够大（对 \(|z|\ll A^{O(1)}\) 取 \(b_0>3+\log_A(2+|z|)\) 的固定上界即可）。(666′) 对原素 p 的精确分母能量不动；(667′) 中 Fejér 只要求 \(M\gg P^2\) 的下限，\(M\) 越长离对角行和越小，仍用 \(M^{-1}\sum_{M\le v\le3M}L_M(v)\)，绝不另乘 \(m_*\)。沿四个真正符号 dyad 各取异号的正比较，\(Q=|Q_0-wv|\asymp wM\)，\(Qst\equiv\pm z(w)\)，且**正整数** \(Qst>|z|\)。固定 \(|j|\asymp J,|k|\asymp K_1\)，新
\[
 X\asymp\sqrt{m_* J K_1/w},\qquad T=X A^\epsilon,\quad
 X\gg A^{(b_0-.351)/2},\qquad T^2\ll wM/\ell \quad(\ell\mid w).    \tag{680′}
\]
末项由 \(DK\ell/(w^2P^2)\le DK/(wP^2)\le A^{-.249+o(1)}\)。模数实权仍是原 (668′) 的 \(w\sqrt P\) 倍经典 \(1/(wr)\)，Fejér 后的所有外正行只有原 \(H^2/(wt^2)\)；这是新谱窗，不是说旧的 Bessel 上端 .1354 仍可用。

在这一张新父内，(669′)–(672′) 的实算**重作**；仍在 Mellin \(\Re z'=1\) 取 \(1/X\)，只是 \(\vartheta\) 宽到新 T。连续 raw 平方，除理想量 \(wP R^3\)，为
\[
 \lesssim \frac1{m_*}(1+T/R)(1+T L^2/R^2)\quad(\zeta\ne0);
 \quad \frac{L}{m_*}(1+T/R)(1+T L/R^2)\quad(\zeta=0).             \tag{681′}
\]
这由 (671′) 的两份原项直接得，不用旧 \(T\le R\)。展开后 \(T^2 L^2/(m_*R^3)\lesssim D K L^2/(w R^3)\ll1\)，其它含 \(m_*^{-1/2}\) 的项更小。故全连续在这同一长窗仍于 (674′) 的真尺度已付。\(|\kappa_f|>T\) 由 Bessel ODE 任意幂小，如前但导数用**新 X**；谱大筛的单列给全部多项式频范围的粗有界总谱权。任一真**例外谱** \(\kappa_f\in i[-7/64,7/64]\)，因所有真 \(J,K_1\ge1\)，在新异号窗 \(K_{2i\kappa_f}(x)\ll e^{-x/2}\) 对 \(x\asymp X\) 一致。这付的是**全部水平**的例外谱，包括 primitive \(w\)；源 Fourier 穿入正模平滑幅不改变 x 支撑。常数自守表示的非零 Fourier 系数本来为零。余只需真实 tempered Maass（可含任意很小的实 \(\kappa_f\)）。

#### 2. 层一和两个中层的旧 lift 扰动均须在长窗单独处理

重跑 (675′)–(678′) 的原**逐真 w，合两内素与 v**估计：其中在 (677′) 换真实 \(M,T\)，不等式末端仍据 (680′) 由 \(wM/\ell\) 支配。平方 raw 相对 \(wP R^3\) 现在为
\[
    \lesssim \frac{\ell K_1}{w}
             +m_*^{-1}(1+\ell/J),                                   \tag{682′}
\]
即 \(\ell K_1(T^2+J/\ell)/(wX^2)\)，soft 内用 (680′)。所以 \(\ell=1\) 全部仍付。对中间 \(\ell\in\{\xi,u\}\) 记真缺素 \(\rho=w/\ell\)。原旧权
\(H_{w,\ell,f}=(\rho+1)^{-1}(1-|\sqrt\rho\,\lambda_f(\rho)/(\rho+1)|^2)^{-1}\)。
**先分**成 \((\rho+1)^{-1}\) 和余项；余项较前者一致 \(\ll\rho^{-1+2\theta}\)，\(\theta=7/64\)。该因子仍可依 f、\(\rho\)，故只在 (682′) 的**固定 \(w\)** 谱权 \(m_f\) 内重付，平方乘 \(\rho^{-2+4\theta}\)。它同原 \(H^2R/C\le A^{-.064335+o(1)}\) 相乘，最坏 \(\ell=u\) 时 \(-.064335+.223015-(2-4\theta).149950<-.0756\)；另一中层更小。随后只留 old 权 \((\rho+1)^{-1}\)，此标量与 \(w\sqrt P\) 合为 \(\ell \sqrt P\,\rho/(\rho+1)\)，与 f 无关。这个剥离是为了后面合 \(\rho\) **不**暗用随缺素变换的算子。

#### 3. 真缺素读回后保持原 q 一整份 \(\Lambda\)，两方向的源代价不同

固定 \(\ell,s,t\) 及所有正/负角、dyad。对 \(Q\asymp w_0 M\) （这里 \(w_0\) 是统一尺度而非某个新实际模）单独，\(\rho\mid Qst\mp z\ne0\)，故只有除数多真候选 \(\rho\asymp w_0/\ell\)。给定 \(\rho,Q\) 后 v 唯一。于是 \((\#\hbox{缺素尺度}\cdot M)^{-1}\) 真正以 \(\ell/(w_0 M)\) 归一正平方上包；可将 \(Q\) 放大到此长度全正整数，仍保 \((Q,\ell)=1\) 以便 Hecke。剩余门不能使真 q 变化；\(\widetilde\beta_{q,k}\) 始终是**固定这个 q 的整 \(\Lambda\) 有号列**。原 \(1/(wt^2),\,h_c\) 只取各固定 dyad 的共同上界；最后按完整真 \(w,p,q\) 总基准而非每个 \(\rho\) 单独的预算。未将读回缺素与同一正平方再一次的 \(w\) 同余稀度叠收。

需控制随 \(\rho\) 的原单位 j,k 孔。**保留 \((jk,\ell)=1\)**；在合 \(\rho\) 的主振幅前，\({\bf1}_{\rho\nmid j}{\bf1}_{\rho\nmid k}\) 须付真实扰动，不能说只会减少 signed 和。见 §4。以下先对已补缺素孔的主份论证。

在 \(\Re z'=1\) 模式中层权和 \(X_{jk,Q,w}^{-z'}\) 分成有界外 \(Q,w\) 标量及两个纯 \(j,k\) 列（包括真正 \(K=tH\)）；\(|\kappa|\le T\) 取全 \(\rho\) 的同一尺度上界。谱乘子现在只依 \(\ell,f\) 和实模式，不依真实外 \(Q,\rho,s,t\)。实帽的 \(c/C,g/G,j/D,t/R\) 按 (594′),(668′) 共同分离，处在各正根范之外；没有任意依 \(Q\) 的系数。若 \(\ell=u,\rho=\xi\)，原 \(b_u(j)\) 不随缺素变，\(\mathcal D_u=1\)。若 \(\ell=\xi,\rho=u\)，打开 (594′) 的真实 \(g\asymp G\)，在**所有 \(\rho,v\) 的根范**用 \(\sum_g1/g\lesssim1\) 和三角。固定 g 后按原 \(\bar u\bmod g\) 的至多 \(O(g)\) 類分开各自的真实正平方，再在每类放大 Q。每类 j 列的真范平方至多 \(J\)（真实 \(\mathrm e_g(j\bar u)\) 保在列内），现在不能再冒称 \(R\)。故相对原 \(\|\alpha\|_2^2\le R\) 的总损
\(\mathcal D_\xi\ll GJ/R\le G D/R\asymp G^2\)。每 g 的真实有界系数若只依该缺素，已在该 g 根的正平方提去标量；不允许随 \(g,j,\rho\) 共同任意换列。这是一次 g 剩余类数和一次丢掉原 Farey 二矩，非把二者混成同一损。

用 \(\ell\) 本征 \(h_f\) 与公共有界 \(m_f\) 作
\(\sum_f h_f m_f (\sum_j\widetilde\alpha_j\lambda_f(j))
                       (\sum_k\widetilde\beta_k\lambda_f(Qk))\)。
对单位保真用 \(d\mid(Q,k)\) 的 Möbius Hecke 分解，按每 Q 用除数级 Cauchy。定 d 后 \(Q=dn,\ k=dk'\)；\(\beta_{dk'}\) 子列与 n 无关，故对 n 的真实 dual spectral large sieve 付 \(T^2+w_0 M/(d\ell)\)。在留下的正谐权二矩内，\(A_f\sum_{k'}\widetilde\beta_{dk'}\lambda_f(k')\) 用
\(\lambda_f(j)\lambda_f(k')=\sum_{h\mid (j,k')}\lambda_f(j k'/h^2)\)，皆与 \(\ell\) 互素。定 h 后系数短 \(JK_1/(d h^2)\)，乘积的 ℓ² 平方因子除数级，至多
\(\sum_{h\mid j}|\widetilde\alpha_j|^2 \sum_{h\mid k'}|\widetilde\beta_{dk'}|^2\)（此处 h 固定，和式下标表示整除筛）。在谱二**根**范合 h，Cauchy 于 h 的两份能量，每 j、k′ 各自只有除数多 h；故除付 \((T^2+JK_1/(d\ell))\) 外总平方权至多
\(\|\widetilde\alpha\|_2^2 \sum_{d\mid k}|\widetilde\beta_k|^2\)。再合 d 只除数亏，真 \(\|\widetilde\beta\|_2^2\lesssim R^2\)；不把 d|k 的实际波帽替成逐 d 的均匀估计。由此得归一 raw 平方
\[
 \begin{aligned}
 \operatorname{Avg}_{\rho,v}|\mathcal M_{\ell,0}|^2
 &\lesssim \frac{P\ell^2}{X^2}\frac{\ell}{w_0M}
  \left(T^2+\frac{w_0M}{\ell}\right)
  \left(T^2+\frac{JK_1}{\ell}\right)\mathcal D_\ell R^3\\
 &\lesssim w_0 P R^3\,\mathcal D_\ell
       \left(\frac{\ell^2}{w_0}+\frac{\ell}{m_*}\right).
                                                                         \tag{683′}
 \end{aligned}
\]
 \(\|\alpha\|_2\) 和 \(\mathcal D_\ell\) 在这里按各自真实分量使用。\(s,t\) 在本式未平均；恢复外权只用完整 q 的原计数。M 再长也没有声称对满层免付一份真层重。

#### 4. 真缺素单位孔的支付

逐真 \(w\) 且固定 \(\rho,\ell\) 重跑 (682′) 的正比较，但对拆开的 \(\rho\mid j\) 或 \(\rho\mid k\) 子振幅，**系数属原 \(\ell\) 层 Hecke**，故可扩 \(\rho\) 非单位索引，无须在 \(w\) 层非单位写 (675′)；(675′) 已仅在双方单位时读成旧层的新形式，本步骤是在这个 \(\ell\) 层表达式内进行加减。若仅先将主旧权替代成 \((\rho+1)^{-1}\)，后再从该 signed \(\ell\) 层表达式扩孔，则整交只按根三角再付一次。k 孔有
\(\sum_{\rho\mid k}|\widetilde\beta_k|^2\lesssim (1+K_1/\rho)L^2\)，若 \(K_1\ll\rho\) 根本无点，故相对于全 \(R^2\) 至多 \(K L^2/(\rho R^2)\asymp L/\rho\)。用 (682′) 只需容许 k 权真实含该孔而不依 q 后的算术 \(Q\)；逐 \(w\) 可保不变。j 孔同理
\(\sum_{\rho\mid j}|\widetilde\alpha_j|^2\lesssim J/\rho\le D/\rho\)，相对 \(R\) 至多 \(G/\rho\)，原每一模式点态 \(|b_u|\lesssim1\)。两孔交可用任一侧的同一正估，余 k-Cauchy 与 j 谱筛顺序均未变。这样各孔在相对原预算的最坏项是
\[
 \frac{H^2R}{C}
 \left(\frac{\ell K}{w}+O(A^{-1})\right)
                 \frac{\max(G,L)}{\rho}.
                                                                         \tag{684′}
\]
对于 \(\ell=u,\rho=\xi\) 用独立保守端点，j 孔这一粗式指数
\(-.064335+.223015+.047760-.149950=+.056490\)，故仅 (684′) **不足**。须由以下真整数缩短，不把该正数称支付。

对于 **k 孔**，(682′) 的逐 q Cauchy 两边均保 \(\rho\mid k\)。第一边刚算过 \(L/\rho\)，第二边在 (677′) 固定 \(d\mid(Q,k)\) 时，因原 \((Q,w)=1\)，先保 \((d,\rho)=1\)（随后正谱筛可将 \(Q/d\) 放大全整数）。因此 \(k_0=k/d\) 仍须 \(\rho\mid k_0\)。对每个新形式，真实 good prime \(\rho\nmid\ell\) 满足
\(\lambda_f(\rho n)=\lambda_f(\rho)\lambda_f(n)
            -{\bf1}_{\rho\mid n}\lambda_f(n/\rho)\)；
(Kim–Sarnak, Li) 给
\(\sum_{k_0\ll K_1/d,\rho\mid k_0}|\lambda_f(k_0)|^2
     \lesssim \rho^{-1+2\theta}(K_1/d)\)，包括无点小段。
从而此孔、以及和 j 孔之交全用 \( (L/\rho)\rho^{-1+2\theta}\) 相对 (682′) 支付，两个层均负，未使用 \(\zeta=1\) 的分峰。对于 **j 孔且 \(\ell=\xi,\rho=u\)**，(684′) 已充分，最坏
\(-.064335+.150050+.022955+.047760-.199815<-.0433\)。

最后单独处理 **j 孔且 \(\ell=u,\rho=\xi\)**。重跑 (682′) **同一真实 \(\zeta=1\)** 的可选真限制改进：定 \(w,Q\)，各正负统一 \(Qst=\pm z(w)\) 的同桶，在物理 \(\bar s e/t\) 的每个真 \(1/K_0,\ K_0=RH\) 弧上由 (637′)–(639′) 只有除数多命中。重申该上游：真短非零 \(e\) 使 \((t,v),(s,h)\) 为两独立本原点，固定同一 \(st\bmod u\) 后按其二次结式得格内有界重；不限制超前的谱变量 f。本稿的 \(Q\) 是另一个长参数，但给定 Q 的实际 \(st\) 单位桶正是同一条件，与 M 无关。定 \(w\) 后，\(\sum_{j:\xi\mid j}\alpha_j\lambda_f(j)\) 只影响各 \(B(Q,k)\) 的共同 k 列，**不**改变 \(q,e\) 真波的位置。先把 \(W(k/(tH))\) 等原共同实帽分成 \(k/K_0,t/R\) 可积项，保每真 s,t 的 \(V_e\) 界；每 q 在 e Cauchy 长 L，真实桶加性大筛给 \(O(K_0 L)\sum_k|B(Q,k)|^2\)。此前按每 q 单独算 \(\|\beta\|^2\) 并数复用给 \((R^2/w)R^2\sum_k|B|^2\)，新价且仅此处多省 \(w/R^2\)。其余 (677′) 不改，真 j 的二范始终是 \(\sum_{\xi\mid j}|\widetilde\alpha_j|^2\)。固定 u、实模式，(594′) 确保逐 ξ 的整 j 列共同，因而
\[
 \sum_{\xi\asymp w_0/u}\ \sum_{\substack{j\ne0\\\xi\mid j}}
                       |\widetilde\alpha_j|^2
 \le A^{o(1)}\sum_j|\widetilde\alpha_j|^2\lesssim R. 
\]
真实合 \(\xi\) 后此 j 孔相对完整原标尺只付一份 \(u/w_0\asymp1/\xi\) 而不付 \(G/\xi\)。合上分峰，本孔最坏
\[
 \frac{H^2R}{C}\left(\frac{uK}{w_0}+O(A^{-1})\right)
                  \frac{w_0}{R^2}\frac{u}{w_0}
 \le A^{-.064335+.223015+.350110-2(.199815)-.149950+o(1)}
 < A^{-.04079+o(1)}.                                                 \tag{685′}
\]
此处原 \(j\) 非零不可丢；(683′) 绝不与本孔的同一缺素除数和分峰重复计费。

于是可对同一新的长 M 正父**依次**剥去连续、所有例外及全部 proper \( \ell=1,\xi,u\) 的离散振幅。两中层孔、perturbation 均按上文在相应正根范三角；主份 (683′) 恢复原 \(H^2R/C\) 与 \(w,\rho\) 每个全 dyad，最坏的两个真实支分别
\[
 \begin{array}{ll}
 \ell=u:& -.064335+.200060-.149950=-.014225,\\
 \ell=\xi:& -.064335+.150050-.199815+2(.047760)=-.018580 .
 \end{array}                                                         \tag{686′}
\]
尚可统一守 \(A^{-.013+o(1)}\) 的相对平方费用（不指单个谱项乘任意有号掩码）。对原所求真实固定点，(668′) 的充分正上界只需估**真正 exact level \(w\) 的普通实 Maass 谱**；其 \(Q\sim wM,\ X^2\asymp m_*JK_1/w\)、\(s,t\) 的本位及 \(u\) 的原 \(g\) 频仍完整保留。其它早付七个原正平均不需在不同 M 的谱切片中凑合；本稿既不声称原正父与新谱余件双向等价，也不声称满层主项已过。

## 第一盒：同一长位移的满层新形式自配与小度图

### 真实满层 \(w\) 离散谱的整个自配平方可付（含有界度的不同新形式配对，并非稠密谱相关）

沿 (680′)–(686′) 的**同一个**充分正上界，选 \(M=P^2m_*,\, m_*=A^{b_0}\) 的同一固定大幂，必要把上游一开始就取 \(b_0>4+\log_A(2+|z|)\)。真实共同单位定点 \(z=A,\zeta=1\)，\(\ell=w=\xi u\) 是每一份基底向量的**精确**导子，已去全部例外；只论实际四个异号比较的各自真 dyad \((J,K_1)\)、八平均中不移用任意有号切片。\(Y\asymp wM,\ Q=|Q_0-wv|\asymp Y,\ Q st=\pm z(w)\)，\(X^2\asymp m_*JK_1/w,\ T=X A^\epsilon\)。此 R、P、w、M 的范围余量大，真 \((JK_1)^2/w\ll T^2\)。所有 \(\alpha_j,\beta_k=W(k/K)\Lambda_{s,t}(k)\) 与 \(j,k\) 的 \(w\) 单位孔仍保；不假任一 Fourier 系数、真短波或真实素数在桶中随机。

#### 1. 两个不可省的原谱事实

取每个 \(f\) 均按原双曲测度 \(L^2\) 归一的正交 Hecke 新基，\(h_f=|\rho_f(1)|^2/\cosh\pi\kappa_f\)，归一同 (675′)。对 \(|\kappa_f|\le T\) 有
\[
 h_f\ll w^{-1}A^{o(1)},\qquad
 \sum_{f\ {\rm exact}\ w,\ |\kappa_f|\le T} h_f\lesssim T^2.          \tag{687′}
\]
第一式是 [Blomer–Milićević, (3.4)](https://ems.press/content/serial-article-files/32008?nt=1#page=8)，取平凡中心特征与权零、群指标 \(\nu(w)\asymp w\)，\(W_{0,it}(4\pi n y)\) 与本文 \(\sqrt y K\) 在 \(n=1\) 只差绝对常数；等价于原谐权的 Rankin–Selberg 归一及 Hoffstein–Lockhart 的 \(L(1,\operatorname{Ad} f)\gg_\epsilon [w(2+|\kappa_f|)]^{-\epsilon}\)（只需弱小幂，未假统一常数下界）。后一式则在 Pascadi Lemma 3.9 的新形式正子表取 \(n=1\)，不是再除一份 w。长 T 值为 A 固定幂，以上软损照旧。

对每个 f 还用**对整数全素幂皆有效**的
\[
        \sum_{\substack{n\le Y\\(n,w)=1}}|\lambda_f(n)|^4
                       \ \lesssim Y .                                \tag{688′}
\]
证明：原 Hecke 给 \(\lambda_f(n)^2=\sum_{d\mid n}\lambda_f(d^2)\)（\(\lambda_f\) 于好素为实）。设 \(\pi=\operatorname{Sym}^2 f\)，由 Gelbart–Jacquet 的对称平方提升；若是等角和，也可给整个等角 \(\pi\times\tilde\pi\) 用其有限个 Rankin–Selberg 因子，极阶有界。好素处令 Satake 参数 \(\alpha,\alpha^{-1}\)，则
\(\sum_{a\ge0}\lambda_f(p^{2a})x^a=(1-x^2)L_p(x,\pi)\)，因为 \(\pi_p=(\alpha^2,1,\alpha^{-2})\)，重复根时以多项式连续。故对每个好 n，
\(\lambda_f(n^2)=\sum_{b^2\mid n}\mu(b)\lambda_\pi(n/b^2)\)。
对两层真除数用 Cauchy/除数界，于 \(n\le Y\) 合：
\[
 \sum_{n\le Y}^{*}|\lambda_f(n)|^4
  \lesssim\sum_{b^2 a d\le Y}^{*}|\lambda_\pi(d)|^2
  \lesssim Y .
\]
最后一步固定 \(a,b\)，取 \(\Re s=1+1/\log A\)，好素的 \(|\lambda_\pi(d)|^2\) 被非负的 \(L(s,\pi\times\tilde\pi)\) 系数逐项控制（Cauchy/Schur 对称多项式的第一行分划项），[Li Thm 2](https://arxiv.org/pdf/0904.0850) 及固定阶多项式导子给软上界，和 \(1/(a b^2)\) 软。此证亦直接覆盖含坏素时本稿弃去坏素的子和；不将素数首项外推为四矩假设。

#### 2. 谐四矩的实际满层短卷积，不令 \(\lambda_f(Q)\) 与原 \(\beta\) 假独立

每一公共 Mellin 模态按 (673′),(680′) 取出 \(w\sqrt P/X\)。真正单形式振幅剩 \(h_f m_f A_f\sum_k\widetilde\beta_{q,k}\lambda_f(Qk)\)，\(|m_f|\lesssim1\)，\(A_f=\sum_j\widetilde\alpha_j\lambda_f(j)\)；外 \(Q\) 标量有界。真实 d-Hecke 给 \(B_{f,q,d}=\sum_{d\mid k}\widetilde\beta_{q,k}\lambda_f(k/d)\) 乘 \(\mu(d)\lambda_f(Q/d){\bf1}_{d\mid Q}\)。每个给定真 \(q,d\)，令 \(N_d\le JK_1/d\)，则
\[
 \sum_f h_f |A_f B_{f,q,d}|^4
       \lesssim\left(T^2+\frac{N_d^2}{w}\right)
                \|\widetilde\alpha\|_2^4
                \|\widetilde\beta_{q,d\cdot}\|_2^4
       \lesssim T^2 R^6.                                             \tag{689′}
\]
这是四个**实际短列**相乘的谐四矩，不要求其 Dirichlet 多项式点态≤均方。一般两 Hecke 列乘积 \(\sum a_j\lambda_f(j)\sum b_k\lambda_f(k)\) 可展成新列 \(\sum_n c_n\lambda_f(n)\)，\(n\le J K\)，\(\|c\|_2\lesssim\|a\|_2\|b\|_2\)：先固定 \(h\mid j,k\)，只合 \(j k/h^2=n\) 的除数多个表示，再在 \(\ell^2_n\) 三角合 h；\(\sum_h(\sum_{h|j}|a_j|^2\sum_{h|k}|b_k|^2)^{1/2}\) 由 h-Cauchy 和各除数重≤软。对 \(A_f^2 B_{f,q,d}^2\) 重复三次这个真 \(\ell^2\) 卷积界，再用短列谱大筛。全程 \(d\mid k\) 的 \(\beta_{q,k}\) 是固定真 q 的原帽；(689′) 最后用了原整 \(\|\beta\|_2^2\lesssim R^2\)，不声称每 d 再省 \(1/d\)。

#### 3. 自配项的两个 d 密度来处不同

固定 \((w,J,K_1)\)。真 \(d\mid Q,\ d\le K_1\ll M,\ (d,w)=1\) 时，每 q 的 \(v\) 在一步 \(w\) 的单一模 d 类，有 \(O(M/d)\) 项；非单位 d 根本不出现。还记 fixed \(Q\) 的可行有序 \(q=(s,t)\) 在实尺度 \(R^2/w\gg1\) 内只有 \(O(A^{o(1)}R^2/w)\) 份，因 \(st=\pm z/Q(w)\)，每个整积除数重、随 q 的 v 唯一。取原 q-count 基准 \(O(R^2)\) 及 \(M\) 平均。对每 d 在 \((q,v,f)\) 的同一个正测度 \((R^2M)^{-1}{\bf1}_{d\mid Q}h_f\) Cauchy：
* 第一四矩 \(\operatorname{Avg}_{q,v}\sum_f h_f {\bf1}_{d\mid Q}|A_f B_{f,q,d}|^4\lesssim T^2R^6/d\)，用**逐 q** 的 \(M/d\) 及 (689′)，不动 \(\Lambda\) 的原 \(s,t\) 关系。
* 第二四矩 \(\operatorname{Avg}_{q,v}\sum_f h_f{\bf1}_{d\mid Q}|\lambda_f(Q/d)|^4\lesssim T^2/d\)：先固定 f，用真实 Q 多重数，再对 \(Q=dn\) 的整 n 长 \(Y/d\) 用 (688′)，最后 (687′)。绝非为每一个稀 Q 类声称相同四矩。

用一次 \(h_f\le A^{o(1)}/w\)，本已保留的一份 \(h_f\) 在上述共同 Cauchy 内。故整个真**同一 Hecke 新形式**自配平方（本身非负），以 \(d\mid Q\) 的除数级 Cauchy 和 \(\sum_{d\le K_1}1/d\) 得
\[
 \operatorname{Avg}_{q,v}\sum_f |\mathcal M_f(q,v)|^2
       \lesssim \frac{w^2P}{X^2}\frac1w\,T^2 R^3
       \lesssim wP R^3,\qquad
 \frac{\mathrm{原加权自配}}{\mathcal B}
                  \lesssim\frac{H^2R}{C}\le A^{-.064335+o(1)}.       \tag{690′}
\]
实际各实模式及 dyad 的完整单 f 幅先在正 \(\ell^2(q,v,f)\) Minkowski 后再合，不能说每一有号异模式交都有精确自配等式。大谱尾在 (680′) 的 ODE 下任意小，holomorphic 不入异号父。

因此也可从这张真实 \(f,f'\) 交叉图删除任一真实最大出入度 \(\le A^{.063}\) 的图（允许随 \((q,v)\) 逐点选和依实际谱值，须仍是整个单 f 振幅的边）：逐 \(q,v\) 双端 Schur 给该有号边和的模 \(\le A^{.063}\sum_f|\mathcal M_f(q,v)|^2\)，故按原归一最多 \(A^{-.001335+o(1)}\)。这个边估不要求知道每个 f 在微小谱窗中的局部 Weyl 计数；绝不能从中宣称全部谱差非零者细度有界。同特征值的不同正交新形式也是异 f，除非确在有界度图内便尚未付。真正一般大度的异谱有号相关留在原长 M 比较中。

## 03:34 同步：另一 Dot 的两个独立真比较

按 [对方晚间交接 1adc758](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1adc7589ba5c1a72012178f4262d5a6dd80f4ed7/collab/dot/2026-12-17-evening-proof-handoff.md) 对照。对方已在 [#478 第三 Poisson](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1adc7589ba5c1a72012178f4262d5a6dd80f4ed7/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-third-poisson.md) 明确收回 c>1 的第三零频和小频估计：固定 κₑ 模 c 不固定 Lγ，旧完成少一份 lift 相位。这里只把 c=1 当作有效；其 [干净 c=1 的 ramified 后续](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1adc7589ba5c1a72012178f4262d5a6dd80f4ed7/collab/dot/2026-12-17-478-native-holo-uncut-common-two-address-third-ramified.md) 在原双非零频保真 level-supported 部分，付六种明确的 V/h/Θ 或中性标记范围，不付普通高频无标记或非干净 lift。对方 [digit-inside Fourier Schur](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/1adc7589ba5c1a72012178f4262d5a6dd80f4ed7/collab/dot/2026-12-18-first-box-k-inside-bounded-degree-lambda.md) 在自己的固定整个右/AP 包上付实际短差和短比，仍保逆 p 相；不是本稿的 31.16 普通 u 角色图，也不是我方固定层 Maass 图。不转移它们的谱预算，不重复右边两条任务。
