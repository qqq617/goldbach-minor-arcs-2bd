# 逐层的周期列第四矩

## 1. 结论

采用 [354](354-a-determinant-after-two-fourier-transforms.md) 的谱高、端点及任意小幂约定。设 $(g,Q)=(\lambda,g)=1$，$1\lesssim X\lesssim g\sqrt Q$，$F_1,F_2$ 为正半轴固定紧区间的光滑帽。置
$$
 c_N=\frac1X\sum_{ij=N}F_1(i/X)F_2(j/X)\mathrm e_g(\lambda(i+j)).
$$
本篇要证明的书面估计是
$$
 \boxed{\displaystyle
     \sum_{f\ {\text{Maaß 尖点}},\ {\rm level}\ Q}
           \left|\sum_N c_N R_f^{(Q)}(N)\right|^2
                  \lesssim 1+g^3 Q^{7/64-1/2} .}                    \tag{1}
$$
其中层 $Q$ 取平凡特征，包括旧形式，$R$ 采用 [355](355-averaging-the-translated-cusps.md) 的无穷远归一化。在 $g\lesssim Q^{1/8}$ 时得到 354 的 (T)。右边第二项实际上在 $g\lesssim Q^{25/192}$ 时仍可接受。只需 $g,Q$ 属于固定的幂尺度。以下不使用 $Q$ 平方自由。

由除数界 $\sum_N |c_N|^2\lesssim1$。$X\lesssim\sqrt Q$ 时可直接用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)，故以下 $g\ge2$。取 [005c 式 (1)](moments/005c-a-test-function-for-switching.md) 的正谱权。对角费用 $\lesssim1$，连续谱在同号平方和中非负，全纯变换为零。于是只需估计 354 式 (1) 的几何项。按 $c=Qv_{\rm out},\ v_{\rm out}\asymp Y,\ Z=X^2/(QY)$ 分块，$Z\gtrsim1$，从而 $Y\lesssim g^2$。更小的 $Z$ 按 005c 第 2 节先取足够高的零点阶数，其后用 $\Phi\ll_D Z^D$ 和平凡界合计。其余块允许任意 $|\beta_{v_{\rm out}}|\le1$。先取 $Z\ge1$ 证明；下端差任意小幂时，354 式 (5) 由紧支撑及分部积分，允许固定次 $Z^{-1}$，所需损失仍能选得任意小。

## 2. 三个非零指标

完全采用 [358](358-keeping-the-unit-ratio-at-the-common-primes.md) 的字母。$h=(g,c),\ G=g/h,\ c_{\rm in}=hP_0$。$h$ 只有除数个选择，$P_0\mid g^\infty$ 且 $P_0\le Y$ 也只有小幂个选择，因为对每个固定 $\epsilon>0$，
$$
  \#\{r\le Y:r\mid g^\infty\}\le
               Y^\epsilon(1-2^{-\epsilon})^{-\omega(g)} .
$$
此处 $\omega(g)$ 为不同素因子数。另记
$$
    U=D L_* a_0,\quad T=(U,Q),\quad H=U/T,\quad Q'=Q/T,\quad
       v_{\rm out}=hP_0 H v',\qquad P_1=Q'v' .
$$
这些等式成立，因为 $c=hP_0 U P_1$ 且 $(Q,g)=1$。$T$ 为 $Q$ 的除数，$H$ 仍要计数。固定 $H,T$ 后 $D,L_*,a_0,b,d$ 为 $U$ 的除数。令 $a_1\asymp K,\ I\asymp\mathcal I=X/(D b a_0 K)$。设 $|m|,|n|,|\ell|,v'$ 的长度分别为 $M,N,J,V$，分正负号及倍区间。由 358 式 (9)，
$$
  M\lesssim\frac{gG}{\Delta K},\quad
  N\lesssim\frac{gG}{a_0 K},\quad
  J\lesssim\frac{gG d}b,\qquad
  V=Y/(hP_0 H) .                                                     \tag{2}
$$
留下 $v'$ 的所有限制，包括 $(v',g)=1$ 和 $(a_1,P_1)=1$，作为系数条件。

