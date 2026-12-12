# 从原切口到两个加权平方和

## 1. 精确目标

沿用 [311](311-exact-prime-windows.md) 的两个集合和前缀，$L=L(A)=1+\log(A+2)$。写
$$
 \begin{aligned}
 V_A(S,m)&=\max_{0\le k\le A}|F_A(S;m,k)|,\\
 B_A(S)&=\sum_{1\le m\le A}mV_A(S,m)^2,\\
 B_A^+&=\sum_{1\le m\le A}m|F_A(T_A;m,A)|^2.
 \end{aligned}
$$
对每个 $A\ge1$ 证明
$$
 \boxed{\quad |C^\circ(A)|^2\le4L^{18}B_A(S_A),\qquad
              |P^\circ(A)|^2\le L^3B_A^+.\quad}                    \tag{1}
$$
因此，下面两个命题分别足够处理两行。两者都只要求对所有充分大的**偶数** $A$ 成立
$$
   4L^{20}B_A(S_A)\le A^2,\qquad L^5B_A^+\le A^2.                    \tag{2}
$$
它们在 [MarkedPeak.lean](MarkedPeak.lean) 中依次名为 `peakTest` 和 `longTest`。两项都是待证的充分条件。尤其第二项对 $m$ 取全体正整数，要求比只在 $m$ 取素数时控制带符号和更高。即使只证明第一项，也能用 `two_bd_iff_prime_of_peak` 还原到原素数行的线性目标。

## 2. 证明

前缀超过 $A$ 后不再改变。由 311 式 (2) 的两个端点，固定 $m$ 时内和的绝对值至多 $2L\tau(m)^2 V_A(S_A,m)$。这里 $w$ 最多 $\tau(m)$ 种，$i\mid w$ 又是 $m$ 的除数，$|\mu(i)|\le1$，分母至少为 1。素数行则每项至多 $L|F_A(T_A;m,A)|$。

对任意实序列 $f$ 和非负整数 $j$，将 $\tau(m)^j/\sqrt m$ 与 $\sqrt m f(m)$ 配对。由 [CentreMoment.lean](major_bridge/CentreMoment.lean) 的 `tau_harm`，
$$
 \left(\sum_{m\le A}\tau(m)^j f(m)\right)^2
 \le\left(\sum_{m\le A}\frac{\tau(m)^{2j}}m\right)
            \sum_{m\le A}m f(m)^2
 \le L^{2^{2j}}\sum_{m\le A}m f(m)^2.                              \tag{3}
$$
取 $j=2,0$ 分别得 (1)。若有 (2) 的一项，相应一行模长至多 $A/L$，由 $L\to\infty$ 得 `smallOnEven`。两项合起来经 [294](294-centered-cut.md) 的 `two_bd_iff_centered_prime_of_cofactor` 推出冻结命题。这一步保留了每个充分大偶数及实部绝对值的原量词。

## 3. 依赖和复验

在仓库根目录运行 `python -B -X utf8 collab/codex/check_311.py` 和 `python -B -X utf8 collab/codex/check_312.py`。后者复用 [294 的检查器](check_294.py)，核对 2bd154 与 a19f 的冻结类型，从源码合并编译，逐条检查公理。主要声明为 `mark_cauchy`、`marked_peak_bound`、`long_mass_bound`、`cofactor_of_peak`、`prime_of_long`、`two_bd_iff_prime_of_peak`、`two_bd_of_peak_long`。最后一个声明显式带有 (2) 的两个前提。

2026-12-12 在锁定的 Lean 4.36.0 及 Mathlib 下复编通过 500 条本地定理，含 311 新增 11 条、312 新增 15 条。两个冻结类型均匹配，无警告，公理依赖限于 `propext`、`Classical.choice`、`Quot.sound`。此处的定理数包含历史依赖。
