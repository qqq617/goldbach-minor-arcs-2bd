# 用另一枚大素数的取值估计两侧的特征分量

固定 [247 式 (2)](247-reciprocal-phases-of-the-two-sampling-primes.md) 的一个非空块和其素数幂 \(q=\lambda^m\)。写 \(\Phi=\varphi(q),\ Y\asymp A/R,\ X\asymp A/B_1\)。在模 \(q\) 的每个本原特征 \(\psi\) 上，对每个 \(b\) 可选取任意一组模 \(b\) 特征 \(\mathcal X_{b,\psi}\)。定义
\[
 \begin{aligned}
 d_{p,b}^{\mathcal X}(\psi)
   &=\frac1{b-1}\sum_{\chi\in\mathcal X_{b,\psi}}\bar\chi(A)\chi(p)
                 \sum_{pd\in J_A} U_p(d)\chi(d)\psi(d),\\
 D_{p,b}^{\mathcal X}(v)
   &=\frac1{\Phi}\sum_{\psi\ {\rm prim}}\tau(\bar\psi)\psi(v\bar b)
                                            d_{p,b}^{\mathcal X}(\psi).
 \end{aligned}                                                       \tag{1}
\]
在右侧逐个 \(p,\omega\) 选模 \(p\) 的集合 \(\mathcal Y_{p,\omega}\)。定义 \(g_{p,b}^{\mathcal Y}(\omega),H_{p,b}^{\mathcal Y}(v)\)，相应地将 \((b,\chi,p,d,U_p,\psi)\) 换为 \((p,\eta,b,g,W_b,\omega)\)，中央条件为 \(bg\in J_A\)。取所有特征时恰得 247 中的 \(D,H\)。

令
\[
 K_F=\max_b\Phi^{-1}\sum_{\psi\ {\rm prim}}|\mathcal X_{b,\psi}|,
 \qquad K_G=\max_p\Phi^{-1}\sum_{\omega\ {\rm prim}}|\mathcal Y_{p,\omega}|.
\]
在原 Dirichlet GRH 下有
\[
 \boxed{\begin{aligned}
 \frac1\Phi\sum_{p,b}\sum_{v}^{*}|D_{p,b}^{\mathcal X}(v)|^2
       &\ll L^{O(1)}Y(1+R/B_1)K_F,\\
 \frac1\Phi\sum_{p,b}\sum_{v}^{*}|H_{p,b}^{\mathcal Y}(v)|^2
       &\ll L^{O(1)}X(1+B_1/R)K_G .
 \end{aligned}}                                                       \tag{2}
\]
左边可以包括模 \(b\) 的主特征，右边同样可以包括模 \(p\) 的主特征。集合可依赖 \(A\) 和本块。左集合在同一 \(b,\psi\) 上对所有 \(p\) 共用，右集合在同一 \(p,\omega\) 上对所有 \(b\) 共用。

对 (1) 按单位分子 \(v\) 用乘法特征正交，有精确等式
\[
   \Phi^{-1}\sum_v^{*}|D^{\mathcal X}_{p,b}(v)|^2
        =\frac{q}{\Phi^2}\sum_{\psi\ {\rm prim}}|d^{\mathcal X}_{p,b}(\psi)|^2.
                                                                         \tag{3}
\]
固定 \(b,\psi\)，用 245、247 的 Perron 核把 \(U_p\) 的移动端点、中央限制及对数权分离。每个固定积分参数上，内和给只依赖 \(\chi\)（以及固定的 \(b,\psi\) 和积分参数）的系数 \(s_\chi\)，满足 \(|s_\chi|\ll\sqrt Y L^{O(1)}\)。因为 \((b,q)=1\) 且 \(\psi\) 在 \(q\) 上本原，\(\chi\psi\) 总为非主。端点带出的因子只依赖取样的 \(p\)，模长有界。于是
\[
 \sum_{\substack{p\asymp R\\p\ne b}}
   \left|\sum_{\chi\in\mathcal X_{b,\psi}}\bar\chi(A)\chi(p)s_\chi\right|^2
 \ll (1+R/B_1)(b-1)\sum_{\chi\in\mathcal X_{b,\psi}}|s_\chi|^2.       \tag{4}
\]
事实上，模 \(b\) 的每一单位类至多有 \(O(1+R/B_1)\) 个被取样的素数，将这些类补全后再用特征正交即可。这一步保留了不同 \(p\) 上的相位 \(\chi(p)\)。用 Minkowski 积回固定参数，再计入 \((b-1)^{-2}\)，合计 \(b,\psi\) 并用 \(q/\Phi\ll1\)，得 (2) 左式。右式由取样相位 \(\eta(b)\) 得到，右列的 \(e=rs\) 斜边与有序 \(h,u\) 仍按 245 处理。

给定 \(D>0\)，可取固定 \(C_D\) 使每块任意满足
\[
             \max(K_F,K_G)\le\min(R,B_1)L^{-C_D}                     \tag{5}
\]
的集合，都能从 247 式 (2) 两侧同时删除，总误差为 \(O_D(AL^{-D})\)。为证此点，真列将 \(k<N\) 补零到模 \(q\)，对全体加性频率用 Parseval，得到
\[
  \frac1{\Phi}\sum_{p,b}\sum_v^{*}(|D_{p,b}(v)|^2+|H_{p,b}(v)|^2)
                       \le \frac{2q}{\Phi}\sum_{p,b}N .
\]
归一化相位的模为 1，且 \(\sum_{p,b}N\ll A\)。另一方面，
\(Y(1+R/B_1)\min(R,B_1)\ll A\)，右侧对称成立。(2) 使被删列的平方质量只占 \(O(L^{O(1)-C_D}A)\)。写出乘积之差，对两项用 Cauchy，计入二进块数及 \(L^2\) 即得断言。

特别地，给定 \(0<\delta<.4445\)，可把任一侧外层特征的乘法阶 \(\le A^{.4445-\delta}\) 的全部分量删去，误差甚至有固定幂节省。事实上模素数 \(b\) 的特征群是循环群，其中阶 \(\le U\) 的特征数为 \(\sum_{t\mid b-1,\,t\le U}\varphi(t)\le U\tau(b-1)\)。取 \(U=A^{.4445-\delta}\)，由除数界这至多为 \(\min(R,B_1)A^{-\delta/2}\)（充分大的 \(A\)）。模 \(p\) 同理，代入 (2) 后用上述 Cauchy 即得。这里的阶是乘法阶，模素数的非主特征的导子原本就等于该素数。[250 的剩余完整和](250-the-dense-primitive-character-correlation.md)
