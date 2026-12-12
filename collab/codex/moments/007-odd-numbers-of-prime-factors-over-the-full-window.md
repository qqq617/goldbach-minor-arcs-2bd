# 全窗只剩三枚或五枚素因子的相关

将 [271 的平方根截断](../271-the-square-root-cutoff-for-the-long-variable.md) 用于 [002 式 (3)](002-reducing-the-left-cofactor-to-one-prime.md) 的**完整** \(a,b,e\) 范围。长变量估计用 [004](004-the-long-integer-factor.md) 和 [006](006-eliminating-two-long-factors.md)。以下量词均为每个充分大的偶数 \(A\)，不对 \(A\) 取平均。

## 1. 精确式

沿用 [003](003-an-integer-expansion-through-six-factors.md) 的 \(L,U,X,R,I_A,\mathcal B,W,R_t,\mathcal P_A\)。特别是
\[
 R=\lfloor A^{127/1000}\rfloor,\quad
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad
 W(n)=\sum_{\substack{b\in\mathcal B,\ e\le U\\(e,A)=1,\ be\mid A-n}}
                                     \mu(e)\log b.
\]
令 \(\mathscr A_k\) 为以下正整数标签的集合
\[
 \begin{gathered}
  R<a\le X,\qquad R<p_1<\cdots<p_k,\qquad
     a,p_1,\ldots,p_k\ \text{均为素数},\\
  v=p_1\cdots p_k>U,\quad p_k^2<v,\qquad
     n=av\in I_A,\qquad(n,A)=1 .
 \end{gathered}
\]
不限制 \(a\) 与 \(p_i\) 相等。对 \(k=5\) 记
\[
                  l(v)=\#\{1\le i<j\le5:(p_i p_j)^2>v\}.
\]
则对任意固定 \(J>0\)，
\[
 \boxed{\displaystyle
 \mathcal P_A =
 2\sum_{\mathscr A_3}(\log v)W(n)
 +2\sum_{\mathscr A_5}(l(v)-3)(\log v)W(n)+O_J(AL^{-J}).}           \tag{1}
\]
因此，采用已有的 002 式 (3) 时，所需的新估计为
\[
 \sum_{\mathscr A_3}(\log v) W(n)
      +\sum_{\mathscr A_5}(l(v)-3)(\log v)W(n)=o(A).                 \tag{2}
\]
(2) 保留了真实的 \(\mu(e)\) 及相对符号。这里的三枚、五枚只数 \(v\) 的素因子。\(a\) 和 \(b\) 另计。此规约不假设 GRH，其谱输入见 005、006 及不使用次凸性的 [010](010-a-second-level-switch-without-subconvexity.md)。若不采用高阶矩部分，至少 \(a\le A^{.231}\) 的 (1) 只用 004 也成立。对 \(a\) 的任意独立子区间亦可使用 (1)。

## 2. 任意短除数权的变体

取 \(|g(d)|\le L^C\tau(d)^C\)。先证
\[
 \sum_{\substack{R<a\le X,\ a\ \text{素数},\ v>U\\
                 n=av\in I_A,\ (n,A)=1}}
 (\log v)R_R(v) W(n)
             \sum_{\substack{d\mid v\\d^2\le v}}g(d)
                        \ll_{J,C}AL^{-J}.                            \tag{3}
\]
写 \(v=d x\)，等价地 \(d\le x\)，且 \(R_R(v)=R_R(d)R_R(x)\)。先删 \(\min(n,A-n)< A/L^{C_0}\)，再对 \(a,d,x\) 作物理分格。除原端点外，穿过 \(d=x\) 的格中有 \(|d-x|\ll d L^{-C_1}\) 且 \(ad^2\ll A\)。即使计全部整数，上界
\[
 \sum_{a\le X}\sum_{d\ll \sqrt{A/a}}(1+d L^{-C_1})
            \ll A^{5/8}+A L^{1-C_1}
\]
也足以配合移位除数矩支付误差。其他端点按 003。中心带内 \(x\ge\sqrt v\gg A^{3/8}L^{-C_0/2}>R\)。保持 \(R_R(d)\) 和 \(g(d)\)，只把 \(R_R(x)\) 换成 \(R_z(x)\)。这是 003 第 3 节的标记论证，短素数来自 \(x\)，其余列的系数仍有固定阶除数包络。该论证不需要未标记的 \(d>R\)，因为 \(d\) 仅在 \(m\) 内，允许 \(d=1\)。也可以把单点 1 分开后分别视为 003 的 \(j=1,2\)。

