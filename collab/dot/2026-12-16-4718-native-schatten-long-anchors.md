# 47.18 原真行 Schatten-4：所有内部或跨矩形共用长因子可付

承接[原本原谱](2026-12-16-4718-native-sample-partial-conductors.md)及[原真样本的 Schatten-4 充分条件](2026-12-16-4718-native-schatten-equal-denominators.md)的**同一原物理 W**。本文另选在完整本原表上使用一个合法的**对角共帽模式**；不先去整分母 Q 等号，不叠加整数峰或逐 \((c,\chi)\) 振幅筛。允许先恢复原平方中的内共享表：其本原谱对原 W 的标量影响已付，见 §1。本文在 Schatten-4 条件矩形中证明：每一份二槽内部共用长素数及四份之间任何非空跨长等号画像都可去掉。余为八枚长因子真正互异的有符号矩形，短因子的所有共享仍允许，**未闭 47.18**。

## 1. 原合法模式、primitive 规范、目标

写 \(c=ur,\ r=v_0p_0,\ C=NS\) 和 \(X=Ag/d\)；真实样本处 A 已计入 X，不再乘 A。在 47.18 的原 \(b=Dv,e=jp\) 形状（见[真共享短 §1](2026-12-16-4718-shared-small-grh-incidence.md)）中，长 v、短 p 为真实素数；原 \(-M_{F_{\rm sieve}}(b)\) 的截断除数只在 D 列（v 的尺度大于 \(F_{\rm sieve}\le A^{\pi/3}\)），原 \(\mu(jp)=-\mu(j)\) 在左列，\(\log b=\log D+\log v\) 可先分。真实比较采用[真除数稿 §3](2026-12-16-4718-row-proper-divisors.md)对 p 写出的**未取整**实对数 Fourier 法，同时对 v 使用：每个硬跨槽乘积比较由固定多项式大小模式展开；一元 v 插进比较的系数是 \(v^{it}\) 乘慢变光滑因子和原整倍区间真素数指示。真 \((v,A)=1\) 保留；\(v\mid c\) 固定排除。真第一次实帽在 \(a/H,\log(v/V),\log(p/R)\) 共分离，固定模式只剩一个共同 \(\psi(a/H)\)、因子化的 \(\beta_v(v)\beta_p(p)\)，外系数提出；傅里叶总绝对包络对数级，任意幂尾先付。原正平方先以该包络 Cauchy，因而可逐个**对角**模式估 W；不是在任意复杂模式间混合绝对后再声称长素数 GRH。特别是本稿用的 \(\gamma_v=|\beta_v|^2\) 没有 \(v^{it}\) 的相位，只剩真整区间、慢变对数权和固定排除；用 Dirichlet GRH 的非主角色界 \(\ll \sqrt V A^\epsilon\) 合法。任意变动长素数子表不在所宣称范围。

原 \(v\mid a,\ a\ne0\) 是任意幂小尾，故写真实表
\[
 F(X)=\sum_{\substack{p\asymp R\\(p,c)=1}}\beta_p
          \sum_{(a,p)=1}\psi(a/H)e_c(a X\bar p),\qquad
 T_v(X)=\beta_v F(X/v),\qquad T=\sum_{v\ {\rm prime},(v,c)=1}T_v .
\]
这里不丢自身 p 倍频减项；\(F\) 含其精确本原频率。原完整平方 \(U=|T|^2\)。上一稿互素二内对与 U 的差是 \(P_V+P-P_1\)；其逐位置绝对包络 \(O(SH+SV)A^\epsilon\) 在任意真实单位点成立。primitive 物理投影是 u、\(v_0\)、\(p_0\) 任一坐标减本坐标单位平均的乘积，八个带号耦合各边缘真单位；故对这个差投影后的逐位置绝对仍同界。原外样本量 \(\ll N^2SA^\epsilon\)，归一相对 \(H/S+1/R\) 已付。这合法地把已另付所有真约导子的**互素二内对**，在剩余 primitive 标量上换成完整 U；不是把原共用内因子放回真约导子的 #578。