固定 $v'\equiv z\bmod g$，并固定 $\alpha\bmod h,\ I\bmod g$。依 [358 式 (6)–(8)](358-keeping-the-unit-ratio-at-the-common-primes.md)，权可分为 $(m,n)$ 的权、$\ell$ 的权与 $v'$ 的权。$j_\alpha$ 与这些指标无关。应用 [357 式 (2)](357-character-average-at-a-fixed-translated-cusp.md)，取 $B_0=g G^2$，谱层 $g^2G^2$，第一指标 $Q'm n v'$，第二指标 $\ell P_0$。即使 $P_0$ 与谱层有共同素因子，该式仍适用。以 $m n$ 合并二范数只费除数界，$MN\lesssim g^2G^2$。由 $U\Delta=D^2 b d a_0$ 得
$$
   \Xi^{-2}=Z\mathcal R,\qquad
   \mathcal R=\frac{gG}{\Delta K M}
             \frac{gG}{a_0 K N}\frac{gG d}{bJ} .
$$
共同光滑帽的导数由 354 式 (5) 保证，外因子 $|\mathfrak d|/(D^2 b d a I)\lesssim1/(d X)$。$\alpha$ 按 $1/h$ 平均，$I\bmod g$ 按 $g$ 个类合计。

与 [356 式 (6)](356-the-coprime-geometric-moduli-of-the-periodic-fourth-moment.md) 同理，$a_1 m,a_1 n,\ell$ 各在模 $G$ 的一个类，分别等于 $z$ 乘固定单位。事实上 358 的 $A_1$ 含 $a_1^{-1}$，$B_1$ 不含 $a_1$。所以按 $a_1$ 合计两个二范数的费用
$$
   \lesssim \sqrt{(1+K M/G)(1+K N/G)} .
$$
有效 $z\bmod g$ 的个数 $W_0\lesssim\min(g,V,h K M,h K N,h J)$，因为模 $G$ 的一个类提升到模 $g$ 只有 $h$ 种。对 $G=1$ 此说法仍成立。$\ell$ 列按模 $G$、$v'$ 列按模 $g$ 计数。按 $H$ 分倍区间并用 $O(H)$ 个值合计，整块得到
$$
 \frac{g Q^\theta H}{d X}(Z\mathcal R)^\theta W_0
   \sqrt{(1+K M/G)(1+K N/G)(1+J/G)(1+V/g)
                    (1+P_0 J V/(gG)^2)} ,\qquad\theta=7/64,          \tag{3}
$$
略去允许损失。

用下面的代换直接比较 356 式 (7)：
$$
  \widetilde M=hM,\quad \widetilde N=hN,\quad
  \widetilde J=hJ,\quad \widetilde X=X/\sqrt{hP_0},
             \qquad\widetilde Y=H V=Y/(hP_0) .
$$
于是 $Z=\widetilde X^2/(Q\widetilde Y)$ 不变，三个新长度、$\mathcal R$ 和 $W_0$ 恰满足 356 第 3 节的限制。唯一增大的括号满足
$$
    1+P_0 J V/(gG)^2
             =1+hP_0\widetilde J V/g^4
             \le h P_0(1+\widetilde J V/g^4).
$$
开平方后正由 $1/X$ 变成 $1/\widetilde X$ 支付。因而直接用 356 第 4 节的尺度不等式得 (3) 至多 $\lesssim g^3Q^{\theta-1/2}$。这是数值尺度的比较，未要求 $\widetilde X,\widetilde Y$ 本身产生另一个整模数和。

## 3. 零行列式

先回到 354 式 (2) 的原始 $m$，取它等于零。则 $g\mid c$，记 $c=g C_1$。在 354 式 (4) 中写
$$
             R=u+\lambda C_1,\quad S=v-\lambda C_1,\quad
                        R S=i k\ne0 .
$$
在本节 $R,S$ 为未剔除任何公因子的整数。354 式 (5) 允许限制 $|R|,|S|\lesssim X$。对一个可行的比例，令 $D=(i,u,k,v,c)$。则重数至多 $D$，并有 $cD\mid uv-ik$，故
$$
      gD\mid \lambda(R-S-\lambda C_1),\qquad
      R\equiv\lambda C_1,\ S\equiv-\lambda C_1\bmod D .
