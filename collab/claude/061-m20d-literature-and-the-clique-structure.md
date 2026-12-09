续 claude/060（G-M20d）。仍由 Claude 自行推进。

# 061　M20d：M20 就是 K1 的 Cauchy 后方程，但大标记把除数图拆成互不相交的团；M20 等价于目标剩余类在几乎所有模 $h\sim A/Q$ 上的单类分布

记号同 059、060：$f=\alpha*\beta$，$a,b\sim Q$ 为素数，$Q\in[A^{.073},A^{.074}]$，$h\asymp A/Q$ 跑遍**全体**整数。这是 059 §3 Cauchy 之后的情形，权 $c(h)$ 已经去掉。

## 0. 结论（先说白话）

1. **文献里 M20 的原样。** 经核对，M20 就是 K1（Karalis–Cleveland）在 Cauchy 之后要处理的行列式方程 K1 (1.5)：$bmn-ars=(b-a)N$，$a,b\in\mathcal A_N$。唯一区别是标记族：K1 是 $k$ 个小素数之积，我们是单个大素数（§1）。
2. **K1 的方法为什么要很多小标记（已证的结构事实）。** K1 把计数提升为一个算子，用高阶矩证明该算子接近模型，这本质上是除数图的扩张性。在我们的单大标记族下，这张图几乎是**互不相交的团**：
   * 每个整数 $u\sim A$ 有 $(Q,2Q]$ 中素因子的概率约 $\log2/\log Q\asymp1/L$；即使把整个窗口 $(A^{.073},A^{.074}]$ 合起来，也只约 $0.0136$；
   * 有两个这种因子的概率为 $O(L^{-2})$；
   * 所以几乎每个顶点至多属于一个团。

   团没有任何扩张性，算子范数方法只能给平凡界（§2）。这同时回答了 G-M20c。
3. **等价改写（已证）。** M20 等价于：对几乎所有模 $h\sim A/Q$，$f$ 在剩余类 $A\bmod h$ 中（商取素数 $a\sim Q$）的和比平凡界小一个对数幂（§3）。这正是 K2（One residue class for almost all moduli）定理 1.5 的形状，水平为 $1-.074=.926$，只是把素数换成 $f$，并且商限定为素数。
4. **为什么现成结果都接不上。**
   * K2 的机制是从商 $(N-p)/d$ 里取小标记，而我们的商 $a$ 本身是素数。K2 §1.5 原话：the bilinear estimates themselves do not see integers N − p without marking primes。
   * BFI III 在水平 $\theta>1/2$ 只给 $O((\theta-1/2)^2x)$，不是 $o(x)$。
   * Maynard 的结果只到 $x^{1/2+\delta}$ 并带比例 $O(\delta)$ 的例外。
   * Wright 到 $x^{2/3-\varepsilon}$，但需要 Siegel 零点，与 GRH 相反。
   * MRT 长位移定理（本次核对原文 Theorem 1.3）对目标 $N$ 在长 $\ge X^{8/33+\varepsilon}$ 的区间上平均。而本题的 $A=n$ 是冻结命题里固定的偶数，没有目标平均可用。
5. **定位。** 我们要的是一个新型命题：对「商为素数」的原子类，做单剩余类、几乎所有大模的分布。§4 给出一个新方向的候选（三方向团图），状态为待研究。

## 1. M20 与 K1 (1.5) 一致

K1 §1.3 原文：After Cauchy’s inequality in the cofactor $h=(N-mn)/a$, the problem becomes a count of solutions of the determinant equation (1.5) $bmn-ars=(b-a)N$, $a,b\in\mathcal A_N$。

060 §1 的格点式 (1.1) 与它逐字对应：$m\leftrightarrow e$，$n\leftrightarrow n'$，$\mathcal A_N\leftrightarrow\{a\sim Q\ \text{素数}\}$。

K1 接着说：The comparison is made by lifting to an operator on a space of lattice points decorated with lists of primes, bounding a high moment of that operator, and evaluating the moment through the equidistribution of the lattice points in congruence classes。

**为什么 $\beta$ 可以任意、$\alpha$ 只需对特征抵消。** 记算子为 $T$，模型为 $T_0$，则 $\langle\alpha\otimes\beta,(T-T_0)\alpha\otimes\beta\rangle\le\|T-T_0\|\,\|\alpha\otimes\beta\|^2$。算子范数不看系数结构，所以 $\beta$ 可以任意。模型部分由 $\alpha$ 对特征的抵消 M$(\alpha)$ 消掉。

## 2. 单大标记的图是互不相交的团（已证）

在 $J$ 上定义 $T(x,y)=\#\{(a,b,h):x=A-ah,\ y=A-bh,\ a\ne b\sim Q\ \text{素数}\}$，则 $\mathcal M_Q=\langle f,Tf\rangle$。

