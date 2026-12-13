# 在同一个有符号谱和上择取两端估计

## 1. 四枚互异的谱和

取 [455 第 1 节](455-keeping-the-two-signs-in-the-short-prime-variance.md) 的四枚互异素数、两枚对数幂大小的辅助素数 $a,a'$、$g\asymp G$、$s,t,r_0,u,Q,\mathscr P$ 及双符号的 $\mathcal K_{s,t}$。保持 $|j|\asymp J_0\lesssim S$ 的一个符号，差值 $k$ 则在同一个和内保留正负。尺度改为下列范围。$A$ 逐个取充分大的偶数，$\lesssim$ 允许任意预定的小幂
$$
  \begin{gathered}
  .14284\le x\le.14582,\qquad
      .529\le q=\pi+\eta,\quad \pi\le.5,\quad \eta\le.0625,\\
                  21x+.0001\le1+4\pi+\eta,\\
  N=A^x,\quad S=N^2,\quad B=A^\pi,\qquad
     f=x-\eta,\quad h=x+2\pi+\eta-1,\quad r=2x-h,\\
      F=A^f,\qquad H=A^h,\qquad R=S/H=A^r,\qquad
                      1\le G\lesssim F .
  \end{gathered}                                                      \tag{1}
$$
允许整格误差 $o(1)$，在尺度相等处用实际长度并计入对数幂。特别是 $F H\lesssim S$ 仍由 $B\le\sqrt A$ 给出。按 [455](455-keeping-the-two-signs-in-the-short-prime-variance.md)、[458](458-completing-the-longer-progression-on-the-zero-determinant.md)、[459](459-switching-away-from-the-repeated-prime-and-averaging-the-poles.md) 所列书面输入有
$$
 \boxed{\displaystyle
    \sum_{\mathscr P}|\mathcal K_{s,t}|
       \lesssim (S/G)^2\sqrt S\, H\,
           \left(1+\left(\frac{R^5 G^2}{S^2}\right)^{1/3}
                                                     \right)^{1/2}.} \tag{2}
$$
两投影的大小仍各为 $\lesssim S/G$，每位置的重数 $\lesssim1$。本篇估计没有 $\theta f$ 的基底损失，其中 $\theta=7/64$。

## 2. 两个对偶长度段

先核对参数。由 (1) 得
$$
 \begin{gathered}
  .07688\le f\le r\le x-.014,\qquad
   1+f-8x\le-.028,\quad 2\theta(h+2x)-h\le-.05,\quad
                  2h-\pi\le-.083.                                 \tag{3}
 \end{gathered}
$$
这里 $\eta\ge.029$，$2\pi+\eta\ge(21x-.9999+\eta)/2$。所以 $H>N$、$H<S$ 都有幂余量，且 $A F\ll S^4$ 有固定幂余量。

