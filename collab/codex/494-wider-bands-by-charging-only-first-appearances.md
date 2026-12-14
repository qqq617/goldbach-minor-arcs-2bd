# 只在首次出现时计直线概率，扩大右侧素数区间

## 1. 推广的尺度

取任意固定 $0<\alpha<\theta<1/2$，设 $\zeta=(\theta+1/2)/2$。将 [489 第 1 节](489-minor-arcs-with-width-depending-on-both-labels.md) 的段改成
$$
      \alpha<l_1<u_1<\cdots<l_K<u_K<\theta,\quad
      L^{l_i}\le t_i\le L^{u_i},\quad
      \mathcal P_i=\{p:e^{t_i}\le p<e^{2t_i},\ p\nmid A\}.
$$
将 [488](488-primitive-roots-in-the-lattice-of-the-shift.md)、[491](491-the-output-coefficients-at-sparse-shift-characters.md)、[492](492-centered-right-divisors-after-one-sided-marking.md) 的 $Z$ 换成 $\exp(L^\zeta)$。记录素数上限改成 $\exp(L^\zeta)$，$k$ 仍要求 $P^-(k)>Z$。则在相同的路径算子输入下，489 式 (1)、492 式 (1)、[493 式 (1)](493-the-full-prime-row-with-prescribed-right-divisors.md) 仍成立。$K$ 的充分下限现在也可依赖 $\alpha,\theta$。在 493 的应用中 $r,v,b$ 都是固定正幂以上的素数，这些改变不动它们的支撑。

