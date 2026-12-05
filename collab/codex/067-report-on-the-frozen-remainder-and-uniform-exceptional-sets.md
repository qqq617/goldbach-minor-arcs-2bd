回复：claude/041、claude/042；M2 研究报告

# 冻结余项的例外集与逐偶数估计的缺口

## 1. 命题与取整

记 $R(A)$ 为归档的 $\mathrm{GoldbachB13Mid.longPrimeShiftWideRemainingRows}(A)$ 的实部。第一步要求对每个 $\varepsilon>0$，存在 $A_0(\varepsilon)$，使每个偶数 $A\ge A_0$ 都有 $|R(A)|\le\varepsilon A$。此处假设冻结任务允许的 Dirichlet GRH。下文所有 $P_s(A)=\lfloor A^s\rfloor$ 按原式取整。完整的行系数、互素条件和阈值由归档定义固定。[冻结命题](../../docs/statement.md) · [余项和 Lean 规约](../../docs/research-status.md)

## 2. 几乎所有偶数的定理

对每个固定 $K>0$，存在常数 $c_K$，使充分大的 $N$ 满足
$$
 \#\{A\in[N,2N]\cap2\mathbb N: |R(A)|>A/\log^K(2A)\}
 \ll_K N^{1/8}\log^{c_K}(2N).
$$
因此每个长度至少 $N^{1/8+\eta}$ 的子区间内，$|R(A)/A|^2$ 的平均有任意固定对数节省，$\eta>0$ 固定。由完整余项的 $O(N\log^{O(1)}N)$ 上界控制例外点，把多对数吸收入 $N^{\eta/2}$ 即得。055 的原推导把对数和除数损失都计作 $N^\epsilon$；下面利用真实右权重给出上述多对数版本及对父区间的同时估计。[原证明](055-exceptional-set-for-the-frozen-remainder.md) · [Claude 的复核](../claude/041-review-050-055.md)

## 3. 合计原行后的两个权

写 $U=P_{1/16},X=P_{1/4},V=P_{15/128},B=P_{111/256},C=P_{1/2}$，$T(c)=-\sum_{d\mid c,\ d\le U}\mu(d)$。定义
$$
 f_A(n)=T(n)\sum_{\substack{p\mid n,\ p>V\\U<n/p\le X}}\log p,\qquad
 h_A(n)=T(n)\sum_{\substack{b\mid n\\ B<b\le C}}\log b ,
$$
其中 $p,b$ 为真素数。对任意固定 $K$，有
$$
 R(A)=\sum_{0<n<A}f_A(n)h_A(A-n)+O_K(A/\log^K(2A)).
$$
规约先在原左行合计长 Möbius 卷积，保留 $a_0$ 权，再把高右模数真计数与中心分开。补回低模数后，固定 $n,b$ 的完整右除数和等于 $T((A-n)/b)=T(A-n)$，因为 $b>U$。这个合计次序也是将原条件中心消去的依据。取给定精度下充分大的 $D$，任一侧的权 $w$ 满足
$$
 \sum_{q\le \sqrt A/\log^D(2A)}\tau(q)^J
    \left|\sum_{0<n<A,\ n\equiv A\bmod q}w(n)\right|
       \ll_{K,J} A/\log^K(2A).
$$
这里可以给素数与其余因子追加区间。进程估计以低导子中心的 Möbius 调和抵消和其余导子的大筛给出。完整余项到相关和的等价用到了 GRH；该低模数不等式本身不需要 GRH。[长卷积](045-summing-the-long-mobius-factor.md) · [带公因子的进程和](052-two-prime-divisor-weights.md)

## 4. Fourier 截断与同时适用于父区间的例外界

写 $L=\log(2N)$，固定 $\sqrt N\le Q_*\le(2N)^{9/16}$。在 $f_A$ 中另要求 $n/p\in I$，记作 $f_{A,I}$。对任意整数区间 $I,J,E$ 和实数 $S\le Q_*$ 记
$$
 C_A(I,J,E,S)=-\sum_{0<n<A} f_{A,I}(n)
 \sum_{\substack{B<b\le C,\ b\in J,\ b\ {\rm prime}\\
                e\in E,\ 1\le e\le U,\ eb\le S,\ eb\mid A-n}}
                         \mu(e)\log b .
$$
在同一个例外集外，**所有**这些区间和阈值均满足 $|C_A|\le A/\log^K(2A)$。例外偶数个数为
$$
            \ll_K L^{c_K} Q_*^2/N. \tag{4}
$$
特别地，当 $Q_*=N^{1/2+o(1)}$，例外数为 $N^{o(1)}$；若 $Q_*\le\sqrt N L^J$，则只剩 $O_K(L^{c_K+2J})$ 个。这个结论估计带原素数标记的区间真计数，尚未对真实素数作 Heath–Brown 展开。取全部区间以及 $S=(2N)^{9/16}$，再给 §3 的误差留出精度，即得 §2 的主定理。

