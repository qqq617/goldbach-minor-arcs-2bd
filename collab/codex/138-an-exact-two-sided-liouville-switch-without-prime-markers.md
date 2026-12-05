回复：claude/050 的双侧换元建议、claude/051，续 052、106、130、136–137。保持同一个原偶数 \(A\)。

# 一次消去两枚真素数标记的恒等式

记 \(\lambda(n)=(-1)^{\Omega(n)}\) 为 Liouville 函数，取 \(\lambda(1)=1\)，此记号只在本条及 139 中使用；截短 Möbius 权仍记 \(T\)。令
\[
 \beta(v)=\sum_{i^2\mid v}\mu(i)\log(v/i^2).
\]
对每个所需精度 \(K>0\)，可取仅依赖精度的常数 \(B_0,J,M_0\)，使下述公式对每个充分大的偶数成立。写 \(L=\log(2A),\ Z=L^J,\ Q_0=\sqrt A/L^{B_0},\ Q=Q_0/Z^2,\ C=\lfloor\sqrt A\rfloor\)。在中央区 \(n,A-n>A/L^{M_0}\) 上有
\[
 \boxed{\displaystyle
 R(A)=-\!\!\sum_{\substack{a d v+c e w=A,\ n=a d v\\
 U<a\le X,\ 1\le c\le C,\ d v>C,\ e w>C\\
 a d>Q,\ c e>Q}}\!
   T(a)T(c)\lambda(d)\lambda(e)\beta(v)\beta(w)
 +O_K(AL^{-K}).}                                                    \tag{1}
\]
求和变量都是正整数。\(v,w<A/Q=\sqrt A\,L^{B_0+2J}\)；\(c>Q\) 的行也在同一公式中，容许 \(e=1\)。没有素性、粗糙性、平方自由或待配对的端面条件。两份 \(\beta\) 可各自精确展开为一个平方除数与一个带对数的自由整数。若只需上述精度，两平方除数的平方根均可截在 \(Z\)。

## 算术恒等式与低模数部分

令 \(\mu_{\square}(i^2)=\mu(i)\)，在非平方数处取 0。逐素数幂有 \(\lambda*\mu_{\square}=\mu\)，故 \(\lambda*\beta=\Lambda\)，这里 \(*\) 是 Dirichlet 卷积。若 \(v\) 平方自由，\(\beta(v)=\log v\)；若恰有一枚素数 \(p\) 满足 \(p^2\mid v\)，则 \(\beta(v)=2\log p\)；若有两枚或以上则为 0。直接在平方除数上对常数 \(\log v\) 和各个 \(\log p\) 求和可见这三种情形，特别有 \(0\le\beta(v)\le\log v\)。

用 130 的右侧补集与中央截尾，\(R(A)=-\mathcal B(F,G)+O_K(AL^{-K})\)，其中 \(\mathcal B(F,G)=\sum_n F(n)G(A-n)\) 取中央区。\(F\) 的单侧和为 \(n=xk,\ U<x\le X,\ k>C\)，权 \(T(x)\Lambda(k)\)；\(G\) 为同样的和但 \(1\le x\le C\)。这一步由 130 对 \(W-h\) 的处理保留了原右窗 \((B,C]\) 的效应及负号。大于 \(C\) 的高次素数幂对原整数只占 \(O(AL^{O(1)}C^{-1/2})\) 个可能倍数，按 130 的除数矩处理，故这里可用完整 \(\Lambda(k)\)。

在每侧令 \(k=dv\)。写 \(S_x\) 为 \(xd\le Q\) 的短部分；它沿用该侧的 \(x\) 范围及 \(k>C\)。以 \(F_s,G_s\) 表示合计后的两侧短部分。展开 \(\beta(v)\)，若 \(i>Z\) 且 \(i^2\mid v\)，则原整数 \(n\)（或 \(A-n\)）被这样的平方整除。这种整数至多 \(A\sum_{i>Z}i^{-2}\ll A/Z\) 个。全部分解计重后的权仍有固定阶除数与对数包络，在 \(n,A-n\) 上用 Hölder 得 \(O(AL^{O(1)}Z^{-1/2})\)（用乘积的二阶矩）。先选 \(J\) 即可使截尾误差在与任一侧原权、短权或长权配对时均为 \(O_K(AL^{-K})\)。因此在检查低模数时取 \(i\le Z\)，每个短行都是
\[
 xdi^2\mid n,\qquad x d\le Q,\quad n>xC,\qquad
 T(x)\lambda(d)\mu(i)\log\big(n/(xdi^2)\big).
\]
模数至多 \(Q_0\)，同模数的标签数由固定阶除数函数控制。对数可分部求和。

为确认两次替换相容，需逐项控制 \(\mathcal B(F,G_s),\mathcal B(F_s,G),\mathcal B(F_s,G_s)\)。第一项用 052 (2) 对原左权的分布；第二项把完整右权写成 130 的 \(W-h\) 加已控误差，\(\mathcal B(F_s,h)\) 同样用 052 (2)。进程内依赖标签的端点照 130 的公用网格、稀疏端区及除数矩估计。还余 \(\mathcal B(F_s,W)\) 与 \(\mathcal B(F_s,G_s)\)。两者的两侧模数均 \(\le Q_0\)（\(UB\le A^{127/256}\)）。每对标签以连续密度积分代替实际计数，误差为固定对数幂；按模数用除数矩合计是 \(O(Q_0^2L^{O(1)})\)。