以下矩阵均在 \(x\in U_u,y\in U_r=U_{v_0}\times U_{p_0}\)。记 \(P_x=1-J_u,P_y=(1-J_{v_0})\otimes(1-J_{p_0})\)。固定 \(\psi\) 的完整原配对，真实 \(\eta\) 非单位局部在本原 Gauss 和自动为零；在各单位轴作归一化乘法 Fourier 与去本地方向主角色后，本原谱矩阵对应 \(\sqrt{\varphi(c)/c}\) 倍的 \(P_x U P_y\)，另乘两侧各自可分的单位算子。其依据是物理 \(\widehat U\) 的局部 Gauss 各有模长 \(\sqrt u,\sqrt{v_0},\sqrt{p_0}\)，无额外 χ(A)；系数矩阵 M 的原 (1) 又含 \(\sqrt{\varphi(c)}\)。因此可以统一在尺度
\[
 Y_c=c^{-1/2}P_x U P_y
\]
计迹，本原 D 的逐 c 迹是 \(\varphi(c)^2\|Y_c\|_{S_4}^4\)。按原 \({\rm rank}(\widehat E)\ll L A^\epsilon\)、Schatten Hölder 和真样本 Parseval，只需
\[
 \mathcal T=\sum_c\|Y_c\|_{S_4}^4
     \ll C (SH)^4\,L^{-1} A^{-2m-\delta},\quad m=2h-\sigma .
 \tag{1}
\]
若原两边 \(\varphi(c)^2\) 权保留，同一吸收只须逐 c 乘它，和 \(C^2\) 相差固定倍。完整原四次矩：\(J_c=\sum_{X\in U_c}|T(X)|^4,\ \sum_c J_c\ll C^2(SH)^2 A^\epsilon\)，用原 #573 \(m=2\)（有理总体积 \(S^3H\ll C^2\)）。任何幅度逐项筛会毁掉样本秩；此处全部在完整本原矩阵。

## 2. 两种比值的长权卷积：均值是 PSD 对角/小块，误差均有幂

约定 \(\rho\) 只变 u 坐标或只变整个 \(r\) 坐标（另一个固定为 1），\(H_\rho(X)=F(X)\overline{F(\rho X)}\)；记
\[
 K_\rho(X)=\sum_v T_v(X)\overline{T_v(\rho X)}
        =\sum_v\gamma_v H_\rho(X/v)=\mu_\rho+R_\rho(X),
 \quad \mu_\rho=(\sum_v\gamma_v)\,m_\rho,\quad
 m_\rho=\frac1{\varphi(c)}\sum_{X\in U_c}H_\rho(X).
\]
X 在真实 U_c，乘法卷积的非主算子以 GRH 给 \(L^2\to L^2\ll V^{1/2}A^\epsilon\)，平凡绝对 \(L^\infty\to L^\infty\ll V A^\epsilon\)，插值 \(L^4\to L^4\ll V^{3/4}A^\epsilon\)。只在合法整长素数区间使用。不要求 \(\beta_p\) 的 GRH。

**均值支撑及 PSD。** \(m_{z/x}\) 是沿相应单位坐标的 Gram（在该坐标的群作用下换元）。把平均的 X 从 U_c 直接补到全 \(\mathbb Z/c\)（仍除以 \(\varphi(c)\)），差为 PSD，方向不变。全加性正交中：
- u 比值时，r 坐标上 \(a/p=b/p'\bmod r\) 推出整数 \(a p'=b p\)，因为 \(|a p'-b p|\ll HR\ll r\)；自身 p 本原再推 \(a=b,p=p'\)。且 a 非零并 \(|a|<u\)，故 u 比值必须为 1。全均值矩阵严格对角，\(\ll RH A^\epsilon I\)。
- r 比值时，u 坐标给同一整数等号（\(HR\ll u\)）；再在 \(v_0\) 因 \(|a|<v_0\) 比值必须为 1。如 \(p_0\nmid a\)，短坐标比值也必须为 1；如 \(p_0\mid a\)，相应 Fourier 能量只 \(\ll R(H/p_0)A^\epsilon\)，作用在同一 \(v_0\) 块的全一矩阵，块边至多 \(p_0\)。所以全均值 op 仍 \(\ll RH A^\epsilon\)。这不是声称限制到真单位后的均值逐项对角。
于是两轴的真实 \((\mu_{z/x})\) 都 PSD 且 op \(\ll SH A^\epsilon\)，同一行平方和 \(\sum_\rho|\mu_\rho|^2\ll(SH)^2 A^\epsilon\)，从而
\[
 \sum_\rho|\mu_\rho|^4\ll(SH)^4 A^\epsilon.                    \tag{2}
\]
 c 全补仅用于这条 PSD 比较；GRH 卷积和所有真实采样都不在非单位延拓。无须假设辅助 \(F(0)=0\)。

