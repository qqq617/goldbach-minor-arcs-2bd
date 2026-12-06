# 临界素数与双素数之差在倒数相位下的统一估计

取 [186](186-matching-prime-and-semiprime-critical-divisors.md) 的两个原族及 \(\sigma(e)\)，其中 \(A^{.058}<e\le A^{.059}\)，沿用 Dirichlet GRH。存在绝对常数 \(\delta>0\)，使得对任一子区间 \(I\) 和下列参数一致有
\[
 \left|\sum_{\substack{e\in I,\ e\equiv a_0\bmod q\\ \gcd(e,V)=1}}
      \frac{\sigma(e)}{e}\,{\rm e}(t/e)\right|\ll_C A^{-\delta},
 \quad q\le A^{.001},\quad (a_0,q)=1,\quad V\le A^C,\quad |t|\le A^2 . \tag{1}
\]
这里 \(t\) 可为实数。求和中的 \(e\) 只取上述两族。它们的所有素因子都大于 \(A^{.01}\)。删去整除 \(V\) 的素数及含这些素因子的双素数，每个被禁素因子付 \(1/p\)，另一因子的调和和至多 \(O(\log A)\)，全部调和质量至多 \(A^{-.01+o(1)}\)。以下可先取 \(V=1\)。

将 \(e\) 分到 \(E<e\le2E\)，置 \(F=|t|/E\)。先处理 \(t=0\)。用模 \(q\) 的特征正交。主特征的带符号前缀由 186 式 (2) 的 \(1/e\) 版本控制，且 \(q\) 小于各标记素因子。非主特征上，对素数族用 [127 式 (3)](127-square-root-bounds-for-every-multiplicative-character.md)。对双素数 \(e=rs,\ r<s\)，固定较小 \(r\) 后 \(s\) 在一个区间，且 \(s\ge E^{.6}\)。在 \(r\asymp R,s\asymp S\) 的小盒内，只对 \(s\) 用同一 GRH 界，除以 \(E\) 后为 \(O(A^\epsilon/\sqrt S)\)。区间的开闭端点均可保留。这对每个前缀给一致的 \(O(A^{-\xi})\)，其中 \(\xi>0\) 固定。因 \({\rm e}(t/e)\) 在一盒上的总变差为 \(O(F)\)，当 \(F\le A^{\xi/2}\) 时 (1) 随即成立。

## 快相位的整数和

以下 \(A^{\xi/2}<F\ll A^2\)。若 \(x=x_0+q'j\asymp X\)，在所用的一整块上 \(J=X/q'\ge A^\eta\)，并且 \(A^\kappa\le |z|/X\le A^2\)，则线性进程中任一子区间满足
\[
             \left|\sum_j {\rm e}(z/(x_0+q'j))\right|
                    \ll_{\eta,\kappa} J A^{-c(\eta,\kappa)}.       \tag{2}
\]
确实，固定整数 \(m\ge3\) 使 \(m\eta>3\)。相位的 \(m\) 阶导数绝对值在固定倍数内等于 \(\lambda_m=(|z|/X)J^{-m}\)，换符号可使导数为正。短于 \(J A^{-\epsilon_0}\) 的子区间平凡处理。其余区间长度 \(H\) 满足 \(\lambda_m H^m\gg A^{\kappa-m\epsilon_0}\)，同时 \(\lambda_m\ll A^{-1}\) 且 \(H\gg A^{\eta-\epsilon_0}\)。取 \(\epsilon_0<\min(\eta/2,\kappa/(2m))\)。高阶导数检验中相对上界的三项分别是 \(H^{-2/2^m}\)、\(\lambda_m^{1/(2^m-2)}\)、\((\lambda_m H^m)^{-2/2^m}\) 的固定倍数，均有幂节省。[Arias de Reyna，\(m\) 阶导数检验](https://arxiv.org/pdf/2407.02094#page=1)

还有一个双线性版本。设 \(X Y\asymp E,\ X,Y\ge A^{\eta}\)，两列系数是固定阶除数有界列，容许固定对数幂。相位为 \({\rm e}(t/(xy))\)，容许 \(xy\in I\) 及双素数族的原比例区间。在 \(x\) 上用 Cauchy 并展开 \(y_1,y_2\)。相距小于 \(Y A^{-\xi/4}\) 的对至多有 \(O(Y^2 A^{-\xi/4}+Y)\) 个，含对角。其余对在 \(x\) 上的相位为 \({\rm e}(z/x)\)，其中 \(|z|/X\asymp F|y_1-y_2|/Y\gg A^{\xi/4}\)。用 (2) 的 \(q'=1\) 版本，略缩小 \(\kappa\) 以吸收常数。原比例及端点条件对每个固定 \(y_i\) 都只截取 \(x\) 的区间，两者交集仍是区间。用任意小幂支付除数权，开平方后该双线性和为 \(O(E A^{-c'})\)，\(c'>0\)。乘法特征可各自归入两列。此估计已经处理双素数族。

## 素数族的快相位

对素数族先加 \(\log p\) 权。素数幂的改动是 \(O(E^{1/2}\log^{O(1)} A)\)。令 \(U=V_1=E^{1/4}\)，用 Dirichlet 卷积恒等式
\[
 \Lambda=\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V_1}*1
                  +\Lambda_{\le V_1}+(\mu_{>U}*1)*\Lambda_{>V_1}.
\]
这是 \(\log=1*\Lambda,\ \mu*1=\varepsilon\) 的直接推论。前两项固定短乘积 \(m'\le U V_1\)，余下整数变量 \(x\asymp E/m'\gg E^{1/2}\) 只带 \(1\) 或 \(\log x\)。在一个非主或主特征上，将 \(x\) 按模 \(q\le A^{.001}\) 分类后用 (2)，进程尺度 \(X/q\gg A^{.027}\)。对各类合计，再对短乘积用调和除数界。由部分求和可保留 \(\log x\)。\(\Lambda_{\le V_1}\) 在这一盒为空。末项的两个变量都大于 \(E^{1/4}\)，由上一段的双线性界处理。[Vaughan 恒等式的 Type I、Type II 分解](https://www.degruyterbrill.com/document/doi/10.1515/9781400845934.25/html)

这样在快相位范围，每个特征的两族各自都有固定幂节省。模 \(q\) 的特征正交有 \(1/\varphi(q)\) 的归一化。最后对 \(1/e\) 及素数族的 \(1/\log e\) 部分求和，全部子区间的估计一致。将各处的固定幂余量略缩小以支付二进段，得到 (1)。
