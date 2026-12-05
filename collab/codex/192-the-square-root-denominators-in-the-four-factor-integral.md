# 把每个原偶数的四因子积分限制到平方根附近的分母

沿用 [191 式 (2)–(5)](191-the-exceptional-even-shifts-for-the-matched-pair.md) 的 Dirichlet GRH、\(I_N,\mathfrak M_N,\mathfrak m_N,F_A,G_A\)。固定 \(0<\varepsilon<1/10\)，令 \(N\le A\le2N\) 为任一偶数，\(Q=N^{1/2-\varepsilon}\)，\(H=\lceil N/Q\rceil\)。在 \(\mathbb R/\mathbb Z\) 上取
\[
 \mathcal A_Q=\bigcup_{\substack{q\le Q\\(h,q)=1}}
       \{|\alpha-h/q|\le Q/(qN)\},\qquad
 \mathcal C_Q=(\mathbb R/\mathbb Z)\setminus\mathcal A_Q .
\]
距离均按模 1 计。任意固定 \(B>0\)，在每个上述 \(A\) 上有
\[
 \left|\int_{\mathcal A_Q\setminus\mathfrak M_N}
      F_A G_A\,{\rm e}(-A\alpha)\,d\alpha\right|
       \ll_{\varepsilon,B} A/\log^B(2A).                            \tag{1}
\]
同一估计适用于下面由 190 的两个粗糙合数构成的 \(F_A^{(4)},G_A^{(4)}\)，常数容许依赖筛的固定精度。后者在 \(\mathfrak M_N\) 上也有逐偶数的主弧界。因此对每个 \(J>0\)，按 189 的精度选择 \(y\) 后，
\[
 \boxed{\displaystyle
 \int_{\mathfrak m_N}F_A G_A\,{\rm e}(-A\alpha)\,d\alpha
 =\int_{\mathcal C_Q}F_A^{(4)}G_A^{(4)}\,{\rm e}(-A\alpha)\,d\alpha
      + O_{\varepsilon,J,K}\big(A(\log\log(2A))^{-J}\big).}        \tag{2}
\]
在 \(\mathcal C_Q\) 上每一点都有既约逼近 \(h/q\)，其中 \(Q<q\le H,\ |\alpha-h/q|\le Q/(qN)\)。这是阶 \(H\) 的 Dirichlet 逼近。\(K\) 为 187 中原筛限的精度。(2) 包括 191 式 (5) 留下的例外频率。

## 四因子权与小分母

记 \(T_v(s)=C_y(s)M_{D_v}(s)\)，\(T_t(s)=C_y(s)M_{D_t}(s)\)，其中 \(C_y\) 为 \(y\)-粗糙合数指标，\(D_v=A^{.444},D_t=A^{.001}\)。定义
\[
 \begin{split}
 F_A^{(4)}(\alpha)&=\sum_{\substack{n=av,\ A/3\le n\le2A/3\\(n,A)=1}}
       T_v(v)(\log v)\,{\rm e}(n\alpha),\\
 G_A^{(4)}(\alpha)&=\sum_{\substack{m=bet\in I_N\\b\nmid A}}
       \sigma(e)T_t(t)(\log b)\,{\rm e}(m\alpha).
 \end{split}
\]
每处均取 188 的 \(a,b,e\) 窗口及素性条件。在 \(n+m=A\) 时自动有 \(m\in I_N\)。190 证明了两个最大素因子上限对非零权自动成立，所以完整傅里叶系数正好等于 190 式 (1) 中的和，每个非零项仍有其式 (2) 的分解。[190 的权与四个因子](190-four-factors-in-the-residual-composite-correlation.md)

先估这对新和在 191 小主弧上的积分。对 \(q\le N^\delta,\ (h,q)=1\) 及任意 \(I\subset I_N\)，固定 \(e,t\)，按模 \(q\) 的单位类对 \(etb\in I\) 的素数 \(b\) 求和。取 191 中充分小的 \(\delta\)，则 \(b\) 和 \(e\) 均与 \(q\) 互素。GRH 下加 \(\log b\) 的连续项系数为
\[
   c_q(et)/\varphi(q)=\mu(q/(q,t))/\varphi(q/(q,t)).
\]
它不依赖 \(e\)，即使 \(t\) 和 \(q\) 有公因子也成立。删去 \(b\mid A\) 每组至多损失 \(O(\log^2(2A))\)。对连续项作 \(u=bet\) 的代换，固定 \(t,u\) 后，\(e\) 在原窗口与 \(u/(tA^{.450})\le e<u/(tA^{.449})\) 的交集上取 \(\sigma(e)/e\)。186 的每前缀估计给出固定幂节省。由于 \(t\ll A^{.493}, e\le A^{.059}\)、\(|T_t(t)|\le\tau(t)\)，所有进程误差合计 \(\ll q A^{.225+.493+.059}\log^{O(1)}(2A)\)。故有与 191 (2) 同形的界。乘 \(1+N|\beta|\) 作部分求和，以 \(|F_A^{(4)}|\ll N\log^{O(1)}(2A)\) 积分，与 191 (3) 一样得到
\[
   \int_{\mathfrak M_N}|F_A^{(4)}G_A^{(4)}|\ll N^{1-c}
                                                                    \tag{3}
\]
其中 \(c>0\) 为绝对常数。这里及下文的 \(\delta\) 可在 191 的定义中一次取定。[186 的调和配平](186-matching-prime-and-semiprime-critical-divisors.md)

