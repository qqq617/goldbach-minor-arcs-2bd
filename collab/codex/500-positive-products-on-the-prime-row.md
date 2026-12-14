# 原素数行上带指定因子的正积估计

## 1. 逐行保留局部因子

沿用 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的全部条件，$A$ 为充分大偶数，$L=\log(2A)$，$c=(A-rv)/b$。本篇单独估计正权，不用 488–494 的图和谱输入。设 $K\ge1$ 固定，在不同素数上任取 $0\le g(p)\le K$，记
$$
 G(n)=\prod_{p\mid n}g(p),\qquad
 D(n)=\prod_{\substack{p\mid n\\p>2}}\frac{p}{p-2},\qquad
 \mathfrak s(A)=\prod_{\substack{p\mid A\\p>2}}\frac{p-1}{p-2}.
$$
空积为 1。$g$ 可以随 $A$ 变化，可以在任意一批素数上为零。令 $z=A^{1/1000}$，$1\le w\le A^{1/10}$。若 $(w,A)>1$ 则 $w\mid c$ 无解。否则对每一对原素数 $r,b$，
$$
 \boxed{\displaystyle
 \sum_{\substack{v,\ c\ge1\\rv+bc=A,\ w\mid c}}
             (\log v)\,G(c)
 \ll_K \frac{A}{br L}\mathfrak s(A)
      \frac{G(w)D(w)}w
       \exp\!\left(\sum_{\substack{p\le z\\p\nmid Aw}}\frac{g(p)}p\right).
 }                                                                    \tag{1}
$$
$w$ 可以有重因子。特别地，$w=p^2$ 时其分子只出现一次 $g(p)$。常数不依赖 $A,r,b,w,g$。对 [498 第 1 节](498-sifting-both-factors-at-a-moving-divisor-cutoff.md) 的 $r,b$ 子集乘 $\log b$ 合计，只需将 $1/(br)$ 换为 $H_rH_b$，其中 $H_r\ll1,\ H_b\ll L$。取全窗、$w=1$ 时 (1) 给出
$$
 \sum_{rv+bc=A}(\log v)(\log b)G(c)
 \ll_K A\mathfrak s(A)
                   \exp\!\left(\sum_{p\le z,\ p\nmid A}g(p)/p\right).     \tag{2}
$$
$\mathfrak s(A)\asymp A/\varphi(A)\ll1+\log L$。前一比较来自对 $p>2$ 的可和误差 $O(p^{-2})$，后一估计把 $p\mid A$ 分在 $L$ 两边，再用 Mertens 公式与 $\omega(A)\ll L$。例如 $g=1$ 时 (2) 的右端为 $O(AL)$，排除 $p\mid A$ 的调和和抵消了 $\mathfrak s(A)$。

## 2. 分段上界筛的取整

先记一条计数。设 $d$ 平方自由，$(d,Aw)=1$，$d\le A^{51/1000}$，$p\mid d\Rightarrow p\le z$。取 $1<Y\le z$。数 $1\le c<A/b$，要求 $wd\mid c,\ r\mid A-bc$。对所有 $p\le Y$ 再要求
$$
                 p\nmid A-bc,\qquad
                 p\nmid c\ \text{若 }p\nmid wd .
$$
若原行中 $p\le Y$ 所有整除 $c$ 的素数均已在 $wd$ 中，则上述限制全满足，因为 $r,v>z$。写 $c=wd(a_0+rj)$，$a_0\equiv A\overline{bwd}\pmod r$，$r>w$ 且 $r>z$。$j$ 的区间长 $X=A/(brwd)$，可用半开区间放大。每个 $p$ 所禁类数为
$$
 \nu(p)=\begin{cases}
   0 &p\mid wd,\\
   1 &p\mid A,\\
   2 &p\nmid Awd.
 \end{cases}
$$
在第二行，两个条件禁止同一类。在第一行，$p\nmid A$。因 $2\mid A$，总有 $\nu(p)<p$。

记 $V(Y)=\prod_{p\le Y}(1-\nu(p)/p)$。分成有限个非空组
$$
   Y^{2^{-i-1}}<p\le Y^{2^{-i}},\quad i\ge0 .
$$
一组命中 $m$ 个禁类的整数，以上界 $\sum_{k=0}^{2(i+1)}(-1)^k\binom{m}{k}$ 代替通过指示。$m=0$ 给 1，$m\ge1$ 给 $\binom{m-1}{2(i+1)}\ge0$。逐组相乘仍是上界。展开后，选出素数的积 $t$ 满足
$$
                  t\le Y^{\sum_{i\ge0}2(i+1)2^{-i}}=Y^8 .
