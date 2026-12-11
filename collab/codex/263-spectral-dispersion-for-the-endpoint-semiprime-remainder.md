# 端点半素数余项的谱估计与剩余因子形状

沿用 262 的 \(\mathcal T\)。这里 \(apq+crw=A,\ b=rw,\ p\le q\)，\(p,q,r\) 为素数，\(a,p,q,r,w\) 的指数分别在 \(.20,.40,.40,.02,.48\) 上下 \(1/1000\)。保留平方根端点带、中央开区间、两侧标记数及中间总数条件。每条带 \(r\) 标签的行有权 \(M_U(a)M_U(c)\log(pq)\log(rw)\)。记 \(L=\log(2A),\ \ell=\log(2L),\ z=\exp(L/\ell^2),\ U=\lfloor A^{1/16}\rfloor\)。下文各结论均无条件，对每个充分大的偶数 \(A\) 成立。[262 的完整整数窗口](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

## 正宽指数窗口上的规约

固定 \(0<\varepsilon\le 1/1000\)，取
\[
 \eta=1/16-\varepsilon,\qquad D_r=\lfloor A^\eta/r\rfloor,\qquad
 B_0=b_{\le A^{1/8}}=\prod_{\lambda^\nu\parallel b,\ \lambda\le A^{1/8}}\lambda^\nu .
\]
原真素数和满足
\[
 \mathcal T(\mathbf1_{w\ {\rm 素数}})
 =-\mathcal T\!\left(M_{D_r}(w)\mathbf1_{w\ {\rm 合数},\ P^-(w)>z}
             \mathbf1_{\mathcal E}\right)+O_{\varepsilon,J}(AL^{-J})       \tag{1}
\]
对每个固定 \(J>0\) 成立。集合 \(\mathcal E\) 可要求 \(b\) 平方自由，且 \(r\mid B_0\)。它由以下三种互不相交的情形组成，\(T,T_1,T_2\) 都为素数，双素数时 \(T_1<T_2\)。

| \(b\) 的分解 | 小因子的乘积 | 大素数的范围 |
| --- | --- | --- |
| \(B_0 T\) | \(A^{1/16-\varepsilon}<B_0<A^{1/16+\varepsilon}\) | \(A^{7/16-2\varepsilon}<T<A^{7/16+\varepsilon}\) |
| \(B_0 T_1 T_2,\ B_0>r\) | \(A^{1/16-\varepsilon}<B_0<A^{1/16+\varepsilon}\) | \(A^{7/32-\varepsilon}<T_i<A^{7/32+2\varepsilon}\) |
| \(r T_1 T_2\) | \(B_0=r\) | \(A^{7/32-\varepsilon}<T_i\le A^{.481-7/32+\varepsilon}\) |

第三行的 \(w=T_1T_2\) 精确满足 \(M_{D_r}(w)=1\)。特别地，在全部剩余行上 \(P^+(w)<A^{7/16+\varepsilon}\)。262 式 (2a) 所得极限指数为 \(57/128\)，这里把其中的 \(1/128\) 差距消去了。

以 \(O_\varepsilon(AL^{-1/200})\) 代价，(1) 中还可同时删去
\[
 |\log(B_0/A^{1/16})|\le L^{1/16},\qquad
 0\le \log(T_2/T_1)\le L^{1/16}\quad\text{（双素数的两行）}.          \tag{2}
\]
这里对两个集合的并集逐项取绝对值。特别是第三行里两枚相近素数可以一起估去，即使 \(a,r,T_1,T_2\) 各自都遍历原来的正宽窗口。以下证明 (1)、(2)。

## 两个模数因子和一个次幂长度的短素数

令 \(x=MN,\ Q=RS,\ \exp((\log x)^\gamma)\le N=x^{o(1)}\)，\(\gamma>0\) 固定。短列为 \((N,2N]\) 的子区间内不整除 \(a_0\) 的素数，\(0<|a_0|\le x(\log x)^C\)。长列 \(m\) 和模数两列 \(y\sim R,s\sim S\) 均允许固定阶除数上界和固定对数幂，模数限于 \((ys,a_0)=1\)。设 \(R,S\ge x^c,\ Q/M\le x^{-c}\)，\(c>0\) 固定。记 \(\theta=7/32\)。若有固定 \(\delta_*>0\) 使
\[
 R^2S\le x^{1-\delta_*},\qquad
 R^2S^5\max\{x^\theta,(R/S)^{2\theta}\}\le x^{2-\delta_*},            \tag{3}
\]
则把 \(\mathbf1_{m\pi\equiv a_0\bmod ys}\) 换成 \(\mathbf1_{(m\pi,ys)=1}/\varphi(ys)\) 的带权总误差为 \(O_J(x(\log x)^{-J})\)。两模数可有公因子，\(y\) 的小素因子也可任意。谱输入是 Lichtman 定理 1.8 对两个光滑变量的倒数指数和估计，允许整数乘子随 \(x\) 变化。[Lichtman，定理 1.8、式 (1.8)–(1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)

先分别在 \(y,s\) 截去 \(\tau(y),\tau(s)>(\log x)^B\)。真同余中 \(ys\mid m\pi-a_0\)，后者非零，因为 \(\pi\nmid a_0\)。用乘法分解数、平移整数上的固定阶除数矩和 Cauchy 支付尾部。即使 \(|a_0|>x\)，也只多出固定对数幂。中心中用倒数调和矩和 \(\varphi(ys)\ge\varphi(y)\varphi(s)\)。因此合并的模数系数 \(c_q=\sum_{ys=q}\gamma_y\xi_s\) 可按一个对数幂归一化，且仍在第二副本保留两列。对长列用 Cauchy 和光滑大权，按 257 的完整周期处理两份模数 \(q_1,q_2\) 的公因子 \(\delta\)。相同短素数、混合单位项及 \(\delta>D_0\) 的余量除以 \(MN^2\) 为
\[
 \ll(\log x)^{O(1)}(D_0^{-1/2}+D_0/N+Q/M).
\]
取 \(D_0\) 为足够大的对数幂。小 \(\delta\) 的完整周期用素数 Siegel–Walfisz，因 \(\log N\ge(\log x)^\gamma\) 而有任意对数精度。[257 式 (4)、(5) 与对角估计](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

对剩下的 \(\delta\le D_0\)，固定不同短素数 \(v_1,v_2\)，有 \(\delta\mid v_1-v_2\)。写 \(q_1=\delta k,\ q_2=ys\)。取 \(\delta_1=(y,\delta),\ \delta_2=\delta/\delta_1,\ y=\delta_1 t,\ s=\delta_2 d\)，则 \((t,\delta_2)=1\) 且 \(q_2/\delta=td\)。剩余频率的相位等于
\[
 e\!\left(\frac{a_0h}{\delta v_1 ktd}\right)
 e_{v_1td}\!\left(a_0 f h\,\overline{v_2 k}\right),\qquad
                 f=(v_1-v_2)/\delta\ne0 .                            \tag{4}
\]
其中 \(e(u)=\exp(2\pi i u),\ e_m(u)=e(u/m)\)。这沿用 182 的 CRT 公式，\(\delta_1,\delta_2\) 的分解使 \(y\) 不必为素数。若 \(Q^2/M<x^{-\xi}\)，经光滑 Poisson 的非零频率有任意幂节省。其余取 \(H=x^{2\xi}Q^2/M\)，\(0<|h|\le H\)，\(\xi>0\) 按 (3) 足够小。从 (4) 去掉第一相位和 Fourier 光滑权，矩形分部求和的总代价为 \((M/Q^2)x^{O(\xi)+o(1)}\)。这是因为第一相位自变量为 \(O(D_0x^{2\xi}(\log x)^C)\)，各变量的尺度化导数具有同一界的固定次幂。[182 式 (3) 后的部分求和](182-dispersion-with-the-two-original-modulus-factors.md)

对外层 \(k,t\) 用 Cauchy 去掉 \(c_{\delta k},\gamma_{\delta_1t}\)，付出 \(x^{o(1)}(QR)^{1/2}\)。在这个非负平方和上，用两个固定光滑区间大权延拓 \(k,t\)。只与 \(k\) 或 \(t\) 有关的额外筛选（如 \((t,\delta_2)=1\)）可在此放宽。内和保留定义逆元的指标 \((v_2k,v_1td)=1\)，其余单列条件并入 \(d\) 权。展开后，\((h,d),(h',d')\) 的差相位精确为
\[
 e_{v_1 tdd'}\!\left(a_0 f (hd'-h'd)\,\overline{v_2 k}\right),
                  \qquad (v_2 k,v_1tdd')=1.                         \tag{5}
\]
当 \(td d'\) 有重复素因子时，公式仍逐项成立。包含 \(\delta_1,\delta_2\) 的实际尺度与 \(Q,R,S\) 的比值至多是固定对数幂。短素数对在下面的幂估计中共花 \(x^{o(1)}\)。计入 Poisson 前因子与第二次 Cauchy，展开的平方和只需小于 \((Q^3/R)x^{-\delta'}\)，某个固定 \(\delta'>0\) 即可。对角 \(hd'=h'd\) 有 \(O(x^{o(1)}HS)\) 对（约成同一既约分数再计倍数），代价 \(x^{o(1)}RQHS\)。它相对目标的比值至多 \(x^{O(\xi)+o(1)}R^2S/x\)。由 (3) 还有 \(H<Sx^{-\delta_*/2}\)，以下可取 \(1\le H\ll S\)。

### 非对角的系数平方和

在 (5) 中按 \(u=|hd'-h'd|>0,\ m_0=v_1dd'\) 合并系数 \(B_{u,m_0}\)，正负号分开。对任意 \(j\ge1\)，有
\[
       \sum_{u,m_0:\ j\mid u}|B_{u,m_0}|^2
                     \ll x^{o(1)}(HS)^2/j .                          \tag{6}
\]
为证此式，固定 \(b_1=(d,d')\)，写 \(d=b_1 l_1,d'=b_1 l_2\)，\((l_1,l_2)=1\)，\(l_i\asymp V=S/(\delta_2 b_1)\)。给定 \(dd'\)，可选的 \((b_1,l_1,l_2)\) 共至多 \(x^{o(1)}\) 种。给定非零 \(v=hl_2-h'l_1\) 和 \(l_1,l_2\) 后，\((h,h')\) 至多有 \(O(1+H/V)\) 种。另一方面，给定 \(v\)，先选 \(h,l_2\)，非零数 \(hl_2-v=h'l_1\) 的分解至多 \(x^{o(1)}\) 种，所以总重数至多 \(x^{o(1)}HV\)。条件 \(j\mid b_1v\) 允许的非零 \(v\) 至多有 \(O(HV(j,b_1)/j)\) 个。用单个重数的上界乘总重数来估平方和，得到
\[
 \ll \frac{x^{o(1)}(HS)^2}{j}
       \sum_{b_1\ll S}\left(\frac1{b_1^2}+\frac{H}{S b_1}\right)(j,b_1).
\]
对 \((j,b_1)\) 按除数分解，因 \(H\ll S\)，括号之和 \(\ll x^{o(1)}\)（非空时 \(j\ll HS\)）。这证明 (6)，对 \(h,h'\) 的子区间同样成立。

将 Lichtman 定理 1.8 用于 (5)，其两个光滑变量取 \(c=t,\ d_{\rm sp}=k\)。其余参数取
\[
 a_{\rm sp}=\pm a_0 f,\qquad n_{\rm sp}=u,\qquad
 r_{\rm sp}=v_2,\quad s_{\rm sp}=v_1dd',\quad q_0=1 .
\]
系数只支撑在 \(r_{\rm sp}=v_2\)，并保留 \((r_{\rm sp},s_{\rm sp})=1\)。于是定理的单位条件正是 (5)。光滑大权可由常数个二进支集覆盖，必要时将其余尺度分格。忽略 \(x^{o(1)}\) 倍数，其尺度 \(C,D,N',R',S'\) 分别为 \(R,Q,HS,1,S^2\)。式 (6) 支付定理中对 \(j\mid |a_{\rm sp}|^\infty\) 的所有系数范数，因为 \(\sum j^{\theta-1}\ll x^{o(1)}\) 在这些 \(j\) 上一致，由整除 \(a_{\rm sp}\) 的素数的 Euler 乘积可得。

具体地 \(N'\ll S^2x^{o(1)}\)，\(C+DR'\ll Qx^{o(1)}\)。定理式 (1.9) 中 \(CS'(N'/j+R'S')(C+DR')\) 及 \(|a_{\rm sp}|N'R'S'\) 均 \(\ll x^{O(\xi)+o(1)}R^2S^5\)，第二项用 \(xH=x^{2\xi}NQ^2\)。含 \((CD\sqrt{R'})^{2\theta}\) 的项在同一尺度上另多 \((R/S)^{2\theta}\)，\(D^2N'R'\) 亦在此界内。故非对角双和的平方至多为
\[
 x^{O(\xi)+o(1)}(HS)^2 R^2S^5\,\max\{x^\theta,(R/S)^{2\theta}\}.
\]
定理的小幂损失取在 \(\xi\) 以内。除以 \((Q^3/R)^2\)，由 (3) 得固定幂节省。这里 \(a_{\rm sp}\) 可与 \(u\) 或模数有公共素因子，已用定理中随 \(j\) 变化的范数处理。合回两次 Cauchy 和周期项，即证 (3) 的推论。[Lichtman，定理 1.8 与式 (1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)

## 先换出 \(w\)，再按 \(b\) 的因子分组

先证整个模型项 \(\mathcal T(M_{D_r}(w)\mathbf1_{P^-(w)>z})\ll_{\varepsilon,J}AL^{-J}\)。沿用 262 式 (4)–(7)。在 \(n=apq,\ A-n\ge A/L^{C_J}\) 的中央区，右余因子写成 \(c=u e t\)，其中 \(u=c_{\le z}\le A^{1/1000}\)，且 \(U/u<e\le U\)。展开 \(f\mid w,\ f\le D_r\) 及截断的粗糙指示 \(\sigma\mid w,\ \sigma=A^{o(1)}\)。真模数为 \(rc[f,\sigma]\)。除去公因子 \(g=(rc[f,\sigma],A)\le\exp(C'_J\ell^2)\) 后，取大列为 \(t\sim R\)，其余为 \(s=rue[f,\sigma]/g\sim S\)。长平移 \(A/g\) 仍在 (3) 的范围内。所用短素数是 \(a\) 中的一枚标记，\(\exp(L^{1/2000})<\pi\le\exp(L^{1-1/2000})\)。按标记数等分、处理 \(\pi^2\mid n\)、原左权 \(M_U(a)\) 和两侧计数的分列均如 262。

若 \(\rho=\log_A R,\ \omega=\log_A(RS)\)，则
\[
 7/16-.001-o(1)\le\rho\le7/16+o(1),\qquad
 1/2-o(1)\le\omega\le9/16-\varepsilon+o(1).
\]
上界使用 \(rf\le A^\eta\)。于是 \(\rho+\omega\le1-\varepsilon+o(1)\)，且
\(\theta+5\omega-3\rho\le 7/32+3/2+.003+o(1)<2\)。
因 \(2\rho-\omega<1/2\)，这也涵盖 (3) 的另一谱项。262 式 (7) 在固定 \(r\) 后仍有至少 \(A^{.03}\) 的完整 Möbius 前缀，所以单位中心有任意负对数幂节省。所有整数端点及 \(g\) 的尾项沿用 262 的母整数估计。[262 式 (4)–(7)](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

对合数 \(w\)，写 \(w=T m,\ T=P^+(w)\)。当 \(T>D_r,\ 1<m\le D_r\) 时，\(M_{D_r}(w)=\sum_{d\mid m}\mu(d)=0\)。故非零时 \(T\le D_r\) 或 \(m\ge D_r+1>A^\eta/r\)。因 \(rw\le\sqrt A\)，两种情形都有 \(T<A^{7/16+\varepsilon}\)。模型在素数上取值 1，从而原和等于粗糙合数余项的负值加 \(O_{\varepsilon,J}(AL^{-J})\)。以下从这个余项里删去可逐偶数估计的行。

按 261 的除数矩，可删 \(b\) 有平方因子或 \((b,A)>1\) 的行，因为 \(P^-(b)>z\)。按原右权展开 \(e\mid c,\ e\le U\)。固定左标记数后，对右标记数作有限二项反演，得到 \(\sigma\mid c,\ (\sigma,Ab)=1,\ \sigma=A^{o(1)}\) 及依赖 \(\sigma\) 的系数。这里的 \(\sigma\) 仅用于标记计数。写 \(i=(e,\sigma),\ g=(e,A),\ e=ig l\)，则真整除条件为 \(g\mid n,\ n/g\equiv A/g\bmod b\sigma l\)，其中 \(i\mid\sigma,\ g\mid A,\ (l,\sigma A)=1,\ l\le U/(ig)\)。可取 \(g\le\exp(C'_J\ell^2)\)。右商上的 \(M_{D_r}(w)\) 依赖 \(b,r\)，与这个 \(l\) 无关。\(b\) 的两列和模数的初步条件如下。[261 的反演、非单位类与式 (3)](261-three-modulus-factors-on-the-smooth-composite-rows.md)

* 若 \(B_0\ge A^{1/16+\varepsilon}\)，令 \(K\) 为 \(b\) 的素因子升序乘积中首次达到 \(A^{1/16+\varepsilon}\) 的前缀，\(V=b/K\)。有 \(A^{1/16+\varepsilon}\le K\le A^{3/16+\varepsilon}\)。两块可用 \(P^+(K)<P^-(V)\)、\(P^+(K)\le A^{1/8}\)、\(K/P^+(K)<A^{1/16+\varepsilon}\le K\) 唯一判定。
* 若 \(B_0<A^{1/16+\varepsilon}\)，并且 \(b\) 在 \((A^{1/8},A^{7/32-\varepsilon}]\) 有素因子，取其中最小的一枚为 \(K\)，仍令 \(V=b/K\)。\(B_0=V_{\le A^{1/8}}\) 在同一列内可计算。\(K\) 的最小性用它与 \(V\) 中最小的 \(>A^{1/8}\) 的素因子比较，空集取 \(+\infty\)。

两类互不相交。记 \(\alpha=\log_A V\)，在每个相交的二进尺度上都有
\[
               9/32+\varepsilon/2\le\alpha\le7/16-\varepsilon/2
                                                                    \tag{7}
\]
（取 \(A\) 充分大）。把 \(\sigma l\) 整体并入一列，按 \(V\) 的二进尺度作如下选择。若 \(\alpha\le23/64\)，取 \(R\) 列为 \(V\sigma l\)，\(S\) 列为 \(K\)。令 \(\lambda=\log_A l\)，\(0\le\lambda\le1/16\)。忽略 \(o(1)\) 的尺度误差，(3) 的前两个指数为
\[
        1/2+\alpha+2\lambda\le 63/64,\qquad
        \theta+5/2+2\lambda-3\alpha\le 2-3\varepsilon/2 .
\]
若 \(\alpha>23/64\)，取 \(R\) 列为 \(V\)，\(S\) 列为 \(K\sigma l\)。相应指数为
\[
        1/2+\lambda+\alpha\le1-\varepsilon/2,\qquad
        \theta+5(1/2+\lambda)-3\alpha\le125/64<2 .
\]
两支均有 \(\log_A(R/S)<1/2\)，故均满足 (3)。把标记因子、\(i,l\) 及完整截止放在同一列，这里用到了 (3) 对合数 \(R\) 和一般公共素因子的允许。

具体的区间分离如下。按 \(r\mid K\) 或 \(r\mid V\) 在相应一列记录真素数 \(r\)。因 \(b\) 平方自由，写 \(f=f_K f_V\) 唯一，两因子分别整除剥去 \(r\) 后的对应块。原 \(f\mid w,\ f\le D_r\) 保留两份 \(\mu\) 及 \(r f_K f_V\le A^\eta\)。这一乘积是 \(b\) 的除数。给物理因子、两端的极端素数及 \(f_K,f_V,r\) 用相对宽度 \(L^{-F}\) 的网格。乘积与固定正幂门槛的比较失准，只动到母整数的除数端带。两个素数的次序失准只动到同一母整数中比值为 \(1+O(L^{-F})\) 的两个素数或一个平方。261 的端带计数及固定阶矩给 \(O_J(AL^{-J})\)，按所需精度选择 \(F\)。左列仍按 262 从 \(a\) 中选标记素数。原对数、中央区和 \(r,w\) 端点用同一网格。网格对物理窗口的选取与 \(i,l,\sigma\) 无关。此外，两类中的 \(w\) 自动为合数，因为若 \(w\) 为素数，则 \(B_0=r,\ w>A^{7/32-\varepsilon}\)，两类都不会选中它。

在每格使用 (3) 后，合回模数的全部二进尺度并撤去临时系数截断。在中心中固定 \(n,r,b,i,\sigma,g\) 和物理标签，所得 \(l\) 和正是 261 式 (10)，包括 \((l,\sigma A(n/g))=1,\ l\le U/(ig)\) 及分母 \(\varphi(b\sigma l)\)。260 式 (7) 对它给任意负对数幂节省。额外的 \(f,r\) 标签只增加固定阶除数因子，\(g\) 仍以 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\) 求和。两类各自的带符号总和均为 \(O_{\varepsilon,J}(AL^{-J})\)。[261 式 (8)–(10) 的分列和中心](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [260 式 (7)](260-two-prime-residuals-in-the-square-root-band.md)

余下 \(B_0<A^{1/16+\varepsilon}\)，且每个 \(>A^{1/8}\) 的素因子都 \(>A^{7/32-\varepsilon}\)。由 \(b=A^{1/2+o(1)}\)，这样的素数只可能有一枚或两枚。写 \(m=B_0/r\)。每枚大素数均超过 \(D_r\)，故 \(M_{D_r}(w)=M_{D_r}(m)\)。若 \(1<m\le D_r\) 则该权为零，若 \(m>D_r\) 则 \(B_0>A^\eta\)。只含一枚大素数时 \(w\) 为合数保证 \(m>1\)，于是 \(T=b/B_0>A^{7/16-2\varepsilon}\)。有两枚且 \(m>1\) 时 \(T_1T_2\le\sqrt A/B_0<A^{7/16+\varepsilon}\)，除以较小素数的下界即得表中上限。\(m=1\) 时 \(T_1T_2=w\le A^{.481}\)，给出第三行。至此得到 (1)。

## 两个自然对数窄带的绝对上界

用 \(B<b\le2B\) 分出 \(O(L^{1/60})\) 个尺度。第一窄带令 \(s=B_0\)，把 \(b/s\) 看作未固定的整数。第二窄带令 \(s=B_0T_1,\ b/s=T_2\)。在第一种情况下，未固定整数的所有素因子均 \(>A^{.21}\)。第二种情况下 \(T_2>A^{7/32-\varepsilon}\)。固定 \(a,c,s\) 后用 262 的两枚线性式，筛 \(v=pq\) 与 \(b/s\)。已取 \((s,A)=1\)，有解时公因子为 \(h=(a,c)\mid A\)。在有贡献的尺度上 \(B/(sa)\gg A^{.015}\)，可对 \(\lambda\le A^{.003},\ \lambda\nmid 2Aacs\) 同时筛两个根，付回 \(\log(pq)\log b\)。按 262 式 (1) 的证明合计 \(c,h\) 和一个二进尺度的 \(a\)，每组外部标签的界为 \(O((A/s)L^{-2d_0}\ell^{O(1)})\)，另将大的 \(h\) 在全体母整数上一次截去。这里 \(2d_0=.0860713\ldots\)。

右权和 \(r\) 的标签数至多为 \(\tau(B_0)^{O(1)}\)，因为 \(M_{D_r}(w)=M_{D_r}(B_0/r)\)。固定 \(C\) 时，粗糙整数的调和质量满足
\[
 \sum_{\substack{n\le A\\P^-(n)>z}}\frac{\tau(n)^C}{n}\ll\ell^{O_C(1)},\qquad
 \sum_{\substack{X<n\le2X\\P^-(n)>z}}\frac{\tau(n)^C}{n}
                        \ll_{\alpha,C} L^{-1}\ell^{O_C(1)}
       \quad(A^\alpha\le X\le A,\ \alpha>0\text{ 固定}).
\]
第一式是 Euler 乘积，\(\sum_{z<p\le 2A}1/p=O(\log(2\ell))\)。第二式对 \(F(n)=\tau(n)^C\mathbf1_{P^-(n)>z}\) 展开 \(\log n\)，用 \(\sum_{p^j\le y}j\log(p)(j+1)^C\ll_C y\)，得到 \(\sum_{n\le2X}F(n)\log n\ll_C X\sum_{n\le2X}F(n)/n\)。

第一窄带中 \(B_0\) 占 \(O(1+L^{1/16})\) 个二进尺度，故其带权倒数和 \(\ll L^{-1+1/16}\ell^{O(1)}\)。第二窄带中固定 \(B,B_0\)，由 \(B e^{-L^{1/16}}/B_0<T_1^2\le 2B/B_0\) 得素数 \(T_1\) 的倒数和 \(\ll L^{-1+1/16}\)。再用第一条粗糙整数调和界合计所有 \(B_0\)。两式都可合计 \(O(L)\) 个 \(a\) 尺度与整个 \(b\) 带，总代价为 \(O(A L^{-2d_0+1/16+1/60}\ell^{O(1)})=O(AL^{-1/200})\)。同理，第二窄带可换成每个 \(B,B_0\) 各自选定的 \(O(L^{1/16})\) 个 \(T_1\) 尺度。[262 的线性式筛与截断权的一阶矩](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

式 (1) 所用的 \(\varepsilon\) 固定，谱估计常数依赖这一余量。(2) 处理的是自然对数宽度 \(L^{1/16}\)。两个尺度之间的过渡行，以及第三行中相距较远的两枚真素数，仍需逐偶数估计其带符号总和。

第三行有一个明确的内部障碍。设 \(r,T_1,T_2\) 的指数为 \(.02,.23,.25\)，直接模数 \(be\) 的总指数在 \(e=A^{1/16+o(1)}\) 上为 \(w_0=9/16+o(1)\)。由 (3)，大列指数 \(\rho\) 需要严格位于 \(11/32\) 和 \(7/16\) 之间并有余量。若两枚大素数都放进去，指数至少为 \(.48\)。若有一枚留在外面，指数至多为 \(9/16-.23=.3325\)。261 式 (6) 的三列也有同一个障碍。记三列指数为 \(r_1,r_2,r_3\)，由 \(\nu>r_1\)，其第二、三式分别要求 \(r_1+r_3<1-w_0,\ r_2<(2-\theta-2w_0)/3\)，右端在中心分别为 \(7/16,7/32\)。两枚大素数都不能进入第二列，合在另两列又超过 \(7/16\)。这个检验对两枚指数都高于 \(7/32\) 固定余量的情形一致，不依赖 \(e\) 内部如何拆分。它说明继续处理 \((.23,.25)\) 须利用这两枚素数的算术权或改变现有估计。该尺度配置不预设每个 \(A\) 都有相应整数解。[261 式 (6)](261-three-modulus-factors-on-the-smooth-composite-rows.md)

## 复核

在仓库根目录运行以下命令。

    python -B collab/codex/check_263.py

有限复算比较了 2,034 个 CRT 相位，其中 536 个例子的 \(\delta\) 不整除第二模数的后一因子。按差和乘积分组后，101,012 个有理相位项的直方图逐项一致。另按整数指数网格检验两种分列及三种剩余形状，并在 261 条缩放的偶数方程行上核对原素数指标与模型、合数项的符号。\((.23,.25)\) 示例的 16 种两列分配和 81 种三列分配也已穷举。锁定的 Lean 4.36.0 编译通过十条局部引理，覆盖谱指数、两列的余量、剩余素数范围与三列的必要条件，公理输出只含 propext、Classical.choice、Quot.sound。解析估计由本文书面推导。[有限复算](check_263.py) · [Lean 引理](SpectralEndpointRemainder.lean)
