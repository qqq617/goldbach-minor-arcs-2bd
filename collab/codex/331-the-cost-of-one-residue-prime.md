# 一个辅助素数的精确费用

## 1. 决定长度项的幂次

使用 [315](315-switched-level-with-residue-weights.md) 的两列、归一化、谱高 $V$ 及任意小幂的约定，但改用**素数** $s\asymp S$。辅助奇素数 $a\le S^{.06}$。设
$$
 S^{.4}\lesssim R\lesssim S^{.6},\quad 1/2\le X\lesssim aS,\quad S\lesssim Y\lesssim aS^2,\quad N=XY,\quad
 \mathcal U=1+S/X,\quad \mathcal V=1+SR/Y.
$$
第一列的周期权 $B$ 是模 $a$ 的加性相位或其 Fourier 系数绝对值和 $\lesssim1$ 的线性组合，包括与 $\mathbf1_{a\nmid j}$ 的乘积。第二列取 $C_s(m)=\sum_{0<|r|\lesssim R}u_r{\rm e}_s(wm\bar r)$，$(w,s)=1,\ |u_r|\le1$。即
$$
 c_n=\frac1{\sqrt{NR}}\sum_{jm=n}F(j/X)B(j)G(m/Y) C_s(m).
$$
取 $P$ 为 $s$ 的倍数，乘子为模 $a$ 的偶特征诱导，导子为 $k=1$ 或 $a$，$k\mid P$。这次按**实际的**层定义
$$
                 Z=\frac{kN}{S P},\qquad \Omega=V^2/Z.
$$
星号扣除 315 第 2 节的低连续谱，即两本原来源导子均整除 $a$ 且 $|v|\le A^\delta$。将证
$$
 \boxed{\displaystyle
 \frac1{V^2}\sum_g^{V,*}
      \left|\sum_n c_n R_g^{(P)}(n)\right|^2
 \lesssim (1+\Omega+\Omega^{-1})
   \begin{cases}
       S^{1/4}a^{3/2}k^{1/4}\mathcal U\mathcal V,&s\Vert P,\\
       S,&s^2\mid P.
   \end{cases}}                                                     \tag{1}
$$
全部常数中没有未列出的固定 $a$ 幂。由完整加性正交和除数界 $\sum|c_n|^2\lesssim1$，一般大筛给出 $1+S/(\sqrt k\,\Omega)$，即第二行。下文设 $s\Vert P$。

## 2. 直接估计

按 315 式 (2) 在本原层 $C$ 取 $D_0=P/C,\ D\mid D_0$。用该文第 2 节的精确分解，改记
$$
 B_0=b_1b_2=D k_1 k_2^2,\quad b_i\mid D,\quad k_1\mid (b_1,b_2),
 \qquad Z_0=\frac{D k_1^{2\theta}}{D_0 B_0}\le\frac1{D_0},\quad
 \theta=7/64 .
$$
$u\asymp U,\ (u,CD)=1$，原指标为 $b_1 u j,b_2 u m$，$I=X/(b_1 U),\ T=Y/(b_2 U)$。沿用 315 的费用 $E$，即含 $Z_0$ 相应各因子，并除以 $V^2$。取
$$
            U_c=S^{1/4}a^{-1/2}k^{-1/4}\ge S^{.205}.
$$
若 $U\ge U_c,\ s\nmid b_2u$，光滑权分离后，第一列对 $u$ 的周期性给出秩至多 $a$。[330 式 (1)–(2)](330-a-matrix-form-of-the-spectral-sieve.md) 取 $\rho=u\bar r$ 得
$$
   E\lesssim\frac{Z_0}U
        \left(a+\frac{S D_0}{\sqrt k\,\Omega B_0 U^2}\right)
        \left(1+\frac{b_2 U}{v_0}\right)
        \left(1+\frac{UR}S\right),\qquad v_0=Y/S .                  \tag{2}
$$
谱高项用 $b_2\le D_0,\ U\lesssim X\lesssim aS$ 得 $\lesssim a^2\mathcal V$。长度项乘回 $\sqrt k\,\Omega$ 后由 $B_0\ge b_2$ 至多为
$$
          S/U^3+S/(v_0 U^2)+R/U^2+R/(v_0 U).
