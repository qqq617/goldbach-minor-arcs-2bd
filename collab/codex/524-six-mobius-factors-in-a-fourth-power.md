# 第四次方中用六份 Möbius 因子排除公素数

## 1. 对倍数求和

要把 [521](521-the-fourth-moment-on-primitive-directions.md) 的单素数分母换成合数，互异四元组须改成两两互素四元组。固定正整数 $k$，以 $\mathcal S$ 表示一个有限正整数集，每个 $s\in\mathcal S$ 平方自由，至多有 $k$ 枚素因子。给四个复列 $z^{(i)}=(z_s^{(i)})_{s\in\mathcal S}$，写
$$
 \begin{aligned}
 Z_r(z)&=\sum_{\substack{s\in\mathcal S\\r\mid s}}z_s,\quad
 Z=Z_1(z),\qquad B(z)=\sum_{r>1}|Z_r(z)|^2,\qquad
 N_d(z)=\left(\sum_{d\mid r}|Z_r(z)|^2\right)^{1/2},\\
 \mathcal E(z^{(1)},\ldots,z^{(4)})
      &=\sum_{\substack{s_i\in\mathcal S\\(s_i,s_j)=1\ (i<j)}}
                             \prod_i z_{s_i}^{(i)} .
 \end{aligned}
$$
简写 $\mathcal E(z)$ 表示四列相同。对 $d_i\ge1$，$z[d]_s=\mathbf1_{d\mid s}z_s$。则
$$
 \boxed{\begin{aligned}
 |\mathcal E(z^{(1)}[d_1],\ldots,z^{(4)}[d_4])|
                  &\le 2^{12k}\prod_{i=1}^4 N_{d_i}(z^{(i)}),\\
 |\mathcal E(z)-Z^4|&\le 6\cdot2^{12k} B(z)(|Z|^2+B(z)).
 \end{aligned}}                                                      \tag{1}
$$
特别地 $B$ 必须包含共享一个真因子时的整列相加。这是与只按 $s_i=s_j$ 处理的区别。

## 2. 六个独立求和变量

对每一对 $1\le i<j\le4$，写
$\mathbf1_{(s_i,s_j)=1}=\sum_{a_{ij}\mid(s_i,s_j)}\mu(a_{ij})$。
让 $a_{ji}=a_{ij}$。写 $r_i=[d_i,a_{ij}:j\ne i]$ 表示这四个整数的最小公倍数。于是 (1) 首行左边取绝对值前等于
$$
        \sum_{(a_{ij})_{i<j}}
               \left(\prod_{i<j}\mu(a_{ij})\right)
                                    \prod_i Z_{r_i}(z^{(i)}).        \tag{2}
$$
每个变量可以独立地只取 $\mathcal S$ 中整数的除数。去掉符号后，$a_{ij}$ 只出现在第 $i,j$ 两份函数。依次对六个变量用 Cauchy，每次将含该变量的两份函数换成各自对这个变量的平方和的平方根。余下的每个变量仍只在两份函数中出现。故最后得到四个三重平方和的平方根的乘积。

固定第 $i$ 份的 $r_i=r$，则 $d_i\mid r$，另外三个变量都是 $r$ 的除数。非零项中至多 $\tau(r)^3\le2^{3k}$ 种，故该份平方和至多 $2^{3k}N_{d_i}^2$。相乘后甚至只需 $2^{6k}$。

取 $d_i=1$ 并扣掉六个 $a_{ij}$ 全为 1 的项，就是 (1) 次行中的差。将余项按至少有一条边 $a_{ij}>1$ 作六次上界。对指定的这一条，两端的 $r_i,r_j$ 都大于 1，相应的平方和可用 $B$ 代替 $N_1^2$。这就证明 (1)。

## 3. 变换与余项所用的两个系数

由 (1) 和 $2ab\le a^2+b^2$，有某个绝对常数 $C_0$ 使
$$
 \boxed{\begin{aligned}
     |Z|^4&\le 2\mathcal E(z)+2^{C_0 k}B^2\qquad (z_s\in\mathbb R),\\
     |\mathcal E(z)|&\le 2|Z|^4+2^{C_0 k}B^2\qquad (z_s\in\mathbb C).
 \end{aligned}}                                                      \tag{3}
$$
两式中 2 的系数独立于 $k$。按 [521 第 4 节](521-the-fourth-moment-on-primitive-directions.md) 处理变化的对偶尺度时，窄区间的相对宽度由这个系数决定，$2^{C_0 k}$ 则只花在真除数所对应的辅助估计上。对一个固定的平方自由数 $d$，当 $m=\prod_i s_i$ 且四个 $s_i$ 两两互素时，
$$
 \mathbf1_{d\mid m}=
         \sum_{d_1d_2d_3d_4=d}\prod_i\mathbf1_{d_i\mid s_i}.
$$
若 $d\mid m$，每个素因子有且仅有一个归属。因而 520 式 (3) 的 $P_m$ 中每个非平凡 $d$ 都能用 (1) 首行。

## 4. 复验

[程序](check_524.py) 逐项比较两两互素的直接和及 (2)。9 组数组共枚举 1,125,576 个六元组，530,028 个有共享因子且带非零值。另用三个除数的最小公倍数等于平方自由 $r$ 时恰有 $7^{\omega(r)}$ 种，核对平方和重数。[PairwiseCoprimeFourthExpansion.lean](PairwiseCoprimeFourthExpansion.lean) 的 8 条定理核局部因子、整除、最小公倍数及吸收代数。运行 `python -B -X utf8 collab/codex/check_524.py`。六次求和的证明仍为书面推导。
