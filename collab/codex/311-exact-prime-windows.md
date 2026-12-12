# 两种左行的精确素数区间

## 1. 目标和记号

本篇接 [294 式 (1)](294-centered-cut.md)。对任意自然数 $A$，令 $h=\lfloor A^{63/64}\rfloor$，$I_A=(h,A-h)\cap\mathbb N$，$U=\lfloor A^{1/16}\rfloor$，$X=\lfloor A^{1/4}\rfloor$，$Y=\lfloor A^{127/1000}\rfloor$。记
$$
 P^\circ(A)=\sum_{n\in I_A}P_A(n)R_A^\circ(n),\qquad
 C^\circ(A)=\sum_{n\in I_A}C_A(n)R_A^\circ(n).
$$
目标是在两式中把同一个短变量素数 $p$ 的全部限制写成显式的整数区间，保留 $R_A^\circ$ 中的公因子。以下 $p\le A$ 均取素数。设
$$
 \begin{aligned}
 S_A&=\{p\le A:p\nmid A,\ \sqrt{\log(2A)}<\log p,\ p\le Y\},\\
 T_A&=\{p\le A:p\nmid A,\ Y<p,\ U<p\le X\},\\
 \lambda_A(v)&=\mathbf1_{v>U,\ v\ \mathrm{prime},\ v\nmid A}\log v,\\
 Z_A(p,m)&=\begin{cases}R_A^\circ(pm)&pm\in I_A,\\0&pm\notin I_A,\end{cases}\\
 F_A(S;m,k)&=\sum_{p\in S,\ p\le k} Z_A(p,m).
 \end{aligned}
$$
记 $\omega_A(w)$ 为 [291](291-marked-cofactor.md) 中 `marks A w` 的基数。它计数满足 $p\le Y,\ \sqrt{\log(2A)}<\log p$ 的不同素因子，**包括**整除 $A$ 的因子。定义
$$
 b_w=\lfloor X/w\rfloor,\qquad c_{wi}=\min(b_w,\lfloor U/i\rfloor).
$$
要得到下列两条恒等式
$$
 P^\circ(A)=\sum_{1\le m\le A}\lambda_A(m)F_A(T_A;m,A),                  \tag{1}
$$
$$
 C^\circ(A)=\sum_{1\le m\le A}\sum_{w\mid m}\frac{\lambda_A(m/w)}{1+\omega_A(w)}
       \sum_{\substack{i\mid w\\i\le U}}\mu(i)
       \left[F_A(S_A;m,b_w)-F_A(S_A;m,c_{wi})\right].                 \tag{2}
$$

## 2. 逐项证明

在素数行上令 $p=a,\ m=n/p$。素数条件下 $(n,A)=1$ 等价于 $p\nmid A,\ m\nmid A$。$n\in I_A$ 保证 $1\le p,m\le A$。由 `prime_fixed_row` 和 `mark_dilate` 得 (1)，Lean 里 `prime_columns` 直接写出 $T_A$ 上的全和。

在余因子行中，$p\mid a\mid n$ 且 $n>0$。先固定 $p$ 再令 $n=pm$，满足 $p\mid a$ 的每一个正除数 $a\mid pm$ 对应唯一正除数 $w=a/p\mid m$。不需要 $p\nmid w$。左权为
$$
 \mathbf1_{U<pw\le X}\,\frac{\lambda_A(m/w)}{1+\omega_A(w)}
     \sum_{\substack{i\mid w\\i\le U<p i}}\mu(i).
$$
这里沿用 291 已经定义的交叉除数和，未对含平方因子的原截断和另作断言。因 $i\le w$，有 $U<pi\Rightarrow U<pw$。于是固定 $w,i$ 后限制恰为 $\lfloor U/i\rfloor<p\le b_w$。取 $c_{wi}$ 的最小值使空区间的前缀差也为零。交换有限和即得 (2)。全过程不移动 $pm\in I_A$ 的两个严格端点。

## 3. 复验

[MarkedWindows.lean](MarkedWindows.lean) 中的 `mark_divisors`、`marked_columns`、`mark_interval`、`marked_windows` 依次处理除数、换序、端点差及 (2)。[check_311.py](check_311.py) 在 108 组人为选择的整数窗口上按 $(n,p,v)$ 比较有理系数，含 $p\mid w$、$pi=U$、$pw=X$、不同标记共存以及 $p\mid A$ 的情形。计算使用任意截止点以便触发这些分支，不是原命题的数值验证。完整 Lean 检查随 [312](312-two-weighted-moments.md) 运行。
