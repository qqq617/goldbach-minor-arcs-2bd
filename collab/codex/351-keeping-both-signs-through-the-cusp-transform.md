# 让两种符号一起通过尖点变换

## 1. 想去掉的长度

在 [350 式 (5)–(9)](350-two-fourth-moments-for-the-six-prime-range.md) 中，$k=h_1s'-h_2s$，$|k|$ 的自然尺度是 $H S$。如果只用 $|k|\asymp K$ 的光滑截断，逐块作尖点变换，长度会多一个 $H S/K$。本篇证明一个适用于 Maaß 尖点谱的书面公式。若差值的两个符号在原式中都出现，并且归一化权跨过 $k=0$ 时光滑，就可以在它们上面做**一次**变换。输出长度使用 $H S$。$k=0$ 仍然不进入该公式。消去大指标时产生的 Hecke 除数仍须计费。

用 [283 第 3 节](283-voronoi-on-the-difference-of-two-frequencies.md) 的层 $Q$、平凡中心特征及归一化 Fourier 系数 $R_f(n)$，对 $n<0$ 取原来的负指标。$f$ 是 Maaß 尖点形式，可以是旧形式，谱参数 $\tau$ 为实数或纯虚数，$\rho=|\Im\tau|\le7/64$，$1+|\tau|\lesssim1$。本篇 $\lesssim$ 允许大参数 $A$ 的任意预定小幂，参与估计的尺度及其倒数至多为 $A$ 的固定幂。正合因子 $p\mid Q,\ (p,Q/p)=1$，$x$ 是模 $p$ 的单位，$p=1$ 时相位取 1。令
$$
       W_*=Q/p,\quad \mathscr C=p Q,\quad
           d\equiv\overline{x W_*}\bmod p,\qquad Y>0 .
$$
$W_{W_*}$ 为 283 式 (2) 的矩阵算子。$G$ 是**整条实轴**上的紧支光滑函数，支撑在固定紧区间，各固定阶导数 $\lesssim1$。设 $0<\Lambda\lesssim1,\ \epsilon=\pm1$，取
$$
 \begin{aligned}
  \mathcal J_\tau(z)
  &=\begin{cases}
   \dfrac{\pi i}{2\sinh(\pi\tau)}
          \big[J_{2i\tau}(4\pi\sqrt{z})-J_{-2i\tau}(4\pi\sqrt{z})\big],
                                   &z>0,\\
    2\cosh(\pi\tau)K_{2i\tau}(4\pi\sqrt{|z|}),&z<0,
    \end{cases}\\
  F(y)&=G(y)\mathcal J_\tau(\epsilon\Lambda y)\qquad (y\ne0).
 \end{aligned}                                                       \tag{1}
