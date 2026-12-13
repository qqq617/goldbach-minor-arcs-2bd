# 两枚与三枚的交替选择

## 1. 四素数余项中的一整段

取 [378 式 (1)](378-removing-the-six-prime-remainder.md) 的四素数项，按 [379 式 (1)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 取整格，四枚左素数仍取真素数，右权仍为 $(\log b)\mu(e)$。在 379 式 (1) 外再取 $6x+2q+7/96\ge1.99969$，这是 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 已用过的余量。若 $x>.173$ 则它自动成立。固定任一充分大的偶数 $A$，$L=\log(2A)$。要估计的区域是以下三行的并。
$$
 \boxed{\begin{array}{ll}
     &y+w\ge .60,\\
     &w\ge.365,\qquad y+w\ge q+.0005,\\
     &w\ge.375,\qquad x+y\ge.355 .
 \end{array}}                                                       \tag{1}
$$
在 [381](381-auxiliary-primes-inside-the-signed-transform.md) 及其所引书面输入下，逐个整格有
$$
        \sum_{\rm 格} (\log v)(\log b)\mu(e)D_{be}(n)
                          \ll_J A L^{-J},\quad J>0.                  \tag{2}
$$
例如 $x=3/16,\ y=3/16,\ z=1/4,\ w=3/8,\ q=9/16$ 的极限尺度在第三行。开始考虑的 [379 式 (2)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 在 (1) 内也有同一估计，因为选择的短列要么包含整个 $W$，要么完全不含它。若短列包含整个 $W$，拆出 $P P'$ 只在 $d$ 中增加一个素数标签。若不含，$P P'$ 并入外权。先做所需的分格及重复处理即可。**对 (1) 内的原四素数和不必作这个展开**。本文未对 (1) 外的五素数修正项作统一结论。

## 2. 选择规则

用 $\nu,\sigma$ 记 381 的短积和标记素数的指数。依次用下表第一条适用的行。表中 $\alpha$ 在两种长度上统一取
$$
      \alpha=(2\nu-1-\sigma)_++ .0001,\qquad 0\le\tau\le\alpha .
$$
381 只需 $\tau=0,\alpha$。小写 $v$ 仍指原来三枚素数的乘积。

| 选择条件 | $\nu$ | $\sigma$ | 381 式 (3) |
|---|---|---|---|
| $y+w\ge.60,\ w\le.375$ | $y+w$ | $y$ | III |
| $y+w\ge.60,\ w\ge.375$ | $1-w$ | $z$ | III |
| $y+w\le.60,\ y+w\ge q+.0005,\ w\ge.365$ | $y+w$ | $y$ | II |
| $y+w\le q+.0005,\ w\ge.375,\ x+y\ge.355$ | $1-w$ | $z$ | III |

$\nu=1-w$ 就是 $P_xP_yP_z$，另一种选法取 $P_yW$。在 381 令 $l=be$，若标签不唯一按除数界即可。其余左积是 $m$。单位类中心和原整数端点已在整格上分离。权 $\log v$ 在各素数上相加，用分部求和，子区间不改变判据。切换只在格代表上进行，因而按 $\log n$ 及按 $\log A$ 从原尺度取指数只差一致 $o(1)$。

## 3. 余量的复核

所有行均有
$$
  q+.0005\le\nu\le.625,\quad \nu+q-1+.01\le\sigma,\quad
   .139\le\sigma\le.27,\quad \nu-\sigma\ge.278,\quad
   (\nu\ge.57\ \text{或}\ \nu-\sigma\ge.339).
$$
特别是 $\nu=1-w$ 时用 $q-w\ge.13917$，因为 $x+w\le q+.00021$。$\sigma+\alpha=\max(\sigma,2\nu-1)+.0001$，故 $\beta=\sigma+\tau\le.2701$，$f-\alpha=\min(f,\sigma-h)-.0001$。以上给出 381 式 (1)–(2)，其中 (2) 利用
$$
    E+\theta+f-\alpha+h/2-\sigma
          = 2\nu-3/2+\theta+\beta/2+\tau-\alpha\le-.005575 .
$$
第三行有 $\beta\le.2351$。当 $\beta\le.215$ 时以 $J_c\le f/2$ 用 II，否则有 $\alpha=.0001$，直接以 $J_c\le(3(f+\tau)-25\sigma/32)_+/4$ 用 II。两种均小于 $-.0001$。

其余行用 III。取 $m_0\ge\max(.25,\beta)$，主项 $B+J_c+K_c$ 由下式上界。
$$
   -\frac12+\frac{3m_0}2+
          \max(h/2,11m_0/34)+\frac14(3(f+\tau)-25\sigma/32)_+ .     \tag{3}
$$
第一行取 $m_0=\max(.25,y+.0001)$，此时 $2(y+w)-1-y=y+2w-1\le0$，有 $\alpha=.0001$。利用 $6x+2q+7/96\ge1.99969,\ x+y+z+w=1,\ y+w\ge.60$ 核对 $\beta<2h$。第二、四行取 $m_0=\max(.25,z)+.0001$，这两行都满足
$$
 \begin{gathered}
   w\ge.375,\quad q-w\ge.13917,\quad
   1-q-.00021\le2z,\quad z+w\ge.60,\quad z\le.27,\\
                          z\le.262\quad\text{或}\quad q-w\ge.177 .
 \end{gathered}
$$
第二行有 $z\le.4-x$，第四行有 $2y\ge x+y\ge.355$。均有 $\tau\le.032$。在 (3) 中分开两个最大值及正部后只需仿射不等式，得到 (3) 小于 $-.0001$。此外 $\sigma<7(\sigma-h),\ \beta<2h$，381 式 (3) 的另三个费用也都小于 $-.0001$。上列断言的连续验证见 [AuxiliaryTriple.lean](AuxiliaryTriple.lean) 的 `aux_prior`、`aux_small_pair`、`aux_envelope_III`、`aux_high_pair_envelope`、`aux_triple_envelope` 和 `aux_covered`。因此 381 式 (4) 给出 (2)。

记 $\mathcal H_4^{(382)}$ 为 $\mathcal H_4^{(344)}$ 中先按 322 第 3 节去掉 $\nu_{\rm old}=\max(x+w,y+z)\ge q+.0002$ 的格，再删去 (1) 三行。仍按 322 的端点、互素和穿格约定。由整格个数至多固定对数幂，有书面余式
$$
              I(A)=2\mathcal H_4^{(382)}(A)+O(A L^{-1/2}).            \tag{4}
$$
例如 $x=.18,\ y=.26,\ z=.28,\ w=.28,\ \pi=.50,\ \eta=.0625$ 的极限尺度在 (1) 外。不能据此断言全部余项都已消去。

## 4. 复验范围

在根目录运行 `python -B -X utf8 collab/codex/check_382.py`。[脚本](check_382.py) 用整数比较了 78,276 组原相位和两次换元后的相位，另在 17,908 组 $(g,c)>1$ 的新增位置上检查第二次换元。共含 23,080 组 $a\mid g$，8,490 个零差值，另有 1,140 个不相容的类。对 12,000 组层因子做分解，3,126 组旧缩放含 $d$ 的非平凡因子，另比较 6,946 组约分后的逆元。

在 10,564 组落入 (1) 的有理尺度上检查两端及一处内部 $\tau$，其中 3,898 组在 $\tau=\alpha$ 时有 $E+\theta\ge0$。另保留 2,822 组未通过 (1) 的尺度供对照。锁定的 Lean 4.36.0 和 Mathlib 复编通过 14 条局部定理，未报告警告，公理只有 `propext`、`Classical.choice` 和 `Quot.sound`。其中 `aux_covered` 量化所有满足 `auxFour` 和 (1) 的实数点，并非只检查样本。第四矩、谱变换及 (4) 仍为书面推导。
