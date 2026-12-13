# 在四素数项中展开最大的素数

## 1. 从原余项中去掉的区域

在 [382 式 (4)](382-a-pair-or-its-neighbouring-triple.md) 的 $\mathcal H_4^{(382)}$ 中，四枚左素数和右侧 $b,e$ 都保持 [322 第 1 节](322-the-four-prime-intervals.md) 的整数端点。仍取右侧真素数 $b$ 和 $\mu(e)$，$(n,A)=(be,A)=1$，单位中心为 $D_{be}(n)$。取充分大的偶数 $A$，$L=\log(2A)$。按已选的独立物理格，记左指数为 $x\le y\le z\le w$，以 $\log n$ 归一化，右侧为 $\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。本篇要估计整段
$$
        \boxed{\qquad w\ge .3442,\qquad z\le .265 .\qquad}         \tag{1}
$$
在 [384](384-the-middle-of-five-primes.md) 和 [385](385-a-free-left-slot-and-two-squarefree-factors.md) 所列书面输入下，每个这样的整格有
$$
       \sum_{\rm 格}(\log v)(\log b)\mu(e)D_{be}(n)
                  \ll_J A L^{-J}\qquad(J>0),                        \tag{2}
$$
其中 $v$ 仍为指定的三个左素数之积。沿用 382 已有的约束
$$
 \begin{gathered}
  .13938\le x,\quad x+y+z+w=1,\quad x+w,\ y+z\le q+.00021,\\
  .529\le q\le .5625,\quad \pi\le.5,\quad \eta\le.0625,\quad
             y+w\le.60,\quad w\le.365\ \text{或}\ y+w\le q+.0005 .
 \end{gathered}                                                       \tag{3}
$$
$\min(n,A-n)\ge A/L^{C_0}$ 已在取原格前安排。由 $x\le y$，当 $w>.365$ 时有 $1\le 2q+.001-w+.265$，故在 (1) 中始终有 $w\le.391$。

## 2. 五素数修正