$$
$\tau=0$ 取连续极限。可在 $\Lambda$ 上另乘一个正紧区间的参数并对其光滑积分。所用相对常数取自 [Drappeau 式 (4.10)、(4.11) 及引理 4.5](https://arxiv.org/html/1504.05549v3#S4.SS1.SSS3)，取 $\kappa=0$，两种核同时除以 4。这样两边共同的谱前因子可在外部恢复。在该引理异号项中负指标属于第二尖点。这里及下文可先用 Kloosterman 和的 $S(-m,n;c)=S(m,-n;c)$，再利用两尖点的共同奇偶性把负号放到差值一侧。对正合因子尖点，反射 $z\mapsto-\bar z$ 对应的矩阵共轭只改变两个非对角元素的符号，仍为同一正合因子算子，故反射与它交换。每个谱空间可先选反射本征基。交换符号过程中两份奇偶因子相乘为 1。

断言有
$$
 \boxed{\displaystyle
 \sum_{n\ne0} R_f(n)\mathrm e_p(xn) F(n/Y)
   =\frac{Y}{\sqrt{\mathscr C}}\sum_{m\ne0}
       R_{f|W_{W_*}}(m)\mathrm e_p(-d m)
            \mathcal F_{\operatorname{sgn}m}(|m|Y/\mathscr C).}     \tag{2}
$$
对于每个固定 $D>1,\ i\ge0$，有
$$
     |(z\partial_z)^i\mathcal F_\pm(z)|
                \lesssim_{i,D}\Lambda^{-\rho}
                  \begin{cases}
                     z^{-\rho-\varepsilon}, &0<z\le1,\\
                     z^{-D}, &z\ge1 .
                  \end{cases}                                       \tag{3}
$$
$\varepsilon>0$ 可任意小。对 $\Lambda\partial_\Lambda$ 及 $G$ 中有一致导数界的辅助参数的任意固定次导数亦然。(2) 的新处是输入 $F$ 允许两种幂次奇性或对数奇性，单侧截去另一种符号后一般没有 (3) 的任意次远端衰减。

## 2. 符号如何控制极点

先取 $\tau\ne0$。由 [DLMF 10.27.4](https://dlmf.nist.gov/10.27.E4) 的 $K$ 与 $I$ 关系和 [10.2.2](https://dlmf.nist.gov/10.2.E2)、[10.25.2](https://dlmf.nist.gov/10.25.E2) 的级数，两个符号有同一个表达式
$$
 \begin{aligned}
       \mathcal J_\tau(z)&=\sum_{\nu=\pm1}|z|^{\nu i\tau}
                      \sum_{j\ge0} c_{\nu,j}(\tau)\,z^j,\\
       c_{\nu,j}(\tau)&=\frac{\nu\pi i}{2\sinh(\pi\tau)}
           \frac{(2\pi)^{2\nu i\tau}(-4\pi^2)^j}
                {j!\,\Gamma(1+j+2\nu i\tau)} .
 \end{aligned}                                                       \tag{4}
$$
关键是 $z^j$ 带符号。实际负侧的 $I$ 系数均使用正的 $(4\pi^2|z|)^j$。负侧常数来自 $2\cosh(\pi\tau)\pi/(2\sin(2\pi i\tau))=\pi/(2i\sinh(\pi\tau))$，乘 $I_{-2i\tau}-I_{2i\tau}$，恰与正侧的次序一致。$\tau\to0$ 时两个相反留数相消，每个 $j$ 给 $z^j$ 乘至多一次的 $\log|z|$ 多项式。

令 $\delta=0,1$，在 $y>0$ 上定义
$$
 F_\delta(y)=\tfrac12(F(y)+(-1)^\delta F(-y)),\qquad
       M_\delta(s)=\int_0^\infty F_\delta(y)y^s\frac{dy}y .
$$
先取 $\Re s>\rho$。将 (4) 与 $G$ 的有限 Taylor 展开相乘，$F_\delta$ 中只剩总次数 $j\equiv\delta\bmod2$。故 $M_\delta$ 可亚纯延拓，极点至多为
$$
             s=-\delta-2j\pm i\tau,\qquad j\ge0 .                  \tag{5}
$$
$\tau\ne0$ 时至多单极点，$\tau=0$ 至多二重。于是
$$
   \frac{M_\delta(s)}{\mathcal G_\delta(s)}\ \text{整},\qquad
   \mathcal G_\delta(s)=(2\pi)^{-s-\delta}2^{s+\delta-2}
            \Gamma\!\left(\frac{s+\delta+i\tau}2\right)
            \Gamma\!\left(\frac{s+\delta-i\tau}2\right).           \tag{6}
$$
若将 $F(y)$ 改成 $\mathbf1_{y>0}F(y)$，$\delta=1$ 也会看到次数 0 的项。例如 $G(0)=1$ 时 $s=\pm i\tau$ 通常就不是 (6) 中奇部 Gamma 因子的极点。

## 3. 竖线估计和无留数的移线

写 $D_y=y\partial_y$。给定固定竖带 $a\le\Re s\le b$，取 $N>|a|+3$，以
$$
  P_\delta(D_y)=
    \prod_{\substack{0\le j\le N\\ j\equiv\delta\bmod2}}
                        ((D_y-j)^2+\tau^2)
$$
作用于 $F_\delta$。它杀掉 (4) 和 $G$ 相乘后次数不超过 $N$ 的全部项，也杀掉重根的对数项。对每个固定 $i$，在 $0<y\le c/(1+\Lambda)$ 上
$$
 |D_y^i P_\delta(D_y)F_\delta(y)|
     \lesssim_i \Lambda^{-\rho}y^{N+1-\rho-2/\log A}.               \tag{7}
$$
这里 $c$ 是小的正常数。具体地，$|\tau|\ge1/\log A$ 时，由 Stirling 公式
$|\sinh(\pi\tau)\Gamma(1\pm2i\tau)|^{-1}\lesssim1$，再由递推式和 $|j\pm2i\tau|\ge j-2\rho$ 控制余级数。Taylor 余项用到 $G$ 的有限多个导数。$|\tau|<1/\log A$ 时将两支合起来，在 $|\tau|=2/\log A$ 上用同一界，取圆内最大模。相消使原点为可去奇点；$\Lambda^{\pm2/\log A}$ 有界。这也证明了固定次 $\Lambda\partial_\Lambda$ 导数的估计。

在支撑的其余部分，$\sqrt{\Lambda y}$ 下界为 $A^{-o(1)}$，上界为 $A^{o(1)}$。正支用 [DLMF 10.9.4](https://dlmf.nist.gov/10.9.E4) 的 Poisson 积分，$\Re(\pm2i\tau)>-1/2$，其 Gamma 倒数的指数增长与分母 $\sinh(\pi\tau)$ 抵消。负支用 [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9) 写成
$$
      K_{2i\tau}(u)=\tfrac12\int_{\mathbb R}
                   \exp(-u\cosh t+2i\tau t)\,dt .
$$
当 $\tau$ 为非零实数时将积分线平移
$i\operatorname{sgn}(\tau)(\pi/2-1/(2+|\tau|))$。有限矩形的两端按 $\exp(-c u\cosh t/(2+|\tau|))$ 衰减。由平移得到的 $e^{-\pi|\tau|+O(1)}$ 抵消外面的 $\cosh(\pi\tau)$。对 $u\partial_u$ 的任意固定次导数，剩下至多是 $1+|\tau|+u+1/u$ 的固定幂。纯虚 $\tau$ 直接用原线，近零情形也可沿用前一段圆周。于是这部分所有所需导数 $\lesssim1$。

因而 $P_\delta(-s)M_\delta(s)$ 是 $P_\delta(D_y)F_\delta$ 的 Mellin 积分，在该竖带上可任意多次分部积分。距 (5) 至少一个固定正数的线有
$$
         M_\delta(\sigma+it)\lesssim_{a,b,D}
                  \Lambda^{-\rho}(1+|t|)^{-D}                       \tag{8}
$$
对任意固定 $D$ 成立。也可以把固定距离换为 $\gg1/\log A$。这一步只在有限竖带内使用，无须给整个复平面上统一的阶。

令
$$
  Z_\delta(s)=\sum_{n>0}
     (R_f(n)\mathrm e_p(xn)+(-1)^\delta R_f(-n)\mathrm e_p(-xn))n^{-s}.
$$
用 [283 式 (2)–(5)](283-voronoi-on-the-difference-of-two-frequencies.md) 的竖线换元，在此只需 $p$ 为正合因子，得到
$$
 \mathcal G_\delta(s) Z_\delta(s)=(-1)^\delta
          \mathscr C^{1/2-s}\mathcal G_\delta(1-s) Z'_\delta(1-s).  \tag{9}
$$
撇号表示将 $f,x$ 换为 $f|W_{W_*},-d$。两端都是尖点，故左端是整函数。在 (2) 左边先取绝对收敛线，其 Mellin 被积函数是
$Y^s\sum_\delta M_\delta(s)Z_\delta(s)$，没有额外的 $1/2$。由 (6) 及 (9) 它是整函数。移线到任意充分靠左的负半整数。水平边趋零由 (8) 及 $Z_\delta$ 在固定竖带上的多项式增长给出，后者逐个形式由 283 第 3 节的 Phragmén–Lindelöf 论证得到。**在 $\tau=0$ 时，(6) 在相同位置除去了两个 Gamma 极点的阶数，故也无留数。**

代入 (9)，换 $w=1-s$，展开绝对收敛的对偶级数，即得 (2)，其中
$$
 \mathcal F_\omega(z)=\sum_{\delta=0,1}(-\omega)^\delta\,
       \frac1{2\pi i}\int_{\Re w=b_0} M_\delta(1-w)
                \frac{\mathcal G_\delta(w)}{\mathcal G_\delta(1-w)}
                  z^{-w}\,dw,\qquad \omega=\pm1 .                 \tag{10}
$$
(6) 使 (10) 在 $\Re w>\rho$ 没有极点。$z\ge1$ 时用足够大的正半整数，$z\le1$ 时取 $\Re w=\rho+\varepsilon$，可设 $\varepsilon<1/8$。两线上的 Gamma 比均由 Stirling 费用至多 $(1+|t|+|\tau|)^{O_{b_0,\varepsilon}(1)}$，分子分母的指数因子相消。配合 (8)，也允许乘固定次 $w$ 幂，得到 (3)。这里的尖点假设不能直接放宽到有常数项的连续谱。

## 4. 恢复差值变量

具体说明如何用于 350 式 (4) 中 $m_0=1$ 的项。固定 $j$ 的符号及 $|j|\asymp J_1$，$v_0\mid A$ 为 350 式 (5) 之前的 Hecke 除数。保留原来的两个 $h_i$ **在实轴上的**光滑帽 $\psi_i(h_i/H)$，如 [284 第 4 节](284-the-balanced-three-prime-window.md)。截断和分离权时先在含零的实区间展开，然后从和式中去掉 $h_i=0$。所需 $h_i$ 的符号均来自同一 Poisson 式，无需按正负号各作一次分部求和。$k=0$、$j=0$ 两项已在几何侧另估。

对每个 $k\ne0$ 使用两尖点公式。先去掉高谱尾，这部分可按 350 第 3 节分 $|k|$ 大小及符号，截在同一高度。对保留的 Maaß 尖点谱，把谱积分变量从 $4\pi\sqrt{A|kj|}/(cW\sqrt{Z_1})$ 换回 $c/N$，微分的绝对值为 $dc/c$。冻结 $c/N$ 这个实变量，剩余的 $w_1$、$\widehat w_2$ 及加性相位与 $k$ 无关。由 (1) 及共同奇偶性，$k=v_0 n$ 一侧的谱核恰用
$$
       Y=\frac{SH}{v_0},\qquad
       \Lambda=\frac{A SH |j|}{c^2W^2 Z_1}
                   \asymp_{\log}\frac G F\frac{J_1}{J_*},
              \qquad \epsilon=\operatorname{sgn}j .                \tag{11}
$$
$j<0$ 时若用 $R_f(-n)$，可另提一个共同的奇偶因子。若此侧带共轭，可用 $\overline{f(-\bar z)}$。层外 Hecke 展开在 $n$ 的两个符号上有相同系数。此处先保留符号相加，再取旧空间的范数。

只在这个谱和上添回 $h_1 h_2=0,\ k\ne0$，两条轴的费用须另给。不带 $|k|$ 的截断时，对 $n\ne0$ 有
$$
 \begin{aligned}
 \sum_{h_1 s'-h_2 s=v_0 n}\psi_1(h_1/H)\psi_2(h_2/H)
    &=\frac Hs\sum_{\ell\in\mathbb Z}
        \mathrm e_s(\ell v_0\overline{s'}n)\,
                    G_{\ell/R_0}(n/Y),\\
 G_u(y)&=\int_{\mathbb R}
      \psi_1(t)\psi_2((s'/s)t-(S/s)y)\mathrm e(-uSt/s)\,dt ,
          \qquad R_0=S/H .
 \end{aligned}                                                       \tag{12}
$$
$G_u$ 支于固定实紧区间，任意固定阶导数对 $u$ 快速衰减。按 (3) 或原谱大筛可截到 $|\ell|\lesssim R_0$。设 $d_1=(\ell,s)$，约分后 $p=s/d_1,\ W_*=d_1s'$，$d\equiv\overline{d_1 v_0(\ell/d_1)}\bmod p$。因此 (2) 的对偶相位与 $s'$ 无关，且原列除以 $H$ 后，变换所得的长度及 $|m|\asymp T$ 上的系数上界分别为
$$
   \boxed{\displaystyle
       M_*/d_1,\qquad
       \lesssim\Lambda^{-\rho}\frac{\sqrt{S d_1}}{M_*}
                 \left(\frac{M_*}{d_1 T}\right)^\rho ,
           \qquad M_*=S R_0 v_0 .}                                \tag{13}
$$
这里 $T\lesssim M_*/d_1$，之外有任意次衰减。$\ell=0$ 时 $d_1=s$，相位为 1，仍用 (13)。与 350 式 (9) 相比，$\beta$ 只需取 $v_0$。在 $m/T,\ell/R_0,j/J_1$ 等归一化紧区间上 (3) 允许继续作共同 Fourier 分离，按绝对值提出谱相关的标量。$\ell/R_0$ 可保留为带符号的光滑变量，整数条件 $(\ell,s)=d_1$ 单列。这个结论依赖 (12) 两边都是同一实轴光滑帽，对只有一种符号的数据不作此断言。

## 5. 复验的范围

[check_351.py](check_351.py) 用 mpmath 1.3.0。从仓库根目录在装有该包的环境运行 `python -B -X utf8 collab/codex/check_351.py`。实际检验的 50 组 (1) 对 (4) 包含 $\tau=0,\ 10^{-19},\ .69,\ 8.2,\ 7i/64$ 以及两种符号。相对 $\max(1,|\text{参照值}|)$ 的最大误差小于 $7\cdot10^{-47}$。

另用实本原特征模 5 的偶例和模 3 的奇例。取 $p=1,\ Q=d_\chi^2$，使用 $L(s+i\tau,\chi)L(s-i\tau,\chi)$ 这个具有相同 Gamma 因子的整函数模型。其完成式根数为 1，故 (9) 的对应对偶系数取 $(-1)^\delta$ 乘原系数。取 $G(y)=(1+0.7y)e^{-y^2}$，它虽非紧支，但在无穷远连同全部导数快速衰减。原侧用 Bessel 函数和有限截断，另一侧由 (4) 逐项积分高斯函数得到 $M_\delta$，在 $\Re w=5/2$ 上用 Hurwitz zeta 计算对偶级数并求积。在 $\tau=0,.69,7i/64$ 的 6 例，最大归一化偏差小于 $7\cdot10^{-28}$。这项复验检查奇偶投影、Gamma 比及移线后的尺度，只使用算术模型，未用真实的 Maaß 尖点谱数据。数值阈值没有作为理论界使用。
