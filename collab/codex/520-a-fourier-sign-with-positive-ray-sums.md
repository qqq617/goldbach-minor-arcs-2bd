# 一个变换后反号、沿每个方向求和为正的径向权

## 1. 高斯函数的一次导数

用 [514](514-projective-poisson-summation-away-from-integral-slopes.md) 的二维 Fourier 变换及 $W^\perp$，以下把径向函数写成半径的函数。取
$$
    w(t)=(2\pi t^2-1)\exp(-\pi t^2),\qquad
                  p(t)=\sum_{n\ge1} w(nt),\quad t>0 .
$$
则
$$
              \boxed{\quad w^\perp=-w,\qquad p(t)>0 .\quad}         \tag{1}
$$
确实，$\exp(-\pi |x|^2)$ 在二维 Fourier 变换下不变，乘 $2\pi |x|^2$ 等于在频率上作用 $-\Delta/(2\pi)$。所得系数为 $2-2\pi|\xi|^2$，减去 1 即为 (1) 的反号，转直角仍不变。

当 $t\ge1/2$，$w(nt)>0$ 对所有正整数 $n$ 成立。当 $0<t<1/2$，将同一表达式限制在一条直线上，一维 Fourier 变换为 $-2\pi \xi^2\exp(-\pi\xi^2)$。因 $w(0)=-1$，一维 Poisson 给出
$$
       p(t)=\tfrac12-2\pi t^{-3}
                     \sum_{n\ge1} n^2\exp(-\pi n^2/t^2) .
$$
$t^{-3}\exp(-\pi n^2/t^2)$ 在 $(0,1/2]$ 递增，故所减项至多 $16\pi\sum_{n\ge1}n^2 e^{-12n}<1/100$。这也给 $p(0+)=1/2$，以及 $t\partial_t$ 的任意固定正次作用在 $p$ 上时在零点快速消失。大于 1 时 $p$ 和这些导数都快速衰减。

## 2. 给大半径留出可比较的尾

定义
$$
 \begin{aligned}
 W(t)&=\sum_{j\ge0}2^{-12j}
       \big(w(2^{-j}t)+2^{2j}w(2^j t)\big),\\
 P(t)&=\sum_{n\ge1}W(nt)
      =\sum_{j\ge0}2^{-12j}
       \big(p(2^{-j}t)+2^{2j}p(2^j t)\big).
 \end{aligned}
$$
有
$$
 \boxed{\quad W^\perp=-W,\quad P(t)\asymp(1+t)^{-12},\qquad
       |(t\partial_t)^i P(t)|\ll_i P(t)\quad (i=0,1,\ldots).\quad}    \tag{2}
$$
在二维中 $w(t/y)$ 的变换是 $-y^2w(yt)$，配对正好。$W$ 绝对值 $\ll(1+t)^{-12}$，分 $2^j\le t$ 和其补集用高斯衰减即得。交换两重求和可用 $\sum_{n\ge1}|w(nt)|\ll1/t$。$P$ 及导数的上界按同样分段，用第 1 节的 $p$ 及其导数界。下界在 $t\le1$ 时用 $j=0$，在 $t>1$ 时用 $j=\lceil\log_2 t\rceil$，此时 $2^{-j}t\in(1/2,1]$。选择这个尾是为了在尺度有小的相对变化时仍能用同一个正权控制余项。

## 3. 沿本原方向精确分组

令 $m$ 为至少含一枚素数的平方自由整数，$F$ 为 [514 第 2 节](514-projective-poisson-summation-away-from-integral-slopes.md) 中各素数的斜率零均值函数的乘积。设 $V>0,\ C>0$，写
$$
     D_m=\frac m{CV},\qquad
 R_B(c,x)=\frac{\sqrt{c^2+(x/V)^2}}{B},\qquad
 P_m(t)=\sum_{d\mid m}\mu(d)P(dt) .
$$
以下 $\sum^*$ 对 $c\ge1,\ x\in\mathbb Z,\ (c,x)=1$ 求和，含 $c=1$ 的每个方向。则
$$
 \boxed{\displaystyle
   \sum_{c,x}^* F(c,x)P_m(R_C(c,x))
      +\frac C{D_m}\sum_{c,x}^* F(c,x)P_m(R_{D_m}(c,x))=0 .}          \tag{3}
$$
先对第 2 节的每一对高斯权用 [514 式 (2)](514-projective-poisson-summation-away-from-integral-slopes.md)。两边整数格点和的绝对值和对 $j$ 都可求和，例如放大的矩形给 $O_{C,V,F}((1+2^j)^2)$，缩小的矩形计入系数后也是这个量级。由 (2) 得两个整平面和相加为零。$c=0$ 时 $F=0$，且 $F(-c,-x)=F(c,x)$。除以 2，按所有本原方向分组，用
$$
     F(nc,nx)=\mathbf1_{(n,m)=1}F(c,x)\qquad(n\ge1)
$$
及容斥即得 (3)。这里需区分 $P_m$ 与 $P$。若 $m$ 正好是四枚不同的 $\ge S$ 的素数之积，则
$$
             |P_m(t)-P(t)|\ll (1+S t)^{-12}.                       \tag{4}
$$
因非平凡除数至多 15 个，均至少 $S$。(3) 中两个正的 $P$ 权在等号同一边。仍须估 (4) 的费用，还须处理 $D_m$ 随四元组变化，两者都关系到能否使用第四矩的正性。

## 4. 复验

[程序](check_520.py) 比较 513 个半径的两种级数，核对 3,201 个半径的混合权及 24 组二维原权和配对权换长。有限截断下两种换长的最大绝对残差小于 $2\cdot10^{-15}$。[RadialFourierSignAndRays.lean](RadialFourierSignAndRays.lean) 的 8 条定理核系数、缩放、方向和及两次换长的局部代数。运行 `python -B -X utf8 collab/codex/check_520.py`。级数、正性和 Poisson 等式仍为书面证明。