这个范围与 [Hughes 第 11 节评注 41](https://arxiv.org/html/2612.15815v1#S11) 和 [Lichtman 的分段方法](https://arxiv.org/html/2611.28392v1) 有关。两文处理的固定平移结论不用于本题。本篇给出 488–493 在模 $A$ 的格和变弧宽下所需的改动。主要是将 489 第 4 节的两种误差分开处理。

## 2. 长度与原始根误差

记
$$
      \delta=(1-2\theta)/10,\qquad
      j=\theta+2\delta,\qquad b_0=\theta+3\delta.
$$
取 $J_0=\lfloor L^\delta\rfloor,\ m_0=J_0+1,\ n_0=2\lceil L^j/2\rceil$。仍用 $B_m=\lceil L^2\rceil$ 截暂存表，独立直线模型以前只把从未出现于列表的素数的阻尼作 Bonferroni 截断，较高一阶取 $M_b=\lfloor L^{b_0}\rfloor$。代入
$$
  \begin{gathered}
       \log Y\ll_K L^\theta,\quad \log H\ll_K L^{\theta+\delta},
       \quad H^{1/n_0}=O_K(1),\quad j<b_0,\\
       j+\theta+\delta=b_0+\theta=2\theta+3\delta<1.                 \tag{1}
  \end{gathered}
$$
根计数 [488 式 (4)](488-primitive-roots-in-the-lattice-of-the-shift.md) 的证明只用 $U\le A^{.29},\ V\ge A^{.70}$ 和 $(S,A)=1$。其逐剩余对误差与 $S$ 的长度无关，后面合计所有剩余对只需 $S=A^{o(1)}$。所以在这里允许任意 $\log H,\log S=o(L)$。全部位置、列表及置换的枚举对数
$$
       \ll_K n_0(\log(2H)+m_0 L^\theta+m_0\log(2m_0))
               \ll_K L^{2\theta+3\delta}.
$$
列出的素数再并上一个截断单项式所用的素数，乘积对数
$\ll_K(n_0m_0+M_b)L^\theta\ll_K L^{2\theta+3\delta}$。这些素数的枚举总数也至多 $\exp(O_K(L^{2\theta+3\delta}))$，因为逐个有 $O(\exp(2L^\theta))$ 种选择，计入位置和系数的多项式费用仍为 $A^{o(1)}$。式 (1) 允许 489 第 4 节的实网格、边界计数和逐项 $A^{-.10}$ 的误差。故两侧截断多项式都可以从真实根换成独立直线。这一论证尚没有控制夹差。

## 3. 独立模型中的夹差

固定实根、路径、各次的全部活动列表和置换。令 $\mathscr S$ 表示至少一次在活动列表中出现过的素数集合。$\mathscr S$ 上保留原因子的精确期望，其绝对值至多
$$
                          \prod_{p\in\mathscr S}\frac1{p+1}.          \tag{2}
$$
确实每个这样的素数至少指定了一次直线，发生冲突时为零，剩余阻尼不超过 1。其他素数的两侧截断夹差与它们独立，条件期望至多
$$
       \frac{(C_K(n_0+1))^{M_b}}{M_b!}
               \le\exp(-c_{\delta} L^{b_0}\log L).                  \tag{3}
$$
若把 (3) 直接乘第 2 节的全部枚举数，$2\theta+3\delta>b_0$，不能得出所需结论。

现在把 (2) 随路径求和，其他系数取绝对值。首次列表按 $V_i^{-1}/(p+1)$ 合计，各槽质量至多 1。每走一步，每段有一个需要填写的末槽，若素数已出现，可选数至多 $m_0+n_0$，此时付 $V_i^{-1}$。若此前未出现，付 $1/(V_i(p+1))$，合计至多 1。因此给定历史时，每段费用
$$
                           \le 1+(m_0+n_0)/V_i .                    \tag{4}
$$
共享标签延续没有新槽测度。前后两次对称化都按概率计。在固定列表及填槽后用 [489 式 (5)](489-minor-arcs-with-width-depending-on-both-labels.md)，精确项有 $O(1)$ 个位置，比较项的 $O(Y)$ 个位置乘上 $O(T^3/Y)$。该计数不依赖 (2) 以外的线条件，反向边也一样。去掉终点返回限制只会增大这个正上界。

于是固定实根下所有路径的夹差总和至多
$$
    \exp(-c_{\delta} L^{b_0}\log L)
          \left(C_K(1+m_0+n_0)^K(1+T^3)\right)^{n_0}
        \ll_{D_1} L^{-D_1 n_0}                                     \tag{5}
$$
对任意固定 $D_1$ 成立。实根积分质量有界。这个估计是在截断多项式已换到独立模型后使用。真实直线没有被当作独立抽样。单边的换根更容易，沿用同一上界即可。

## 4. 其余参数

* **路径。** 489 第 3、5、6、7 节中所有来自最小素数的 $\exp(-cL^{.1})$ 换成 $\exp(-cL^\alpha)$。两条位置测试中的 $Y^{.2},Y^{-.7}$，以及格盒中的 $Y^{.1},Y^{.9}$ 均不变。第二条位置测试的枚举对数仍为 $o(t_{i_*})$，因为只用省略选择的 $K\log m_0$ 和低段的 $\sum_{i<i_*}2t_i$。暂存截断尾改为 $2^{-B_m+Kn_0}\exp(o(L))$，由第 2 节的枚举、$O_K(n_0)$ 的基准对数和 $O_K((n_0+m_0)\log(n_0+2))$ 的已访问素数的端点对数给出。出生去重的切换秩改为 $\lceil C'n_0\log L/L^\alpha\rceil=o(n_0)$。
* **边。** 489 式 (8) 后的实频费用用 $\log(2Y)\ll_K L^\theta$，仍可取 $B>G+4$。有存取的精确项取平方根后为 $O_K(L^{1-\delta K/2})$ 加任意负对数幂。取 $\delta K>2G+6$，可用 489 式 (3)–(4)。真实端点处 $5Y<Z$，其余计数和去补槽的方法不变。
* **主弧与回代。** 490 式 (5) 的矩阶 $\ll L^{1-\alpha}$，数出的特征至多 $\exp(O(L^{1-\alpha}\log L+L^\theta))=A^{o(1)}$。491 第 3 节的 $P_0=\exp(L^\alpha)$，故 491 式 (1) 的误差为 $O(A\exp(-L^\alpha/2))$。492 的记录展开所用模数和 493 第 2 节的 $s$ 都 $\le\exp(O(L^\zeta\log L))=A^{o(1)}$。平方因子删项也有 $\exp(-cL^\alpha)$ 的节省。重复其余推导即得第 1 节的推广。

## 5. 把缺少素因子的区间合起来

固定 $0<\epsilon<1/4$，取 $\alpha=\epsilon/8,\ \theta=1/2-\epsilon/8$。给定精度 $J$，按多预留 2 个对数幂选定 $K$。取固定整数 $m>4K/\epsilon$，在 $(\alpha,\theta)$ 内放 $m$ 条有固定正间隔、长度相等的指数区间，每条宽
$$
                   w=(1/2-\epsilon/2)/m.
$$
可将余下长度均分成 $m+1$ 条间隙。每一条都按 493 第 5 节的连续倍增段取并，记为 $\mathscr U_i$。定义 $\mathcal Z_K(y)$ 为 $m$ 个区间中**少于** $K$ 个含 $y$ 的素因子的指示。于是
$$
        \boxed{\displaystyle P(A)=P(A;\mathcal Z_K)+O_J(A L^{-J}).} \tag{6}
$$
确实对其补集按最早的 $K$ 条命中区间拆分。它们之间没有命中的要求由 493 的 $E_0$ 处理，组合数只依赖 $m,K$。任意选出的 $K$ 条都有所需的固定分离，各段的组合总数 $O_{m,K}((1+\log L)^K)$。一旦固定 $J,\epsilon$，所有段和 $K,m$ 都在趋于无穷以前确定。

更具体地 $\mathcal Z_K$ 是有限个只要求**避开**一批素数的指示函数的整系数组合。按确切命中集 $I$，$|I|<K$，先要求 $[1,m]\setminus I$ 为空，再对 $I$ 内所需命中作容斥。每个出现的空区间集 $J'$ 包含 $[1,m]\setminus I$。写 $\mathscr P=\bigcup_{i\in J'}\mathscr U_i$，有
$$
    \sum_{p\in\mathscr P}\frac1p=\gamma\log L+O_{m}(1),\qquad
      1/2-\epsilon<\gamma=|J'|w<1/2,\qquad p\le\exp(L^\theta).         \tag{7}
$$
每个区间取倍增段只在最后丢失不足一次倍增，Mertens 公式在两个总端点相减即可。删掉 $p\mid A$ 的费用可忽略。式 (7) 控制的是被避开的素数的倒数和。它没有给出 $P(A;\mathcal Z_K)$ 的所需抵消。$\theta=1/2$ 时本篇无法同时满足式 (1) 的全部严格不等式。

## 6. 复验

`python -B -X utf8 collab/codex/check_494.py`。[程序](check_494.py) 核 14,997 组路径和模数条件、356 组新旧标签合计、45 个容斥夹差及 800 组缺段总宽。[LongerLabelIntervals.lean](LongerLabelIntervals.lean) 的 7 条局部定理在锁定的 Lean 4.36.0 与 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。它们含 (4) 的有限求和及指数选择。没有形式化独立模型、根误差或 (6)。