最大的一枚 $W$ 不会是指定的 $a$。取 $R_1=\lfloor A^{.1336}\rfloor$，
$z_0=\exp(L/\log^2(2L))$，$R_t(j)=\mathbf1_{P^-(j)>t}$。在 $W$ 的原区间内，
$$
      \mathbf1_{W\ {\rm prime}}
        =R_{R_1}(W)-
              \sum_{\substack{W=P P'\\ R_1<P\le P'\\P,P'\ {\rm prime}}}1.
                                                                        \tag{4}
$$
因 $3(.1336)>.391$，无三因子。两因子修正项先按 [379](379-keeping-the-split-pair-in-the-five-prime-correction.md) 保持 $P P'$ 的原区间、取整及槽位，在新的物理格处理排序、区间交界和重数。遇到乘积窄带先数 $P P'\mid n$，以调和和及移位除数矩支付，精度在原格数之后选取。$P=P'$ 或拆出的一枚与其余素数重复时按平方因子计。对数权拆成单个素数的对数。

若一枚指数在 $.13938$ 以下，由 [344 式 (2)](344-the-short-prime-through-13938.md) 及该文低段输入取得 (2) 的精度。其余格的五枚下界为 $.13938$，拆出的较大一枚上界为 $.391-.13938=.25162$，另三枚至多 $.265$。于是 384 式 (1)–(2) 全部适用。这一步在真素数上完成。若新的物理格的某条指数边界与原代表相差一致 $o(1)$，可沿原余量使用该结论。具体地，384 的两段参数只在具有固定余量的 381、383 判据中使用。由有界闭集的紧性，在这些格的一个固定邻域仍能选取同样三种组合之一。若不然，取趋近闭集的失效点列，在其极限点选取的严格不等式会在子列上继续成立。

## 3. 自由列的选择

对 (4) 的第一项，先用 [304 第 5 节](304-four-slots-through-21-over-40.md) 的中心化步骤降低粗糙条件。具体地，将 $R_{R_1}$ 换为 $R_{z_0}$ 的差在 $(z_0,R_1]$ 中等分选一枚素数标记，长列保留其余标签。按 [003 第 3 节](moments/003-an-integer-expansion-through-six-factors.md) 及 304 所引的短列界，右块可以只保留该格，始终保留 $D_{be}$，不在截短的 $e$ 区间上使用整段主项的消去。删 $(W,A)>1$ 的限制只涉及 $p\mid A,\ p>z_0$，由 $\sum_{p\mid A,\ p>z_0}A/p\ll A L/z_0$ 和移位矩取得任意对数精度。其他三枚仍不整除 $A$。

再用 003 式 (3) 的有限容斥及 [004 第 2 节](moments/004-the-long-integer-factor.md) 的光滑化，写 $W=\delta Y_0$，$\delta\le A^{o(1)}$。先按原整数区间支付逼近和容斥尾项。对保留的项，$Y_0$ 是 385 式 (2) 的自由整数，$\delta$ 并入 $d$，$\log v$ 的各项按列分离。385 的零频误差及非零频幂节省都可合计这些 $\delta$。右侧 $e$ 由 $\mu(e)$ 限为平方自由，故放在内列时 385 的假设仍成立。$u$ 取一枚左素数，$i$ 取 $1$ 或 $e$，外侧 $c=be/i$。令 $h=q-w$，顺序如下。

| 选择条件 | $u$ 的指数 | $i$ | $\beta$ |
|---|---|---|---|
| $w\le.365,\quad 3z+h\le.9997$ | $z$ | $1$ | $z$ |
| $w\le.365,\quad 3z+h\ge.9997,\quad y+w\ge q+.0005$ | $y$ | $1$ | $y$ |
| 其余 | $x$ | $e$ | $x+\eta$ |

每行均满足
$$
 \begin{gathered}
 .10\le h,\qquad h+.0002\le\beta\le.30,\qquad q+w<1,\\
   \frac{3\beta+h-1}{2}+(.25-\beta)_+
                           +\frac{(\beta+2w-1)_+}{2}\le-.0001 .
 \end{gathered}                                                       \tag{5}
$$
可分成 $3\beta+q-w\le .9998,\ 4\beta+q+w\le1.9998,\ 2\beta+q+w\le1.4998$。另一式 $\beta+q-w\le.4998$ 由第一式和 $h+.0002\le\beta$ 推出。第三行由 (3) 知 $y+w\le q+.0005$，以及 $w\ge.365$ 或 $3z+h\ge.9997$。所有实数范围的核对见 [FreeSlot.lean](FreeSlot.lean) 的 `free_slot_covered`，故可用 385 取得 (2)。

## 4. 余式

令 $\mathcal H_4^{(386)}$ 为从 $\mathcal H_4^{(382)}$ 删去 (1) 所在整格后的和，使用原来的四枚素数。合计整格后得到
$$
               I(A)=2\mathcal H_4^{(386)}(A)+O(A L^{-1/2}).           \tag{6}
$$
例如 $x=.185,\ y=.205,\ z=.265,\ w=.345,\ \pi=.5,\ \eta=.0625$ 在 (1) 中，第三行给 $\beta=.2475$。仍有 $w<.3442$ 或 $z>.265$ 的格需要处理，例如 $x=y=z=.23,\ w=.31$。

## 5. 检查

根目录运行 `python -B -X utf8 collab/codex/check_386.py`。[复算](check_386.py) 在 90,000 组标签上比较单位条件，精确核对 23,834 组合相位，包含 6,327 组两侧同时有公因子、4,410 组 $(c,V)>1$，另有 4,182 组非平凡的逆元约分。三行选择分别检查 9,755、180、242 组有理尺度。较短与较长对偶块的指数另核对 30,531 组。锁定的 Lean 4.36.0 和 Mathlib 下 11 条局部定理全部通过，无警告，公理在 `propext`、`Classical.choice` 和 `Quot.sound` 内。复验包括换元等式和 (5) 的连续参数选择，没有形式化谱估计和 (6)。
