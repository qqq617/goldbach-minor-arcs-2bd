# 31.16 两条原物理平方的连续频带与第一盒单 y 余项
2026-12-17 晚间协作批次。上游固定为 [#588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)。此前的真实导子、原四中心和单 y 谱式见[上一批](2026-12-17-3116-native-conductors.md)，两枚素数同余投影见[低通批次](2026-12-17-3116-native-lowpass.md)。

- **PQ，真二素：** 原物理平方两份真实频率以 `κ=s₂j₁−s₁j₂` 合并。完整 `0<|κ|≤A^.4895`（含所有真实标签）归一平方的有号贡献有安全余量 .0002。顶部同一比较里，同 g 与重复内素已付；不同 g 且四个内素全异的有号主件仍开。另一个高输出导子正比较付了 `|D|≤A^1.188`，安全余量 .0008，不能加到这个平方上。
- **PQR，真三素：** 两半素数物理时钟的同一平方付完整 `0<|κ|≤A^.4960`（安全余量 .00015）。真实上端是 `SH=A^[.502618,.503680]`；上端有号部分仍开。另一套原真四中心比较付全部八个坐标中的任一短局部频率（.0023），以及更强的 p/b 零坐标估计；四中心的八个坐标同高仍未估。不能把不同的正比较拼成同一条剩余。
- **第一盒：** 同 y 双本原配对的两个真实径向子支、较大的联合公因子及完整均值已核对。在保留 \(p\mid k,\,(k,w)=1\) 且两径向仍小的实际有号子项内，已付 \(0<|k/p|\le A^{.160}\)，安全余量 .0015；仅 \(ST\lesssim A^{.060}\) 另延到 \(A^{.174}\)。更长单位商仍开。本条不宣称这以外的 w 非单位部分已全部付清，不是整个第一盒的 (279′)，更不是冻结引理。

这些都是有明确原权、范围和书面输入的局部结果；没有声称 Lean 形式化了整体估计，也没有关闭冻结引理。

---

## 单 y、双本原 η 的两个径向子支：保真实 j Gauss 的一次 Weil 支付

这里是 (315′) 中的 **两个径向子支**，对整 j 帽或长 j 帽均成立，不是整个长 j 主项。可在 (314′) 的正范数三角之后只取互补长帽。c=pw，p=y，w=ξu~W₀，都是不同真素数；只看 χ(p) 非主且 η=ψ bar ψ′ 在 w 两地本原的原有号配对。不使用 (326′) 的四循环，不把不同充分判据的局部支付拼接。记 b_j 是原 g 帽（或上述长帽），原单位筛不动，∑|b_j|²≲R，|j|≲D<p。下文用径向字母 b₀，以别于 b_j。

### 1. 两真 j、两 Gauss 与公共 p 斜率

沿 (315′),(319′) 的精确谱式真正打开 a_{χ,ψ}，不先上整 w 的谱范数。写 A₀=A bar p 模 w，z=h/h′ 模 c，v=h′，ψ′=ψ bar η。原 χ 权为 χ(j/j′)bar χ(z)，合非主 χ 除 φ(p) 成为 1_{z_p=j/j′}−1/φ(p)。单位 Gauss 的恒等式为
\[
 \tau_w(\bar\psi)\overline{\tau_w(\bar\psi\eta)}
   =\sum_{\zeta(w)}^*\bar\psi(\zeta)
          \sum_{t(w)}^*\bar\eta(t){\rm e}_w(t(\zeta-1))
   =\tau_w(\bar\eta)\sum_{\zeta(w)}^*\bar\psi(\zeta)\eta(\zeta-1).
\]
因为 η 两地均本原，ζ−1 在任一处不单位时右边正为零，不是删去可能非零的频率。合全 ψ 的正交选 ζ=j/(j′z)，其中 ψ,ψ′ 自身可以非本原。乘 A_j 与 Z 的其余 η 相位，即 η(A₀)η(j/z−j′)bar η(qv)。写
\[
 L_{\eta,q}(n,m)=\widehat f(n/V)\overline{\widehat f(-m/V)}
        U(n\beta_q)\overline{U(-m\beta_q)}\bar\eta(st),
 \qquad \beta_q=\bar t_s/s .
\]
这是 F_q(zv)overline{F_q(v)} 的双 Fourier，保同一 (s,t) 与两份 ℓ。现在对 v(c) 单位求和，p 处给 p(1_{p|nz+m}−1/p)，w 处给 τ_w(bar η)η((nz+m)bar p)。合原 χ 的去均值后，若 p|n,m 则局部整项消失。若非此情形，定义 μ_p(n,m)=1/(p−1) 当 n,m 均为 p 单位、否则为 0。所需双本原项（合 q，每 c）准确为
\[
 \frac{p}{V^2}\sum_{\eta(w)}^*
   \frac{\tau_w(\bar\eta)^2}{\varphi(w)}\,\eta(A\overline{p^2})
 \sum_{\substack{(j j′,c)=1\\ n,m,\ p\nmid(n,m)}} b_j\bar b_{j′}
 \sum_q L_{\eta,q}(n,m)\,
       [1_{p\mid nj+mj′}-\mu_p(n,m)]\,\mathcal K_\eta(j,j′;n,m),
                                                                  \tag{327′}
\]
其中
\[
 \mathcal K_\eta(j,j′;n,m)
   =\sum_{z(w)}^*\eta((j/z-j′)(n z+m)).
\]
括号内的 z_p 取真比 j/j′，没有给每个 q 或每个频率换 χ。τ² 的相位不取作正，随后估计时其绝对值/φ(w)≲1。q 可按完整不同真素数计，若 u|st，bar η(st)=0；其余 p,ξ 与 s,t 在不同段。式 (327′) 从同一正平方开出，所以可在线性**有号**和内按径向 b₀ 及 (b₀,st) 分拆、单独估这些子支。

写 (j,j′)=a(r,r′)，(n,m)=b₀(n₀,m₀) 为有向本原整数对，a,b₀≥1，允许 n₀ 或 m₀ 为零。p∤a b₀，(rr′,w)=1；(b₀,w)>1 时 η(b₀)=0。核齐次因子为 η(a b₀)。每个 k|w 为素，在 k 上 (n₀,m₀) 不同时为零。若 m₀ 非零，有理函数 F(z)=(r/z−r′)(n₀z+m₀) 在 z=0 的极点正好一阶，因为 r m₀ 非零；若 m₀=0，则 n₀≠0，F(z)=n₀(r−r′z)，在无穷处正好一阶。这覆盖了两个零位重合、n₀=0/m₀=0 各种情形；F 都不可能是常数乘 η_k 阶数次方。故对每个非主 η_k 用**乘法特征有理函数的完整 Weil 界**，区别于加性 Kloosterman 界。零点处正是字符的零延拓，省去 z=0 至多一个额外点，有限个零极点给绝对常数。CRT 得
\[
                      |\mathcal K_\eta(r,r′;n₀,m₀)|\lesssim\sqrt w. \tag{328′}
\]
这是标准已知输入，见 [André Weil, On Some Exponential Sums (1948)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)。不对不完整 z 窗使用 (328′)。

### 2. 真 j 径向能量与单 p 层的宽度

令 E_η(r,r′)=∑_{a≥1}η(a)b_{ar}overline{b_{ar′}}，均限原单位门。每一固定 c,η 都有 ∑_{(r,r′) primitive}|E_η|²≲R²：扩绝对值后是 j k′=j′ k 的乘法能量，按非零共同整数 j k′ 的除数重数，以 Cauchy 估乘积系数的二次卷积，得 ≲(∑|b_j|²)²。不要求 b_j 独立于 p,u。若另一个真实径向表 H_η(n₀,m₀) 支在 |n₀|,|m₀|≲Z，记其能量为 ∑|H_η|²。在每个模 p 射影类，半径 D 和 Z 的本原整数对数目分别 ≲1+D²/p、1+Z²/p；若有两个独立向量在盒中，用二次逐次极小值及格余体积 p，否则本原点仅正负一对。按 nj+mj′=0 的相互法向类分组，先用 (328′)，后对类内、类间作 Cauchy。−μ_p 项用绝对值 ≤1/(p−1) 及全部本原对数 ≲D²,Z²，即得统一双线性界
\[
     \lesssim \sqrt w\,N_Z\,\|E_\eta\|_2\|H_\eta\|_2,\qquad
                 N_Z=\sqrt{(1+D^2/Y)(1+Z^2/Y)} .                   \tag{329′}
\]
这一具体方向数来自实际整数 j,j′ 和 Fourier 的 n,m，不是假想任意 w 谱足够不相干。

### 3. (b₀,st)>1：所有径向、全 j 的原有号支付

在 (327′) 取 b₀~T，Z≈V/T（上端略小于 1 时作常数伸缩），以及 (b₀,st)>1。因 pR≫V，这时 p∤b₀ 自动，无 p 依赖的排除。T≳R，且 b₀≪V≪R²，b₀ 只能含 s,t 中一枚。H_η 为 ∑_{b₀~T}η(b₀)∑_{q:(b₀,st)>1} L_{η,q}(b₀n₀,b₀m₀)。沿 (312′) 的约分支，固定 (n₀,m₀)，若 b₀=s b₁，余既约 b₁/t，b₁≲T/R<R；先合至多 O(R) 个被约去 s 的原系数（每项 ≲L²），余 (b₁,t) 至多 O(T) 对。第 578 篇式 (1) 的常数 W₀²+T≪W₀²；t|b₀ 同理。故
\[
 \sum_{w\sim W₀}\sum_{\eta(w)}^*\|H_\eta\|_2^2
       \lesssim W₀^2 Z^2 T R^2 L^4
       \lesssim W₀^2 V^2 R^2 L^2\,(L^2/T).
\]
w 是原 ξu，由非负可扩全部本原模；除了字符 H 表独立 w，也不依 p。用 (329′)，∑_{w,η}1≲W₀²，再对 w,η Cauchy 并合 O(Y) 个 p。(327′) 的 p/V² 外因子保留，除同一总预算 C R² B² 后相对不超过
\[
      \frac{W₀}{B}\frac{N_Z}{\sqrt{W₀}}\frac L{\sqrt T}
      \lesssim\frac{G R H^2}{Y^2\sqrt X}
                   \ \le\ A^{-.001735+o(1)} .                       \tag{330′}
\]
因为 T≳R 给 Z≲H，H,D 均大于 √Y，所以 N_Z≲DH/Y；用 D=GR,V=RH,W₀=XR,B=C L/V 约去。端点复算为 .047760+.200060+2(.172660)−2(.259950)−.149950/2=−.001735。没有用平方根 Kloosterman 估一个未经归一的虚构群。

### 4. (b₀,st)=1 且 b₀≥A^.174：回同一双本原二次 Gram 保留真实径向节省

这次不在 (329′) 上丢射影符号；回 (319′) 的等价单 χ 二次 Gram，将 C_η 中双 Fourier 的同一有号 q,n,m 项按 (b₀,st)=1、b₀~T≥A^.174 截取（共轭版本与 (327′) 一致）。它仍线性地配对原 a_{χ,ψ}overline{a_{χ,ψ′}}，不要求新的 Gram 本身半正定。对该块作 Hilbert–Schmidt 与 (319′) 的投影恒等式仍成立：每 χ,ψ,ψ′ 是 C_η 的共同斜率变换，未拆成不同选的 q 权。回 (319′) 的 d=1 层，(313′) 给固定 T 的明确能量比
\[
 r(T)=(1/T+R^2/W₀^2)(1+L/Z)^2
      \lesssim 1/T+R^2/W₀^2+L^2/V+R^2L^2/W₀^2
      \lesssim A^{-.174+o(1)} .
\]
用 T≤O(V)，L²/V≤A^{−.3159+o(1)}，R²L²/W₀²=L²/X²≤A^{−.2441+o(1)}。被 P_p 消去的 p|b₀ 需要按旧 (319′) 的 T_1−T_p 恢复；d=p 部分 ∑_{p~Y}E_{p,η} 相对 Y E_{1,η} 的整能量标尺多 Y⁻²（∑_{p~Y}p⁻²≲Y⁻¹），(310′) 在这一层每个 [v]_w 至多正负，无额外 Y。即使先分 T，d=p 的原支 b′~T/p 仍用全径向上界并合对数段。故与整 (319′) 相比，当前真实平方至多多因子 O(A^−.174+Y⁻²)，回开放双本原项只取一次根。于是该互素大径向子支在全 j 下相对预算至多
\[
                 (W₀/B)A^{-.087+o(1)}
                      \le A^{-.001285+o(1)} .                        \tag{331′}
\]
这不是从未知 T₄ 的一部分扣除 (330′)，两条都是 (315′) 中同一 *线性有号双本原配对* 的互斥径向子支。因此在选定互补长帽时，余下 (327′) 只须原 |j|,|j′|>A^.130、1≤b₀<A^.174 且 (b₀,st)=1（这里后者本已自动满足）。w 非单位的 b₀ 原由本原字符取零。小 b₀ 的真实联合系数仍未过线，本页不关闭同 y、其他单素数碰撞或全异的第一盒主项。

(331′) 的倍段说明：d=p 补偿里 b₀=p b′、b′≈T/p，所谓用全径向上界，是对这一**实际固定倍段**重新使用 (312′) 的一致分段大筛估计，再合各段；不是从有号径向求和中把短子集按单调性换成全表。

---

## (327′) 小径向下的真 p 整除、大整数商：两侧公因子、全均值和近行列式

本页接同 y 正比较的 (327′)–(331′)，不接未证的四阶 (326′)。先在 (315′) **正平方** 选定全部独立真素数倍段 ξ,p=y,u 及真实不同 s,t，(A,c)=1 保留为各素数的单位门，公共实帽按惯例分离。若原正平方还有更少 c 或 q，也只在这个正阶段扩大；本文不声称任意耦合 c,q 掩膜下拆出的有号均值也有相同估计。原长 j 帽可由 (314′) 后取，且 ≤2D。先用 (330′),(331′) 后，余 (j,j′)=a(r,r′)，(n,m)=b₀(n₀,m₀)，a,b₀≥1，本原方向有符号，b₀<A^.174<p,R。故 p∤a b₀、(b₀,st)=1，η(b₀) 在任一模素上不单位时为零。n₀、m₀ 的任一坐标若为零，则另一坐标为 ±1，r,r′ 是 p 单位，(327′) 的真命中及 μ_p 均等于零；先移除此两轴。

### 1. 真 j 两行的联合公因子

按 a~S,b₀~T 分倍，T≤O(A^.174)。在双本原有号配对还未开 Gauss 时，把 a_{χ,ψ}overline{a_{χ,ψ′}} 内的 j,j′ 限 (j,j′)~S。两 Gauss 及模一相位的系数绝对值至多 1，其余真实系数为 b_j bar b_{j′} χ(j/j′)ψ(j)bar ψ′(j′)。对每 χ 在非负二范数补全两独立字符 ψ,ψ′，D<w 保证分别强制整数 j,k 相等和 j′,k′ 相等，不对独立含 gcd 门的和声称因子化：
\[
 \sum_{\psi,\psi'}|a_{\chi,\psi,\psi'}^{(S)}|^2
       \lesssim\varphi(w)^2
            \sum_{(j,j′)\asymp S}|b_j b_{j′}|^2 .
\]
对每个固定 ξp，双排 j≤J≤2D 上，按 a|j,j′ 扩非负账，Hölder 给
\[
 \begin{split}
 \sum_{u}\sum_{a\asymp S}
       \left(\sum_{a\mid j,\ 0<|j|\le J}|b_{u,c}(j)|^2\right)^2
 &\lesssim (1+J/S)^{3/2}S^{1/2}R^{1/2}
             \left(\sum_{u,j}d(|j|)|b_{u,c}(j)|^8\right)^{1/2}\\
 &\lesssim R^3 (J/D)^{3/2}/S .                                    \tag{332′}
 \end{split}
\]
只需 J≳S，反之原整数门为空；d(|j|) 是除数个数。第一次在每个 a 的 J/S 个位置用八矩，之后对 a,u 用 Cauchy，再用一个 j 的 a 除数重数；最后只用了原 (288′) 的 **整 D** 八矩，未给某个固定 u 以八矩均值。不同 j,j′ 上界可再按原 a,u 的 Cauchy，亦可直接用共同上界。

T 小于 p，因此 (319′) 的受限径向表不用补 d=p 倍数；(313′) 对该 T 的比 (1/T+R²/W₀²)(1+LT/V)²≲1/T。真实 (327′) 的这一块正是 a 上述掩膜与该线性变换的配对位置，在 c,χ,ψ,ψ′ 上 Cauchy、用 (332′), J=2D 后，归一
\[
             \lesssim \frac{W₀}{B\sqrt{S T}} .
\]
所以 a b₀≥A^.174 的 (327′) 有号子支可付，余量约 −.001285，临界倍段的常数伸缩不变。若阈值穿过一个双倍框，可用有界变差的 Mellin/对数 Fourier 分离，或**只删整块** S T≥A^.174，余 a b₀≲A^.174；后文采用后一表述，避免对有号和在框内单调取子集。

### 2. 保留 η(p⁻²)，整个均值项可付

对余下固定 S,T（下法其实不需 S T 上界），先估 **整个** −μ_p 项，不先对 k=n₀r+m₀r′ 作近远截断。在 (327′) 先对 b_j b_{j′} 的 p 实参数分离：对光滑紧支 f₀(v) 在 p/Y 段等于 1，对 f₀(v) hat w(jN/(gξuY v)) 在 log v 作 Fourier 展开。每模态给 p 上共同模一外权和不依 p 的新 b_{u,ξ}(j)，其帽各阶导及 Schwartz 界随该频率任意快降。原相位 e_g(j bar u) 不变；(288′) 的整轴 Poisson 证明只需这些有界导数，故新模态仍有 ∑|b|²≲R 乘可积包络。两 j 用联合两个实模态、绝对可积；j 门 p∤j 因 0<|j|≲D<p 自动。A 与 p 互素门、p/(p−1) 等共同有界权留在 p 外权，不要求 p 是整数满段。其余 n,m 的 h 双 Fourier 在 V=RH 上，U(·) 及 q 不依 p。故在 μ_p 前面的 p/(p−1) 已提出后，p 的公共字符和为
\[
 {\cal S}_\eta=\sum_{p\sim Y}d_p\,\bar\eta(p^2),\qquad |d_p|\lesssim1,\qquad
     \sum_{\eta(w)} |{\cal S}_\eta|^2\lesssim wY                    \tag{333′}
\]
对每个固定 w 均成立，即使 d_p 除 p 外还依 w（不可依 η 或方向）。的确直接全特征正交规定 p²≡p′²(w)；每个 p 对 ξ,u 两地分别有 ± 选择，w>2Y，故至多四个 p′。不能先把绝对值移入真 p 和。(A,c)=1 的 p 门不影响这个正估计。

在非零两坐标 (n₀,m₀) 上，原 p 的均值还要减掉 p|n₀m₀ 的位置。每条方向的非零整数乘积 ≪V² 只有 O(1) 个本段素数因子，故这次替代 (333′) 的剩余项为
\(\sum_{p|n₀m₀}d_p\bar\eta(p^2)=O(1)\)，只乘在同一 η 的 n 方向系数中，不再依 j 方向。不会以此理由把任意 large k 求和丢进绝对值。

在 w 的全乘积射影线上，(328′) 未求和之前的列 η(n₀z+m₀) 对不同 [n₀:m₀]_w 正交，整列平方范数 w；η(r/z−r′) 这一次在单位 z 上以 z↦1/z 并换线性式，仍由全射影矩阵限制给算子范数 ≤√w。任意同一 [方向]_w 内的不同整数本原向量在各地比例相位固定，可并在输入系数。两个单位 z 的矩阵相乘故算子范数 ≤w，不以 w 个近似独立的 Weil 数相加。方向半径 D、V 分别按模 w 合类，单类本原个数 ≲1+D²/w、1+V²/w（指数 w 的格；无两独立点时仅正负）。记 N_w 为两界乘积的平方根。令 E_η,H_η 分别是 a~S,b₀~T 的径向表，如 (327′)–(330′)；∥E_η∥₂≲R 逐 c,η 成立，∑_{w,η}∥H_η∥²≲W₀²V²R²L²，且实模态分离后它们都不依 p。由 ∑_{w,η}|S_η|²≲W₀²Y，Cauchy 给 −μ_p 原有号项在同一预算内的相对费用
\[
          \lesssim (W₀/B)\frac{N_w}{Y^{3/2}}
             \lesssim \frac{DV}{B Y^{3/2}}
                 \le A^{-.03378+o(1)} .                              \tag{334′}
\]
确实 (327′) 的前因子在 μ_p 中是 O(1/V²)，两射影算子给 W₀ N_w，随后以 ∥E∥≤R 和 (333′) 对 ∥H∥ 作 Cauchy；最后除 YW₀ R² B²。D,V≫√W₀。若 p|n₀m₀ 的校正用其 O(1) 作为 H 表的方向系数，就连 (333′) 的 √Y 费用也不用。估计 (334′) 后才只剩 p|k 的有号配对；不能在先删近 k 后再用两张独立射影表估均值。

### 3. 什么时候实际命中的整数商 k/p 也可付

仍限真实 b₀~T<A^.174。现在只估 (327′) 的 1_{p|k} 且 |k|≤p A^.025，k=n₀r+m₀r′ 是**本原整数方向的点积**，不是仅模某素数的代号。将两对本原方向最大范数分倍为 M,Z≥1，M≲D/S,Z≲V/T。在一固定 k、固定 (n₀,m₀) 处，j 本原方向 (r,r′) 至多 O(1+M/Z) 个，因为整数解沿步向 (m₀,−n₀)，最大范数 ~Z；转置至多 O(1+Z/M)。k=0 也成立（事实上只有正负）。故对 |k|≤p A^.025、p|k 每个 p 至多 O(A^.025) 个 k，同 (328′) 的真局部 Weil 界，以矩阵行列和的 Schur 或两次 Cauchy，费用
\[
       \lesssim \sqrt{W₀} A^{.025}
                \sqrt{(1+M/Z)(1+Z/M)}\,\|E_\eta\|_2\|H_\eta\|_2 .
\]
这次 p 仍在外面求和，F 与原 b 均可依真实 p；不从 (334′) 第二次索取 S_η 节省。

为计 E_η，对每个 w 正扩大到全部 η，η(a) 的正交因 a≤D<w 强制原 a=a′，故 ∑_η∥E_η∥²≤φ(w)∑_{a∼S}∑_{(r,r′) primitive,\,||(r,r′)||∼M}|b_{ar}b_{ar′}|²。用 (332′) 中 J≍SM、先固定原 ξp 再合 u，
\[
 \sum_{p,w,\eta}\|E_\eta\|_2^2
      \lesssim YW₀² R² (S M/D)^{3/2}/S .
\]
另一边，(313′) 在真实半径 Z 而非最大 V/T 上，给 ∑_{p,w,η}∥H_η∥²≲Y(W₀²+R²T)T R²L²(Z+L)²；T≤A^.174≪W₀²/R²。于是保 (327′) 的 p/V²、对 c,η Cauchy 后相对总预算
\[
 \lesssim \frac{\sqrt{W₀}}B A^{.025}\,
 \frac1{\sqrt{ST}}
 \left(\frac{SM}{D}\right)^{3/4}\frac{T(Z+L)}V\,
                  \sqrt{(1+M/Z)(1+Z/M)} .                           \tag{335′}
\]
若 Z≥M，三项的乘积（从 1/√ST 起）≲√(V/D)/T：用 (SM/D)^{3/4}/√M≲√(S/D) 与 (T/V)(Z+L)√Z≲√(V/T)，因 LT≪V。若 M≥Z，则 (SM/D)^{3/4}√M≲√(D/S)，(T/V)(√Z+L/√Z)≲√(T/V)，因 L² T≪V，合为 ≲√(D/V)/S。故 (335′) 统一至多
\[
        (\sqrt{W₀}/B)\sqrt{V/D}\,A^{.025}
        \le A^{.175055-.264395+(.372720-.246975)/2+.025+o(1)}
        = A^{-.0014675+o(1)} .                                      \tag{336′}
\]
对数多个 S,T,M,Z 取统一软损。这个付款包括两边 gcd 都等于一的真正近行列式，对所有 |k/p|≤A^.025 的真命中成立，不把同模而巨大实商视作近整数。

**余项。** (327′) 的长 j 双本原部分现在可按此顺序支付 a b₀ 大块、**全** μ_p，再支付 (335′) 的小商。余 b₀<A^.174、a b₀≲A^.174、p|n₀r+m₀r′ 且 |(n₀r+m₀r′)/p|>A^.025 的真实有号配对，两个 j 仍是真 g 帽的长段。此处并不声称它是正量，也没有关闭单 y 或原 (279′)。

---

## 真单位大商中的完整中间段：本原薄条和可用 p 的再计数

在真单位子项中（以下列条件限定范围）：p=y~Y，w=ξu~W₀，(k,w)=1、p|k、k≠0，方向 (r,r′)、v=(n₀,m₀) 为有向本原整数对，k=r n₀+r′m₀。两侧径向 a~S,b₀~T，T<A^.174、S T≲A^.174；两 j 仍取当前平滑长帽。仅取实际 q 两标记，H_η 来自同一 (n,m) Fourier 表；不从 (326′) 四次中扣除本段。令原 j 方向、Fourier 方向的最大范数分别 ~M、~Z，故 M≲D/S，Z≲V/T，M,Z≥1。本文证明在**这一真单位大商**里可付全部
\[
                      0<|k/p|\le U_0,\qquad U_0=A^{.088}.           \tag{343′}
\]
k=0 不用非零除数法，已由 (335′) 独立支付。特别覆盖原开放区间 A^.025<|k/p|≤A^.088，不能由此报同 y 全闭。

### 1. 用一张薄条而非逐 k 的空线

固定 p,v 和一个上界 U₀≥1，可连接的本原 r 落在指数 p 的格 \(\Lambda=\{r:p|v\cdot r\}\) 与中心对称凸体
\[
      \|r\|_\infty\lesssim M,\qquad |v\cdot r|\lesssim pU_0
\]
的交内。v 本原故模 p 至少一个坐标是单位；该凸体的面积 ≲M p U₀/Z，因为与 v 正交方向的长至多 O(M)、法向宽 O(pU₀/Z)。若格在此凸体没有两条独立短向量，则所有格点同一直线，整数本原至多正负二项；否则两个逐次极小 λ₁,λ₂≲1，二维格点上界 ≤O((1+1/λ₁)(1+1/λ₂))≲面积/p。换用固定绝对倍的凸体不影响幂。因此每 v 的邻居至多 ≲1+M U₀/Z，转置每 r 至多 ≲1+Z U₀/M。加上 (k,w)=1、k≠0、单位 j 或原紧的下边界只删边，不需任何独立性。对每 p 一次 Schur 即
\[
 \sqrt{(1+M U_0/Z)(1+Z U_0/M)}
      \lesssim U_0+\sqrt{U_0}\,(\sqrt{Z/M}+\sqrt{M/Z}).             \tag{344′}
\]
单用此式与 (335′) 的能量已可取 U₀=A^.050，最紧 −.0014675。下节避免长短比白费，改到 .088。

### 2. 非零 k 还限制同一方向能遇到多少 p

若给定 v，先不定 p。在整数格 Z² 内取全部本原 r 满足 \|r\|∞≲M、|v·r|≲Y U₀，与上节同一薄条计数（余体积 1），至多 ≲1+M Y U₀/Z。每一个允许的非零 k=v·r 大小 ≲Y U₀ 只有 O(1) 个本段 p 因子，故
\[
 \#\{p\sim Y:\ v\text{在该图中有边}\}
       \lesssim Y\min(1,M U_0/Z+1/Y).                              \tag{345′}
\]
转置同理，给定 r 至多 ≲Y min(1,Z U₀/M+1/Y) 个 p。绝不能把 k=0 作为有界除数的 k；本页开头已将它排除。这个计数仅依 M,Z,U₀ 的确定块及真正整数方向，未将方向上某个最难系数改成各 p 可自由换的表。

按 (334′) 先分离原 b_j 光滑 p 实参数，真 g 相位仍在 u 侧，原 j 小于 p；故每个共同模态的 E_η(r) 在固定 ξ,u,η 时独立 p。H_η(v) 已独立 p，因为 b₀~T<A^.174 与 p 无共同因子，q 与 p 的单位门自动成立，U(nβ_q) 仍用原 q。p 外相位及 p/V² 此时只取其一致模长，不从 (333′) 虚取第二次 η(p²) 节省。若原 (A,c)=1 升出 p 筛，(345′) 只会减小。对每个固定 p,w,η 用 (328′) 和 (344′) 的真实行列度，其两侧平方能量只需计该 p **实际有边的方向**。跨 p,w,η 作一次 Cauchy，(345′) 因表不依 p 可分别约去 U₀ 薄条未碰到的 p。置 x=M/Z，则 p 平均后的综合几何因子至多
\[
 \mathcal N(x,U_0)=
 \sqrt{(1+xU_0)(1+U_0/x)
    \min(1,xU_0+1/Y)\min(1,U_0/x+1/Y)}
 \lesssim U_0+\sqrt{U_0/Y}\,(\sqrt x+1/\sqrt x).                   \tag{346′}
\]
当 1/U₀≤x≤U₀，两度的积 ≲U₀²。若 x<1/U₀，只取第一次的 p 比例：乘根后 ≲√[(U₀/x)(xU₀+1/Y)]；x>U₀ 交换两边同理。式中 1/Y 守住真实格只有一条线的极端，无须做任何独立主向量假设。

### 3. 严格归一

(335′) 中原 \(A^{.025}\sqrt{(1+M/Z)(1+Z/M)}\) 现在由 (346′) 代替，能量账不变。具体地，无 p 平均的完整表（先取实模式去 p 依赖）满足
\[
 \sum_{w,\eta}\|E_\eta\|_2^2
  \lesssim W₀² R² (SM/D)^{3/2}/S,\quad
 \sum_{w,\eta}\|H_\eta\|_2^2
  \lesssim (W₀²+R²T) T R² L²(Z+L)² ,
\]
前者是原 (332′) 在固定 ξ、统一真 g 帽对 u 的全 D 八矩，a<D<w 让全 η 正交强制 a=a′；后者是 (313′) 在真同一 q 上的两 U。T≪W₀²/R²。记
\[
       \mathcal W=\frac1{\sqrt{ST}}
                  (SM/D)^{3/4}\ \frac{T(Z+L)}V .
\]
则 \(\mathcal W\lesssim1\)。当 Z≥M 时 \(\mathcal W\sqrt{Z/M}\lesssim\sqrt{V/D}/T\)，当 M≥Z 时 \(\mathcal W\sqrt{M/Z}\lesssim\sqrt{D/V}/S\)，两条由 (335′) 同法：M≤D/S、Z≤V/T、L²T≪V。另一个不大的长短比直接用 \(\mathcal W\lesssim1\)。恢复 (327′) 的 p/V² 和总预算 C R² B²，得到
\[
 \frac{\sqrt{W₀}}B\,\mathcal W\,\mathcal N(x,U_0)
 \lesssim \frac{\sqrt{W₀}}B
          \left(U_0+\sqrt{U_0/Y}\,(1+\sqrt{V/D})\right).            \tag{347′}
\]
U₀=A^.088 时第一项 ≤A^{.175055−.264395+.088+o(1)}=A^{−.001340+o(1)}。第二项即使取 √(V/D) 也仅有该相对基数再加 (.088−.259950)/2+(.372720−.246975)/2≤−.0231；故可保守留 .0010 净余量。以上分倍求和及共同模式的软损统一吸收。结论只是 (343′)，真实剩余仍满足 (342′)，商的下端现在提高到 |k/p|>A^.088。

---

## 真单位大商的纵向四次：0.088 至 0.160，全长小径向可至 0.174

仍在上述限定的真 \((k,w)=1,\ p|k,\ k\ne0\) 原相位中。令 U 是 |k/p| 的统一上界，J=(r,r′)、v=(n,m) 表本原方向（此 n,m 是前文 n₀,m₀），k=rn+r′m；原 j,j′ 分别为 a r,a r′，a~S，Fourier 径向 b₀~T，T<A^.174、ST≲A^.174。M≈∥J∥∞≤O(D/S)，Z≈∥v∥∞≤O(V/T)。真实 η(w) 在 ξ,u 都非主。不对 (326′) 的四个 q 另作假设。本页估的是原 (327′) 的真 δ 子支。

### 1. 不提前对 p 或 j 的径向取绝对值

沿 (334′) 将原两个 b 的光滑 p 实参分离；b_{u,ξ}(ar)overline{b_{u,ξ}(ar′)} 的原 e_g(j bar u) 相位不更换。p/(Y) 及实模态吸入有界 d_p（允许依 w，不能依 η 或 J,v），外 η(A)τ_w(barη)²/φ(w) 仅依 w,η、模长 ≲1，可随整个 H_η(v) 一起在末次 Cauchy。H_η 是联合原 q 与 b₀ 的表，如 (335′)；T<p，其余 p 门在原素数段自动成立。固定 w、v 时，余下 p,a,J 必须保留在 **同一个 η 求和**内：
\[
 \Sigma_{\eta,v}
   =\sum_{\substack{p,a,r,r′:\ 0<|k|\le pU\\p\mid k,\ (k,w)=1}}
     d_p\,b_{ar}\bar b_{ar′}\,
        \eta(a\overline{p^2})\mathcal K_\eta(r,r′;n,m).               \tag{348′}
\]
可再加真实紧下端或其他原支筛，只要它不随 η 改变。尤其不把 p 个不同卷积表随意对齐。以下只在这个 η 二范数上扩本原字符的完整原集；p 已作完有号合并。

### 2. 纵向字符正交：两首一二次式与可数的真实退化

固定 λ|w 素，ω 是 F_λ 的二次特征。对一行 X=(p,a,r,r′)，取 c_X=a/p² mod λ；r,r′,c_X 均为 λ 单位。若 n,m 均为 λ 单位，把局部行写成
\[
 V_{\eta_\lambda}(X)=\sum_{z\ne0}\eta_\lambda
 (c_X[-r′n z +rn-r′m+rm/z]).
\]
令共同输出变量为 y，解这条二次方程的 z 始终非零，计数 \(1+\omega(\Delta_X(y))\)，其中
\[
 \Delta_X(y)=\big(y-c_X(rn-r′m)\big)^2+4c_X^2 rr′nm.
\]
此二次首一、可分（λ 大且奇，rr′nm 全为单位）；在 k 单位时常数 \((c_X k)^2\ne0\)。因此对非主 η_λ，
\(V_{\eta_\lambda}(X)=\sum_{y\ne0}\eta_\lambda(y)\omega(\Delta_X(y))\)。
合全非主局部字符后，
\[
 \sum_{\eta_\lambda\ne1}V_{\eta_\lambda}(X)\overline{V_{\eta_\lambda}(X′)}
 =(\lambda-1)\sum_{y\ne0}\omega(\Delta_X(y)\Delta_{X′}(y))
   -\Big(\sum_{y\ne0}\omega(\Delta_X(y))\Big)
    \Big(\sum_{y\ne0}\omega(\Delta_{X′}(y))\Big).
\]
后一乘积 O(1)：每个首一可分二次在全 y 上的二次符号和等于 −1。若 \(\Delta_X\ne\Delta_{X′}\)，两首一可分二次的乘积不是平方，即使只共一根亦然。乘法特征的完整 Weil 界（与 (328′) 同一经典输入）给纵向配对 O(λ^{3/2})。若两多项式相同，粗界 O(λ²)。若 n,m 恰一者为 0 mod λ，则原有理函数在 λ 单位 z 上是仿射线性或其 z↦1/z 代换，所有值只遗漏一个；每个非主行模 ≤1，纵向配对 O(λ)，不需要为此情形添任何退化类。n,m 本原不同时为零。

在 n,m 单位情形，多项式相同强制令 \(\alpha=c_X rn,\ \beta=c_X r′m\)，有 \(\alpha-\beta=\tilde\alpha-\tilde\beta,\ (\alpha+\beta)^2=(\tilde\alpha+\tilde\beta)^2\)。故两有序标记要么相同、要么为 \((-\tilde\beta,-\tilde\alpha)\)。特别是，给定 X,v，X′ 的本原 j 方向只能在模 λ 的二个指定射影类：
\[
 [\tilde r:\tilde r′]_\lambda=[r:r′]_\lambda
       \quad\text{或}\quad [-r′m/n:-r n/m]_\lambda .                \tag{349′}
\]
方向条件不依 \(\tilde a,\tilde p\)，虽然真实两数相等还需这些标量满足更严的同余。只取 (349′) 作保守上界。CRT 两地的纵向配对准确为二个局部配对之积。

### 3. Schur 纵向 Gram 的行和；双局部例外不反复取根

记 N₁=M Y U/Z。对固定 v、X，未定 p 的全部 j 本原方向满足同一 Z² 内的中心对称薄条 \(\|\tilde J\|_\infty\lesssim M,\ |v\cdot\tilde J|\lesssim YU\)。若指定它在若干 λ|w 处各为 (349′) 的一个类，令这些 λ 的乘积 d|w，则所成齐次格指数 d。按 (344′) 的面积与逐次极小值，本原点数 ≲1+N₁/d；若仅一条直线，仍只 ± 两点。非零整数 \(\tilde k=v\cdot\tilde J\) 每个只给 O(1) 个本段真 p；\(\tilde a\) 最多 O(S) 个。两个地方的交换/不交换最多四种。因此在相应局部退化的 X′ 行数 ≲S(1+N₁/d)。这一步仅去除**不随 η 改变**的支筛，在 Gram 绝对行和中合法。k=0 必须事先排除。

所有模 w 本原 η 的行配对相对 W₀^{3/2}，每一个退化局部只多至多 √λ。把可能的两地交集一次计入 d=w（或用有限重叠和上界），得每行绝对和
\[
 \lesssim W₀^{3/2}S\sum_{d\mid w}\sqrt d(1+N₁/d)
           \lesssim W₀^2 S(1+N₁/\sqrt{W₀}).
\]
Gram 自伴，列和同界，故
\[
 \sum_{\eta(w)}^*|\Sigma_{\eta,v}|^2\lesssim
 W₀^2 S\left(1+\frac{M YU}{Z\sqrt{W₀}}\right)
 \sum_{p,a,J\ {\rm in}\ (348′)} |b_{ar}b_{ar′}|^2 .               \tag{350′}
\]
这一改进靠真正 η 纵向碰撞，并非把已付的 (341′) 再用于两不同整数方向。

### 4. 与原 q 及 g 能量联合归一

固定 a,J,w 时，(348′) 中 (p,v) 对数 ≲1+Z YU/M：仍先在无 p 的整数格内数本原 v，再由非零 k 除数恢复 p。对固定 ξ 合真 u 的整 D 八矩用 (332′) 中 J 的尺度 SM；实模式的衰减包络照旧。因而
\[
 \sum_{w,v,\eta}|\Sigma_{\eta,v}|^2\lesssim
 W₀^3 R^2 (S M/D)^{3/2}
  \left(1+\frac{M YU}{Z\sqrt{W₀}}\right)
  \left(1+\frac{Z YU}{M}\right).
\]
原 (350′) 的 S 恰被 (332′) 的 1/S 抵消，不能再多取一次径向省量。另一侧 (313′) 给 ∑_{w,η,v}|H_η(v)|²≲W₀² T R²L²(Z+L)²，因 T≪W₀²/R²。Cauchy 集合是同一 (w,η,v)，无需从 H 移去 η(st) 或打散 q；它一直保留在这张联合表。恢复 (327′) 的 Y/V² 和 C R²B² 预算，相对得
\[
 \frac{\sqrt{W₀}}B\,W_1\,\frac1Y
     \sqrt{\left(1+\frac{M YU}{Z\sqrt{W₀}}\right)
                 \left(1+\frac{Z YU}{M}\right)},\qquad
 W_1=(S M/D)^{3/4}\frac{\sqrt T(Z+L)}V .                           \tag{351′}
\]
W₁≲1，因 M≤D/S,Z≤V/T、LT≪V。展开两根，可分别用 1/Y、U/W₀^{1/4}、√(U/Y)√(Z/M)、√(U/(Y√W₀))√(M/Z)。当 Z≥M，由 (335′) 的同一尺度估计有 \(W_1\sqrt{Z/M}\lesssim\sqrt{S V/D}/T\)；当 M≥Z，\(W_1\sqrt{M/Z}\lesssim\sqrt{D/(S V)}\)，因 L²T≪V。各反向不大的因子用 W₁≲1 即可。

取 U=A^.160。若 ST≥A^.145，沿 (346′),(347′) 的**原**绝对薄条法，其主项保留 \(1/\sqrt{ST}\)，归一至多 .175055−.264395+.160−.145/2=−.001840；原 √(U/Y) 的长短比项也有更大余量。若 ST≤O(A^.145)，用 (351′)，危急的第一长短比在 √W₀/B 外的指数至多
\[
 (.160-.259950)/2+(.145+.372720-.246975)/2=.0853975 ,
\]
相对总预算 ≤−.0039425；U/W₀^{1/4} 项的附加上指数 .160−.349765/4=.07255875。故有
\[
 \boxed{\quad (k,w)=1,\quad p|k,\quad 0<|k/p|\le A^{.160}
           \quad\hbox{的真实有号段均可支付。}\quad}                 \tag{352′}
\]
可守留 .0015；若使用整倍段分界 ST~A^.145，常数伸缩无碍。同理在 ST≤A^.060 时可取 U=A^.174；危急长短比附加上指数仅 (.174−.259950)/2+(.060+.372720−.246975)/2=.0498975，主项附加 .174−.349765/4=.08655875，较预算仍余 .00278125。
\[
                   ST\lesssim A^{.060},\quad |k/p|\le A^{.174}       \tag{353′}
\]
亦付。(352′),(353′) 不涉及 k=0（原另付），只在单 y 双本原比较的实际单位商上。最稠密 S=T=1 的绝对可达商上界约 A^.36，故这些不是全长单位商证明。

---

## 31.16 二素导子比较：投影后的真混合双短窗及整数行列式

接 dpoisson_conductor_max (1)–(6)，所有参数及真实 $a$、$c$ 与 $s$ 的单位门不改，$Q_*=A^{.4380}$。本页只处理其 (6) **同一**高输出导子正平方；不给原高通稿 (10) 中某个孤立有号掩膜扩大正频窗。可取高通稿的完整补表 $(+)$ 和原来的 $(-)$ 分别计算，下文先写 $C_B(r)=\sum_{p\in\mathcal P}(p{\bf1}_{p\mid r}-1)$ 的 $(+)$。

### 1. 在本比较重做 $r=0$ 与同 $s$

记 $\Pi=\Pi_{c,>Q_*}$，$T_s$ 是原非零 $k$ 的物理函数（外含原 $\beta_s$），$F_s$ 为其补足 $k=0$ 后的函数，$F=\sum_sF_s$。对于未投影 $T=\sum_sT_s$，高通稿在 $r=0$ 所用 $\sum_c\|T\|_2^2\lesssim C^2 S H$ 及各 $s$ 独立的 $\sum_{c,s}\|T_s\|_2^2\lesssim C^2 S H$ 均适用；$\Pi$ 为加性正交投影，在此完整物理范数中收缩。补上的物理中心精确是 $F_s-T_s=\beta_s\psi(0){\bf1}_{(v,c)=1}$，不是随意去掉均值。因为 $q=c/(x,c)$，Parseval 与 Ramanujan 给
\[
 \sum_{c\asymp C}\|\Pi{\bf1}_{(\,\cdot\,,c)=1}\|_2^2
 \le\sum_{q>Q_*}\sum_{d\asymp C/q}(dq)^{-1}\varphi(q)d^2
 \lesssim C^2/Q_* .                                           \tag{1}
\]
故在 (6) 的 $r=0$ 乘 $J\widehat w(0) C_B(0)$ 后，用平方根范数三角，原非零 $k$ 项相对至多 $B^2 H/P$，整个中心相对至多 $B^2S/(P Q_*)$；同 $s$ 与 $r=0$ 的交集亦用 (1) 对每个 $s$ 独立相加即可。此交集不含异 $s$ 交叉。

同 $s$ 对全部 $r$ 的和是 $\sum_{c,x,s}{\bf1}_{q>Q_*}W_c^+(x)|L_{F_s}(x)|^2$。对于 $T_s$，只在这个正量上去掉导子门，直接用原高通稿 (9)；$F_s-T_s$ 的高导子带窗平方按 conductor_max (4) 逐 $s$ 相加（只用 $O(S)$ 而非 $S^2$）。用同一范数三角并恢复以上交集，得到这两种重复的有号并在新高导子比较中相对 $\lesssim B^2H/P+B^2H^2/(PS)+B^2S/(P Q_*)\le A^{-.027618+o(1)}$。以上在 $(−)$ 中亦可做，$C_B(0)$ 换为相应不大于 $B^2$ 的数，同 $s$ 真非零 $k$ 的整平方亦不大于原 (9)。结论是现在可以只证明同一新平方的 $r\ne0$、$s\ne t$；这一步并非从未经投影的两个有号分项直接删去所得。

### 2. 保真实 $C_B$、任意非单位 $r$ 的整数核

将 conductor_max (5) 代入 (6) 两侧，$s,t$ 为原不整除 $A c$ 的真素数，$X=sm,\ Y=tn$，其中 $m,n$ 非零、$(mn,c)=1$，原双 Schwartz 帽为 $\widehat\psi(-Hm/c)\overline{\widehat\psi(-Hn/c)}$。称 $D=A(X-Y)-a r X Y$。对于固定的 $c,r,s,t,m,n$，输入两个物理模点为 $A\overline{aX}, A\overline{aY}$；其插在平移 $r$ 和投影中的核恰为
\[
  \frac1c\sum_{\substack{q\mid c\\q>Q_*}}
                c_q\!\left(A(X-Y)-a r X Y\right).                \tag{2}
\]
理由：若用 $L(x)=\sum_v F(v)e_c(xv)$ 及 $\mathcal C(r)=\sum_vF(v)\overline{F(v+r)}$，逆 Fourier 为 $c^{-1}\sum_x |L(x)|^2 e_c(xr)$。固定两物理点后，分 $x=dy,\ (y,q)=1$，$q=c/d$，得到 $c_q(r+A\overline{a X}-A\overline{aY})$。乘单位 $-a X Y$ 不改 Ramanujan 和，即为 (2)。特别不需要 $(r,c)=1$、$(a,A)=1$、$(m,n)=1$，也不另加 $(mn,A)=1$；允许 $A$ 与 $m,n$ 有公因子。两投影和两份模点都在同一正比较；没有把投影后的函数在非单位 $v$ 处再置零。

于是准确所余为
\[
 \operatorname{Re}JH^2\sum_{c\asymp C,(c,Aa)=1}
 \sum_{r\ne0}\widehat w(rJ/c) C_B(r)
 \sum_{s\ne t,\ m,n}^{*}\!
   \beta_s\bar\beta_t\,\widehat\psi(-Hm/c)\overline{\widehat\psi(-Hn/c)}
       \frac1c\sum_{q\mid c,\ q>Q_*}c_q(D),                        \tag{3}
\]
星号是上述全部原门，分母仍 $a C^2 N S^2$。$(−)$ 将 $C_B(r)$ 换为 $\sum_{p\in\mathcal P:p\nmid c}(p{\bf1}_{p\mid r}-1)$；不存在给 $p\mid c$ 定义 $j\bar p(c)$ 的步骤。

### 3. 真混合支上的整数共振和近共振

$R_*=C/J=P/a$ 至固定对数伸缩。沿 Schwartz 帽把 $|r|$ 截至 $\lesssim R_*$，所有变量只损预定小幂。给定非零 $r$ 与整数 $D$，有精确整数分解
\[
            (A+a r X)(A-a r Y)=A^2+a rD .                         \tag{4}
\]
两因子均非零，因为 $s\mid X,t\mid Y$ 且 $s,t\nmid A$。当 $|D|\ll A^{O(1)}$ 时，定 $r,D$ 后可能的有号 $X,Y$ 至多除数级；$X,Y$ 非零，真标记 $s\mid X,\ t\mid Y$ 也至多除数级，$\ m=X/s,n=Y/t$ 遂定。不用互反、素数等分布或 $r$ 为单位。

若 $D=0$，(2) 在 $[0,1]$ 中，因为 $\sum_{q\mid c}\varphi(q)=c$。因此这一全 $r\ne0$、异 $s,t$ 支的绝对值 $\lesssim JH^2 C B R_*\asymp C^2 B H^2$；相对至多 $B H^2/(a N S^2)\le A^{-.587106+o(1)}$。已用 $\sum_{0<|r|\lesssim R_*}|C_B(r)|\lesssim B R_*$，由 $\sum_p(p{\bf1}_{p\mid r}+1)$ 与 $R_*\gg B$ 得；$(−)$ 依相同非负大权即可，也不要求 $C_{B,c}$ 独立 c。

若 $D\ne0$，固定此整数，不计与 $c$ 有关的原门及有界实帽，(2) 的平均绝对值满足
\[
  \sum_{c\asymp C}\frac1c
   \left|\sum_{q\mid c,\ q>Q_*}c_q(D)\right|
 \le \sum_{q\ll C}\frac{(q,D)}q\sum_{d\asymp C/q}\frac1d
 \lesssim \tau(|D|)\log^{O(1)}(2A).                              \tag{5}
\]
由 (4),(5)，$0<|D|\le D_1$ 对 (3) 的绝对费用 $\lesssim J H^2 B R_* D_1\asymp C B H^2D_1$，相对
\[
                  \lesssim \frac{B H^2 D_1}{a C N S^2}.            \tag{6}
\]
真十六个端点的 $\min\log_A(C N S^2/(B H^2))=1.189146$（即 $c+\nu+2\sigma-.015-2h$）。取 $D_1=A^{1.188}$，(6) 最坏指数 $-.001146$，充分小软损可保 $-.0008$。因此 (3) 中只有 $|A(s m-t n)-a r s t m n|>A^{1.188}$ 的有号大行列式及 $q> A^{.4380}$ 必须继续估。这不是异标记整体闭合，亦不把低导子和小 $D$ 当作原 (10) 的独立绝对付款。

---

## 31.16 真二素：原物理二次矩合两素、两真频的低共同行列式

**独立比较。** 这是从 [Codex #517 §2 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) 的真实 $m$-Poisson 相位重新做，不是在有理高通 (10) 或导子稿 (6) 内移用付款。只取 #417 的第一次方差输入和 #517 的抽出实帽、保留实际点；不引用 #517 (5) 在 $2h<\nu,\sigma$ 才能过线的结论。以下保留完整正平方、整数行与两真实时钟；随后以稀表给出新的长连续频段。

沿真二素原尾框。左 $u,d\sim N=A^\nu$ 为真素数，$u-d=g\ell>0$，$\ell\sim P=A^{j_0+\eta}$，$1\le g\lesssim F=N/P$；右 $r,s\sim S=A^{\pi-j_0}$ 是互异真素数，均不整除 $A$。$H\asymp_{\log}NPS^2/A$, $V=S/H$, $C=NS$, $X_0=N^2S$。$r,s$ 的区间可能重叠：先在原**有号线性式**把每对 $s\ne r$ 以独立二色随机划分取 $r$ 在第一色、$s$ 在第二色，再乘 4 取期望即可。故固定一色时所有本页的内素数均与真行素数 $r$ 不同。固定 #517 (3) 的一个共同分离模式，$s$ 的权可收入 $\psi_s$，有共同 Schwartz 包络；各模式尺度导数只损可预选小幂。目标为原频差 $\ll C^2 A^{-\epsilon}$（在 #517 已提出 $M/(P S^2)$ 后）。以下始终保留这些实帽；不使用任意依赖 $d,\ell,g$ 的内 $s$ 权。

### 1. 正物理平方与实际两份局部频率

原位置取 $c=ur$，$0<Y<c$，$Y\equiv A g\bar d(c)$，$(d,ur)=1$。令 $X_j=Y+cj$，$D_s(X)={\bf1}_{s\mid X}-1/s$。整 $k$ Poisson 再减整数零，给
\[
   H\sum_{s,j}\phi_s((j+Y/c)/V)\,D_s(X_j)+O_D(A^{-D}),\qquad
                  \phi_s(x)=\widehat\psi_s(-(S/s)x).
\]
确实 $s\mid X_j$ 选出 $n=X_j/s\equiv A g\overline{ds}(c)$；完整均值 $(H/s)\sum_j\phi_s((j+Y/c)/V)=\psi_s(0)+O_D(A^{-D})$，因 $s/H\asymp V$ 有固定正幂。相位 $A/(u\ell sr)$ 及原帽在 #517 (3) 已先共同分离，不能当作原本不存在。用 $\#\nu\lesssim X_0$ 在原行上 Cauchy 提走外权，所需新的充分平方是
\[
             \mathcal E\ll X_0 V^2 A^{-\epsilon_1},
       \qquad H^2 X_0^2 V^2\asymp C^4 .                         \tag{1}
\]
此处 $\mathcal E$ 是每行 $|\sum_{s,j}\phi_s D_s|^2$ 的和。原色内仍可在取行绝对值或 Cauchy 前保持有号和。

为合法扩行，在完整非负 (1) 内把 $d,\ell,g$ 扩至独立正整数区间 $d\asymp N,\ell\asymp P,1\le g\le F_1\asymp_{\log}F$，保 $(d,A r\ell)=1$，$u=d+g\ell\asymp_{\log}N$，$r$ 保真色素数，总行数 $\lesssim NPF S=X_0$。可分有限倍段及对数伸缩；以下允许充分小幂损。对该 $d,\ell,r$，取 $0\le z_0<d$ 满足 $r\ell z_0\equiv A(d)$、$K_0=(A-r\ell z_0)/d$，定义
\[
 f(g)=\frac{gK_0-rz_0}{r(d+g\ell)},\qquad
 X_g(w)=r(d+g\ell)(w+f(g)),\quad w\in\mathbb Z.
\]
这一整数线有 $d X_g(w)+u r(z_0-d w)=A g$，故每个 $X_g(w)\ne0$（$r\nmid A g$）。在原真行 $j=w+\lfloor f(g)\rfloor,\ Y/c=\{f(g)\}$，正是原点。新增行用同一整数线定义，不必对不可逆的 $d\bmod ur$ 求逆。所有 $s\sim S$ 大于扩大后的 $d,u,g$ 一个固定幂，故 $(s,ur)=1$ 仍由颜色及尺度保证。

在每行仅将两侧 $s_1=s_2$ 的整对角单独支付：每 s 的有效 w 真窗长 $\lesssim V<s$，故至多一个真命中；每 w 的非零 $X_g(w)$ 只给除数个 s。逐行对角平方 $\lesssim V+V^2/S$，远小于 $V^2$，尾按 Schwartz 处理。下面对 $s_1\ne s_2$ **不删 $w=w'$**，让两个 w 各自走完整实帽。逐 s 真窗的进程 Poisson 是
\[
 \sum_w\phi_s((w+f(g))/V) D_s(X_g(w))
 =\frac V s\sum_{s\nmid j}\widehat\phi_s(jV/s)
          e_s(-j f(g)) e(j f(g)/s).                             \tag{2}
\]
$e(t)=\exp(2\pi it)$，有限分数采用模 s 的单位逆。所有 $s\mid j$ 的整包恰与均值相消。两份有效 $0<|j_i|\lesssim H\ll s_i$，各自是真 Schwartz 频。令
\[
    q=s_1s_2,\qquad \kappa=s_2j_1-s_1j_2 .
\]
则 $(\kappa,q)=1$，特别 $\kappa\ne0$；平方开两份后系数为
$V^2/(s_1s_2)\widehat\phi_{s_1}(j_1 V/s_1)
 \overline{\widehat\phi_{s_2}(j_2 V/s_2)}$
乘 **一份共同相位** $e_q(-\kappa f(g)) e(\kappa f(g)/q)$。有效带 $|\kappa|\lesssim S H=q/V$ 至固定伸缩。


#### 固定行列式的原标记计数

固定任一有号非零整数 $\kappa$。合 $s_1,s_2$ 及 $j_1,j_2$ 的真实样本数 $\lesssim S H$：令 $h=(|j_1|,|j_2|)\mid\kappa$，$a_i=j_i/h$。固定既约的 $a_1,a_2$ 后，$a_1s_2-a_2s_1=\kappa/h$，在 $s_i\asymp S$ 中至多 $O(1+S/\max|a_i|)$ 解。正负已含，按 $\max|a_i|\lesssim H/h$ 合计 $\lesssim (H/h)^2+S H/h$，再合 $h\mid\kappa$ 即得，因 $H\ll S$。计算上界不需素数等分布；在 (2) 和 (5) 仍用真实素门。

---

## 31.16 真二素：在同一物理二次矩成组合起稀疏共同行列式

接 physical_gjoint_max (1),(2)；不需逐 $\kappa$ 的 (5)，也不把两种证法的省量相加。新步骤是保留 $\kappa/(s_1s_2)$ 的**整张有号稀表**，在扩大后的整数行（可能给非单位样本）使用实际系数能量的项目大筛。

### 1. 同一有号稀表

沿前稿，在原有号线性式先用二色分开外真素 $r\sim S$ 与内 $s\sim S$，固定颜色模式。完整正平方 (1) 已提走原行复权，扩至 $d\asymp N,\ell\asymp P,\ 1\le g\le F_1\asymp_{\log}F=N/P,\ (d,A r\ell)=1$ 的整数行；$u=d+g\ell\asymp_{\log}N,\ C=NS,\ X_0=N^2S,\ V=S/H$。原紧支及余量、对数或任意小固定幂的帽伸缩沿前稿。这里 $s_1\ne s_2$ 为第二色两枚真素数，$q=s_1s_2\asymp S^2$；$k_i$ 是各个真钟 (2) 的非零局部整数频率，$|k_i|\lesssim H\ll S$，带原 $\widehat\phi_{s_i}(k_i V/s_i)$。设 $\kappa=s_2k_1-s_1k_2$，$(\kappa,q)=1$。现在在同一二次矩开出的**有号**表保 $0<|\kappa|\le K,\ 1\le K\lesssim SH$；也可再乘只依 $(q,\kappa)$ 的既定有界掩膜。

令 $\gamma(q,\kappa)$ 为合原有序配对的真实两帽乘 $S^2/q$，不依 $d,\ell,g,r$。每 q 至多两种素数次序；定次序后 $\kappa\bmod s_i$ 各读出 $k_i$ 的类，每类在有效实窗至多一份。在每个 q 上 $|\kappa|\le K\ll q$ 亦不碰撞。由上节固定行列式的真实标记计数（定非零 $\kappa$，求 $h\mid\kappa$ 和 $a_i=k_i/h$ 的直线，所有实际 $s_1,s_2,k_1,k_2$ 共 $\lesssim SH$），得
\[
 |\gamma|\lesssim1,\qquad
   \Sigma_K=\sum_{q,\kappa}|\gamma(q,\kappa)|^2
                    \lesssim S H K .                              \tag{1}
\]
总能量亦不超过 $\lesssim S^2H^2$。这是一张与样本无关的真表，而不是把复合 q 当单素。原整数线 $X=X_g(0)$、$c=ur$、$f=X/c$；由 $(q,c)=1$，
\[
              e_q(-\kappa f)e(\kappa f/q)=e_c(\kappa X\bar q).
                                                                    \tag{2}
\]
故待估是 $V^2/S^2$ 乘整数行对同一 $T_K(c,X)=\sum_{(q,c)=1,\kappa}\gamma(q,\kappa)e_c(\kappa X\bar q)$ 的有号和。真行的 $(q,c)=1$ 自动；扩至全样本的估计中仍用这个定义。

### 2. 非单位行的恢复，不损一个 $F$

设 $\delta=(X,c),\ c'=c/\delta,\ x'=X/\delta\bmod c'$，于是 $(x',c')=1$。由 $dX+ur z_0=A g$，$r\nmid X$（$r\nmid A g$）、$\delta\mid u,\ \delta\mid Ag$。特别 $\delta\lesssim N$。取 $\delta_1=(\delta,A),\ b=\delta/\delta_1$，则 $b\mid g$，不要求 $(b,\delta_1)=1$。先数 $r,\ell,g$，对每个给定 $g,\ell$，$\delta\mid d+g\ell$ 限 d 一类，$1+N/\delta\lesssim N/\delta$。此类实际行数 $X_\delta$ 故满足
\[
 X_\delta\lesssim X_0/(\delta b),\qquad
 \sum_{\delta:X_\delta>0}\sqrt{X_\delta}
       \lesssim \sqrt{X_0}\sum_{\delta_1\mid A}\delta_1^{-1/2}
                                  \sum_{b\lesssim F} b^{-1}
       \lesssim\sqrt{X_0}.                                        \tag{3}
\]

固定 $\delta$，给定 $c',x'$：由 $c'=(u/\delta)r$ 且 $S^2\gg NS$，唯一读出可能的 $\asymp S$ 素因子 r 并恢复 $u=\delta c'/r$。模 r 得 $g/d=\delta x'/A$；两行同像则 $r\mid g d'-g'd$，因 $FN<S$ 有至少 $.010662$ 的幂间隔，须是实分数相等。写 $(g,d)=(k g_0,k d_0)$ 为同一既约分数的正缩放。由 $u=d+g\ell$，$k\mid u$；定 k 后 $\ell$ 唯一。故重数至多除数级，**不要求扩大后的 $g,d$ 既约或 $u,d$ 为素数**。所有输入 $s_i>u$ 且由颜色不同于 $r$，故 $(q,\delta)=1$；真行 (2) 即同一张表 $T_K(c',x')$。

### 3. 以真实能量作本原项目大筛

使用 pinned [571 式 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) 和 [573 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 的实互反；不是直接用 #573 (1) 写死的满表 $S^2K$。
\[
 \sum_{c'\le D}\sum_{x'(c')}^*|T_K(c',x')|^2
             \lesssim (D^2+S^2K)\,\Sigma_K \qquad (D\ge1).        \tag{4}
\]
取 $V_0\asymp S^2/K\gg1$，每个单位类 $x'$ 选 $\asymp V_0$ 个整数代表 $y=x'+j c'$、$0\le y\le2c'V_0$。互反给
\[
 e_{c'}(\kappa x'\bar q)=e_q(-\kappa y\bar c')\,
                         e((\kappa V_0/q)y/(c'V_0)).
\]
$|\kappa|V_0/q\ll1$；将末实相位乘在 $0\le t=y/(c'V_0)\le2$ 上为一的固定光滑紧支函数，沿 t 反演。每个实模式 $\xi$ 对各 $(q,\kappa)$ 的乘子一致 $\ll_B(1+|\xi|)^{-B}$，而 $e(\xi t)$ 在整表外；故模式的总系数能量仍由 (1) 与可积包络控制。

在 $\mathcal L_q$ 有限斜率 $z=y\bar c'$ 上定义 $F_{q,\xi}(z)=\sum_\kappa\gamma_\xi(q,\kappa)e_q(-\kappa z)$，任一 $s_i$ 处非有限均补零。每个 $\kappa$ 在两素坐标均为单位，在每个局部有限点的条件和为零，无穷远点也为零。这是 #571 的本原分量，$(c',q)>1$ 时自动补零。由有限加性 Parseval 及 $\kappa\bmod q$ 互异，其在全 $\mathcal L_q$ 的平方**均值** $E_q(F_{q,\xi})\le\sum_\kappa|\gamma_\xi(q,\kappa)|^2$（有限斜率点数 $q\le J_q$）。$q$ 只有两枚相异素因子，#571 (2) 的 $\tau(q)^2D_{\omega(q)}$ 仅对数级至小幂。

所有 $(c',y)$ 是本原整数点，形变 $\mathrm{diag}(\sqrt{V_0},1/\sqrt{V_0})$ 后在半径 $O(D\sqrt{V_0})$ 内；依 #573 的同一正权大帽控制。#571 (2) 的面积加模数平方给 $O(D^2 V_0+S^4)$ 乘上述总能量。除代表数 $\asymp V_0$，在平方根范数按可积包络合实模式即为 (4)。不把加性非单位 x 塞入单位表；$D$ 在应用中是 $O(C/\delta)$。

### 4. 同一归一及未付顶带

固定 $\delta$ 时用第 2 节重数、Cauchy 与 (4)：
\[
  |\sum_{\nu:\ (X,c)=\delta} T_K(c',x')|
         \lesssim\sqrt{X_\delta}(C/\delta+S\sqrt K)\sqrt{\Sigma_K}.
\]
依 (3) 合 $\delta$，还原 $V^2/S^2$，对同一二次矩基数 $X_0 V^2$ 得
\[
  \boxed{\displaystyle
   \frac{|\mathcal E_{0<|\kappa|\le K,\ s_1\ne s_2}|}{X_0 V^2}
      \lesssim\left(\frac{HK}{S^2}+
                    \frac{H K^2}{N^2 S^2}\right)^{1/2}.}          \tag{5}
\]
下标是前稿 (1) 完整正整数行比较开出的**有号子部**。原十六角点
$\min(2\sigma-h)=.490146,\ \max(2h-\sigma)=.006734,\ \max(3h-2\nu)=-.040182$。例取统一 $K=A^{.4895}$，(5) 两项**开根前**最坏上界分别 $\le-.000646,\ -.040182$（第二项只用 $K\le SH$）；合计软损前开根 $\le-.000323$，可在二次比较留 $-.0002$。自适应地，对 $K\lesssim SH$ 且 $K\le(S^2/H)A^{-.0005}$ 亦有严格余量。若由完整二次矩回前稿原线性目标，还需**再**开一次根；顶带未证，不报告线性整体省。

在**全** $K\asymp SH$，(5) 的平方恢复 $H^2/S+H^3/N^2$，与 #573 (2) 原 $m=2$ 基线相同，部分框的第一项还是正指数。真正稀疏的有号表给出了连续共频子带，未解决余下顶带。前稿逐模式路线独立工作在更短子带；不能把两个证明的省量相加。

---

## 31.16 真二素：剩余高共频保留 g 的同一个有号四列相关

这是 physical_ksieve (2)–(5) 的同一整数正行比较，选平滑的真实顶带，不把低带省量乘入顶带，也不宣称付清了它。沿 PQ 十六角 \(\nu=.275288\pm .000010,\ \pi=.499582\pm .000010,\ \eta=.061696\pm .000010,\ .166050\le j_0\le.172850\)；写 \(\sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1,\ N=A^\nu,\ P=A^{j_0+\eta},\ F=N/P,\ S=A^\sigma,\ H\asymp_{\log}A^h,\ V=S/H,\ C=NS,\ X_0=N^2S\)。内素数与外真素数 \(r\sim S\) 已在线性层分成两色。行是 \(d\asymp N,\ell\asymp P,\ 1\le g\le F_1\asymp_{\log}F,\ u=d+g\ell,\ (d,Ar\ell)=1,\ c_g=ur,\ X_g=gK_0-rz_0,\ r\ell z_0+dK_0=A\)。所有 \(X_g+c_gw\ne0\)，因 \(d(X_g+c_gw)\equiv Ag\bmod r,\ r\nmid Ag\)。请保留 physical_gjoint_max 的原 Schwartz 口径、颜色和固定的共同分离模式。

### 1. 选择可以在物理行上支付重标记的真实顶带

取固定光滑紧支函数 \(\chi\)，在 \([-1,1]\) 等于 1。令 \(\lambda_0=A^{-.0006}/H\)。在两不同内素的真实时钟表中，\(\lambda=\kappa/q=j_1/s_1-j_2/s_2,\ q=s_1s_2\)。低侧 \(\chi(\lambda/\lambda_0)\) 的所有支集满足 \(|\kappa|\lesssim S^2 A^{-.0006}/H\)，故由 ksieve (5) 已付；截断支包括交界，由同一张真实有界 \((q,\kappa)\) 掩膜处理。顶侧用 \(1-\chi(\lambda/\lambda_0)\)，不另算更小整数 K。它是一整张有号表 \(\gamma_{\rm top}(q,\kappa)\)，与 \(r,d,\ell,g\) 无关，其能量 \(\Sigma\lesssim S^2H^2\)。下文提出原公共 \(V^2/S^2\)，即比较 \(|\sum_{\nu}T_{\rm top}(c_g,X_g)|\) 与 \(X_0 S^2\)，其中 \(T=\sum_{q,\kappa}\gamma_{\rm top}e_{c_g}(\kappa X_g\bar q)\)。

用实 Fourier 把顶侧写成总变差 \(O(1)\) 的共同平移测度 \(\mu\) 的积分：它是零平移原子减去 \(\theta=\xi/\lambda_0\) 下 \(\widehat\chi(\xi)d\xi\) 的像。对每个 \(\theta\)，有 \(e(\theta\lambda)=e(\theta j_1/s_1)e(-\theta j_2/s_2)\)。所以一次 \(T\) 仍是两不同 s 的原单列 \(U_{s,\theta}\overline{U_{s',\theta}}\) 有号积再积分，真实单列为
\[
 U_{s,\theta}(g)=\frac S s
    \sum_{s\nmid j}\widehat\phi_s(jV/s)
       e_{c_g}(jX_g\bar s)e(\theta j/s).
\]
真的原帽/内权已在 \(\phi_s\)，不取共轭以前换筛。互反后按完整 j 作逆 Poisson，设 \(f_g=X_g/c_g\)，得到
\[
 U_{s,\theta}(g)
    =H\sum_w \phi_s((w+f_g+\theta)/V)
                 ({\bf1}_{s\mid X_g+c_gw}-1/s),\qquad H=S/V.       \tag{1}
\]
这里先分 \(s\mid j\) 的全包，两项具有同一实平移；若采用另一实 Fourier 符号，只需统一改 \(\theta\) 的方向。整数检测仍是原来的 \(X_g+c_gw\)，不把 \(\theta\) 加进整数。这一步只需 \((c_g,s)=1\)，并不需 \((X_g,c_g)=1\)。实模式截在 \(|\xi|\le A^\tau\) 后 \(\theta\) 与有效 \(w\) 全是 \(A^{O(1)}\) 大小，只会遇非零的 \(A^{O(1)}\) 整数。其外按任意阶包络和原频率平凡上界截掉。对每行、每个剩余平移，由有效实窗长 \(V A^\tau<s\)、每个串最多一次实际命中、整数除数界及 \(\sum_{s\sim S}1/s\lesssim1\)，
\[
    \max_s|U_{s,\theta}|\lesssim H,\qquad
    \sum_s|U_{s,\theta}|\lesssim H V=S,\qquad
    \sum_s|U_{s,\theta}|^2\lesssim S H.                              \tag{2}
\]
所有软损在严格边际前预选充分小；行可非单位。原先为 (5) 在有限 \(|j|\le H A^\tau\) 截的尾，在作 (1) 前按 Schwartz 还原，损任意小幂。

### 2. 顶表完成 g 后作一次 Cauchy；行对角与真素重合在同一平方支付

只对 \((r,d,\ell)\) Cauchy，不拆 g 或内素：
\[
 |\sum_{\nu}T(c_g,X_g)|^2
 \lesssim (X_0/F)\sum_{r,d,\ell}\sum_{g,g'}T(c_g,X_g)
                                    \overline{T(c_{g'},X_{g'})}.       \tag{3}
\]
右内和目标是 \(X_0 F S^4\)，不是 \(X_0 S^4\)。第一部分 \(g=g'\) 仍保整张 \(\gamma_{\rm top}\)。对任一 \(\delta=(X_g,c_g)\)，ksieve §2 已给每个 \((c_g/\delta,X_g/\delta\bmod c_g/\delta)\) 除数级重数，故 (4) 的稀表正二范数给 \(((C/\delta)^2+S^3H)\Sigma\)。可用 ksieve 的 \(\delta/(\delta,A)\mid g\) 得不同 \(\delta\) 至多 \(F A^{o(1)}\)；于是相对本内预算上界
\[
 \frac{\sum_\nu |T(c_g,X_g)|^2}{X_0 F S^4}
     \lesssim\frac{H^2}{F S}+\frac{H^3}{N^2}.                       \tag{4}
\]
真实共角 \(2h-\sigma-\log_A F=\nu+3(\pi+\eta)-2\le-.040808\)；
\(3h-2\nu\le-.040182\)，是两个独立的严格负数。实际上从定义
\(\ell X_g=uK_0-A,\ (\ell,u)=1,\ r\nmid X_g\) 可见
\(\delta=(X_g,u)=(A,u)\mid A\)，故导子和不必花 F；(4) 使用宽松表已足。

现在限 \(g\ne g'\)。每张顶表本身是 \(s_1\ne s_2\)；第二张用另一独立的同一测度平移 \(\theta'\)，保两完整实帽。若两张表任意一对内素相同，在每对外行、两平移固定时由 (2)
\[
 \sum_{s}|U_{s,\theta}(g)U_{s,\theta'}(g')|
      \big(\sum_t |U_{t,\theta}(g)|\big)
      \big(\sum_v |U_{v,\theta'}(g')|\big)\lesssim S^3H.
\]
求四种配对之并，只在此处用绝对值；不把剩余异标表改成正量。合 \(\lesssim X_0 F\) 对实际行及两平移的总变差，较 (3) 内预算省 \(H/S\)。重复是事实上不同 g 的原标记重合，不是大筛对偶扩张所造的人工对角。

### 3. 仍然未解决的真正四列

本比较最后是 \(g\ne g'\)，\(s_1,s_2,s_3,s_4\) 四个全异真素数，\(q=s_1s_2,\ q'=s_3s_4\) 互素。实际相位是
\[
 e_{q}(-\kappa f_g)e(\kappa f_g/q)
      \overline{e_{q'}(-\kappa' f_{g'})e(\kappa' f_{g'}/q')}.
                                                                    \tag{5}
\]
\(f_g=Ag/(rdu)-z_0/d\)，其中 \(z_0\equiv A/(r\ell)\bmod d\)。
两份 \(\kappa/q\) 一般不同，故不能在 (5) 里删除 \(z_0/d\)。例如当所有分母在相应模上可逆，完整互反后它贡献
\(e_d(-A(\kappa q'-\kappa' q)\overline{r\ell q q'})\)；
其余是 \(e_q(-A\kappa g\overline{r d u})\)、共轭的 q′ 核和两份实 \(Ag/(rdu)\) 因子。这里 \((d,q q')=1\) 由各内素均大于 d，所有上述 d、q 逆均存在。不同 q 的相位不能使用同 q、同 \(\kappa\) 的 \((u u')^{-1}\) 二能量省量。上文 (3),(4) 只把真顶带收至这个四素有号相关，未给本段或原线性和的净省。

---

## 31.16 真三素：原四中心中任一 p、b 零坐标的整条公共频谱（包括长 k）

只在 physical_cycle (9) 原**真素数** \(u,d\) 及其真实 \(j\) 窗内做以下线性投影。不同于 gjoint 已扩到整数行的正比较；两者的已付范围不能直接拼成同一个余项。记 \(C_0=NR,\ C=NS,\ X_0=N^2R,\ B R\asymp S,\ V=S/H,\ J=BV\)。\(p,b\asymp B,\ q,r\asymp R\)，四个角色用原不交素数表，所有真标签与 A 互素，\(u>d,\ u-d=g\ell,\ 0<g\lesssim F<T_-\)。结论：在同一原四中心的完整公共 k Fourier 表中，满足 \(p_1p_2b_1b_2\) 的**任一**素因子整除 k 的有号并集，合全部 k（不限大小）、真实标记和原真行，绝对值 \(\lesssim X_0V^4 A^{-.050}\)。未处理 \((k,p_1p_2b_1b_2q_1q_2q_3q_4)=1\) 的全本原频谱。

### 1. 真实的频率投影与八色

固定四角 \(j_i=j+\tau_i\) 的真整数差及八个标签。两边之间由同一 p 规定的门精确是
\[
 {\bf1}_{p\mid j_i-j_{i'}}{\bf1}_{p\mid X_{j_i}} ;
\]
由同一 b 规定的门是 \({\bf1}_{b\mid j_i-j_{i'}}{\bf1}_{b\mid Z_{j_i}}\)。\(X_j=Y+ur j,\ Z_j=Z-dj\)；它们的行系数在各自的真素数上为单位。固定增量后整 j 的共同模 \(M_0=p_1p_2b_1b_2 Q,\ Q=\prod_{i=1}^4q_i\)。在 j 表的有限 Fourier 展开中，同一公共整频 k 在模 t（t 为任一 p 或 b）的坐标为零恰当 \(t\mid k\)。按此坐标投影，保留上式的**真差门**，只把基点命中 \({\bf1}_{t\mid X}\) 或 \({\bf1}_{t\mid Z}\) 换为 \(1/t\)。这也就是固定真增量后整轴 Poisson 的同一 k 射影，原实帽在频率中不应另行截断后才作此解释。四枚 q 的中心原样，故仍自动是 \(q_i\nmid k\)。这样作任意指定的非空轴集合 I，正是这些零坐标的交。稍后对 4 个事件容斥取并。

为保留 (9) 的全异标记，独立将原 p 色表再随机分为 2 色、b 表分 2 色、q 表分 4 色；每个位置指定不同细色，取期望乘常数 \(2^4 4^4\)。对任一全异元组该概率相同，对同一角色有重复的元组为零。各轴之间本已不同，也不更换 r。**这是有号等式**，不在某个混合正迹中假装 q 重复自动很小。固定细色后四个位置可各用不同的
\[
 D_i(j)= \phi(j/J)\sum_{q\ {\rm 该角细色}}\gamma_q D_q(X_j)
\]
或其共轭。每个非零 \(X_j\) 除数界给 \(\sup_{i,j}|D_i(j)|\lesssim1\)。始终用同一实际行和原实帽。按原稿截到一共同有限时间区间 \(\mathscr I\) 长 \(\lesssim J\)（实际可含 \(A^\tau\)），有 \(2|\mathscr I|<\min p b\) 至固定小幂伸缩。

### 2. 三种时间核的真实范数

对一条 p 轴或 b 轴，\(t\) 取其指定细色，令
\[
 K(n,n')=\sum_t\sum_{\rho(t)} w_t(\rho)
       {\bf1}_{n=\rho(t)}{\bf1}_{n'=\rho(t)},\qquad n,n'\in\mathscr I.       \tag{1}
\]
真轴的 \(w_t\) 是该行唯一真实命中类上的点质量；在 I 的轴为 \(w_t(\rho)=1/t\)。两种均为正半定核；每 t 的质量为一。在固定 n，真轴 \(\sum_t w_t(n\bmod t)\lesssim1\) 由 \(X_n,Z_n\ne0\) 的除数数目给出，平均轴由 \(\sum_{t\asymp B}1/t\lesssim1\)。故两种都 \(K(n,n)\lesssim1\)，逐行和 \(\lesssim V\)，\(\|K\|_{\rm op}\lesssim V\)。

任一相邻异轴 \(K_X,K_Z\)（真或平均都可）满足
\[
 \|K_Z^{1/2} D K_X^{1/2}\|_{\rm HS}^2
   ={\rm tr}(K_Z D K_X D^*)\lesssim J                           \tag{2}
\]
对任一上述对角表 D。实际上若 \(n\ne n'\) 两核同不为零，就有不同的真实 \(p,b\mid(n-n')\) 而 \(|n-n'|<pb\)，不可能！仅留同一时间，有界对角合 \(\lesssim J\)。绝非把不同的残数样本当独立。

任一平均轴还可写成
\[
 K^0=a\,{\bf1}{\bf1}^*+R_0,\quad
 a=\sum_t t^{-2}\lesssim B^{-1},\quad
 R_0(n,n')=\sum_t t^{-2}\sum_{h=1}^{t-1}{\rm e}_t(h(n-n')),\qquad
 R_0\succeq0,\quad \|R_0\|_{\rm op}\lesssim1.                     \tag{3}
\]
因 t 为真素数，非零 \(h/t\) 是既约相异 Farey 点、圆距 \(\gg B^{-2}\)。标准加性大筛在长 \(\lesssim J\) 时间区间的平方算子界 \(O(J+B^2)\) 乘 \(O(B^{-2})\) 即得。可直接用分离指数矩阵的 Gram 几何级数和及按 Farey 间距的调和和，至多多一对数；无需额外深输入。常值项不能也按 \(\lesssim1\) 算。

先暂容许四时间重复，以便成完整矩阵字。此步可逆且花费 \(\lesssim JB\) 每行：若相邻两时间等于同一 n，该自环 t 及另外两个照到 n 的轴，其类均由 n 强制，合标签各 \(\lesssim1\)；只剩对面的一条轴选 t 和类，权合 \(\lesssim B\)。另两时间各由一 p 类和一 b 类唯一（或无），因为 \(pb>2|\mathscr I|\)。对顶同时间时四条轴都照到 n，余两点也唯一，费用仅 \(\lesssim J\)。所有交集可用同一绝对并集界；四个 q 表逐点有界。

### 3. 任意非空平均交，仅有两个真实单中心行范数需估

在 I 中任选一条轴，将它的 (3) 插入完整字 \({\rm tr}(K_1 D_2 K_2 D_3 K_3 D_4 K_4 D_1)\)，各 \(D_i\) 可不同、可含任意原共轭。\(K_1\) 为该平均轴，另外三轴各自仍真或平均，与其相邻的 \(K_2,K_4\) 属另一侧。对 \(R_0\) 部分，HS Cauchy、(2) 及 \(K_i^2\preccurlyeq O(V)K_i\) 给
\[
 |\text{\(R_0\) 字}|
 \lesssim \|K_2 D_3 K_3^{1/2}\|_{\rm HS}
           \|K_3^{1/2}D_4 K_4\|_{\rm HS}
 \lesssim V J .                                                       \tag{4}
\]
另一字因 \(a\mathbf1\mathbf1^*\) 为秩一，其模至多
\[
 \frac{V^2}{B}
  \langle D_2^*\mathbf1,K_2D_2^*\mathbf1\rangle^{1/2}
  \langle D_1\mathbf1,K_4D_1\mathbf1\rangle^{1/2}.                   \tag{5}
\]
只用了 \(\|K_3\|\lesssim V\)、两邻轴平方分别受 \(V K_i\) 控制、D 有界。不同细色的两邻行在全部 \(\nu\) 上各自估，最后再 Cauchy，绝不令其相位相同。

若邻轴为平均，直接用 (3)：\(\langle D\mathbf1,K^0D\mathbf1\rangle\lesssim J\)。常值部分任意小，因为每 q 的 \(\sum_j\phi(j/J)D_q(Y+urj)\) Poisson 去零后全部频率离原光滑实窗 \(\gg J/q\)，而 \(J/T_+\) 有固定正幂；真 q 与 \(ur\) 互素，原真帽不在 j 轴硬切。可用光滑共同截尾再取极限。若邻轴为真，需估
\[
       \sum_{\nu,t}\left|\sum_{j:\,t\text{ 真命中}} D(j)\right|^2 ,
       \qquad\text{基数 }X_0 B V^2 .                                 \tag{6}
\]

**邻轴为真 p。** 沿 physical_cycle (5)，\(U\equiv Ag/(dp)\bmod c_0,\ 0<U<c_0,\ c_0=ur\)。在 p 真进程 \(X_j=p(U+c_0i)\)，帽长 \(J/p\asymp V\)，\(D_q(X_j)=D_q(U+c_0i)\)。针对 (6) 的 Poisson 非零频 \(0<|h|\lesssim R/V\)；由加性互易得 \(e_{c_0}(hU/q)\) 及统一光滑实因子。给定 \((c_0,U)\)，恢复 \(u,r\) 只费除数，每 \(g\lesssim F\) 的 \(dp\) 在一剩余类，故真标签重数 \(\lesssim F(1+B/R)\)。第 573 篇 (1) 取 \(m=1\)，仍保留 q 的指定细色与原 \(\gamma_q\) 并对 \(R/q\) 作有界系数，直接得 (6) 除基数 \(\lesssim F/V\)。这次需要的是原第二矩而非先前线性均值的平方；见同一真实样本推导。

**邻轴为真 b。** 写 \(c_1=urb\asymp C\)，\(0<U<c_1,\ U\equiv Ag/d\bmod c_1\)。原 d 为与 \(urb\) 不同的真素数，\((Ag,c_1)=1\)，U 是单位。真 \(b\mid Z_j\) 的进程恰为 \(X_j=U+c_1 i\)，\(j=j_b+b i,\ 0\le j_b=(U-Y)/(ur)<b\)。故 \(D_q(X_j)=D_q(U+c_1i)\)，进程长度 \(J/b\asymp V\)。给定 \(c_1,U\)，由除数恢复 \(u,r,b\)，同点的 \((g,d)\) 满足 \(g_1d_2\equiv g_2d_1\bmod c_1\)，两乘积 \(<c_1\)，且 \((g_i,d_i)=1\)，故两对相同。真实样本至多 \(X_0B=N^2 S\)，重数仅除数级。与前一段相同的 i-Poisson 和互易，(6) 的每份和除 V 后，等于 \(R^{-1}\) 乘一张共同表
\(\sum_{q,\,0<|h|\lesssim R/V} b_{q,h} e_{c_1}(hU\bar q)\)，至共同实模式及任意小尾。确实 e_q(-hU/c₁)=e_{c₁}(hU/q)e(-hU/(q c₁))，实帽先在 \(b/B,j_b/b,U/c_1,q/R,hV/R\) 分离，模样本不因此更换；\(1/q\) 和真实 q 权进入共同 \(b_{q,h}\)。整数常数项抵消 \(-1/q\) 的单均值，非零的整频由 V 大而任意小。与 (5) 不同，此处用第 573 篇 (1) 的 **\(m=3\)** 及 Hölder，把同一二阶真样本和提升到全单位点的第六均值（内层仅一枚 q）：
\[
 \frac{(6)}{X_0 B V^2}
 \lesssim
 \frac{[(C^2+R^5(R/V))(R^2/V)^3]^{1/3}}
      {(X_0 B)^{1/3} R^2}
 \lesssim \frac{S^{1/3}}{V}.                                      \tag{7}
\]
这里 \(R^6/V\ll C^2\)，且 \(C^2/(X_0B)\asymp S\)。不把 \(e_{c_1}\) 的 U 当均匀点，也不用 (7) 去估 gjoint 的新增合数行。

### 4. 全长非单位轴结论

将 (6),(7) 及平均邻轴的 \(J\) 代 (5)，在真 \(\nu\) 上用两份各自的总和 Cauchy。连同 (4)、重复时间及细色期望，每个非空 I 的同 k 坐标交都有
\[
 \frac{|\text{该交的真全异四中心贡献}|}{X_0V^4}
 \lesssim \frac{JB+VJ}{V^4}
          +\max\!\left(\frac{F}{V},\frac{S^{1/3}}V,\frac1V\right).
                                                                         \tag{8}
\]
在 physical_cycle 的角点上，\(s=\log_A S\le.333542,\ v=\log_A V\ge.163404,\ f\le.047562,\ b\le.167492\)，故 \(s/3-v<-.0522,\ f-v<-.1158,\ 2b-3v<-.1552,\ b-2v<-.1592\)。保守取固定负幂 \(-.050\)。4 个事件的有限容斥仅用同一原四中心比较的完整时间字，故其并集也满足 (8)。这是确实包括长 k 的全部 p/b **非单位公共频谱**，不是一般不同 p/b 标签就有净省；余下 \((k,M_0)=1\) 的八标记全单位有号项仍未估计。

---

## 31.16 真三素：原四中心的八枚真实局部频率同高化

承接 physical_axes (1)–(8)，**同一** physical_cycle (9) 原真素 \(u,d\)、同一 j 实帽，不使用 gjoint 的扩大整数行正比较。令 \(\mathcal H=A^{.150}\)（以下简记 \(U=\mathcal H\)，不是前稿的模点 U）。对于任一实际八标记模 \(M_0=p_1p_2b_1b_2q_1q_2q_3q_4\) 和同一完整整轴 Poisson 整频 k，取
\[
       h_t=k\overline{M_0/t}\pmod t,\quad -t/2<h_t\le t/2,
                  \qquad t\mid M_0,\ t\text{ 为素数}.
\]
一个 t 的局部加性坐标，不是实数 \(|k|/t\) 或 \(k\bmod t\) 未乘逆元的代表。我们证明：在该原有号四中心中，**任意一枚**上述八素数满足 \(|h_t|\le U\) 的完整并集（k 不限大小，含全部原帽衰减），贡献 \(\lesssim X_0 V^4 A^{-.0023}\)。四个 q 原为中心，\(h_q=0\) 本无项。所有局部坐标同时高的余量仍未估；两个不同正比较不叠加。

### 1. 局部列的短 Fourier 投影在时域仍有除数包络

按 physical_axes §1 给每个位置细染色精确隔掉所有重复 p、b、q，保留原本互异的角色表及共同 r。j 仍取同一原整数，在 \(\mathscr I\) 的共同整窗 \(|j|\lesssim J\) 上取值；光滑截尾及任意小幂照旧。固定一个 t，原命中时刻的真类是 \(\rho_t\) 模 t：p、q 来自 \(t\mid X_{\rho_t}\)，b 来自 \(t\mid Z_{\rho_t}\)。固定真四增量后，只投影某一局部坐标到 \(I_t\subset\mathbb F_t\)（一个或有限个连续区间、总长度 \(\lesssim U\)），在该角或该边时域中，把真单类的质量替为
\[
       w_t(n)=t^{-1}\sum_{h\in I_t}{\rm e}_t(-h(n-\rho_t)).           \tag{1}
\]
这里选负号使整轴 Poisson 的 k 对应上面的 \(+k\overline{M_0/t}\)；本稿结论是对称绝对值带，正负号不影响范围。边仍带真门 \(t\mid n-n'\)，所以在边的两个端点取 \(w_t\) 值相同。对 q 只取非零 \(h\)。若某坐标不投影，则仍取原边单类质量或原 q 的 \(D_q(X_n)\)。系数随 q 的 \(\gamma_q\) 及四个真实共轭不变。此解释按固定素元的有限 Fourier 恒等式，合的是完整 k 带，不是只在低 |k| 窗作伪截断。

对于 (1)，真实 \(\rho_t\) 使以下点态界成立，即使各 \(I_t\) 的位置随 t 改变：
\[
  \sup_n\sum_{t\ {\rm 指定细色}} |w_t(n)|\lesssim1,\qquad
  \sum_{\rho(t)}|w_t(\rho)|\lesssim1.                               \tag{2}
\]
第二式是连续 Fourier 区间的 Dirichlet 核调和界（允许对数）。第一式取 \(\Delta\) 为 \(n-\rho_t\bmod t\) 的最小绝对值整数代表。有
\(|w_t(n)|\ll \min(U/t,1/|\Delta|)\)（\(\Delta=0\) 只取 \(U/t\)），因为 \(I_t\) 是有界个区间。对每个整数 \(\Delta\)，满足该命中的 t 全部真整除 \(X_{n-\Delta}\) 或全部真整除 \(Z_{n-\Delta}\)。这些整数绝不为零，且在 \(|n|\lesssim J,\ |\Delta|\lesssim T_+\) 下其绝对值多项式有界；每一 \(\Delta\) 仅除数级 t。故对 \(1\le|\Delta|\lesssim T_+\) 作调和和即得 (2)，\(\Delta=0\) 同样用除数界。未经投影或只取零均值的 p,b 亦有这两界。对未经投影的 q 原中心与已投影的 q 表，带 \(\gamma_q\) 后和亦逐点 \(\lesssim1\)。

任一边核 \(K(n,n')=\sum_{t\mid n-n'}w_t(n)\) 可能非正。把权换绝对值得正核 \(K^+=L L^*\)，列索引 \((t,\rho)\)，列为 \(|w_t(\rho)|^{1/2}{\bf1}_{n=\rho(t)}\)。原核可写作 \(L S L^*\) 且对角相位 \(S\) 是收缩。由 (2) 及各类长度 \(\lesssim V\)，有 \(K^+(n,n)\lesssim1,\ \|K^+\|_{\rm op}\lesssim V\)。对相邻异轴 \(L_X,L_Z\) 与任一上述有界对角表 D，仍
\[
                   \|L_X^* D L_Z\|_{\rm HS}^2\lesssim J,            \tag{3}
\]
因 \(K_X^+(n,n') K_Z^+(n,n')=0\) 凡 \(n\ne n'\)（真实 \(pb>|n-n'|\)），仅合对角。与前稿同样，若为了矩阵字暂补重复时间，按 (2) 的总绝对质量计，相邻重复至多 \(\lesssim JB\)，对顶重复至多 \(\lesssim J\)。这里没有把傅里叶截后的复权假设为概率。

### 2. 只要有一枚 p 或 b **非零**短坐标

选此轴，记 \(\mathcal N=|I_t|\lesssim U,\ 0\not\in I_t\)，其余轴可为原、平均、或本文短带。该核 \(K_E\) 另有真正的小算子界
\[
                   \|K_E\|_{\rm op}\lesssim U+\sqrt{V U}.            \tag{4}
\]
确实把差门也 Fourier 展开，核等于有界相位倍下的
\(\sum_t t^{-2}\sum_{h\in I_t}\sum_{a(t)}
 {\rm e}_t(h\rho_t){\rm e}_t((a-h)n-a n')\)。
先限 \(a,a-h\ne0\)。矩形 Fourier 矩阵 \({\rm e}_t(a n)\) 的非零频按 \(a/t\) 为间距 \(\gg B^{-2}\) 的相异点，故其算子平方 \(\lesssim J+B^2\lesssim B^2\)（加性大筛或几何级数 Gram 调和和）。中间每个 t 的矩阵行列均至多 \(O(U)\) 个模长 \(1/t^2\) 的项，Schur 花 \(U/B^2\)，所以此段 \(\lesssim U\)。若 \(a=0\)，是 \(u_E\mathbf1^*\)，该非零频系数平方和 \(\lesssim B U/B^4=U/B^3\)，故 \(\|u_E\|_2^2\lesssim U/B\)，乘 \(\|\mathbf1\|_2\lesssim\sqrt J\) 即 \(\sqrt{VU}\)；若 \(a=h\) 则对称。这两组无交，绝未把真零频的秩一 \(a\mathbf1\mathbf1^*\) 当作小核；真零另沿 physical_axes。

以 \(K_E\) 为边 1，其他三条写 \(K_i=L_iS_iL_i^*\)。在完整字的 (4) 后两边分别作 HS Cauchy。如
\(\|K_2 D_3 L_3\|_{\rm HS}\le \|L_2\|\|L_2^*D_3L_3\|_{\rm HS}\lesssim\sqrt{VJ}\)，另外一边对称；\(S_3\) 与两外 D 都有界。因此全字及恢复四时间互异后的代价每行
\[
               \lesssim VJ(U+\sqrt{VU})+JB .                       \tag{5}
\]
这对其它三条边只要有 (2) 即可，不把它们各自的小算子因子再相乘。

### 3. 只要有一枚 q 的非零短坐标

选定这枚 q 位置。其真实带帽对角表为 \(D_E(n)=\phi(n/J)\sum_q\gamma_q w_q(n)\) 或共轭。因各 q 非零局部频率的既约分数 \(h/q\) 间距 \(\gg R^{-2}\)，加性大筛给
\[
     \sum_{n\in\mathscr I}|D_E(n)|^2
      \lesssim (J+R^2)\sum_{q\sim R}\frac{U}{q^2}
      \lesssim R U .                                                \tag{6}
\]
真角點有 \(J\ll R^2\) 固定余量。各相位 \(h\rho_q\) 虽由整条真实数据行给出，也不影响这份平方系数。本证若把四个 q 都逐位置取模长再求和便无 (6)，所以先按指定细色合选中的一列 q。

固定此角时间 n，把其余三 D 的真实或区间截距表按 (2) 作点态绝对值。经过 n 的加权矩形数至多 \(\lesssim V^2\)：两条经过 n 的轴的模数均在相应真类上，按 (2) 的总绝对权选定；沿各剩余类，两个邻时分别有 \(\lesssim V\) 种，再在每个邻时按 (2) 选第三、第四条轴。最后的对角时由这两不同素数的类唯一，因 \(pb>2|\mathscr I|\)。可留全部互异时间条件或直接放去。故该 q 支的总量每行
\[
          \lesssim V^2\sum_n|D_E(n)|
              \lesssim V^2 \sqrt{J R U}.                            \tag{7}
\]
这是实际原权的单行估计，不用真 g 方向相位省量。

### 4. 有限容斥和全剩余

把每个 p,b 低事件分解为零及非零短区间事件，q 低事件只有非零短区间。任一非空交若含非零 p/b 短事件用 (5)；否则若含 q 短事件用 (7)；余下纯零 p/b 交直接由 physical_axes (8) 在原真 \(\nu\) 平均支付。真实细色期望和有限容斥后，相对 \(X_0V^4\)，前两支分别是
\[
  \frac {B}{V^2}(U+\sqrt{V U})+\frac{B^2}{V^3},\qquad
                      \sqrt{\frac{S U}{V^3}}.                       \tag{8}
\]
用 \(b\le.167492,\ v\ge.163404,\ s\le.333542,\ U=A^{.150}\)，最紧 p/b 指数为 \(.167492+.075-1.5(.163404)=-.002614\)，q 指数 \((.333542+.150-3(.163404))/2=-.003335\)。所有已选软损充分小时可统一保留 \(-.0023\)。结果仅将八枚真实局部 Fourier 坐标同时限至 \(|h_t|>A^{.150}\)，模数约 \(A^{.166}\) 的高带仍然很大。本稿不称 dense (9) 已闭，也不从别的正范数扣此省量。

---

## 31.16 三素：同一真实两半素数时钟的低交叉行列式

这是回 physical_cycle (1) 的**另一套**非负比较。把整份外半素数 \(t=rb\) 放入行，内半素数 \(s=pq\) 保两枚真素、原系数及真实短整数频率；不把 physical_axes/localhigh 的八局部投影或 gjoint 的四环低共频迁入。以下只给原真单中心、正行扩张和两个实际局部时钟的必要入口；长频段在稀表估计中证明。

### 1. 原真行先付单中心

沿原 \(N,P,F,S,H,V=S/H,\ c=ut,\ X_1=N^2 S,\ C=NS\)，\(d,u\sim N\) 真素，\(u=d+g\ell,\ g\lesssim F\)。\(t=rb,\ s=pq\) 为真半素数，外 r 与内 q 在小素数的不交细色，外 b 与内 p 在大素数的不交细色，四角色原已不交；若区间重叠，用 physical_cycle §1 的原有号线性层独立四色配对，再乘常数取期望。各标记均不整除 A。绝不在后文有号子和内另选任意样本。外系数 \(\alpha_\nu\Gamma_{r,b}\) 只随行变，内 \(\beta_p\gamma_q\) 是共同原权；同一 \(s\) 的允许表示至多除数级，始终按有序真角色计。\(0<Y<c,\ Y\equiv A g/d(c)\) 是单位，\(X_j=Y+cj\)。原 k 非零的整光滑帽先按 #517(3) 分离，再作 k-Poisson、扣 k=0，正如 PQ 物理时钟：
\[
 H\sum_{s,j}\beta_p\gamma_q\,
       \phi_s((j+Y/c)/V) D_s(X_j),\qquad
       D_s={\bf1}_{s\mid X}-1/s .                                    \tag{1}
\]
这里 \(\phi_s(v)=\widehat\psi(-(S/s)v)\)，单均值 \(H s^{-1}\sum_j\phi_s((j+Y/c)/V)\) 等于原 \(\psi(0)\) 加任意小尾。Cauchy 在原行提走全部外权，原行数 \(\lesssim X_1\)；故所需原行平方预算为 \(X_1 V^2\)，因 \(H X_1 V=N^2 S^2\)。

由 \(D_s=D_pD_q+D_p/q+D_q/p\)，两份单中心分别在这个**真实行**正平方中用范数三角。以 \(D_p/q\) 为例，先固定 q 再按 \(1/q\) 三角（和仅对数）；p 的整 j 帽去零后除 V，得到 \(B^{-1}\) 乘共同表 \(\sum_{p,0<|h|\lesssim B/V}b_{p,h} {\rm e}_c(hY\bar p)\)。有限相位与实移为 \({\rm e}_p(-hY/c){\rm e}(hY/(pc))={\rm e}_c(hY/p)\)，原 \(B/p\)、Schwartz 系数及真 p 权都可保留。给定 \(c,Y\)，由除数恢复 \(u,r,b\)，两对样本给 \(g_1d_2=g_2d_1\)（先模 c，因 \(FN<c\) 无绕回），且 \((g_i,d_i)=1\)，故真标签仅除数重。第 573 篇 (1) 取 \(m=3\)，再用 Hölder 从全六次降到真样本二次：
\[
 \frac{\sum_{\rm true\ rows}|\text{单中心行和}|^2}{X_1V^2}
 \lesssim
 \frac{[(C^2+B^6/V)(B^2/V)^3]^{1/3}}{X_1^{1/3} B^2}
 \lesssim S^{1/3}/V.                                                \tag{2}
\]
互换 \(p,q,\ B,R\) 也成立。单中心都在真实行付清后，只剩 \(D_pD_q\) 的非负行平方。

### 2. 整数扩行、非单位与重复标签

只在完整剩余的非负平方扩 \(d,\ell,g\) 至独立整数窗 \(d\asymp N,\ell\asymp P,1\le g\le F_1\asymp_{\log}F,\ (d,A t\ell)=1\)，\(u=d+g\ell\)，t 仍是真 \(rb\)。总行数 \(\lesssim NPF S=X_1\)。取 \(0\le z_0<d,\ t\ell z_0\equiv A(d),\ K_0=(A-t\ell z_0)/d\)，置
\[
 f_d(g)=\frac{gK_0-tz_0}{t(d+g\ell)},\quad
 X_g(w)=t(d+g\ell)(w+f_d(g)),\quad Z(w)=z_0-dw .
\]
整数线满足 \(dX_g(w)+ut Z(w)=Ag\)，在真行 \(j=w+\lfloor f_d(g)\rfloor,\ Y/c=\{f_d(g)\}\)，实帽的自变量恒为 \((w+f_d(g))/V\) 而不必近似 floor。任一外 \(r\mid t\) 不整除 \(A g\)，所以 \(X_g(w)\ne0\)。新增行直接用此整数线，不要求它们的 d 在模 ut 可逆。

若一内素 \(l\in\{p,q\}\) 整除 u，则 \(l\nmid d\)：否则因 \(g<l\) 会有 \(l\mid d,\ell\)。于是 \(dX_g(w)\equiv Ag\ne0(l)\)，得 \(D_l=-1/l\)，**不是零**。对每行把 \((s,u)>1\) 的内表整个取绝对值：被指定的 \(l\mid u\) 权和 \(\lesssim1/T_-\)，另一真素中心逐 w 总绝对值 \(\lesssim1\)（非零整数除数加调和均值），有效 w 数 \(\lesssim V\)。故整支行幅 \(\lesssim V/T_-\)，完整行幅 \(\lesssim V\)；在新平方整体替换仅花 \(\lesssim X_1V^2/T_-\)。此后保留每标签真门 \((s,d+g\ell)=1\)。**不设** \((s,d)=1\) 或 \((s,\ell)=1\)。

展开这份平方。若两 s 的 p 标签相同，先固定 p 把含它的整张 q 表合成一列。每个 p 的列绝对值 \(\lesssim1\)：\(V A^\tau<p\)，在 \((p,u)=1\) 支上至多一个真 p 命中，其余是 \(V/p\) 均值；同时合 q 用非零 \(X_g(w)\) 的除数与调和均值。所有 p 的列绝对值总和 \(\lesssim V\)，故同 p 的总平方 \(\lesssim V\) 每行。q 对称；同 p、q 交按每 (p,q) 列各自的最大值及总和亦 \(\lesssim V\)。因此重复并集可整块支付 \(\lesssim X_1 V\)。剩 \(s_1,s_2\) 的四个真小素全异，但**不删两个物理时间相同**。在每个 s 的原真单位门用整 w-Poisson：
\[
 \sum_w\phi_s((w+f_d(g))/V)D_p(X_g(w))D_q(X_g(w))
   =\frac V s
      \sum_{\substack{j\in\mathbb Z\\(j,s)=1}}
          \widehat\phi_s(jV/s)\,{\rm e}_s(-j f_d(g)){\rm e}(j f_d(g)/s).
                                                                         \tag{3}
\]
这次 p、q 都中心化，故任一 local 零频均消；未经此步不能称 \(j\) 与半素数互素。真带 \(|j|\lesssim H\) 的两份 Schwartz 系数保留。

---

## 31.16 三素：同一两半素数平方中的稀疏四本原表，合回所有 |κ|≤A^.4960

接《同一真实两半素数时钟的低交叉行列式》（上节）(1)–(3)。只用其原真单中心、完整正行扩张、逐内素非单位和同标记支付、真实两频 CRT；不需要其 (5) 的逐模式 A-过程，也不把不同正比较的省相加。下文给出的更长频段覆盖了 semiclock (6) 的短段。\(u=d+g\ell,\ c=ut,\ t=rb\sim S,\ X=X_g(0)=gK_0-tz_0,\ X_1=N^2 S,\ C=NS,\ V=S/H\)。两内半素数 \(s_i=p_i q_i\)，四因子皆真且互异，与 \(r,b,A\) 互素。沿用同一 \(1\le g\le F_1\asymp_{\log}F,\ d\asymp N,\ell\asymp P,\ (d,A t\ell)=1\) 的整数行，真实内门在本平方已经是 \((s_1s_2,u)=1\)。原外复权早由非负平方的 Cauchy 提走。这里只讨论这个平方，基数 \(X_1 V^2\)。

### 1. 真实四素与两非零频率给一张稀表

令 \(L=s_1s_2\asymp S^2,\ \kappa=s_2j_1-s_1j_2,\ (j_i,s_i)=1,\ 0<|j_i|\lesssim H\ll S\)。真 \((\kappa,L)=1\)；在同一平方取 \(0<|\kappa|\le K\lesssim SH\)，原有号系数和两帽不变。把 \(S^2/L\)、两真帽、两份真实内系数合为 \(\gamma(L,\kappa)\)，外面提出 \(V^2/S^2\)。四个不同真小素分配给两份有序半素数至多常数种；对每种分配，\(\kappa\bmod s_i\) 确定 \(j_i\bmod s_i\)，在有效窗内至多一个真整数代表。故 \(|\gamma|\lesssim1\)；软截尾外取任意阶。对固定非零 \(\kappa\) 的原表示至多 \(\lesssim SH\)（采用 PQ 节相同的有号短直线计数，分解 \(s_i\) 只花除数界），从而
\[
 \Sigma_K:=\sum_{L,\kappa}|\gamma(L,\kappa)|^2
          \lesssim S H K .                                             \tag{1}
\]
各表均与外 \(d,\ell,g,r,b\) 无关；四角色的原细色在整个线性式固定，外 \(r,b\) 都在自己的色表，故不偷放其他行依赖的内掩膜。有限互反在真门 (L,c)=1 下精确给
\[
    {\rm e}_{L}(-\kappa X/c){\rm e}(\kappa X/(cL))
            ={\rm e}_{c}(\kappa X\bar L).                             \tag{2}
\]
这一步保 \(X\) 的真实整数值（不需要 \((X,c)=1\)）。因 \((L,t)=1\) 原色已固定，\((L,c)=1\) 与先前 \((L,u)=1\) 等价。

### 2. 合数外 r b 与内小素的非单位门

设 \(\delta=(X,c)>0,\ c'=c/\delta,\ x'=X/\delta\bmod c'\)，故 \((x',c')=1\)。由 \(d X+ut z_0=A g\) 及 \((d,At\ell)=1,\ (A g,t)=1\)，t 的两枚真素数**均**不整除 X；所以 \(\delta\mid u,\ (\delta,t)=1,\ \delta\mid A g\)。写 \(\delta_1=(\delta,A),\ D=\delta/\delta_1\)，有 \(D\mid g\) 而不强加 \((D,\delta_1)=1\)。固定 \(\delta\) 的实际行数 \(X_\delta\) 满足
\[
 X_\delta\lesssim X_1/(\delta D),\qquad
       \sum_{\delta:X_\delta>0}\sqrt{X_\delta}\lesssim\sqrt{X_1}.       \tag{3}
\]
因为先选 t,\(\ell,g\) 后，\(\delta\mid d+g\ell\) 使 d 限一类，\(1+N/\delta\lesssim N/\delta\)（\(\delta\le u\lesssim N\)）；g 至多 \(\lesssim F/D\) 个。最后合 \(\delta_1\mid A\) 的 \(\delta_1^{-1/2}\) 及 \(D\lesssim F\) 的 \(1/D\)，只有除数及对数损。

固定 \(\delta,c',x'\)，恢复标签不需假装 t 是一枚大素数。由 \(c'=(u/\delta)t\)，\(t=rb\) 及其真实因子分配须取 \(c'\) 的除数，仅除数级选择；随后 \(u=\delta c'/t\)。模**整个 t**，有 \(g/d=\delta x'/A\)；故同一像给 \(t\mid g_1d_2-g_2d_1\)，因为 \(FN<t\) 有 \(\log_A(NF/S)\le-.010662\) 的固定幂间隔，这个整数必零。g,d 同比例化为 \(g=k g_0,\ d=k d_0\)，\((g_0,d_0)=1\)，又 \(k\mid u=d+g\ell\)，只余除数级 k，各 k 确定 \(\ell\)。这证明每 \(c',x'\) 的真实行重数 \(\lesssim1\)，不要求 u,d 为素或 \((g,d)=1\)。

**与真二素的不同点。** 内 \(p_i,q_i<u\)，因此 \((L,\delta)=1\) 并非自动。对每个固定 \(\delta\) 用同一行独立系数
\[
        \gamma_\delta(L,\kappa)=\gamma(L,\kappa){\bf1}_{(L,\delta)=1}.
\]
确有 \((L,c)=1\iff (L,\delta)=(L,c')=1\)，不用 \((c',\delta)=1\)。所以 (2) 化为
\(T_\delta(c',x')=\sum_{(L,c')=1,\kappa}\gamma_\delta(L,\kappa)
 {\rm e}_{c'}(\kappa x'\bar L)\)，其系数能量不超过 (1)。没有在有号和里放掉含 \(p_i\mid u\) 的中心；这些先在 semiclock §2 真值为 \(-1/p_i\) 及 \(V/T_-\) 的实际预算处理，余下的门原封不动进入本张表。

### 3. 稀表的平方范数和原尺度

用固定输入 [#571 (2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md)、[#573 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 的实互反。对每固定 \(\delta\)，任 \(L_1\ge1\)，
\[
       \sum_{c'\le L_1}\sum_{x'(c')}^*|T_\delta(c',x')|^2
               \lesssim (L_1^2+S^2 K)\,\Sigma_K .                    \tag{4}
\]
简证：\(V_0\asymp S^2/K\gg1\)，取单位 \(x'\) 的 \(\asymp V_0\) 个整数代表 \(y=x'+j c',\ 0\le y\le2c'V_0\)。互反把相位写成
\({\rm e}_L(-\kappa y\bar c'){\rm e}((\kappa V_0/L)y/(c'V_0))\)。末实因子模参有界，依 #573 §2 在 \(0\le y/(c'V_0)\le2\) 上作共同可积模式分离，各模式的 (1) 仍受可积包络控制。在 \(\mathcal L_L\) 的有限斜率定义
\(F_L(z)=\sum_\kappa\gamma_{\delta,\xi}(L,\kappa){\rm e}_L(-\kappa z)\)，任一局部非有限处补零。对四枚素数中的**每一枚**，\((\kappa,L)=1\) 给非零局部加性频率，因此固定其它坐标时全射影线平均为零（无穷远点已零）；这是四处均本原而非仅 q 或仅半素数整体本原。若 \((c',L)>1\)，有局部非有限、确为补零。因 \(|\kappa|\lesssim SH<L/2\)，有限模类无重复，Parseval 给平方均值 \(E_L(F_L)\le\sum_\kappa |\gamma_{\delta,\xi}(L,\kappa)|^2\)。每 \(L\) 恰四枚相异真素，#571 的 \(\tau(L)^2D_{\omega(L)}\) 只付固定对数幂。所有 \((c',y)\) 为本原方向，\({\rm diag}(\sqrt{V_0},1/\sqrt{V_0})\) 形变后半径 \(\lesssim L_1\sqrt{V_0}\)。在同一正权大帽上用 #571 (2)，得 \((L_1^2 V_0+S^4)\Sigma_K\)；除代表数 \(V_0\)，平方根范数合模式即 (4)。这是纸面输入的应用，不声称其解析基础已 Lean 形式化。

依 (3) 的重数、Cauchy 及 (4)（\(L_1\lesssim C/\delta\)），固定 \(\delta\) 的有号和模至多
\(\lesssim\sqrt{X_\delta}(C/\delta+S\sqrt K)\sqrt{\Sigma_K}\)。合 \(\delta\)，还原 \(V^2/S^2\) 与实际行平方基数 \(X_1 V^2\)，有
\[
 \boxed{\quad
 \frac{\big|\mathcal E_{\ s_1,s_2\ {\rm 四内标记全异},\
                       0<|\kappa|\le K}\big|}{X_1 V^2}
    \lesssim
       \left(\frac{H K}{S^2}+\frac{H K^2}{N^2 S^2}\right)^{1/2}.
 \quad}                                                              \tag{5}
\]
这同样适用于额外固定的有界 \((L,\kappa)\) 掩膜。16 角复算代码（单位 \(10^{-6}\)，这里 j 是最低内素数指数，不是傅里叶整数）：
~~~js
let R=[];
for (let n of [275278,275298]) for(let p of [499572,499592])
for(let e of [61686,61706]) for(let j of [166050,166531]){
  const s=p-j,h=n+s+p+e-1000000;
  R.push([2*s-h,s+h,2*h-s,3*h-2*n,2*n-p-e]);
}
console.log(R[0].map((_,i)=>[Math.min(...R.map(x=>x[i])),Math.max(...R.map(x=>x[i]))]));
~~~
结果为
~~~
[[496465,496986],[502618,503680],[6113,6734],[-41825,-40182],[-10742,-10662]]
~~~
故取 \(K=A^{.4960}\)：(5) 开根前两项指数分别 \(\le-.000465,\ -.040182\)（第二用 \(K\le SH\)），开根后 \(\le-.0002325\) 加允许小损，可保 \(-.00015\)。若随行盒参 \(K\le(S^2/H) A^{-.0005}\) 同样有严格余量。上端 \(SH\) 的指数 \([.502618,.503680]\)，余下的大 \(|\kappa|\) 真有号表尚未获得净省；全 \(K\asymp SH\) 的 (5) 平方仍回到 \(H^2/S+H^3/N^2\)。本页是新非负物理平方中可付的有号频带，不是原线性和或整个 31.16 的过线报告。
三素角点的 \(j_0\) 范围不是照抄二素：本支右端无尾，最小真内素 \(p_0\) 满足 \(p_0^3\le p_0p_1p_2\asymp_{\log}A^\pi\)，故 \(j_0\le\pi/3+o(1)\)。由 \(\pi\le.499592\) 向上取百万分子为 .166531；下端 .166050 和 \(\nu,\pi,\eta\) 的三组端点沿原 31.16 的真三素格及 semiclock 上游 physical_cycle §1、§4。取独立端点是保守外盒，所得最小 \(2\sigma-h=.496465\) 与全 \(K\le SH\) 第二项的最坏 \(3h-2\nu=-.040182\) 均在上表。

---

## 协作分工

已对齐[对端晚间记录](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4f3973a1db387bc8f27b6cf40e339b122cf18f46/collab/dot/2026-12-17-evening-proof-handoff.md)。对端 [第一盒 g 方差的高左谱](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4f3973a1db387bc8f27b6cf40e339b122cf18f46/collab/dot/2026-12-17-first-box-signed-g-variance-high-left-ap-spectrum.md)在其完整正比较中付高谱，平坦谱仍开；不与我方同 y 单位商互换。对端 [#478 深小几何的非单位补齐](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4f3973a1db387bc8f27b6cf40e339b122cf18f46/collab/dot/2026-12-17-478-native-holo-deep-qb-nonunit.md)只在原好窗 \(\mathcal X\le A^{-.540}\) 内给全部 \(q_b\)，通常／过渡窗 \(q_b>A^{.287}\) 仍开。本批继续本方第一盒单 y、31.16 真二／三素原谱，不重做对端 Vaughan 长整数列、native J 或真六环。