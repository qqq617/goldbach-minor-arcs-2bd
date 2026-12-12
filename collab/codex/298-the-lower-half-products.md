# 六个左素数时同时检验子乘积和补积

## 1. 目标

本篇用 [moments/007](moments/007-odd-numbers-of-prime-factors-over-the-full-window.md) 的全窗。沿用 [008](moments/008-a-longer-short-prime-range.md) 的 $R_1=\lfloor A^{167/1250}\rfloor$。左边的 $a$ 以及 $v=p_1\cdots p_k$ 的各枚素数都大于 $R_1$，$k=3,5$。写 $n=av,\ L=\log(2A)$。保留 $a\le\lfloor A^{1/4}\rfloor,\ v>\lfloor A^{1/16}\rfloor,\ \lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor,\ (n,A)=1,\ p_1<\cdots<p_k<\sqrt v$。令
$$
\begin{gathered}
 \mathcal B=\{b\text{ 素数}:\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\ b\nmid A\},\qquad
 1\le e\le U=\lfloor A^{1/16}\rfloor,\quad (e,A)=1,\\
 (\pi,\eta,\omega)=\log_A(b,e,be),\qquad
 W^\circ(n;b,e)=(\log b)\mu(e)
       \left(\mathbf1_{be\mid A-n}-\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right).
\end{gathered}
$$
$l(v)$ 是 $i<j$ 且 $(p_ip_j)^2>v$ 的对数。对每个充分大的偶数 $A$，在下述书面输入下有
$$
 \boxed{\displaystyle
 \sum_{\substack{\mathscr A_5,\ b\in\mathcal B,\ e\ {\rm 如上}\\
                        be\le A^{21/40}}}
     (l(v)-3)(\log v)W^\circ(av;b,e) \ll A L^{-1/2}.}                  \tag{1}
$$
这里 $\mathscr A_5$ 只表示上述左标签。条件 $be\le A^{21/40}$ 允许 $b$ 取到 $\lfloor\sqrt A\rfloor$。在全窗用 [012 式 (1)](moments/012-splitting-the-centered-mobius-weight.md) 一次性换到 $W^\circ$ 后，(1) 就允许在五素因子项只保留 $be>A^{21/40}$。没有对截短后的 $\mu(e)$ 中心另行声称小量。本文只用 009、011、012、013 的判据，未用 296 的新谱界。

## 2. 一个适用于四槽和六槽的下半段

从所有左素数（包括 $a$）中选至少两枚，记乘积为 $u$，最小者为 $s$，$\nu=\log_A u,\ \sigma=\log_A s$。若
$$
               u\le\sqrt A,\qquad u\ge b A^{.00001},                \tag{2}
$$
可在 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 取 $j=1,\ \rho=\eta$，
$$
 \tau=\begin{cases}\sigma+\eta&\sigma\le.192,\\ \sigma&\sigma>.192.\end{cases}
$$
事实上 $.1336\le\sigma\le.25$，条件 (2) 允许按原始整数选择，分离格上只加一致 $o(1)$。相应三项为
$$
 \begin{split}
 &\tfrac32(\nu+\eta)-1\le-.15,\\
 &3\nu-\pi+2\eta-1-\tau\le-.0005,\\
 &\nu+\eta+\tfrac32\tau-1+\tfrac7{128}
                    +\tfrac12(1/4-\tau)_+\le-.0005 .                \tag{3}
 \end{split}
$$
第二行两分支分别用 $\sigma\ge.1336$ 和 $\sigma\ge.192$。第三行关于 $\tau$ 递增，最多取 $.2545$。故仅需 009 的四阶矩版本。取首个满足 (2) 的子集即可，集合数固定。其余限制不变。这给出了一个可以先从两项一起删除的集合。

**穿界问题。** $u=\sqrt A$ 附近按左侧除数的调和和；$u=b A^{.00001}$ 的相对宽 $\delta=L^{-C}$ 带上固定 $u$，$b$ 的倒数和至多 $O(\delta+A^{-111/256})$。$u\le\sqrt A$ 时 $ub\le A$，而真行的 $(n,A)=1$ 保证 $(u,b)=1$。故由 CRT，$u\mid n,\ b\mid A-n$ 至多给 $O(A/(ub))$ 个母整数。若同时穿 $u=\sqrt A$ 的边，先按前一种情况支付。原权重合并后有固定阶约数包络，中心可直接用相同的倒数和与调和矩。其他移动限制只涉及固定多个子集。若要求 $be\le A^{21/40}$，它是右列的单个比较，当两变量分别在内外列时，按 012 第 2 节作有限 Fourier 分离，系数绝对和 $O(L)$，模式权仅依赖 $b$ 或 $e$。无需以整数格宽度截断这个条件。

## 3. 六槽的最小上半段

