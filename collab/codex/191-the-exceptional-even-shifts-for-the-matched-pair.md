# 完整配对的异常偶数与每个偶数上的主弧

对 [187 式 (5)](187-the-matched-critical-divisors-with-a-prime-complement.md) 中同一对子族，存在绝对常数 \(\eta>0\)，使每个充分大的 \([N,2N]\) 中，除至多 \(O(N^{1-\eta})\) 个偶数外均有
\[
 |D_{\rm PP}(A)|\ll A^{1-\eta},\qquad
 |D_{\rm CC}(A)|\ll_K A/\log^K(2A).                               \tag{1}
\]
第二式使用 187 对应精度的原筛限 \(z\)。第 190 篇式 (1) 的四因子余项在这些偶数上也为 \(O_{J,K}(A\ell^{-J})\)。下文另给对每个原偶数成立的主弧界，以及对余下弧段的二阶矩。所有结论沿用 Dirichlet GRH。

## 每个指定偶数的主弧

写 \(I_N=[N/3,4N/3]\)，\({\rm e}(x)=\exp(2\pi i x)\)。令
\[
 F_A(\alpha)=\sum_{\substack{a,p\ {\rm prime}\\ A/3\le ap\le2A/3}}
                  (\log p){\rm e}(\alpha ap),\qquad
 G_A(\alpha)=\sum_{\substack{b,t\ {\rm prime}\\bet\in I_N}}
                  \sigma(e)(\log b){\rm e}(\alpha bet).
\]
在这两式中 \(a,b,e\) 始终取 188 中随 \(A\) 移动的原窗口。完整积分 \(\int_0^1F_A G_A\,{\rm e}(-A\alpha)\,d\alpha\) 与 \(D_{\rm PP}(A)\) 的差为 \(O(N^{1-.07})\)。事实上 \(ap+bet=A\) 自动使 \(bet\in I_N\)。若 \((ap,A)>1\)，则 \(ap\) 被一枚整除 \(A\) 且 \(\gg N^{.073}\) 的素数整除。若 \(b\mid A\)，也必有 \(b\mid ap\)。这些整数的个数为 \(O(N^{1-.073}\log N)\)，每个整数的两侧标签和权重为 \(N^{o(1)}\)。

令 \(\mathfrak M_N\) 为所有 \(q\le N^\delta,\ (h,q)=1\) 的 \(h/q\) 的模 1 距离 \(2N^{-1+\delta}\) 邻域的并，\(\mathfrak m_N\) 为其补集。以下取充分小的绝对 \(\delta>0\)。对这些 \(q\) 和任意 \(I\subset I_N\)，有某个绝对 \(\xi>0\) 使
\[
 \left|\sum_{bet\in I}\sigma(e)(\log b)\,{\rm e}(hbet/q)\right|
       \ll N^{1-\xi}+qN^{(1+.450+.059)/2}\log^{O(1)}N.             \tag{2}
\]
先取 \(\delta<.001\)，则 \(b,e,t\) 的所有素因子均大于 \(q\)。对固定 \(b,e\)，将素数 \(t\) 分入各单位类。GRH 的素数进程公式在每类给误差 \(O(\sqrt{N/(be)}\log^{O(1)}N)\)。Ramanujan 和使连续项的系数等于 \(\mu(q)/\varphi(q)\)，与 \(b,e\) 无关。连续积分是 \((be)^{-1}\int_I dw/\log(w/(be))\)。固定 \(b,w\) 对 \(e\) 分部求和，186 (2) 的每前缀 \(1/e\) 配平使带符号的连续项合计 \(O(N^{1-\xi})\)。误差对 \(b,e\) 求和给 (2) 的第二项。这个证明容许二者原窗口随 \(A\) 改变。[186 的前缀配平](186-matching-prime-and-semiprime-critical-divisors.md)

在 \(\alpha=h/q+\beta\) 上分部求和至多乘 \(1+N|\beta|\)。主弧总长度 \(\ll N^{-1+3\delta}\)，且 \(|F_A|\ll N\log^{O(1)}N\)。缩小 \(\xi\) 至不超过 \(.01\)，再取 \(\delta<\xi/20\)，便对每个原偶数得到
\[
 \int_{\mathfrak M_N}|F_A(\alpha)G_A(\alpha)|\,d\alpha
       \ll N^{1-\xi/2}.                                             \tag{3}
\]

## 移动端点的次弧二阶矩

