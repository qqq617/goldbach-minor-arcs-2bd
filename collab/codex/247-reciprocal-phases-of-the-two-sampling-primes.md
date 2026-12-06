# 在共同分母上对不同素数对的倒数相位求和

沿用 [246 式 (4)](246-the-remaining-joint-prime-frequencies.md) 的 Dirichlet GRH、真实权 \(U_p(d),W_b(g)\) 和傅里叶正号约定。记该式右边显式的窗外和（含 \(L^2\)）为 \(S_{\rm out}(A)\)。目标是在每个充分大的偶数 \(A\) 上得到 \(S_{\rm out}(A)=o(A)\)。以下所有求和只用这个 \(A\)，包括它属于例外集的情形。

## 让不同素数对使用完全相同的分子

按 \(R<p\le2R,\ B_1<b\le2B_1\) 分二进块，始终交上 243 的原素数窗口，保留 \((pb,A)=1,\ p\ne b\)。写 \(T=A/(RB_1)\)，\(N_{p,b}\asymp T\)。取最小的不整除 \(A\) 的奇素数 \(\lambda\)。由 \(\sum_{r\le 2L,\ r\ {\rm prime}}\log r\sim 2L\)，有 \(\lambda\le2L\)，其中 \(L=\log(2A)\)。每个非空块取最小的 \(q=\lambda^m,\ m\ge2\)，使 \(q/\lambda\ge\max_{p,b}N_{p,b}\)。于是
\[
       T\ll q\ll T L^2,\qquad (q,Apb)=1 .
\]
两列全部非零整数 \(d,g\) 也与 \(q\) 互素，因为其最小素因子均大于 \(A^{.011}\)。以 \({\rm e}_q(x)=\exp(2\pi i x/q)\)，上横线用于模逆或复共轭，依对象区分。对 \(|j|<\max N_{p,b}\)，直接从所有分子减去 \(\lambda\) 的倍数得
\[
  \frac{c_q(j)}{\varphi(q)}
  =\frac{q{\bf1}_{q\mid j}-(q/\lambda){\bf1}_{q/\lambda\mid j}}{\varphi(q)}
  ={\bf1}_{j=0}.                                                     \tag{1}
\]
这里 \(j=k_G-k_F=(pd+bg-A)/(pb)\)，\(k_F,k_G\) 分别在原行的 \(0,\dots,N_{p,b}-1\) 内。定义
\[
 \begin{aligned}
 D_{p,b}(v)&=\sum_{\substack{pd\in J_A\\d\equiv A\bar p\bmod b}}
                         U_p(d){\rm e}_q(v\bar b d),\\
 H_{p,b}(v)&=\sum_{\substack{bg\in J_A\\g\equiv A\bar b\bmod p}}
                         W_b(g){\rm e}_q(v\bar p g).
 \end{aligned}
\]
由 (1) 和 246 已估去的窗，对于某个固定 \(c>0\)，
\[
 \boxed{\displaystyle
 S_{\rm out}(A)=L^2\operatorname{Re}\sum_{\rm 块}\frac1{\varphi(q)}
  \sum_{v\bmod q}^{*}\sum_{p,b}{\rm e}_q(-vA\overline{pb})\,
                       D_{p,b}(v)H_{p,b}(v)+O(A^{1-c}).}            \tag{2}
\]
星号表示单位类。式 (1) 先精确重构整行的内积，再用 246 式 (1)、245 式 (3) 扣回原窗。这个换网格只用于总和。相位的符号来自 \(p d_0+b g_0=A\)。在原 \(h/N\) 上也可直接展开乘积，任一对 \(k_F,k_G\) 的相位为 \({\rm e}((h/N)(pd+bg-A)/(pb))\)，在每个真实命中处都等于 1。

## 两个主特征和两个二次特征的贡献

