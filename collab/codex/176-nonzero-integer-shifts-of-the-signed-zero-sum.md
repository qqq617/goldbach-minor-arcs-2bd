# 原高度窗中所有非零整数偏移的总绝对界

沿用 [175 式 (1)](175-a-high-band-of-ordinary-zeta-zeros-for-the-original-shift.md) 的 Dirichlet GRH、原偶数 \(A\)、\(L=\log(2A)\)、任意固定 \(K>0\)、\(\Delta=L^{-2K-40}\)、两个平滑窗 \(V,W\) 及整数集 \(\mathcal M\)。特别地 \(B=\lfloor A^{111/256}\rfloor,\ C=\lfloor\sqrt A\rfloor,\ A\Delta\le m<A\)，且 \(g(m)=f(A-m)T(m)\) 是原反射权。以下普通 \(\zeta\) 零点按重数计。定义
\[
 Z_V(m,j)=\frac1{\sqrt{mj}}\sum_{A\Delta^2\le\gamma\le16A}
       (m/j)^{-i\gamma} V\!\left(\frac{\gamma}{2\pi m}\right),
 \qquad S_V=\sum_{m\in\mathcal M,\,j\ge1}g(m)W(m/j) Z_V(m,j).
\]
175 的符号约定给出 \(R(A)=-S_V+O_K(AL^{-K})\)。

**定理（逐偶数的非零偏移界）。** 令 \(H=A^{1/4}\)。对 \(W(m/j)\ne0\) 的一对整数 \(m,j\)，查找满足 \(|m-bj|\le3H\) 的素数幂 \(b=p^\nu,\ \nu\ge1\)。这样的 \(b\) 至多一个，因为 \(j\ge A\Delta/C>6H\)。找得到时令 \(r=m-bj\)，以 \(S_r\) 表示该组在 \(S_V\) 中的带符号和。其余行组成 \(\mathcal F\)。对每个固定 \(J>0\) 有
\[
 \sum_{(m,j)\in\mathcal F}|g(m)W(m/j)Z_V(m,j)|\ll_{J,K}A^{-J},
 \qquad
 \boxed{\ \sum_{0<|r|\le3H}|S_r|\ll_K AL^{-K}.\ }                 \tag{1}
\]
对 \(r=0\) 中的**每一行**，若 \(m=bj\)，则
\[
 Z_V(m,j)=-c_V\Lambda(b)+O_{J,K}(A^{-J}),\qquad
 c_V=\int_{\mathbb R}V(x)\,dx=1+O(\Delta).
                                                                    \tag{2}
\]
这些结论在原高度窗内成立，允许给每个非零 \(r\) 整组乘上任意模长至多一的复数。(1) 在每个 \(r\) 内先对 \(m,j\) 作带符号求和。

## 用显式公式检测 \(m-bj\)

约定 \(\widehat V(t)=\int V(x)e^{-2\pi itx}\,dx\)。取固定实偶光滑函数 \(0\le\chi\le1\)，在 \([-1,1]\) 为 1，支撑于 \([-2,2]\)。置 \(a(t)=\chi(t/H)\widehat V(t)\)，令 \(V_H\) 为其 Fourier 逆变换。对任意固定非负整数 \(l,d\) 及任意 \(J\)，有
\[
 \sup_x(1+|x|)^d|\partial_x^l(V_H-V)(x)|\ll_{d,l,J,K}A^{-J}.
\]
事实上 \(\partial_t^k\widehat V(t)\) 是 \(x^kV(x)\) 的 Fourier 变换乘常数，任意阶分部积分仅损失固定对数幂。剪去 \(|t|\ge H\) 后，再对 Fourier 逆变换分部积分即可。\(V_H\) 整解析，在每个固定水平带内沿实轴快速衰减。

