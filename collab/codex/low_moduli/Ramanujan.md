# 只用实数权重和整除关系的余项

下文给出 `GoldbachB13Mid.arithmeticRows` 的有限定义，及其和 [高分母和](Modes.md) 的关系。所有 $P_t$ 均为 $\lfloor n^t\rfloor$。除特别说明，变量为正整数，整除式中的商均为整数，区间端点按向下取整处理。

## 核的推导

写 $v=bd,\ g=(v,x),\ m=v/g$。假设 $b$ 是素数且 $b\nmid n$，并有 $xy\le n$。若 $g\nmid n$，定义 $H_D(x,i;y)=0$。否则 $b\nmid x$，令 $z=(n-xy)/g$，定义
$$
 c_q(z)=\sum_{\substack{e\mid q\\(q/e)\mid z}}\mu(e)\,(q/e),\qquad
 H_D(x,i;y)=\frac1m\sum_{\substack{q\mid m\\b\mid q,\ q>D}} c_q(z).
$$

当 $g\mid n$ 时，$rx\equiv n\bmod v$ 有解，因为 $(x/g,m)=1$。模任意 $q\mid m$ 有
$$
 z\equiv -(x/g)(y-r)\pmod q .
$$
在既约分子上乘单位 $-x/g$ 是一个置换。这给出 $c_q(y-r)=c_q(z)$，即使 $(x,v)>1$ 也成立。继而使用 Ramanujan 和的 Möbius 展开。此推导不假设 $d$ 无平方因子。

[LowRamanujan.lean](LowRamanujan.lean) 的 `Low.solvable_iff`、`Low.ram_difference`、`Low.highWave_arithmetic` 完成这一换元。两条上游引理为 [B13BilateralVaughanReduction.lean](../../../lean/Conjectures/Goldbach/B13BilateralVaughanReduction.lean) 中的 `DyadicMixedB4RamanujanUnits.ramanujan_as_unit_sum` 和 `DyadicMixedB4Ramanujan.ramanujan_moebius`，共同前缀为 `B13BilateralVaughanReductionProof`。

## 取值范围和权重

令 $U=P_{1/16},\ K=2P_{4097/4096},\ R=P_{11/12},\ Y=n-P_{1593/1600}-1$。自然数减法按 Lean 截断。$V,Q,Z,G$ 见 [分母截点](Modes.md)。$n=0$ 时整个和定义为零。$n\ge1$ 时，`Low.highZone` 的行 $i=(b,d)$ 满足

* $P_{111/256}<b\le P_{1/2}$，$b$ 是素数且 $b\nmid n$，$1\le d\le U,\ (b,d)=1$；
* $(d,n)\le P_{1/64}$，$v=bd>U P_{111/256}$，$v>P_{255/512}$，$v>V$，$(n,v)\le G$。

上面的冗余下界保留 [原归档](../../../handoff/verified/Task2BDMidIntegratedReceipt.lean) 的 `retainedLongPrimeShiftItems_eq_wide_filter_prime` 筛选。令
$$
 C(a)=\sum_{\substack{r\mid a\\r>U}}\mu(r),\quad
 \gamma(c)=\sum_{\substack{rs=c\\r>U,\ s>P_{15/128}}}\mu(r)\Lambda(s),\quad
 \lambda_i=-\mu(d)\Lambda(b),
$$
$$
 F_i=\max\left(\left\lfloor\frac{P_{127/128}}{v/(n,v)}\right\rfloor,
                 \left\lfloor\frac{b}{P_{7/128}}\right\rfloor\right).
$$
$\gamma$ 是 `typeIIFixedConvolutionCoefficient`，$F_i$ 是 `fixedTypeIIProductCutoff`。对 $t\mid n$，令
$$
 A_t(w)=\mathbf1_{w\le Y,\ (n,w)\le P_{1/4096}}
 \sum_{\substack{a\mid w,\ U<a\le P_{1/4}\\ t\mid a,\ w/a\ \text{无平方因子}}} C(a)\gamma(w/a).
$$

## 每行的三个和

设 $t=(d,n)$。前两段都要求 $t\le P_{1/4096}$，否则两段取零。以下记号 $\sum_{j<n/w}$ 意为 $1\le j\le\lfloor(n-1)/w\rfloor$，不把 $wj=n$ 计入。
$$
 E_i=\lambda_i\!\!\sum_{\substack{w\le R,\ w\le Z\\wv>K,\ w>F_i}} A_t(w)
                 \sum_{j<n/w} H_Q(w,i;j),\qquad
 M_i=\lambda_i\!\!\sum_{\substack{Z<w\le R\\wv>K}} A_t(w)
                 \sum_{j<n/w} H_V(j,i;w).
$$
中段的 $w>F_i$ 自动成立，见 [LowShortRows.lean](LowShortRows.lean) 的 `Low.short_cut`。

末段取无平方因子的 $P_{2/3}<c\le P_{15/16}$，令 $h=(n,c)$。用 $x=aj$，保留 [长积段](TailProducts.md) 中 $z=R$ 的精确开闭端点。等价地，对固定 $c,x$ 取
$$
 B_i(c,x)=\sum_{\substack{a\mid x,\ U<a\le P_{1/4},\ t\mid a\\
 h(n/h,a)\le P_{1/4096}\\ R<ac\le Y,\ F_i<ac,\ acv>K}} C(a).
$$
于是
$$
 T_i=\lambda_i\!\!\sum_{\substack{P_{2/3}<c\le P_{15/16}\\c\ \text{无平方因子}}}
 \gamma(c)\sum_{x<n/c} B_i(c,x) H_V(x,i;c).
$$
每一份 $a$ 的权重都保留。这里 $h(n/h,a)$ 指 $h$ 乘以 $\gcd(n/h,a)$。

[LowArithmetic.lean](LowArithmetic.lean) 中的 `arithmeticRows` 等于 $A(n)=\sum_i(E_i+M_i+T_i)$。代码先在 $t$ 或 $h$ 上分组。`highFrequencyRows_eq_real` 给出高分母复数和与 $A(n)$ 嵌入复数后的**精确相等**。原宽集合与 $A(n)$ 的差另有 [误差估计](Transfer.md)。

## 这个规约还需要什么

`GoldbachB13Mid.wideRemainingRows_small_iff_arithmetic` 将归档最后一个实部估计等价化为
$$
 \forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N,\qquad
 2\mid n\ \Longrightarrow\ |A(n)|\le\varepsilon n .
$$
这里允许不同项互相抵消。上式尚未证明。向 [冻结命题](../../../docs/statement.md) 传递时还使用显式参数 `Goldbach.GRH`。