在 [455 第 2 节](455-keeping-the-two-signs-in-the-short-prime-variance.md) 的 Kuznetsov 展开中，对连续和全纯谱直接使用实参数和整权的核界。若 $Z^2\asymp_{\log}(G/F)(J_0/S)/D$，实参数核在 $Z\lesssim1$ 只需对数幂，零参数取极限，全纯核由正阶 $J$ 函数给出同一上界。对大谱高按归一导数分部积分。具体可用 [Pascadi 引理 D、命题 E](https://arxiv.org/html/2404.04239v2#S3) 和 [351 式 (1)、(4)](351-keeping-both-signs-through-the-cusp-transform.md) 的小参数级数。因此这两份在 455 式 (3) 和普通谱大筛后没有 $(F/G)^\theta$。这一步没有对纯虚的 Maaß 谱参数使用实参数界。

对低位 Maaß 尖点谱，仍在原层 $Q=st$，以 $v\mid B_*$ 记 [455 第 2 节](455-keeping-the-two-signs-in-the-short-prime-variance.md) 的 Hecke 除数，$B_*=Ag$ 或 $Aga$。该节式 (4a) 允许把 $\max(1,F/G)^{\rho_f}$ 放到第一列，其中 $\rho_f$ 为谱参数虚部的绝对值。确实 (3) 给出了该式所用的 $AF/S^4$ 余量，补全指标的层内部分 $b>1$ 时 $b\gtrsim N\gtrsim F/G$。余下 $(S/J_0)^\theta$ 可由 $\sqrt{J_0}$ 支付。

第二列照 455 第 3–5 节。$v>H$、添轴、升层、逆元零模式、$T\le S$ 均只用到 (3)、$v\mid B_*$、$R<N$ 的固定幂余量和 $v\le H$ 时 $Rv\le S$。有符号变换之前在同一低谱截断上恢复所有 $k$ 块，不能用单符号的对偶长度代替。对余下 $1\le v\le H,\ X=vR,\ S\lesssim T\lesssim SX$，只需估计
$$
       \left(\frac T{SX}\right)^{1-2\theta}
                         \frac{\mathfrak E}v .                       \tag{4}
$$
这里的逆元分母为 $p=a's$ 或 $s$，新层 $a'st$，逆元的固定分子为 $\pm a$（相同辅助素数先同时改为 1）。若 $a'\mid v$，相位已约去 $a'$，如 [455 式 (4)](455-keeping-the-two-signs-in-the-short-prime-variance.md)，故 $(av,p)=1$。当 $\ell$ 是 $a'$ 的倍数时也可将 $a'$ 移入 $v$，或在求和仍保留 $\ell$，取分母 $s$。所有辅助因子与坐标伸缩至多为固定对数幂。

## 3. 对每个 $v$ 取较小值

记
$$
      U=\frac{R^2 G}S,\quad V=\frac{G R}X,\quad
      E=\frac{R^2\sqrt{XG}}S,\quad E'=\frac{RX\sqrt G}S,\quad
                           D_*=\frac{R^5G^2}{S^2}.
$$
在固定 $s,v$ 的共同模式下，[459 式 (1)](459-switching-away-from-the-repeated-prime-and-averaging-the-poles.md) 给 $\mathfrak E/v\lesssim 1+U+V$。若 $X>S A^{-.005}$，由 (3) 有 $G R\lesssim S A^{-.028}$，$V$ 已小于 1。若 $X\le S A^{-.005}$，[458 式 (2)](458-completing-the-longer-progression-on-the-zero-determinant.md) 还给
$$
                  \mathfrak E/v\lesssim 1+\sqrt U+E+E' .
$$
第一种估计在实际层上去掉短指标的非单位误差后才补齐 $t$，第二种用原来的稀疏集合。两者都在估同一个非负平方和，取小不需要让两个被扩大的集合相同。

现在用
$$
       U^3=D_*\,\frac{RG}S\lesssim D_*,\qquad
       E^2V=D_*,\qquad E'^2 V^2=D_*\frac G R\lesssim D_* .
$$
分别给出 $\min(E,V)\le D_*^{1/3}$ 和 $\min(E',V)\lesssim D_*^{1/4}$。由 $\min(E+E',V)\le\min(E,V)+\min(E',V)$，两段 (4) 都至多 $\lesssim1+D_*^{1/3}$。对 $v$ 只在固定 $g,a,a'$ 后用 $B_*$ 的除数界，对 $T$ 合计二进段。将 455 的谱 Cauchy 两份合并，即为 (2)。

## 4. 回到相对费用

乘回 [335 式 (8)–(9)](335-the-short-prime-through-13392.md) 的 $B\sqrt{r_0}$、合计 $g$、除以该文式 (5)，四枚互异的相对费用为
$$
        \lesssim \frac{S H}B
             \left(1+(R^5 F^2/S^2)^{1/3}\right)^{1/2}.
$$
置 $a_0=3x+q-1$，相对费用的**平方**两项指数为
$$
        2a_0\le-.00008,\qquad
        2a_0+\frac{5r+2f-4x}{3}
                =\frac{21x-1-4\pi-\eta}{3}\le-1/30000 .             \tag{5}
$$
两项在 $\pi=.5,\eta=.0625$ 的临界点同为 $x=7/48$。本篇只用 (1) 的固定余量，尚需另外处理有共享素数的项。

[MixedDualRange.lean](MixedDualRange.lean) 直接核对 (3)、(5) 和两个取小的连续不等式。[复算程序](check_460.py) 检查 16 个有理顶点及 1,824 组交接费用。458–460 合计 16 条局部定理已在锁定的 Lean 4.36.0 和 Mathlib 编译通过，未将 Kuznetsov、换层或 (2) 形式化。