按 003 式 (3) 以 \(x=\sigma y\) 展开，则 \(g(d)R_R(d)\mu(\sigma)\) 合并到 004 的 \(d_{\rm out}=d\sigma\) 列，系数 \(\ll L^{O(1)}\tau(d_{\rm out})^{O(1)}\)。消去 \((n,A)=1\) 的误差仍由 \(p\mid A,\ p>z\) 的计数支付，保留 \(a\nmid A,\ (be,A)=1\)。实际先去掉该限制再展开 \(\sigma\)。由 \(x\ge\sqrt v\)，长变量指数 \(\eta\ge(1-\nu)/2-o(1)\)。这正是 004 处理 \(j=2\) 所用的唯一长度下界。若 004 的 (1) 不够，则 \(.231\le\nu\le.25,\ .375\le\eta\le.422\)，应用 006 式 (3)–(9)。外权已由第一次 Cauchy 去掉，后面的共用光滑权完全不依赖 \(g\)。故 (3) 成立，包括所有取整端点。

## 3. 截断的精确系数

在 (3) 中取 \(g=\mu\)。若 \(v\) 非平方自由，取 \(p>R\) 使 \(p^2\mid v\)，母整数 \(n\le A\) 至多 \(O(A/R)\) 个，故用移位除数矩可删。余下的 \(v>1\) 由至多六枚不同素数组成，理由同 003 第 2 节。记 \(M(v)=\sum_{d\mid v,\ d^2\le v}\mu(d)\)。

* 若 \(\omega(v)\) 偶，互补除数的 Möbius 权相同，\(v\) 非平方，故 \(2M(v)=\sum_{d\mid v}\mu(d)=0\)。
* 若 \(v\) 合成且最大素因子 \(p>\sqrt v\)，短除数正好是 \(v/p>1\) 的全部除数，故 \(M(v)=0\)。
* 若 \(v\) 为素数，\(M(v)=1\)。原左窗已有 \(v>\lfloor A^{63/64}\rfloor/X>R\)，所以这正好给 \(\mathcal P_A\)。
* 对 \(\mathscr A_3\)，短除数为 \(1,p_1,p_2,p_3\)，所以 \(M(v)=-2\)。
* 对 \(\mathscr A_5\)，短除数有 1 个单位、5 个单因子、\(10-l(v)\) 个双因子及 \(l(v)\) 个三因子，没有四或五因子。故 \(M(v)=1-5+10-l(v)-l(v)=6-2l(v)\)。两对超过平方根的因子不能没有交集。若这些对没有公共顶点，取两条有公共端点的边，第三条不经过该端点时只能闭成三角形，没有第四条可同时与三边相交。否则所有边属于同一颗星，最多四条。因此 \(0\le l(v)\le4\)，\(l(v)=3\) 的行逐项为零。

将后两项移到另一边即得 (1)。五素因子系数 \(2(l(v)-3)\) 可为 \(-6,-4,-2,0,2\)。例如若 \(p_4p_5<\sqrt v\)，系数是 \(-6\)，这里没有把五素数项的符号当作统一正号。

## 4. 可以直接移交的界线

(2) 仍取原 \(b\) 的整个素数区间、\(e\le U\) 的全部整数以及 \(a\) 的整个 \((R,X]\)。与 [280](../280-removing-the-fifth-order-on-the-prime-window.md) 的窄窗结论相交时，须同时核对其较强的 \(p_1>A^{.134}\)、\(a,b,e\) 的条件，不能直接宣称 (2) 的整个五素数项已证。下一步可在 (2) 中直接使用 277–280 的分组判据，或改从 006 式 (2) 的整数表示出发。