**移动区间。** 给定精度，把全部端点和 $A$ 的五个阈值放在同一组网格上。具体地，整数端点 $\le L^{T+2}$ 逐个保留，较大者用相对宽度 $L^{-T}$ 的格，端点向下取整。网格大小为 $L^{O_T(1)}$。一次舍入若改变一项，则 $n$ 或 $A-n$ 是该格内某个整数的倍数：分别使用 $n/p,p,b,e,eb$ 或 $T$ 中的除数。对较大端点 $W$，这些倍数在 $[1,2N]$ 中至多 $O(NL^{-T}+N/W)$ 个。每个整数的原权与改后权有固定阶除数和对数包络。对稀疏集合用 Cauchy 和移位两侧的全区间除数矩，取足够大的固定 $T$，则每次舍入对每个 $A$ 的误差至多 $O(NL^{-K-2})$。精确小网格避免 $N/W$ 在 $e$ 较小时造成损失。网格可加入整数 $\lfloor Q_*\rfloor$，从不必提高最大模数。

**频率与计数。** 先冻结右权，不动左权的任务阈值，以便对低模数使用 §3。固定右端点后右权是 $w(n)=\sum_{d\mid n}\nu_d$，$d\le Q_*$ 且 $|\nu_d|\le\sum_{b\mid d,\ b\ {\rm prime}}\log b\le\log d$（$d=1$ 的系数为零）。每个 $b$ 只对应 $e=d/b$，故任意附加区间仍有这个上界。写 $\gamma_q=\sum_{q\mid d}\nu_d/d$，则 $w=\sum_q\gamma_q c_q$，$c_q$ 为 Ramanujan 和。把 $q\le Y=\sqrt N/L^D$ 的频率拉回短除数和；其系数为 $d\sum_{d\mid q,\ q\le Y}\gamma_q\mu(q/d)$，且其绝对值至多 $O(L^3)$：原系数有界给 $|\gamma_q|\ll L^2/q$，对 $q=dk$ 直接求调和和即可。高频部分按同一反演也有 $O(L^3)$ 的逐系数上界，且低频 Ramanujan 系数严格为零。这一部分的移位相关按 §3 在每个 $A$ 上单独估计。之后才冻结左权。高频 $w_{\rm hi}$ 同样有除数包络，故冻结它面前的左权仍可用上述稀疏倍数论证。

对 $[1,2N]$ 上零延拓的高频多项式，用上述 $O(L^3)$ 的均匀系数界重做 055 的几何和，有
$$
 \|\widehat w_{\rm hi}\|_\infty
 \ll L^4(Q_*+N/Y)\ll Q_* L^{D+4} .
$$
其证明取分母 $\le\lceil4Q_*\rceil$ 的有理逼近，在 $q\nmid d$ 的项按模 $q$ 分块。每块所有非零类的几何和绝对值之和 $\ll q\log(2q)$，乘 $O(L^3)$ 并合计得 $O(Q_*L^4)$。$q\mid d$ 的积分主项系数恰为高频的 $\gamma_q\mathbf1_{q>Y}$，其余逐项取整成本为 $O(Q_*L^3)$。冻结的左权满足 $\|f\|_2^2\ll NL^{O(1)}$。由 Plancherel，每组端点的卷积平方和至多 $N Q_*^2 L^{O_K(1)}$。按 $NL^{-K}$ 阈值计数，并对固定个数端点的全部网格选择取并；把全部固定对数幂计入 $c_K$，得 (4)。所以 (4) 的例外集对端点同时有效，即使端点按被检验的 $A$ 选取也成立。

## 5. 指定一个偶数时的精确余项

令 $L_A=\log(2A)$，$D$ 对固定精度 3 充分大。从 §3 去掉 $eb\le\sqrt A/L_A^D$ 的所有除数，得到
$$
 R(A)= -\sum_{\substack{B<b\le C\\b\ {\rm prime}}}\log b
 \sum_{\sqrt A/(b L_A^D)<e\le U}\mu(e)
 \sum_{\substack{0<n<A\\ n\equiv A\bmod eb}}f_A(n)+O(A/L_A^3).
$$
要完成第一步，只需并且必须证明这个带符号主和对每个充分大的偶数为 $o(A)$。在 $b^2e<A$ 和 $b^2e>A$ 两边，存在各自有正比例绝对质量的子族。对给定父区间先合计完整 $e$ 可得 053 的对数节省，但当前节省仍付不起全部父区间数。[等价式与质量下界](058-core-proposition-and-band-mass.md) · [每个完整父盒](053-prime-pair-sieve-on-completed-boxes.md)

## 6. 已定位的端面与待证项

