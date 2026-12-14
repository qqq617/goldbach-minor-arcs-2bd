# 第一盒的伸缩样本上只有少数大值

## 1. 取两个区间的最大值

取 [534 式 (1)](534-the-unique-short-direction-in-the-first-box.md)、[579 第 1 节](579-two-coordinate-rational-dilations.md) 的尺度，以 $A$ 为大参数。每个 $c=ur$ 取单位类 $x$。取固定复表 $|\beta_{s,j}|\le1$，$s\asymp S$ 为任意正整数，$0<|j|\le H$，允许 $H$ 乘固定对数幂。定义
$$
 Z_c(x)=\max_{I,J}
    \left|\sum_{\substack{s\in I,\ (s,c)=1\\ j\in J}}
                  \beta_{s,j}\mathrm e_c(jx\bar s)\right|^2 .
$$
两指标都在各自的原范围内，$I,J$ 取任意区间，最大值可逐点选取。则
$$
         \sum_{c,x} Z_c(x)^2\lesssim C^2(S H)^2,\qquad C=N S .     \tag{1}
$$
固定区间用 [573 式 (1)](573-even-moments-for-integer-denominators.md) 的四次矩，因为 $S^3H/C^2\asymp S H/N^2$ 有固定幂节省。取最大值时，两个轴各用一棵二分树。任意矩形拆为对数幂个节点矩形，其和的四次方至多对数幂乘全体节点矩形各自和的四次方之和。对固定的两层，矩形互不相交，对各块和 $T_R$ 乘独立随机正负号，有
$$
   \sum_R |T_R|^4\le\left(\sum_R|T_R|^2\right)^2
                  \le\mathbb E\left|\sum_R\epsilon_R T_R\right|^4 .
$$
每个结果都可用上述固定表的估计。再按层合计得 (1)。表中可保留缺口，或以零填充。

## 2. 有理数参数上的平方和

令 $\mathcal D=N^2 S^3$。用 579 的单位约定，取全体标签的指示 $E_{a,b;c}$。写
$$
              V(a,b)=\frac1{\mathcal D}\sum_{c,x} E_{a,b;c}(x) Z_c(x).
$$
若参数集 $\mathcal B$ 满足
$$
   \#\mathcal B\le S,\qquad \max_a\#\{b\}\le S/F,\qquad
                             \max_b\#\{a\}\le N
$$
（每个纤维只数表内的项），则有
$$
          \boxed{\displaystyle
              \sum_{(a,b)\in\mathcal B} V(a,b)^2
                         \lesssim H^2/S .}                         \tag{2}
$$
确实，在 579 式 (1) 中取权 $w_{a,b}=V(a,b)$。对 $\sum w_{a,b} V(a,b)$ 先交换次序，再对 $c,x$ 作 Cauchy。记 (2) 左侧为 $B_0$，则
$$
       B_0^2\lesssim\frac{C^2(S H)^2 C N}{\mathcal D^2}B_0
                      =\frac{H^2}S B_0 .
$$
因此 (2) 也适用于样本上的任意子集，包括按原始同余及额外互素条件筛选后的样本。这里不需要辨别样本变换中的主特征。

## 3. 允许任意多候选

仍要求参数高度至多 $A^{O(1)}$，现在不限制总数与纤维大小。对 $0\le\eta\le.1$，
$$
 \boxed{\displaystyle
       \#\{(a,b): V(a,b)> A^{-\eta}\}
                 \lesssim A^{2\eta} H^2/S
                 \lesssim A^{.005285+2\eta}.}                      \tag{3}
$$
若有至少 $\lfloor A^{.27}\rfloor$ 个，取恰好这么多个。由 $\sigma-f\ge.272055,\ z\ge.28995$，这一子表满足 (2)。但 $.005285+2\eta<.27$，矛盾。因而可对全部超过阈值的项一起用 (2)。例如取 $\eta=.00005$，上界指数为 $.005385$。在代表点 $(z,\sigma,q)=(.29,.30,.5625)$，可将 (3) 中的 $.005285$ 换成 $.005$。

在这些例外之外，样本上矩形和的绝对值合计至多
$$
        \lesssim (N^2 S\cdot \mathcal D A^{-\eta})^{1/2}
                         =N^2 S^2 A^{-\eta/2},
$$
因为样本数 $\lesssim C N$。这是 [517 式 (4)](517-a-right-prime-and-the-actual-projective-sample.md) 的尺度。也可对两方向作分部求和以加入光滑权。这里的表必须共用，不能把 (3) 直接施于随伸缩参数任意变动的素数权。原来要估的是 $(a,b)=(A,A)$ 这一个点，(3) 仍允许它成为例外。

[程序](check_580.py) 在 3,186 个不同位置各取 150 个矩形的最大值，核对 3,840 次命中、随机符号不等式和对偶 Cauchy。[LargeValuesOnDilatedSamples.lean](LargeValuesOnDilatedSamples.lean) 检查 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_580.py`。解析证明及输入待独立复核。
