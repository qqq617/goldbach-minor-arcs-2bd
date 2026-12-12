# 依右模数长度变化的左模数范围

给 [003 的移位公式](003-shifted-divisors.md) 加上依赖模数的乘积窗口，并在每个 \(be\) 尺度单独保留长度。关键范围是
\[
                        q^5(be)^2\le X^{4-\delta_0}.                 \tag{1}
\]
其中 \(\delta_0>0\) 是任意固定余量。它包含某些 \(q>X^{23/40}\) 的部分。必须区别 \(q\) 是左除数，而 \(be\) 是右除数。

## 1. 逐模数可选的窗口

设 \(0<|k|\le2X\)，\(I\subset[1,2X]\) 为连续整数段，去掉 \(y=k\)。右边 \(b\) 是 \([X^{111/256},2\sqrt X]\) 中的素数，\(e\le 2X^{1/16}\)。各自的固定权为 \(\log b,\ \gamma_e\)，其中 \(|\gamma_e|\le1\)。允许事先从 \(b\) 窗中共同删除 \(O(1)\) 枚素数。对每个 \(q\) 选择三个区间 \(J_q,E_q,K_q\)，定义
\[
 \begin{split}
 \mathcal C_q(y)
   &=\sum_{\substack{b\in J_q,\ e\in E_q,\ be\in K_q\\q^5(be)^2\le X^{4-\delta_0}}}
    (\log b)\gamma_e\left(\mathbf1_{be\mid y}
                           -\frac{\mathbf1_{e\mid y}}b\right),\\
 \mathcal H_q(y)
   &=\sum_{\substack{b\in J_q,\ e\in E_q,\ be\in K_q\\q^5(be)^2\le X^{4-\delta_0}}}
                        (\log b)\gamma_e\mathbf1_{be\mid y}.
 \end{split}
\]
对任意固定 \(j\ge0\)，有
\[
 \boxed{\quad
 \sum_{q\le 4X^{401/640}}\tau(q)^j
   \sup_{J_q,E_q,K_q}
   \left|\sum_{\substack{y\in I,\ y\ne k\\y\equiv k\bmod q}}\mathcal C_q(y)\right|
    \ll_{\delta_0,j,\epsilon} X^{1-\eta_0+\epsilon},\qquad
    \eta_0=\min(1/320,\delta_0/40).\quad}                           \tag{2}
\]
在 \(q\) 的上限处可能已无可选标签，因为 \(4/5-(2/5)(111/256)=401/640\)。式 (2) 的 \(\gamma_e\) 是全体 \(q\) 共用的。区间的开闭任意。

若 \(\gamma_e=\mu(e)\)，并且对每个 \(q,b\) 经上述全部限制后，\(e\) 的实际整数集合或者为空，或者为前缀或两个前缀之差，每个非空前缀的上端 \(\ge X^\rho\)，其中 \(0<\rho<1/16\) 固定，则
\[
 \sum_{q\le 4X^{401/640}}\tau(q)^j
   \sup_{J_q,E_q,K_q}^{*}
   \left|\sum_{\substack{y\in I,\ y\ne k\\y\equiv k\bmod q}}\mathcal H_q(y)\right|
    \ll_{\delta_0,j,\rho} X\exp(-c_{\delta_0,j,\rho}\sqrt{\log(2X)}).  \tag{3}
\]
星号只要求刚才的前缀条件。特别地，完整 \(e\le U\) 满足该条件时可直接用原权。若乘积截断把某些 \(e\) 窗切到 \(e=1\) 附近，(3) 不能自动套用，(2) 则不受影响。

## 2. 从固定长度到 (1)

把 \(b,e\) 独立分成倍区间，分别在尺度 \(X^\omega,X^\gamma\)，固定常数倍允许合并至端点，写
\[
 111/256\le\omega\le1/2,\qquad 0\le\gamma\le1/16,\qquad
 p=\omega+\gamma,\quad
 \beta_*=\tfrac45-\tfrac25 p.
\]
由 (1) 可用 \(q\le4X^\beta\)，其中
\[
 \beta=\max(9/16,\beta_*-\delta_0/10),\qquad
 4\eta_0\le\beta_*-\beta .
\]
这有足够余量吸收倍区间的固定常数。事实上 \(\beta_*\ge 23/40\)。下文将 [002](002-inverse-sum.md)、[003](003-shifted-divisors.md) 的参数 \(\eta\) 都取为 \(\eta_0\)，另取任意小的 \(0<\xi<\eta_0/10\)。保留 \(P\ll X^p,\ Q\ll X^\beta\)，特别有 \(\beta\ge p\)。

在 003 式 (5) 中改取 \(R_0=\lfloor X^{\omega/4}\rfloor\)。分组界取
\[
             c=\omega+\beta_*-1,\qquad t=\omega/2-\gamma.
\]
在给定范围内 \(c\ge 9/256>0,\ c<\omega/4,\ t\ge c+\gamma+1/20\)。故 \(i\le X^c\) 只能是带长自由列的项。此时 003 式 (8) 括号内的两个指数分别满足
\[
   c+\gamma+3\beta/2-1\le -6\eta_0,\qquad
            p+\beta/2-1\le -3/20.                                  \tag{4}
\]
这里第一个不等式来自 \(c+\gamma+3\beta_*/2=1\)。再乘 \(R\ll X^{\eta_0+\xi}\) 仍有余量。

