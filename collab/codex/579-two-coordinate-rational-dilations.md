# 两个素数坐标上的有理数伸缩

## 1. 带权碰撞估计

沿用 [574 第 1 节](574-removing-repeated-sample-columns.md) 的 $N,S,P,F=N/P,C=NS$、$u,r$ 和标签 $\mathcal I$。只用到
$$
 u\asymp N,\quad r\asymp S,\quad 2KP<u,\quad KF<u,\quad
                    0<|u-lg|<r ,
$$
其中 $K$ 可为固定对数幂。允许两枚素数任取子集。用 $A$ 表示尺度大参数，$\lesssim$ 允许任意指定的小幂。取一张有限表 $\mathcal B\subset(\mathbb Q^\times)^2$，各数的既约分子分母绝对值至多 $A^{O(1)}$。给 $(a,b)$ 一个非负包络 $w_{a,b}$。在 $c=ur$ 的单位群上定义
$$
 E_{a,b;c}(x)=\sum_{(l,g)\in\mathcal I}\varepsilon_{a,b;c,l,g}
    \mathbf1_{x_u=-a/l\bmod u}\,\mathbf1_{x_r=b g/(u-lg)\bmod r},
        \qquad |\varepsilon_{a,b;c,l,g}|\le1 .
$$
本篇在 $a,b$ 的分子或分母与 $c$ 不互素时把整行置零。容许系数随全部标签而变。置
$$
 B_0=\sum_{a,b} w_{a,b}^2,\quad B_1=\sum_a\left(\sum_b w_{a,b}\right)^2,\quad
 B_2=\sum_b\left(\sum_a w_{a,b}\right)^2,\quad B_*=\left(\sum_{a,b}w_{a,b}\right)^2 .
$$
则
$$
 \boxed{\displaystyle
 \sum_{c,x}\left|\sum_{a,b}w_{a,b}E_{a,b;c}(x)\right|^2
       \lesssim C N\left(B_0+\frac{F B_1}S+\frac{B_2}N+\frac{B_*}S\right).} \tag{1}
$$
例如沿 $(a,b)=(h,h)$ 取不超过 $S$ 个不同的有理数，括号是 $O(B_0)$。一般地，整表至多 $S$ 对、固定 $a$ 至多 $S/F$ 个 $b$、固定 $b$ 至多 $N$ 个 $a$ 也足够。这些基数均允许乘固定对数幂。

先记录 [576 第 2 节](576-mixed-coordinates-on-the-sample.md) 的带权推论。对两张有理数表 $v,x$，高度同上，每一张内无重复，有
$$
     \sum_y \left|\sum_{v x=y}\alpha_v\beta_x\right|^2
                  \lesssim\sum_v|\alpha_v|^2\sum_x|\beta_x|^2 .      \tag{2}
$$
确实，先分正负号。用该节的独立单位圆变量，左侧是两个多项式乘积的平方均值，Cauchy 后分别用该节带系数的四次矩证明。合并符号只付常数。

## 2. 先查第二个有理等式

展开平方并取绝对值，两组标签记作 $(a,b,l,g)$ 与 $(a',b',l',g')$。所需同余是
$$
       \frac a l\equiv\frac{a'}{l'}\pmod u,\qquad
       b\,\frac g{u-lg}\equiv b'\,\frac{g'}{u-l'g'}\pmod r .        \tag{3}
$$
若第二条在 $\mathbb Q$ 上成立，则把这一有理等式改在 $u$ 上读。因为 $l,g$ 均在模 $u$ 下可逆，得到 $b/l\equiv b'/l'\bmod u$。由第一条必有
$$
                         a/b\equiv a'/b'\pmod u .
$$
对固定 $u$ 及比值类 $i$，令
$w_i(b)=\sum_{a:\ a/b\equiv i\bmod u} w_{a,b}$，略去不合单位条件的标签。这里可只检验模 $u$ 的条件。表 $g/(u-lg)$ 无重复，因为既约且分子为正，恢复带符号的分母后即知 $l$。用 (2) 得这一类的加权碰撞数 $\lesssim N\sum_b w_i(b)^2$。

展开 $\sum_{u,i,b}w_i(b)^2$，同一个 $a$ 至多付 $O(N)$ 个 $u$。对固定 $b$ 的不同 $a,a'$，所选 $u$ 整除 $a-a'$ 的非零分子，只有除数级选择。因此该和 $\lesssim N B_0+B_2$。再任取 $r$，本类总费用
$$
                   \lesssim S N(N B_0+B_2).
$$

## 3. 余下的素因子

第二条在 $\mathbb Q$ 上不成立时，给定标签与 $u$ 后，只有除数级个 $r$。

* 若第一条是有理等式，对 $a$ 用权 $\sum_b w_{a,b}$，在 $1/l$ 表上用 (2)，费用 $\lesssim P B_1$。另有 $g,g'$ 的 $\lesssim F^2$ 和 $u$ 的 $O(N)$ 种选择，故合计 $\lesssim N^2 F B_1$。
* 若第一条也非有理等式，给定全部标签后先有除数级个 $u$，再有除数级个 $r$。两份 $(l,g)$ 与权只付 $\lesssim N^2 B_*$。

三类相加即 (1)。本证明保留了 $g$ 的正号和 $l\ne0$。若只在第二式取模 $r$ 后试图再换到模 $u$，就没有第 2 节的比值限制。

[程序](check_579.py) 枚举 81 对伸缩参数，核对 65,046 个有序碰撞及带符号平方，其中 4,752 个碰撞在第 2 节只有模 $u$ 的比值相等。[TwoCoordinateRationalDilations.lean](TwoCoordinateRationalDilations.lean) 检查 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_579.py`。解析估计待独立复核。
