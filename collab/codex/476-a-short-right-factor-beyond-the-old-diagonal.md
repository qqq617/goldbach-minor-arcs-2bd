# 右内列较短时越过原对角线

## 1. 估计对象

沿用 [417 第 1 节](417-a-marked-prime-in-any-short-product.md)，左侧取一至三枚独立区间内的真素数的短积 $U\asymp N$，各素数与 $A$ 互素且至少 $A^{.1336+o(1)}$。其余变量 $m\asymp M,\ l\asymp P,\ t\asymp S$，$(lt,A)=1$，权 $\lambda_{m,l},\beta_t$ 有固定除数幂及对数幂包络。$t$ 可与 $l$ 有公因子，允许任意整数，不要求平方自由。$A$ 逐个取充分大的偶数，$L=\log(2A),\ MN\asymp_{\log} A$。写
$$
 \begin{gathered}
 F=N/P,\qquad H=L^{C_1} P S^2/M,\quad
   (\nu,\sigma,q)=\log_A(N,S,P S),\\
 f=\nu+\sigma-q,\qquad h=\nu+\sigma+q-1,\\
 E=\nu+6\sigma+q-2+(.5-3\sigma)_++(2\nu+\sigma-1)_+ .
 \end{gathered}
$$
假设
$$
 \boxed{\quad
  .529\le q\le.5625,\quad 0<f<.1336,\quad \nu+\sigma<2/3,\quad
     7\sigma/25\le h,\quad \nu+q<1,\quad E<0 .\quad}                 \tag{1}
$$
严格处均有固定余量，代表点允许一致 $o(1)$ 变化。在 [475 式 (1)](475-keeping-the-second-right-factor-in-the-level.md) 及 417 第 2–4 节的书面输入下，任意固定 $J>0$ 有
$$
 \boxed{\displaystyle
            \sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t D_{lt}(mU)
                  \ll_J A L^{-J}.}                                  \tag{2}
$$
$\alpha_U$ 为标签数，$D_k(n)=\mathbf1_{k\mid A-n}-\mathbf1_{(k,n)=1}/\varphi(k)$。可按 417 先分部求和。

## 2. 固定第二份右因子

在 $l,m$ 上用 417 的单位解放大。对数截断和完整周期照该文第 2 节。具体地，$\delta=(t_1,t_2)$，完整周期的两个真项要求 $l\delta\mid U_1-U_2$。模 $l\delta$ 的单位类方差用 $P L^{C_2}/N=A^{-f+o(1)}$、短积各槽的最小素因子和一个真素数槽的 Siegel–Walfisz，得到任意对数精度。此处 $\delta\le L^{C_2}$。两份混合在补全 $l$ 后的相对费用 $\lesssim S\sqrt{N S}/M$，由 $\nu+\sigma<2/3$ 足够。双中心、大 $\delta$ 及相同短积按 417 第 3 节处理，利用 $1/F$ 和 $1/L^{C_2}$。外权平方及这一步的除数矩只花固定对数幂，最后选充分大的 $C_2$ 和完整周期精度。

余下固定 $\delta\le L^{C_2}$，写
$$
         t_1=\delta s,\quad t_2=\delta r,\qquad
              U_1=u,\quad U_2=d,\qquad u-d=l\delta g>0 .
$$
另一半交换两份。$g\ll F/\delta$，$u,d$ 互素，因为共同素因子与 $l\delta$ 互素，只能整除 $g$，且 $f<.1336$。连同两份自身单位条件和 $(s,r)=1$ 得 $(ur,ds)=1$。反向由差式与 $(u,d)=1$ 恢复两份与 $l\delta$ 互素。

按 417 第 4 节，真乘积减真周期在 $m$ 上作 Poisson 后的相位为
$$
   \mathrm e\left(\frac{A h_1}{u l\delta s r}\right)
                         \mathrm e_{ur}(A g h_1\overline{d s}) .
