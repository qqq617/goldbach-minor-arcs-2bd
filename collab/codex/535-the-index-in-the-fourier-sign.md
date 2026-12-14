# 行列式格上的傅里叶反号

## 1. 精确的换长式

设 $\Lambda=B\mathbb Z^2\subset\mathbb Z^2$，基矩阵 $B$ 为整矩阵，$\det B=A>0$。取平方自由 $m>1,\ (m,A)=1$，取 [514 式 (1)](514-projective-poisson-summation-away-from-integral-slopes.md) 的 $F$，即对每个 $s\mid m$ 的素因子取有限域上的零均值函数 $b_s$，令
$$
 F(c,X)=\prod_{s\mid m}\mathbf1_{s\nmid c} b_s(X\bar c\bmod s).
$$
这里及此式内的乘积只过素因子。写 $R_T(c,X)=\sqrt{c^2+(X/V)^2}/T,\ V>0$，用 [520 第 2–3 节](520-a-fourier-sign-with-positive-ray-sums.md) 的 $W,P$ 和
$$
          P_m(r)=\sum_{a\mid m}\mu(a)P(ar).
$$
星号在这里指 $c>0$ 且 $B^{-1}(c,X)^{\mathsf T}$ 的两坐标互素。对 $C>0$ 置
$$
 \mathcal E_\Lambda(F,C)=\sum_{(c,X)\in\Lambda}^{*}
                                F(c,X)P_m(R_C(c,X)).
$$
则
$$
       \boxed{\displaystyle
       D_m=\frac{A m}{CV},\qquad
       \mathcal E_\Lambda(F,C)
                   +\frac C{D_m}\mathcal E_\Lambda(F,D_m)=0 .}     \tag{1}
$$
不要求 $A$ 平方自由。特别地，$\Lambda$ 可为 [534](534-the-unique-short-direction-in-the-first-box.md) 的任一 $\Lambda_Y$。两边都是同一个格上的点，也用同一个 $V$。

## 2. 有限和与实变换

令 $J(i,j)=(-j,i)$，用 $\mathrm e(x)=\exp(2\pi i x)$，实 Fourier 变换取负号。写 $f(k)=F(B k)$。因 $B$ 在模 $m$ 下可逆，对 $\ell\in\mathbb Z^2$ 有
$$
 \begin{aligned}
 \sum_{k\bmod m}f(k)\mathrm e_m((J\ell)\cdot k)
   &=\sum_{w\bmod m}F(w)\mathrm e_m((\bar A J B\ell)\cdot w)\\
   &=m F(\bar A B\ell)=m f(\ell).
 \end{aligned}                                                       \tag{2}
$$
首行由 $B^{\mathsf T} J B=A J$ 得，第二行用 514 式 (1) 及对单位数伸缩不变。$\bar A$ 只在此处表示模 $m$ 的逆。

先将 $W$ 换为 520 第 2 节中一对反号的高斯多项式，仍记 $W$。函数 $w\mapsto W(R_C(w))$ 的变换在频率 $B^{-\mathsf T}J\ell/m$ 处等于
$$
   -C^2 V\, W\!\left(
       \frac{C}{A m}\sqrt{(B\ell)_2^2+V^2(B\ell)_1^2}\right)
                   =-C^2 V\, W(R_{D_m}(B\ell)).
$$
这一次使用实数恒等式 $B^{-\mathsf T}J=J B/A$。按 $k\bmod m$ 在整数平面 Poisson，格体积和周期给前因子 $1/(A m^2)$，(2) 使总前因子为 $-C^2 V/(A m)=-C/D_m$。由正负对称可去掉一半，$c=0$ 的项都为零。沿每一条格内本原方向 $w$ 用
$$
                F(j w)=\mathbf1_{(j,m)=1}F(w),\qquad j\ge1 ,
$$
再容斥，得到 (1)。最后对 520 的权按 $2^{-12i}$ 合计。对固定格两种高斯伸缩的绝对和均为 $O_{B,C,V,m}(1+2^{2i})$，足以交换。这也给原来的 $W$ 及 $P_m$。若使用固定单项 $w(r)=(2\pi r^2-1)e^{-\pi r^2}$ 和相应的射线和 $p$，也有完全一样的等式。

## 3. 用于二次矩时两个不同的体积

在 534 的记号下取 $s\ne t$ 两枚右内素数，$F=z_s\overline{z_t}$，$m=st$。因帽上 $0<|j|\ll_{\log} H<S$，每个素数处斜率零均值，适用 (1)。复共轭只改变相应的 $b_t$。由 $N^2 S V\asymp_{\log} A F_0$，这里暂用 $F_0=N/P$ 表示 534 的差商尺度，有
$$
 \boxed{\begin{gathered}
    D_m/C\asymp_{\log} S/F_0,\qquad
    C^2 V/A\asymp_{\log} S F_0,\qquad
    D_m^2 V/A\asymp_{\log} S^3/F_0,\\
           (C/D_m)(D_m^2 V/A)=st .
 \end{gathered}}                                                     \tag{3}
$$
所以按对偶全体点数乘每点的对角量 $S H$，再乘回 $C/D_m$，得到每格 $S^3 H$ 量级。534 的充分目标却小于每格 $S^3$。需要的是对偶交叉项的**下界**，照搬 521 的非负平方吸收会损失整个 $H$。这里没有把随 $s,t$ 改变的 $D_m$ 直接换成一个共同尺度。

## 4. 复验

[程序](check_535.py) 用单项 $p$ 检验 28 组格上的 146,043 个方向，含歪斜的基和有平方因子的指数。数值截断下最大残差小于 $1.4\cdot10^{-15}$。若改用整数平面本原性，最大残差超过 6，若对偶长度漏掉 $A$，则超过 3。[TheIndexInTheFourierSign.lean](TheIndexInTheFourierSign.lean) 的 7 条局部定理核查矩阵、面积、两素数容斥及尺度恒等式。运行 `python -B -X utf8 collab/codex/check_535.py`。Poisson 换长为书面推导。