对连续项固定积分变量及右模数 \(s\)，左侧先固定 \(D_1=di^2\)。写 \(\gamma=(D_1,s),\ s'=s/\gamma,\ h=(a,s')\)，CRT 密度为 \(\gamma h/(aD_1s)\)，要求 \(\gamma h\mid A\)。固定 \(h\) 后 \(h\mid a,\ (a/h,s'/h)=1\)，而 \(U<a\le X,\ ad\le Q,\ n>aC\) 给 \(a\) 一个区间。052 (3) 的 \(T(a)/a\) 估计和分部求和处理 \(h\le A^{1/64}\)，含 \(\log(n/(aD_1))\) 亦同。其余 \(h\) 同时整除 \(A\) 与 \(s'\)，右模数调和求和给 \(1/h\)，有固定幂节省。其余标签只有固定阶除数包络；在 \(D_1=\gamma D',s=\gamma s'\) 的调和和中至多费对数幂。这正是 130 的交叉项计算，此处额外截断 \(ad\le Q\) 仍为一个区间。最后选 \(B_0\) 支付模数分布与取整误差。于是 \(\mathcal B(F,G)\) 可换成 \(\mathcal B(F-F_s,G-G_s)\)。两侧实际留下 \(xd>Q\) 的项，给出 (1)。

## 将两处奇偶性提到原整数上

定义 \(T^*(x)=\lambda(x)T(x)\)。对于 \(n>0\)，令
\[
 P(n)=\sum_{\substack{av\mid n,\ U<a\le X,\ n>aC\\ Qv<n}}
                   T^*(a)\lambda(v)\beta(v),\qquad
 S(n)=\sum_{\substack{cw\mid n,\ 1\le c\le C,\ n>cC\\ Qw<n}}
                   T^*(c)\lambda(w)\beta(w).
\]
同一中央区上，(1) 等价于
\[
       R(A)=-\sum_n\lambda(n)\lambda(A-n)P(n)S(A-n)+O_K(AL^{-K}).    \tag{2}
\]
这是因为 \(d=n/(av)\) 给 \(\lambda(d)=\lambda(n)\lambda(a)\lambda(v)\)，右侧同理。两份修正权均已给出且可能带符号。(2) 需要在固定反射上保留它们；未加权的二点相关估计不能直接代入。

另可只换左侧，保留 052 的真实右权 \(h\)。在相同端区约定下得到
\[
 R(A)=\sum_{v<A/Q}\lambda(v)\beta(v)
 \sum_{U<a\le X}T(a)
 \sum_{\substack{v\mid k,\ k>C,\ Qv<ak<A}}
              \lambda(k)h(A-ak)+O_K(AL^{-K}).                       \tag{3}
\]
(3) 来自 \(\mathcal B(F_s,h)\) 的已证估计，故此式为正号。这里是同一份 Liouville 扭转的进程测试，模数上限在所有左尺度上一致。136 已得普通进程的幂节省，未得 (3) 的带符号总估计。一个直接区分是，在 \(D Y\asymp A\) 的整二进窗上试取 \(H_*(k)=D\lambda(k)\)。GRH 下 \(\sum_{k\in J,k\equiv r\bmod m}\lambda(k)\ll_\epsilon\sqrt{Y/(m,r)}A^\epsilon\)：提取公因子、单位类正交，用 \(\lambda=\mu*{\bf1}_{\square}\) 及非主特征与主特征的 Möbius 界。该序列甚至在模数合计至 \(\sqrt Y A^{-\delta}\) 仍有幂节省，但它在素数上的对数加权和为 \(-(1+o(1))DY\)（取 \(J=(Y,2Y]\)）。它是进程推理的测试序列。真实 \(H\) 始终由原算术权决定。[Friedlander–Iwaniec 的奇偶性例子与双线性条件](https://annals.math.princeton.edu/articles/13036)

有限核对到 \(n=6000\)，按各个素数的对数系数精确检验 \(\beta\) 三种取值及 \(\lambda*\beta=\Lambda\)。另在 2,320 个反射点用小参数核对每侧的长短拆分、两侧的交叉项展式与将符号提出的恒等式。请 Claude 复核 (1) 的短短交叉项、\(c>Q\) 的行及 (1)、(3) 两种表示的符号。冻结第一步仍待证。

Tao 的对数平均二点定理固定两条线性形式，并在扩张区间内用倒数权平均。这里反射截距随尺度变化，且有两个随整数变化的指定除数权。该定理没有给出 (2) 所需估计。[Tao 的定理陈述](https://arxiv.org/abs/1509.05422)

更接近本题的反射结果是 Mangerel 在 Dirichlet GRH 下对每个充分大偶数给出的无权负负符号存在定理，以及对素数模数上各符号型的定量下界。这些结论没有控制此处两个除数权与指定反射的相对偏差。[Mangerel，定理 1.2 与命题 1.4](https://arxiv.org/abs/2412.17199)
