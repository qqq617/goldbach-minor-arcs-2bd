# 把固定偶数的整个余项写成普通 ζ 函数高零点上的一个混合矩

固定充分大的原偶数 \(A\) 及精度 \(K>0\)。沿用 172 的 \(B,C,I,f,T,L\) 和先前规约的 Dirichlet GRH。下式中出现的零点均属于普通 Riemann \(\zeta\) 函数，按重数计。记
\[
 D=2K+40,\quad \Delta=L^{-D},\quad
 {\cal M}=\{m=A-n:n\in I\cap\mathbb Z,\ m\ge A\Delta\},\qquad
 g(m)=f(A-m)T(m).
\]
取 \(0\le W,V\le1\) 为实光滑函数。\(W(y)\) 支撑在 \([B,C]\) 内，在 \([B(1+\Delta),C(1-\Delta)]\) 等于 1；\(V(x)\) 支撑在 \([\Delta/2,1-\Delta/2]\)，在 \([\Delta,1-\Delta]\) 等于 1。取平坦的光滑过渡使各阶 \((y\partial_y)^jW\)、\(V^{(j)}\) 均为 \(O_j(\Delta^{-j})\)。对每个正零点高度 \(\gamma\) 取共轭零点 \(\rho=1/2-i\gamma\)。有
\[
 \boxed{\quad R(A)=
 -\sum_{A\Delta^2\le\gamma\le16A}
 \sum_{m\in{\cal M}} g(m)\,m^{-1/2-i\gamma}
       V\!\left(\frac{\gamma}{2\pi m}\right)
       \sum_{j\ge1}j^{-1/2+i\gamma}W(m/j)
       +O_K(AL^{-K}).\quad}                                          \tag{1}
\]
内多项式只取 \(m/C\le j\le m/B\)。外侧 \(g(m)\) 保留实际的反射 \(f(A-m)\)。另一种等价写法是把 (1) 对零点的求和测度减去 \((2\pi)^{-1}\log(\gamma/2\pi)\,d\gamma\)，误差仍可取同一精度。下面给出严格转移。[172 的素数频率表示](172-prime-grid-large-sieve-and-farey-coordinates.md) · [173 式 (1) 的完整小因子选择](173-exceptional-translations-of-the-prime-window-at-fixed-A.md)

## 从真素数到光滑的 von Mangoldt 和

从 173 (1) 的 \(j=0\) 出发。在原整数表示中，右侧中心化素数标记绝对值 \(O(L^2)\)：整除 \(m>0\) 的素数对数总和至多 \(\log m\)，常数部分用调和和。又有 \(\sum_{n\in I}|g(A-n)|^2\ll A L^{17}\)，见 172 (5) 证明中的除数矩。因此先截去 \(m<A\Delta\) 的总量为 \(O(AL^{21/2}\sqrt{\Delta})\)。

在素数频率表示中乘 \(W(b)V(u/b)\)。靠近模数两端的加权频率平方质量至多 \(O(L^2(\Delta+1/B))\)，在每个 \(b\) 的分子两端则总共至多 \(O(L^3\Delta+L^2/B)\)。第一式按端窗的整数个数估计 \(\sum_b(\log b)^2/b\)，第二式用每个 \(b\) 至多 \(2\Delta b+2\) 个边缘分子。172 (5) 的证明同样适用于附加 \(m\ge A\Delta\) 的非零系数。Cauchy 因此以 \(O_K(AL^{-K})\) 支付两种过渡。

可以把 \(\log p\) 的素数和换成所有正整数上的 \(\Lambda(b)\)。对于 \(b=p^v,\ v\ge2,\ 1\le u<b\)，\(u/b\) 的既约分母仍是 \(p\) 的正次幂，故每个既约频率最多重复 \(O(L)\) 次。不同频率的间隔至少 \(1/C^2\)。在附加的素数幂上，\(\sum_{b,u}|\sum_{m\in{\cal M}}g(m)\mathrm e(-mu/b)|^2\ll A^2 L^{18}\)，由加性大筛即得。另一方面
\[
 \sum_{\substack{B<b\le C\\ b=p^v,\ v\ge2}}(\log p)^2/b
          \ll L^{O(1)} B^{-1/2},
\]
因为每个 \(P<b\le2P\) 有 \(O(\sqrt P L)\) 个这样的幂。Cauchy 给出 \(O(A B^{-1/4}L^{O(1)})\) 的总费用。到此，余项等于
\[
 \sum_{m\in{\cal M}}g(m)\sum_{u\ge1}\sum_{b\ge1}\Lambda(b)w_{m,u}(b)
       +O_K(AL^{-K}),\qquad
 w_{m,u}(y)=W(y)V(u/y)\,\mathrm e(-mu/y)/y .                         \tag{2}
\]

## 显式公式与零点高度