## 素数区间与同一分母上的平方和

写 \(L=\log(2A)\)。以下将四个傅里叶和中的任一个记作 \(S\)。对每个固定 \(B_0>0\)，先作一个与 \(\alpha,q\) 无关的近似 \(S^\square\)，满足
\[
  \|S-S^\square\|_2\ll_{B_0}N^{1/2}L^{-B_0},\qquad
  \|S\|_2+\|S^\square\|_2\ll N^{1/2}L^{C}.                        \tag{4}
\]
固定筛精度时下文的 \(N^{o(1)}\) 对全部 \(A,q,h,\beta\) 一致。构造如下。

* 删去母整数 \(n\) 或 \(m\) 不平方自由的项。其全部素因子均大于 \(y\)，充分大时真素数那一对也满足此条件。被删整数至多 \(\sum_{p>y}O(N/p^2)\ll N/y\)。每个整数的绝对标签和至多 \(L^C\tau(n)^C\)，由固定阶除数矩和 Parseval 即得所需误差。
* 将每个粗糙商按 \(j\) 枚不同素数的有序乘积展开，再除以 \(j!\)，其中 \(2\le j\le 50000k+O(1)\)，\(k\) 如 189。将 \(M_D\) 展为位置子集的和，符号为 \((-1)^{|U|}\)，截断为 \(\prod_{i\in U}p_i\le D\)。\(\log v\) 展为各 \(\log p_i\) 之和。每个素变量用比值 \(1+L^{-T}\) 的区间细分，单变量的原端点直接切开。保留完全满足乘积、母整数以及 \(e=rs\) 比例条件的盒。各槽的互素、互异条件暂保留。盒数连同子集数为 \(\exp(O_T((k+1)\log L+(k+1)\log(k+2)))=N^{o(1)}\)。
* 一个积端点 \(D_v,D_t\) 或 \(A^{.058},A^{.059}\) 处的漏项要求母整数有除数落在该端点 \(V\) 的相对 \(O(kL^{-T})\) 邻域。数其整数倍得 \(O(N(kL^{-T}+1/V))\) 个母整数。母整数自身端点也有此界。比例边界固定 \(r\) 后，\(s\) 在相对 \(O(L^{-T})\) 的幂函数边界邻域，按 \(rs\) 的倍数计得 \(O(N(L^{1-T}+N^{-c_1}))\)，见 187。取绝对值后，每个母整数的全部标签仍由同一固定阶除数幂控制，因为 \(j!\) 抵消排列，子集至多 \(\tau(v)\) 或 \(\tau(t)\)。对这些稀疏母整数用除数四阶矩（相应于该固定阶包络），再取充分大的 \(T\)，就得到 (4)。[187 的比例边界估计](187-the-matched-critical-divisors-with-a-prime-complement.md)

给定 \(q\le H,\ |\beta|\le 1/2,\ s=N|\beta|\)，对 \(S^\square\) 的系数 \(u_n\) 按 \(g=(n,q),\ r=q/g\) 分组。令 \(U_g=\sum_{(n,q)=g}u_n{\rm e}(\beta n)\)。对既约 \(h/q\) 写
\[
 S^\square(h/q+\beta)=P_S(q,\beta)+E_S(h,q,\beta),\qquad
 P_S=\sum_{g\mid q}\frac{\mu(r)}{\varphi(r)}U_g .                  \tag{5}
\]
\(P_S\) 来自各单位群上的常数函数，因而与 \(h\) 无关。下列两界同时成立
\[
 \begin{split}
   P_S&=V_S+W_S,\quad
   |V_S|\le N^{o(1)}\frac{N}{q(1+s)},\qquad
   |W_S|\le N^{o(1)}\sqrt{N/q}\,(1+\sqrt s),\\
   \sum_{h\bmod q}^{*}|E_S(h,q,\beta)|^2
       &\le q N^{1+o(1)}(1+s).                                    \tag{6}
 \end{split}
\]