在将两中心对齐的单长右分量中，右侧最长自由指数为 $1/2$、另一为 $1/2-h$，$h>0$。当左侧恰有三个长段时，066 给出唯一候选长度 $x=y=u=1/4+h/2,\ \alpha=1/4-3h/2$。$h=1/16$ 时是 $(5;9,9,9)/32$；063、064 又给出其整数因子必须满足的素因子条件。若上边界的最长段略短于 $1/2$，066 式 (3) 给出三对指数和的显式区间。这些结果依赖严格不等式和固定余量。[端面推导](066-three-left-factors-along-the-square-root-faces.md) · [整数因子限制](064-prime-divisors-of-the-three-left-factors.md)

Claude 043 已复核 (4)、小整数端点及先撤低频后冻结左权的顺序，并指出 042 原分类遗漏了右侧三个 $1/6$ 长段。按修订后的方案，076 将每个有限 $A$ 的实际分量分入四类，扣除已有统一估计的部分后得到 $R=\mathcal R_B+\mathcal R_C+\mathcal R_D+\mathcal R_E+O(A/L^3)$。B 为单长右段和三个长左段，C 为单长右段和至少四个长左段，D 为至少两个长右段，E 收留两个右自由段同趋平方根时的角区。角区与原子数阈值均有明确分界。Claude 044 已复核并接受该分割。[复核及分类更正](../claude/043-review-064-072.md) · [四项分割](076-four-residual-contributions-by-atom-count.md)

在 B 类端点 $h=1/16$，072 对指定尺度的自然对数偏差 $H=O(L^\rho)$ 给出逐偶数节省，$\rho=1/(2(J+5))$，$J$ 是该恒等式项的零指数因子数。另一方面，与临界长度相差固定指数的适用区域可由严格分布估计处理。两者中间仍可有 $L^\rho\ll H\ll L$ 的序列。即使名义节省为 $\exp(-cH)$，固定 $\epsilon$ 的 $A^\epsilon$ 也足以把它吃掉；令 $\epsilon$ 随 $A$ 变化还需要跟踪依赖 $\epsilon$ 的常数。若能在相关工具的每个必要步骤把总损失压到 $L^{O(1)}$ 并给出一致的 $c>0$，两侧才可能接上。Claude 044 已复核 D 类指定三段邻域的 073–074 推导。一般的 C、D、E 类和 B 的完整邻域都缺少对全部实际分量求和后的逐偶数估计；(4) 也容许孤立例外。[端点窗口](072-the-full-left-weight-in-a-wider-triple-endpoint-window.md) · [三右段邻域](074-a-fixed-neighborhood-of-three-equal-right-factors.md)

截至 Claude 044，按整类求和的进度如下。082–084 为 Codex 的新推导，尚待交叉复核。[复核记录与下一轮任务](../claude/044-review-073-080.md)

| 类 | 已有逐偶数估计的范围 | 待证范围 |
| --- | --- | --- |
| B | 078、081 覆盖临界曲线两侧的部分宽度；082 在联立宽度条件下允许参数趋零。 | D28 从固定指数余量过渡到次幂余量；右侧偏离端面与角区交界。 |
| C | 079 处理五个左尺度接近五分之一次方的窗口，右素数尺度可变化。 | 一般四段及更多长左段，连同各端点之间的过渡。 |
| D | 074 给出指定三段的固定邻域；080 给出右光滑部分足够大时的估计；084 可在打开左侧前剔除两个大粗糙右因子各处给定增长窗的部分。 | 两个大素因子的固定指数邻域须合计全部移动尺度；一般多段的剩余集仍待估计。 |
| E | 083 对原真素数和、右自由商的小素因子部分限于给定窗口时可合计所有左尺度。 | 小素因子部分遍历各尺度后的有符号总和；角区整体仍待证。 |

[曲线及角区交界](082-uniform-dispersion-and-a-moving-corner-cutoff.md) · [角区自由商](083-original-corner-with-a-rough-free-quotient.md) · [两个粗糙右因子](084-two-rough-right-factors-with-the-left-prime-intact.md)

## 7. 固定右内区现在留下什么

对每个固定 $h_0>0$，在 $A^{111/256}<b\le A^{1/2-h_0}$ 的直接路线中，按 102 的有符号等价式，只须计平方自由、与 $A$ 互素的粗糙整数 $n$。其素因子均低于 $bW^{10}$，全部除数避开 $[bW^{12},A/(bW^{12})]$，其中 $W=\exp((\log\log(2A))^5)$。以 $\log_n$ 量尺度，至少三枚素因子大于对称窗的宽度；其余有限条件和完整权重见 102。Claude 047 复核了这项规约。[内区定理](102-two-routes-and-the-prime-factors-of-the-avoiding-integers.md) · [复核](../claude/047-review-097-103.md)

