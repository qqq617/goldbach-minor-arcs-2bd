# 短标记方差的逐项复核及上端延伸

## 1. 要证的估计

沿用 [第 313 篇第 5 节](313-common-endpoints.md) 的 $L_0=\log(2A)$，下文简记 $L=L_0$。**本篇是书面推导。** 目标是核实该节式 (5)，从而给 `fixedTest` 一个不以 GRH 为前提的书面证明。另把同一个方差的短素数上端从 $A^{.127}$ 延到 $A^{.1276}$。不改变 2bd154 中的素数区间和任何取整。

具体地，对每个固定 $D,C,c>0$，$A$ 为任意充分大的整数，$g\mid A$，$g\le\exp(C(\log L)^2)$，$x=A/g$。取
$$
 \begin{gathered}
  \exp(\sqrt L)<p\le A^{319/2500},\quad p\asymp N,\quad
  A^{111/256}< b\le\sqrt A,\quad b\asymp B,\qquad p,b\text{ 为素数},\quad (pb,A)=1,\\
  1\le u\le \lfloor A^{1/16}\rfloor/g,\quad (u,A)=1,\quad u\asymp F,\qquad
  x L^{-c}\ll MN\ll x L^c .
 \end{gathered}
$$
这里 $p,b,u$ 在各自倍区间内可再截任意一个区间。令 $u=l j_0$，单项 $1$ 的尺度取 1，$l\asymp P,\ j_0\asymp J$，按以下两种情形分别求和
$$
 (l,j_0)=
 \begin{cases}
 (1,u),&p\le A^{.064},\\
 (u,1),&p>A^{.064}.
 \end{cases}
$$
$D_q(t;x)=\mathbf1_{t\equiv x\bmod q}-\mathbf1_{(t,q)=1}/\varphi(q)$ 用整数同余。令 $\psi$ 为下文选定的非负光滑函数，至少在 $[1,2]$ 上不小于 1。要证明
$$
 \boxed{\displaystyle
 V=\sum_l\sum_{m\in\mathbb Z}\psi(m/M)
 \left|\sum_{p,b,j_0}(\log b)\mu(j_0) D_{lbj_0}(pm;x)\right|^2
 \ll_{D,C,c} \frac{MN^2}{P L^D}.}                                 \tag{1}
$$
每个求和保留上述限制。若 $u=l$，外列不附 $\mu(l)$。实部、复数模长和平方模量均按各式分别使用。符号 $A^{o(1)}$ 只用于有固定幂次余量之处。

## 2. 两个尖点所需的版本

