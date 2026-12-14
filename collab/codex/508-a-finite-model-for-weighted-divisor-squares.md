# 带素因子权的除数平方和转到有限独立模型

## 1. 除数列可以带符号

目标是估计 [507 式 (2)](507-a-single-large-prime-part-at-the-two-cutoffs.md) 中不含小素因子的第一项。在这里用 [504 第 1 节](504-cutting-the-original-prime-row-at-the-product.md) 的原 $A,L,U,r,v,b,c$ 及全部端点，$A$ 是逐个给定的充分大偶数。写
$$
 \ell=1+\log L,\qquad Z=\exp(L/\ell^2).
$$
固定 $K\ge1$，每个素数任取 $0\le g(p)\le K$，令 $G(c)=\prod_{p\mid c}g(p)$。可用 $g=0$ 禁止整除，也可用 $g>1$ 给素因子多的行加权。对每个 $r,b$ 给出实数列 $|\lambda_{r,b}(d)|\le1$，只支于 $d\le U$、$(d,A)=1$ 的平方自由数，记
$$
      F_{r,b}(c)=\sum_{d\mid c}\lambda_{r,b}(d),\qquad
      \mathcal T=\sum_{rv+bc=A}(\log v)(\log b)\,G(c) F_{r,b}(c)^2.
$$
独立模型只含 $p\le U,\ p\nmid A$ 的素数。每个素数以概率 $w_p$ 被选入，$\mathcal N$ 是所有选中素数之积，其中
$$
       V=\prod_{\substack{p\le Z\\p\nmid A}}
                \left(1+\frac{g(p)-2}p\right),\qquad
       w_p=\begin{cases}
          g(p)/(p-2+g(p))& p\le Z,\\
          1/p & Z<p\le U .
        \end{cases}
$$
因 $2\mid A$，$V>0,\ 0\le w_p<1$。对固定任意 $\eta,J>0$，
$$
 \boxed{\displaystyle
  \mathcal T\le A L^{1+\eta} V
      \sum_{r,b}\frac{\log b}{rb}\,
                     \mathbb E F_{r,b}(\mathcal N)^2
                 + O_{K,\eta,J}(A L^{-J}).}                        \tag{1}
$$
右边取原来的两段素数及 $(rb,A)=1$。任取子集只须将剩余行的 $\lambda$ 置零。式 (1) 不用图估计，也不要求 $\mathcal N$ 在实际 $c$ 的区间内。特别地，在独立模型上只估 $F^2$ 就够，不必要求 $\mathcal N$ 的所有除数都小于 $U$。

## 2. 上端素因子

先用 $G_Z(c)=\prod_{p\mid c,\ p\le Z,\ p\nmid A}g(p)$。原行 $(c,A)=1$，所以若 $\omega_{>Z}(c)\le\eta\log L/\log(2K)$，则 $G(c)\le L^\eta G_Z(c)$。其余行可付任意负对数幂。

确实，任取固定 $B>1$，$G(c)F_{r,b}(c)^2\le(4K)^{\omega(c)}$。给定 $b,c$，$rv=A-bc$ 至多一种有序分解，因为原区间上 $r<v$。令 $g_1(p)=4K B^{\mathbf1_{p>Z}}$。对 $X=A/b$，
$$
   \sum_{n\le X}\prod_{p\mid n}g_1(p)
   \le X\prod_{p\le X}\left(1+\frac{g_1(p)-1}p\right)
   \ll_{K,B} X L^{4K}\ell^{O_{K,B}(1)} .
$$
第一步按平方自由除数展开，第二步用 $\sum_{Z<p\le A}1/p=O(\log\ell)$。乘 $B^{-\eta\log L/\log(2K)}$，两个对数权用 $L^2$，合计 $1/b$ 只损对数，取 $B$ 充分大即得。此后只对 $G_Z$ 放大计数集。

## 3. 在放大集上截断

固定 $r,b$。放宽到 $1\le c<A/b,\ r\mid A-bc$，要求 $p\nmid A-bc$ 对 $p\le Z,\ p\nmid A$ 成立。每个原行满足这些条件，因为 $r,v>Z$。用 $\log v\le L$，在放大集仍用同一个 $F_{r,b}(c)^2$，保留 $\lambda$ 上的单位条件。此时逐素数的权为
$$
    1+f_p(c)=1+(g(p)-1)\mathbf1_{p\mid c}
                           -\mathbf1_{p\mid A-bc}.
