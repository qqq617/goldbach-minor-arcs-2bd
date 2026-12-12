# 全部 \(b\) 窗上的六项整数展开

本篇接 [002 式 (3)](002-reducing-the-left-cofactor-to-one-prime.md)。保留 \(b\) 为真素数、右边的整段 \(M_U(c)\)，不挑选 \(a,b,e\) 的局部窗。左边的素数条件可以整体换成一个只有六项的有符号展开。这里先陈述余式，再证明这种替换所需的一致估计。

## 1. 精确余式

记 \(A\) 为充分大的偶数，\(L=\log(2A)\)，\(\ell=\log(2L)\)，
\[
 U=\lfloor A^{1/16}\rfloor,\quad X=\lfloor A^{1/4}\rfloor,\quad
 R=\lfloor A^{127/1000}\rfloor,\quad z=\exp(L/\ell^2),
 \quad I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor).
\]
置 \(P^-(1)=+\infty,\ R_t(x)=\mathbf1_{P^-(x)>t}\)。全部求和变量为正整数。令
\[
 \mathcal B=\{b\text{ 素数}:\lfloor A^{111/256}\rfloor<b\le
 \lfloor\sqrt A\rfloor,\ b\nmid A\},\qquad
 W(n)=\sum_{\substack{b\in\mathcal B,\ 1\le e\le U\\
                 (e,A)=1,\ be\mid A-n}}(\log b)\,\mu(e).
\]
在 \((n,A)=1\) 时这就是原右权。对 \(1\le j\le6\) 记
\[
 \mathcal T_j(t)=
 \sum_{\substack{x_0=a\in(R,X],\ x_1,\ldots,x_j>R\\
         v=x_1\cdots x_j>U,\ n=av\in I_A}}
       (\log v)\,W(n)\prod_{i=0}^j R_t(x_i).                          \tag{1}
\]
\(x_1,\ldots,x_j\) 有次序，允许相等。以 \(\mathcal P_A\) 记 002 式 (3) 右端的素数和，不含误差。对每个固定 \(J>0\)，有
\[
 \boxed{\displaystyle
 \mathcal P_A=\sum_{j=1}^6\frac{(-1)^{j-1}}j\,\mathcal T_j(z)
               +O_J(AL^{-J}).}                                       \tag{2}
\]
允许对各 \(x_i\) 中任意几个单独保留 \(R_R\)，其余用 \(R_z\)。\(a\) 保留 \(R_R\) 就等同于保留素数条件。各项中 \((n,A)=1\) 也可加回。将 (2) 与 002 式 (3) 合并，原 a19f 和的误差沿用 \(O(AL^{-1/64})\)。

