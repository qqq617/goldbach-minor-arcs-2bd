# 最小左素数至 $A^{.13938}$

## 1. 格估计

沿用 [340 第 1 节](340-the-short-prime-and-the-upper-four-prime-range.md) 的分列格和整数端点。对每个充分大的偶数 $A$，令 $L=\log(2A)$。$p,b$ 为不整除 $A$ 的素数，
$$
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\qquad
 1\le e\le\lfloor A^{1/16}\rfloor,\qquad(e,A)=1,\quad
 D_{be}(pm)=\mathbf1_{be\mid A-pm}-\mathbf1_{(pm,be)=1}/\varphi(be).
$$
$m$ 和 $p$ 的尺度乘积与 $A$ 在固定对数幂内可比。$p$ 取子区间，$m$ 的权允许固定对数幂和除数幂包络，$b,e$ 的权为固定对数幂所界。$x,\pi,\eta$ 是 $p,b,e$ 以 $A$ 为底的指数，$q=\pi+\eta$。标记为原左乘积中的一枚时 $x$ 按 $\log(pm)$ 归一化，只差一致 $o(1)$。所有比较以原物理格的代表点进行。以下使用 [342](342-one-original-column-and-one-transformed-column.md) 及 [343 式 (1)](343-the-fourth-moment-with-a-common-divisor.md) 的书面估计。

在
$$
 \boxed{\begin{gathered}
 .13835\le x\le.14,\quad .545\le q\le .5625,\\
 6.5x+2\pi+1.5\eta\le1.99972,\qquad (97/14)x+\eta/2\le.99972
 \end{gathered}}                                                     \tag{1}
$$
对每个固定 $J>0$ 有
$$
         \sum_{p,m,b,e}\alpha_m\beta_b\lambda_e D_{be}(pm)
                            \ll_J A L^{-J}.                          \tag{2}
$$
因 $6.5(.13938)+1.5(.0625)=.99972$，且 $(97/14)(.13938)+.0625/2<.99972$，上段至少可达 $.13938$。在 $q\le.545,\ x\le.13938$ 时有 $6x+2q+7/96\le1.9992$，故 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 及 340 一起给出整个右窗的 $.1336\le x\le.13938$。例如 $x=.14,\ \pi=.5,\ \eta=.05$ 也满足本篇条件。

## 2. 准备与原层

按 [335 第 2–4 节](335-the-short-prime-through-13392.md) 的两次 Cauchy 和 340 第 2 节的修正，$N,B,P,M$ 分别为 $p,b,e,m$ 的尺度，取
$$
 S=N^2,\quad F=N/P,\quad H=L^4 P B^2/M,\quad R=S/H,\quad
 f=x-\eta,\quad h=x+\pi+q-1,\quad r=2x-h,\quad \theta=7/64.
$$
从 (1) 只用第一行便得
$$
 \begin{gathered}
 .045\le\eta\le.0625,\quad .4825\le\pi\le.5,\quad
 .07585\le f\le.095,\quad .16585\le h\le.2025,\quad
       x/2\le r\le x-.0275,\quad f\le r,\\
     2h-\pi\le-.095,\quad 2\theta(h+2x)-h\le-.069 .
 \end{gathered}                                                       \tag{3}
$$
因此辅助素数取足够大的固定对数幂尺度，$P L^{C_0}/N$ 与 $P B/M$ 仍有幂节省；完整周期、混合项、共同素数的删除、Poisson 分离及零差值如 335。零差值中相等乘积保留 $B^2/(A L^{C_0})$，附加的固定对数幂与 $C_0$ 无关。两份共有一枚或两枚左素数时在稀疏列用 $gK\lesssim FHS\lesssim S^2$，只对 $A$ 反演。记 $\gamma=\log_A G\in[0,f]$。两个相对指数分别满足
$$
 \begin{aligned}
 3x+q-1+\theta-x+(h-x)/2+\theta(f-\gamma)&\le-.0083,\\
 3x+q-1+\theta+\gamma-2x+h/2+\theta(f-\gamma)&\le-.0093.
 \end{aligned}
$$
四枚互异时，连续、全纯谱的指数 $3x+q-1+\theta f\le-.009$。上列各步只需 (3)，$R<N$ 的幂余量和相应的数值界。

余下取 340 第 3–4 节的 $D'=K_0/K,\ v,\ \beta=D'v,\ z=\log_A\beta,\ Y=K/v$，$K$ 为差值频率尺度，$v$ 为 Hecke 除数，$K_0\asymp_{\log} HS$。仍有 $b' J_1=J_0$，固定 $s=p_1p_2$ 后另一列 $t=p_3p_4$ 至多有 $\lesssim S/G$ 个真实位置。令
$$
 \Delta=2-2q-6x,\qquad y_*=8x-1-f=7x+\eta-1\ge.01345,\qquad
 z_*=\frac f2-(r-4x/7)_+ .
$$
按 340 式 (4)、(7) 的推导，待证的是下式在各尺度上省固定幂
$$
       A^{-\Delta}(F/G)^{2\theta}
          (D'/\min(D',S^4/(A F)))^{2\theta}\mathcal E .              \tag{4}
$$
其中 $\mathcal E=(G/S)\sum_t E_{s,t}$ 是 340 第 3 节规定的另一列归一化平方和。$Y\le S$ 时仍有 $\mathcal E\lesssim1/H$，用 $f+2\theta(h+2x)-h-\Delta\le-.054$ 即可。

## 3. 另一列的三个界

在 $Y>S$ 时保留 [334 第 3–4 节](334-two-auxiliary-primes-in-the-difference.md) 及 340 式 (5) 的两界
$$
       \mathcal E\lesssim 1/\beta+H/\beta^2,\qquad
       \mathcal E\lesssim G(1/\beta+R/N).                             \tag{5}
