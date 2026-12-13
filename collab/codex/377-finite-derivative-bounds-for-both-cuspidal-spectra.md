# 两类尖点谱的差值变换及有限阶导数

## 1. 需要的估计

在 [351 式 (11)–(13)](351-keeping-both-signs-through-the-cusp-transform.md) 中取 $A$ 充分大、$L=\log(2A)$，尺度及其倒数均在 $A$ 的固定幂内。平凡中心特征，允许旧形式。这里补充两点，一是全纯谱的版本，二是对辅助变量只用固定幂、对小参数显式保留幂次。令 $\theta=7/64$，$\theta<\beta\le1/8$ 固定。采用 351 的
$$
   Y=SH/v_0,\quad R_0=S/H,\quad M_*=S R_0 v_0,\quad
   d_1=(\ell,s),\quad \gamma=d_1 T/M_*,\quad
   \Lambda=\frac{A SH |j|}{c^2 W^2 Z_1}.
$$
此处无共同标签，$Q=s t',\ s,t'\asymp S,\ |m|\asymp T$，$c\asymp N$ 是几何公式换回的实变量。$|j|\asymp J_1,\ J_*=G S$，$J_1/J_*\le L^{C_0}$，故
$$
         \Lambda\asymp_{\log}(G/F)(J_1/J_*),\qquad
                                      \Lambda\ll L^{C_1}.
$$
原谱带记为 $V\ge1$，例外谱置于 1。对 $\ell/R_0$ 在绝对值至多 2 及其外的倍区间分开，令 $U=1$ 或 $U\asymp|\ell|/R_0$。两个原 Poisson 帽 $\psi_i$ 支于固定紧区间，允许来自 Fourier 模式。给定固定导数阶数 $a$ 及 $D>1$，可取固定 $b,C$，使变换后的**第二列除以 $H$**，每个 $\ell,m$ 的系数在提出算术相位后，所需归一化导数至 $a$ 阶均
$$
 \boxed{\displaystyle
    \ll L^C (V U)^{-D}\prod_{i=1}^2\|\psi_i\|_{C^b}
           \frac{\sqrt{S d_1}}{M_*}\,(1+\Lambda^{-\theta})
            \begin{cases}
              \gamma^{-\beta},&\gamma\le1,\\
              \gamma^{-D},&\gamma\ge1 .
            \end{cases}}                                            \tag{1}
$$
导数取在 $j/J_1,\,m/T,\,\ell/(U R_0)$ 的固定紧区间。离散的 $d_1$ 已固定，在共用光滑权上求导。这里包含在 $c/N$ 上的光滑积分，核的任意固定次归一化导数可有固定对数幂。$|\ell|$ 和 $T$ 允许先截到所需的固定幂。$V^{-D}$ 来自该积分，不能在先对单点核取绝对值后再使用。

## 2. 两种 Mellin 核

**Maaß。** 取 351 式 (1) 和 (10)。对 $0<z\le1$ 将对偶积分线放在 $\Re w=\beta$。其到 $\mathcal G_\delta(w)$ 极点的距离至少为 $\beta-\theta$。$z\ge1$ 用 $D+1/4$ 或更靠右的正整数加 $1/4$，其中整数取大于 $D$。$1-w$ 的实部与 351 式 (5) 中的数均保持正距离。在这些线上，去掉 $z^{-w}$ 以后各所需被积函数的绝对积分至多
$$
       \ll (L V)^{C}(1+\Lambda^{-\theta})\|G_0\|_{C^b},              \tag{2}
$$
其中 $G_0(y)$ 是乘 Bessel 核的光滑实轴帽。确实，351 式 (7)–(8) 中只有有限的 Taylor 余项、Mellin 分部和 Gamma 比。$|\tau|<1/\log A$ 时用该文的圆周估计，损失至多对数幂，$\Lambda^{-2/\log A}$ 有界。其余实参数处用该文的积分表示及移线，只损 $1+|\tau|+\Lambda$ 的固定幂（小 $\Lambda y$ 由级数先处理）。Gamma 比中正负虚部配对，指数部分抵消。所需 $z\partial_z$ 导数仅在积分中插入固定次 $w$ 幂，$\Lambda\partial_\Lambda$ 同样只有固定阶损失。这证明 (2)，没有 $z^{-\epsilon}$ 或 $A^\epsilon$ 的隐含损失。