对于 \(X^c<i\le X^t\)，取 \(u=i e_0\)，及 \(i>X^t\) 时取 \(u=i\)。对应 \(d\) 与 003 第 6 节相同。两种取法均有 \(X^c\ll U\ll X^{\omega/2}\)。前者 \(H/U\ll R X^{\omega-c+\beta-1+\eta_0}\le R X^{-3\eta_0}\)，后者 \(H/U\ll R X^{p+\beta-1-t}\le R X^{-3\eta_0}\)。这里 \(U\) 只是内列尺度。002 的计数只要求 \(U\ge1\) 且 \(H/U\ll1\)，其两处指数估计改写为
\[
 \begin{split}
      -2+p+2\beta+\omega/2
       &\le -2/5+p/5+\omega/2\le-3/80,\\
      -2+7/64+1/4+\omega+p+\beta
       &\le -2+7/64+1/4+\omega+p+\beta_*-4\eta_0
            \le-1/320-4\eta_0\le-5\eta_0.                           \tag{5}
 \end{split}
\]
首式处理 Ramanujan 和。次式使用
\(U^3(1+\sqrt X/U^2)^{1/2}\ll X^{1/4+\omega}\) 和 \(PQ+P^2\ll X^{p+\beta}\)，是 002 式 (8) 未计 \(R^3 X^{3\xi}\) 的指数。两式最右边的数值均由 \(\omega=1/2,\gamma=1/16\) 处取得。因此 002 式 (2) 的结论照旧。各处的光滑度、截尾参数及误差只依赖固定的 \(\delta_0,\xi,\epsilon\)，与所选倍区间无关。

## 3. 模数相关的截断

逐个 \(q\) 选达到上确界的区间和消相位系数后，照 004 式 (1) 的证明取 \(z=|y-k|\)，先分符号。若有 \(b,e,q\) 限制，(1) 的最后一个条件先并入 \(K_q\)。对于每一个 \(q\)，所有限制都变成关于 \(b,e,be\) 的至多六个整数前缀的线性组合或乘积。长自由列情形固定 \(q,e,i\) 后，切出的 \(m\) 仍为一个区间，故 003 的 Weil 补全对这些选择一致。

在其余情形，固定 003 中的公因子 \(\delta=(be,q)\) 后 \(q=\delta w\)。前缀 \(b\le T_q\)、\(e\le T_q\)、\(be\le T_q\) 均可按 003 第 4 节以半整数端点分离。\((T_q+1/2)^s\) 只依赖 \(w\) 和已固定的积分变量，进入外权。每个分母拆出的 \(i,m,e\) 的复幂则进入原列。空前缀直接以 \(q\) 上的零权表示，过大前缀先缩至全体标签的整数上界。总绝对积分权仍为对数的固定次幂。因此无须按所有 \(q\) 的端点并集付费。

最后用 [004 式 (2)](004-progression-and-gram.md) 逐标签扣除中心。取整误差现在至多 \(X^{1/16+401/640+o(1)}\)，\(b\mid q\) 的主项仍由同一绝对估计处理。这证明 (2)。对 (3)，先合回实际的 \(e\) 范围。以 \(q,b\) 为定值在 [004 式 (4)](004-progression-and-gram.md) 取至多两个前缀，用其后小 \(d\)、大 \(d\) 一致估计，再以 \(\sum_b\log b/b\ll\log(2X)\) 合计即可。此处不能把拆开的所有倍区间各自当成满足前缀下端限制。

## 4. 各模数还可选各自的整数段

将 (2)、(3) 的上确界增加一个独立区间 \(I_q\subset[1,2X]\)，仍排除 \(y=k\)。(2) 右端可取 \(X^{1-\eta_0/2+\epsilon}\)，(3) 保留 \(X\exp(-c'\sqrt L)\)，其中 \(L=\log(2X)\) 且 \(c'>0\) 可缩小。

在母区间中取 \(T\) 个长度 \(O(X/T)\) 的相邻单元。对任意单元前缀用上述固定 \(I\) 的结论，合计至多损失 \(O(T)\)。每个 \(q\) 尚有两个不整的单元段，实际进程点数为 \(O(X/(Tq)+1)\)。对于 (2)，逐点取 \(X^{o(1)}\) 包络，全部费用 \(O((X/T+X^{401/640})X^{o(1)})\)，取 \(T=\lceil X^{\eta_0/2}\rceil\) 即可。对 (3) 取 \(T=\lceil\exp(c\sqrt L/3)\rceil\)，其中 \(c\) 是 (3) 的常数。在这些不整段上以 Cauchy 求和。无权点对数至多 \(O(X L/T+X^{401/640})\)，计入 \(\tau(q)^j\) 后的平方费用至多
\[
    O\left(L^2\sum_{1\le y\le2X,\ y\ne k}
        \tau(y)^2 \tau(|y-k|)^{2j+1}\right)\ll_j X L^{O_j(1)}
\]
由 \(q\mid y-k\)、Cauchy 和固定阶除数矩得到。两者相乘再开方仍有所需节省。区间上确界也允许附加固定次数的 \(\log y\) 或 \(\log |y-k|\) 多项式，按 \(y<k\)、\(y>k\) 两侧分别分部求和，至多再损固定对数幂。