$$
这些界只用 $R/N$ 的固定幂节省、$H<S$ 的固定幂节省、$R^2/S\le R/N$ 及辅助素数至多固定对数幂。对于 $z\le z_*$，另有
$$
     \boxed{\displaystyle
       \mathcal E\lesssim \sqrt G\max\{1,R/S^{2/7}\}.}                \tag{6}
$$
事实上
$$
        .0061\le z_*\le x/2,\qquad r+z_*\le x-.012 .
$$
取 $X=R\beta$，满足 343 第 1 节全部长度要求。与 340 式 (6) 一样，在 $s,v$ 固定后把层升到 $a'st$，沿 334 式 (8)–(9) 对偶化。补轴及短块至多 $\lesssim1/\beta$，其余作用于 $S\lesssim T\lesssim S X$ 的逆元和，前因子 $\lesssim1/\beta$。模为 $a's/d'$，$d'\mid a'$，若 $d'=a'$ 则先对标签 $\ell=a'\ell_1$ 约分。逆元和的固定分子至多对数幂，$v$ 的改变至多对数幂，满足 343 对 $vR$ 的要求。这里 $s,t$ 各由两枚 $\asymp N$ 素数组成，逆元和的分母、权与 $t$ 无关。$j_1$ 指标长度 $\lesssim S$。因而以 343 式 (1) 取代 339 式 (2)，每块得
$$
       \frac1\beta\sqrt G\,\frac X R\max\{1,R/S^{2/7}\}.
$$
实际的 $t$ 投影无需再放宽。$X/R=\beta$ 便得 (6)。

## 4. 合计

由 (6)、$G\ll F,\ 2\theta<1/2$，在 $z\le z_*$ 有
$$
     (F/G)^{2\theta}\mathcal E\lesssim
       \sqrt F\max\{1,R/S^{2/7}\}\lesssim A^{f-z_*}.
$$
在 $z\ge z_*$ 用 (5) 中较小的界，代入 (4) 后所需的两个指数分别满足
$$
 \begin{aligned}
   2\theta(z-y_*)_+ + f-\max(z,z_*)-\Delta
        &\le-.00021875,\\
   2\theta(z-y_*)_+ + f+\min(r-x,h-2z)-\Delta
        &\le-.0003125 .                                             \tag{7}
 \end{aligned}
$$
第一行在 $z=z_*$ 达到最大。由
$$
 f-z_*-\Delta
 =\max\{6.5x+2\pi+1.5\eta-2,\ (97/14)x+\eta/2-1\}\le-.00028
$$
和 $f-\Delta=y_*+2\pi-1\le y_*$，额外的正部至多为节省量的 $7/32$。第二行在 $z=h-x/2$ 达到最大，有 $f+r-x-\Delta=7x-1$，$h-x/2-y_*\le1-6.5x$。由 $x\le.14$ 即得。此处 $Y>S$ 的 $\log_A D'\le z$，所以所有例外谱权已包含在 (7) 内。

先把小幂损失选在余量之下，零差值的对数精度及完整周期的大筛精度按 335 的次序选取，复原两个平方，得到 (2)。

## 5. 原余项

从 [341 式 (15)](341-two-right-factors-and-the-smallest-left-prime.md) 出发。保留真素数 $b$ 及原左素数的独立区间。对 $\mathcal V_6^{(341)}$ 的右列切分，先把单列权合成 $e$ 的权，留下的分解由 $e$ 唯一确定。$b$ 和 $e$ 的比较已在原物理格处理，若另有整数乘积端点则用 319 第 3 节的有限分离。$\mathcal H_4^{(340)}$ 取 340 第 5 节恢复后的原权与单位中心。对两个和再删去 $x\le.13938$ 以及 (1) 的整格，得到
$$
      I(A)=2\mathcal H_4^{(344)}(A)+
                    \mathcal V_6^{(344)}(A)/60+O(A L^{-1/2}).        \tag{8}
$$
左侧各枚素数均可标记为 (2) 的 $p$，故 $x$ 可取最小者。$\mathcal V_6^{(344)}$ 仍只有一枚大右素因子且 $\rho>.037$。 (8) 尚有两项没有控制到 $o(A)$。这里没有对 $A$ 作平均，亦没有将书面谱估计作为 Lean 公理。

## 6. 有限复核

根目录运行 `python -B -X utf8 collab/codex/check_344.py`。[脚本](check_344.py) 在 675 组中对 764,181 个三元组按两种次序计得 17,306,257 个有序碰撞对。核对了 202,422 组素数幂导子不等式、136,703 组局部整数权，其中 13,860 组同时有部分与正合因子。测试在对数自变量取高斯输入的 Mellin 核，比较 $\Re z=1/2,1/4$ 两条竖线，78 组归一化差的最大值小于 $7\cdot10^{-14}$。这是截断浮点检查，未以数值相等代替移线或衰减证明。

另核对 28,836 个换层尺度、4,292 个满足 (1) 的格和 30,032 个折点与内部点。脚本保留一组反例，用来排除低块直接取 $T_0=XS^{1/7}$ 会统一给出所需节省的推断。原推断需 $X^3 S^{1/7}\lesssim W$，大 $X$ 时可以失败。343 第 3 节已改为移动积分线，未使用这一条件。

[MixedInverse.lean](MixedInverse.lean)、[MixedShort.lean](MixedShort.lean) 在锁定的 Lean 4.36.0 与 Mathlib 上一共复编 17 条局部定理，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括连续实数尺度、局部导子指数、343 式 (10) 的小指标费用、旧形式缩放和本篇式 (7)。谱求和与 (8) 仍为书面推导。