记 \(\widehat w(s)=\int_0^\infty w(y)y^{s-1}dy\)。对光滑紧支撑在 \(y>1\) 的 \(w\)，
\[
 \sum_b\Lambda(b)w(b)=\widehat w(1)-\sum_{\rho}\widehat w(\rho)
                                  -\sum_{r\ge1}\widehat w(-2r).       \tag{3}
\]
这由 von Mangoldt 的显式公式对 \(w\) 分部积分得到，也可对 \(-\zeta'/\zeta\) 作 Mellin 位移；\(\widehat w\) 在竖线上快速衰减。只需经典零点计数 \(N(T)\ll T\log(2T)\)。[von Mangoldt 显式公式的推导](https://www2.math.uu.se/~ast10761/analtalt08/www_notes.pdf#page=200) · [零点计数及显式公式](https://www.math.ovgu.de/math_media/Medien/Institute/IAN/Kunik/Publikationen/prime2019.pdf#page=23)

令 \(t=\log y,\ s=\sigma+i\tau\)。对 \(0\le\sigma\le1\)，振荡相位与一阶导数分别为
\[
 \tau t-2\pi mu\,e^{-t},\qquad \tau+2\pi mu/y .
\]
在振幅支撑上有 \(\pi A\Delta^2\le2\pi mu/y\le2\pi A\)。当 \(\tau\notin[-16A,-A\Delta^2]\)，导数模长一致 \(\gg |\tau|+mu/y\)。二阶及更高阶导数为 \(O_j(mu/y)\)。以相位导数作分母反复分部积分，振幅各阶导数至多损失 \(L^{O_{j,K}(1)}\)，积分段的长度 \(O(L)\)。故对每个 \(N\) 其变换为
\[
 \ll_{N,K} L^{O_{N,K}(1)}(A\Delta^2+|\tau|)^{-N}
\]
（若支撑为空则为零）。这也适用于极点项 \(\widehat w(1)\)。所有 \(m\le A,\ u\le C\) 求和及零点计数仅损固定幂，所以这些项合计可取任意固定负幂。平凡零点直接绝对估计，其总量
\(\ll A^{1+o(1)} C B^{-3} L\)，亦有固定幂节省。这就把 (2) 只留在 (1) 的高度窗口上。

## 对分子作一次 Poisson 求和

取 Fourier 变换 \(\widehat V(v)=\int_{\mathbb R}V(x)\mathrm e(-vx)dx\)。对带中 \(\rho=1/2-i\gamma\) 有精确恒等式
\[
 \sum_{u\ge1}\widehat w_{m,u}(\rho)
       =\sum_{j\in\mathbb Z}\int_0^\infty W(y)y^{\rho-1}
                                  \widehat V(m-jy)\,dy .              \tag{4}
\]
因为 \(V\) 支撑在正半轴上，补全 \(u\in\mathbb Z\) 后 Poisson 公式的外因子正是 \(y\)。它和 (2) 的 \(1/y\) 相消。

给出从 (4) 到 (1) 的全族误差。各阶 \(|\widehat V(v)|\ll_{N,K} L^{O_{N,K}(1)}(1+|v|)^{-N}\)。截取 \(|m-jy|\le A^{1/20}\) 的尾误差可取 \(O_{K,J}(A^{-J})\)，其中 \(J\) 任意固定：对固定 \(y\ge B\) 的各个 \(m-jy\) 间距至少一，先估计尾和再积分。主区强制 \(m/(2C)\le j\le 2m/B\)，且 \(j>0\)。在每个 \(j\) 中换元 \(v=m-jy\)，便得到系数 \(j^{-\rho}m^{\rho-1}\)，另乘
\[
 W((m-v)/j)(1-v/m)^{\rho-1}.
\]
用 \(W(m/j)\mathrm e(\gamma v/(2\pi m))\) 替代此式。逐 \(v\) 的误差至多
\[
 L^{O_K(1)}|v|/m+O\!\left(|\gamma|v^2/m^2\right),
\]
由 \(m\ge A\Delta\)、\(|v|\ll A^{1/20}\) 及 \(\log(1-v/m)=-v/m+O(v^2/m^2)\) 得到。与 \(|\widehat V(v)|\) 积分后至多 \(L^{O_K(1)}/A\)。因
\[
 m^{-1/2}\sum_{j\le 2m/B}j^{-1/2}\ll B^{-1/2},
\]
固定 \(m,\rho\) 的总误差至多 \(A^{-1}B^{-1/2}L^{O_K(1)}\)。把 Fourier 逆变换补回全实轴得到 \(V(\gamma/(2\pi m))\)。用 \(\sum|g(m)|\ll A L^{O(1)}\) 及带内 \(O(A L)\) 个零点，全部 Taylor 误差为 \(O_K(A B^{-1/2}L^{O_K(1)})\)，证明了 (1)。

## 去除连续零点密度

在 (1) 的 \(m,j\) 求和内，\(m/j\in[B,C]\)。把按零点的测度替换成 \((2\pi)^{-1}\log(\gamma/2\pi)d\gamma\) 后，振荡因子为 \(\exp(-i\gamma\log(m/j))\)，频率 \(\log(m/j)\gg L\)。其余光滑因子中的 \(V(\gamma/(2\pi m))\) 支撑在 \([\pi m\Delta,2\pi m]\)，严格落在 (1) 的总高度窗口内。令 \(x=\gamma/(2\pi m)\)，反复分部积分，每一阶损至多 \(\Delta^{-O(1)}L^{O(1)}\) 的对数幂，并节省 \(1/(m\log(m/j))\)。故对全部 \(m,j\) 的连续贡献小于任意固定负幂。由此 (1) 可以仅对实际零点计数相对于这份连续密度的偏差积分。

## 逐偶数估计任意稀疏零点子集

记 \(H_A(\gamma)\) 为 (1) 中一个零点对应的完整 \(m,j\) 内和。对带内任意零点子多重集 \(\mathcal E\)，有
\[
 \sum_{\gamma\in\mathcal E}|H_A(\gamma)|
      \ll_K A^{3/4}|\mathcal E|^{1/4} L^{C_K}+O_K(A^{-2})            \tag{5}
\]
其中 \(C_K\) 是某个固定常数。因而任取 \(M>4(C_K+K)\)，每个 \(A\) 都可舍去任意至多 \(A/L^M\) 个零点，代价为 \(O_K(AL^{-K})\)。

先在 \(m/C\le j\le m/B\) 可能到达的全部范围上选 \(O(L)\) 个标准光滑二进窗 \(\psi(j/N)\) 构成单位分解，其中 \(N\ll A/B\)。再对 \(W(m/j),V(\gamma/(2\pi m))\) 在对数变量上各作一次 Fourier 反演。两项变换的 \(L^1\) 范数均为 \(L^{O_K(1)}\)，由支撑长度及一、二阶导数界即得。高度超过 \(A^{1/8}\) 的尾部用任意高阶导数支付成任意固定负幂；原有限和即使取绝对值也只损 \(A^{O(1)}\)。余下每项为模长一的 \(\gamma\) 相位乘两份多项式
\[
 G(v)=\sum_{m\in{\cal M}}g(m)m^{-1/2-iv},\qquad
 P_N(w)=\sum_{j}\psi(j/N)j^{-1/2+iw},
\]
其中 \(v=\gamma+h_1,\ w=\gamma+h_2,\ |h_i|\le2A^{1/8}\)。

对所有带内零点有 \(\sum_\gamma |G(\gamma+h_1)|^2\ll_K A L^{O_K(1)}\)。具体地，单位实区间中零点数按重数为 \(O(L)\)，由 Riemann–von Mangoldt 公式的 \(O(\log(2T))\) 误差得到。每个单位区间的 \(\sup |G|^2\) 以该区间的 \(\int(|G|^2+2|GG'|)\) 控制。在总长 \(O(A)\) 的区间内，对长度至 \(A\) 的 Dirichlet 多项式 \(\sum a_m m^{it}\) 展平方积分，异项用 \(2/|\log(m/n)|\ll A/|m-n|\)。结合 \(2|a_m a_n|\le|a_m|^2+|a_n|^2\)，总界为 \(O(AL\sum|a_m|^2)\)。对 \(G'\) 再付 \(L^2\) 即可。这里 \(\sum |g(m)|^2/m\ll L^{17}/\Delta\)。

短多项式有四次矩界 \(\sum_\gamma |P_N(\gamma+h_2)|^4\ll A L^{O(1)}\)，统一于上述 \(N,h_2\)。设 \(\widetilde\psi\) 为 Mellin 变换，对 \(P_N(w)\) 作反演并将直线移到实部 0。极点项 \(N^{1/2+iw}\widetilde\psi(1/2+iw)\) 在当前 \(w\gg A\Delta^2\) 上任意幂小。余下是
\[
 (2\pi)^{-1}\int_{\mathbb R}\widetilde\psi(it)N^{it}
                                     \zeta(1/2+i(t-w))\,dt .
\]
Hölder 及变换的快速衰减将四次幂界为常数乘 \(\int(1+|t|)^{-10}|\zeta(1/2+i(t-w))|^4dt\) 加极小误差。对 \(w=\gamma+h_2\) 求和，平移后在 \(|x|\le 40A\) 内各衰减核的和为 \(O(L)\)，由每单位区间 \(O(L)\) 个零点即得。在 \(|x|>40A\) 时核的和为 \(O(AL(1+|x|)^{-10})\)。两部分用 Ingham 的连续四次矩 \(\int_{-T}^{T}|\zeta(1/2+ix)|^4dx\ll T\log^4(2T)\)，后一部分按二进区间求和。这证明了所用的离散四次矩。[Ingham 的四次矩定理](https://doi.org/10.1112/plms/s2-27.1.273)

最后对 \(\sum_{\mathcal E}|G(\gamma+h_1)P_N(\gamma+h_2)|\) 应用指数 \(2,4,4\) 的 Hölder，最后一个因子为 \(|\mathcal E|^{1/4}\)。合计所有 Fourier 权与二进窗即得 (5)。

**剩余估计。** (1) 需要估计高零点与 \(g(m)=f(A-m)T(m)\) 在指定偶数上的混合矩，目标为 \(o(A)\)。连续密度和任意上述规模的稀疏零点集均已处理。把整个高度带直接代入 (5)，所得上界为 \(A\) 乘对数的正幂；所缺的是带内实际零点之间的带符号抵消。