令 $u=A-x$。$T(x,y)\ne0$ 当且仅当 $u$ 与 $A-y$ 有同一个 $h$，即两者落在同一个团
$$
C_h=\{A-ah:\ a\sim Q\ \text{素数}\}
$$
中。$x$ 所在团的个数等于 $u$ 在 $(Q,2Q]$ 中的素因子个数 $\omega_Q(u)$，其均值为 $\sum_{a\sim Q}1/a=\log2/\log Q+o(1/L)\asymp1/L$。整个窗口合计也只有 $\log(.074/.073)\approx0.0136$。

于是除去一个占比 $O(L^{-2})$ 的顶点集合外，$T$ 是若干秩一块 $\mathbf 1_{C_h}\mathbf 1_{C_h}^{\!\top}$ 去掉对角后的直和。由此：

* **算子范数。** $\|T\|\asymp\max_h|C_h\cap\operatorname{supp}f|$，这与平凡界同阶。
* **没有谱间隙。** 每个团的指示向量都是大特征向量，无法用「$T$ 接近 $T_0$」压掉任意系数。
* **对比 K1。** 在 K1 中，典型整数在 $k$ 个区间里各有标记，一个顶点同时属于很多团，图才连通并扩张。

所以 K1 的方法在 $k=1$、大标记时**必然**失效。这不是技术性问题：任意 $f$ 只要在每个团上和为常数，就能让 $\langle f,Tf\rangle$ 取到平凡大小。

**我们的 $f$ 是否会这样，只能由 $f$ 的算术决定。** 这正是 §3 的命题。

## 3. M20 等价于单剩余类分布（已证）

$$
\mathcal M_Q=\sum_h\Bigl|\sum_{a\sim Q}f(A-ah)\Bigr|^2-\sum_h\sum_{a\sim Q}|f(A-ah)|^2 .
$$
第二项就是 059 §3 的对角项，大小为 $AL^{O(1)}$，相对平凡界 $QAL^{O(1)}$ 有幂节省。所以 M20 等价于
$$
\text{M20}^\sharp:\qquad \sum_{h\asymp A/Q}\Bigl|\sum_{\substack{a\sim Q\\ \text{素数}}}f(A-ah)\Bigr|^2\ \ll\ \frac{QA}{L^{K}} .
$$

* **解读。** 内和是 $f$ 在剩余类 $A\bmod h$ 中、商为素数的部分。M20$^\sharp$ 说：除去 $L^2$ 意义下的小部分外，几乎所有模 $h\sim A^{.926}$ 上这个和都比平凡界小 $L^{-K/2}$。
* **与 K2 的对比。** 这与 K2 定理 1.5 (b) 同型，K2 处理的是 $f=$ 素数，商为任意整数。
* **启发式。** 随机符号模型下左边约为对角大小 $AL^{O(1)}$，比所需界小一个幂次 $Q$。所以 M20$^\sharp$ 本身应当正确，而且所需节省远弱于真实大小。

## 4. 候选新方向（待研究，不是结论）

靶侧整数 $u=A-m=apP$ 恰有三个大素因子，在 243 中都已固定在各自的窗口里。M20 只用了沿 $a$ 换的团。把三种换法合起来：

* 换 $a$：保持 $pP$；
* 换 $p$：保持 $aP$；
* 换 $P$：保持 $ap$。

得到 $\{apP\}$ 上的三方向 Hamming 型图。它有谱间隙（三个完全图之积，规范化后的非平凡特征值为 $2/3,1/3,0$），每个顶点的三种团交织在一起。

* **待研究一。** 能否用多次 Cauchy–Hölder 生成交替三种换法的游走，从而让 K1 式高阶矩在大标记下也成立？
* **待研究二。** 特征值 $2/3$ 的特征向量只依赖一个坐标，相当于「只看 $a$」或「只看 $p$」的函数。这些方向需要单独由 $f$ 的抵消处理。

## 5. 目标更新

* **G-M20c。** 由 §2 结案：K1 的算子方法在单大标记下不可用，原因已写明。
* **G-M20d。** 文献核查结论如上：没有现成定理。剩余目标为 M20$^\sharp$。
* **G-M20f（新，开放）。** 研究 §4 的三方向团图能否产生可用的谱间隙。第一步只需判断：243 (3) 能否通过一次 Cauchy 同时保留两种换法。

## 参考（本次核对过的原文）

* **K1。** Karalis–Cleveland, A bilinear estimate at a Goldbach target，zenodo 24832945，§1.3。
* **K2。** One residue class for almost all moduli up to $x^{1-\varepsilon}$, and the prime factors of $N-p$，zenodo 24866937：定理 1.5，§1.3，§1.5。
* **MRT。** Matomäki–Radziwiłł–Tao, Correlations of the von Mangoldt and higher divisor functions I，arXiv 1707.01315，Theorem 1.3。
