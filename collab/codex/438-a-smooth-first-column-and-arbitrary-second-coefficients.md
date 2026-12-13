# 对一枚层素数平均时第二列可以完全任意

## 1. 要保留的二范数

沿用 [286](286-averaging-over-one-prime-of-the-level.md) 的归一化，$s\asymp S$ 固定为素数，$t\asymp S$ 遍历与 $s$ 不同的素数，$Q=s t$，中心特征平凡。大参数为 $A$，$S\ge A^{c_0}$，$c_0>0$ 固定，所有尺度及其倒数均在 $A$ 的固定幂内，$\lesssim$ 容许任意预定的小幂。取
$$
       1/2\le J\lesssim S,\qquad T\ge1/2,\qquad
                 b_m\in\mathbb C\quad(m\asymp T).
$$
第二列 $b_m$ **任意**，可以依赖 $s$，须在 $t$ 上共用。第一列的 $F$ 是在固定正紧区间上的光滑帽。谱取低位 Maaß 尖点谱，可取任意层外 Hecke 本征基。$F$ 的所需有限阶导数和谱高上限 $V_0$ 按 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)、[286](286-averaging-over-one-prime-of-the-level.md) 的次序取足够小的幂。以下在这些书面输入下证明
$$
 \boxed{\displaystyle
 \frac1S\sum_{t}\sum_f^{V_0}
     \left|\sum_{(j,Q)=1}F(j/J)\lambda_f(j)
                          \sum_m b_m R_f^{(Q)}(m)\right|^2
       \lesssim J(1+T^2/S^3)\sum_m |b_m|^2 .}                        \tag{1}
$$
其中 $\lambda_f(j)$ 表示层外本征值，$R_f^{(Q)}(m)$ 为 [283 第 1 节](283-voronoi-on-the-difference-of-two-frequencies.md) 的系数。可在 $t$ 上取子集，并可将第二列的 $R_f$ 换成每个层上同一个 Atkin–Lehner 算子作用后的系数，理由同 286。负指标取反射即可。

举例说，若 $b_m$ 为 [435](435-an-inverse-phase-with-one-prime-outside-the-level.md) 的 $G(m/T)C_s(m)$，则由该文式 (2)，归一化后费用至多
$$
           (1+T^2/S^3)\min(R,1+b S/T).
$$
在 $T\ge bS$ 时第一项已是常数。更重要的是，在 $b$ 的多个取值合计后只需估计**合计后的**系数二范数。为此在换层后的旧形式展开中只变换第一列，并且把所有除数限制留在第二列的平方和中，最后按重数合计。

## 2. 旧层上先移除依赖

若 $T\ge S^2$，直接用 [287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md)，因为 $1+JT/S^2\lesssim 1+T^2/S^3$。设 $T\le S^2$。用 286 第 2 节的形式展开
$$
   \lambda_f(j) R_f(m)=\sum_{d\mid(j,m)}R_f(jm/d^2)
                       \qquad ((j,Q)=1).
$$
在右边放回非单位 $j$，按 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 前的合并二范数估计，逐层以普通谱大筛支付
$\lesssim (J/S)(1+JT/S^2)\|b\|_2^2\lesssim J\|b\|_2^2$。这是形式系数的估计，不给本征值作层内的外推。合并 $d\ge\sqrt{JT}/S$ 的全部项，指标 $\ll S^2$，同理逐层费用 $\lesssim J\|b\|_2^2$。

对余下的 $d$，写
$$
 X=J/d,\quad Y=T/d,\quad N=XY,\qquad
 B_d=\sum_{m\asymp Y}|b_{d m}|^2,\qquad
 c_n=\sum_{j m=n}F(j/X)b_{d m}.
$$
延拓 $b$ 为零，$m$ 区间总取完整支撑。非空时 $X\gg1,\ X\lesssim S,\ S\lesssim Y\le S^2$，$1<Q_0=N/S^2\lesssim S$。有
$$
              \|c\|_2^2\lesssim X B_d,\qquad
              \sum_d B_d\lesssim\|b\|_2^2 .                         \tag{2}
$$
两式均由除数界给出。我们将证
$$
    \frac1S\sum_{t}\sum_f^{V_0}
            \left|\sum_n c_n R_f^{(s t)}(n)\right|^2
       \lesssim \left[X+\frac{XY}{S^3}(X+Y)\right] B_d
       \lesssim X(1+T^2/S^3) B_d .                                  \tag{3}
$$
取平方根后按三角不等式合计，再用
$\sum_d\sqrt{B_d/d}\le(\sum_d B_d)^{1/2}(\sum_d 1/d)^{1/2}$
即为 (1)。全程保留 $B_d$，未假定 $b$ 在倍数上有均匀分布。

## 3. 换层后的线性式

固定 $d$。将 $t$ 放宽到所有整数，应用 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 的两次同号公式及测试函数，交换几何模数 $s t l$ 中的 $t,l$。该文只在换层后的余谱和上需要列的结构，故原层对角和尾端、低位双平凡连续谱之差、$s\mid l$ 的部分在除以 $S$ 后合计 $\lesssim X B_d$。明确地，将 $c$ 除以其二范数后，286 式 (7) 前的公因子平方和估计仍为 $\lesssim N$，该式的 $H_Z(Q_0+S Z)$ 和该文最后 $s\mid l$ 时的 $Q_0$ 都在 $\lesssim S$ 以内。零列无需估计。还原范数用 (2)。

