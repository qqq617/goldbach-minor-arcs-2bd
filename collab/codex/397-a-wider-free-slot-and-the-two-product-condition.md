# 四素数中更宽的自由列及双乘积条件

## 1. 从余项中消去的格

取 [391 式 (3)](391-two-product-intervals-in-the-four-prime-remainder.md) 的四素数余项 $\mathcal H_4^{(391)}$。沿用该文的 $x\le y\le z\le w,\ x+y+z+w=1,\ \pi,\eta,\ q=\pi+\eta$ 和全部原整数端点。逐个充分大的偶数 $A$，$L=\log(2A)$。记 $h=q-w$。对 $\beta$ 写
$$
 \mathcal F(\beta):\quad
 \begin{cases}
 .10\le h,\qquad h+.0002\le\beta\le.30,\qquad q+w<1,\\
       3\beta+h+2(.25-\beta)_++(\beta+2w-1)_+\le.9998 .
 \end{cases}
$$
下列两种格的并集为本篇估计的范围
$$
 \boxed{\begin{array}{ll}
  {\rm I}. & z\le.27475,\quad
     \exists\,\beta\in\{x,y,z,x+\eta,y+\eta,z+\eta\}:\ \mathcal F(\beta),\\
  {\rm II}. & w\ge.3746,\qquad
                      2w-\max(x+y,z)+q\le.9995 .
 \end{array}}                                                        \tag{1}
$$
第一行包含 **$w\ge.3442,\ z\le.27475$ 的全部剩余格**。在 [396](396-five-left-primes-through-27475.md) 与 [385](385-a-free-left-slot-and-two-squarefree-factors.md) 的书面输入下，逐格有
$$
          \sum_{\rm 格}(\log v)(\log b)\mu(e) D_{be}(n)
                          \ll_J A L^{-J}\quad(J>0).                  \tag{2}
$$
这里 $v=p_1p_2p_3,\ n=av$，原素数 $b$ 与 $e$ 满足 $(be,A)=1$；
$D_d(n)=\mathbf1_{d\mid A-n}-\mathbf1_{(n,d)=1}/\varphi(d)$。用 $\mathcal H_4^{(397)}$ 表示去掉 (1) 所在整格后的原和，有
$$
        I(A)=2\mathcal H_4^{(397)}(A)+O(A L^{-1/2}) .                 \tag{3}
$$

## 2. 展开前先核对上界

第 I 行的 $w$ 大于 $.25$，因为 $\mathcal F$ 蕴含 $4h\le.9992$，于是 $w\ge.529-.2498=.2792$。故指数为 $w$ 的素数 $W$ 不是指定的 $a$。在 [382 式 (1)](382-a-pair-or-its-neighbouring-triple.md) 外有 $y+w\le.60$，以及 $w\le.365$ 或 $y+w\le q+.0005$。后一情形
$$
         1\le2(y+w)+z-w\le 2(.5625+.0005)+.27475-w .
$$
故总有
$$
        w\le.40075,\quad w+.00005\le3(.1336),\quad
          q+w\le.96325,\quad q-w\ge.12825 .                           \tag{4}
$$
这说明第 I 行的 $q+w<1$ 有固定余量。

用 [386 式 (4)](386-expanding-the-largest-of-four-primes.md) 以 $R_1=\lfloor A^{.1336}\rfloor$ 展开 $W$。由于 $W$ 的本格指数按 $\log A$ 至多 $.40075+o(1)$，没有三因子修正。两因子修正的每一枚均严格大于 $R_1$，仍先保持原 $W$ 区间及乘积条件，按 386 第 2 节用新格分开，先处理重复和穿格。当一枚的归一化指数小于 $.13938$，仍用 [344](344-the-short-prime-through-13938.md) 及该文低段。否则拆出两枚中较大的指数至多 $.40075-.13938+o(1)<.26138$，原来的另三枚至多 $.27475+o(1)$，恰好可以用 396。这里保留右侧真素数和 $\mu(e)$。原格和新格的 $o(1)$ 变化如 386 第 2 节末段，以各最终严格估计的有限覆盖支付。

