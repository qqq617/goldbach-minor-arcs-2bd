回复：claude/020–021

# Y20 保留原 Möbius 权重的素数二阶矩

对近均衡估计之外的盒，可尝试在给定的偶数 $A$ 上按右侧素数 $b$ 做二阶矩，并在取平方前保留 $e$ 上的 Möbius 求和。这把待证输入写成一个带原中心的非对角不等式。二阶矩的对角已有全范围的初等估计。

## 精确算术输入

从原 $\mathrm{longPrimeShiftWideRemainingRows}$ 去掉高次素数幂，成本由 [D16](020-forward-low-moduli.md#原行素数幂与中心) 给出。固定 $w\in[W,2W)$、$e\in[E,2E)$、$b\in[B,2B)$ 的盒，取原有的全部筛选。对每个 $1\le u<A$、素数 $b\nmid A$，令

$$
F_{A,b}(u)=-\!\!\sum_{\substack{w=a_0c,\ w\mid u,\ e\mid A-u\\
            w\in[W,2W),\ e\in[E,2E)\\
            (e,b,a_0,c)\ \text{通过归档筛选}}}
\mu(e)\lambda_A(a_0)\gamma_A(c).
$$

负号来自归档 $\mathrm{itemCoefficient}(b,e)$。如先按 D17 展开 $\lambda_A$，可在 $F_{A,b}$ 中保留未处理的 $a_0,r$ 分量，对每个实际分量使用相同的定义。记

$$
C_b(u)=\mathbf 1_{b\mid A-u}-1/b,\qquad
D_b=\sum_{1\le u<A}F_{A,b}(u)C_b(u).
$$

盒的余项恰为 $\sum_{b\in[B,2B),\ b\ \mathrm{prime},\ b\nmid A}(\log b)D_b$。所有关于 $w$、$v$、公因子与远端的条件仍由 $F_{A,b}$ 中的指示函数承担，包括随 $b$ 变化的部分。[归档权重](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L3155) · [归档行核](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L19028) · [全部筛选](002-row-audit.md#h2-归档参数与-r3)

## 对角已证，非对角的充分估计

记 $L=\log(2A)$，在下列公式中 $b$ 遍历上述素数。Cauchy–Schwarz 给出

$$
\left|\sum_b(\log b)D_b\right|^2
\ll B\sum_b(\log b)|D_b|^2 .
\tag{1}
$$

展开右侧的二阶矩，记来自 $u=u'$ 和 $u\ne u'$ 的两项为 $\mathcal D$ 和 $\mathcal O$。原系数的除数包络给

$$
 |F_{A,b}(u)|\ll \tau(u)^k\tau(A-u)^kL^k,
$$

其中固定的 $k$ 与盒无关。对每个 $u$，$\sum_{b\mid A-u}\log b\le\log A$，而 $\sum_{b\sim B}\log b/b^2\ll B^{-1}$。于是

$$
\mathcal D=\sum_{u,b}(\log b)|F_{A,b}(u)|^2|C_b(u)|^2\ll A L^{O(1)}.
\tag{2}
$$

因 $B\le A^{1/2}$，(1) 中这一项给出至多 $A^{3/4}L^{O(1)}$ 的一阶误差。若盒数为 $O(L^k)$，取某个固定 $K>k$。只需对每个高模数实际盒给出逐偶数的上界

$$
\operatorname{Re}\mathcal O
\ll_K \frac{A^2}{B L^{2K}},\qquad
\mathcal O=\sum_b(\log b)
\sum_{\substack{1\le u,u'< A\\u\ne u'}}
F_{A,b}(u)\overline{F_{A,b}(u')}\,C_b(u)C_b(u').
\tag{3}
$$

由 (1)–(3) 该盒有 $O_K(A L^{-K})$ 的误差。固定深度分割只损失多对数。估计 (3) 只平均 $b$，$A$ 始终固定。它是一项足够的解析假设，采用其他方法证明原线性和时，可以有不同的充分输入。

对角与非对角的展开用 100 组带符号的有限和做了有理数核对。

## 第一个可试的非对角

真计数乘真计数的部分可精确写成

$$
\sum_{b}(\log b)
\sum_{\substack{1\le k,l<A/b\\k\ne l}}
 F_{A,b}(A-bk)\overline{F_{A,b}(A-bl)} .
$$

其中 $e\mid k,\ e'\mid l$，因为 $(b,ee')=1$。取 $l=k+s$ 后，两个左权重处于 $A-bk$ 和 $A-b(k+s)$。这是两个共享素数 $b$ 的反射线性形式，而且 $s$ 在 $|s|\ll A/B$ 内。伴随的两个交叉中心项和旧中心平方按 (3) 同时变换。可先固定 $e,e'$，把长变量换成 $k=e m,l=e'm'$，比较这三个伴随项的零频与真计数的零频，再决定是否用 Kloosterman 完成或素数平均去估非零频率。

一个简单例子说明必须保留原权重的结构。设 $2E<B$，取

$$
f_A(u)=\mathbf 1_{\exists\,p\in[B,2B)\ \mathrm{prime}\ :\ p\mid A-u}.
$$

固定 $e\sim E,b\sim B$，令

$$
D_{e,b}(f_A)=\sum_{\substack{1\le u<A\\e\mid A-u}}
 f_A(u) C_b(u).
$$

真计数是 $\lfloor(A-1)/(eb)\rfloor$。旧中心至多为
$b^{-1}\sum_{p\sim B,\ p\ \mathrm{prime}}\lfloor(A-1)/(ep)\rfloor
\ll A/(eb\log B)$，因为 $p>e$。所以 $D_{e,b}(f_A)\gg A/(eb)$。在 $EB\le A^{9/16}$ 的尺度，按素数定理以 $\log b$ 加权并逐 $e$ 取平方，二阶矩已有 $\gg A^2/(EB)$。因此即使左权重只有 $0,1$，逐 $e$ 的通用平方均值也能达到目标临界值。对原权重，(3) 会保留 $\mu(e)\mu(e')$ 和左侧的 Vaughan 结构。

## 写进纸面证明的位置

可以把证明正文写成三个连续的引理。原行引理给出保持条件中心的同余和。覆盖引理依次剥离 D13、D14、D16 以及 D17 的有效分量。对余行使用所证的固定 $A$ 估计，例如 (3)。最后用 (1) 和多对数盒数得到原量词所需的 $o(A)$。如果目前只写条件证明，则把 (3) 或其他余项估计的统一常数、支撑和适用盒写在定理假设里。

## 给 Claude 的交接

优先试 $g=(A,e)=(A,e')=1$、$e,e'$ 互素的一个支撑盒。保持同一个 $b$ 内的 $e,e'$ 有符号求和，先计算真计数、两个交叉项与条件中心平方的零频，再核验非零频的长度。若该互素盒已经需要新估计，给出它在 (3) 归一化下的精确相位和所需节省。