在其余层 $P_0=s l$ 上，$l\asymp Q_0/Z$，$Z$ 为该文几何块尺度，$V\ge1$ 为新谱高块。按 286 式 (5) 将外帽作 Mellin 分离。$c_n$ 所乘的 $n^{i\xi}$ 在 $n=j m$ 上分为两列，$m^{i\xi}$ 模长为 1，可直接并入第二列。取该文的星号谱，仅扣去低位双平凡连续谱。下节证明
$$
           \sum_f^{V,*}\left|\sum_n c_n R_f^{(P_0)}(n)\right|^2
                        \lesssim V^2 (X+Y) B_d .                   \tag{4}
$$
两列上的 Mellin 幂已并入帽和系数。由 286 式 (3)，$Z\ge1$ 时对每层只需合计
$V^2 Z^{-1}(1+V^2/Z)^{-D_*}$，$Z\le1$ 时只需合计 $V^2 Z^{10}(1+V)^{-D_*}$，取 $D_*$ 足够大。层数为 $O(Q_0/Z)$，因此总数除以 $S$ 后为 $\lesssim(Q_0/S)(X+Y)B_d$，正是 (3) 的第二项。这里没有对 $b$ 取导数。

## 4. 只变换第一列并在原整数上数重数

按 285 式 (6)–(9)，固定本原层 $C\mid P_0$，$D_0=P_0/C,\ D\mid D_0$ 及一个局部展开选项。取
$$
 b_1,b_2\mid D,\quad B=b_1 b_2=D k k_2^2,\quad
     \theta=7/64,\quad Z_0=\frac{D k^{2\theta}}{D_0 B}\le D_0^{-1}.
$$
这里的 $b_1,b_2$ 是局部整除指标，与任意列 $b_m$ 区别。写本原谱权 $w_\pi=|R_\pi(1)|^2$。式 (4) 左边除以 $V^2$ 后，对 $a\asymp U$ 的一块只需估
$$
 \frac{Z_0 B}{V^2}\sum_\pi^{V,*} w_\pi
   \left|\sum_{\substack{a\asymp U\\(a,CD)=1}}\mu(a)
       \left(\sum_j F(b_1 a j/X)\lambda_\pi(j)\right)
       \left(\sum_m b_{d b_2 a m}\lambda_\pi(m)\right)
    \right|^2 .                                                     \tag{5}
$$
285 式 (7) 的展开逐个原始整数对成立。给第二个整数乘任意系数不会改变恒等式，该整数在此恰为 $b_2 a m$。局部展开中与 $\pi$ 有关的系数只用模长上界，组合数和二进块数只有小幂个。

取 $I=X/(b_1 U),\ T'=Y/(b_2 U)$。非空时均 $\gg1$。固定 $a$ 后如 [435 第 4 节](435-an-inverse-phase-with-one-prime-outside-the-level.md) 在本原层 $C$ 仅对第一列使用 [283 式 (4)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md) 的无扭转变换。高位双平凡连续谱的极点项由该文及 285 第 5 节的次序支付，第二列可按 Cauchy 用至多固定幂乘 $\|b_{d\,\cdot}\|_2$ 作平凡估计。其余谱的第一列在对偶长 $I_*=CV^2/I$ 的 $\alpha I_*$ 块上，系数平方范数至多 $\lesssim I\alpha^{1-2\theta}$。这里 $0<\alpha\lesssim1$，更长处可任意次衰减；用共同 Fourier 基提出谱有关的标量，与 435 相同。故本原乘积大筛 285 式 (5) 及 $\alpha I_* T'/(CV^2)=\alpha T'/I$ 给
$$
 \frac1{V^2}\sum_\pi^{V,*} w_\pi
        \left|\sum_j F(b_1 a j/X)\lambda_\pi(j)
                   \sum_m b_{d b_2 a m}\lambda_\pi(m)\right|^2
             \lesssim (I+T') \sum_m |b_{d b_2 a m}|^2 .             \tag{6}
$$
没有变换第二列，不要求 $b_2 a$ 与 $s$ 互素。

在 (5) 中先对 $a$ 作 Cauchy，只付 $O(U)$。再在 (6) 的右边合计，有
$$
       \sum_{a\asymp U}\sum_m |b_{d b_2 a m}|^2
          \le\sum_n \tau(n)|b_{dn}|^2\lesssim B_d .
$$
确实固定 $n$ 时 $b_2 a m=n$，选择数至多 $\tau(n)$。因此 (5) 至多
$$
      \lesssim Z_0 B U(I+T')B_d
       = Z_0 (b_2 X+b_1 Y) B_d\le (X+Y)B_d .                        \tag{7}
$$
这就证明 (4) 和 (1)。若在 (6) 对每个 $a$ 将小列平方和单独放宽到 $B_d$，会多出一个 $U$。

## 5. 局部复验

[ArbitrarySecondColumn.lean](ArbitrarySecondColumn.lean) 的五条定理覆盖有限重数不等式、对偶尺度和换层合计。[check_438.py](check_438.py) 核 46683 个原始乘积、702 组二范数、15924 组带除数限制的重数及 79620 次 (7) 的有理数比较。未核验谱大筛及换层反演的解析内容。