**全纯。** 由 [Drappeau 式 (4.9) 及引理 4.5](https://arxiv.org/html/1504.05549v3#S4.SS1.SSS3)，只有同号出现。若两指标均负可同时变号。设权为 $\kappa\ge2$，$j_0=\kappa-1$。按符号选取 $G_0(y)$ 或 $G_0(-y)$，记作 $G_+(y)$，在 $y>0$ 取
$$
     F(y)=G_+(y) J_{j_0}(4\pi\sqrt{\Lambda y}),\quad
     \mathcal G(w)=(2\pi)^{-w-j_0/2}\Gamma(w+j_0/2).
$$
正合因子矩阵的竖线换元见 [283 第 3 节](283-voronoi-on-the-difference-of-two-frequencies.md)，$p=s/d_1$。该处只需 $(p,Q/p)=1$。Mellin 变换 $\widehat F(w)$ 的可能极点均是 $-j_0/2-\mathbb Z_{\ge0}$ 上的单极点，因为整数阶 Bessel 级数是 $y^{j_0/2}$ 乘光滑函数。故 $\widehat F/\mathcal G$ 整。按该文式 (4)–(5)，变换只含正对偶指标，核为
$$
      \frac{i^\kappa}{2\pi i}
       \int_{(\sigma)}\widehat F(1-w)
             \frac{\mathcal G(w)}{\mathcal G(1-w)}z^{-w}\,dw .
$$
从初始绝对收敛线向左移动原变量时无留数。仍取上段两条对偶线，它们与半整数保持距离。

核对 (2) 的全纯版本。在 $4\pi\sqrt{\Lambda y}\le1$ 处用 [DLMF 10.2.2](https://dlmf.nist.gov/10.2.E2) 的幂级数。对有界的 $j_0$，如 351 用 $\prod_{i=0}^{N}(y\partial_y-j_0/2-i)$ 消去所需的有限阶项。在 $j_0/2$ 已超过所需移线距离加 2 时，原函数直接可积，有限阶导数由阶乘分母控制。在剩余部分用 [DLMF 10.9.2](https://dlmf.nist.gov/10.9.E2) 的整数阶积分，所需相对导数至多为 $1+\sqrt{\Lambda y}$ 的固定幂。Gamma 比用 Stirling，在 $j_0$ 大时两个 Gamma 的实部同时为正，模长之比至多为 $1+j_0+|\Im w|$ 的固定幂。于是 (2) 也适用于全纯谱。$G_+$ 在零点可以非零。

## 3. 先在几何积分中取谱高衰减

设 $z_0=c/N$，$x=4\pi\sqrt{\Lambda |y|}$。此处 $\Lambda$ 随 $z_0^{-2}$ 变化。写 $\epsilon=\operatorname{sgn}(j)$，故 $x^2\operatorname{sgn}(\epsilon y)=16\pi^2\epsilon\Lambda y$。对 $y\ne0$，351 的两支核都满足
$$
 \left((z_0\partial_{z_0})^2+16\pi^2\epsilon\Lambda y\right)
            \mathcal J_\tau(\epsilon\Lambda y)
               =-4\tau^2\mathcal J_\tau(\epsilon\Lambda y).
$$
全纯单侧同样成立，特征值为 $j_0^2$，在正半轴坐标中取 $\epsilon y>0$。在 $V$ 较大时，对 $dz_0/z_0$ 将括号内的算子分部到外帽上 $a_0$ 次，提出 $O(V^{-2a_0})$。$V$ 有界则不需要此步。原积分为紧支撑光滑权。得到的振幅为有限项之和，每项在 $y$ 中含带符号多项式 $y^j$，另有 $\Lambda^j$ 和帽的固定阶导数。特别地，**两支相接处没有产生 $|y|$ 的奇次幂**，所以在作 351 的奇偶投影前仍能用光滑实轴帽。分部时 $y$ 是原差值的归一化坐标。换回 $z_0$ 后再冻结它并做差值变换。

按 351 式 (12) 作剩余类 Poisson，任意固定阶的 $G_{\ell/R_0}$ 导数，包括 $\ell/(U R_0)$ 上的导数，由对原积分变量分部可得 $O(U^{-D})$ 乘两原帽的有限阶范数。分部得到的 $y^j$ 直接乘在这个帽上。应用 (2) 时 $V^C$ 的指数只取决于需要的 Mellin 线和输出导数数目，乘 $y^j$ 只影响输入帽范数。故可以随后取 $2a_0\ge D+C$，并增加对数损失的固定幂。由
$$
   \frac1s\,\frac Y{\sqrt{(s/d_1)Q}}\asymp\frac{\sqrt{S d_1}}{M_*},
            \qquad \frac{|m|Y}{(s/d_1)Q}\asymp\gamma
$$
得 (1)。Atkin–Lehner 标量及尖点系数按 351 提出，$i^\kappa$ 为单位。

## 4. 分离与尾部

在对偶列的三个归一化实变量上取共同紧矩形，补稍大的光滑帽，以固定周期展开。由 (1)，各模式的系数受该式右边乘任意指定次数的频率衰减控制，代价是选更大的 $a$。因此先规定 374 和 375 对列帽的有限阶要求及其谱高幂，随后选取衰减次数，再选原帽所需的阶数。$h_i/H$ 上的原始 Fourier 模式最后用 [284 第 4 节](284-the-balanced-three-prime-window.md) 的任意次衰减合计。所有实相位的大小及阶数固定后，所损的 $L$ 次数固定。

在 $V,U,\gamma$ 任一超过 $A^\delta$（任意事先指定的 $\delta>0$）的部分，可取任意负幂精度。先在原 $k$ 上按正负及长度分开，在同一高度截断原谱，按 350 的普通大筛及本节分部处理高谱尾。对低谱先合并两支再变换。$U,\gamma$ 大时用 (1) 和对偶列的普通大筛，后者只需尺度的固定幂。原谱高在这里尚有任意次衰减。于是双尾用足够大的 $D$ 合计。各次截断均在确定外层精度以后选内层的有限导数阶数。在非临界项若需要 351 原先的 $\gamma^{-\theta-\varepsilon}$，只须取 $\beta=\theta+\varepsilon$，$\varepsilon$ 任意固定且足够小。