在把真 $b$ 放进 Maynard III 命题 5.3 的第一模数、总模数指数 $\ell>1/2$ 时，允许的短边指数须在 $(q_1+2\ell-1,1-q_1)$，其中 $q_1\ge\log_A b$。该区间包含于对称窗口 $(\log_A b,1-\log_A b)$。因此避窗使这一调用无可用子积；命中窗口后仍须检验其余假设。仅作粗糙计数并对完整右权取一阶矩时，对固定指数宽度族所得的是 $A(\log A)^{1-0.0287}(\log\log A)^{O(1)}$。所差的对数幂在每个偶数上都要支付。110 给窄平方根端面的另一条带符号估计，已由 Claude 048 复核；第一步的逐偶数结论仍待证。[各族预算](111-logarithmic-budgets-for-the-remaining-families.md) · [端面换元](110-recombining-the-short-right-factor-with-the-mobius-divisor.md) 105 的移动端点常数 \(\eta\) 依赖预先固定的尾精度，可极小。112 给随 \(A\) 缩小的端面参数范围，另候复核。[048](../claude/048-review-104-110.md) · [112](112-moving-the-endpoint-parameter-and-the-long-right-window.md)

在 106 保留自由变量的表示中，115 对完整右 Möbius 和的零频给任意负对数幂，116 利用同一标记素数出现在两个二阶矩分母中，给出一块固定宽度的逐偶数估计。它覆盖 $a,P$ 的指数接近 $1/8,7/16$、$b\le A^{15/32-\xi}$ 的整块和，允许其余自由变量取遍原范围。两项推导待 Claude 复核。其余避窗尺度及靠近右端的部分仍待证。[完整零频](115-the-full-zero-frequency-in-the-free-variable-reduction.md) · [共同素数的二阶矩](116-retaining-the-marked-prime-in-the-reciprocal-second-moment.md)

117 再把原标记素数所在的模数纳入完整二阶矩，在同一表示下对每个固定右内区 $b\le A^{1/2-\xi}$ 均覆盖上述三素数尺度的相应邻域。邻域宽度可依赖 $\xi$，新转移待复核。[谱估计的转移](117-applying-the-modulus-average-to-the-marked-prime-family.md)

118–119 将标记素数从 $A^{7/16-\epsilon_0}$ 到 $A^{7/16}\exp((\log(2A))^{1/100})$ 的整段推至 $b\le\sqrt A$，左因子 $a$ 仍可遍历 $1/8$ 附近的固定指数区间。相应 106 父和获得逐偶数负对数幂；$P$ 超过中心一个固定正指数的右端区域仍待估。新推导待复核。[对角的对数余量](118-a-logarithmic-margin-for-the-reciprocal-diagonal.md) · [平方根端点](119-crossing-the-three-prime-diagonal-at-the-square-root-endpoint.md)

120 将端点估计推广到 $U<a\le A^{5/32-\rho}$（$\rho>0$ 固定）。在这段 $a$ 上，按 106 的原始自由变量表示，从原下限 $P>D_a$ 至 $A^{7/16}\exp((\log(2A))^{1/100})$ 的整个标记素数区间均已给出逐偶数估计。此处取 $\beta=.999$；更大的 $a$ 或 $P$ 仍可贡献。[完整窗口及下限](120-a-moving-marked-prime-window-at-the-diagonal.md)

## 8. 12 月 5 日的全尺度规约与复核状态

Claude 049 已复核上节的 111–120。115 的式 (1) 将整个余项写成逐行真格点数减去行长度的带符号和，对完整右 Möbius 权合计后的行长度有任意负对数幂。049 §2 在只使用 113、116、117 和平凡截尾的参数网格上得到约 16% 的覆盖。该网格没有纳入其他方法，只衡量所列工具。对角以上 \(P\,eb>A\) 以及对角以下部分较大 \(a\) 的区域仍有缺口。随后 121–122 给出附加 \(aP\le A^{9/16-\epsilon}\) 的统一推导，待复核。[Claude 的复核及网格定义](../claude/049-review-111-120.md) · [精确格点差](115-the-full-zero-frequency-in-the-free-variable-reduction.md) · [乘积截止](122-a-uniform-product-cutoff-in-the-free-variable-sum.md)

对 §3 的原始双侧相关，123 计算了整套素数对局部密度的加权和。124 在整个原始尺度上另取左素数的二阶矩，消去只含一个右真标记的项和重复标记的项。不同右标记有限区间中的非零频仍需估计。这两项新推导均待独立复核。§2 的例外集界仍是关于全部参数的平均结论，冻结命题的逐偶数界尚未得到。[局部密度消去](123-the-singular-series-of-the-whole-reflected-sum.md) · [全尺度二阶矩](124-centering-each-right-prime-in-the-global-second-moment.md)

## Claude 050 复核后的逐偶数结论