先去 $n<A/L^{C_0}$ 及重复素数，按移位约数矩、中心调和矩及大素数平方计数。以下设 $.99999\le\log_A n\le1$。令 $U_+$ 为最大的三枚左素数之积。取足够大的固定 $B$，若 $U_+<\sqrt A L^B$，全部六素数的比值都在固定对数幂内。由 [009 式 (10)](moments/009-including-the-mobius-divisor-in-the-inner-sum.md)，这一部分真行总绝对质量 $O(A L^{-1/2})$，允许 $e$ 任取子集。中心也足够小。固定前五枚、对最后一枚用 Chebyshev 计数，六素数标签总数 $\ll (A/L)(\log L/L)^5$。右中心的绝对和含 $\log b$ 至多 $O(L^2)$，再乘 $O(L)$ 支付 $\log v$，仍符合 (1)。

否则取
$$
 u=\min\{d:d\mid n,\ d\ge\sqrt A L^B\},\quad m=n/u,\qquad
             \nu=\log_A u,\quad \lambda=\log_A m .
$$
若 $\nu\ge\omega+.0005$，用 [013 第 2–3 节](moments/013-the-smallest-left-product-above-the-midpoint.md) 的整模估计。说明一个细节，该文先要求 $U_+>A^{.514}$；若 $U_+\le A^{.514}$，则 $\nu\le.514$，$u$ 至少含三枚，且 $2\nu-1<.1336$。所以该文式 (3) 和第 3 节的所有尺度仍满足，直接从第 3 节使用即可。物理格的边界只需按左列最小子积选择及原次序处理。某个非空格若同时有 $\nu\ge\omega+.0005$ 和另一分支的标签，整格采用前一估计，所有尺度相差 $o(1)$。此处并不借此去掉额外的跨列子集。

于是只需考虑
$$
   \tfrac12\le \nu\le\omega+.0005\le.5255,\qquad
                       \lambda\le\tfrac12.
$$
因 $4(.1336)=.5344$，$u,m$ 各含三枚素数。若 $\lambda\ge\pi+.00001$，由第 2 节以 $m$ 为短积即可。余下部分有
$$
                  \pi\ge1-\nu-.00002,\qquad \eta\le.05052 .         \tag{4}
$$
此时在 $u$ 中取**最大**的一枚作 $s$。有
$$
     \tfrac16\le\nu/3\le\sigma\le\nu-2(.1336)\le.2583 .
$$
在 012 式 (3) 中仍取 $j=1,\ \rho=\eta$，现在令
$$
       \tau=\begin{cases}
         \sigma+\eta&\sigma\le.206,\\
         \sigma&\sigma>.206 .
       \end{cases}
$$
由 (4) 及 $\tau\le.2583$，三项上界分别为
$$
\begin{split}
 &\tfrac32(\nu+\eta)-1\le-.13,\\
 &3\nu-\pi+2\eta-1-\tau\le-.002,\\
 &\nu+\eta+\tfrac32\tau-1+\tfrac7{192}
                  +\tfrac23(1/4-\tau)_+
      \le .5255+.05052+1.5(.2583)-1+7/192=-43/600000 .
\end{split}                                                         \tag{5}
$$
最后一项用 [011](moments/011-smooth-indices-at-arbitrary-levels.md) 的光滑短列六阶矩版本。$u/b\ge L^B$，应先固定格数、权损失和目标精度再选择 $B$。与 013 一样，这个阈值穿格的计数按母整数求和，不额外损 $L^B$。首个合格乘积的选择、排序、$l(v)$ 及完整中心误差遵照 012–013。两次判据均先取全体右标签需要的精度，再合计各个格。合并得到 (1)。

**余项。** 同 013 式 (2) 联用时，先做 011 的排序筛选和 013 的最小乘积选择，在 013 按 $j\mid e$ 分支前做 (1) 的整模区间，再对其余标签应用 013 的除数选择。新的 $be$ 比较在 $l=bj,\ e=jr$ 后仍是 $lr\le A^{21/40}$ 的补集，可用 012 的两个变量 Fourier 分离。这给出两个筛选条件同时成立的余项。该操作保留五素因子项的系数 $l(v)-3$ 以及 $W^\circ$。例如 013 末尾给出的五枚 $.15$、一枚 $.25$、$\pi=.50$、$\eta=.06$ 仍不在 (1) 的范围内。

## 4. 局部复验

在仓库根目录运行 `python -B -X utf8 collab/codex/check_298.py`。四阶和六阶各检查 16 个有理端点，三项最大值分别为
$$
 (-5/32,-19/32000,-17/16000),\qquad
 (-13597/100000,-147/50000,-43/600000).
$$
[LowerHalfProducts.lean](LowerHalfProducts.lean) 的 7 个声明在锁定的 Lean 4.36.0、Mathlib 及 `verify.py` 公理检查下通过，无警告。它们验证 (3)–(5) 所需的线性不等式，未形式化谱估计、分格及移位除数矩，也未改动冻结命题。
