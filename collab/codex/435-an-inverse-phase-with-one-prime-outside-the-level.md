# 逆元相位的分母允许多一个层外素数

## 1. 所需的混合二次矩

沿用 [286 第 1 节](286-averaging-over-one-prime-of-the-level.md) 的谱归一化和层外 Hecke 本征基。固定素数 $s\asymp S$，$t\asymp S$ 为不同于 $s$ 的素数，层 $Q=s t$，中心特征平凡。取 $b=1$ 或一枚素数，$1\le b\lesssim S^{1/4}$，以及
$$
      1\lesssim R\lesssim S^{1/2},\quad 1/2\le J\lesssim S,\quad
                    1/2\le T\lesssim S^2,\qquad S\ge A^{c_0}
$$
其中 $c_0>0$ 固定。各参数及其倒数在大参数 $A$ 的固定幂以内，$\lesssim$ 容许任意小的固定幂。设
$$
 C_s(m)=\sum_{\substack{0<|r|\lesssim R\\(r,bs)=1}}
             z_r\,\mathrm e_{bs}(\lambda m\overline r),\quad
             (\lambda,bs)=1,\quad |z_r|\le1 .
$$
$z_r,\lambda$ 可依赖 $s$，必须对 $t$ 共用。取固定正紧区间光滑帽 $F,G$，所需有限阶导数和谱高 $V_0$ 允许足够小的固定幂开销。$R_f(n)$ 为 [283 第 1 节](283-voronoi-on-the-difference-of-two-frequencies.md) 的谱系数，$\lambda_f(j)$ 为层外本征值。只取低位 Maaß 尖点谱。下面在 283、285、286 的书面输入下证明
$$
 \boxed{\begin{aligned}
 &\frac1S\sum_{t}\sum_f^{V_0}\frac1{J T R}
  \left|\sum_{(j,Q)=1} F(j/J)\lambda_f(j)
         \sum_m G(m/T) C_s(m) R_f(m)\right|^2\\
 &\quad\lesssim
   \begin{cases}
       (1+T/S)\min(R,1+bS/T),& T\le bS,\\
       b+T^2/S^3,&T\ge bS .
   \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
可选取任意 $t$ 子集，或在各层以任意 Atkin–Lehner 算子变换 $R_f$。后者由酉性及与层外算子交换。负指标可用反射，光滑帽可按通常的共同 Fourier 基分离。分母中的 $b$ 不在层上。为此在换层后的小公因子上只对**没有扭转的第一列**使用函数方程。

## 2. 原层和换层

若 $s\nmid z$，对任意 $Y\gg1$，有
$$
      \sum_{m\asymp Y}|C_s(zm)|^2
                         \lesssim R\min(YR,Y+bS).                    \tag{2}
$$
约去 $(z,b)$ 后分母为 $s$ 或 $bs$，$r$ 的长度小于 $s$，按完整周期正交即得。$T\le b S$ 时，[287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md) 的合并大筛给 (1) 首行。

设 $T\ge b S$。依 [286 第 2 节](286-averaging-over-one-prime-of-the-level.md) 先写
$\lambda_f(j)R_f(m)=\sum_{d\mid(j,m)} R_f(jm/d^2)$，再在此**形式和**中补全 $j$。由 (2) 取 $z=1$，$m$ 列的平方范数 $\lesssim T R$。非单位 $j$ 的代价除以 $JTR$ 后逐层 $\lesssim S^{-1}(1+JT/S^2)\lesssim1$。合并 $d\ge\sqrt{JT}/S$ 的列，指标 $\lesssim S^2$，同文的二范数估计与普通谱大筛已够。

对余下的 $d$ 固定
$$
 X=J/d,\qquad Y=T/d,\qquad N=XY,\qquad
                 Q_0=N/S^2>1 .
$$
$X\lesssim S,\ S\lesssim Y\lesssim S^2,\ d\lesssim\sqrt S<s$。线性式外有 $1/d$，按范数合计只付调和和。要估的列为
$$
  c_n=(XYR)^{-1/2}\sum_{jm=n}F(j/X)G(m/Y)C_s(d m),\qquad
                    \|c\|_2^2\lesssim b,                            \tag{3}
$$
由 (2) 及除数界得后式。下文证明
$$
     \sum_{t\asymp S}\sum_f^{V_0}
                   \left|\sum_n c_n R_f^{(st)}(n)\right|^2
                 \lesssim S(b+Y^2/S^3).                             \tag{4}
$$
左边可先放宽到全部整数 $t$。

应用 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 两次同号公式，在几何模数 $s t l$ 上交换 $t,l$。列 (3) 已与 $t$ 无关。原层对角、有限截断、两层低位双平凡连续谱的相减及 $s\mid l$ 的例外合计 $\lesssim S b$。具体地，286 式 (7) 前的公因子平方和上界为 $\lesssim N\|c\|_2^2$，其误差成为 $\lesssim b H_Z(Q_0+SZ)$，$H_Z=\min(Z^{10},Z^{-1})$。$s\mid l$ 时同文第 5 节末的每层普通大筛多付 $b$。这里 $Q_0\lesssim S$。

在 $s\nmid l$ 的新层 $P_0=s l$ 上，$l\asymp Q_0/Z$，$Z$ 是几何块尺度，谱高块 $V\ge1$，$\Omega=V^2/Z$，于是 $P_0 V^2\asymp XY\Omega/S$。先从权中作 286 式 (5) 的 Mellin 分离，允许 (3) 乘共同的 $n^{i\xi}$。取下文的星号谱，定义
$$
       E=V^{-2}\sum_f^{V,*}
                   \left|\sum_n c_n R_f^{(P_0)}(n)\right|^2 .
$$
星号只扣去低位双平凡连续谱。我们证明
$$
    E\lesssim (1+\Omega^{-1})\left(
       b S^{1/4}+b S^{3/2}/Y+Y/X+b S^{5/4}/X\right).                \tag{5}
$$
证明中用到 [285 式 (5)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的本原展开和乘积大筛。

## 3. 换层后对大的公因子直接合并

逐层固定本原来源 $C\mid P_0,\ D_0=P_0/C,\ D\mid D_0$ 和 285 式 (8) 的选项，
$$
 B=b_1 b_2=D k k_2^2,\quad b_i\mid D,\quad k\mid(b_1,b_2),\qquad
 Z_0=\frac{D k^{2\theta}}{D_0 B}\le\frac1{D_0},\qquad\theta=7/64 .
$$
$k$ 在本篇只是旧空间局部展开中的指标。另有 $\mu(a)$，$(a,CD)=1$，$a\asymp U$。设
$$
                 I=X/(b_1 U),\qquad T'=Y/(b_2 U).
$$
两者均 $\gg1$，否则这一项为空。按 285 式 (9)，需估计的本原线性式为
$$
  \sum_{a\asymp U}\mu(a)\mathbf1_{(a,CD)=1}
     \sum_{j,m} F(b_1 a j/X)G(b_2 a m/Y)
           \lambda_\pi(j)\lambda_\pi(m)\, C_s(d b_2 a m) .          \tag{6}
$$
其平方对本原层 $C$ 用 $w_\pi=|R_\pi(1)|^2$ 计，外乘
$Z_0/(V^2 X Y R)$。平方根以前共同的谱外有界系数可以提出，局部选项和二进段仅有小幂个。

若 $s\mid b_2 a$，对每个 $a$ 用 $|C_s|\lesssim R$ 和 285 式 (5)，再在范数上合计，贡献至多
$$
       \lesssim R\left(D_0^{-1}+ S/(\Omega B U^2)\right).
$$
此时 $s\mid D_0$，因为 $s\mid b_2$ 或 $(a,C)=1,\ s\mid a$。前种情形 $B\ge s$，后种 $U\gg s$。这里若 $s\mid b_2$，仅有 $B\ge s$ 还会留下 $R/U^2$，所以对 $U<S^{1/4}$ 的这种情形留到第 4 节。其余均符合 (5)，由 $R\lesssim S^{1/2}$。

以下设 $s\nmid b_2 a,\ U\ge S^{1/4}$。分离 (6) 中 $a/U$ 的光滑权，将 $a$ 放在第二列内。对 $|z_{a,r}|\le1$ 有
$$
 \sum_{m\asymp T'}\left|\sum_{a,r}z_{a,r}
            \mathrm e_{bs}(\lambda d b_2 m a\overline r)\right|^2
             \lesssim (T'+b S)\,U R(1+U R/S).                      \tag{7}
$$
按模 $b s$ 的完整周期正交。即便 $b\mid d b_2$，碰撞仍要求 $a r'\equiv a' r\bmod s$。固定 $a,r'$ 后只有 $O(1+UR/S)$ 个可能的非零乘积 $a'r$，用除数界，故 (7) 不要求 $a$ 与 $b$ 互素。结合第一列和乘积大筛，费用至多
$$
  \lesssim \frac{Z_0}{U}
    \left(1+\frac{S D_0}{\Omega B U^2}\right)
    \left(1+\frac{b S b_2 U}{Y}\right)\left(1+\frac{U R}{S}\right).
                                                                        \tag{8}
$$
无 $\Omega^{-1}$ 部分用 $U\lesssim S,\ b_2\le D_0$，至多
$\lesssim1+bS/Y+R/S+bSR/Y$。其余乘 $\Omega$ 后至多
$$
       \lesssim S/U^3+b S^2/(Y U^2)+R/U^2+b S R/(Y U)
                     \lesssim S^{1/4}+b S^{3/2}/Y .
$$
这给 (5) 的前两项。

## 4. 小公因子只变换第一列

设 $U<S^{1/4}$，固定一个 $a$。在 (6) 的第一列用 [283 式 (4)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md) 的模 1 变换，本原层为 $C$。第二列保持原样。对偶长度为 $I_*=CV^2/I$，归一化前因子为 $\sqrt{I/I_*}$。这是 [285 第 5 节](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 同一第一列的变换，星号下较高双平凡来源的极点可略到任意负幂。将变换核在 $I_1=\alpha I_*$ 的块上作光滑分离，各谱外系数至多 $\lesssim\alpha^{-\theta}$，$\alpha\lesssim1$，超过上端有任意次衰减。因而第一列平方范数代价 $\lesssim I\alpha^{1-2\theta}$；乘积大筛中
$$
             \frac{I_1 T'}{C V^2}=\alpha\frac{T'}I .
$$
该恒等式中没有第二个扭转导子。对 $s\nmid b_2 a$ 用 (2)，合计 $\alpha$ 后按三角不等式对 $O(U)$ 个 $a$ 取和，平方时付 $O(U^2)$。因 $U^2 I T'=X Y/B$，总费用
$$
 \begin{aligned}
   &\lesssim Z_0
      \left(1+\frac{Y b_1}{X b_2}\right)
      \left(1+\frac{b S b_2 U}{Y}\right)\\
   &\lesssim 1+Y/X+b S^{5/4}/Y+b S^{5/4}/X .                         \tag{9}
 \end{aligned}
$$
若 $s\mid b_2$，用 $R$ 代替最后一个括号，得到
$$
       \lesssim R/D_0+R Y/(X b_2)\lesssim 1+Y/X ,
$$
因为 $D_0,b_2\ge s$。这也处理了第 3 节留下的部分。小公因子上 $s\mid a$ 不可能。合并得到 (5)。

## 5. 合计

如 [286 第 5 节](286-averaging-over-one-prime-of-the-level.md)，对 $Z\ge1$ 将 (5) 乘
$V^2 Z^{-1}(1+V^2/Z)^{-D_1}$，谱高合计只损小幂，再合计 $O(Q_0/Z)$ 层。对 $Z\le1$ 的核为 $\lesssim Z^{10}(1+V)^{-D_1}$，取 $D_1$ 足够大。故 (4) 左边除以 $S$ 后，除去已有的 $b$，仅需
$$
 \begin{aligned}
 \frac{XY}{S^3}\left(
       b S^{1/4}+b S^{3/2}/Y+Y/X+b S^{5/4}/X\right)
     &\lesssim b Y/S^{7/4}+b/\sqrt S+Y^2/S^3\\
     &\lesssim b+Y^2/S^3 .
 \end{aligned}
$$
最后用 $2bY/S^{7/4}\le b^2/S^{1/2}+Y^2/S^3$ 及 $b\lesssim S^{1/4}$。因 $Y\le T$，按第 2 节合并 $d$ 即得 (1)。以上对光滑分离、高谱尾、Mellin 频率的截断依次采用 286、285 的次序，原层低位截止和模式截取可在星号的极点截止幂确定后再取充分小。需要光滑的是第一列及各倍段上的外帽，$r$ 的系数允许任意相位。

## 6. 复验范围

[ExternalTwist.lean](ExternalTwist.lean) 核对七条局部命题，包括消去单位后碰撞的必要条件、一次变换的长度、(8)–(9) 的展开、换层合计和末尾的二次不等式。[check_435.py](check_435.py) 逐对核 641904 对，出现 35564 次碰撞。960 个周期中有 420 个约去外素数，逐个比较完整加性平方和与整数计数，容差为 $10^{-7}$ 乘较大的 1 或主尺度。另用有理数核对 33210 个大公因子例、21006 个小公因子例和 19170 次换层的尺度界。均未形式化谱公式及其分析估计。
