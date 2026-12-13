# 用五素数修正中较大的一枚补齐除数区间

## 1. 估计范围

沿用 [397 式 (3)](397-a-wider-free-slot-and-the-two-product-condition.md) 的四素数余项 $\mathcal H_4^{(397)}$，取四枚真素数 $P_x,P_y,P_z,W$，指数以 $\log n$ 归一为 $x\le y\le z\le w$，$x+y+z+w=1$。右侧 $b$ 是原窗素数，$e\le\lfloor A^{1/16}\rfloor$ 带权 $\mu(e)$。保持 [322 第 1 节](322-the-four-prime-intervals.md) 的原端点、互素、指定素数和 $\log v$，$v=p_1p_2p_3,\ n=av$，$\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。先取
$$
 \begin{gathered}
  .3746\le w\le.418,\quad .13938\le x,\quad y+w\le q+.0005,
       \qquad .529\le q\le.5625,\\
      B=\min(x+y,z),\qquad C=\max(x+y,z)\le.3546 .
 \end{gathered}                                                       \tag{1}
$$
$B,C$ 是实际的单槽或两槽指数和。定义三个端点
$$
       D_0=\min(y,\pi/3)-.0005,\qquad
       D_1=\min(q-w,\pi-C)+.00015,\qquad V_0=w-.13938 .
$$
本篇消去 (1) 中同时满足以下两组不等式的整格
$$
 \boxed{\begin{gathered}
     2w-C+\pi\le.9995,\qquad
         2(C+\eta)-B+\pi\le.9995,\qquad 2(B+\eta)+\pi/2\le.99965 ,\\
     y+w/2+D_0\ge\pi+.00015,\qquad
             2x+3(D_1+\eta)\le.99945,\\
      2V_0+2\pi-3D_0-\eta\le.9998,\qquad
                 \pi+2.5V_0-D_0\le.9998,\qquad
      \pi+1.75V_0-1.25D_0-.25\eta\le.7498 .
 \end{gathered}}                                                       \tag{2}
$$
首行条件中 $2w-C$ 配的是 $\pi$。这来自在较小的两组上把 $e$ 留在第二次平方外，而在较大的组上将它移到公共模数中。后两行使用 $W$ 的较大因子。在引用的书面输入下，对充分大的逐个偶数 $A$、$L=\log(2A)$ 及任意固定 $J>0$，有
$$
      \sum_{\rm 格}(\log v)(\log b)\mu(e)D_{be}(n)
          \ll_J A L^{-J} .                                          \tag{3}
$$

例如在 $\mathcal H_4^{(397)}$ 内，下列闭区间的交全部满足 (1)–(2)
$$
 \boxed{\qquad
      .148\le x\le.152,\quad .158\le y\le.162,\quad
                    .395\le w\le.402 .\qquad}                        \tag{4}
$$
这里 $z=1-x-y-w\in[.284,.299]$，$B=z,\ C=x+y$。用 $y+w\le q+.0005,\ \eta\le.0625$ 得 $y\le\pi/3$，将 $D_0=y-.0005,\ D_1\le q-w+.00015$ 代入即可。这个范围包含 $(.15,.16,.29,.40)$ 在 $\pi=.5,\eta=.0625$ 的位置。

## 2. 左侧展开先于右侧分组

将 $W$ 在原区间换为无不超过 $R_1=\lfloor A^{.1336}\rfloor$ 的素因子的整数，须减去按非降次序的两素数、三素数乘积。由 $w<4(.1336)$ 没有其他项。原来指定的 $a$ 不是 $W$。先按 [386 第 2 节](386-expanding-the-largest-of-four-primes.md) 分离拆分后的乘积条件、各列对数权及原顺序，处理重复和穿格。三素数修正中必有指数 $\le w/3<.13938$ 的一枚，两素数修正中也先去掉有这样一枚的情形。此时 $b$ 仍是真素数，适用 [344](344-the-short-prime-through-13938.md) 和该文的低段。原粗糙项按 386 第 3 节降低阈值并截断容斥，取 [385 式 (1)](385-a-free-left-slot-and-two-squarefree-factors.md) 中的 $\beta=x+\eta$。确实
$$
  .10\le q-w,\quad x+w-\pi\ge.01398,\quad x+\eta\le.2509,\quad
                      q+w\le.9805 .
$$
又 $3\beta+q-w\le.9998,\ 4\beta+q+w\le1.9998,\ 2\beta+q+w\le1.4998$，故这部分有 (3)。这里可用 $y\le.1884$。

余下只有五素数修正。为避免与 $\log v$ 混淆，将 $W$ 拆为 $U_1U_2$，指数记作 $u,s$。有
$$
        .13938\le u\le s,\qquad u+s=w,\qquad w/2\le s\le V_0 .
