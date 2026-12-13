# 相同放大素数时先在原层提出本征值

## 1. 目的与范围

取 [468 第 1 节](468-summing-the-hecke-divisors-after-two-transforms.md) 的假设，另要求
$$
                     (S H)^{2\theta}\lesssim H .                   \tag{1}
$$
仍设 $s,t$ 是两枚不同的层素数。允许每个 $g$ 所用的块 $I$ 中有 $a\mid g$ 的素数。将 [439 式 (2)](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 替换为
$$
 d_k^{=}(I)=\sum_{a\in I}\zeta_a
    \sum_{\substack{h h'\ne0\\a(h t-h' s)=k}}
                       \psi_1(h/H)\overline{\psi_2(h'/H)},\qquad
                             |\zeta_a|\le1 .
$$
相应的 [436 式 (1)](436-the-difference-of-two-independently-dilated-frequencies.md) 记为 $\mathcal K^{=}_{g,s,t;I}$。本篇在 468 的谱输入及下述 Rankin–Selberg 均方界下证明
$$
 \boxed{\displaystyle
       \sum_{g,s,t}\sum_{I\in\mathcal I_g}|\mathcal K^{=}_{g,s,t;I}|
          \lesssim S^2\sqrt S\,H_1 (F_*/G)^\theta
                            (1+\sqrt{A F_*}/S^2)^{1/2}.}            \tag{2}
$$
在 [437 式 (8)](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 中先把 $a$ 放进平移指标会给 $\sqrt{A P F_*}$。这里在 Maaß 谱上先用 $a$ 处的 Hecke 关系，保留 $A F_*$。

## 2. 低谱上的三种项

记 $Q=s t,\ k_0=h t-h's$。$k=a k_0$，由 $H_1<S$，可按 439 第 2 节用 $a h,a h'$ 作为一对短指标。$k$ 唯一确定这对指标，$a$ 只有除数个选择。439 式 (5) 在 $e=1$ 时仍成立。因此该节的截高、连续谱、全纯谱及非单位 $j$ 均有效，允许 $a\mid g$。只看原层 $Q$ 上截断内的 Maaß 尖点谱及 $(j,Q)=1$。

$a$ 远小于 $s,t$，是层外素数。$a\nmid A$，有
$$
 R_f(A g a k_0)=\lambda_f(a)R_f(A g k_0)
     -\mathbf1_{a\mid A g k_0}R_f(A g k_0/a).                       \tag{3}
$$
每个低位谱向量的本原来源层 $C_0\mid Q$ 在所有这些素数上具有相同的本征值。用 [Dunn–Zaharescu 第 6.3 节，第 36 页末](https://ems.press/content/serial-article-files/49904#page=36) 的一致 Rankin–Selberg 界
$\sum_{n\le x}|\lambda_\pi(n)|^2\ll_\varepsilon x(C_0(1+|\tau|)x)^\varepsilon$，其中 $\tau$ 为相应谱参数。由 Cauchy 得
$$
                       \sum_{a\in I}|\lambda_f(a)|\lesssim P .       \tag{4}
$$
只用本原来源的层外值，因此旧向量的第一系数即使为零也无影响。

将 (3) 的第一项和减项分别写成层外反演
$$
      R_f(B k_0/r)=\sum_{\substack{e\mid B\\ re\mid k_0}}
            \mu(e)\lambda_f(B/e) R_f(k_0/(re))
                         \qquad(r\mid k_0).
$$
各项使用的参数如下。

| 项 | $B$ | $r$ | 额外条件 |
|---|---:|---:|---|
| 第一项 | $Ag$ | $1$ | 带 $\lambda_f(a)$ |
| 减项，$a\mid g$ | $Ag/a$ | $1$ | 已对所有 $k_0$ 计入 |
| 减项，$a\nmid g$ | $Ag$ | $a$ | $a\mid k_0$ |

$a$ 同时整除 $g,k_0$ 时只用第二行。记 $v=r e$。第二、三行可先固定 $a$，最后在绝对值外合计 $O(P)$ 份。第一行保留 $a$ 和；下面说明 (4) 如何用在这一行。

## 3. 第一份谱范数和共同模式

$B\le O(A F_*)$。把 $\lambda_f(B/e)$ 与 $j$ 侧的第一系数合并，按 [287 式 (5)](287-the-spectral-bound-for-the-balanced-difference.md) 用固定指标界。对第一行不在第一份范数中合计 $a$，对另两行 $a$ 已固定。每个 $s,t$ 上有除数个 $g$，每个位置有任意小幂个 $I,e$。因此第一份平方费用至多
$$
                      \lesssim S^2(1+\sqrt{A F_*}/S^2).
$$
在第二份中提出 $(F_*/G)^\theta(S/J)^\theta$，除去第一行的 $P$ 后以 $S^2 J H^2$ 归一。

第一行上，$a$ 只在 $\zeta_a\lambda_f(a)$ 和几何核的尺度里。确实变换前恢复 $c/C$ 的实参数，差值侧的有符号核为
$$
 \mathcal J_\tau(\epsilon\Lambda_a n/Y),\qquad
 n=k_0/v,\quad Y=HS/v,\qquad
      \Lambda_a=\frac{A g a H S|j|}{Q c^2}
                \asymp_{\log}\frac G{F_*}\frac J S .
$$
这里 $C$ 是 439 的几何尺度。另两行即便 $B$ 或 $r$ 改变，**几何核仍取这个原始尺度**，因为 $n/Y=k_0/(HS)$。小块的核按 $a/P$ 光滑分离；整条有符号差值的变换按 [351 式 (3)](351-keeping-both-signs-through-the-cusp-transform.md) 对 $\Lambda_a$ 作尺度导数。对每个归一的共同模式，第一行外面的标量是 $P^{-1}\sum_{a\in I}\zeta_a\lambda_f(a)$ 乘入模长有界的 $a$ 权后的和，由 (4) 一致有界至任意小幂。它可依赖谱向量和位置，只在平方以前的整个乘积之外。没有在需要对 $t$ 共用的列中留下谱依赖。分离和合计模式采用 [462](462-the-order-of-cutoffs-in-the-balanced-box.md) 的次序。

## 4. 第二份谱范数

$|k_0|\asymp H S/D$ 时，固定 $h$ 后 $h'$ 的备选至多 $\lesssim 1+H/(D v)$，$k_0$ 至多一种原频率表示。对 $v\ge H$，按 439 式 (6)，归一化费用
$$
       \lesssim D^{2\theta}(1+H/(D v))(1/H+1/(D v))\lesssim1
$$
由 (1) 给出。在 $v\le H$ 上，仍在同一截高的低谱添轴；轴内另一频率必须被 $v$ 整除，因为 $(v,s t)=1$，非空时个数 $\lesssim H/(Dv)$。用 [436 第 3 节](436-the-difference-of-two-independently-dilated-frequencies.md) 的合并大筛，费用 $\lesssim D^{2\theta}(1+H/(D v))/(H D v)\lesssim1$。

对添轴后的 $k_0=v n,\ n\ne0$，用 351 式 (12) 的 Poisson 恒等式。非零模式的逆元相位为 $\mathrm e_s(\pm m\overline{v\ell})$，长度参数 $R=S/H,\ M=S R v\le S^2$。$\ell=0$ 时对偶长度 $v S/H$，除去 $H$ 后的前因子 $H/(S v)$，按 439 式 (10) 以放大参数 1 得 $\lesssim H/(S v)+1/S$。非零模式则用 [467 式 (1)、(3)](467-a-long-inverse-column-with-two-variable-primes.md)，在该文取 $P=B=1$。$F_* R\lesssim S^{3/4}$ 由 468 式 (1) 得到，因而 468 第 3 节同一计算给固定 $v$ 的费用
$$
                   \lesssim 1/v+ R/S^{3/4}.
$$
特别地，短段的插值只需 $R^{-\omega}\le1$。固定 $a$ 的第三行上 $v=a e$，在 $v\asymp V$ 中一共只有 $\lesssim\min(V,F_*)$ 种取值，因为 $e\mid A g$。另外两行有同一上界。合计即得归一化平方和 $\lesssim1$。上述对 $v$ 的分块可按 $v\le H$ 和 $v>H$ 不交执行。

最后第一行乘回 $P$，另两行合计 $a$，费用均为 $P H=H_1$ 的尺度。合计 $J$ 并用 $\sqrt J(S/J)^\theta\lesssim\sqrt S$，得到 (2)。

## 5. 局部复验

[EqualPrimeMoment.lean](EqualPrimeMoment.lean) 核五条局部定理，包括 (4) 的 Cauchy、整除分类、除法、原尺度和长度条件。[程序](check_469.py) 用整数 Hecke 递推和 Möbius 反演复算 64,680 组形式恒等式，含 $a\mid g$ 的 12,144 组、仅 $a\mid k_0$ 的 9,564 组，其中前一类有 2,896 次同时整除。未对实际谱数据作抽样。