$$
两类不交，$b>Z$，故权非负。只对这些 $p$ 展开 $\prod_p(1+f_p)$，截在次数 $R=\lceil C_0\ell\rceil$。

说明在合计后可用双侧误差。每个 $c$ 的绝对尾至多
$$
    2^{-R}\prod_p(1+2|f_p(c)|)
            \le 2^{-R} \tau(c)^{C_1}\tau(A-bc)^{C_1}
$$
其中 $C_1$ 只依赖 $K$。$F_{r,b}^2\le\tau(c)^2$。给定正整数 $y=bc<A$，$b\mid y,\ r\mid A-y$，故总和（含外系数和对数）至多
$$
    2^{-R}L^{O(1)}
       \sum_{y<A}\big(\tau(y)\tau(A-y)\big)^{C_1+3}
      \ll 2^{-R} A L^{O_K(1)+O(1+\eta)} .
$$
末步用 Cauchy 和固定阶除数矩。这里没有在放宽后继续用 $v$ 为素数的唯一性。先按精度固定 $C_0$ 即可。

## 4. 计数与模型

展开平方为 $i,j$ 两列，写 $d=[i,j]\le U^2\le A^{1/8}$。有 $(d,Arb)=1$，因为 $r,b>U$。截断内每个单项式固定 $p$ 及所选的类。对 $d\mid c$ 和 $r\mid A-bc$ 同时使用中国剩余定理。若 $p\mid d$，只有 $p\mid c$ 的类相容，不另付密度。若 $p\nmid d$，两个类各付 $1/p$。每个相容项的误差至多常数，类数及系数均可用 $(2+2K)^R$ 控制，模数的新增部分至多 $Z^R=A^{o(1)}$。连同所有 $r,b,i,j$，舍入费用至多 $A^{1/4+1/2+1/8+o(1)}$。

补回密度主项中的截断尾。给定 $d$，相对于 $A/(brd)$，绝对尾至多
$$
       2^{-R}(1+2K)^{\omega(d)}
          \prod_{p\le Z}\left(1+\frac{2K+2}p\right).
$$
强制素数即使很多也只付第一项的素因子幂。每个平方自由 $d$ 对应至多 $3^{\omega(d)}$ 组 $(i,j)$，故合计调和和
$\sum_{d\le U^2}(3+6K)^{\omega(d)}/d\ll_K L^{O_K(1)}$。增大 $C_0$ 即够。

主项中 $p\mid d,\ p\le Z$ 的因子（包含 $1/d$ 中的 $1/p$）为
$$
            g(p)/p=\big(1+(g(p)-2)/p\big)w_p .
$$
未强制的因子只给 $V$，$p>Z$ 若整除 $d$ 则给 $1/p$。所以全部主项除以 $A V/(br)$ 后恰为
$$
    \sum_{i,j}\lambda_{r,b}(i)\lambda_{r,b}(j)
                     \prod_{p\mid[i,j]} w_p
                =\mathbb E F_{r,b}(\mathcal N)^2.                   \tag{2}
$$
带回第 2–3 节的外因子得 (1)。这里用整个平方和的非负性放大，未对 $\lambda(i)\lambda(j)$ 使用单侧筛界。后文还要用直接推论
$$
 \mathcal T\ll A L^\eta\ell^{O(1)}
       \exp\!\left(\sum_{\substack{p\le Z\\ p\nmid A}}\frac{g(p)}p\right)
            \sup_{r,b}\mathbb E F_{r,b}(\mathcal N)^2
                      +O_{K,\eta,J}(A L^{-J}).                      \tag{3}
$$
由 $\log(1+t)\le t$，$L^2 V$ 至多是上式的指数因子乘 $\ell^{O(1)}$，用到了 $A/\varphi(A)\ll\ell$，$\log Z=L/\ell^2$。两个素数区间给 $\sum1/r\ll1,\ \sum(\log b)/b\ll L$。

## 5. 复验

[程序](check_508.py) 在 40 个完整周期中以 14,616 个非零候选核 1,930 个平方项，再核 7,107 个截断和 14,336 个局部密度。[TransferOfSievedSquares.lean](TransferOfSievedSquares.lean) 的 8 条定理检查 (2) 的换序、局部归一、截断和舍入指数。执行 `python -B -X utf8 collab/codex/check_508.py`。渐近误差和 (1) 没有形式化。