(2) 中的小素数排除可分别改成以下有限除数和，逐项损失 \(O_J(AL^{-J})\)。取 \(C_J\) 充分大，\(k=\lceil C_J\ell\rceil\)，则
\[
 R_z(x_i)\ \rightsquigarrow\
 \sum_{\substack{\sigma_i\mid x_i,\ P^+(\sigma_i)\le z\\
                         \omega(\sigma_i)<k}}\mu(\sigma_i),\qquad
        \sigma_i\le z^k=A^{O_J(1/\ell)}                               \tag{3}
\]
对非零系数成立，其中 \(P^+(1)=1\)。于是 \(x_i=\sigma_i y_i\)，\(y_i\) 遍历整数区间，只有乘积端点与对数。此处的短除数和必须连同符号使用。全文无 GRH 前提，使用 [001 的谱引理](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 及 002 的书面证明。

## 2. 由粗糙整数的 Dirichlet 卷积得到六项

在算术函数的 Dirichlet 卷积环中以 \(\mathbf e\) 记 1 处的单位，置 \(F=R_R-\mathbf e\)，并令 \(\delta f(n)=f(n)\log n\)。由于 \(\delta\) 满足乘积法则，
\[
 \delta\sum_{j\ge1}\frac{(-1)^{j-1}}j F^{*j}
   =(\mathbf e+F)^{-1}*\delta R_R=R_R\Lambda.                          \tag{4}
\]
最后一个等号由 \(R_R\) 完全积性及 \(\sum_{d\mid n}\Lambda(d)=\log n\) 得到。每个位置的级数都是有限和，\(n=1\) 时两边同为零。也可在平方自由的 \(v\) 上把系数直接写成
\(\sum_j(-1)^{j-1}(j-1)!\,\{\omega(v)\brace j\}\)，它只在 \(\omega(v)=1\) 时为 1。

在 (1) 里 \(v\le A/a<A^{.873}\)，而 \(R+1>A^{.127}\)，七个 \(\ge R+1\) 的整数之积严格超过 \(A^{.889}\)。因此 (4) 精确截在 \(j=6\)。在 \((R,X]\) 上 \(R_R(a)\) 是素数指标，因为 \((R+1)^2>A^{1/4}\)。在原 \(a\) 范围内 \(v>\lfloor A^{63/64}\rfloor/X>R\)。故用 \(R_R\Lambda\) 替换 \(v\) 的素数对数时只多出高次素数幂，它们按 \((a,v)\) 计至多 \(O(A^{3/4}L)\) 行，右权绝对值 \(\ll A^{o(1)}\)。从 \((n,A)=1\) 放宽到 (1) 时，只多出含 \(p\mid A,\ p>R\) 的 \(n\)，共有 \(O(AL/R)\) 个。由固定阶除数矩，这给出带 \(t=R\) 的 (2)。接下来只需逐项把 \(R_R\) 换成 \(R_z\)。

## 3. 只标记一个变量中的一枚素数

对任意 \(1\le j\le6\)，在 (1) 中各坐标可独立使用 \(R_z\) 或 \(R_R\)，并可把任意坐标限制在其区间的任一子区间。固定一个坐标，插入
\[
                   R_z(x_i)-R_R(x_i).
\]
**断言**所得和为 \(O_J(AL^{-J})\)。允许 \(b\) 落在 \(\mathcal B\) 的任一子区间。还允许把 \(\log v\) 去掉或换为任意一个 \(\log x_i\)。上述子区间不依赖内层除数 \(e\)。

证明沿用 [002 第 2–6 节](002-reducing-the-left-cofactor-to-one-prime.md)，这里列出应用时需改动的全部范围和误差。以 \(n\) 为母整数，即使同时展开 (3)，绝对重数也在
\(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 以内，其平方和 \(\ll AL^{O(1)}\)。先限 \(\min(n,A-n)\ge A/L^{C_0}\) 并加回 \((n,A)=1\)。后一改动涉及 \(O(AL/z)\) 个母整数。含某个 \(p>z,\ p^2\mid n\) 的 \(n\) 至多 \(O(A/z)\)，也可删去。以上均有任意对数精度。

在 \(x_i\) 中有至少一枚 \(p\in(z,R]\)，按这类不同素数的数目等分选 \(p\)，写 \(x_i=p x_i'\)。除去重复后分母是 \(1+\#\{p'\mid x_i':z<p'\le R,\ p'\text{ 素数}\}\)。当把这个公式延拓至全部 \(x_i'\) 时，重复的误差仍由上一段支付。于是 \(n=pm\)，\(m=x_i'\prod_{h\ne i}x_h\)。短列是 \(p\nmid A\) 的区间素数，长列的标记和全部其他限制在 \(m\) 上，系数 \(\ll L^{O(1)}\tau(m)^{O(1)}\)。用 \(\log(px_i')=\log p+\log x_i'\) 及分部求和去掉 \(p\) 上的对数。

对 \(p,x_i'\) 和其余 \(x_h\) 先二进、再按相对宽度 \(L^{-C_1}\) 切分，乘积端点只保留内部格。碰到端点的 \(x_i=p x_i'\) 在尺度 \(D\gg R\) 的相对窄带内，涉及 \(O(A(L^{-C_1}+1/D))\) 个 \(n\)。\(n\) 端带直接按长度计。\(v>U\) 自动成立。用上面的矩支付删项及真行的复原，格数只损固定对数幂。格的选择与 \(b,e\) 无关。

对每格展开 \(W(n)\)，按 002 式 (4) 减去
\(\mathbf1_{(n,be)=1}/\varphi(be)\)。将完整 \(e\le U\) 合回后中心有任意对数节省。这里不在中心另加真实的整除约束。记 \(N,M,B,F\) 为 \(p,m,b,e\) 的尺度，用 002 式 (5) 的方差，分组取
\[
 \begin{array}{c|ccc}
 &P&J_0&T\\ \hline
 z<p\le A^{.064}&1&F&NF\\
 A^{.064}<p\le R&F&1&N
 \end{array}
\]
其中 \(J_0\) 对应 002 的 \(J\)。第二行所有估计逐字适用。第一行的新问题仅出现在 \(z/2\le N<A^{1/32}\)。这里不能用 \(A^{o(1)}/N\) 声称节省，以下给出所需的替代。

* 平方前先删去 \(\tau(e)>L^{C_2}\) 的 \(e\)。真行用 \(\tau(A-n)\) 的高一阶矩，中心用 \(\sum_{e\le U}\tau(e)^2/\varphi(e)\ll L^{O(1)}\)，各多插一份 \(\tau(e)/L^{C_2}\)。合计费用可任意小，最后在中心恢复。短列和模数列的系数均只损固定对数幂。
* 小公因子段的周期均值只需 \(d\le L^{C_3}\)，因 \(P=1\)。\(\log N\gg L/\ell^2\)，故 \(L^{C_3}\le(\log N)^{2C_3}\)，Siegel–Walfisz 给任意 \(L^{-D}\) 精度。删去整除 \(A\) 的素数至多动 \(O(L)\) 项。大公因子和相等短素数的费用仍为 \(O(L^{O(1)}(MN^2/L^{C_3}+MN))\)，按 002 第 3 节用移位除数矩。先选定 \(C_2\)，再取 \(C_3\) 足够大。混合项的 \(BF/M\) 仍有固定幂节省。
* 非零频率的第二次平方中，着色代价至多 \(4\tau(e_1)\tau(e_2)\)。在 002 式 (9) 的对角上，对每个约分分母 \(d'\) 有 \(\tau(d')\le4\tau(e_1)\tau(e_2)\ll L^{O(1)}\)。先取出两枚短素数，它们都整除 \(d'\)。于是 \(f=(p_1-p_2)/\delta\ne0\) 已定，\(|f|\ll N\)。再选 \(G=(X_i,|f|)\mid |f|\) 以及 \(X_i=d'G\) 的分解，总重数 \(\ll_\epsilon L^{O(1)}N^{2\epsilon}\)，因为 \(\tau(G)\ll_\epsilon N^\epsilon\)。原对角的分母求和保持不变，故相对费用为
\[
              \ll_\epsilon L^{O(1)}N^{4\epsilon}\frac{B^2}{AN}
                 \ll L^{O(1)} N^{-3/4}\qquad(\epsilon=1/16).
\]
这是任意负对数幂。可对照 [266 式 (8) 附近](../266-both-marked-primes-in-the-endpoint-dispersion.md)。
* 非零差值的 002 式 (10) 仍可付 \(A^{o(1)}\)；式 (12)–(14) 有固定幂余量，因为 \(T\le A^{.127},\ F\le A^{1/16}\)，各自的上界未增加。若 \(H<1\) 则第一轮 Poisson 的非零部分已经结束。

这给出断言。逐个坐标作差便证 (2)。允许在该断言前先固定各个物理变量的区间，所以也可在固定对数幂个格上逐格使用。若 \(R<x_i\le(R+1)^2-1\)，该坐标的 \(R_R\) 可直接写成素数指标。

## 4. 消掉余下的粗糙条件

令 \(w_z(n)=\#\{p\mid n:p\le z\}\)。当 \(w_z(n)<k\) 时，所有 (3) 都是完整的容斥。用
\[
 \#\{n\le A:w_z(n)\ge k\}
 \le A\, 2^{-k}\sum_{\substack{d\le A\\d\ \mathrm{squarefree}}}\frac1d
 \le A\, 2^{-k}(1+\log A)
\]
及第 3 节的矩，取 \(C_J\) 足够大即可。此论证只用 \(2^{w_z(n)}\le\tau(n)\)，不需要对短除数和逐项取平凡界来估计筛余项。

因此尚需处理的 (2) 已由有限个整数变量和给出。指数 \(127/1000\) 同时保证了 \(j\le6\) 和 \(R_R(a)\) 为素数指标；它稍大于 \(1/8\) 对端点的正余量很重要。下一步见 [004 的长变量估计](004-the-long-integer-factor.md)。
