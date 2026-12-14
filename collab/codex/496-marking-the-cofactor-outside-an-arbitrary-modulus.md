# 把标记移到任意模数以外

## 1. 对每个模数分别取绝对值

取 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的 $A,L,h_0,r,v$ 及其整数窗，$A$ 逐个为充分大偶数。写
$$
 x=rv,\qquad y=A-x,\qquad
 \lfloor A^{127/1000}\rfloor<r\le\lfloor A^{1/4}\rfloor,\quad
 v>\lfloor A^{1/16}\rfloor,\quad h_0<rv<A-h_0,\quad (rv,A)=1 ,
$$
$r,v$ 均为素数。下文 $\sum_{r,v}$ 只计这些位置。令 $\delta\in(0,1/3),\ C,J>0$ 固定。取正整数
$$
           q=jk\le A^{2/3-\delta},\qquad (q,A)=1,\qquad P^-(k)>Z.
$$
这里的 $q$ 是模数本身，$P^-(1)=+\infty$。用 [494 第 5 节](494-wider-bands-by-charging-only-first-appearances.md) 的 $m$ 个区间、$\mathscr U_i,K$，由指定 $0<\epsilon<1/4$ 和所需精度选定。$Z=\exp(L^\zeta)$ 如该文第 1 节，大于全部区间素数。记
$$
 E_{i,j}(y)=\{p\in\mathscr U_i:p\mid y,\ p\nmid j\},\qquad
 \mathcal G_j(y)=\mathbf1_{\#\{i:E_{i,j}(y)\ne\varnothing\}\ge K}.
$$
取任意非负实数 $w_{j,k}\le L^C\tau(jk)^C$，在 [488](488-primitive-roots-in-the-lattice-of-the-shift.md)–[494](494-wider-bands-by-charging-only-first-appearances.md) 的书面输入下有
$$
 \boxed{\displaystyle
    \sum_{j,k} w_{j,k}
     \left|\sum_{r,v}(\log v)\mathcal G_j(y)
         \left(\mathbf1_{jk\mid y}-\frac{\mathbf1_{j\mid y}}k\right)
                  \right|\ll_{C,J,\delta,\epsilon} A L^{-J}.}        \tag{1}
$$
同一 $q$ 可用多个分解。$j$ 可以含标记段内的素因子，且**权不要求随 $j$ 的因子分离**。这与 [493 式 (6)](493-the-full-prime-row-with-prescribed-right-divisors.md) 中将 $e$ 写成 $d_I(a)j$ 的做法有区别。若模数权是按 $q$ 任选的符号，含 $d_I(a)$ 的系数不能直接交给 [492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md)。现在只选 $p\nmid j$，在 $jk\mid y$ 的真项中所选素数全都整除 $y/q$。

式 (1) 还允许在右边括号外乘任意有界系数，读取 $j,k$、各个倍增素数段中 $p\mid y,\ p\nmid j$ 的个数以及段外 $\le Z$ 素数的整除记录。所有记录都用同一 $y$，两项系数相同。下面先证明 (1)，再说明哪类区间变化可以一并容许。

## 2. 加权与长度

取每个 $j,k$ 的相位消除绝对值。沿用 [493 第 4 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的切格和删项次序。说明这次所需的包络。逐个 $y>0$，
$$
 \sum_{jk\mid y}w_{j,k}\ll L^C\tau(y)^{C+2},\qquad
 \sum_{j\mid y}\sum_{k\le A}w_{j,k}/k
                   \ll L^{O_C(1)}\tau(y)^{C+1}.
$$
第二式由 $\tau(jk)\le\tau(j)\tau(k)$ 和调和除数矩。故 $x$ 或 $y$ 小于 $A/L^{C_0}$ 的两端、穿过原端点的乘法格及有某个段内素数 $p$ 使 $p^2\mid y$ 的位置可按任给精度删除。前两者用总长及移位除数矩，最后一种的个数 $\ll A\exp(-L^\alpha)$，$\alpha=\epsilon/8$。固定精度时先定 $C_0$ 和格的相对宽度，再增加每格精度。每格的 $F(x)$ 取 $\log v$ 权的两素数卷积，符合 [488 第 1 节](488-primitive-roots-in-the-lattice-of-the-shift.md)，短列 $A^{.12}\le M\le A^{.27}$。选 $K$ 后只增加固定倍数和 $O_{m,K}((1+\log L)^K)$ 个选段组合，后者最终小于 $L$。

在 492 的应用中把 $jk$ 上端由 $A^{.60}$ 换成 $A^{2/3-\delta}$。该文布尔截断和二次矩包络都只用到 $jk\le A$，所有记录乘积仍为 $A^{o(1)}$。其式 (5) 的 $D=A/Y,\ W=D/g,\ l=[r_S/(r_S,g),j/(j,g)]$ 满足
$$
           \frac W{l k}\ \ge\ \frac{A}{Yg r_S j k}
                              \ \ge\ A^{1/3+\delta/2}.
$$
对非主特征用 [Heath-Brown 第 1 页式 (1)](https://arxiv.org/pdf/1203.5219v2#page=1) 的 Burgess 界，取阶数 3，允许一般模数 $Q\le A L^{O(1)}$。长度 $V$ 的和相对 $V$ 的费用
$L^{O(1)}V^{-1/3}Q^{1/9+\delta/24}\ll A^{-\delta/10}$。主特征的取整误差同样足够。所选特征数与截断记录数均 $A^{o(1)}$，还可支付这一步的各次合计。这里 $k$ 与记录素数相离，保证该文式 (4) 的公倍数恒等式仍成立，特别没有要求 $(j,k)=1$。

## 3. 只有两次需要检查与 $j$ 的交叠

在 $\mathcal G_j(y)=1$ 的位置选最早的 $K$ 个非空区间，再从每个选中的区间取最早非空的倍增段。所有非空判断只看不整除 $j$ 的素数。按区间和倍增段的编号固定这 $K$ 段，重记为 $\mathcal P_1,\ldots,\mathcal P_K$，从第 $i$ 段中选一枚 $p_i\mid y,\ p_i\nmid j$，置
$$
       a=p_1\cdots p_K,\qquad y=a h,\qquad
      n_i(h,j)=\#\{p\in\mathcal P_i:p\mid h,\ p\nmid j\}.
$$
在未删的行上 $(a,h)=1$，每个选中段原来的个数恰为 $1+n_i(h,j)$。其余段的个数由 $h,j$ 直接给出。因此每个选择给权
$$
       R_{j,k}(h)=\frac{\Psi_{j,k}(h)}
                           {\prod_{i=1}^K(1+n_i(h,j))}.             \tag{2}
$$
$\Psi$ 包括所选组合是否正确的全部判断以及附加的有界系数，选中段的个数统一加 1。它只依赖 $j,k$ 和 $E(h)$，这里 $E(h)$ 是 $\le Z$ 素数的整除集合。分母正是同一行的选择数。

* 由选择时 $(a,jk)=1$ 得
$$
          jk\mid y\iff jk\mid h,\qquad j\mid y\iff j\mid h .
$$
  不用对 $j$ 的因子作任何指定。
* 在右边两个新条件下都已有 $j\mid h$。若所选 $p_i\mid j$，则 $p_i\mid h$，故 $p_i^2\mid y$。在当前行上这不可能。于是可去掉 $p_i\nmid j$，让 $a$ 的候选集合对每个 $j,k$ 完全一致。**先换整除条件再去掉限制**，否则会错误地把 $p_i\mid j,\ p_i\nmid h$ 的情况算入。

最后补回平方位置。对全部新行直接以 (2) 定义权，$|\Psi|\le1$。在第 2 节的包络外只多 $\tau(y)$ 个 $a$ 的选择，故费用仍可忽略。把 $a$ 取倍区间，$Y\le a\le 2Y$。此时要估计的每项正是
$$
  \sum_{h\ge1}\bigg(\sum_a F(A-ah)\bigg)
             \sum_{j,k} z_{j,k}w_{j,k} R_{j,k}(h)
        \left(\mathbf1_{jk\mid h}-\frac{\mathbf1_{j\mid h}}k\right),
                       \qquad |z_{j,k}|\le1 .
$$
段的 $V_i$ 因子只计固定倍数。由第 2 节的 492、494 即得 (1)。特别地，两个 $j$ 的选段结果可以不同，仍只需每个组合调用一次估计。

## 4. 允许随模数改变的区间

(1) 的绝对值内还可各自取 $r,v,x$ 的任意一个子区间，甚至对每个 $j,k$ 先取这三个区间上的最大值。这里的窗总在原窗内。先为每个位置固定取到最大值的端点。说明如何让它们只进入系数。在 $1\le u\le A$ 的整数上，每个整数截点 $1\le b\le A$ 的比较 $u\le b$ 可按 $\log(b+1/2)-\log u$ 作 Fourier 分离。

具体取周期 $8L$ 的半圆指示 $\mathbf1_{[0,4L]}$，与积分为 1、支于 $[-1/(10A),1/(10A)]$ 的固定光滑帽伸缩卷积。上述对数差在 $[-2L,2L]$ 内且离 0 至少 $1/(3A)$，故数值精确。第 $n$ 个系数为
$$
         O\big((1+|n|)^{-1}(1+|n|/(AL))^{-2}\big),
$$
总绝对和 $O(L)$。空端点直接取常数。上端与下端之差给区间。每个实频在 $u=r,v,rv$ 时均化为 $r^{i t_1}v^{i t_2}$，截点的相位则合入 $z_{j,k}$。[488 第 1 节](488-primitive-roots-in-the-lattice-of-the-shift.md) 允许两列上的任意这样的权，估计与频率无关，故预留固定对数幂即可。原 $rv<A$ 仍由第 2 节的共同格保证。

同一论证也适用于 [488](488-primitive-roots-in-the-lattice-of-the-shift.md) 的一般两列 $F$，条件是物理格已经给出，$x<A$，$P^-(x)>Z$，$(x,A)=1$。因为 (1) 只用到平方删项和 [492](492-centered-right-divisors-after-one-sided-marking.md)，这里不需假设长列为素数。下一篇在没有 $\mathcal G_j$ 的部分要使用长列素性。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_496.py`。[有限复算](check_496.py) 比较 8,000 行、95,942 个标记选择。其中 34,580 个选择与 $j$ 共享素数，16,957 个在原中心差非零时共享，验证了第 3 节改变条件的顺序。另验 7,248 个平方位置、20,000 个 Burgess 余量和 92,594 个整数端点。[MarkingOutsideTheModulus.lean](MarkingOutsideTheModulus.lean) 的 9 条局部定理通过锁定的 Lean 4.36.0 和 Mathlib，公理限于 `propext`、`Quot.sound`、`Classical.choice`。式 (1) 与图上的谱估计未形式化。