$$
在 $U=U_c$ 处 $U_c\le R,\ U_c R\lesssim S$，以上至多 $\lesssim S\mathcal V/U_c^3$，而 $S/(\sqrt k U_c^3)=S^{1/4}a^{3/2}k^{1/4}$。

若 $s\mid b_2u$，逐 $u$ 用 330 的秩一界和三角不等式，取 $|C_s|\lesssim R$，得
$$
     E\lesssim R\left(1/D_0+S/(\sqrt k\,\Omega B_0 U^2)\right).
$$
此时 $s\mid D_0$，且 $s\mid b_2$ 时 $B_0\ge s$，$s\mid u$ 时 $U\gg s$，故也够。

## 3. 第一列在辅助素数处的三种可能

以下取 $U<U_c$。逐个加性模式 $\mathrm e_a(z b_1u j)$ 处理，可按 $a\mid z b_1u$ 与否分两块。设第一列的实际变换长度为 $I_*=A_1 C V^2/I$，合计分解系数的绝对值后取平方所付的上界为 $G_1$。将用
$$
                G_1\lesssim a,\qquad G_1 A_1\lesssim a^2/k .       \tag{3}
$$
各模式允许不同的 $A_1$，第二式用一组中的最大值。

**零相位。** 用全 Fricke，得 $G_1=A_1=1$。

