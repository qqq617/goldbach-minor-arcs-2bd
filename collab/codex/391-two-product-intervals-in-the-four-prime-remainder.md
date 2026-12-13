# 四素数余项中可以整段去掉的两个乘积区间

## 1. 余式

沿用 [386 式 (6)](386-expanding-the-largest-of-four-primes.md) 的 $\mathcal H_4^{(386)}$。保留 [322 第 1 节](322-the-four-prime-intervals.md) 的各原整数端点、单位条件、四枚左素数、右素数 $b$ 和 $\mu(e)$。对每个充分大的偶数 $A$，令 $L=\log(2A)$。固定独立物理格，取一组实际标签，以 $\log n$ 归一的左指数为 $x\le y\le z\le w$，$x+y+z+w=1$，右指数 $\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。要估计的格为
$$
           \boxed{\qquad \{x+y,w\}\cap[.3546,.3746]\ne\varnothing .\qquad} \tag{1}
$$
在 [390](390-returning-to-the-right-prime-on-a-product-interval.md) 的书面输入下，逐格、对每个固定 $J>0$ 有
$$
   \sum_{\rm 格}(\log v)(\log b)\mu(e)
     \left(\mathbf1_{be\mid A-n}
                     -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
        \ll_J AL^{-J} .                                                \tag{2}
$$
依旧 $v=p_1p_2p_3,\ n=av$。令 $\mathcal H_4^{(391)}$ 只保留 (1) 外的格，则
$$
           I(A)=2\mathcal H_4^{(391)}(A)+O(AL^{-1/2}).                  \tag{3}
$$

## 2. 验证

所需的边界全部可从 [382](382-a-pair-or-its-neighbouring-triple.md) 和 386 读取
$$
 \begin{gathered}
  x\ge .13938,\quad .512\le\max(x+w,y+z)\le q+.00021,\quad y+w\le.60,\\
  w\le.3442\ \text{或}\ z\ge.265,\qquad
    .529\le q\le.5625,\quad \pi\le.5,\quad \eta\le.0625 .
 \end{gathered}
$$
若 $x+y$ 在 (1) 中，390 的第二种条件以 $a_{\rm exp}=x\le.1873$ 成立。若 $w$ 在 (1) 中，则 $z\ge.265$，$2x\le1-z-w\le.3804$。又 $x+w\ge.49398$，不可能 $y+z\ge.512$，故 $x+w\ge.512>\pi+.0006$，390 的第一种条件由 $a_{\rm exp}=x$ 满足。此处 $a_{\rm exp}$ 指 390 可选的单素数指数，无须与 322 整数 $a$ 的槽位相同。

其余左积无须另列。的确 $x+z=1-y-w\ge.40$，$y+z\ge.43729$；若 $x+w\ge.512$ 则 $z\le.488-y\le.34862$，若 $y+z\ge.512$ 则 $z\le w\le.488-x\le.34862$。所以单槽和两槽的选择中只有 (1) 可能在 390 式 (1) 中。以上取格代表仅用于选择估计，不在格内增加截点。原有的区间、排序和拆成三项的 $\log v$ 按 386 处理，390 式 (2) 即给本篇 (2)。总格数至多为固定对数幂，由此得 (3)。

当 $\pi=.5,\ \eta=.0625$，$(x,y,z,w)=(.168,.192,.295,.345)$ 和 $(.164,.212,.268,.356)$ 分别只满足 (1) 的第一种和第二种选择。若 $w>.3746$，则 $z\ge.265$，从而 $x+y\le.3604$，剩余格必有 $x+y<.3546$。仍有如 $(.23,.23,.23,.31)$ 的极限位置需要另作分析。

## 3. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_391.py`。[脚本](check_391.py) 在 301,719 组平方自由整数与阈值上检查筛权。有 83,774 组合数直接抵消，其中 6,319 组在等号。其余合数四种取法各有 124,059、44,797、197、4 组，最后一类为前缀首次越界后取较小的余段。完整筛权三行各核验 53,980、18,044、503 组有理尺度，合数两种分配与两种谱选择的四种组合各有 20,524、67、26,736、703 组，其中 753 组在同一分配下 307 的谱上界不满足严格条件。

锁定的 Lean 4.36.0 和 Mathlib 编译 [QuotientTransfer.lean](QuotientTransfer.lean) 与 [RightProduct.lean](RightProduct.lean) 共 20 条局部定理，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound`。后者检查 390 的连续参数选择及本篇整格边界，未形式化筛权的渐近估计、谱变换或 (3)。