对 \(\alpha\in\mathfrak m_N\)，Dirichlet 逼近给互素 \(h,q\)，其中 \(N^\delta<q\le N^{1-\delta}\)，\(|\alpha-h/q|\le q^{-2}\)。在 \(a\asymp X,p\asymp Y, XY\asymp N\) 的矩形上，对任意模长至多 1 的两列系数有
\[
 \left|\sum_{a,p}\alpha_a\beta_p\,{\rm e}(\alpha ap)\right|^2
 \ll (XY)^2\log^{O(1)}N
       \left(\frac1X+\frac1Y+\frac1q+\frac{q}{XY}\right).           \tag{4}
\]
对长变量 \(p\) 用 Cauchy 并放宽至所有整数，展开后对短变量差 \(h'\) 求几何级数。所需和为 \(\sum_{1\le h'\le 2X}\min(Y,\|h'\alpha\|^{-1})\ll (X/q+1)(Y+q\log(2q))\)。把 \(h'\) 分成长度至多 \(q/2\) 的段，每段的分数部分两两距至少 \(1/(2q)\)，即得此界。\(X\gg N^{.073},Y\gg N^{.926}\)，故 (4) 给 \(O(N^{1-\delta/2}\log^{O(1)}N)\) 的次弧上界。它容许任意分离的虚移或素数指标。

要对不同 \(A\) 使用 Bessel 不等式，先分离 \(a,b,e,ap\) 的移动区间。各自的整数上、下端用相应半整数和截断 Perron，取实部 \(1/\log(2N)\) 与高度 \(N^{20}\)。所有被比较的整数至多是常数倍的 \(N\)，截断误差连同所有标签仍为负幂小。把 \(a,p\) 先放入与 \(I_N\) 相交的二进乘积盒，保证每盒 \(XY\asymp N\)。全局可保留 \(a,b,e\) 在 \(N\le A\le2N\) 时的并窗口，以及 \(bet\in I_N\)。\(e=rs\) 的比例条件独立于 \(A\)，可直接留在右列。对每组虚移参数 \(\tau\)，所得 \(F_\tau,G_\tau\) 都独立于 \(A\)。端点的 \(A\) 依赖只出现在绝对值有界的积分系数中，所有积分核的绝对质量和盒数共为 \(\log^{O(1)}N\)。

固定虚移参数，由 (4) 控制 \(F_\tau\)。给定整数 \(m\) 的 \(G_\tau\) 系数按 \(bet=m\) 计，绝对值至多为 \(m\) 的除数个数的固定次幂乘 \(\log^{O(1)}N\)。故 \(\int_0^1|G_\tau|^2\ll N\log^{O(1)}N\)。先对不随 \(A\) 变化的 \({\bf1}_{\mathfrak m_N}F_\tau G_\tau\) 用 Bessel，再以 Minkowski 对所有虚移积分，得
\[
 \sum_{N\le A\le2N}
  \left|\int_{\mathfrak m_N} F_A G_A\,{\rm e}(-A\alpha)\,d\alpha\right|^2
               \ll N^{3-\delta}\log^{O(1)}N .                      \tag{5}
\]
在 (5) 中可包含所有整数 \(A\)。绝对值超过 \(N^{1-\delta/8}\) 的整数至多 \(O(N^{1-\delta/2})\)。与逐点的 (3) 及 187 (5) 合并，可取 \(\eta=\delta/8\)，得 (1)。对于其余尚无法逐一排除的偶数，仍需要次弧积分在该指定频率 \(A\) 上是 \(o(A)\)。(5) 没有提供这个逐点界。[187 的双素数与双合数恒等式](187-the-matched-critical-divisors-with-a-prime-complement.md)

## 两种符号在同一批偶数上各有多大

把 \(G_A\) 分成各自取正权的 \(G_A^+,G_A^-\)。在每个指定偶数上，还可计算两套主弧积分。令
\[
 f(w)={\bf1}_{[A/3,2A/3]}(w)\sum_a 1/a,\qquad
 g_\pm(w)={\bf1}_{I_N}(w)
     \sum_{\substack{A^{.449}<b\le A^{.450},\ b\ {\rm prime}\\ e\in{\cal D}_\pm}}
          \frac{\log b}{be\log(w/(be))},\qquad
 {\cal I}_\pm=\int f(w)g_\pm(A-w)\,dw .
\]
在各自支持上 \(f,g_\pm\asymp1\)，且总变差 \(O(1)\)。这些断言分别由素数倒数和、186 (2) 以及 \(\log(w/(be))\asymp\log N\) 得到。因此 \({\cal I}_\pm\asymp A\)，并由 (2) 的连续项证明得 \(|{\cal I}_+-{\cal I}_-|\ll N^{1-\xi}\)。

