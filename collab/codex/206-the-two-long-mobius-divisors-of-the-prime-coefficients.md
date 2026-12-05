# 把零次 Jacobi 和转回两侧真实素数的长 Möbius 除数

取 [203 式 (1)](203-one-factored-modulus-and-odd-local-jacobi-sums.md) 及 [204](204-independent-powers-of-two-in-the-actual-jacobi-sum.md) 的合格模数。为估计没有附加相位的 \({\cal J}_q[1]\)，沿用 [188](188-divisor-tests-on-either-rough-complement.md) 的整数方程 \(av+bet=A\)、全部素数窗口、\(A/3\le av\le2A/3,\ (av,A)=1,\ b\nmid A\) 和原符号 \(\sigma(e)\)。在原 Dirichlet GRH 下，对任意固定 \(B>0\)，令 \(D_v=A^{.4445},\ D_t=A^{.0011}\)。有
\[
 \boxed{\displaystyle
 I(A)=\sum_{av+bet=A}\sigma(e)\frac{\log b}{\log t}
 \sum_{\substack{d\mid v\\d>D_v}}\mu(d)\log(v/d)
 \sum_{\substack{h\mid t\\h>D_t}}\mu(h)\log(t/h)
              +O_B(AL^{-B}).}                                      \tag{1}
\]
因此此整数和与 \({\cal J}_q[1]\) 之差为 \(O_{J,K}(A\ell^{-J})\)，在 205 的归一化双相位窗内也可使用。此处 \(v,t\) 可遍历中央范围内的正整数，除数恰等于截点时属于已经估计的短段。若任一商 \(v/d,t/h\) 为 1，该项的对数为零。

## 同时拆开两个真实系数

按 [191 的主弧及原互素条件](191-the-exceptional-even-shifts-for-the-matched-pair.md)，\(I(A)=\mathcal B(P,P)+O(A^{1-c})\)，其中 \(P(s)={\bf1}_{s\ {\rm prime}}\)，\(c>0\)。在本篇只对这个配对子族使用该等式。可将两处 \(P(s)\) 换成 \(\Lambda(s)/\log s\)。若左商为高次素数幂，母整数数目至多 \(A^{.074+.4635+o(1)}\)。若右商为高次素数幂，则至多 \(A^{.450+.059+.2465+o(1)}\)。这是分别在 \(v\ll A^{.927},\,t\ll A^{.493}\) 内数素数幂，再合计标记所得。中央整数及其反射上的所有其他标签为 \(A^{o(1)}\)。两项费用都有固定幂节省。

对 \(s>1\)，由 \(\log=1*\Lambda\) 及 Möbius 反演，
\[
 \frac{\Lambda(s)}{\log s}=
 \frac1{\log s}\sum_{l\mid s}\mu(l)\log(s/l).
\]
该式按除数任意截取的一段的绝对值至多 \(\tau(s)\)。对短段 \(l\le D\)，将其写成
\[
 H_{\mu{\bf1}_{l\le D}}(s)
       -\frac1{\log s}H_{\mu(l)\log l\,{\bf1}_{l\le D}}(s),
 \qquad H_\lambda(s)=\sum_{l\mid s}\lambda_l.                     \tag{2}
\]
先从左列减去短段，右列用全部 \(\Lambda(t)/\log t\)。再从右列减去短段，左列保留长段。两次的另一列都是 188 允许的固定阶除数有界单变量权，各段也保留 \(\log v\log b\)。对 (2) 第一项直接用 188 式 (1)。

为核对 (2) 第二项的分母，可用 \(1/\log s=\int_0^\infty s^{-z}\,dz\)。在这两个商的支撑上 \(s\ge A^{.49}/4\) 对充分大的 \(A\) 成立。以足够大的 \(C_B\) 截于 \(C_B\ell/L\)，尾项乘回原标签后为 \(O_B(AL^{-B})\)，因为对 \(av\) 及 \(A-av\) 的固定阶移位除数矩至多 \(AL^{O(1)}\)。截取范围内，左侧的 \(v^{-z}=(av)^{-z}a^z\) 是中央区间的单调权乘一个允许的 \(a\) 权。右侧的 \(t^{-z}=(bet)^{-z} b^ze^z\) 把两个模数权分别乘以 \(b^z,e^z\)。大小及所需总变差均为 \(L^{O_B(1)}\)。色散估计用共同中央区间的部分求和，右检验的单位中心仍须对 \(e\) 求差。186 式 (2) 在每个前缀对 \(1/\varphi(e)\) 给固定幂节省，乘单调的 \(e^z\) 后也成立。右短标签 \(h\le D_t\) 小于每个 \(e\) 的最小素因子。故两次除数检验都保有任意固定对数精度。相减即得 (1)。[186 的带互素条件的前缀配平](186-matching-prime-and-semiprime-critical-divisors.md)

## 剩余除数的共同方程

写 \(l_1=ad,\ l_2=beh,\ x=v/d,\ y'=t/h\)。每个非零项满足
\[
       l_1x+l_2y'=A,\qquad (l_1l_2,A)=1,\quad(l_1,l_2)=1,
       \qquad x,y'\ge2.                                           \tag{3}
\]
\((av,A)=1\) 同时给出 \((A-av,A)=1\)。\(l_1,l_2\) 的任何公因子还要整除 \(A\)，故互素。反向使用 (3) 时仍需保留 \((x,A)=1\)，这保证原互素条件。下一篇在 (3) 的同一个整数解上对两处除数合用一次 Poisson 求和。