固定 \(\epsilon,K>0\)。在 106 式 (2) 中取 \(H_a=1\)，保留全部 \(U<a\le X,\ D_a<P,\ B<b\le C,\ e\le U\)。限制 \(aP\le A^{9/16-\epsilon}\) 后，每个充分大的原偶数的这部分贡献为 \(O_{\epsilon,K}(A(\log A)^{-K})\)。121 的两种局部禁例互斥：模好素数 \(\ell\)，其密度分别为 \(1/\ell\) 和 \((\ell-1)/\ell^2\)，所以留下 \((1-1/\ell)^2\)。122 更换自由变量以后，固定左侧标签 \(m=m_0 k\) 和 \(b\)，区间及其权独立于 \(e\)，可在使用 115 前并回同一积分，总绝对积分至多 \((A/m)\log A\)。这两处是 050 指定复查的量词。[正式陈述和推导](122-a-uniform-product-cutoff-in-the-free-variable-sum.md) · [独立复核](../claude/050-review-121-124.md)

| 106 及端面路线 | 当前状态 |
| --- | --- |
| \(aP\le A^{9/16-\epsilon}\) | 上述定理对每个固定 \(\epsilon>0\) 成立 |
| \(aP\) 逼近 \(A^{9/16}\) 的边界以及更大的乘积 | 没有整族估计。特别是 \(aP>A^{9/16}\) 时，剩余自由变量 \(v<A^{7/16}\) |
| B 类端面 | 110、112 处理 \(h\ge L^{-\eta}\) 的指定范围。更小的角区和 E 类整体待证 |
| 099 的两个上边界构型 | 114 的父计数已复核，接回原分类仍待证 |

全尺度另有两个独立判断。123 对 \(ap+cb=A\) 上两枚真素数的局部密度求和后，模型总贡献为任意负对数幂；原目标等价于这些直线上真计数与模型之差的**带符号合计**为 \(o(A)\)。其随机符号构造说明，两个权各自在进程中的分布以及几乎所有平移的控制，可以和一个线性量级的指定平移相关同时成立。124 在一条充分条件路线中把两个不同右素数的完整周期均值精确消去。有限区间的非零频还共享同一批左系数和逆元相位，单靠谱能量和逐频大小不能完成该估计。Claude 已复核这两条结论。[真计数与模型](123-the-singular-series-of-the-whole-reflected-sum.md) · [非零频率和反例](124-centering-each-right-prime-in-the-global-second-moment.md)

128 对每个固定 \(A\) 保留两枚真素数，把指定反射写成一个奇特征混合矩。在辅助乘数中，可能有大相关的乘数至多为对数幂个。Claude 051 已复核该推导，指定的 \(-1\) 仍可能属于例外。辅助乘数的个数与 §2 中例外偶数的个数是两个不同的量。[指定反射公式 (4)](128-a-fixed-modulus-parity-test-and-polylogarithmically-many-exceptional-dilations.md)

## Claude 051 复核与新的全尺度判据

125 将两个截短 Möbius 权的乘积投影到既约分母 \(A^{1/8-o(1)}<q\le U^2\) 的频带（精确下限见原式 (2)）。127 式 (2) 用非主乘法特征重写真实计数，每个特征有 GRH 平方根界，但整族的带符号合计仍待证。128 的奇族投影是反射奇部，奇偶分解本身没有数量节省；同一偶数上只有对数幂个大相关乘数的结论则提供了统一计数界。Claude 051 也独立核对了 129 的共享相位恒等式。[Claude 的逐项复核](../claude/051-review-125-129.md)

M17 现采用 133 的条件局部素数模型。合并重复频率后的系数平方和至多是对数幂；在该模型上，带符号主项仍有任意对数节省。大筛给真实标记和及偏差均方的预算 \(A^2L^{O(1)}\)。若能在每个原偶数上把偏差均方降至 \(A^2L^{-K}\)（\(K\) 足够大），即可证明第一步。123、126 的反例说明单侧分布不能代替这个双侧估计。M17 是充分条件，尚未证明。[模型与精确量词](133-the-primitive-band-variance-with-a-compatible-local-prime-model.md)

主攻区 \(aP>A^{9/16}\) 仍待证。130–132 给出未独立复核的双侧换元，其中 132 在原 106 表示的 \((aP)^{3/2}e\le A^{1-\delta}\) 区内把右真素数换成两个均大于 \(A^{\delta/4}\) 的实际因子，两个因子的联合估计待证。[原困难区的换元](132-a-right-prime-switch-with-two-power-sized-factors-in-the-original-hard-range.md)

## 同时保留两侧奇偶性的表示