$$
各组不交，一个 $t$ 的选择唯一。中国剩余定理给主项 $X\prod_{p\mid t}\nu(p)/t$，取整误差至多 $2^{\omega(t)}$，故总误差 $\ll Y^8\log(2Y)$。

主项按组相乘。组内的独立禁类模型取概率 $\nu(p)/p$，有 $\sum_{\rm 组}\nu(p)/p\le C$ 和 $V_i=\prod_{\rm 组}(1-\nu(p)/p)\ge c_0>0$，由 Mertens 公式及 $1-\nu(p)/p\ge1/3$。偶截断与下一奇截断夹住 $V_i$，相差至多 $C^{2i+3}/(2i+3)!$。因此相对放大至多
$$
             \prod_{i\ge0}\left(1+\frac{C^{2i+3}}{c_0(2i+3)!}\right)
                           \ll 1 .
$$
这个模型只计算中国剩余定理主项。总计数 $\ll XV(Y)+Y^8\log(2Y)$。用 $X\ge A^{99/1000}$ 与
$$
  (1+\log Y)^{-2}\ll V(Y)\ll
     \mathfrak s(A)D(w)D(d)(1+\log Y)^{-2}
$$
可吸收取整误差。这里以 $p=2$ 取 $1/2$、$p>2$ 取 $1-2/p$ 为基准。得上界
$$
           \ll \frac{A}{brwd}\,
                \frac{\mathfrak s(A)D(w)D(d)}{(1+\log Y)^2}.         \tag{3}
$$

## 3. 小素因子乘积首次越过 $A^{1/20}$

对每个原行，把整除 $c$ 而不整除 $w$ 的 $p\le z$ 从小到大列出，只计一次。依次相乘，取首次超过 $A^{1/20}$ 时的积 $d$，若一直未越过就取全部的积。这样 $d\le A^{51/1000}$。始终有 $wd\mid c$，$G(c)$ 中已取的因子精确为 $G(w)G(d)$，$w,d$ 中的素数在 $c$ 中再出现不产生费用。

未越过时取 $Y=z$。还未计入的素因子全大于 $z$，至多 1000 个。对每个 $d$ 用 (3) 后乘 $L K^{1000}G(w)G(d)$。再对 $d$ 求和时用
$$
 \sum_d\frac{G(d)D(d)}d
    \le\prod_{\substack{p\le z\\p\nmid Aw}}\left(1+\frac{g(p)}{p-2}\right)
    \ll_K \exp\!\left(\sum_{\substack{p\le z\\p\nmid Aw}}\frac{g(p)}p\right)
$$
即可，这里只对上述允许的平方自由 $d$ 求和。

已越过时按最后一枚素数 $p_*$ 分组，记 $Z_j=z^{2^{-j}}$，取 $Z_{j+1}<p_*\le Z_j$。用 $Y=Z_{j+1}$，余下未计入的素因子至多 $2000\cdot2^j$ 枚。相对未越过的情形，筛密度至多多付 $O(4^j)$，乘积至多多付 $K^{2000\cdot2^j}$。用 $d>A^{1/20}$ 与 $P^+(d)\le Z_j$，令
$$
  B=40020(1+\log K),\qquad \rho=B\,2^j/\log A.
$$
则该组的调和和至多
$$
 e^{-B2^j/20}
      \prod_{\substack{p\le Z_j\\p\nmid Aw}}
                       \left(1+\frac{g(p)p^\rho}{p-2}\right)
 \ll_K e^{-B2^j/20}
         \exp\!\left(\sum_{\substack{p\le z\\p\nmid Aw}}\frac{g(p)}p\right).
$$
确实 $\rho\log Z_j=B/1000$，故 $p^\rho-1\ll_K\rho\log p$，而 $\sum_{2<p\le Z_j}(\log p)/(p-2)\ll\log Z_j$。因此乘积的额外对数为 $O_K(1)$。由于
$$
    \sum_{j\ge0}4^j K^{2000\cdot2^j} e^{-B2^j/20}<\infty ,
$$
合计 (3) 并用 $\log v\le L$ 即得 (1)。整个论证允许对原来的 $v$ 区间再取任意子集。

## 4. 复验

运行 `python -B -X utf8 collab/codex/check_500.py`。[程序](check_500.py) 核对 60 组局部计数和 138,600 个完整周期中的剩余类、10,800 组容斥状态、21,998 个分解样本，含 3,796 次首次越过阈值。[PositiveProductsOnThePrimeRow.lean](PositiveProductsOnThePrimeRow.lean) 的 9 条局部定理在锁定的 Lean 4.36.0 与 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。含分组模数的求和公式和局部因子比较。上界筛和 (1) 未形式化。
