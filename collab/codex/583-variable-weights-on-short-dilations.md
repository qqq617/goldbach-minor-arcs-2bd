# 短伸缩之间允许独立选择素数权

## 1. 对固定的整数 $A$

在 [574 式 (2)](574-removing-repeated-sample-columns.md) 令 $E_c$ 为整个样本的指示。用 [582 第 1 节](582-short-ratios-on-prime-differences.md) 的范围，$c=ur$ 仍与固定的 $A$ 互素。记
$$
 \begin{aligned}
 W_{m,n}&=\frac1{\mathcal D}\sup_{\beta}\sum_{c,x}E_c(x)
    \max_{I,J}\left|
       \sum_{\substack{s\in I,\ s\nmid c\\0<|a|\le H,\ a\in J}}
             \beta_{s,a}\mathrm e_c(A x m a\overline{n s})\right|^2 ,
 & \mathcal D&=N^2 S^3 .
 \end{aligned}
$$
$s\in[S,2S]$ 是素数，$|\beta_{s,a}|\le1$。对同一个 $(m,n)$，表在所有 $c,x$ 上共用。不同参数可以取完全不同的表，矩形区间仍可逐点选择。下式对每个 $A$ 成立，
$$
       \boxed{\displaystyle
          \sum_{\substack{m\le M,\ R/2<n\le R\\(m,n)=1}}
              \frac{W_{m,n}^2}{D_{\omega(n)+2}}
                              \lesssim\frac{H^2}S .}                \tag{1}
$$
特别是 $n=1$，$m\le A^{.127}$ 时，不超过 $\lesssim A^{.005285+2\eta}$ 个乘数有 $W_{m,1}>A^{-\eta}$。分母有固定上界个不同素因子时也有同一结论。与 [580 式 (3)](580-large-values-on-dilated-samples.md) 比，这里允许系数表依赖参数，伸缩范围及两坐标间的关系则有额外限制。

## 2. 不同素数的配对

令 $B_{s,t,a,b;m,n}$ 为每个位置模长至多 1 的任意复数。写
$$
 U_{m,n}(c,x)=\sum_{\substack{s\ne t,\ (s t,c)=1\\a,b}}
             B_{s,t,a,b;m,n}
        \mathrm e_c\big(A x m(a t-b s)\overline{n s t}\big),\qquad
 V_{m,n}=\frac1{\mathcal D}\sum_{c,x} E_c(x) U_{m,n}(c,x).
$$
对任意标量 $\gamma_{m,n}$，由 582 式 (1) 证明中合并既约数的步骤，使用 [578 第 1 节](578-rational-differences-in-primitive-characters.md) 的**加性**平方和界，即在乘法 Parseval 之前停下，得
$$
       \sum_{c,x}^*\left|\sum_{m,n}\gamma_{m,n} U_{m,n}(c,x)\right|^2
          \lesssim C^2(S H)^2\sum_{m,n}D_{\omega(n)+2}|\gamma_{m,n}|^2 .
$$
星号表示 $x$ 可逆。这里 $A$ 乘单位类是置换，给定 $n$ 后仍有 $\sum_{a,b}(a,b,n)\lesssim H^2$。用 $\sum_{c,x}|E_c(x)|^2\lesssim C N$ 做 Cauchy，再取 $\gamma_{m,n}=\overline{V_{m,n}}/D_{\omega(n)+2}$，得到 (1) 左侧用 $|V_{m,n}|$ 替代 $W_{m,n}$ 时的界。

## 3. 同一素数与区间

固定 $m,n$，当 $s=t$ 时先用 $A m\bar n$ 置换单位类。$a=b$ 部分逐点 $\lesssim S H$，故在 $V_{m,n}$ 所用单位下至多 $\lesssim H/S$。其余按 $j=a-b$ 合计，各个 $(s,j)$ 处系数 $\lesssim H$，且 $0<|j|\le2H<s$。578 的加性平方和取 $Q=2S,\ V=S/(2H)$，二次能量 $\lesssim C^2 S H^3$。与 $E_c$ 配对后，归一化的绝对值平方至多
$$
                   \lesssim C^2 S H^3 C N/\mathcal D^2=H^3/S^2 .
$$
因 $M R\le A^{.127}$，两份分别按全部参数合计也只有
$$
          M R H^2/S^2\lesssim A^{-.167310},\qquad
          M R H^3/S^2\lesssim A^{-.014575}.
$$
两者都 $\lesssim H^2/S$，这也直接由 $M R H<S$ 得出。

若不取矩形最大值，用 $B=\beta_{s,a}\overline{\beta_{t,b}}$ 即完成证明。一般情形按 [580 第 1 节](580-large-values-on-dilated-samples.md) 的树拆开矩形，但这次在平方后用节点矩形的**平方**和控制最大值，损对数幂。固定两层，展开各节点的平方再相加。每对 $(s,a),(t,b)$ 至多在同一节点矩形中出现一次，故系数仍 $\le1$（按模长），而且与 $c,x$ 无关。第 2 节和本节前两段原样适用。对层取三角不等式，因每个参数可分别选达到上确界的表，得到 (1)。

## 4. 直接复制频率的限制

若从一对 $(a,b)$ 出发，同时改为 $(j a,j b)$ 并令 $(m,n)=(1,j)$，相位确实保持不变。但是 [582 式 (1)](582-short-ratios-on-prime-differences.md) 中的公因子恰为 $j$。取 $j$ 在同一倍区间，约分成同一结果时，$\sum_j 1/j=O(1)$。即使先允许放大频率范围，对这一组相同相位也不能由该加权 Cauchy 得到随复制数增长的幂节省。因而 (1) 仍不能排除 $W_{1,1}$ 是例外。

[程序](check_583.py) 用七套独立系数在 48 个样本位置核对 3,024 项配对，并检查上述相位复制。[VariableWeightsOnShortDilations.lean](VariableWeightsOnShortDilations.lean) 检查 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_583.py`。解析估计待独立复核。