$$
在这个修正项上应用 [398 式 (1)–(2)](398-three-criteria-for-a-split-of-the-right-prime.md)。由 $x\le y\le.1884$ 其完整权判据可用。设 $b=D V$，$d=\log_A D\in[D_0,\pi/2]$。把原右权、粗糙条件、负的截断除数和及选择 $D$ 的条件一并按 398 分列。下文的分配只依赖尺度，不把新条件带入非负平方和。

## 3. 覆盖 $D_1\le d\le\pi/2$

用 398 式 (3)，以下按第一条适用的行选择。
$$
 \begin{array}{c|c|ccc|cc}
     \text{条件}&\text{左短积指数}&l&r_0&s_0&\beta&\sigma\\ \hline
     B+d\ge\pi+.00015&B&V&e&D&B+\eta&d\\
     C+d\ge\pi+.00015&C&V&e&D&C+\eta&d\\
     \text{其余}&w&V e&1&D&w&d
 \end{array}                                                         \tag{5}
$$
末行仍取整个 $U_1U_2$ 两素数短积。由 $d\ge D_1$ 可得该行 $w+d\ge q+.00015$。各行 $\beta+q\le.9805$。按 (2) 首行的逆序，有
$$
  2\beta+d\le
  \begin{cases}
          2(B+\eta)+\pi/2,&\text{第一行},\\
          2(C+\eta)-B+\pi+.00015,&\text{第二行},\\
          2w-C+\pi+.00015,&\text{第三行}.
  \end{cases}
$$
均至多 $.99965$，而 $d\le.25$。因此 (5) 每一行都有 (3) 的精度。$D_1<D_0$ 时单用本节已够。

## 4. 覆盖 $D_0\le d\le D_1$

若 $s\ge d+\eta+.00015$，用 398 式 (4) 的左单素数 $U_2$，右列取 $l=D e,\ r=V$。因 $s\in[.1873,.27862]$，且 $f=s-d-\eta$，条件中三项依次为
$$
    2s+2\pi-3d-\eta,\qquad
         \pi+2.5s-d,\qquad
               \pi+1.75s-1.25d-.25\eta .
$$
它们在 $s=V_0,\ d=D_0$ 取上界，正好是 (2) 末行。

若 $s\le d+\eta+.00015$，取 398 式 (3) 的 $l=V,\ r_0=1,\ s_0=D e$，$\sigma=d+\eta\le q-w+.00015+\eta\le.25055$。先说明实际有 $\sigma\le.25$。由 $2x+3(D_1+\eta)\le.99945$ 和 $x\ge.13938$ 得 $\sigma\le.24023$。取
$$
        \beta=\begin{cases}
         x+s,&x+s+d\ge\pi+.00015,\\
         y+s,&x+s+d<\pi+.00015 .
        \end{cases}                                                  \tag{6}
$$
第二行也满足 $\beta+d\ge\pi+.00015$，由 (2) 第二行和 $s\ge w/2$。第一行有 $2\beta+\sigma\le2x+3(D_1+\eta)+.0003\le.99975$。第二行则用
$$
       2\beta+\sigma\le2\pi+2(y-x)-D_0+\eta+.0003\le.9998 .
$$
最后一步将 $D_0$ 的两个分支分别代入，用 $x\ge.13938,\ y\le.1884$。两行均有 $\beta+q\le.995$。因此 (6) 也有 (3) 的精度。

所有分支的最终解析条件都留有固定余量。若重新分格使某个切换点改变 $o(1)$，在该点原选的最终估计仍能使用。合计全部物理格及拆分标签，令 $\mathcal H_4^{(399)}$ 为 $\mathcal H_4^{(397)}$ 删除 (1)–(2) 对应整格后的原和，则
$$
       I(A)=2\mathcal H_4^{(399)}(A)+O(A L^{-1/2}) .                 \tag{7}
$$
例如 $\pi=.5,\eta=.0625$，$(.15,.15,.29,.41)$ 在 (2) 第一式已有 $2w-C+\pi=1.02$，仍须另估。这一规约未证明 $I(A)=o(A)$。

## 5. 复验

在仓库根运行 `python -B -X utf8 collab/codex/check_399.py`。[脚本](check_399.py) 用整数尺度复核 (4) 内的 5,359 组和其外满足条件的 3,225 组，另有 13,908 组不满足 (2)。在 (5) 的三行分别检查 29,935、27,335、26,858 次。在第 4 节检查 91,837 次单素数、92,189 次 $x+s$ 及 2,576 次 $y+s$。合计有 342 次从 307 的旧谱界切换到 389。

锁定 Lean 4.36.0 与 Mathlib 复编五个模块，41 条局部定理通过，无警告，公理限于 `propext`、`Quot.sound`、`Classical.choice`。其中 [SplitCriteria.lean](SplitCriteria.lean) 和 [SplitLargest.lean](SplitLargest.lean) 分别新增 4、6 条。`split_divisor_cover` 对全部实尺度 $u,s,d$ 给出了 (5) 和第 4 节判据的析取，`split_largest_box` 检查 (4)。解析估计及 (7) 未形式化。
