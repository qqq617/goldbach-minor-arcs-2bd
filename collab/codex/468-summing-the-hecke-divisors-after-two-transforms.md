# 两列变换后合计变化的 Hecke 除数

## 1. 不同的两枚放大素数

沿用 [439 第 1 节](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 的全部约定和式 (1)–(2)，写
$$
   H_1=P H,\qquad R_0=P S/H,\qquad
     \theta=7/64,\quad d_*=1-2\theta,\quad\omega=1-4\theta .
$$
保留各位置 $g,s,t$ 的实际集合，$s\ne t$，$G\lesssim F_*<S,\ g\mid s-t$，每个 $g$ 的 $\mathcal I_g$ 只含至多任意小幂个共同族 $\mathcal I$ 的块，所用素数均不整除 $g$。设
$$
 \boxed{\quad P^8\lesssim S,\qquad P^3\lesssim H,\qquad
         P^2\lesssim R_0^\omega,\qquad
                     F_* P^{3/2}R_0\lesssim S^{3/4}.\quad}          \tag{1}
$$
在 [467](467-a-long-inverse-column-with-two-variable-primes.md) 与 439 所列书面输入下有
$$
 \boxed{\displaystyle
       \sum_{g,s,t}\sum_{I\in\mathcal I_g}|\mathcal K_{g,s,t;I}|
        \lesssim S^2\sqrt S\,H_1(F_*/G)^\theta
                       (1+\sqrt{A F_*}/S^2)^{1/2}.}                 \tag{2}
$$
与 439 式 (4) 相比，(1) 下无须另付其式 (3) 的 $\mathcal B$。这一点用到两个符号都留在同一差值和中。

## 2. 原层截断和除数上端

在 439 第 2 节的展开里，低谱第一列平方只用
$S^2(1+\sqrt{A F_*}/S^2)$。不再使用 $\mathcal R(E)$ 的衰减。连续、全纯和非单位的处理不变。取 $e\mid A g$ 为 Hecke 除数（本篇中 $e$ 不表示原右列）。目标为 439 的第二个平方和除以 $S^2 J H_1^2$ 后至多 $\lesssim1$。先看
$$
                        e\ge S/R_0=H/P .
$$
在实际位置用 439 式 (6)，有 $1+H_1/e^2\le 1+P^3/H\lesssim1$，此处仍可对每个 $g$ 只计 $Ag$ 的除数。在以下较小的 $e$ 上，439 式 (7) 添轴费用 $P^{2+2\theta}/H\lesssim1$，零模式按该文式 (10)。其余先按 [436 第 3–4 节](436-the-difference-of-two-independently-dilated-frequencies.md)、[351](351-keeping-both-signs-through-the-cusp-transform.md) 恢复符号后，才分离对偶列上的共同模式。取截断的次序见 [462](462-the-order-of-cutoffs-in-the-balanced-box.md)。

## 3. 两种分母

记 $M=S R_0 e$。固定 $s,e$，去掉 $g$ 的选择时先计每一对 $s,t$ 的重数，至多 $\tau(|s-t|)$。固定模式的系数对 $t$ 共用，各块互不相交，按 467 第 1 节的随机正负号处理平方和。以下把变换后的对偶尺度记为 $T$，按 439 第 4–5 节，各行在 [464 式 (1)](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 的参数为

| 情况 | $B$ | $R$ | $K$ | 对偶上端 $M_i$ | 另乘的系数 |
|---|---:|---:|---:|---:|---:|
| $b\nmid\ell$ | $P$ | $R_0$ | $P^2 R_0$ | $M$ | $1$ |
| $\ell=b r\ne0$ | $1$ | $R_0/P$ | $R_0$ | $M/P^2$ | $P$ |

第一行逆元相位为 $\mathrm e_{bs}(\pm m a\overline{e\ell})$。第二行合计原来约掉的 $b$，除以 $P$ 后系数有界，保留 $\mathrm e_s(\pm m a\overline{e r})$。此行 $a$ 本身已经指定所在的块。因此即使删去部分标签，两个平方和都可按表应用 467。$R_0/P=S/H>1$，两行均满足 (1) 对变换长度的要求。原来 $a,b$ 均与 $Ag$ 互素，实际位置 $s$ 也是如此。

两行在 439 的归一化下，每一块均为
$$
         \frac1e (T/M_i)^{d_*}
                     \times\text{467 式 (1) 左边}.                  \tag{3}
$$
确实，第一行的平方系数 $S/(P^2 M^2)$ 乘 $T P^2 R_0$ 等于 $T/(e M)$，第二行的 $S/M^2$ 乘 $T P^2 R_0$ 等于 $T/(e M_2)$。再乘 $(M_i/T)^{2\theta}$ 即得。$M_i\le S^2$，$T\lesssim M_i$，超过部分按任意阶衰减。

若 $T\le S^{3/2}$，用 467 式 (3)。写 $z=T/M_i$，两行都有 $B^2 S/M_i=P^2/(R_0 e)$。由 $K\le P^2 R_0$，
$$
    z^{d_*}\min(K,B^2 S/T)
       \le K^{1-d_*}\left(\frac{B^2 S}{M_i}\right)^{d_*}
       \le P^2 R_0^{-\omega}e^{-d_*}\lesssim1 .
$$
常数项也满足同一要求。若 $T>S^{3/2}$，用 467 式 (1) 后，(3) 至多
$$
    \lesssim\frac1e(1+P^{3/2}M_i/S^{7/4})
                    \le \frac1e+\frac{P^{3/2} R_0}{S^{3/4}} .       \tag{4}
$$

## 4. 先定 $e$ 再合计

扩大 $t$ 后，$e\asymp E$ 只限于所有原位置上出现过的取值。$e\mid Ag$ 给出 $\lesssim\min(E,F_*)$ 个可能，因为每个 $e$ 都是一个 $A$ 的除数乘一个 $\ll G$ 的正整数。由 (4)，合计在任一倍段上至多
$$
           \lesssim 1+F_* P^{3/2} R_0/S^{3/4}\lesssim1 .
$$
因此无需在扩大后把每个 $t$ 仍当作只有除数个 $e$。对倍段及模式按二范数合计，由 $\sqrt J(S/J)^\theta\lesssim\sqrt S$，得到 (2)。

特别地，在 [441 式 (3)](441-a-dilated-criterion-for-the-four-prime-remainder.md) 的指数中，若原来的 $H$ 由 $H/\delta$ 代替，$F_*=F/(P\delta)$，$P=A^\alpha,\ S=A^\sigma$，则最后一项的指数恰为
$$
   (f-\alpha-\xi)+1.5\alpha+(\sigma+\alpha-h+\xi)-.75\sigma
                =1.5\alpha+.25\sigma-(2q-1),\qquad
                    \xi=\log_A\delta .
$$
这个条件与 $\delta$ 无关。它替换了 [463](463-best-dilation-at-each-of-the-remaining-samples.md) 中的 $V$ 及 `E+` 等项。相同放大素数的平方仍须另算。

## 5. 复验

[DilationDivisorSum.lean](DilationDivisorSum.lean) 核两行归一化、短块插值、截点、长块合计和 $\xi$ 抵消五条局部命题。[程序](check_468.py) 在 282 组参数上核 28,812 个短块、16,188 个长块与 709 个不变换的除数段，另枚举 28,052 个除数标签和 2,978 段并集。