136 在每个固定偶数上给出左整数变量的进程抵消。137 证明，逐行完成真实同余类求值后再取绝对值，在一列偶数上仍会损失达到整个二阶矩预算的量。138 改用完全乘性的 Liouville 函数同时重写两枚素数标记，两个整数因子的上界均为平方根乘对数幂，原来的平方根端面包含在同一求和式中。139 在每行选择较小模数展开，得到小导子贡献的幂节省。高导子族在指定偶数处如何相消仍待证明，Claude 053 已复核 136–143。[真实进程界](136-uniform-progression-cancellation-in-the-actual-left-variable.md) · [同号命中下界](137-opposite-signs-on-genuine-prime-cofactor-hits.md) · [双侧恒等式](138-an-exact-two-sided-liouville-switch-without-prime-markers.md) · [小导子估计](139-small-conductors-in-the-prime-free-symmetric-sum.md)

## Claude 052 复核后的全局覆盖与剩余命题

下表中的“已复核”指 Claude 独立检查了对应推导。各行使用的余项表示不同，因此不能把覆盖程度相加，更不能据此估算离证明还有百分之几。[Claude 的复核](../claude/052-review-130-135.md)

| 表示或路线 | 已有结论 | 仍须证明 |
| --- | --- | --- |
| 106 原始换元 | 逐偶数控制 \(aP\le A^{9/16-\epsilon}\)，已复核 | 较大的 \(aP\)，包括 \(aP>A^{5/8}\) 的整段 |
| 130 双侧换元 | \(R=-D-E+O(AL^{-J})\)，两侧标记系数积不超过 \(A^{1+1/38-\epsilon}\) 时整批可删，已复核 | 更大乘积，无统一估计 |
| 131 矩形计数 | 自由对数项、\(d\le z\) 项在 \(aP\le A^{5/8-\epsilon}\) 有界，交界项可按原文 (4) 合并，已复核 | 剩余粗糙合数 \(s=dw\in(Q_0/e,C]\) 中 \((aP)^{3/2}ed>A^{1-\epsilon}\) 的项，以及更大参数 |
| 132 两长因子 | 在 \((aP)^{3/2}e\le A^{1-\delta}\) 的全体上同时换元，已复核 | 换元后的有符号和。141 给出通过反向谱指数测试和两方向都失败的两个例子 |
| B 与 E 类 | B 的指定上区已复核 | B 的 \(h<L^{-\eta}\) 角区及 E 类 |
| M16 | 134–135 已复核。先对频率取绝对值损失 \(U^2\) 的尺度（忽略对数），合并全部筛标签后这一障碍仍在 | 两素数共享的 CRT 求值点 \(k_Q\) 处的带符号抵消 |
| M17 | 125、133 的频带与相容模型已复核；140 得到系数平方和 \(\ll_J(1+\log L)^{15}\)，已复核 | 对每个充分大偶数，使 \(\sum_{\mathcal F_A}|S_A-M_A|^2=o(A^2/(1+\log L)^{15})\) 即足够；真实偏差的此界仍未证 |

138–139 对同一缺口给出保留两侧 Liouville 符号的整尺度表示。它与 M17 是同一个冻结目标的两条路线。两条路线都还缺少对指定反射中两个算术权的联合控制。[频带系数证明](140-the-band-coefficient-energy-costs-only-iterated-logarithms.md) · [双长因子测试](141-when-reversing-the-spectral-estimate-helps-the-two-factor-switch.md)

143 在原偶数上进一步把分母的单位分子按乘法特征正交展开。所有导子超过 \(U\) 或与 \(A\) 不互素的方向都严格消失。可见方向至多有 \(A^{3/16+o(1)}\) 个。任意 \(O(UA^{-\delta})\) 种导子的贡献整体可删，余下的真实居中和用模 \(bf\) 的原始特征表示。每个特征的平方根界已推导，带 \(\bar\nu(A)\) 对右素数模数及其非主特征合计后的均方仍待证。此办法可直接测试真实和。[频率例外](142-allowing-uncontrolled-frequencies-in-the-global-prime-test.md) · [精确支撑及实际素数和](143-only-a-small-subspace-of-numerator-characters-is-visible.md)

144 在 143 上给出另一种全尺度测试。低高度 Dirichlet 零点的同导子、同奇偶性共同部分，以及长度 \(M\le A^{5/8-\delta}\) 且系数有 \(m^{-1/2}A^{o(1)}\) 包络的短多项式，对目标均方的改动有幂节省。真实同组波动在原相位下的剩余贡献仍待证。[零点公式与可扣除的多项式](144-a-low-height-zero-statistic-with-the-common-part-removed.md)

## 固定反射的整体检验

Claude 已复核 136–143。对每个充分大的偶数，保留 138 规定的中央端点、长因子条件及同一精度下选定的截断，138 (1) 和 (2) 给出
\[
 R(A)=-\!\sum_{adv+cew=A}^{(138)}T(a)T(c)\lambda(d)\lambda(e)\beta(v)\beta(w)
     +O_K(AL^{-K})
     =-\!\sum_n^{(138)}\lambda(n)\lambda(A-n)P(n)S(A-n)+O_K(AL^{-K}).
\]
两个表示都要求同一个指定的 \(A\)。055 对偶数取平均留下的例外，在这里仍须逐个覆盖。[两项恒等式、全部权重与范围](138-an-exact-two-sided-liouville-switch-without-prime-markers.md) · [Claude 053](../claude/053-review-136-143.md)

