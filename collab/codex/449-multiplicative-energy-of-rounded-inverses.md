# 取整以后的逆元频率有多少乘积碰撞

## 1. 问题与估计

回到 [334 式 (9)](334-two-auxiliary-primes-in-the-difference.md)。固定 $s$，若只剩 $S/G$ 个 $t$，放宽至全部 $t$ 会在平方和中花掉 $G$。以下尝试保留原集合。对短光滑列用 [354 第 2 节](354-a-determinant-after-two-fourier-transforms.md) 的两次 Poisson 以后会出现 $u w-i k=s n$，再对 $i,k$ 在模 $|u|$ 下补全。需要估计的就是两个靠近逆元相位的**整数频率之积**。本篇只处理算术部分。

所有整数和正实尺度都在大参数 $A$ 的固定幂内，$\lesssim$ 允许任意小的固定幂。给定正整数 $p,v$，$(p,v)=1$，$R\ge1,\ X=vR$。取两个固定非零整数 $\kappa_1,\kappa_2$，可有不同符号，不要求它们与 $p$ 互素。令
$$
   u\asymp U,\quad u=dL,\quad d,L\ge1,\qquad
   \max_i|\kappa_i|\,U\lesssim pX,\qquad
   \rho=\max_i(p,\kappa_i)/p .
$$
在第 $i$ 列取任意标签子集
$$
  0<|r|\lesssim R,\quad (vr,p)=1,\quad
  t=t_{i,r}\equiv\kappa_i\overline{vr}\pmod p,\qquad
  a\in\mathbb Z,\quad |da-u t/p|\lesssim1 .                         \tag{1}
$$
$t$ 的代表元可固定在 $[0,p)$。在本文 $t$ 只是余数，不是谱层的第二因子。记 $E(u,d)$ 为第一、二列各取一个标签所得有序对之间的碰撞数，碰撞指 $a_1a_2\equiv a'_1a'_2\bmod L$，按 $(r,a)$ 的实际重数计。对任意固定小损失的截断 $d\ll A^\delta X$，有
$$
 \boxed{\displaystyle
 \sum_{u\asymp U}\sum_{\substack{d\mid u\\d\ll A^\delta X}}d\,E(u,d)
 \lesssim R^2\left\{ U(1+X/R^2+\rho X)+X^2R^2\right\}.}             \tag{2}
$$
这里及下文，要求右侧有任意预定的 $A^\epsilon$ 时，先把 (1)、尺度与截断中的小损失取为充分小的固定 $\delta=\delta(\epsilon)$ 或更小。大 $d$ 部分在第 4 节列出精确条件，留给另一次求和。一个元素的权允许模长 $\lesssim1$，只要碰撞计数按绝对值作上界。

## 2. 任意有理数集上的乘法等式

设 $\mathscr R_i$ 为四组非零有理数，既约分子分母有固定幂上界，允许 $\lesssim1$ 的重数和权。则
$$
 \#\{x_i\in\mathscr R_i:x_1 x_2=x_3 x_4\}
                   \lesssim\prod_{i=1}^4|\mathscr R_i|^{1/2}.       \tag{3}
$$
先固定符号并对后两列取倒数。把每个正有理数写作 $m_i/n_i$，$(m_i,n_i)=1$。等式 $\prod m_i=\prod n_i$ 中，逐素数把分子的各份指数送往分母。可取正整数 $b_{ij}$，$i\ne j$，使
$$
                 m_i=\prod_{j\ne i}b_{ij},\qquad
                 n_i=\prod_{j\ne i}b_{ji}.
$$
因已约分，不需要 $b_{ii}$。放宽为全部这样的表示。在顶点 $i$ 的函数取给定行积、列积互素且商在第 $i$ 组中的指示函数。它的计数测度二范数平方 $\lesssim|\mathscr R_i|$，因为每个既约分子与分母分别只有除数幂个三因子分解。每个 $b_{ij}$ 恰出现在两个不同函数中。对它用 Cauchy，把两个函数分别换为对该变量的二范数，再依次消去所有变量。所得为四个二范数之积，证明 (3)。这一步没有要求四个分母两两互素。

