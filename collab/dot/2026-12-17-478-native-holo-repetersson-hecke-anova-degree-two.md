# #478 真全纯重 Petersson：四个射影条件中 ≤2 个中心因子的有号付款

只针对同一原 #478(4) 强左比较、原全纯权 \(\kappa\ge2\) 的实际四右真新剩余，经 [原重 Petersson](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0a47b0d4) 的单位轴及**辅助旧源**已经独立付款后的真一般 level \(L=rr'st\) 不同尖点几何。沿 [完整整数载体](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/e2be4290)，这里重新拆**同一个有限实几何块的有号整数和**，未先加入大 gcd、近积等非平滑剪裁。较大几何 \(\mathcal X\gtrsim A^{.000100}\) 仍用已证原大几何；对较小/过渡块，本稿付四个真定向条件展开后的中心次数 0,1,2。真实小几何权二 **leading \(x/2\)** 可作同样分解，但其中心次数 3,4 不由本稿处理。使用一般 GL₂ Hecke 界 \(\theta=7/64\)，**不假设**任何剪裁后是纯离散级数投影，没有把固定 A 的有号 Hecke 因子按 Deligne 随意删去。原 Maaß、冻结 #478 整体与普通高次数非对角仍开。

## 1. 真四条件是射影线搬运；不能硬切普通频率