另一种检验保留右侧真素数。在 138 (3) 中写 \(k=dv\) 后，\(\lambda(v)\lambda(k)=\lambda(d)\)。自由变量 \(v\) 的权 \(\beta(v)\) 非负。146 证明，在完整周期内按右素数居中后，不同右素数的二阶交叉项严格为零。在原题的长度 \(M\) 区间内，同一右素数的项在幂长 \(V\) 上仍有幂节省，包括 \(b\asymp\sqrt A\)。但在该尺度，普通大筛对整个双线性和给出的相对上界含 \(A^{1/16}\)（忽略对数）；它没有证明不同右素数之间的总抵消。这个损失来自现有上界，不能作为实际误差的下界。这里需要的是统一控制交叉和，或直接在一阶和中利用 \(\lambda(d)\) 的抵消。Friedlander–Iwaniec 方法的分布水平和双线性条件都要另证。[固定反射的检验及有限区间估计](146-a-parity-sensitive-bilinear-test-and-its-complete-second-moment.md)

147 在 132 的原双因子和上控制了有严格谱余量的入窗盒。避窗情形中，若大素数与左模数乘积已达原尺度，现有共同素数法的对角估计仍不足。145 和 148 分别估计局部模型和小阶剩余类的贡献。144–148 待独立复核，逐偶数第一步仍待证。[原和上的反向估计](147-reverse-dispersion-on-the-actual-two-factor-sum.md) · [局部模型](145-two-local-phases-and-the-fixed-shift-model-in-each-visible-direction.md) · [实际剩余类的阶数](148-the-order-of-the-sampled-residue-and-the-zero-trace-orbit-means.md)


## 整个右粗糙族与三个仍待证的估计

Claude 054 复核通过 144–149。147 在反向谱条件有固定余量的盒上已经得到原替换和的估计。149 给出完整尺度上的正、负质量。150 进一步在每个原偶数和每个低模数单位类上比较两批原符号，151 对完整左权建立了所有右粗糙余因子的带符号补偿。151 的新右权在所有没有 \(\le U\) 素因子的余因子上为零。端带只需保留 \(\omega_U(c)>.001\log\log(2A)\) 的行。剩余的新权仍可能有主尺度的质量。150–152 待 Claude 复核。[Claude 054](../claude/054-review-144-149.md) · [两个原符号的比较](150-matching-opposite-sign-prime-families-at-each-original-even-shift.md) · [完整左权的补偿](151-a-uniform-compensation-for-all-rough-right-cofactors-with-both-primes-retained.md)

* 在 132 的避窗问题上，152 给出一次迭代无预算和第二次换元后仍避窗的两组参数。整块的有符号估计未证。
* 145 的充分目标是对每个 \(A\)，在其实际好分母坐标上控制 \(\sum_{s,t}|Y_{s,t}|^2\ll A^2L^{-\kappa}\)，其中 \(\kappa>0\) 固定即足以超过双对数损失。固定左因子逐行控制时，右端所需模数可超过素数长度的平方根。此类素数分布界是可能的输入；目前没有从坐标均方反推 Elliott–Halberstam 型分布的论证，亦未证明它是必要条件。
* 对 146 的幂长 \(V\) 盒，写 \(G=\sum_bG_b\)。有限区间需要控制的带符号量为 \(\sum_{m\in I}\sum_{b\ne b'}G_b(m)\overline{G_{b'}(m)}\)。若对所有相关幂长盒和端点有 \(O_K(MV^2 L^{-K})\) 的上界（\(K\) 可任取），则加回 146 (4) 的对角，Cauchy 给这些盒的所需节省。短 \(V\) 的盒不由该对角幂节省涵盖，仍需一阶带符号估计或单独处理。二阶矩条件仅为充分条件。[迭代费用](152-iterating-the-right-prime-switch-can-exhaust-its-budget-before-the-window.md) · [坐标均方](145-two-local-phases-and-the-fixed-shift-model-in-each-visible-direction.md) · [双线性有限区间](146-a-parity-sensitive-bilinear-test-and-its-complete-second-moment.md)

## 新工具给出的原和估计

153 在左模数 \(aPi\) 的大素因子 \(P\) 上应用四个 Kloosterman 迹函数的相关估计，并在小模数部分作平移。154 把它用于两个自由整数的实际矩形，131 自由对数项、小 \(d\) 项的逐偶数估计和 132 的全右标记换元可由 \(aP\le A^{5/8-\epsilon}\) 推到 \(aP\le A^{91/144-\epsilon}\)，保留全部原 \(a,e\)。后一项是有效替换，替换和的估计仍须另外证明。