## 3. 对不同有理斜率用面积

对每个标签置
$$
      b=(vr t-\kappa_i)/p,\qquad
      z=vr a-L b .
$$
有
$$
       pz-\kappa_i L=vr(pa-Lt),\qquad |z|\lesssim X/d.              \tag{4}
$$
因此 $z$ 在模 $v$ 的一类中，且 $(z,r)\mid\kappa_i L$。记 $M$ 为两列标签数的较大者。除非某个 $p\mid\kappa_i L$，每个 $z$ 所给的 $r$ 都必须整除非零数 $pz-\kappa_i L$，$a$ 又由 $z,r$ 决定。所以
$$
     M\lesssim1+R/d,\qquad
     M\lesssim R\ \text{在所有情形都成立}.                            \tag{5}
$$
即使 $p\mid\kappa_i L$，**非零** $z/r$ 的重数仍 $\lesssim1$。事实上其约分因子必须整除固定非零数 $\kappa_i L$，再选符号就确定了 $z,r$。$z=0$ 时 $vr\mid\kappa_i L$，本身只有 $\lesssim1$ 个标签。先将至少有一个 $z=0$ 的对分出，有 $\lesssim M$ 对，碰撞数至多 $\lesssim M^2$。两部分的混合碰撞用平方的三角不等式付掉。

对其余每一对，记
$$
           (P,Q)=(z_1z_2,r_1r_2),\qquad |P|\lesssim X^2/d^2,\quad
           |Q|\lesssim R^2 .
$$
在同一乘积余类中任两对满足
$$
      L\mid P Q'-P' Q,                                               \tag{6}
$$
由 $z_i\equiv vr_i a_i\bmod L$ 直接相乘即得，完全不用约去 $v$ 或 $r_i$。在一个余类内，每个不同的有理斜率 $P/Q$ 取一组原始代表。按横、纵边长分别缩到单位方形，两条不同直线的方向夹角的正弦至少为常数乘 $L d^2/(X^2R^2)$ 再允许任意小幂损失，因为原行列式是 $L$ 的非零倍数。按模 $\pi$ 的方向角排列，故每类不同斜率数
$$
                    \lesssim 1+\frac{X^2R^2}{d^2 L}.
$$
对每类先按不同斜率用 Cauchy，同斜率的总碰撞数由 (3) 用于 $z_i/r_i$ 得 $\lesssim M^2$。综上
$$
             d E(u,d)\lesssim d M^2+\frac{X^2R^2}{u}M^2.             \tag{7}
$$
第二项用 $M\lesssim R$。第一项在 $d\lesssim X$ 用 (5) 得 $\lesssim R^2+X$，例外时用 $\lesssim XR^2$。例外迫使 $u$ 被某个 $p/(p,\kappa_i)$ 整除，只有 $O(\rho U)$ 个 $u$。每个 $u$ 的除数损失吸收后即为 (2)。

## 4. 截断以外

将 $d$ 截断放在 (4) 所用的 $X$ 倍数之外，即取足够大的固定倍数及稍大的小幂，余下每个标签都满足
$$
      z=0,\qquad vr\mid\kappa_i L,\qquad
      a=\frac{L b}{vr},\qquad
      |da-u t/p|=\frac{|\kappa_i|u}{p v|r|}.
                                                                        \tag{8}
$$
对固定 $L$ 每列至多 $\lesssim1$ 个标签。由 $|\kappa_i|L\ge v|r|$ 及 $v|r|\gtrsim |\kappa_i|U/p$ 得
$$
                             U/L\lesssim p .                          \tag{9}
$$

## 5. 复验范围

[RationalProductFrequencies.lean](RationalProductFrequencies.lean) 的六条局部定理核对 (4)、约分因子、(6)、面积的缩放和 (7) 的一条实数估计。依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[脚本](check_449.py) 对 8,867 组参数枚举 571,864 对，含 1,381 组有标签的例外列和 110 组超出 $2X$ 且两列均有标签的情形。检验了 (4)、(6)、(8)、有理重数、斜率间隔及逐类 Cauchy。不把这些有限比较作 (2) 的证明。