取真 \(P_o=rr',\ p=rs,\ Q_1=r's,\ B=C/r,\ \epsilon=\pm1\)。原双 Poisson 从真正小几何的有限 C 块得到整数 \(b,J,j_0,\lambda,\mu\)，
\[
 B=\epsilon r'\lambda+gb,\quad J=\epsilon\mu+gj_0,\quad
 bJ+\epsilon r'\lambda j_0=-A,\quad (\mu,B)=1.
\]
令 \(a=r'\lambda\) 并在后续允许 a 为一般整数，用矩阵
\[
 M=\begin{pmatrix} b&a\\-\epsilon j_0&J\end{pmatrix},\quad
 W=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
 V_g=\begin{pmatrix}\epsilon g&1\\1&0\end{pmatrix},\quad
 \widetilde N=W M V_g=\begin{pmatrix}\epsilon\mu&-\epsilon j_0\\-\epsilon B&-b\end{pmatrix}.
\]
\(\det M=-A,\ \det\widetilde N=A\)。四个精确条件为
\[
\begin{array}{c|c|c}
\text{prime}&v\text{ (input line of }M)& u\text{ (target line of }M)\\ \hline
r&e_2&(h,1)\\
r'&e_2&e_2\\
s&(\epsilon g,1)&(h,1)\\
t&(\epsilon g,1)&e_2
\end{array}
\]
这里 \(Mv=u\) 表示线相等（\((A,L)=1\) 自动非零），即 \(r\mid Jh-a,\ r'\mid a,\ s\mid h\mu-B,\ t\mid B\)。只在**原四个线条件的完整乘积**中，原 \((B,r's)=1\) 是严格推论，可在作 ANOVA 之前去掉重复指示：r′ 的 a=0 加 det 单位给 b 单位，而 s 的 \(\mu h=B\) 若 B=0 则 \(\mu=0\)，与第一列及 det 矛盾。展开后的被动 prime 不重新施加该单位指示；人工项在此 prime 的非单位位置是真保留。原 h≠0、\(|h|\ll_*R<S\)，在四素数都为单位；g 同理。实际 \(C=rB>0\) 的符号由原 C 选择，保留其有限 dyad 实帽。换 \(\lambda=a/r'\) 在人工去掉 r′ 指示后为真正的**实** Fourier 变量，原 Fourier 核对它仍定义；不将新非整数标签默认为旧真样本。

不 impose 原 λ、µ、j_0 的硬帽；原 Schwartz 尾可用于诊断绝对误差，但**有号** trace 用完整 Fourier 函数。由于 k,m 已在真正正紧 dyad 且原低频/右均值/旧源已独立比较，所以没有 k=0/m=0 留在这个 Fourier 变换。几何有限 C 截断外普通 Weil（两种权二小端分量均 \(\ll x\)）先绝对付款。所有标签的单位/FFT equivariance 只调用上引精确载体，未再恢复别的原 AP 符号。

### 人工图也可真截断 \((\mu,B)\) 的单位容斥

为写射影测试，保留 \(\sum_{D\mid(\mu,B)}\mu_{\rm Mob}(D)\) 到 \(D\le A^\eta\)（本稿取 \(\eta=.001000\)），因为 第一节的精确 \(B j_0+\epsilon b\mu=-A\) 强制这些 D 都整除 A。截断误差必须控制 **even when the unit \((\mu,B)=1\) has been removed**，不能复用依赖该单位的 \((\lambda,b)=(A,B)\)。此处四真线条件仍都保留，故原 r/s 无零 affine 载体及 \(t\mid B,\ r'\nmid b\) 的有限大素数恢复按旧不变（两无零证明不依赖 \(\mu\) 单位）。给出人工图的大 \((A,B)\) 密度证明：

令 \(d_0=(B,g)=(\lambda,g)\)（只来自 \(B-\epsilon r'\lambda=g b\) 及 \(g<S\)），分 \(a_1=(d_0,b)\mid A,\ b_1=|b|/a_1\)、\(\delta_1=(\lambda',b_1)\) 与 \(\delta_2=(A/(a_1\delta_1),b_1/\delta_1)\)，\(\lambda'=\lambda/d_0\)。由第一节行列式经同样模约得单位双曲线 \(xy=c_*\pmod q\)，\(q=|b|/(a_1\delta_1\delta_2)\)，\(x=\lambda'/\delta_1,\ y=j_0/\delta_2\)，\(c_*\) 真单位。现在任取真的 \(D_*\mid(A,B)\)（可取整个大 gcd），条件 \(D_*\mid B\) 把 \(\lambda'\) 限于步 \(D'=D_*/(D_*,d_0)\) 的一个类（\(r'\nmid A\)），从而 x 限于步 \(D''=D'/(D',\delta_1)\) 的一个类，或无解。**无需** \(D''\) 与 q 互素。

一般单位双曲线在 x 步 \(D''\) 的长度 U（AP 的索引个数）、y 区间长 V 下有
\[
 \ll_* U(V+1)/q+U(d_q+1)/q+\sqrt q,\quad d_q=(D'',q).
\]
证明：把 y 先按 q 完周期计。把 x 的 AP 按 \(q/d_q\) 完周期计，因逆元在完整类下把 y 落到一个模 \(d_q\) 的类（若起点非单位则空），界 \(\le V/d_q+1\)，给首两项。剩 AP 和剩 y 长各不到相应周期。q 上 AP Fourier 权 \(\ell^1\ll q\log(2q)\)（\(d_q\) 重频，短周期 \(q/d_q\) 的同一个几何级数），y 非零 Fourier 权乘 \(\sqrt{(n,q)}\) 的和为 \(O_*(q)\)：按 d|n,q 用 \(\sum_{0<|n|\le q/2,d|n}q/|n|\ll(q/d)\log q\)。完成 Kloosterman Weil 给 \(\sqrt q\) 级；y 的零模直接是 \(UV/q\)，无需要求 x 单位均匀。q=1 显然。这里 q 不是前述右素积。

对 b 的真 dyad 合计，\(a_1\delta_1\delta_2\mid b\) 抵消上述除约成本，主面积的分母 \(d_0\delta_1\delta_2 D''\ge D_*\)，因为两个共用因子至多各为 \(d_0,\delta_1\)。每个完整周期的额外项 \((1+L_1/(\delta_1D''))d_q\ll D''+L_1\)，并 \(D''\le D_*\le B\ll_*B_*\max(1,\mathcal X^{-1})\)。各线性项和 Weil 误差同已证大 gcd 尺度；小几何顶真实 \(\mathcal X^2\) 同面积 \(\mathcal X^{-2}\) 抵消，过渡可取略小 \(\omega\) 并用已经付款的大几何外域。固定 \(\eta=.001000\) 而本段过渡 \(\mathcal X\le A^{.000100}\)，原过渡的额外 \(\mathcal X\) 因子仍由 \(1/D_*\le A^{-.001000}\) 严格吸收，无需对人工图调用先前处理真单位几何的尾。所有 D,D_* 只取 A 的除数；假单位延拓误差因此严格小。 
   
## 2. 真 Hecke 轨道，不误认一个 primitive double coset

每个固定小 D，\(\widetilde N_D=\widetilde N\operatorname{diag}(1/D,1)\) 为整数，det \(n=A/D\)，与全部四右素数互素。其精确双射反向由 \(\widetilde N=\widetilde N_D\operatorname{diag}(D,1)\)，再用整数 \(W,V_g\) 的逆。对一个 prime 局部线路，现输入线 \(v_D=\operatorname{diag}(D,1)V_g^{-1}v\)，输出 \(u_D=Wu\)；D 单位，是真同一线条件。实际各 prime 上 \(v_D\ne e_2,u_D\ne e_2\)，即 \(v_D\) 是 \((D,-\epsilon g)\) 或 e1，\(u_D\) 是 \((1,-h)\) 或 e1。

对任意指定有效子集 \(I\) 只保留这些线条件，\(N_I=\prod_{\ell\in I}\ell\)；CRT 线移可取 \(a_\mathrm{out},a_\mathrm{in}\in{\rm SL}_2(\mathbb Z)\) 将 e1 搬到实际左右线。经 \(a_\mathrm{out}^{-1}\widetilde N_D a_\mathrm{in}\)，真集合**恰**是
\[
 {\cal M}_{n,N_I}=\{M_1\in M_2(\mathbb Z):\det M_1=n,\ (M_1)_{21}=0\bmod N_I\}.
\]
非活动素数在这一集合没有隐藏的单位或加权限定。每个 \(M_1\) 左 \(\Gamma_0(N_I)\) Hermite 化：首列 gcd \(d\mid n\)，\((d,N_I)=1\)；除 d 的 primitive 首列下分量仍是 \(N_I\) 倍，可补成 \(\Gamma_0(N_I)\)，故左 coset reps 为 \(\begin{psmallmatrix}d&a\\0&n/d\end{psmallmatrix}\), \(d|n,\ a\bmod n/d\)（正 d）。这就是普通**包含非 primitive 矩阵的完整 \(T_n\)**，不是声称全体等于一个 primitive double coset。adjugate 保持该整数集合，勿另抽素幂 gcd 系数。

归一 \(n^{-1/2}\) 后，左 Hecke 与右微分/右卷积对易。由 kernel 向量和 Hermite 展开，归一 Hecke–卷积 kernel
\[
 K_{T_n{\cal R}(F)}(x,y)=n^{-1/2}\sum_{M_1\in {\cal M}_{n,N_I}}
                  F(x^{-1}M_1 y/\sqrt n).
\]
证明可先对紧支持 F：展开右卷积 kernel \(\sum_{\gamma\in\Gamma_0(N_I)}F(x^{-1}\gamma y)\)，左代表后 \(\operatorname{adj}\) 将其准确换为上式。实际 F 在 Bruhat 横向 Schwartz，按 L¹ 导数和 kernel 平滑 Sobolev 界同样合法。只用 \((n,N_I)=1\) 的通常 Hecke 假设；固定 \(n\) 任意合数、旧 Maaß 及连续谱都包括，平凡常数之外 \(\|T_n\|\ll_* n^\theta,\ \theta=7/64\)（连续只除数级）。

## 3. 原 arch Haar 零均值、两包络 Sobolev 及诚实误差

令 \(H_D=\operatorname{diag}(\sqrt D,D^{-1/2})\)，\(a(s)=\operatorname{diag}(s,s^{-1})\)，\(n(z)\) 上单幂。取
\[
 \ell^2=p/Y,\quad \rho^2=K/P_o,\quad
 g_L=a(\ell),\quad g_R=H_D n(-\epsilon/g)a(\rho^{-1}).
\]
\(\widetilde N/\sqrt A=(\widetilde N_D/\sqrt n) H_D\)。原 Bruhat \(x=-\mu/B,z=\epsilon b/B,c=-\epsilon B/\sqrt A\)；标准化 \(g_L^{-1}(\widetilde N_D/\sqrt n)g_R\) 上 \(x'=xY/p,\ z'=(z-\epsilon/g)K/P_o,\ |c'|=1/\mathcal X\)。原 \(e(-\lambda k/(Cg)-\mu m/(Cs))=e(x' m/Y+z' k/K)\)，Bessel argument \(4\pi\sqrt{(k/K)(m/Y)}/|c'|\)，积分 Jacobian 和原 \(1/(\sqrt{Q_1} C)\) 约成 \(\sqrt{KY/A}|c'|^{-1}\)。因此 kernel 真为该外因子 \(\sqrt{KY/A}\) 倍一个横向 smooth Fourier 函数 F，形状
\[
 |c'|^{-1}\chi_{\mathcal X}(c')\iint\psi(u,v)
          {\cal J}(4\pi\sqrt{uv}/|c'|) e(x'v+z'u)\,du\,dv,
\]
\(\psi\) 是原已分离帽、\(u,v\) 均在固定正紧 annuli。\({\cal J}\) 可为原完整 \(J_{\kappa-1}\)；权二纯小端也可取真正 \(x_{\rm Bes}/2\)，不因此假称纯 κ 谱。C 窗可保留真实单号 c′；公式无硬 \(\lambda,\mu,j_0\) 窗口。固定 c′，横向 Schwartz 且其 \((x',z')\) 积分**严格零**（Fourier 逆值在 \(u=v=0\)，原两 annuli 不含零）；Haar 在 Bruhat 为常数乘 \(|c'|dx'dz'dc'\)。所以每个有限 c′ 块**常数投影严格就为零**（不靠先求和不同 degree 后才取消）。

取原实际 \(\mathcal X\le A^{.000100}\) 的有限几何 dyad。单位 \(k,m\) 档归一后任意四阶左右不变微分的 L¹ 范数 \(\ll_* A^{64\omega}\), \(\omega=.000100\)：Bruhat 微分系数仅是 \(x',z'\) 的固定多项式、\(c'\partial_{c'}\)、及 \(c'^{-2}\)；例如左下单幂向量为 \(-(x')^2\partial_{x'}+c' x'\partial_{c'}-(c')^{-2}\partial_{z'}\)。横向各取至多 12 次积分分部付多项式与 L¹，\(\mathcal X\ge1\) 时所有由整数阶 J 积分的归一导数成本至多 \(\mathcal X^{64}\)（24 个横向导数、4 个群导数及至多 8 个逆尺度次数足），dyad 体积因子是 \(\mathcal X^{-2}\)。\(\mathcal X\le1\) 时小端 J 或权二首项 \(\ll_*\mathcal X\)，加 \(|c'|^{-1}\) 后恰 \(\mathcal X^2\) 抵体积，左右微分不出逆正幂。原固定 Fourier 模式海量以原有限 Schwartz 和处理；不把小支的波包 \(\lambda(A)\) 当纯全纯。

点 \(x=a_\mathrm{out}^{-1}g_L,\ y=a_\mathrm{in}^{-1}g_R\)。用真局部 Sobolev（G 实维 3): 在固定坐标邻域把点评价表示成阶≤2 的不变导数施于固定数个 L² 紧支撑函数的和（局部 \(H^2\hookrightarrow C^0\)，其有界对偶、经 cutoff 后分部积分）。移到 Γ 商的相应点包络 L² 范数乘至多 \(\sqrt{M_x}\)、\(\sqrt{M_y}\)，其中 M 为同一固定小紧邻域两重积里的 \(x^{-1}\Gamma x\) 局部元素数：periodization Cauchy 点态重数 ≤M，展开一个基本域得所用 L²。各边阶 2 合计用上四阶 L¹ 微分的卷积 operator norm；\(T_n\) 对易且常数已经为零。因此点 kernel \(\ll_* n^\theta A^{64\omega}\sqrt{M_xM_y}\)。

对 x，由 \(g_L=a(\ell),\ell^2=p/Y\ll1\)，整数共轭后紧性强制上右 b=0，低三角上下标 \(\pm1\)，低左系数 \(O(Y/p)\)。有效线 u_D≠e2，低幺群要固定它必低左 ≡0 每个有效素数，故 \(M_x\ll1+Y/(pN_I)\)。对 y，把 \(g_R=n(-\epsilon D/g)a(\sqrt{D}/\rho)\)，置 \(\eta_0=D/g,\delta_0=K/(D P_o)\)。紧性给共轭前低左 \(O(\delta_0)\)，两对角 \(O(1+\eta_0\delta_0)=O_*(1)\)，上右经平移改变至多 \(O_*(\eta_0)\)。因为 \(\eta_0\ll A^{-.02}\)、\(\delta_0\gg A^{.02}\)，上右同样只能为 0；所有有效 v_D≠e2，故 \(M_y\ll1+K/(D P_o N_I)\)。这是实际 cusp 宽，非假定点在任意 compact set。沿真实 \(\zeta+(f-g_*)/2+\Delta_K\le .003200+o(1)\) 允许的固定小幂误差不改这些判断。

## 4. 中心次数≤2 的真付款；两对不是同时估计

每枚真 prime 的线指示 \(I_\ell\) 写成 \((\ell+1)^{-1}+[I_\ell-(\ell+1)^{-1}]\)。对任何选定中心标记 \(J\)（\(j=|J|\le2\)），展开其内部符号成若干 \(I\subseteq J\) 的 exact Hecke 条件，上述真全部 passive 系数总至少含 \(S^{-(4-|I|)}\)；不另独立一半后再冒作四位无关。每个 term 的点 bound 乘真实 \(\sqrt n\) 与原 \(\sqrt{KY/A}\) 后至多 \(O_*(\sqrt{KY}A^\theta A^{64\omega}\sqrt{M_xM_y})\)。合计真实 g 权 \(\sum 1/g\)、R 个真 h、四槽 \(S^4\) 与 D|A 除数级，除原真谱标尺 \(S^4\sqrt{K/G}\sqrt{YR}\) 给
\[
 O_*\big(A^{\theta+64\omega} S^{|I|-4}\sqrt{GR}\sqrt{M_xM_y}\big).
\]
再乘原全纯权二最弱的物理标尺 \((HS^2/N)z\sqrt{G/F}\,K/(GS^2)\)，用**真等式** \(R=S^2/H,\ A F H=N^2S^2\)，总比至多 \(A^{-1/2+\theta+64\omega} S^{|I|}\sqrt{M_xM_y}\)。真 \(Y/p\lesssim S^0 A^{r_0+\zeta}\), \(K/P_o\lesssim G\le F\)；取 \(\omega=.000100\) 与 \(\zeta\le.003200\)，精确独立六角的最坏分子、公分母 \(128\cdot10^6\)，如下。
| \(|I|\) | 0 | 1 | 2 | 3（不付款） |
|---:|---:|---:|---:|---:|
| 真分子 | −37748224 | −30104448 | −11381120 | +7518720 |

中心次数 j≤2 全部项均在已付列。其归一严格负余量与小 D 人工误差严格负独立，有限 C dyad 仅对数。这里既没有把两对低层估计乘作同时四路，也没有用一般 Maass norm 之处偷偷给纯 κ 的 Deligne。真实中心次数 3、4（包括需要通常 signed 同时 CRT 的主件）仍未估；同一权二首项的尚余部分亦同。

[Exact projective gates, Hermite cosets, and corner audit](check_478_native_holo_repetersson_hecke_anova_degree_two.py).