$$
取 $H/\delta$ 尺度截断。固定外位置 $u,d,g,r$ 后，$l$ 已由差式恢复。对 $s/(S/\delta)$ 和 $h_1/(H/\delta)$ 作共同光滑分离，前一实相位的尺度由 $A/(N M)$ 控制在对数幂内。$\beta_{\delta s}$ 可并入内权，不把外位置条件带到该权中。$h_1=0$ 只在求和时删除。

对 $u,d,g,r$ 用 Cauchy。外位置数 $\lesssim N^2 S$，因为 $g$ 是**非零** $u-d$ 的除数。放大所得的非负平方仍保持 $d\equiv u\bmod g$ 和 $(d,ur)=1$，此时才允许 $d=u$。固定 $\delta$ 的总费用至多
$$
           \lesssim \frac{M}{P S^2}\sqrt{N^2 S\mathcal W},
$$
其中 $\mathcal W$ 取 475 第 1 节，$S,F,H$ 分别换成 $S/\delta,F/\delta,H/\delta$。只差对数幂，已并入任意小幂中。要相对 $M N^2/P$ 省固定幂，恰需 $\mathcal W$ 相对 $N^2 S^3$ 省固定幂。

有 $N^2 S^2\asymp_{\log} AFH$，$f<h$ 且 $h-\sigma=\nu+q-1<0$。由 475 式 (1)，三项指数依次为
$$
               \nu+q-1,\qquad
      f+2h-\nu-\sigma=2(\nu+\sigma)+q-2<-.1,\qquad E/2 .
$$
在末项用 $f+h-\sigma=2\nu+\sigma-1$。故 (1) 给 (2)。

## 3. 能改进哪一段

例如
$$
    .435\le\nu\le.436,\quad .13\le\sigma\le.15,\quad
                              .5615\le q\le.5625 .
$$
有 $.0025\le f\le .0245,\ \nu+\sigma\le.586,\ \nu+q\le.9985,\ E\le-.0295$，且 $h>7\sigma/25$。该整个闭盒均有 $2\nu+\sigma\ge1$，因此 [389 式 (1)](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的右标记对角条件不能直接处理。

放入 [445 第 3 节](445-the-union-of-right-divisor-intervals.md) 时取 $m_0=.00015$，要求 $\nu+q\le1-m_0$。将 (1) 解为
$$
 \begin{gathered}
  \max(q-\nu+m_0,25(1-\nu-q+m_0)/18)\le\sigma
     \le\min(q-\nu+.1336-m_0,2/3-\nu-m_0),\\
 (6-3i+j)\sigma\le 2-\nu-q-i/2+j(1-2\nu)-m_0,\qquad i,j=0,1 .
 \end{gathered}
$$
最后一行取四个组合。分别可令 $t=D,De,V,Ve$，$DV=b$。在 [474](474-the-boundary-of-the-residue-window-at-the-second-box.md) 的 21 个未通过诊断点上加入这些区间，没有改变剩余区间。

特别核对 [446](446-six-remaining-right-factorizations-in-two-boxes.md) 两中心的 $XY$ 取法。右侧选 $D$ 作内列，$Ve$ 作公共模数。两组 $(\nu,\sigma,q)$ 和相对费用为

|参数|原对角 $f+h-\sigma$|本篇对角 $h-\sigma$|本篇谱项 $E/2$|
|---|---:|---:|---:|
|$(.41,.20,.5625)$|.020|$-.0275$|.09625|
|$(.423,.207,.5625)$|.053|$-.0145$|.14025|

第一行即使 $\sqrt A/S^3$ 已可忽略，475 式 (4) 仍须合计约 $S$ 种 $v$（在 $b=1$ 处，$b$ 用 475 的局部记号）。两行均未通过。因而本文保留 474 式 (2) 的原余式。

## 4. 复验

[ShortRightCriterion.lean](ShortRightCriterion.lean) 核对方差尺度、四个分支、连续盒及两处谱项。[check_476.py](check_476.py) 用有理数检查 7,684 组区间等价、上述闭盒端点、21 个位置及两个中心。运行 `python -B -X utf8 collab/codex/check_476.py`。解析估计与 (2) 未形式化。
