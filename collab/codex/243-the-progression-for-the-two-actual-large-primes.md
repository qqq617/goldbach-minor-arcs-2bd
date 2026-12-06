# 同时留下左端的 \(p\) 和右端的 \(b\)

固定 [242 式 (4)](242-the-left-hit-rates-at-the-same-least-prime.md) 的充分大偶数 \(A\)，沿用 Dirichlet GRH。记该式右边的显式和为 \(\mathcal H(A)=\sum_i R_i(h_i^+-h_i^-)\)。取 \(L=\log(2A),\ \ell=\log L,\ \Delta=\ell^{-J-6}\)，用 \(D_A=A\ell^{-J}+AL^{1-B}+AL^{2-C}\) 表示 239 的误差。下文 \(J>0,\ B>J+6,\ C>3\) 固定。目标是逐偶数估计 \(\mathcal H(A)\)。

用 [241 式 (3)](241-matching-the-markers-with-a-common-right-cofactor.md) 还原真实整数行。左商的两枚素数仍按 \(p<P,\ P/p>A^\Delta\) 排列。现在把 \(p,b\) 都作为外层素数，先保留
\[
 A^{.4445}<p\le \sqrt{2A^{.927}/3},\qquad
 A^{.449}<b\le A^{.450},\qquad (pb,A)=1,\quad p\ne b .
\]
确实 \(apP\in J_A=[A/3,2A/3]\)，\(a>A^{.073}\)。相等的 \(p,b\) 必整除 \(A\)，原系数为零。写两份余因子为
\[
        d=aP,\qquad g=ehu,\qquad p d+b g=A .                       \tag{1}
\]
其中 \(A^{.073}<a\le A^{.074}\) 是素数，\(e\) 取真实的两族。保留原 \(I\)、右因子比例和互素条件。令 \(g_0\) 为 \([A/(3b),2A/(3b)]\) 中满足 \(g\equiv A\bar b\bmod p\) 的最小整数，\(d_0=(A-bg_0)/p\)。该闭区间中所有这样的整数恰为
\[
      g_k=g_0+pk,\quad d_k=d_0-bk,\quad 0\le k<N=N_{p,b},
      \qquad N=\frac{A}{3pb}+O(1)\gg A^{.0865}.                    \tag{2}
\]
中央条件同时适用于两侧。这个长度对包括例外偶数在内的每个 \(A\) 成立。

定义两个无量纲权
\[
 \begin{split}
 U_p(d)&={\bf1}_{(d,A)=1}\!
     \sum_{\substack{aP=d,\ a,P\ {\rm prime}\\
                 A^{.073}<a\le A^{.074},\ P>pA^\Delta}}
                          \frac{\log(pP)}{L},\\
 W_b(g)&=\frac{\log b}{L}{\bf1}_{(g,A)=1}
             \sum_{et=g}\sigma(e)Y_I(t).
 \end{split}
\]
\(Y_I(t)\) 沿用 241 的有序素数权及两因子的比例截断。两族均满足 \(A^{.058}<e\le A^{.059}\)。正标记 \(e\) 是素数，负标记 \(e=rs\) 满足 \(\gamma<\log r/\log e\le 2/5,\ \gamma=2/(2+3\exp(1))\)。对中央范围内的 \(g\)，标记正好是所有不超过 \(A^{.059}\) 的素因子之积，故 \(|W_b(g)|\le1\)。对合格的 \(d\)，素数 \(a\) 由大小唯一确定，故 \(0\le U_p(d)\le1\)。令 \(F_{p,b}(k)=U_p(d_k),\ G_{p,b}(k)=W_b(g_k)\)。对任意固定 \(D>0\)，242 式 (4) 与 241 的还原给出
\[
    \mathcal H(A)=L^2\sum_{p,b}\sum_{k=0}^{N_{p,b}-1}
                   F_{p,b}(k)G_{p,b}(k)+O_D(D_A+AL^{-D}).          \tag{3}
\]
该还原用于总差。式 (3) 中每次命中同时保持了真实的 \(p,P,b,h,u,a,e\) 和两份对数权。

在复算脚本缩小的素数窗内，取 \(A=134217760,\ (p,b)=(239,197)\)。同一条进程有 \(g_0=227206,\ d_0=374302,\ N=950\)。在 \(k=765\) 处，\(d=11\cdot20327,\ g=137\cdot41\cdot73\)，正标记是 137。在 \(k=819\) 处，\(d=17\cdot12527,\ g=(7\cdot23)\cdot37\cdot71\)，负标记是 \(7\cdot23\)。两项均满足 \(239d+197g=A\)，并使用相同的两枚外层素数。[有限复算](check_243_246.py)

## 两枚外层素数相近时的真实命中

对上述素数对的任意子集 \(\mathcal S\)，两个符号的命中质量**相加**满足
\[
 L^2\sum_{(p,b)\in\mathcal S}\sum_{k<N}|F_{p,b}(k)G_{p,b}(k)|
 \ll A\,\frac{A}{\varphi(A)}\sum_{(p,b)\in\mathcal S}\frac1{pb}
                                     + A^{.916}.                    \tag{4}
\]
事实上命中时 \(d_k,g_k\) 的全部素因子都大于 \(A^{.011}\)。在长 \(N\) 的 \(k\) 区间使用 [228 的分带上筛](228-four-linear-forms-at-a-short-single-hit-displacement.md)，筛到固定小幂 \(A^\zeta\)，总模数预算 \(A^{.001}\)。对 \(7\le l\le A^\zeta\) 的素数，\(p,b\) 均为单位，两线性式各禁一个根。由 (1) 两根重合恰当 \(l\mid A\)。故乘积至多 \(O((A/\varphi(A))/L^2)\)，各对的 CRT 取整误差 \(O(A^{.001+o(1)})\)。乘回 \(L^2\)，用 \(\#\{(p,b)\}\ll A^{.4635+.450}\) 即得 (4)。

特别地，可以从 (3) 删去 \(|\log(p/b)|\le L/\ell^{J+2}\) 的全部真实命中，费用 \(O_J(A\ell^{-J})\)。对每个 \(b\)，这个窗的素数倒数和为 \(O(\ell^{-J-2}+L^{-1})\)，由素数定理分部求和即得，再用 \(\sum_b1/b\ll1,\ A/\varphi(A)\ll\ell\)。[244](244-sampling-the-right-semiprime-with-both-large-primes-fixed.md) 对全部 \(p,b\) 保留真实的 \(hu\)，[245](245-rational-frequencies-on-the-joint-prime-progression.md) 则直接估计 (3) 内的频率成分。
