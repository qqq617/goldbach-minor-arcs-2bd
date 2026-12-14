# 原素数行的整段前缀与右侧素因子

## 1. 不经过四枚和六枚素数的规约

考虑 [288 第 2 节](288-full-window-roadmap.md) 的 $P(A)$。为给新标记留出记号，原左端的 $a$ 改记 $r$。固定充分大偶数 $A$，
$$
 \begin{gathered}
    L=\log(2A),\quad h_0=\lfloor A^{63/64}\rfloor,\quad
    U=\lfloor A^{1/16}\rfloor,\quad M_U(c)=\sum_{e\mid c,\ e\le U}\mu(e),\\
    \lfloor A^{127/1000}\rfloor<r\le\lfloor A^{1/4}\rfloor,\qquad
    v>U,\quad h_0<x=rv<A-h_0,\quad (rv,A)=1,\\
    \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad b\nmid A,\qquad
    r,v,b\ \text{为素数},\qquad y=A-x .
 \end{gathered}
$$
$b$ 的集合记为 $\mathcal B$，$r,v$ 的配对按上列全部条件。对 $|W(y)|\le1$ 定义
$$
        P(A;W)=\sum_{r,v}(\log v)\,W(y)
                \sum_{\substack{b\in\mathcal B\\b\mid y}}(\log b)M_U(y/b).
$$
则 $P(A;1)=P(A)$，没有缩短 $b$ 窗口，也没有删去部分 $e$。

取 [489 第 1 节](489-minor-arcs-with-width-depending-on-both-labels.md) 的 $K$ 个素数段，记 $\omega_i(y)=\#\{p\in\mathcal P_i:p\mid y\}$。另取与这些段不交、均 $\le\exp(L^{.47})$ 的素数集 $\mathscr R_0$，用 $E_0(y)$ 记其中整除 $y$ 的素数集合。若
$$
      W(y)=\Psi(E_0(y),\omega_1(y),\ldots,\omega_K(y))
                       \prod_{i=1}^K\mathbf1_{\omega_i(y)>0},
         \qquad |\Psi|\le1 ,
$$
则在 [492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md) 的书面输入下，对每个固定 $J>0$ 和充分大的固定 $K$ 有
$$
                          \boxed{P(A;W)\ll_J A L^{-J}.}             \tag{1}
$$
起点和常数也可依赖段间隔及 $K$，不依赖具体的 $\Psi$。另一个固定的素数 $b$ 子区间亦可用。下面先把短中心分离，这一步不要求 $\omega_i>0$。

## 2. 记录条件下的完整短中心

在本节允许 $W$ 是全部上述素数记录的任意有界函数。需证对任意 $J_1>0$
$$
        \sum_{r,v}(\log v) W(y) M_U(y)\ll_{J_1} A L^{-J_1}.          \tag{2}
$$
因为 $(x,A)=1$，所以 $(y,A)=1$。可删除记录中整除 $A$ 的素数，并在 $M_U$ 中只留 $(e,A)=1$。按 [492 第 2 节](492-centered-right-divisors-after-one-sided-marking.md) 的布尔格截短，换 $W(y)$ 为 $\sum_{s\mid y}c_s$，$s$ 平方自由，$(s,A)=1$，$s\le\exp(C_2 L^{.47}\log L)=A^{o(1)}$，$|c_s|\le 2^{\omega(s)}$，这里 $\omega$ 为通常的不同素因子数。费用可要求 $O(A L^{-J_1-2})$。确实每个 $x$ 的行数 $\le\tau(x)$，其余包络为 $L\tau(y)^{O(1)}$，用移位除数矩及 $C_2$ 充分大即可。

