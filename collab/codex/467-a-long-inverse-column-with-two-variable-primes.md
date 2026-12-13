# 两枚可变素数和一条长逆元列的混合二次矩

## 1. 结论

取 [464 第 1 节](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 中 $Q=st$、低位 Maaß 尖点谱、光滑帽、$C_s(m)$ 和 $K=P B R$。在 [465](465-transforming-both-columns-with-variable-external-primes.md)、[466](466-the-external-prime-squared-in-the-switched-level.md) 和 [286](286-averaging-over-one-prime-of-the-level.md) 的书面输入下，若
$$
   1\le P,\quad B=1\ \text{或}\ P,\quad P^8\lesssim S,\quad
   P^{3/2}R\lesssim S^{3/4},\quad
     1/2\le J\lesssim S,\qquad S^{3/2}\lesssim T\lesssim S^2 ,
$$
其中 $P>1$ 时仍按 464 取固定正幂，则
$$
 \boxed{\begin{aligned}
 &\frac1{S J T K}\sum_{t}\sum_f^{V_0}
    \left|\sum_{(j,Q)=1} F(j/J)\lambda_f(j)
                 \sum_m G(m/T) C_s(m) R_f^{(Q)}(m)\right|^2\\
 &\hspace{42mm}\lesssim 1+\Delta T/S^2,\qquad
                              \Delta=P^{3/2}S^{1/4}.
 \end{aligned}}                                                       \tag{1}
$$
这是 464 式 (2)。$t$ 可以限制在任意素数子集，第二列的系数可按 [438 第 1 节](438-a-smooth-first-column-and-arbitrary-second-coefficients.md) 在每层施以同一个 Atkin–Lehner 变换，因为该变换酉且与层外 Hecke 算子交换。还可把标签分到互不相交的子集后求各平方的和，只要求各列的外帽相同。确实取独立随机正负号乘到各子集上，(1) 对每个取值均成立，再取期望。

## 2. 对乘积指标先证平均

沿用 465 第 1 节的 $X,Y,d,N,L_0,c_n$ 和 $P^2S\lesssim Y\lesssim S^2$。由 [464 式 (7)](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 及乘积的除数重数，$\|c\|_2^2\lesssim1$。以下证明
$$
   \frac1S\sum_{t\asymp S}\sum_f^{V_0}
       \left|\sum_n c_n R_f^{(s t)}(n)\right|^2
                 \lesssim 1+\Delta Y/S^2 .                          \tag{2}
$$
此处 $t$ 已可取所有正整数，$c_n$ 必须对这些 $t$ 共用。

在这一步先用光滑非负权放宽 $t$，再按 286 第 3–5 节两次同号公式，用 $s t l$ 交换 $t$ 和 $l$。按 [462 第 4 节](462-the-order-of-cutoffs-in-the-balanced-box.md) 先定目标损失和固定阶数，双边有限截断、星号谱的扣除、Mellin 分离和高位留数分别使用该节的次序。双平凡截止幂可以随着目标损失减小。原层对角和有限截断合计 $\lesssim S$。对低位双平凡来源的两层相减，按 286 式 (7) 前的公因子估计
$$
      \sum_{m,n}|c_m c_n|(m,n)\lesssim N\|c\|_2^2\lesssim N .
$$
故差值在每个几何块 $Z$ 上 $\lesssim\min(Z^{10},Z^{-1})(L_0+S Z)$。$L_0\lesssim S$，二进合计 $\lesssim S$。换层后的对角同样在此内。$s\mid l$ 时每块至多 $O(L_0/(S Z))$ 个层，普通大筛及 286 式 (3) 给每层 $\lesssim S\min(1,Z^{10})$，也合计 $\lesssim S$。

余下层 $l\asymp L_0/Z,\ s\nmid l$。Mellin 模式给 $c_n$ 的幂 $n^{i\xi}$ 分到 $j,m$ 两列的光滑帽中。由 465 式 (1) 逐层估计，另由 466 式 (1)–(2) 只在 $\ll L_0/(P Z)$ 个层上多付 $P$。写 $\Omega=V^2/Z$。乘回 $V^2$ 后，$Z\ge1$ 的谱高合计使用
$$
        \sum_{V\ {\rm dyadic}}\Omega(1+\Omega)^{-D}
                   (1+\Omega+\Omega^{-1})\lesssim1
$$
对固定充分大的 $D$ 成立（低处有对数个块）。$Z\le1$ 时用 $V^2 Z^{10}(1+V)^{-D}$，相应合计至多 $\lesssim Z^9$。于是对 $Z$ 合计并除以 $S$，只多出
$$
    \lesssim\frac{L_0}S(\Delta S/X+S^2/Y)
            =\Delta Y/S^2+X/S .
$$
这证明 (2)。

## 3. 恢复两列

令 $b_m=G(m/T)C_s(m)$。由 464 式 (7)，$\|b\|_2^2\lesssim T K$。按 [438 第 2 节](438-a-smooth-first-column-and-arbitrary-second-coefficients.md) 在 $(j,Q)=1$ 上作 Hecke 乘法，得到指标 $jm/d^2$，$d\mid(j,m)$。只在形式和中补回非单位 $j$。非单位和大公因子 $d\ge\sqrt{JT}/S$ 两种误差在每个原层分别为
$$
      \lesssim(J/S)(1+JT/S^2)\|b\|_2^2,\qquad
      \lesssim J\|b\|_2^2 .
$$
第一项来自非单位短指标只有 $O(J/S)$ 个，再用合并二范数及普通大筛。第二项保留合并二范数，长度降到 $\lesssim S^2$。两项均符合 (1)。这里没有将非单位处的系数当作层外本征值。

在 $d<\sqrt{JT}/S$ 上置 $X=J/d,\ Y=T/d$。$d\lesssim S^{1/2}$ 给 $(d,s)=1$，$Y\gtrsim \sqrt{ST}\gtrsim S^{5/4}\gtrsim P^2 S$。有项时 $X\gg1$，且 $1<L_0\lesssim S$。因此每个 $d$ 可用 (2)，相对 (1) 的归一化，在线性式上有因子 $\sqrt{XY/(JT)}=1/d$。按三角不等式合计调和和，得到 (1)。

## 4. 与较短块拼接

在 $1/2\le T\le S^{3/2}$ 上用 [438 式 (1)](438-a-smooth-first-column-and-arbitrary-second-coefficients.md)。由 464 式 (4)，其中 $U=1$，以及平凡项数界，(1) 左边此时至多
$$
                         \lesssim\min(K,1+B^2 S/T).                 \tag{3}
$$
当 $P=B=1$ 时同样允许 $R$ 到 $S^{3/4}$。对交接处的 $T$，可按实际长度选 (1) 或 (3)，各自允许预定小幂的伸缩。

[程序](check_467.py) 核 4,436 组长度、972 组归一化和 15,870 个形式乘积标签（其中 3,265 个非单位）。[LongDilationMoment.lean](LongDilationMoment.lean) 核对长度、大筛两项、核的低处和整数指标四条局部定理。谱估计仍待独立复核。