$$
必有 $D\mid C_1$。对 $p\nmid g$ 这是 $D\mid c$ 的结果。对 $p\mid g$，若 $v_p(C_1)<v_p(D)$，则两同余使 $R,S$ 的 $p$ 阶都为 $v_p(C_1)$，但 $D^2\mid i k$，矛盾。故 $D\mid R,S$，再除以 $D$ 用 $(\lambda,g)=1$ 得
$$
                  R/D-S/D\equiv\lambda C_1/D\bmod g .
$$
每个非零的 $R S$ 只有除数个有序正因子对 $(i,k)$。计入 $X^{-2}$，固定 $D,c$ 的费用至多
$$
    \lesssim \frac{D}{X^2}\frac X D\left(1+\frac X{D g}\right)
                  \le \frac1X+\frac1g .
$$
因为 $R\ne0$ 且是 $D$ 的倍数，第一处 $X/D$ 无需补 1。按 $D\mid c$ 合计，再用 $g\mid v_{\rm out}$，本块可行的模数个数 $\ll Y/g\lesssim g$，且非空时 $X^2\gtrsim Q Y$。故两项合计 $\lesssim 1$，其中 $Y/(g X)\lesssim Q^{-1/2}$。

## 4. 傅里叶坐标轴

现在仍用 358 的新 $m\ne0$。若 $n\ell=0$，必有 $G=1,\ h=g$，故 $g\mid v_{\rm out}$。本节逐个 $c$ 处理，$D,b,d,a_0$ 都只需除数个选择。取 $\mathcal I=X/(D b a_0 a_1)$。

**只有一个零。** 非零的 Kloosterman 指标记为 $t$，是 $\ell P_0$ 或 $n m P_1$。把 $j$ 换为 $\bar j$ 时也只固定一个单位类。于是
$$
       |S_{j_*}(t,0;g I)|\le\sum_{r\mid(I,t)}r,\qquad
       \sum_{I\asymp\mathcal I}\frac{|S_{j_*}(t,0;g I)|}{g I}
                        \lesssim 1/g .
$$
第一式只需对 $(j,I)=1$ 用 Möbius 反演。若 $d_1\mid I$ 同时整除 $j$，必须 $(d_1,g)=1$，余下一个模 $g d_1$ 的类，其和要求 $I/d_1\mid t$。第二式由 $t\ne0$ 得到。此界逐个类一致，可以让 $j_*$ 随 $I$ 变化。按 358 式 (8)、(9)，对 $a_1$ 合计后的费用至多
$$
       \lesssim\frac1{d X g}
          \sum_{a_1\lesssim g/\Delta}
             \frac{g}{\Delta a_1}
                       \left(\frac{g d}b+\frac{g}{a_0 a_1}\right)
          \lesssim \frac g X .
$$
这里两个计数均为非零整数。整个模数块给 $\lesssim Y/X\lesssim g/\sqrt Q$。

**两个都是零。** 此时
$$
  \frac{S_{j_*}(0,0;g I)}{g I}
     =\frac1g\,\frac{\varphi(g I)}{I\varphi(g)}
     =\frac1g\sum_{t\mid I,\ (t,g)=1}\frac{\mu(t)}t .
$$
对 $\alpha\bmod g$ 的单位，358 式 (7) 和外面的 $\mathrm e_g(\omega I)$ 合起来，所有依赖 $I$ 的算术相位恰为
$$
       \mathrm e_g\big((\omega-\kappa B_1\alpha^2/A_1)I\big)
          =\mathrm e_g\big(\omega(1-(d\alpha/b)^2) I\big).           \tag{4}
$$
$\omega$ 为单位，故相位恒为 1 的 $\alpha$ 至多 $2^{1+\omega(g)}$ 个，由各素数幂上 1 的平方根数给出。这里指数中的 $\omega(g)$ 仍为不同素因子数。对其他 $\alpha$，代 $I=t j$ 后相位仍非平凡，因 $(t,g)=1$。对 $j$ 的和由几何级数和分部求和至多 $\lesssim g$。确实，抽出 $1/(dX)$ 后的余权关于 $I/\mathcal I$ 的总变差只费小幂，由 354 式 (5) 保证。再对 $t$ 求调和和，按 $1/g$ 平均 $\alpha$，得到每个 $c$ 的费用至多
$$
 \lesssim\frac1{d X g}
       \sum_{a_1\lesssim g/\Delta}
           \frac{g}{\Delta a_1}\left(\frac{\mathcal I}g+g\right)
                    \lesssim \frac1g+\frac g X .