令 \(x=m/j\in[B/2,2C]\)，取 \(h(t)=V_H(t/(2\pi m))x^{-it}\)。零点侧可以先用 \(V_H\) 对所有正负高度求和，再换回 \(V\)。由上一界与 \(N(Y)\ll Y\log(2Y)\)，误差为任意固定负幂。原 \(V\) 的实支撑严格落在要求的正高度带内。Guinand–Weil 显式公式中
\[
 \widehat h(\xi)=2\pi m\, a\big(m(\log x+2\pi\xi)\big).
\]
在 \(\xi=0\) 和 \(\xi=(\log b)/(2\pi)\) 处均为零。另一支 \(\xi=-(\log b)/(2\pi)\) 给出素数幂。这里 \(x^{-it}\) 的负号决定余下 Fourier 变换的符号。[Carneiro、Milinovich、Soundararajan，引理 6](https://home.olemiss.edu/~mbmilino/PrimeGaps.pdf#page=16)

再核实显式公式中的两个端点值与 \(\Gamma\) 因子。在 \(z=\pm i/(4\pi m)\) 处把 \(V_H(z)\) 在 0 展开至任意固定阶。在原点的各阶 Taylor 系数 \(V_H^{(k)}(0)\) 均为任意负幂小，因为 \(V\) 在 0 的实邻域恒为零。余项的导数受 \(\int_{|t|\le2H}|t|^k|\widehat V(t)|e^{H/m}\,dt\ll_{k,K} L^{O_{k,K}(1)}\) 控制。故 \(h(\pm i/2)\) 任意负幂小，包括 \(x^{\pm1/2}\) 因子。实积分中的 \(V_H\) 可换回 \(V\)。其支撑上 \(t\gg A\Delta^2\)，Stirling 公式给出 \(\Re(\Gamma'/\Gamma)(1/4+it/2)=O(L)\) 且第 \(k\ge1\) 阶导数为 \(O_k(t^{-k})\)。对相位 \(e^{-it\log x}\) 反复分部积分，得到任意负幂。以上误差均对所用 \(m,j\) 一致。

除以 \(\sqrt{mj}\) 后，剩下的精确归一化为
\[
 Z_V(m,j)=-
 \sum_{b=p^\nu}\Lambda(b)\sqrt{\frac m{bj}}\,
       a\!\left(m\log\frac m{bj}\right)+O_{J,K}(A^{-J}).           \tag{3}
\]
由 \(a\) 的支撑，有贡献必须满足 \(|m-bj|\le3H\)。原行数至多 \(A^2\)，且 \(|g(m)|\le A^{o(1)}\)，把 \(J\) 加大即得 (1) 的第一界。当 \(m=bj\) 时，唯一项的根号为 1，\(a(0)=c_V\)，得到 (2)。整数 \(m/j\) 若非素数幂，该行属于 \(\mathcal F\)。

## 在原整数反射上估计所有 \(r\ne0\)

写 \(\alpha_r=a(r)\)，\(D(r)=\sum_{m\in\mathcal M}g(m)\sum_{b\mid m-r}\Lambda(b)W(b)\)。在 \(|r|\le3H\) 中 \(m-r>0\)，且
\[
 m\log\frac m{m-r}=r+O(r^2/m),\quad
 \sqrt{\frac m{m-r}}=1+O(|r|/m),\quad
 |W(m/j)-W(b)|\ll_K \Delta^{-1}|r|/m .
\]
最后一式由对数导数界给出，适用于窗的两端。由于 \(\|a'\|_\infty\ll1\)，可以将 (3) 的 Fourier 系数换成 \(\alpha_r\)。反向从 \(b\mid m-r\) 取 \(j=(m-r)/b\)，\(W(b)\ne0\) 时必有 \(m/j\in[B/2,2C]\)，因此也包括 \(W(m/j)=0\) 的过渡行。对每个 \(m,r\) 使用 \(\sum_{b\mid m-r}\Lambda(b)=\log(m-r)\)，再用 \(\sum |g(m)|\ll A L^{17/2}\)，得
\[
 \sum_{|r|\le3H}|S_r+\alpha_rD(r)|
       \ll_K H^3 L^{O_K(1)}\ll_K A^{3/4}L^{O_K(1)}.               \tag{4}
\]

在模 1 上将 \(V\) 与常数 1 比较。过渡区长度至多 \(2\Delta\)，故 Parseval 给
\(\sum_{r\ne0}|\alpha_r|^2\le2\Delta\)。对非零整数 \(r\)，还可取
\[
 |\alpha_r|\ll\min(\Delta,\Delta^{-1}/r^2),\qquad
 \sum_{r\in\mathbb Z}|\alpha_r|\ll1.                               \tag{5}
\]
第一界分别用常数的非零 Fourier 系数为零和 \(\|V''\|_1\ll\Delta^{-1}\)。窗内高次幂的贡献对每个 \(r\) 的绝对值至多 \(A^{1+o(1)}B^{-1/2}\)。事实上每个这样的 \(b\) 有 \(O(A/b)\) 个 \(m\equiv r\bmod b\)，在 \([P,2P]\) 的高次幂至多 \(O(\sqrt P L)\) 个。用 (5) 对 \(r\) 求和仍有固定幂节省。

只保留素数，以 \(a_b=W(b)\log b/b\) 和 \(G=\sum_{m\in\mathcal M}g(m)\) 记相应
\(D_{\rm pr}(r)=D^\circ(r)+G\sum_b a_b\)。这里
\[
 D^\circ(r)=\sum_b a_b\sum_{u=1}^{b-1}
             e^{-2\pi iru/b}\sum_{m\in\mathcal M}g(m)e^{2\pi imu/b}.
\]
在 \(-3H\le r\le3H\) 的整数行上，各相位向量的 Gram 矩阵恰为
\[
 \left(\sum_b b a_b^2\right)I-\left(\sum_b a_b^2\right)\mathbf1\mathbf1^* .
\]
因为 \(6H<B\)，两个不同 \(r\) 模每个 \(b\) 都不同。第一系数至多 \(O(L^3)\)。不同的 \(u/b\) 相距至少 \(C^{-2}\)，加性大筛和 \(\sum|g(m)|^2\ll AL^{17}\) 给其内 Fourier 和的平方和 \(O(A^2 L^{17})\)。于是
\[
 \sum_{|r|\le3H}|D^\circ(r)|^2\ll A^2L^{20},\qquad
 \sum_{0<|r|\le3H}|\alpha_rD^\circ(r)|\ll A L^{10}\sqrt\Delta .
\]
此处共用同一 \(g\)，保留了实际的 \(A-m\)。[172 的原权除数矩及加性大筛](172-prime-grid-large-sieve-and-farey-coordinates.md) · [173 的平移表示](173-exceptional-translations-of-the-prime-window-at-fixed-A.md)

对常数部分，在所有 \(0<m<A\) 上展开 \(T(m)=-\sum_{e\mid m,e\le U}\mu(e)\)，用 [052 式 (2)](052-two-prime-divisor-weights.md) 对 \(e\le U\) 取得任意对数节省。截去 \(A-m\le A^{7/8}\) 的代价为 \(A^{7/8+o(1)}\)，截去 \(m<A\Delta\) 的代价由同一二阶矩给出 \(O(AL^{17/2}\sqrt\Delta)\)。故 \(|G|\ll_K AL^{-K-5}\)。结合 \(\sum_b a_b\ll L^2\)、(4)、(5) 和 \(\Delta=L^{-2K-40}\)，证明 (1)。

因此原来的 \(S_V\) 中，所有 \(m/j\) 不是真素数的项合计为 \(O_K(AL^{-K})\)。余下精确素数行及其同号绝对质量见 [177 的对角项估计](177-the-exact-prime-ratios-and-a-double-zero-height-window.md)。