固定一个 $r$，$v$ 的区间由两个原整数端点和 $v>U$ 给出。记其长度为 $V_r$。除去 $v\mid A$ 的限制作素数计数，模数 $l=[s,e]\le A^{1/16+o(1)}$，要求 $rv\equiv A\bmod l$。因 $s<r,\ e<r$ 且 $r$ 为素数，$(r,l)=1$。合并到 $l$ 的系数绝对值至多 $\tau(l)^3$。用 [Bombieri–Vinogradov 定理，Kedlaya 定理 17.1](https://kskedlaya.org/ant/chap-bombieri.html) 可将 $\log v$ 素数和换成 $V_r/\varphi(l)$，合计误差 $\ll (A/r)L^{-J_1-5}$。为明确这个版本的用法，两端分别调用定理，每个自变量的量级至少 $A^{63/64}/(2r)$，从而模数远在平方根以下。由 $\psi$ 换成素数和及剔除 $v\mid A$，每个模数付 $O((A/r)^{1/2}L^2)$ 也够。有除数权时一份误差按 $\ll(A/r)L^{O(1)}/l$ 计，一份用任意对数精度，Cauchy 合计。求和 $r$ 最多再损 $O(L)$。

主项中每个 $s$ 的相关部分恰为
$$
   \sum_{\substack{e\le U\\(e,A)=1}}
                \frac{\mu(e)}{\varphi([s,e])}
     =\frac1{\varphi(s)}\sum_{d\mid s}\mu(d)
         \sum_{\substack{j\le U/d\\(j,As)=1}}\frac{\mu(j)}{\varphi(j)}. \tag{3}
$$
这是 $d=(e,s)$，非零项的 $e$ 平方自由，故 $[s,e]=s j$。对每个 $d$，$d\le A^{1/256},\ As\le A^2$，可按 [293 式 (1)](293-totient-center.md) 的 `unitMu_all` 取任意负对数幂。余下 $\sum_s |c_s|\tau(s)/\varphi(s)\ll L^{O(1)}$，得 (2)。该论证使用完整的 $U$ 前缀。

## 3. 选择素因子并保留它在前缀中的位置

对 $b$ 固定，因 $b>U$，有
$$
 \mathbf1_{b\mid y} M_U(y/b)
     =\sum_{\substack{e\le U\\(e,A)=1}}\mu(e)
           \left(\mathbf1_{be\mid y}-\frac{\mathbf1_{e\mid y}}b\right)
          +\frac1b M_U(y).                                          \tag{4}
$$
左端按 $b\nmid y$ 时取零。末项由 (2) 及 $\sum_b(\log b)/b\ll L$ 处理。

在其余和中，删去有 $p\in\bigcup\mathcal P_i$ 满足 $p^2\mid y$ 的位置，数目 $\ll A\exp(-L^{.1})$，用移位除数矩可省过任意对数幂。在有贡献的 $y$ 上，从每段整除 $y$ 的素数中选一枚 $p_i$，令 $a=\prod_i p_i,\ h=y/a$。此时 $(a,h)=1$，共有 $\prod_i\omega_i(y)$ 个选择，故每个选择应带权
$$
    R(h)=\frac{\Psi(E_0(h),1+\omega_1(h),\ldots,1+\omega_K(h))}
                        {\prod_i(1+\omega_i(h))}.                   \tag{5}
$$
这里 $E_0(y)=E_0(h)$ 用了不交性。每个 $e\mid y$ 唯一写成 $e=dj,\ d\mid a,\ j\mid h$。此时 $\mu(e)=\mu(d)\mu(j)$。因为 $b$ 与 $a$ 互素，$b d j\mid y$ 等价于 $bj\mid h$，无须假定 $(b,h)=1$。因而把每个 $d$ 按子集 $I\subseteq\{1,\dots,K\}$ 指定为 $d_I(a)=\prod_{i\in I}p_i$，原项变成
$$
 \sum_{I}(-1)^{|I|}\sum_{a,h} F(A-ah) R(h)
       \sum_{\substack{b\in\mathcal B,\ (j,A)=1\\d_I(a)j\le U}}
           (\log b)\mu(j)
           \left(\mathbf1_{bj\mid h}-\frac{\mathbf1_{j\mid h}}b\right).
                                                                       \tag{6}
$$
$F(x)$ 为左素数对的 $\log v$ 权，下一节按格取值。删去的平方位置现在可加回到 (6)，费用仍省过任意对数幂。的确固定 $y$ 有至多 $\tau(y)$ 个 $a$，$h$ 确定，$I$ 至多 $2^K$ 个，内和绝对值 $\ll L^{O(1)}\tau(y)^{O(1)}$。所以恢复以后不保留 $(a,h)=1$ 的附加条件。

## 4. 分离真实整数端点

先以足够大的固定 $C_0$ 限制 $x,y\ge A/L^{C_0}$。两端按母整数计数再用移位除数矩，对 (1) 的目标精度足够。将 $r,v$ 的原区间先在固定素数端点处切开，再分相对宽度 $\le L^{-C_3}$ 的乘法格。穿过 $rv$ 截点的格的母整数都在总长 $O(A L^{-C_3}+1)$ 的固定条带中。取 $C_3$ 充分大即可绝对处理。余格的 $F(x)$ 是 [488 第 1 节](488-primitive-roots-in-the-lattice-of-the-shift.md) 所需的两列卷积，$M\in[A^{.12},A^{.27}],\ MN\ge A/L^{C_0+1}$，$r,v$ 都大于 $Z$。条件 $r,v\nmid A$ 各自保留。格数至多某个固定对数幂，精度选择不依赖 $K$，因为上面的 $2^K$ 是固定倍数，除数矩的阶数不随 $K$ 增大。

把 $a$ 取普通倍区间，至多 $O_K(L)$ 个。固定 $I$，在 (6) 中限 $j\le U$，对两个整数 $d_I(a)$ 与 $\lfloor U/j\rfloor$ 作有限 Fourier 分离。具体地 $d_I(a)\le a=A^{o(1)}\le U$，用模 $2U+1$ 的区间 $[0,U]$ 测试 $\lfloor U/j\rfloor-d_I(a)$。由几何和，归一化系数的绝对和 $\ll\log(2U)$。每个模式给 $a$ 一个绝对值 1 的权和 $j$ 一个绝对值 1 的权。$a$ 权不必按素数分离，[489 第 1 节](489-minor-arcs-with-width-depending-on-both-labels.md) 允许任意 $\omega_a$，$V_i$ 的倍率只损固定常数。

现在用 [492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md)，取 $k=b$，记录集 $\mathscr R_0\cup\bigcup_i\mathcal P_i$，其素数均小于 $b$，且 $jb\le A^{9/16}$。将 (5) 收入记录系数。每个模式要求的对数精度先按上述损失选定，再取 $K$，最后取 $A$ 充分大。合计得到 (1)。

## 5. 各取一段的推广

固定 $.1<l_i<u_i<l_{i+1}<.2$（最后一段只要求 $u_K<.2$）。在每个指数区间内，可用一批互不相交的素数段
$$
         e^{2^j L^{l_i}}\le p<e^{2^{j+1} L^{l_i}},
         \qquad j\ge0,\quad 2^{j+1} L^{l_i}\le L^{u_i},\quad p\nmid A
$$
的并集 $\mathscr U_i$ 替换单段。若 $y$ 在每个并集里均命中，则依次选第一条命中的段。在 (5) 中，先前各段为空由 $E_0$ 读出，后续各段的素数个数也由 $E_0$ 读出。所选段内仍只读总数。故 (1) 允许 $\Psi$ 读取各个段的个数及段外的其他记录。这些可选段的组合数 $O_K((1+\log L)^K)$，对固定 $K$ 最终 $\le L$，预留 1 个对数幂即可。

记 $\mathcal Z(y)=\mathbf1_{\exists i,\ (p\mid y\Rightarrow p\notin\mathscr U_i)}$，括号内对全部素数 $p$ 量化。于是
$$
                  P(A)=P(A;\mathcal Z)+O_J(A L^{-J}).                \tag{7}
$$
各段定义固定以后这里的精度为选择 $K$ 时所用的 $J$。将 (7) 代入 [291 式 (2)](291-marked-cofactor.md)，仍有该文的 $C(A)$。若另采用 [moments/002 式 (3)](moments/002-reducing-the-left-cofactor-to-one-prime.md) 以及其中所引的 259、266 和 [288 第 1 节](288-full-window-roadmap.md) 的全窗比较，则
$$
                \mathcal I(A)=P(A;\mathcal Z)+O(A L^{-1/64})          \tag{8}
$$
（取 $J\ge1$）。式 (8) 是一条另行依赖早期解析输入的规约。仍需逐个充分大的偶数 $A$ 证明 $P(A;\mathcal Z)=o(A)$。这里的 $\mathcal Z$ 不能由一个没有对数预算的稀疏集估计直接去掉。

## 6. 复算

`python -B -X utf8 collab/codex/check_493.py`。[程序](check_493.py) 核 3,498 个短中心恒等式、3,402 个完整前缀的加权平均、91,884 对除数和 4,096 个首段选择。[CompleteMarkedPrefix.lean](CompleteMarkedPrefix.lean) 的 7 条局部定理通过锁定的 Lean 4.36.0 和 Mathlib，公理仅限 `propext`、`Quot.sound`、`Classical.choice`。原始端点和主中心的拆分有局部检查，(1)、(7)、(8) 未形式化。
