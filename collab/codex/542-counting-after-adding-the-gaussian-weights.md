# 放到整张高斯权后仍保留原样本的精度

## 1. 现在的误差

用 [539](539-one-line-for-the-retained-right-prime.md)–[541](541-two-complete-periods-in-the-dual-diagonal.md) 的 $\mathcal G,\Gamma_*,B_\gamma,W_\gamma,K_\gamma,M_1$，仍是原整数端点分离后的一套共同帽。对每个充分大的偶数 $A$，可由 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md) 的书面界推出
$$
 \boxed{\displaystyle
      \sum_{\gamma\in\mathcal G}|M_1-K_\gamma|
          \lesssim \Gamma_* F S^2\frac H{\sqrt S}.}                \tag{1}
$$
这个估计不假设 541 式 (4)。由 541 式 (2) 及 540 式 (3)，只需界
$$
      \sum_{\gamma\in\mathcal G}
         \sum_{\substack{0<|m|\le L\\0<|g|\le L F}}
                      |Z(B_\gamma(m,g))|^2 .
$$
确实，轴项对每条线至多 $\lesssim S^2$，对角误差为 $\lesssim F S H$，范围外高斯尾给任意负幂。这里 $F=A^{f+o(1)}$，且 $h-\sigma/2\ge .0021475$ 用 [534 式 (1)](534-the-unique-short-direction-in-the-first-box.md) 的独立外框已经足够。

## 2. 公因子究竟整除什么

写 $B_\gamma(m,g)=(c,X),\ u=m d+g l,\ c=r u$。由 [540 第 3 节](540-the-fourier-sign-in-the-basis-of-the-retained-line.md)，$u\ne0$ 且 $r\nmid X$。令 $k=(c,X)$，则 $k\mid u$。由 539 式 (3)
$$
            \boxed{\qquad k\mid A m,\qquad k\mid A g .\qquad}       \tag{2}
$$
不应对所有 $(m,g)$ 写成 $k\mid A$。固定 $m$ 后 $k$ 的总选择数仍为除数级。

先取 $k\le A^{.05}$。给定 $c,X$，若两个短方向 $Y=(d,n)$ 和 $Y'=(e,y)$ 都出现，则
$$
             A\mid c(d y-e n),\qquad A\mid X(d y-e n).
$$
所以 $A\mid k(dy-en)$。因 $k N^2 V/A\lesssim A^{.05} F/S\ll A^{-.22}$，必有 $dy=en$。短方向本原且第一坐标正，所以 $Y=Y'$。此时 $g$ 由 539 式 (3) 确定。再由 $r\mid c$ 及 $m$ 的范围，至多有除数级乘对数级的选择。给定 $r,m$ 后 $l=(c/r-md)/g$ 唯一。

原范围有 $|c|\ll_{\log} C,\ |X|\ll_{\log} C V$。因为 $k$ 小于所有 $s$，可将两个坐标同时除以 $k$，并可同时变号，斜率和单位条件不变。由 521 式 (1) 和 [538 式 (4)](538-a-one-sided-deficit-on-the-long-lattice-scale.md) 的尺度核对，
$$
       \sum_{k\le A^{.05}}^{\rm positions}|Z(c,X)|^4
                  \lesssim C^2 V (S H)^2 .                         \tag{3}
$$
此处按 (2) 的可能 $k$ 合计，左边只标出这些位置，不是对所有整数 $k$ 再用同一界。光滑正权的固定负对数幂下界由 520 式 (2) 得到。总位置数 $\lesssim\Gamma_* F=N^2 V S$，Cauchy 给出
$$
          \left(\Gamma_* F C^2 V (S H)^2\right)^{1/2}
                          =\Gamma_* F S^2 H/\sqrt S .
$$

## 3. 大公因子

固定 $m$ 和 $k>A^{.05},\ k\mid A m$，非零 $u$ 只有 $O(LN/k)$ 种。固定 $u,d$ 后 $g$ 整除非零 $u-md$，$l$ 随之确定。$r$ 至多 $O(S)$ 种，$n$ 在模 $d$ 的一类中有 $O_{\log}(V)$ 种。于是总位置数
$$
           \lesssim N^2 S V A^{-.05}=\Gamma_* F A^{-.05}.
$$
由 540 第 3 节的 $|Z|\lesssim S$ 即可支付，不需要 $k$ 小于 $s$。这就得到 (1)。

## 4. 与两个直接界的关系

按每条线的满表额度 $S^3 H$ 计，(1) 的相对误差为 $F/S^{3/2}$，而 541 式 (4) 要求单侧误差小于 $F/(SH)$ 并留固定幂。在中心
$$
     \tfrac32\sigma-f=.4225,\qquad \sigma+h-f=.425,\qquad
                     h-\sigma/2=.0025 .
$$
因此这张带所有整数 $(m,g)$ 的权已经恢复 534 第 3 节对**实际样本**报出的平方比值，与 538 第 3 节放大到整格的结果相比消除了 $\sqrt F$。$2h-\sigma\le.005285$ 是 534 中使用变量依赖关系得到的整盒界。中心还差 $.0025$ 加固定正余量，(1) 尚不能给出 541 式 (4)。

[程序](check_542.py) 核查 31,152 个非轴位置，其中 2,332 个 $k$ 不整除 $A$，在满足短方向唯一性条件的 28,212 个位置另核重数。[TheCountAfterAddingTheGaussianWeights.lean](TheCountAfterAddingTheGaussianWeights.lean) 核查 7 个局部结论。运行 `python -B -X utf8 collab/codex/check_542.py`。