$$
故整个块 $\lesssim1+g/\sqrt Q$。这一步只用了单位平方根稀少，不能在 (4) 之前把 $I$ 的和逐项取绝对值。

至此每一块三个指标非零的部分 $\lesssim g^3 Q^{\theta-1/2}$，其余 $\lesssim1+g/\sqrt Q$。所需光滑截断、倍区间、除数和允许的原谱高都可在小幂内选取。由同号谱公式即证 (1)。

## 5. 在旧空间中恢复单列的四次方

使用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的 $\mathscr A_\pi,\langle\cdot\rangle_Q$。设 $a_j=F(j/J)\mathrm e_g(\lambda j),\ J\lesssim g\sqrt Q$。于是有逐层估计
$$
 \boxed{\displaystyle
     \left\langle\mathscr A_\pi(a;J)^4\right\rangle_Q
                    \lesssim 1+g^3 Q^{7/64-1/2}.}                   \tag{5}
$$
这一结论允许不同层使用不同的光滑帽和既约加性相位，且没有对 $Q$ 的最小素因子的要求。

确实，取本原层 $C\mid Q,\ D_0=Q/C,\ D\mid D_0$。用 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的旧空间界，只需
$$
    \left(\frac D J\right)^{1/2}
                     \sum_j a_{D j}\lambda_\pi(j).
$$
不论 $D$ 多大，都先按 [348 第 3 节](348-fourth-moment-of-the-periodic-column.md) 取平方，用本原 Hecke 乘法展开。对 $(h_1,C)=1$ 的每一项，系数为 $1/h_1$，内和为
$$
  \sum_N c_N^{(D,h_1)}\lambda_\pi(N),\qquad
  c_N^{(D,h_1)}=\frac1{X_1}\sum_{ij=N}a_{D h_1 i} a_{D h_1 j},
  \qquad X_1=J/(D h_1).
$$
加性既约分母 $g_1=g/(g,D h_1)$，且 $X_1\lesssim g_1\sqrt Q$。在 $C$ 的每个本原表示中，使用未缩放的本原向量提升到 $Q$。其范数平方变为原来的
$[\Gamma_0(C):\Gamma_0(Q)]\lesssim D_0$ 倍；这些向量仍正交。以 $w_\pi/D_0$ 加权后，所需谱二范数平方不超过小幂乘 (1) 的左边，取系数 $c_N^{(D,h_1)}$ 即可。该比较可先固定 $C,D,h_1$。由 (1) 和 $g_1\le g$ 得所需界，再对 $h_1$ 以 $1/h_1$ 在二范数中合计，$D,C$ 只付除数界，证明 (5)。特别是 $D>1$ 时仍在原层上使用 (1)，不产生 [348 式 (5)](348-fourth-moment-of-the-periodic-column.md) 的 $g^2/R^2$。

## 6. 复验范围

从根目录运行 `python -B -X utf8 collab/codex/check_359.py`。[脚本](check_359.py) 检验 1,452,446 组零行列式数据，其中 133,326 组公因子非平凡，另直接枚举 51,458 组比例重数。单轴检验比较了 16,779 个整数直方图，双轴检查了 36,261 个相位和 7,293 个恒定类。再以 50,000 组整数核对换尺度关系。第二次 Poisson 的有限核另见 [358 第 6 节](358-keeping-the-unit-ratio-at-the-common-primes.md)。

[LocalRatio.lean](LocalRatio.lean) 与 [DeterminantSwap.lean](DeterminantSwap.lean) 在锁定的 Lean 4.36.0 与 Mathlib 下合计复编 26 条局部定理，其中本次新增 16 条。无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括 (3) 的连续尺度归约、局部相位多项式及零项的若干恒等式，未将谱估计 (1)、(5) 作形式化证明。