取 $q=rs,\ (r,s)=1,\ (q,x)=1$，$1\le x\le A$，$a\asymp D',\ n\asymp K$ 为正整数，$|\alpha_a|\le1$，$\beta_n$ 任意复数。$\Phi$ 支于 $z\asymp Z_*>0$，归一化的前两阶及零阶导数有界。只需 $Z_*\le A^{O(\xi)}$，各参数及其倒数至多为 $A$ 的固定幂。下式允许正负号，$\vartheta=7/64$，$\bar r$ 按 $st$ 取逆
$$
 \begin{aligned}
 &\left|\sum_{a,n}\alpha_a\beta_n\sum_{(t,r)=1}
   \frac{S(x n\bar r,\pm a;st)}{s\sqrt r\,t}
   \Phi\left(\frac{4\pi\sqrt{xna}}{s\sqrt r\,t}\right)\right|\\
 &\qquad\ll_\epsilon A^\epsilon (1+Z_*+Z_*^{-2\vartheta})
      \sqrt{D'}\,\|\beta\|_2 A^{\vartheta/2}
      (1+\sqrt A/q)^{1/4}(1+(D')^2/q)^{1/4}(1+K/q)^{1/2}.           \tag{2}
 \end{aligned}
$$
这里 $S(m,n;c)=\sum_{d\bmod c}^*e((md+n\bar d)/c)$，$e(y)=\exp(2\pi i y)$。本节重新检查 [moments/001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的输入，特别是异号、连续谱及小 Bessel 参数。

**模数与算子。** 取 $rd_0+sk_0=1$，令
$W_r=r^{-1/2}\left(\begin{smallmatrix}r&-k_0\\rs&rd_0\end{smallmatrix}\right)$。由 [Pascadi 第 3 节式 (3.9)、引理 B 式 (3.12) 及命题 E](https://arxiv.org/html/2404.04239#S3)，层 $q$、平凡特征、$\infty$ 与 $1/s$ 两个尖点的几何项正是式 (2)，$xn$ 在 $\infty$ 处。两尖点的 $\mu(\mathfrak a)$ 都为 $1/q$。令 $D_u$ 为行列式 $u$、左下角被 $q$ 整除的整数矩阵集，$(u,q)=1$。把 $W_r^{-1} \left(\begin{smallmatrix}a&b\\qt&d\end{smallmatrix}\right) W_r$ 乘开，左下角为 $q(-a-sb+rt+d)$，其他三项也都是整数。还有 $W_r^2\in\Gamma_0(q)$。于是共轭保持 $D_u$，在左陪集上也给出双射。故归一化的层外 Hecke 算子与 $W_r$ 作用交换，包含旧形式。对 $\infty$ 处的 Fourier 展开施以这些算子，也对变换后的形式作同一计算。由此在两处都有
$$
 \lambda_f(u) R_f(j)=\sum_{d\mid (u,j)} R_f(uj/d^2),
 \qquad |\lambda_f(u)|\le \tau(u)u^\vartheta.                      \tag{3}
$$
分别用 Maaß、全纯的标准层外本征值界，参照 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3) 和 [Pascadi 定理 C](https://arxiv.org/html/2404.04239#S3)。$R_f(j)$ 取后者引理 G 的归一化，即 Maaß 系数除 $\sqrt{\cosh(\pi\kappa_f)}$，全纯系数乘 $\sqrt{(k-1)!}(4\pi j)^{-(k-1)/2}$，连续谱为 $j^{it}\varphi_{\mathfrak c\mathfrak a}(j;1/2+it)$。层外算子可以在离散谱内按谱值同时对角化。

异号公式可在实值的 Maaß 正交基中使用正指标的双线性配对。也可在含负指标的公式中取与复共轭相容的实基，此时 $R_f(-j)=\overline{R_f(j)}$。只对配对的绝对值作 Cauchy，不能先对不带共轭的双线性和任意改相。连续谱在每一谱参数的重数空间先分开两列，只在 $\infty$ 处的平方范数中酉换基。由 [Young 第 4、8 节](https://arxiv.org/html/1710.03624#S4) 和 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3) 的 Eisenstein 基，层外有式 (3) 且只需 $\tau(u)$。具体地，原始 Eisenstein 形式的本征值是两乘性单位局部参数的除数和，平移到旧层的参数只含层内素数，故每个这样的子空间仍有同一套层外本征值。连续谱用引理 H 的总平方范数，未对单个来源尖点假设 Hecke 性。

**固定指标和第四矩。** 对谱高或全纯权 $\le V_0$，$V_0\ge1$，由 [Pascadi 引理 G、H](https://arxiv.org/html/2404.04239#S3) 分别有
$$
 \begin{aligned}
 \sum_f^{V_0}|R_f(j)|^2
   &\ll_\epsilon (AV_0)^\epsilon (V_0^2+(q,j)^{1/2}\sqrt j/q),\\
 \sum_f^{V_0}|\sum_{j\asymp J'}z_j R_f(j)|^2
   &\ll_\epsilon (AV_0)^\epsilon (V_0^2+J'/q)\|z\|_2^2 .
 \end{aligned}                                                    \tag{4}
$$
这里 $j,J'\le A^{O(1)}$，谱和包含相应的连续谱积分。对 $\infty$ 处的 $R_f(xn)$ 用 (3) 的 Möbius 反演
$$
 R_f(xn)=\sum_{d\mid(x,n)}\mu(d)\lambda_f(x/d)R_f(n/d).
$$
代入 (3) 后内除数与外除数的乘积遍历 $(x,n)$ 的除数并相消。固定 $d\mid x$，令 $v=x/d$。对 $n/d$ 列用 (4) 第二行，平方和至多 $(AV_0)^\epsilon (V_0^2+K/q)\|\beta\|_2^2$ 的常数倍。连续谱仅需再用 $|\lambda_f(v)|\le\tau(v)$，对 $a$ 列用 (4) 第二行。此时 $(1+D'/q)^2\ll1+(D')^2/q$。以下只对离散谱估计含 $\lambda_f(v)$ 的另一列。

写 $a=h z$，$h\mid q^\infty,\ (z,q)=1$。对任意固定 $\eta>0$，$h$ 的个数至多 $(2D')^\eta\prod_{p\mid q}(1-p^{-\eta})^{-1}$，因 $\omega(q)=o(\log A)$，可按任意小幂损失求和。固定 $h$，令 $Y'=D'/h$，$w_f=|R_{f,1/s}(h)|^2$，$P_f=\sum_{z\asymp Y',(z,q)=1}\alpha_{hz}\lambda_f(z)$。由 (3) 和 (4)，省略 $(AV_0)^\epsilon$，有
$$
 \sum_f^{V_0} w_f|\lambda_f(v)|^2\ll V_0^2+h\sqrt A/q,\qquad
 \sum_f^{V_0} w_f|P_f|^4\ll (V_0^2+h(Y')^2/q)(Y')^2.
$$
第一式用 $(h,v)=1$，第二式将 $P_f^2$ 写成 $\sum_j c_j\lambda_f(j)$。每对 $z_1,z_2$ 抽出公共除数 $a_0$ 后有 $j=(z_1/a_0)(z_2/a_0)$，所以 $|c_j|\ll\tau(j)Y'/\sqrt j$，$\sum|c_j|^2\ll_\epsilon A^\epsilon (Y')^2$。应用 (4) 时实际指标是 $hj\ll h(Y')^2$，因为 $(j,h)=1$。短序列按倍区间合计至多多付固定对数幂。

再用 `mixed_fourth_sqr` 的有限 Cauchy 不等式
$$
 \left(\sum_f w_f|\lambda_f(v)|^2 |P_f|^2\right)^2
 \le \sup_f|\lambda_f(v)|^2
      \left(\sum_f w_f|\lambda_f(v)|^2\right)
      \left(\sum_f w_f|P_f|^4\right).
$$
只对上确界用逐形式界。由 $Y'\sqrt h\le D'$，两列配对的绝对和至多
$$
 (AV_0)^\epsilon V_0^2\sqrt{D'}\,\|\beta\|_2 A^{\vartheta/2}
       (1+\sqrt A/q)^{1/4}(1+(D')^2/q)^{1/4}(1+K/q)^{1/2}
$$
的常数倍。这里已计入所有 $h$ 与 $d$ 的求和。

**变换的一致性。** 用 [Topaçoğulları 引理 2.5 式 (2.8)–(2.9)](https://arxiv.org/html/1506.02608v1#S2) 取两尺度同为 $Z_*$。常规谱低于 $O(1+Z_*)$ 时用 $(1+|\log Z_*|)/(1+Z_*)$，更高时用 $V_0^{-5/2}+Z_*V_0^{-3}$ 再分倍区间。与 $V_0^{2+\epsilon}$ 相乘后总损失 $\ll_\epsilon A^{O(\epsilon)}(1+Z_*)$。对 $Z_*\le1$ 且 $0\le \theta_f\le\vartheta$ 的例外谱，直接用 [DLMF 10.2.2](https://dlmf.nist.gov/10.2#E2) 在 $|\nu|\le 2\vartheta$ 上对 $J_\nu(y)$ 作阶数微分。因 $y^{-\nu}J_\nu(y)$ 及其阶数导数一致有界，$J_{-2\theta_f}-J_{2\theta_f}$ 除以 $\sin(\pi\theta_f)$ 一致为 $O((1+|\log y|)y^{-2\vartheta})$。异号用 [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9) 得 $|K_{2\theta_f}(y)|\le K_{2\vartheta}(y)\ll y^{-2\vartheta}$，最后一步在积分中用 $\cosh t\ge e^t/2$。这包括趋于零的参数。对 $Z_*>1$ 只需有界性，可用 [Pascadi 引理 D](https://arxiv.org/html/2404.04239#S3) 或同一引理 2.5。每档所需导数到二阶为止，故可用在后面的 Fourier 分离上。合计并预先缩小 $\epsilon$ 即得 (2)。

## 3. 完整周期与不使用谱界的部分

取非负、积分为一的光滑函数 $\rho$ 支于 $[-1/4,1/4]$，且 $|\widehat\rho(t)|\ll\exp(-c_0\sqrt{|t|})$。可将独立区间 $[-1/(10j^2),1/(10j^2)]$ 上均匀分布的随机变量从 $j=1$ 起求和，其级数绝对收敛，特征函数为相应 sinc 函数的乘积。当 $j\le c_1\sqrt{|t|}$ 且 $c_1$ 足够小时，每个因子模长至多 $1/2$。Fourier 反演即得光滑密度。取 $\psi=\mathbf1_{[3/4,9/4]}*\rho$。这也说明无须以 $A^\epsilon$ 放大第一轮的频率上限。

在 (1) 中对每个 $l$ 展开平方，记 $k_i=b_i j_{0,i}$，$\delta=(k_1,k_2)$，$d=l\delta$，$q_i=l k_i$，$\mathcal L=[q_1,q_2]$。若 $(p_i,q_i)>1$，该列中心和真同余都为零。否则在一个完整周期内的平均值为
$$
 \frac{1}{\mathcal L}
       \left(\mathbf1_{p_1\equiv p_2\bmod d}-\frac1{\varphi(d)}\right).
                                                                    \tag{5}
$$
两份真同余的相容性因 $(x,q_1q_2)=1$ 而等同于 $d\mid p_1-p_2$。相容时解类唯一。真与中心的无符号均值为 $\varphi(\mathcal L)/(\mathcal L\varphi(q_1)\varphi(q_2))$，因为单位类从 $\mathcal L$ 到 $q_1$ 的映射满射且每个纤维等大。中心与真、两个中心也各给同一均值，用 $\varphi(\mathcal L)\varphi(d)=\varphi(q_1)\varphi(q_2)$ 即得 (5)。含至少一个中心的三项以均值乘 $M\widehat\psi(0)$ 替换，把单位条件展开为除数和，每个相容的进程有 $O_\psi(1)$ 的误差。计入 $1/\varphi(q_i)\ll A^{o(1)}/(PBJ)$ 后总量为 $O(A^{o(1)}N^2 BJ)$。除以 $MN^2/P$ 至多 $A^{o(1)}BF/M\le A^{-.30}$，因为 $N\ll A^{.1276}$，$F\ll A^{1/16}/g$。真乘积减真均值单独处理。

**小公因子均值。** 取 $\Delta=L^{C_2}$，$C_2$ 稍后固定。$d\le Q_0=2P\Delta$ 时 $Q_0<N/2$ 对所有充分大 $A$ 成立。令 $V_d$ 为 $p$ 列在模 $d$ 的单位类上计数减平均的平方和。对每个固定 $H_0>0$ 有
$$
 \sum_{d\le Q_0}V_d\ll_{H_0,C_2} N^2 L^{-H_0}.                     \tag{6}
$$
$P=1$ 的第一组有 $\log N\gg\sqrt L$，$d$ 不超过 $\log N$ 的固定幂。应用 [Siegel–Walfisz 定理](https://kskedlaya.org/ant/chapter-11.html) 的任意对数幂版本到各个端点，去掉 $p\mid A$ 至多影响 $O(L)$ 个标签。第二组有 $\log N\asymp L,\ Q_0/N\ll A^{-.0014}$。由特征正交，按非主特征的本原导子 $h>1$ 分组。$p>Q_0$ 意味着没有诱导误差。对固定原始特征，权
$$
 \sum_{\substack{d\le Q_0\\ h\mid d}}\!1/\varphi(d)\ll L^2/\varphi(h)
$$
由 $\varphi(hj)\ge\varphi(h)\varphi(j)$ 和 $j/\varphi(j)\le\tau(j)$ 得到。对 $h\le L^{C_3}$ 用上述端点估计。其余 $h\asymp R$ 用 [Bombieri–Davenport 乘性大筛](https://kskedlaya.org/ant/chap-largesieve2.html) 对真实 $p$ 列得 $\ll L^2(N^2/R+NR)$，取 $C_3$ 足够大便得 (6)。

固定 $l,\delta,k_1,k_2$，再删 $p_i\mid k_i$ 的至多 $O(L)$ 项，各中心化向量与原向量的二范数差至多 $O(L)$。故 (5) 在两列 $p$ 上的和的绝对值至多 $O((V_d+L^2)/\mathcal L)$。每个 $k_i$ 至多来自一个 $(b_i,j_{0,i})$，因为 $b_i$ 是远大于 $J$ 的素数。又 $\sum_{(k_1,k_2)=\delta}1/\mathcal L\ll1/(l\delta)$，由每列至多 $O(BJ/\delta)$ 个倍数即得。对每个 $\delta$ 应用 $l\mapsto l\delta$ 的单射和 (6)，再对 $\delta\le\Delta$ 求和。$O(L^2)$ 的误差只需 $P/N^2$ 节省，其他项可在 $C_2$ 固定后选择 $H_0$。这给出 (1) 所需的小公因子均值界。

**大公因子和 $p_1=p_2$。** 对 $\delta>\Delta$，直接用 $O(N^2/d+N)$ 个相容对，中心项用 $N^2/\varphi(d)$。这里不能用 $A^\epsilon$ 代替 $d/\varphi(d)$。由 $d/\varphi(d)\le\tau(l)\tau(\delta)$ 和 $\sum_{j>Y}\tau(j)/j^2\ll (1+\log(2Y))/Y$，乘 $M$ 后的总量为
$$
 \ll L^{O(1)}\left(\frac{MN^2}{P\Delta}+MN\right).                 \tag{7}
$$
真乘积也满足 (7)。写 $X_i=|x-p_i m|$，因 $p_i\nmid A$ 均非零。固定 $m,p_1,p_2$，从 $X_i$ 的除数选 $k_i$，给定 $l,\delta$ 的可能标签数至多 $\tau(X_1)^2+\tau(X_2)^2$。对第一项先固定 $p_1,m$，从 $X_1$ 的除数选 $l,\delta$，余下 $p_2\equiv p_1\bmod l\delta$ 至多 $O(1+N/(P\Delta))$ 种。$\sum_{p_1,m}\tau(X_1)^4\ll MN L^{O(1)}$，因为 $p_1m$ 的重数至多 $\tau(p_1m)$，$0<X_1\ll MN L^c$，再用 Cauchy 和固定阶除数矩。另一项对称。这里及下文所用矩界 $\sum_{n\le y}\tau(n)^j\ll_j y(1+\log(2y))^{2^j}$ 可由 [CentreMoment.lean 的 `tau_harm`](major_bridge/CentreMoment.lean) 直接得到。

在剩下的小 $\delta$ 的真乘积减真均值中，$p_1=p_2$ 两部分分开估计。真乘积按 $l,k_1,k_2\mid X_1$ 和同一固定阶矩总共只费 $MN L^{O(1)}$。真均值由前面的 $1/(l\delta)$ 界得到同样结果。以上 (7) 中的幂次由固定除数矩和 $c$ 决定，可先取 $C_2$ 压过它们和 $D$。$P/N$ 在两组都小于任何固定负对数幂。到此只剩 $\delta\le\Delta$、$p_1\ne p_2$ 的非零频率。

## 4. 第一次 Poisson 与第二次平方

固定 $\delta\le\Delta$。由 $b_i>2J,\Delta$，有 $\delta\mid j_{0,i}$ 且 $b_1\ne b_2$。置
$$
 j_i=j_{0,i}/\delta,\quad u_i=b_i j_i,\quad
 f=(p_1-p_2)/(l\delta),\quad R=p_2j_1,\quad S=p_1j_2,\quad X'=RS .
$$
只计 $f$ 为非零整数。两列单位条件和精确公因子条件等价于 $(Rb_1,Sb_2)=1$、$(p_1p_2,l\delta)=1$。写 $p_i m=x+l\delta u_i z_i$，则
$$
        p_2 u_1 z_1-x f=p_1 u_2 z_2 .
$$
因此 $z_1\equiv x f\overline{Rb_1}\pmod{S b_2}$，并且此剩余类的任何代表使 $m=(x+l\delta u_1 z_1)/p_1$ 为整数。后一点由方程乘 $l\delta$ 再模 $p_1$，利用 $p_1\ne p_2$ 验证。以 $\widehat\psi(y)=\int\psi(t)e(-yt)\,dt$ 记 Fourier 变换。因 $\mathcal L=l\delta u_1u_2$，第一轮 Poisson 的非零项为
$$
 \frac{M}{\mathcal L}\widehat\psi(hM/\mathcal L)
      e\left(\frac{x h}{p_1\mathcal L}\right)
      e\left(\frac{x f h\,\overline{Rb_1}}{S b_2}\right),\quad h\ne0. \tag{8}
$$
第一项实相位来自 $m/\mathcal L=x/(p_1\mathcal L)+z_1/(p_1u_2)$。

定义
$$
 E=B^2/A,\qquad H=L^4 P B^2 J^2/M,\qquad
 T=NJ,\quad Z=(NJ/\delta)^2,\quad Y=NH/P,\quad K_0=YZ .
$$
由 $\widehat\psi$ 的衰减，$|h|>H$ 的尾项合计 $O(A^{-10})$，若 $H<1$ 就结束。注意
$$
 H\asymp_{\log} g E T F,\quad Y/Z\ll L^{O(1)}g E,\quad
 K_0\ll L^{O(1)}g E T^4,\quad T\ll A^{.1276}.                       \tag{9}
$$
$\asymp_{\log}$ 表示两个方向允许固定的对数幂。最后一式的第一组用 $.064+1/16=.1265$，第二组直接用上端。因为 $xH/(N\mathcal L)\ll L^{O(1)}$，在 $(b_1/B,b_2/B)$ 上对最后一个逆元相位之外的光滑因子作两次 Abel 分部求和，仅损固定对数幂。具体地，把每个内标签对应的光滑函数用矩形前缀指示和边界值、混合导数的积分表示。每个积分点所有标签共用两个前缀，提出 $M/(PB^2J^2)$ 后各内系数至多 $L^{O(1)}$。素数指示和对数仍在 $b_1,b_2$ 的外权。

给所有有关的素数独立等概率染红、蓝。保留 $R$ 的素因子全红、$S$ 的素因子全蓝的标签，乘 $2^{\omega(R)+\omega(S)}$ 再平均恰恢复 $(R,S)=1$。固定染色，在 $b_1,b_2$ 两列上作 Cauchy。原素数对满足 $(Rb_1,Sb_2)=1$，所以内和可先显式保留此条件，再在非负平方外把两列放宽成所有整数，以固定光滑非负 $w_1,w_2$ 控制，支于正轴的常数倍区间。

平方后两份标签记为下标 $i=1,2$，各有 $R_i,S_i,f_i,h_i$ 等。令
$$
 r=R_1R_2,\quad s=S_1S_2,\quad X_i'=R_i S_i,\qquad
 y=f_1h_1X'_2-f_2h_2X'_1.
$$
染色给 $(R_i,S_j)=1$ 对任意 $i,j$ 成立，故 $(r,s)=1$，原来的 $p,u$ 限制给 $(rs,x)=1$。改记两列放宽后的变量为 $k,t$。两份限制的交集就是 $(r k,s t)=1$。若 $b'$ 是 $rk$ 模 $st$ 的逆元，则 $R_2 b'$ 是 $R_1k$ 模 $S_1t$ 的逆元，另一个同理，无须同色两因子互素。两相位之差正好合并为下面的和
$$
 \mathcal W=\sum_{\text{两份标签}} a_1\overline{a_2}
  \sum_{(rk,st)=1} w_1(k/B) w_2(t/B)\,
           e\left(\frac{x y\,\overline{r k}}{s t}\right).             \tag{10}
$$
$a_i$ 是放宽前的内权，包含染色乘数。固定积分点和染色，这个量是非负平方和。相应于 (1) 的上界为
$L^{O(1)} M B\sqrt{\mathcal W}/(P B^2J^2)$，所以只需
$$
 \mathcal W\ll_{D_1} \mathcal D_0 L^{-D_1},
       \qquad \mathcal D_0=B^2 T^4,                                  \tag{11}
$$
对任意固定 $D_1$ 一致成立。这里 $T^4=N^4 J^4$，未因共用一个 $l$ 而额外收缩归一化。

## 5. $y=0$ 的一致估计

这一步保留最短 $N$，不损失一般的 $A^\epsilon$。对一份非频率标签写 $G=(|f|,X')$，$a=f/G,\ v=X'/G$，则 $(a,v)=1$。因 $p_1\ne p_2$ 且 $l\delta f=p_1-p_2$，两枚素数均不整除 $f$，故 $p_1p_2\mid v$。固定 $v$，先从其除数取 $p_1,p_2$，再从 $p_1-p_2$ 的除数取 $l$，确定 $f$，再取 $G\mid f$。$l,G$ 两步总损失 $O_\epsilon(N^\epsilon)$。由 $j_1j_2=vG/(p_1p_2)$，分解数至多 $\tau(v)\tau(G)$，染色乘数至多 $\tau(X')\le\tau(v)\tau(G)$。故固定分母的非频率标签绝对权和
$$
 \ll_\epsilon L^{O(1)} N^\epsilon \tau(v)^4
$$
成立，这里对每个 $N$ 的小幂预先作了分配。两份约分后分母为 $v_1,v_2$ 时，$y=0$ 表示 $a_1 h_1 v_2=a_2 h_2 v_1$。于是 $v_1/(v_1,v_2)\mid h_1$ 且 $v_2/(v_1,v_2)\mid h_2$。一个非零频率唯一确定另一个，故频率对数至多 $2H(v_1,v_2)/\max(v_1,v_2)$，此处 $(v_1,v_2)$ 表示最大公因数。

分离 $d'=(v_1,v_2)$ 后，固定 $d'$ 按 $\max(v_1/d',v_2/d')$ 的倍区间求和。用 $\tau(d'u)\le\tau(d')\tau(u)$ 得
$$
 \sum_{v_1,v_2\ll T^2}
 \tau(v_1)^4\tau(v_2)^4\frac{(v_1,v_2)}{\max(v_1,v_2)}
  \ll L^{O(1)} T^2\sum_{d'\ll T^2}\frac{\tau(d')^8}{d'}
  \ll T^2 L^{O(1)} .
$$
因此零差部分 $\mathcal W_0$ 满足
$$
 \frac{|\mathcal W_0|}{\mathcal D_0}
 \ll_\epsilon L^{O(1)}N^\epsilon H/T^2
 \ll_\epsilon L^{O(1)} N^\epsilon gP/N .                           \tag{12}
$$
取 $\epsilon=1/1000$。第一组 $g\le\exp(C(\log L)^2)\le N^{1/8}$，且 $\log N\gg\sqrt L$。第二组 $gP\ll A^{1/16}$，$N\gg A^{.064}$，幂指数至多 $-359/250000$。两组均给出 (11) 所需的任意固定负对数幂。

## 6. 非零差值的重数和谱合计

现在有固定幂次余量，$g,\Delta$ 可以放入 $A^{o(1)}$。对 $y\ne0$，按 $r,s,y$ 合并 (10) 的系数为 $c_{r,s,y}$。有 $r,s,X'_i\asymp Z$，$|y|\ll K_0$。分正负号及 $|y|\asymp K\ge1/2$。断言
$$
 \sum_{r,s}\sum_{|y|\asymp K}|c_{r,s,y}|^2
      \ll A^{o(1)} (H Z)^2 (H^{-1}+K/K_0).                         \tag{13}
$$
给定 $r,s$，从 $rs=X'_1X'_2$ 拆回所有非频率标签只费 $A^{o(1)}$，因 $l\mid p_1-p_2\ne0$。故可先对这些标签用 Cauchy。现在固定两份非频率标签。对给定 $y$，把 $f_i h_i$ 视为区间 $[-O(Y),O(Y)]$ 的整数。记 $d'=(X'_1,X'_2)$，线性方程的步长给至多 $O(1+Yd'/Z)$ 个解，每个各自唯一决定频率。对所有 $|y|\asymp K$ 的**合计**解数至多 $O(H(1+K/(|f_2|Z)))$，因为固定 $h_1$ 后 $h_2$ 落在至多两个长度 $O(K/(|f_2|Z))$ 的区间。用最大解数乘合计解数。先固定第二份，对第一份求和
$$
 \sum_{X'_1\ll Z} (1+Y(X'_1,X'_2)/Z)
           \ll Z+Y\tau(X'_2)\ll A^{o(1)} Z,
$$
因为 (9) 和 $E\ll1$。再对第二份求和，非频率标签数 $\ll A^{o(1)}Z$，且
$$
 \sum\frac1{|f_2|}
   \ll A^{o(1)}(J/\delta)^2 P\delta
     \sum_{\substack{p_1,p_2\asymp N\\p_1\ne p_2}}
                      \frac1{|p_1-p_2|}
   \ll A^{o(1)}ZP/N .
$$
这一步只用整数差的调和和与 $l$ 的除数界。代入 $K_0=NHZ/P$ 即得 (13)。

固定 $r,s,y$，对 (10) 中的 $k$ 作第二次 Poisson 得
$$
  \sum_{(t,r)=1} w_2(t/B)\frac B{st}
  \sum_{j\in\mathbb Z}\widehat w_1(j B/(st)) S(xy\bar r,j;st).
$$
对 $j=0$，Ramanujan 和的绝对值至多 $(xy,st)\le s(xy,t)$，由 $\sum_{t\asymp B}(xy,t)/t\ll\tau(|xy|)$，每对标签只费 $O(A^{o(1)}B)$。合计除以 $\mathcal D_0$ 为 $O(A^{o(1)}H^2/B)$，指数至多 $2(.1276+1/16)-111/256<- .053$，可忽略。

对 $j\ne0$ 分符号及 $|j|\asymp D'\ll A^\xi s$，$\xi>0$ 取足够小的固定数。较长尾部由 $w_1$ 的快速衰减压到任意负幂。若 $y<0$，将两个 Kloosterman 指标同时取反。提出 $B\sqrt r$ 后，模数的分母正是 (2) 的 $s\sqrt r\,t$。令
$$
  Z_*=\frac{4\pi\sqrt{x K D'}}{s\sqrt r B}
        \asymp_{\log} \sqrt{\frac K{K_0}\frac{D'}s}.
$$
其中 $xK_0/(sr B^2)\asymp_{\log}1$，由 $x\asymp_{\log}MN$ 和各尺度定义直接计算。为明确应用 (2) 时的分离，置 $a=|j|/D'$、$v=|y|/K$、$z=4\pi\sqrt{x|yj|}/(s\sqrt r\,t Z_*)$，则 $t/B=\sqrt{av}/z$。光滑因子成为
$$
  w_2(\sqrt{av}/z)\,\widehat w_1\left(\pm(D'/s)z\sqrt{a/v}\right).
$$
在 $a,v$ 变量上补固定光滑截断，支于 $[1/2,3]$ 并在 $[1,2]$ 等于一，故 $z$ 也在固定紧区间。关于 $a,v$ 的任意固定阶导数及其再关于 $z$ 的前两阶导数一致有界，因 $w_1$ 光滑紧支。对 $a,v$ 作 Fourier 反演后，系数连同两阶 $z$ 导数有可积包络，$a,v$ 的指数相位可各自并入 (2) 的序列。这一步保留原硬分段且没有把相互依赖的权分开取绝对值。

因 $(D')^2/(rs)\ll A^{2\xi}$，$K/(rs)\ll A^{o(1)}$，对固定 $r,s,D',K$ 由 (2) 得上界
$$
 A^{O(\xi)+o(1)}B\sqrt{rD'}\, A^{\vartheta/2}
     (1+\sqrt A/T^4)^{1/4}
     \left(1+\left(\frac{K_0 s}{K D'}\right)^\vartheta\right)
       \|c_{r,s,\cdot}\|_{2,K}.
$$
因 $\vartheta<1/2$，$D'$ 可用 $s$ 代替并计入 $A^{O(\xi)}$。对 $O(Z^2)$ 对 $(r,s)$ 用 Cauchy 和 (13)，同时用
$(1+(K_0/K)^{2\vartheta})(H^{-1}+K/K_0)\ll1+K_0^{2\vartheta}/H$。合计所有倍区间后，非零部分满足
$$
 \begin{aligned}
 \frac{|\mathcal W_*|^2}{\mathcal D_0^2}
 &\ll A^{\vartheta+O(\xi)+o(1)}(1+\sqrt A/T^4)^{1/2}
                \frac{T^4 H^2}{B^2}(1+K_0^{2\vartheta}/H)\\
 &\ll A^{-1+\vartheta+O(\xi)+o(1)} T^6 F^2(1+\sqrt A/T^4)^{1/2}
      \left(E+ E^{2\vartheta}T^{8\vartheta-1}/F\right).             \tag{14}
 \end{aligned}
$$
第一行平方前的 $T$ 次数来自 $B\sqrt{rs}\cdot Z\cdot H Z$ 除以 $B^2 T^4$。第二行使用 $H\asymp_{\log}g E T F$，$K_0\ll L^{O(1)}g E T^4$。

写 $\nu=\log_A T,\ \eta=\log_A F,\ \pi=\log_A B$。在尺度常数引起的 $o(1)$ 外，$\nu\le319/2500,\ \eta\le1/16,\ \pi\le1/2$。两项的主指数分别为
$$
 \begin{aligned}
 -1+7/64+6\nu+2\eta+(1/4-2\nu)_++(2\pi-1)&\le -1/40000,\\
 -1+7/64+(5+8\cdot7/64)\nu+\eta+(1/4-2\nu)_++(7/32)(2\pi-1)&\le -7/100.
 \end{aligned}
$$
在 $\nu\le.127$ 时第一行可取 $-29/8000$。两行仅在 $1/8$ 处换斜率，左右斜率皆正。选定 $\xi$ 使 $O(\xi)$ 小于最窄余量的一半，然后取 $A$ 充分大，(14) 满足 (11)。结合 (12)、(7)、(6) 和 (5)，即得 (1)。

## 7. 回到原切口

取 $D=320,\ C=400$，$c$ 足以覆盖 313 第 5 节的 $MN$ 范围。上述 (1) 给出该节式 (5)。于是按该节书面推导，对 $S_A$ 和任意整数 $k$ 有
$$
 M_A(S_A,k)\ll A^2(1+\log(A+2))^{-53}.
$$
这就足以推出 `fixedTest`。同理，将短素数集合截成 $A^{.127}<p\le A^{.1276}$ 内任意区间，保持 $p\nmid A$，也有同一界。由 [311 式 (1)](311-exact-prime-windows.md) 及 [312 式 (3)](312-two-weighted-moments.md) 取 $j=0$，这一段对 $P^\circ$ 的贡献为 $O(A(1+\log(A+2))^{-25})$。得到**书面规约**
$$
  \mathrm{2bd154}\ \Longleftrightarrow\
   \left|\Re\sum_{1\le m\le A}\lambda_A(m)
        F_A(\{p\in T_A:p>A^{.1276}\};m,A)\right|=o(A)
     \quad\text{沿全体充分大偶数}.                                  \tag{15}
$$
这里 $T_A,\lambda_A,F_A$ 按 311 的原定义。$C^\circ$ 的消去依赖本篇 (1) 与 313 第 5 节的书面转换。$P^\circ$ 的其余部分仍待证。公式 (15) 不使用第 295–310 篇的进一步解析估计。

## 8. 局部复验

运行 `python -B -X utf8 collab/codex/check_314.py`。[程序](check_314.py) 以整数、有理数核对 45,700 个完整周期，其中 18,610 个有非单位列。对 18,674 个相容且不同素数的位置逐一检验 (8) 的相位，包括负差商和公因子重叠。另有 34,704 个合并相位、4,620 组约分分母及分子、19,348 个尖点共轭矩阵。[UniformShort.lean](UniformShort.lean) 的 11 条局部引理在锁定的 Lean 4.36.0 及 Mathlib 下复编通过，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound`。这些引理只涉及局部同余、有限不等式和幂次余量，未核验 (1)、(2)、(15) 的无穷量词。