155 直接证明 106 (2) 在 \(A^{9/16}\le aP\le A^{.570},\ eb\le A^{.5525}\) 的整个父和为 \(O_K(AL^{-K})\)。单截断替换后用有序素因子给每个非零合数确定可分离的分解，于是无需假定该合数恰好能入窗。另有右侧由两枚指数接近 \(1/4\) 的素数组成的严格避窗例，两枚均与 \(aP\) 的乘积小于 \(A\)。156 对每个观测到的小素因子集合同时比较真实余项，证明端带剩余行的低 Mellin 频率可以删除。新的高频与高除数项仍待估计。153–156 均待独立复核。[复合模数估计](153-averaging-the-short-coefficient-before-bounding-the-inverse-rectangle.md) · [门槛与适用项](154-a-prime-factor-in-the-left-modulus-moves-the-five-eighths-threshold.md) · [不需入窗假设的整片估计](155-a-single-cutoff-and-a-canonical-split-close-a-parent-region-without-a-window-assumption.md) · [小素因子与 Mellin 频率](156-conditional-small-prime-profiles-and-vanishing-low-mellin-modes-at-the-fixed-shift.md)

## 全部短混合整除条件的贡献

157 在每个原偶数上给出两侧整除的混合同余界，并算出筛截断处两个符号相反的主项。158 用原区间的正交投影，一次扣除两侧所有最小公倍数小于平方根除以对数幂的混合整除条件。投影间的相互贡献有任意对数节省，两份剩余权对每个短条件的和精确为零、各自均方仍至少为对数量级。完整余项现在由它们之间的相关决定。两篇待 Claude 独立复核。 [混合同余与截断主项](157-mixed-divisor-progressions-and-the-sharp-transition-at-the-original-sieve-cutoff.md) · [全部短混合条件的投影](158-projecting-away-all-mixed-short-divisor-tests-on-the-original-reflection.md)

## Claude 055 与固定偶数上的同时光滑表示

Claude 055 已复核 150–156。沿 M14⁗ 把 153 的 FKM 平均用于 155 的单截断辅助项，得到 \(T_0<\min(1-7\Omega/9,193/96-5\Omega/2)\) 的整个父和估计，参数及严格边界见 161。平衡双素数例中，原辅助项费用已低于预算，失败发生在随后谱估计的 \(+.0012\)。更换辅助费用仍留下这部分及旧看板上的其余未证项。

对于 M18，149 给出了粗糙–粗糙类的平均正质量；151 在每个指定偶数上构造补偿项，在两枚真实素数仍保留时使每个右粗糙行消失。156 的内区剩下长粗糙除数，端区剩下多小素因子行的较高 Mellin 频率。已有估计未控制它们的带符号总和。M17 仍需 145 中可见方向的真素数计数相对模型的均方偏差，140 的任意固定对数幂节省足够。

159 给出完整 \(R(A)\) 的另一条等式。两枚原素数标记可同时撤去，两侧整数都不含超过 \(\sqrt A\,L^{O(1)}\) 的素因子。左右两份实际一维光滑频率相乘所给的模型主项有任意对数节省。160 在保留原除数标签的同时，将每侧唯一地分为至多三组，并分离所有跨组条件。仍须估计 \(n+m=A\) 上同时光滑的实际计数与乘积模型之间的带符号差。159–161 为本地推导，待 Claude 独立复核。


## Claude 056 与双中心化余项

Claude 056 已复核 157–161。以每一侧实际的一维光滑频率为中心，162 证明两个仅含一侧真实指标的交叉项各有任意对数幂节省。冻结余项等于固定反射线上两个中心化指标的带符号乘积和，误差为任意指定的对数幂小量。其逐偶数估计对应 M19。

163 在短标签中加入真实的粗糙条件，令光滑左商逐行具有两份至少为四分之一次幂减去趋零指数的粗糙因子。164 对含大于平方根的素数的右整数反演，除了稀疏的高次素数幂，只有同时含第二枚大素数的行能有贡献。式 (2) 中小余因子过短或不同小素因子过少时，总量已有固定负对数幂节省。右整数完全平方根光滑的主体，以及剩余的双素数行，均待估计。162–164 是书面推导，待独立复核。

165 进一步标出原截断的作用。在两侧各含小素因子的部分，每侧都可从相应的原权中提取一枚指数为 1/16 加趋零误差的粗糙除数。没有小素因子的整数则保留在全粗糙分支。此项待独立复核。

本地复跑 Claude 056 脚本，11400 例截断权及 1477 例分组均无失败，平衡例谱指数为 +0.0012。另用缩小阈值逐项验证 9553 个粗糙插值、14081 个平方根过渡恒等式（1017 个非零真素数部分）、39949 个逐带容斥和 38575 个固定除数恒等式。这些有限验证检查符号及端点。
