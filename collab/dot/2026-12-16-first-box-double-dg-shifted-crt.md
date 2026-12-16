# 固定右对 Gram：用四素数 CRT 对左素数交叉项保持符号

沿用 [固定右对 Gram](2026-12-16-first-box-double-dg-right-gram.md) 的 $B=st$、$X=BG$、$d\asymp N$、$s,t\asymp S$，固定整数 $n,k$，仅用 $d,s,t$ 上 $Ank$ 都为单位的标签。本稿加强的是上一稿固定 $B,n,k$ 的方差，不是不同 $B$ 的交叉估计；最终仍有正幂缺口。

## 1. 实际右相关的第二次相关可补全

以下 $p$ 为奇素数。设 $F_c(w)=1_{w\ne0}\mathrm{Kl}_{2,p}(c/w)$、$c\ne0$，$C(j)=\sum_w F_c(w)\overline{F_{c'}(w-j)}$。采用正号完整 Fourier。开和换元给 $\widehat F_c(h)=\mathrm{Kl}_{3,p}(c h)$（$h=0$ 时两端均为 $1$），故
\[
 \frac{C(j)}{p^{3/2}}
    =\frac1{\sqrt p}\sum_{h\bmod p}
      \left(\frac{\mathrm{Kl}_{3,p}(c h)}p\right)
      \overline{\left(\frac{\mathrm{Kl}_{3,p}(c' h)}p\right)}
      e_p(-h j).                                                     \tag{1}
\]
这里是真正的 **rank-two × rank-two** 右开频相关；不可把它换成两条单倒数相位的 Möbius 恒等式。后者只在先反转 $n$ 之类的另一种组织中出现。

令 $U(j)=1_{j\ne0}C(j)/p^{3/2}$。则 $|U|\ll1$，并且在每个 $\delta\ne0$、$b\bmod p$ 上，
\[
 \sum_{j\bmod p} U(j+\delta)\overline{U(j)}e_p(bj)\ll\sqrt p.       \tag{2}
\]
证明：在 (1) 的 Fourier 输入上采用正规化 Kloosterman 层。所需标准局部事实是 Katz [Gauss Sums, Kloosterman Sums, and Monodromy Groups](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf) §§7.3、10、11：rank 3 几何群 $SL_3$，有限点只有 $0$ 非平凡（单一幂单块），无穷远 break 为 $1/3$。若 $c'\ne\pm c$，[Fouvry–Kowalski–Michel, Example 2.3(1)](https://arxiv.org/pdf/1405.2293#page=9) 的几何直积结论适用，故 Fourier 输入在 $\mathbb G_m$ 几何不可约。若 $c'=c$，它按 $V\otimes V^*=1\oplus\mathrm{Ad}$ 分解；若 $c'=-c$，由 $\mathrm{Kl}_3(-x)=\overline{\mathrm{Kl}_3(x)}$，按 $V\otimes V=\operatorname{Sym}^2 V\oplus\wedge^2 V$ 分解。后两种各组成秩不同；Frobenius 不会把两组成交换。每个非常数组成在 $0$ 非平凡幂单（一般几何直积情形中两个非标量幂单矩阵的张量非恒等，三个特殊情形的非平凡表示，其核至多为中心）；在 $\infty$ 的 break 至多 $1/3$，因张量和子商均保留此上界。常数组成仅给 Fourier 点 $j=0$ 的尖峰。

按 [Fouvry–Kowalski–Michel, On the conductor of cohomological transforms, Corollary 14.2 and Remark 14.3](https://www.numdam.org/item/10.5802/afst.1671.pdf#page=50) 的 Fourier 层结论，非常数组成的正规化 Fourier 仍几何不可约、导子一致。任何两个 Fourier 组成若在 $j\mapsto j+\delta$ 后仅差线性 Artin–Schreier 扭结，反向 Fourier 给原组成间一个 $h\mapsto h\pm b$ 位移和 $e_p(\pm\delta h)$ 扭结。两边有限非平凡点的位置迫使 $b=0$；但 $\delta\ne0$ 的线性扭结在无穷远给 break 1，与原有 break $\le1/3$ 矛盾。故相关无几何平凡组成，Deligne 完整和即为 (2)。从几何中间延拓表改回 (1) 的 $h=0$ 约定（单点有界改变）只造成均匀 $O(p^{-1/2})$，不影响 (2)；在 $j=0$ 对**已去尖峰**的有界表强制补零也不影响。primitive 情况在 $w=0$ 额外加 $1/(p-1)$；在 $j\ne0$ 的完整右相关只有两条点修正，各 $O(p^{-1/2})$ 原量纲，在 (2) 中更小；$j=0$ 另估。此论证使用 Deligne、Katz、Fourier 层输入；有限测试不验证它们。

## 2. 用一个短区间装下四个独立局部坐标

在 $d\ne d'$ 固定时放 $D=dd'$。在原 $h$-Poisson 中，把差相位写为
\[
  \theta_i-\theta_{i'}+j/B
       = \ell/D+j/B+a/m\pmod1,
\]
其中 $\ell$ CRT 记录两个左单位坐标，$a/m$ 是两条差商分数之差。置 $z=\ell B+jD\bmod BD$，则 $j\equiv z\bar D\pmod B$，两枚左素数分别线性恢复自己的坐标（单位洞仍补零）。Poisson 核是周期化的 $X\widehat W(X(z/(BD)+a/m))$。把周期化展开到整数 $z$，得到围绕中心 $-BDa/m$ 的 Schwartz 窗，长度
\[
                         L=BD/X=D/G.
\]
左边两个正规化系数是 $1_{w\ne0}\mathrm{Kl}_2(c/w)/\sqrt{p}$ 的可逆线性重标。由于不同平移在仿射线上有不同的野分歧点（原 Kloosterman 层的无穷远），它们也满足 (2)：Deligne 相关中不同有限分歧点不能由线性 Artin–Schreier 指数扭结改变。右边两枚因子用 (2)，严格保留 $s\nmid j,t\nmid j$。余下的是短 $z$ 窗中的四局部**有符号乘积**，绝不对 $\ell,j$ 逐点取绝对值。$h$ 帽可依 $d,g$、导数一致；在平方中固定这四标签后仍为统一的 Schwartz 窗，通常的平滑块分解损 $A^\epsilon$。

## 3. 一步模数差分和全部归一化

取步长 $s$，使这枚右素数上的因子不变。对正规化和 $T$ 平移 $i s$，$1\le i\le J\asymp L/s$，对外 $z$ 作 Cauchy。相同 $i$ 付 $L^2/J$；不同 $i$ 时 $0<|i-i'|<\min(d,d',t)$（实际 $L/s\le O(N^2/(GS))\ll N$），所以余下三枚模数 $d,d',t$ 全部进入 (2)。对模 $M=dd't$ 平滑补全，用 $\ll\sqrt M$ 的任意加性频率界，得
\[
 |T|^2\lesssim Ls+L\sqrt{dd't},\qquad
 |T|\lesssim L\,\left(\frac{G\sqrt S}{N}\right)^{1/2}.          \tag{3}
\]
$q$-差分这一式也可直接从把每个平移窗完整扩到整数做 Cauchy 得到：窗乘积的正规化 Fourier $\ell^1=O(1)$，故每份非对角不完全相关为 $O(\sqrt M)$。对 Schwartz 尾分固定倍块到 $A^\epsilon L$ 并控制其均匀衰减，即仍有 $A^\epsilon$ 版本。

恢复制去的左右点：
* $d=d'$ 时用原来一般 $j$ 的计数，少一枚 $d'$，贡献相对旧一般项 $O(1/N)$。原稿 $j=0$ 计数包括这里。
* 恰一边 $p\mid j$ 和两边 $j=0\bmod B$ 仍用原稿分计数。恰一边在旧一般量以下 $S^{-1/2}$；双边保留原同标签对角 $N^3 B^2$（统一 $X/G$ 在外），非同标签少 $B^{-1/2}$。
* 原来的 $d\mid h$ 及 primitive 左常数补回在方差只用 $O(XB^2)$；右 $h$ 单位掩码可在非负平方中放宽（原稿）。
* 若裁 $(h,g)<L_*$，按原稿对坏 $h=mi$、$m\mid g$ 分组；每组 $g,m$ 固定，乘 $m$ 后 CRT 仍可逆，$X$ 换 $X/m$、$L$ 换 $mL$。仍有 $(mL)/s\ll N$，因 $m\le O(G)$、$N\ll S$。故 (3) 相对其未经签号的计数至少保留同一因子 $(G\sqrt S/N)^{1/2}$。把前原稿坏块的实际计数、$1/g^2$ 和每 $h$ 至多 $A^\epsilon G/L_*$ 条坏行代回，坏块至多
\[
 X\left(N^3 B^2/L_*^2+
 \frac{N^5 B^{3/2}}{G L_*}\left(\frac{G\sqrt S}{N}\right)^{1/2}\right).
\]
恰单尾、双尾与 $d=d'$ 的旧计数也低于该预算。保留/删去采用平方范数三角不等式，不在裁剪后的 $h$ 上假定光滑性。

于是对原固定右对短 $h$ Gram，
\[
 \boxed{\displaystyle
 V_B(n,k)\lesssim \frac XG\left(
          N^3 B^2+N^5 B^{3/2}\left(\frac{G\sqrt S}{N}\right)^{1/2}
                                     \right).}                    \tag{4}
\]
一般项的**方差**指数节省至少 $.05606125$（$G\le F$ 时写 $(q_0/2)-(3\sigma/4)$）。若仍按旧稿随后对 $n,k,B$ 分别取绝对值，原归一化上界改为
\[
             H^2\sqrt G\,S/\sqrt N\ +\ H^2 N^{1/4}G^{3/4}S^{5/8}.
\]
两个最坏指数为 $+.47449750$ 与 $+.586399375$。故这是实质的固定右对交叉方差节省，不是第一盒关闭，也不优于另一 Mellin 路整体的独立上界。尚需把 $n,k,B$ 的符号利用起来。