**误差的固定位置包络。** 单 p 原 Poisson 为
\[
 F_p(X)=\frac{H\beta_p}{p}\sum_{n\equiv X(c)}
 \widehat\psi(-Hn/(pc))\,(p 1_{p\mid n}-1).
\]
两项在同一 Poisson 格，n=0 在单位 X 不出现。有效 \(|n|\lesssim (cR/H) A^\epsilon <c\)，最多一个代表（尾任意幂），实际短 p 因子和背景给 \(|F(X)|\ll H A^\epsilon\)。固定 y 或 x 时位置数分别 \(\ll N R/H\) 或 \(\ll S R/H\)（允小幂；两个量均大于 1 固定幂）。据此
\[
 \max_y\sum_x|F|^2\ll N R H,\quad
 \max_y\sum_x|F|^4\ll N R H^3,
\]
右固定式交换 N,S，均允 \(A^\epsilon\)。对 u 比值，有
\(\sum_{\rho,X}|H_\rho|^j=\sum_y(\sum_x|F|^j)^2\)，对 r 比值以 N,S 交换。另 \(\sum_v |T_v(X)|^2\ll SH A^\epsilon\)：每个活跃 v 只由有效 n（\(\ll (S/H)A^\epsilon\) 个，须 \(v\mid n\)）选，单 n 除数级，单 v 至多 H 幅度；尾同样处理。由 Cauchy 这也给 \(|K_\rho|\ll SH A^\epsilon\)，连同均值 op 界给 \(\|R_\rho\|_\infty\ll SH A^\epsilon\)。

## 3. 单标、双标及交置的三种预算

记物理矩阵 \(U_v=T_v\overline T\) （若在另一槽标 v 就取共轭），\(U_{v,w}=T_v\overline{T_w}\)。转回系数规范要乘 \(c^{-1/2}\) 后作两侧投影，因而四次量乘 \(c^{-2}\)。下列各种 anchor 均在同一 c 内，最后合 c，并保持真实完整单位边缘。若 \(A_i\) 是这些已投影块，\(\sum A_i A_i^*\preceq c^{-1}P_x\sum U_i U_i^*P_x\)，右 anchor 同理；Schatten-2 对 PSD 支配单调。以下有时在物理未投影矩阵写公式，只用于该正比较或两侧收缩。