**非零相位且 $a^2\nmid C$。** 用 [283 式 (2)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md) 取 $p=a,\ x=z b_1u$，$W_*=C/(C,a)$。给出 $G_1=1,\ A_1=a^2/(C,a)$。若 $a\nmid C$，乘子平凡。若 $a\Vert C$，考察 $M(x)M(x')^{-1}$，其右下角模 $a$ 为 $d W_*x'\equiv x'/x$，因而乘子只添加一个已知的单位权。$W_*$ 上的中心特征部分平凡，正合因子算子保持本原线。可参看 [Assing–Corbett 第 5 节](https://arxiv.org/pdf/1904.02025#page=17) 的局部本原向量计算，所取素数处中心特征均无分歧，全局伴随形式的扭转特征为 1。连续谱也可直接用 [Young 第 9 节](https://arxiv.org/pdf/1710.03624#page=26)，被换的各素数上两来源的 Dirichlet 特征部分互逆。这里和第二列均按本原层使用，平移分子影响的相位为 $\mathrm e_a(\mp\overline{z b_1 u W_*}\,j')$。第一列的变换后系数可取 $\lambda_\pi(j')$。

**非零相位且 $a^2\mid C$。** 将单位类上的加性相位沿乘性特征 $\eta\bmod a$ 展开，平方系数和至多 1，绝对系数和至多 $\sqrt a$。非单位类用常数与主特征之差。$u$ 只出现在单位权中。设 $c=v_a(C)\ge2$，扭转后本原层为 $C'$，$c'=v_a(C')$。有
$$
        c'\le c,\qquad e C'\le C
        \quad\text{对删去 Euler 因子的每个缩放 }e .
$$
确实，按 [Corbett 定理 2.6 及式 (8)](https://arxiv.org/pdf/1706.04988#page=5)，不可再分的二次块扭转导子指数至多 $\max(c,2)$。两个一次块的情形中，若有一个无分歧，另一个的导子指数就是中心特征的导子指数，至多 1，与 $c\ge2$ 矛盾。两块均有分歧时扭转不增加各自指数。扭后中心特征导子仍整除 $a$。当 $c'\ge2$，局部标准因子为 1，因为有无分歧一次块时不可能达到该指数，特殊表示的无分歧扭转也仅有指数 1。当 $c'=1,0$，删去 Euler 因子的多项式次数分别至多为 1、2。这就给出第二个不等式。连续谱用相同的两个一次块计算。

每个缩放 $e$ 先在 $I/e$ 作全 Fricke 变换，实际 $A_1=e C'/C$，前因子相对于 $\sqrt{I/I_*}$ 至多 $\lesssim e^{\theta-1/2}$，来自局部多项式的界与原始长度的缩减。系数界使用 [Blomer–Brumley 的全处估计](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p18-p.pdf)。取 $G_1\ll a$ 给出 (3)。$a$ 外的对偶系数为 $\bar\eta(j')\overline{\lambda_\pi(j')}$，在 $a$ 处单独处理。无论 $C'$ 如何变化，谱测度始终取原来的 $w_\pi$。

上述变换使用 283 的 Mellin 移线。留数只会在扭转后有一个来源平凡时出现，此时扭转前两来源导子均整除 $a$。已扣除低处，余下留数同 315 由光滑衰减略去。先按实际导子、无穷位奇偶及 Euler 项分组，种数在每个特征下至多是对数幂。

## 4. 合用两次变换

若 $s\nmid b_2$，则 $s\nmid b_2u$，取
$$
 \kappa=s/(s,C),\quad D_*=D_0/\kappa,\qquad T_*=s\kappa C V^2/T .
$$
照 315 第 2 节，第二列的对偶相位为 $\mathrm e_s(w' m' r\bar u)$，$w'$ 为固定单位，乘子因子与 $r,u$ 无关。两变换后的比率为
$$
 \frac{I_* T_*}{C V^2}\asymp\frac{A_1 k\Omega B_0 U^2}{D_*},\qquad
 \frac S{T_*}\asymp\frac{D_* S}{k X b_2 U\Omega}.                   \tag{4}
$$
如需统一两列的共轭方向，按 315 只在 $a$ 外用 $\overline{\lambda_\pi(n)}=\bar\omega(n)\lambda_\pi(n)$，这里取本原中心特征 $\omega$。从对偶指标提取 $a$ 幂 $d_1,d_2$ 后对局部系数付 $(d_1 d_2)^\theta$，余下的支撑是 $j''\asymp\lambda I_*,\ m''\asymp\mu T_*$，$d_1\lambda,d_2\mu\lesssim1$。变换权按**未提取前**的比率估计，其导数至多 $\lesssim (d_1d_2\lambda\mu)^{-\theta}$，和前一损失合并得 $(\lambda\mu)^{-\theta}$。仍有 $\mu T_*\gg1$，且 $d_2$ 在相位中乘入 $w'$ 后仍为单位。

按归一化变量分离光滑权，330 式 (2) 取 $\rho=r\bar u$，秩至多 $O(U)$，$UR/S\lesssim1$。前因子平方为 $\lesssim IT/(I_* T_*)$ 乘上述导数费用。由 330 式 (1) 得
$$
 E\lesssim G_1\frac{Z_0}U
   \left(U+\frac{A_1 k^{3/2}\Omega B_0 U^2}{D_*}\lambda\mu\right)
   (\lambda\mu)^{-2\theta}\lambda(\mu+S/T_*).                       \tag{5}
$$
第一项由 $\mu^{-2\theta}S/T_*\ll S^{2\theta}(1+S/T_*)$、$Z_0\le1/D_0$ 及 (4) 至多
$\lesssim a S^{2\theta}(1+S/(X\Omega))$。第二项用 $\lambda,\mu\lesssim1$，
$k_1\mid D_*$ 及 $k_1\mid b_2$ 得
$$
  \lesssim G_1 A_1 k^{3/2}\left(\Omega U+S/(k X)\right)
  \lesssim a^2\sqrt k\,(\Omega U_c+S/X).
$$
由 $a^2\sqrt k\,U_c=S^{1/4}a^{3/2}k^{1/4}$ 及 $2\theta<1/4$ 足够。特别是若在 (5) 的第二项也乘 $U$，阈值便会改变。

若 $s\mid b_2$，对 $r$ 用平凡界，第二列无扭转。逐 $u$ 处理，两列有效长度比为 $I_* T_* /(CV^2)\asymp A_1 k\Omega B_0 U^2/(S D_0)$。小指标的幂次均为正。用 $s\mid D_0$ 得
$$
 E\lesssim G_1 R Z_0
       \left(1+\frac{A_1 k^{3/2}\Omega B_0 U^2}{S D_0}\right)
 \lesssim a R/S+\frac{a^2\sqrt k\,R\Omega U_c^2}{S D_0^{1-2\theta}} ,
$$
也满足 (1)。至此第一行逐组成立。旧形式及公因子分组的总损失是任意小幂，故得到 (1)。