写 \(\widehat f(\beta)=\int f(w){\rm e}(\beta w)\,dw\)，对 \(g_\pm\) 同理。在每个主弧，把 \(F_A,G_A^\pm\) 分别换成 \(\mu(q)\widehat f(\beta)/\varphi(q),\,\mu(q)\widehat g_\pm(\beta)/\varphi(q)\)。左侧对各 \(a\) 固定后按剩余类数 \(p\)，误差
\(O(qN^{(1+.074)/2}(1+N|\beta|)\log^{O(1)}N)\)。右侧用 (2) 求连续项前的素数定理误差，幂指数为 \((1+.450+.059)/2\)。因此全体主弧积分的替换误差为 \(O(N^{.8})\)，可取上面足够小的 \(\delta\)。各弧互不相交，合计 \(h\) 得 Ramanujan 和 \(c_q(A)\)。两个连续傅里叶变换均为 \(O(N/(1+N|\beta|))\)，将 \(\beta\) 积分补全后由傅里叶反演得 \({\cal I}_\pm\)。补全的尾项及 \(q>N^\delta\) 的尾项合计 \(O(N^{1-\delta/2+o(1)})\)。这里用到
\[
 \sum_{q\ge1}q^{1/2}\frac{\mu(q)^2|c_q(A)|}{\varphi(q)^2}
       \ll N^{o(1)} .
\]
确实，对 \(p\nmid A\) 的 Euler 因子为 \(1+O(p^{-3/2})\)，对 \(p\mid A\) 的全部因子乘积至多是 \(\tau(A)\) 的固定次幂。于是每个偶数上两套主弧各有主项 \(\mathfrak S_2(A){\cal I}_\pm\)，其中
\[
 \mathfrak S_2(A)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
           \prod_{\substack{p\mid A\\p>2}}\frac{p-1}{p-2}.
\]
两积只取素数，这是 \(\sum_q\mu(q)^2c_q(A)/\varphi(q)^2\) 的 Euler 积。(5) 的证明对两个非负族各自成立。除同量级例外外，同一个 \(A\) 上两族各有 \(\asymp A\mathfrak S_2(A)\) 的真素数质量，其差满足 (1)。

对包括例外在内的每个偶数，两族的真素数质量各有上界 \(O(A\mathfrak S_2(A))\)，因而 187 (5) 也给 \(|D_{\rm CC}(A)|\ll A\mathfrak S_2(A)\)。为验证这条逐点上界，在 189 的直线上对两个真素数同时试除至 \(w_0=A^{1/(10000(k_0+1))}\)，其中 \(k_0\ge2\) 为固定整数。自顶至底第 \(j\) 带取偶数阶 \(2(k_0+j)\)，从 \(j=0\) 起计。每侧上筛标签至多 \(w_0^{4k_0+4}=A^{.0004}\)，所以总取整误差仍有固定幂节省。189 的逐带相对误差因子相乘有绝对上界，因为 \(\sum_{j\ge0} C^{2(k_0+j)+1}/(2(k_0+j)+1)!<\infty\)。留下的密度至多 \(O(\mathfrak S_2(A)/\log^2 w_0)\)，与先前的 \(A\log^2(2A)\) 标签预算相乘即得。[189 的仿射直线与局部密度](189-raising-the-least-prime-factors-of-both-composites.md)

这个检验也可在 190 最后一节的双半素数子族内完成。在左边以 \(a\) 作短变量，长列按 \(PP'\) 分组，其平方和至多为该列尺度乘固定对数幂，仍适用 (4) 中对长列的那次 Cauchy。右侧在 (2) 的证明中再固定 \(Q\le N^{.240}\)，对 \(Q'\) 数素数，进程误差中的幂指数变成 \((1+.450+.059+.240)/2<.875\)。其连续项多出 \(\sum_Q1/Q\) 以及分母 \(\log(w/(beQ))\)，对 \(e\) 的同一前缀配平有效。左连续密度由固定 \(a,P\) 后对 \(P'\) 数素数得到，每项为 \((aP)^{-1}\log(w/a)/\log(w/(aP))\)。两边密度在 \([.55N,.65N]\) 上均为正且上下有常数界，总变差有界。在 \(1.16N\le A\le1.24N\) 时两个反射区间相交的长度至少为 \(.06N\)。因此在这个区间内，除至多 \(O(N^{1-\eta})\) 个偶数外，190 保留下来的这两个双半素数子族在同一个 \(A\) 上各有 \(\asymp A\mathfrak S_2(A)\) 的质量，差为 \(O(A^{1-\eta})\)。这里 \(M_{D_v}=M_{D_t}=1\)。这一结论仍保留了 (5) 的例外集精度。[190 的具体素数范围](190-four-factors-in-the-residual-composite-correlation.md)

有限复算核对了 48 个联合 CRT 矩、17,701 个截断 Möbius 恒等式和 699 行缩小窗口的原方程。在 48 个移动窗口上，还用有限域的单位根精确核对了加性傅里叶系数与直接反射求和的符号。[本组复算脚本](check_188_191.py)