**非对角活跃集与 AP 交数（一个标时的关键补充）**。记 \(K=S/H,\ J=S R/H,\ \Lambda_0=N R/H\)，各可预留 \(A^\epsilon\) 帽尾空间。先固定两个不同真左位置 \(x,z\) 与一个暂未固定的共享右位置 y。若某长 v 两边都实际有峰，写 \(n=v b\equiv X(c),\,n'=v b'\equiv X'(c)\)，其中完整右坐标相同。则 \(h_*=(b'-b)/r\) 为整数，
\[
 h_*\ll \Lambda_0,\qquad 0\ne v h_*\equiv (z-x)\bar r\bmod u .
\]
此处范围按 \(|h_*|\) 理解。由于 \(|v h_*|\ll NK\)，其乘积在一类中只 \(O(K A^\epsilon)\) 个非零候选，各给除数级 v；故**独立于 y**的候选长素数集合 \(M\ll K A^\epsilon\)。这仅用 cap，不对 \(b\) 的短权作中心性假设。每个候选 v 的 n/v 在长 \(O(cR/H)\) 区间，固定左后为模 u 的一条进程；所以此 v 的可能 y 包在长度 \(O(J A^\epsilon)\)、步长 \(uv\bmod r\) 的短进程内（\(J\ll r\)）。真假峰、第二个位置及短标签只会删支撑。对右非对角 \(y\ne y'\) 固定后同理：\(h_*=(b'-b)/u\) 的长度 \(O(JA^\epsilon)\)，\(0\ne v h_*\equiv (y'-y)\bar u\bmod r\)，其乘积大小 \(O(SK A^\epsilon)\)，仍仅 \(O(K A^\epsilon)\) 个 v；各 v 的可能共享 x 为长度 \(O(\Lambda_0 A^\epsilon)\) 的进程，步长 \(rv\bmod u\)。

比较两个候选 \(v,w\)，共享坐标的两短进程交数至多
\[
 1+J^2/r+J/\lambda_r(v,w),\qquad\text{或}\qquad
 1+\Lambda_0^2/u+\Lambda_0/\lambda_u(v,w),
\]
允 \(A^\epsilon\)。此处 \(\lambda_q\) 是 \(v a-w b\equiv0(q)\) 的格最短长度，平行线格计数同[重复分母稿](2026-12-16-4718-native-schatten-equal-denominators.md)；即便 v=w 仍合法。对固定 v，若 \(\lambda_r\le D\ll\sqrt r\)，标记短向量 \((a,b)\)。两坐标模 \(v_0\) 均单位（非零向量且 \(D\ll v_0\)），模 \(p_0\) 均单位或同为倍数；前者确定 w 模 r，后者确定 w 模 \(v_0\)，因 \(w\asymp V\) 均只 O(1) 个 w。故短向量计数 \(\ll M \min(M,D^2)\)。模 u 则 w 一个类给 \(O(V/N)\) 个，故 \(\ll M\min(M,D^2 V/N)\)。dyadic 合得 \(\sum_{v,w}\lambda_r^{-1}\ll M^{3/2}\)，模 u 为 \(\ll M^{3/2}\sqrt{V/N}\)，允对数损耗（当转折点 <1 用全数界）。因此对非对角固定配对，
\[
 \begin{split}
 \sum_y |K_{z/x}(X)|^2&\ll H^4\big[M^2(1+J^2/r)+J M^{3/2}\big]A^\epsilon,\\
 \sum_x |K_{y'/y}(X)|^2&\ll H^4\big[M^2(1+\Lambda_0^2/u)+\Lambda_0 M^{3/2}\sqrt{V/N}\big]A^\epsilon .
 \end{split} \tag{3a}
\]
一切是同 c 的实际宽右/宽左完整单位格计数，绝非放大 u,l 等外标签的稀疏样本。\(J^2/r,\Lambda_0^2/u\) 都大于固定幂，独立角点最小 .117748、.038011；这两个 AP 长度分别低于 ambient 模数固定幂 .109773，非零乘积及除数级选择安全。式 (3a) 分别比平凡的 \(S(SH)^2,N(SH)^2\) 少同一可选因子
\[
       \Delta_*=(R/H)^2+(R/H)\,K^{-1/2}\sqrt{V/N},
        \qquad \log_A\Delta_*\le -.188374+o(1).
 \tag{3b}
\]
对固定非平凡比值 \(\rho\ne1\)，沿相应单位轴的**任一**起点都有非对角；从 \(\mu_\rho\) 的定义与 Jensen，常数均值的对应平方和也被 (3a) 界住。故 \(R_\rho=K_\rho-\mu_\rho\) 具有同样改良的非对角 \(B_{xz}=\sum_y |R_{z/x}(X)|^2\) 的**逐项**包络，右轴同样。此处不需主张 \(U\) 的物理右均值均匀。

**一个固定长标签（任一侧 anchor）**。未规一左 anchor 的条目
\(G_{xz}=\sum_y\overline{T(x,y)}T(z,y)K_{z/x}(X)\)。
均值 PSD 界给 \(G_{\rm mean}\preceq SH\operatorname{diag}(\sum_y|T(x,y)|^2)\)。对角 \(x=z\) 也可直接不分误差：\(|K_1(X)|=P_V(X)\ll SH\)，给同一对角包络。上述两项平方 Frobenius 由 \(\# y\ll S\) Cauchy，除 c² 合 c 给 \(\ll S(SH)^4 A^\epsilon\)，相对 (1) 是 \(A^{2m-f}\)。右 anchor 换 N,S，不更坏。剩下**非对角**误差，设 \(A_{xz}=\sum_y |T(x,y) T(z,y)|^2\) 以及上述 \(B_{xz}\)（对角设为零）。Cauchy 有 \(\sum_{x,z}|G_{\rm err}|^2\le\|A\|_F\|B\|_F\)，\(\|A\|_F\le \mathrm{tr}\,A=J_c\)。另一方面
\[
  \sum_{x,z}B_{xz}\ll V\,S(NRH)^2A^\epsilon
\]
由 GRH \(L^2\) 与 §2 固定 y 的 \(F^2\) 界，右轴以 N,S 换位。乘 (3b) 逐项包络来估 \(\sum B_{xz}^2\)，故左右均有
\(\|B\|_F\ll N S^2\sqrt V R H^2\Delta_*^{1/2} A^\epsilon\)。
除 c² 合 c，利用 \(\sum_cJ_c\) 得单标真正非对角误差
\[
 \ll N S^2\sqrt V R H^2 (SH)^2\Delta_*^{1/2} A^\epsilon
 \quad\text{相对 (1)}\quad
     \frac{L}{\sqrt V}\,A^{2m+\epsilon}\,\Delta_*^{1/2}.
 \tag{3c}
\]
最坏独立角点 \(\ell-v/2+2m+\max(\rho-h,(\rho-h-y)/4)\le-.019477\)。特别：仅用 GRH L² 和平凡逐项界会剩 \(L/\sqrt V\) 而**不付**；关键是非对角共同长活跃 AP 支撑交数，真正相同位置已用原对角包络支付。

**两标同侧 anchor**。未规一发散项的左 anchor 直接变成 \(\sum_y|K_{z/x}(X)|^2\)；右 analog。故平方 Frobenius 至多
\[
     S\sum_{\rho,X}|K_\rho|^4\quad
       (\text{右侧以 }N,\rho_r\text{ 代替}).
 \tag{4}
\]
均值用 (2)，除 c² 合 c 左界 \(\ll C(SH)^4/N\)，右更小。误差用 \(\sup|R_\rho|\ll SH\) 和 L2 卷积，
\(\sum_{\rho,X}|R_\rho|^4\ll(SH)^2 V S (N R H)^2 A^\epsilon\)（右 N,S 换位）。代 (4) 除 c² 合 c，归一相对 (1) 为 \((L/V)A^{2m+\epsilon}\)。实际 \(v\ne w\) 的同侧集合只删 PSD 锚的正块，因此保持。

**两标交置**。重整虚矩阵 \(\mathfrak A : (y,w)\mapsto(x,v)\)，其条目 \(T_v(x,y)\overline{T_w(x,y)}\)。例如 trace 中一条 v 等边连因子 1、3（跨 halves），一条 w 等边连 1、2（同第一 half），那么因子 1 的原方向正是把跨标签 v 放行、内部标签 w 放列；如果因子 1 的两个槽方向相反，只交换这两个式子的共轭。直接平方后
\[
 \|\mathfrak A\|_{S_4}^4 =
 \sum_{x,z,y,y'} \overline{K_L(x,z;y)} K_L(x,z;y')
              K_R(y,y';x)\overline{K_R(y,y';z)}
\]
（或全共轭，迹为实），其中 \(K_L(x,z;y)=\sum_v T_v(x,y)\overline{T_v(z,y)}\)，右侧同理。四次 Hölder 给 (4) 的左右形**几何平均**，合 c 再 Cauchy，仍是刚付的预算。原物理投影在重整前后都是各自物理 x,y 因子上的正交收缩；除 c² 同上。要 \(v\ne w\)，从这个交置矩阵去掉 \(v=w\) 的块：块对角部分是对 v,w 两套标签施同样独立单位相位后作平均（pinching），Schatten-4 收缩；差至多常数 2，不把任意 Schur 掩码当作收缩。

**一份内部同长**。\(\sum_v |T_v|^2\) 是对 \(|F|^2\) 的同一长卷积，常数被 primitive 投影杀。故该表的系数规范 Frobenius² \(\ll c^{-1}V\sum_X|F|^4\ll SH^3A^\epsilon\)。其 S4 四次量合 c \(\ll C(SH^3)^2A^\epsilon\)，相对 (1) 是 \(H^2 L S^{-2} A^{2m+\epsilon}\)。这先付 \(\sum_v|T_v|^2\) 这个**整矩阵**，不是当作跨份等号。令 \(Y_{\mathrm d}\) 去该矩阵，则原 \(\sum\|Y\|_{S_4}^4\ll\sum\|Y_{\mathrm d}\|_{S_4}^4+\text{已付}\)，不用在 signed term 偷插内异掩码。一标块若要求另一长不同，从 \(U_v\) 减 \(|T_v|^2\) 的标块；后者的两个锚被双标 \(v=w\) 正子和控制。用平方/四次三角，(3),(4) 预算仍付。

所有独立角点最坏指数为
\[
 \begin{array}{c|rrrr}
 &\text{均值（单、双、交置）}&\text{单标误差}&\text{双/交置误差}&\text{内部同长}\\
 &-.047700&-.019477&-.067551&-.125413
 \end{array}
\]
且 \(h+\rho-y\le-.028892\) 保证 \(HR\ll u\)。因此可选择共同固定负幂余量，原模式损耗不吃净。

## 4. 任一跨长等号图的精确吸收（含高度重复）

每份已先内部长异。展开 \(\operatorname{tr}(Y_{\mathrm d}Y_{\mathrm d}^*Y_{\mathrm d}Y_{\mathrm d}^*)\) 按 4 份各 2 个长标签。对所有跨份等边作有限容斥。指定若干等边后取其连通块作为同一个被标变量；如同份两个长槽被连通则该至少画像精确空，否则每块出现于至少两份，每份至多两个标变量且在该份互异。不同连通块之间未强加不等，单独出现的自由长槽照旧合回共同 T（扣同份长重合）。各矩阵块由 §3 的无标、一标、二标之一给出。

把 4 因子按 (1,2)|(3,4) 分为两 half。跨标签向量 \(z\) 在两 half 均出现；内部标签向量 \(t_{12}\) 只在第一 half，故**均同时出现于 1、2**，另一 half 类似。固定 \(z\) 后，先带符号合内部标签：
\[
 C_{12}(z)=\sum_{t_{12}} A_1(z_1,t_{12})A_2(z_2,t_{12})^*,\qquad C_{34}\text{ 同理}.
\]
其中 \(z_i\) 是因子 i 看见的子集。把 \(A_i\) 重整为 \(\mathfrak A_i:(y,t)\mapsto(x,z_i)\)；固定 \(z_i\) 的 block row 记 \(B_i(z_i)\)。于是 \(C_{12}=B_1B_2^*\)。取范数平方后
\[
 \sum_z\|C_{12}(z)\|_F^2
 =\sum_{z\text{ 一致}}\operatorname{tr}(K_1(z_1)K_2(z_2))
 \le \operatorname{tr}(\mathfrak A_1^*\mathfrak A_1\,\mathfrak A_2^*\mathfrak A_2)
 \le \|\mathfrak A_1\|_{S_4}^2\|\mathfrak A_2\|_{S_4}^2,
\]
\(K_i=B_i^*B_i\succeq0\)。只在这个逐项非负的 PSD 块迹里放开两跨份标签的一致性（每个 \(z\) 由两方子集唯一决定），绝非在原带号配对放松大小。另一 half 同理，合 \(z\) Cauchy 后全迹画像绝对 ≤\(\prod_i\|\mathfrak A_i\|_{S_4}\)。若全部四份共用同一 v（一个高度重复块），无内部 t；两个 \(C\) 都只有同 v，CS 后独立放松的非负式照样成立。若边 \(1,3\) 共 v 且 \(1,2\) 共 w，则第一块重整正是 §3 的二标交置、不是把它偷换为未重整的两个锚。两标若全部在同一侧（都跨或都在本 half），重整的 S4 四次量就是相应双标 PSD 锚平方；一标也同理。

最后合实际 c 用一次四因子 Hölder。非空跨画像至少两份带标；任一带标的 \(\sum_c \|\mathfrak A_i\|_{S_4}^4\) 已按 §3 付为 (1) 的尺度再乘固定负幂。无标给同一个未知 \(\sum_c\|Y_{\mathrm d}\|_{S_4}^4\)。若只部分标，Young 给任意固定小 \(\theta\) 倍这个**完整未删跨等号的**未知，另加同一尺度的已付量。若所有都标，直接已付。先按有限全部画像数选 \(\theta\)，把其和吸回同一个 \(Y_{\mathrm d}\) 左边；不相对已经带号的余式吸收。再由 §3 的内部同长矩阵比较回 Y。因而只需控制八个长标签全异的迹余项的有符号实部。短标签仍全保留，亦未把本结论套进先删整 Q 或先截谱幅度的表。见[有限图、PSD 重整和角点](check_4718_native_schatten_long_anchors.py)。