将 \(d\bmod b,\ g\bmod p\) 的取样条件展开为 Dirichlet 特征。对奇素数 \(t\)，令 \(\xi_t\) 同时选作各模数的主特征，或同时选作 Legendre 符号。记 \(D^\xi,H^\xi\) 为只取 \(\xi_b,\xi_p\) 的相应分量。例如
\[
 D^\xi_{p,b}(v)=\frac{\overline{\xi_b(A)}\xi_b(p)}{b-1}
        \sum_{pd\in J_A}U_p(d)\xi_b(d){\rm e}_q(v\bar b d).
\]
右列有外因子 \(\overline{\xi_p(A)}\xi_p(b)/(p-1)\)。对这两种选择各自有
\[
 \boxed{\displaystyle
 L^2\sum_{\rm 块}\frac1{\varphi(q)}\sum_{v\bmod q}^{*}
     \left|\sum_{p,b}{\rm e}_q(-vA\overline{pb})
                       D^\xi_{p,b}(v)H^\xi_{p,b}(v)\right|
     \ll A^{.607}.}                                                   \tag{3}
\]
绝对值在不同的真实素数对相加之后取。二次情形中，\(\xi_b(p)\xi_p(b)=(-1)^{((p-1)/2)((b-1)/2)}\)。分开 \(p,b\bmod4\) 即可把它取出。其余 \(\xi_b(A),\xi_p(A)\) 各只依赖一枚素数。

下面给出 (3) 的量化。对任意有界的独立系数 \(u_p,w_b\)，因 \(q\ll\min(R,B_1)\) 且 \(vA\) 是单位，
\[
 \left|\sum_{p,b}{\rm e}_q(-vA\bar p\bar b)u_p w_b\right|
   \ll \frac{RB_1}{\sqrt q}\|u\|_\infty\|w\|_\infty .               \tag{4}
\]
按 \(x=\bar p,\ y=\bar b\bmod q\) 合并权。矩阵 \(({\rm e}_q(-vAxy))_{x,y\bmod q}\) 的算子范数为 \(\sqrt q\)，由加性正交即得。每类整数分别至多 \(1+O(R/q),1+O(B_1/q)\) 个。合并权的平方和至多为 \(O(R(1+R/q))\|u\|_\infty^2\) 及其 \(B_1\) 版本，给出 (4)。若原窗口重叠，先算矩形，再扣 \(p=b\) 的项，至多另费 \(O(\min(R,B_1))\|u\|_\infty\|w\|_\infty\)。

为在真权上使用 (4)，置 \(Y\asymp A/R,\ X\asymp A/B_1\)。将 \(pd,bg\in J_A\) 的整数端点以及 \(P>pA^\Delta\) 用 [245 的半整数 Perron 分离](245-rational-frequencies-on-the-joint-prime-progression.md)，把 \(\log(pP)\) 拆开。具体可将 \(d,g,P\) 的每个移动前缀写在相邻整数中点，外因子只依赖 \(p\) 或 \(b\)，在实部 \(1/L\) 上模长有界。分二进盒、积分核的总费用为 \(L^{O(1)}\)，多项式高度可使截断总误差小于 \(A^{-10}\)。在固定积分参数后，左内列只依赖 \(b\)，右内列只依赖 \(p\)。对模 \(q\) 的单位 \(x\) 用
\[
 {\rm e}_q(x)=\varphi(q)^{-1}\sum_{\psi\bmod q}\tau(\bar\psi)\psi(x),
 \qquad \tau(\psi)=\sum_{w\bmod q}^{*}\psi(w){\rm e}_q(w).
\]
\(m\ge2\) 时，非本原特征的 Gauss 和按 \(w\bmod q/\lambda\) 分组即为零，本原者的模长为 \(\sqrt q\)。因此 \(\xi_b\psi\) 和 \(\xi_p\psi\) 均非主。245 的素数槽扭转界分别给 \(O(\sqrt Y L^{O(1)})\) 和 \(O(\sqrt X L^{O(1)})\)，保留 \(e\) 的两种符号、原 \(I\) 和比例端点。该证法只需模数与虚移高度为 \(A^{O(1)}\)，这里 \(bq,pq<A\)。于是带加性相位的两内列分别为 \(O(\sqrt{qY}L^{O(1)})\) 和 \(O(\sqrt{qX}L^{O(1)})\)。[184 的硬区间扭转界](184-compensating-the-prime-rows-at-the-original-even-shift.md) · [Helfgott 的显式公式，§4](https://arxiv.org/abs/1305.2897)

在 (4) 中计入 \((p-1)^{-1},(b-1)^{-1}\)，每个固定 \(v\) 的界为 \(L^{O(1)}\sqrt{qXY}\)。由 \(RB_1\gg A^{.4445+.449}\) 及 \(q\ll TL^2\)，此量至多为 \(A^{.6065}L^{O(1)}\)。对分子取均值并合计诸块即得 (3)。一般特征还留有 \(\chi_b(p)\eta_p(b)\)，可以按实际取样的剩余类估计其二次矩。[249 的特征分量](249-sampling-characters-across-the-actual-prime-pairs.md)