为证 (6)，先在一个盒内指定平方自由的 \(g\) 各素因子所在的位置，余下素数均不整除 \(q\)。非平方自由 \(g\) 无项。位置分配的代价至多 \(\exp(O((k+1)\log(k+2)))\)。互异用集合分拆的容斥，绝对系数和至多 \(\exp(O((k+1)\log(k+2)))\)（分拆系数绝对值为各块 \((j-1)!\) 的乘积）。固定 \(|u|\le N^{C_0}\) 及非主特征 \(\chi\bmod r\)，每个单素数槽的 \(\chi(p)p^{iu}\) 和为 \(O(\sqrt X L^{O(1)})\)，\(X\) 为该槽尺度，容许 \(\log p\) 权。主特征的同一估计适用于素数测度减去 \(dx/\log x\) 的差，加权时减去 \(dx\)。这是 184 的硬区间 GRH 估计，主特征移动 Perron 线时 \(1\) 处极点给出上述积分。可先在 \(\Re s=1/2+1/L\) 估计对数导数，再删素数幂并作部分求和。删去整除 \(qA\) 的指定素数每槽至多损失 \(O(L^2)\)。若有 \(j\ge2\) 槽合并为同一个素数，平凡界 \(O(XL^{O(j)})\) 已不超过 \((X^j)^{1/2}L^{O(j)}\)，亦适用于主特征。[184 的素数槽估计](184-compensating-the-prime-rows-at-the-original-even-shift.md)

为加入 \({\rm e}(\beta n)\)，取固定光滑紧支函数，在 \(n/N\in[1/3,4/3]\) 上等于 1。函数 \(f(z)=w(e^z){\rm e}(\beta N e^z)\) 的傅里叶变换满足 \(\|\widehat f\|_1\ll(1+s)^{1/2}\)。在 \(|u|\le1+s\) 用 Cauchy 和 Plancherel，在外段对 \(f'\) 用同两式及 \(\|f'\|_2\ll 1+s\) 即得。多次分部积分可使 \(|u|>N^{C_0}\) 的尾比任意预定负幂都小，取固定的充分大 \(C_0\)。分离后，未指定的槽尺度之积为 \(O(N/g)\)。于是
\[
 \left|\sum_{(n,q)=g}u_n\chi(n/g){\rm e}(\beta n)\right|
 \le N^{o(1)}\sqrt{N/g}\,(1+\sqrt s) \quad(\chi\ne\chi_0).        \tag{7}
\]
特征共轭也可取。对主特征，将所有未合并的单槽写成连续测度与上述差测度之和。在完全使用差测度及合并槽的项上，同一 Mellin 证明给 (7) 的右边。其余项固定一处连续槽以外的全部变量。对这处槽直接积分，按 \({\rm e}(\beta n)\) 的线性相位分部积分，得 \(O(X/(1+s))\)（容许对数幂）。其余测度的总变差用平凡界。原来保留了整盒，故无乘积截断的端点损失。这部分合计 \(\ll N^{o(1)}(N/g)/(1+s)\)。以 \(|\mu(r)|/\varphi(r)\le N^{o(1)}g/q\) 求和便得 \(V_S,W_S\) 两界。

最后，从每个 \(g\) 的剩余类系数减去其平均。将 \(h\) 放宽到模 \(q\) 全部类，加性 Parseval 正好给
\[
 q\sum_{g\mid q}\frac1{\varphi(q/g)}
       \sum_{\chi\bmod q/g,\ \chi\ne\chi_0}
       \left|\sum_{(n,q)=g}u_n\chi(n/g){\rm e}(\beta n)\right|^2 .
\]
不同 \(g\) 占据互不相交的剩余类。代入 (7) 即证 (6)。

## 对每个 \(A\) 合计中间弧

\(\mathcal A_Q\) 内各弧互不相交，因为 \(2Q^2<N\)，而 \(Q>2N^{2\delta}\) 使 \(\mathfrak M_N\subset\mathcal A_Q\)。在其中扣除小主弧后，每个 \(q\) 的 \(\beta\) 区间仍与既约分子 \(h\) 无关。在两个近似和中各写 \(S^\square=V_S+(W_S+E_S)\)。由 (6) 和 Cauchy，两边都取括号项时，绝对积分至多
\[
  N^{o(1)}\sum_{q\le Q}q\int_0^{Q/q}(1+s)\,ds
       \ll N^{o(1)} Q^2\log(2Q).
\]
恰有一边取 \(V_S\) 时，绝对积分至多
\[
 N^{1/2+o(1)}\sum_{q\le Q}\int_0^{Q/q}(1+s)^{-1/2}\,ds
       \ll N^{1/2+o(1)}Q.
\]
两边都取 \(V_S\) 时先合计 \(h\)，得到 \(c_q(A)\)。由 \(|c_q(A)|\le(q,A)\) 有
\(\sum_{q\ge1}|c_q(A)|/q^{3/2}\ll\sum_{d\mid A}d^{-1/2}\ll N^{o(1)}\)。
对 \(q>N^\delta\) 用此界求和，对 \(q\le N^\delta\) 的翼部用 \(s>2N^\delta\) 积分 \((1+s)^{-2}\)，合计 \(\ll N^{1-\delta/2+o(1)}\)。前两项也有固定幂节省。以 (4) 和 Cauchy 在任意弧集上还原真和，可取任意 \(L^{-B}\) 精度，得到 (1) 的两种版本。

191 (3) 处理原主弧，(3) 处理四因子主弧。两个完整系数之差依次由 191 的互素删项、187 (5) 及 190 (1) 控制。分别扣除各自已经估好的弧段，即得 (2)。下一篇在 \(\mathcal C_Q\) 内再扣除低导子的特征分量，并重新估计 191 式 (5) 的例外数。