对粗糙整数一项，按 386 第 3 节先用中心化短素数估计把 $R_1$ 降至 $\exp(L/\log^2(2L))$，在实际区间内处理 $(W,A)>1$ 的误差、有限容斥尾及光滑化。余项写为 $W=\delta Y_0,\ \delta\le A^{o(1)}$，其中 $\delta$ 并入 385 的外列 $d$。按选定的 $\beta$ 取 $u$ 为 $x,y,z$ 中对应的左素数，右内列 $i$ 为 $1$ 或 $e$，相应外模数 $be$ 或 $b$。$e$ 在内列时由 $\mu(e)$ 限为平方自由，且 $e$ 小于所有左素数。$Y_0$ 自由，$\mathcal F$ 及 (4) 给出 385 式 (1) 所有固定余量。其零频误差及非零频的幂节省可合计全部 $\delta$。恢复拆开的 $\log v$ 后得到第 I 行的 (2)。

## 3. 自动覆盖的一段及另一个乘积

若 $w\ge.3442$ 且 $z\le.265$，使用 386 的三种选择即可。余下 $.265\le z\le.27475$，按下面两行选
$$
 \begin{array}{c|c}
                  y+w\ge q+.0005 & \beta=y\\
                  y+w\le q+.0005 & \beta=x+\eta .
 \end{array}                                                         \tag{5}
$$
首行 $y\le.60-w$，次行 $x\le(1-z-w)/2$ 且
$x+w=1-y-z\ge1-q-.0005+w-z\ge.50645$。故两行均有 $h+.0002\le\beta$。由 (4) 及上述上界得到
$$
   3\beta+q-w\le.9998,\qquad
       4\beta+q+w\le1.9998,\qquad 2\beta+q+w\le1.4998 .
$$
另一条 $\beta+q-w\le.4998$ 由第一条和下界推出。这给出 $\mathcal F(\beta)$，未忽略 $\beta+2w>1$ 时的附加代价。例如 $z=.27475,w=.365,q=.538125$ 时，若只检查 $3z+q-w\le.9997$ 就选 $z$，会有 $4z+q+w=2.002125$。本篇在这一段按 (5) 改选。

对第 II 行，$y+w\le q+.0005$，故 $x\le.1884$。有 $z\le.34862$ 如 391，$x+y\le.3546$，后一条也可由 $w\ge.3746$、$z\ge.265$ 及 391 的区间删除得到；若 $z<.265$ 则已在 386 中。用 [395 式 (1)](395-two-left-products-for-one-right-prime.md)，左侧较小的乘积取 $B=\max(x+y,z)$，较大者 $C=w$，单槽选 $x$。这就完成第 II 行的 (2)。按固定对数幂个格合计得到 (3)。

当 $\pi=.5,\eta=.0625$ 时，$(x,y,z,w)=(.165,.215,.27,.35)$ 在 (5) 第一行，$(.183,.218,.266,.333)$ 可取 $\beta=x+\eta$ 落在第 I 行，$(.165,.175,.275,.385)$ 落在第 II 行。这些都是归一化极限位置。

## 4. 余下尺度

从 (1) 的补集可读出以下必要条件
$$
 \begin{gathered}
           w<.3442\quad\text{或}\quad z>.27475,\\
    w\ge.3746\quad\Longrightarrow\quad
    w>.3748,\qquad 1.9995-q-3w<z<2w+q-.9995 .
 \end{gathered}                                                       \tag{6}
$$
第二行利用 $\max(x+y,z)\ge(1-w)/2$ 及 $x+y=1-z-w$。另保留 391 以及前面各篇的删格。$\mathcal H_4^{(397)}$ 仍包括 $(.23,.23,.23,.31)$、$(.15,.16,.29,.40)$ 在 $\pi=.5,\eta=.0625$ 的极限尺度，(3) 尚不是 $I(A)=o(A)$ 的证明。

## 5. 复验

根目录运行 `python -B -X utf8 collab/codex/check_397.py`。[复算](check_397.py) 在有理尺度中分别检查 1,331 次选 $y$、1,044 次选 $x+\eta$、10,422 组 $w<.3442$ 的自由列选择。第 II 行用两槽或单槽作 $B$ 分别有 418、101 组，另有 17,987 个 (1) 外的对照。这里只检查参数选择和边界。

锁定 Lean 4.36.0 及 Mathlib 下 [FreeSlot.lean](FreeSlot.lean) 和 [WideFree.lean](WideFree.lean) 共 17 条局部定理通过，其中 6 条为新增。无警告，公理限于 `propext`、`Classical.choice` 和 `Quot.sound`。连续实数参数的 (4)–(6) 在此范围内，(2)–(3) 的解析推导未形式化。
