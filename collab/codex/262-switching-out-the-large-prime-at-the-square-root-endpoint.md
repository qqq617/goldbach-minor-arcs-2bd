# 平方根端点半素数项中移出最大的右素数

令 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ D=\lfloor A^{1/32}\rfloor,\ z=\exp(L/\ell^2)\)。取每个充分大的偶数 \(A\)，保留 261 式 (1) 的中央开区间、\(b\nmid A\)、\(C_Ae^{-L^{1/60}}<b\le C_A=\lfloor\sqrt A\rfloor\)、左右余因子的标记条件及 \(\ell/4<k<11\ell/2\)。研究
\[
                apq+crw=A,\qquad v=pq,\quad b=rw .
\]
\(p\le q,r\) 为真素数。\(a,p,q,r,w\) 分别在以 \(.20,.40,.40,.02,.48\) 为中心、半宽 \(1/1000\) 的闭指数窗内，即对中心 \(\alpha\) 取 \(A^{\alpha-.001}\le t\le A^{\alpha+.001}\)。窗口可与各自的子区间取交。记 \(\mathcal T(F)\) 为以 \(F(w)\) 加权的和，亦允许 \(F\) 依赖右标签 \(r\)。单变量时每行权为
\[
                  M_U(a)M_U(c)\,\log(pq)\log(rw)\,F(w).
\]
两母整数的最大素因子仍要求 \(\le A^{.49}\)。用 \(\mathbf1_{\mathbb P}\) 表示素数指标，\(P^-,P^+\) 分别表示最小、最大素因子。所问半素数项为 \(\mathcal T(\mathbf1_{\mathbb P})\)，与 261 的四权写法相差 \(O_J(AL^{-J})\)，任意固定 \(J>0\)。事实上可先取 \(n=apq,A-n\ge A/L^H\)，\(H\) 依 \(J\) 足够大。去掉的母整数总数为 \(O(A/L^H)\)，所有标签与权的平方和由固定阶除数矩界为 \(A L^{O(1)}\)。这时 \(Q/a<p,q,\ Q/c<r,w\)，且两个截止均大于 1，其中 \(Q=A^{.51}\)。故两个商的原短权均等于 1。两个左素数只计一种次序。[261 的原和、整数端点及标记区间](261-three-modulus-factors-on-the-smooth-composite-rows.md)

## 两种窗口上的结论

**原真素数和的绝对上界。** 以 \((2^j,2^{j+1}]\) 分割 \(a,r\)，只取某个集合中的尺度对，共 \(K_*\) 对。用 \(K_b\) 个二进区间覆盖允许的 \(b\) 窗。对真实半素数行可以任取子集，有
\[
 \sum_{\rm 所取行}|M_U(a)M_U(c)|\log(pq)\log(rw)
       \ll A K_*K_b L^{-1-2d_0}\ell^{O(1)}+O_J(AL^{-J}),\quad
 d_0=\frac{1-(1+\log\log 2)/\log 2}{2}.                         \tag{1}
\]
整个平方根端点带用 \(K_b\ll L^{1/60}\)。即使 \(K_*\ll L^{1+1/16}\)，(1) 仍是 \(O(A L^{-1/200})\)。例如 \(a\) 在 \(A^{.20}\exp(\pm L^{1/16})\) 之间时，\(r\) 可走完整正宽指数窗。交换两者同样成立。若 \(a\asymp A^{.20},r\asymp A^{.02}\)，全端点带给 \(O(A L^{-17/16})\)。再取 \(w\asymp A^{.48}\)，则 \(K_b=O(1)\)，得到 **\(O(A L^{-13/12})\)**。此处 \(\asymp\) 的乘法常数固定，左边两枚素数仍可取各自整个正宽指数窗。

**整个正宽指数窗的带符号规约。** 令
\[
 F_{\rm rem}(w)=M_D(w)\,\mathbf1_{w\ {\rm 合数}}\,
        \mathbf1_{P^-(w)>z}\,\mathbf1_{P^+(w)<A^{1799/4000}} .
\]
不限制 \(K_*\)，有
\[
             \mathcal T(\mathbf1_{\mathbb P})
                     =-\mathcal T(F_{\rm rem})+O_J(A L^{-J}).        \tag{2}
\]
这里 \(1799/4000=.44975\)。同一偶数上仍保留两枚左素数、右边 \(r\) 的素性、原标记和两枚对数。右余项中 \(w\) 的每种分解只按原来的 \((r,w)\) 标签计数，不按 \(w\) 的素因子分解增加重数。即使 \(r\mid w\)，仍按这一约定。核心带符号估计为
\[
            \mathcal T\!\left(M_D(w)\mathbf1_{P^-(w)>z}\right)
                         \ll_J A L^{-J}.                              \tag{3}
\]
若 \(w\) 为素数，左边的函数值为 1。若 \(w\) 为合数，写 \(w=t m\)，\(t=P^+(w)\)。当 \(t>D,\ 1<m\le D\) 时，短前缀等于 \(\sum_{j\mid m}\mu(j)=0\)。故非零时或 \(t\le D\)，或 \(m\ge D+1>A^{1/32}\)，后者给 \(t\le A^{.481}/(D+1)<A^{1799/4000}\)。这证明了由 (3) 到 (2) 的符号与严格上界。

还可让前缀随小素数移动。任意固定 \(0<\varepsilon\le 1/1000\)，置
\[
 \eta=7/128-\varepsilon,\quad D_r=\lfloor A^\eta/r\rfloor,\qquad
 G_\varepsilon(r,w)=M_{D_r}(w)\mathbf1_{w\ {\rm 合数}}
  \mathbf1_{P^-(w)>z}\mathbf1_{P^+(w)<A^{57/128+\varepsilon}}.
\]
整个正宽指数窗满足
\[
          \mathcal T(\mathbf1_{\mathbb P})=
                    -\mathcal T(G_\varepsilon)+O_{\varepsilon,J}(AL^{-J}).
                                                                    \tag{2a}
\]
例如 \(\varepsilon=1/2000\) 给 \(P^+(w)<A^{.4458125}\)。该界利用 \(rw=b\le\sqrt A\) 将两个素数窗口的变化联系起来。

## 固定小右素数后的两枚线性式

先删去 \(r\mid A\) 的母整数。它们的 \(A-n\) 是某枚 \(r\ge A^{.019}\)、\(r\mid A\) 的倍数，故有幂节省。设 \(B<b\le2B\)，固定 \(a,c,r\)。将方程写为 \(a v+crw=A\)，有解必有 \((a,cr)\mid A\)，所以 \(r\nmid a\)，且 \((a,cr)=(a,c)=h\mid A\)。\(w,v\) 沿步长 \(a/h,-cr/h\) 的同一条整数直线变化。取整个 \(B/r<w\le 2B/r\)，参数长度至多 \(1+Bh/(ra)\)，其中 \(Bh/(ra)\gg A^{.27}\)。对每个 \(\lambda\le A^{.005}\)、\(\lambda\nmid 2Aacr\) 的素数，两线性式各排除一个不同的类。若同根就会推出 \(\lambda\mid A/h\)。真实的 \(w\) 及 \(v=pq\) 都没有这样的素因子。剩余类大筛的分子为 \(O(Bh/(ra)+A^{.01})\)，分母 \(\gg L^2\ell^{-O(1)}\)，可支付两枚原对数。\(v=pq,\ p\le q\) 没有额外重数。[258 的双线性式筛](258-summing-rough-cofactor-and-prime-windows.md) · [259 式 (4)](259-sparse-prime-factors-at-the-square-root-endpoint.md)

取 \(W=\exp(C_J\ell^2)\)。\(h>W\) 的原行总量为 \(O_J(AL^{-J})\)，因为此时 \(n\) 含有整除 \(A\) 的大因子，而 \(\sum_{h\mid A,h>W}1/h\ll W^{-1/\ell}\ell^{O(1)}\)。其余行先对 \(c\le A/B,\ h\mid c\) 求和，259 式 (5) 给 \(\ll (A/(Bh))\tau(h)L^{-d_0}\ell^{O(1)}\) 的 \(|M_U(c)|\) 质量。再对 \(h\mid A\) 与单个尺度中的 \(h\mid a\) 求和。083 式 (3) 给 \(\sum_{h\mid A}\tau(h)\sum_{a\sim X_0,h\mid a}|M_U(a)|/a\ll L^{-d_0}\ell^{O(1)}\)，这里 \(\min(\log U,\log(X_0/U))\asymp L\)。每个 \(r\) 的贡献遂为 \(O((A/r)L^{-2d_0}\ell^{O(1)})\)。每个 \(r\) 尺度的素数倒数和 \(\ll1/L\)，得到 (1)。数值上 \(2d_0=.0860713\ldots>1/12,\ 2d_0-1/60-1/16>1/200\)。[083 式 (3)](083-original-corner-with-a-rough-free-quotient.md) · [Ford 的指定除数区间定理](https://arxiv.org/abs/1901.02548)

## 把 \(w\) 移出模数

先工作在上述中央区，并对全部扩展项使用母整数的固定阶除数包络。因 \(c\le A^{1/2}e^{L^{1/60}}(1+o(1))\)，若 \(c\) 有 \(t>A^{.49}\) 的素因子，则 \(c/t<U<t\)。\(c\) 有标记，故 \(c/t>1\)，从而 \(M_U(c)=0\)。因此可以撤下 \(c\) 的最大素因子条件。其余尺度自身满足光滑上界。\(b\nmid A\) 可依 \(r\nmid A\) 自动满足。若 \(\lambda\mid(A,n)\) 且 \(\lambda>z\) 或 \(\lambda\in\mathcal P\)（两种情形均须 \(\lambda\mid A\)），可删去对应行。对这些素数求 \(A/\lambda\)，再用母整数的除数矩。需要的互素条件可直接加在相应的单列因子上。

先唯一取 \(u=c_{\le z}\)，包括每个小素数的全部幂。可取 \(1<u\le A^{1/1000}\)。所有右标记均在 \(u\)，而 \(u>A^{1/1000}\) 的例外由 261 的 Rankin 界 \(A\exp(-\ell^2/1000+O(\ell))\) 支付。对完整的 \(c/u\) 使用恒等式
\[
          M_U(c)=\sum_{j\mid u}\mu(j)
                  \sum_{\substack{e\mid c/u\\ U/u<e\le U/j}}\mu(e).
                                                                    \tag{4}
\]
确实，\(e\le U/u\) 的系数为 \(\sum_{j\mid u}\mu(j)=0\)。两数 \(e,t=c/(ue)\) 都没有 \(\le z\) 的素因子，允许 \((e,t)>1\)。对 \(M_D(w)\) 用 \(f\mid w,\ f\le D\) 展开。粗糙指示用由 \(\le z\) 的不同素数构成、至多含 \(C'_J\ell\) 枚的 \(\sigma\mid w\) 上的 \(\mu(\sigma)\) 和代替。超出此个数的母整数由素因子的阶乘矩上界 \(A(\sum_{p\le z}1/p)^k/k!\) 和固定阶除数矩支付，取 \(C'_J\) 充分大。于是 \(\sigma\le z^{C'_J\ell}=A^{o(1)}\)。真正受检的整除关系变为
\[
               r c[f,\sigma]\mid A-n,\qquad
               r c[f,\sigma]=t\,(r u e[f,\sigma]).                   \tag{5}
\]
这里 \([\, ,\,]\) 为最小公倍数。(5) 允许 \(r,c,f,\sigma\) 之间有公共素因子。

令 \(g=(r c[f,\sigma],A)\)，留下 \(g\le W\)。较大 \(g\) 仍在真实行上用 \(g\mid (A,n)\) 支付。可取 \((t,A)=1\)，因 \(P^-(t)>z\)，故 \(g=(rue[f,\sigma],A)\) 只依赖第二组。两列模数是 \(t\sim R\) 和 \(s=rue[f,\sigma]/g\sim S\)。在相交的二进盒中，令 \(w_0=\log_A(RS)\)、\(\rho_0=\log_A R\)。由 \(A/L^H\le bc\le A\)、端点带、\(U/u<e\le U\) 得到
\[
    .4375-.001-o(1)\le\rho_0\le .4375+o(1),\qquad
    w_0\le .5+.021+1/32+o(1)=.55225+o(1).
\]
因此
\[
 \log_A(R^2S)\le .98975+o(1),\qquad
 \log_A(R^{7/4}S^2)=2w_0-\rho_0/4\le .995375+o(1).                \tag{6}
\]
两处严格余量都保留在 \(x\asymp_{\log} A/g=A^{1-o(1)}\) 的尺度下。

## 粗糙合数也能作为第一模数因子

使用 182 的短素数色散计算及 257 的无条件小模数处理。设 \(x=MN,\ \exp((\log x)^\gamma)\le N=x^{o(1)}\)，\(\gamma>0\) 固定。短列为 \((N,2N]\) 一个子区间内不整除平移 \(a_0\) 的素数，\(0<|a_0|\le x(\log x)^C\)。长列及两模数列各自固定阶除数有界，可再乘固定对数幂。这里 \(R,S\) 均为正幂、\(RS/M\le x^{-\eta}\)，且 \(R^2S,\ R^{7/4}S^2\le x^{1-\eta}\)，\(\eta>0\) 固定。对 \(P^-(t)>z>2N,\ (ts,a_0)=1\)，在 \((t,s)\) 独立加权后，将 \(\mathbf1_{mv\equiv a_0\bmod ts}\) 换为 \(\mathbf1_{(mv,ts)=1}/\varphi(ts)\) 的总误差为 \(O_J(x(\log x)^{-J})\)，其中 \(v\) 走短素数列。下面核验大模数因子 \(t\) 可为合数。[182 式 (3)、(4)](182-dispersion-with-the-two-original-modulus-factors.md) · [257 式 (3)–(5)](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

先在 \(t,s\) 两列各自截去 \(\tau(t),\tau(s)>(\log x)^B\)。在本应用中真项按二者都整除 \(A-n\) 用固定阶矩。中心中用 \(\varphi(ts)\ge\varphi(t)\varphi(s)\) 与倒数调和矩。对 \(g\) 的固定除数因子在最后用 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\ll\ell^{O(1)}\) 支付。截断后合并系数 \(c_q=\sum_{ts=q}\gamma_t\xi_s\) 仅损固定对数幂，因为其非零支撑上 \(\tau(q)\le\tau(t)\tau(s)\)。这保留了第二副本的两列独立性。对长列做 Cauchy 和光滑延拓，按 257 式 (4) 合并完整周期。对 \(\delta=(q_1,q_2)\le D_0\) 用素数 Siegel–Walfisz。\(\log N\ge(\log x)^\gamma\) 足以给任意精度。较大 \(\delta\)、相等的两枚短素数和含单位指示的三项误差按 257 的计数，给方差相对量 \(O((\log x)^{O(1)}(D_0^{-1/2}+D_0/N+RS/M))\)。其中 \(D_0\) 是在系数归一化后另取的足够大的对数幂，小公因子处的精度随之选择。

余下 \(\delta\le D_0,\ v_1\ne v_2,\ \delta\mid v_1-v_2\)。因 \(P^-(t)>z>D_0,2N\)，第二副本可写成 \(q_2=\delta t d,\ d\asymp S/\delta\)，且 \(t\) 与 \(\delta,v_1,v_2\) 都互素。写 \(q_1=\delta k,\ f_0=(v_1-v_2)/\delta\)。182 式 (3) 的倒数相位为 \(e_{v_1td}(a_0f_0 h\,\overline{v_2 k})\)。用该篇的部分求和移去实相位，再对 \(k,t\) 用 Cauchy。在平方中两组 \((h,d),(h',d')\) 的相位差可以用模数 \(D_1=v_1 t d d'\) 表示，分子为 \(j_0=a_0 f_0(hd'-h'd)\) 再乘 \(\overline{v_2 k}\)。两项同时有定义时 \((v_2 k,D_1)=1\)。\(t,d,d'\) 之间可有公共素因子。对角 \(j_0=0\) 用 \(hd'=h'd\) 的除数计数。非对角在 \(k\) 上完成求和，区间长度 \(O(RS/\delta)=O(D_1)\)，Weil 界给 \(D_1^{1/2+o(1)}(j_0,D_1)^{1/2}\)。用
\[
 (j_0,D_1)^{1/2}\le (2N)^{1/2}(j_0,t)^{1/2}
                     ((j_0,d)+(j_0,d'))/2 .
\]
在 \(t\sim R\) 上用 \(\sum (j_0,t)^{1/2}\ll R\tau(|j_0|)\)，即使 \(t\) 为合数也成立。在 \(d\) 上用 \((j_0,d)=(a_0 f_0 h d',d)\)，对 \(d'\) 对称。这样 182 式 (4) 的两个相对方差量仍为
\[
       x^{o(1)+O(\xi)}
          \left((NR^2S/x)^{1/2}+N^{3/2}R^{7/4}S^2/x\right).
\]
\(\xi>0\) 是 Poisson 截尾所用的固定小量，可依 (6) 选择。短素数为 \(x^{o(1)}\)，两项均有幂节省。所用完备和界对一般整数模数成立。[Fouvry，引理 3](https://numdam.org/articles/10.24033/asens.1547/)

## 原标记、区间与单位中心

从 \(a\) 的标记中选一枚 \(\pi\)，以 \(1/k_a,\ k_a=\omega_{\mathcal P}(a)\) 等分。可去掉标记素数平方整除 \(n\) 的行，费用为 \(O_J(AL^{-J})\)。两左大素数和 \(\pi\) 均可取与 \(A\) 互素，故 \(g\mid a/\pi\)。长列整数为 \(m=(a/(\pi g))pq\)，短列为 \(\pi\)，平移 \(a_0=A/g\)。写 \(a=\pi a_1\)，在 \(\pi\nmid a_1\) 时
\[
           M_U(a)=\sum_{\substack{i\mid a_1\\ U/\pi<i\le U}}\mu(i).
\]
将 \(k_a-1=\omega_{\mathcal P}(a_1)\) 放在长列，右标记数在 \(u\) 上，固定 \(k_a\) 后保留原来的中间范围。分离后可容许 \(\pi\mid a_1\)，多出的真实整数仍在上述平方例外中。短列的下限满足 \(\log\pi\gg L^{1/2000}\)，可取任意固定 \(0<\gamma<1/2000\)。其上限远低于 \(z\)。

给 \(\pi,a_1,p,q,i,t,u,e,r\) 用相对宽度 \(\Delta=L^{-F}\) 的格子。单列的除数条件和 \(U/u<e\le U/j\) 精确保留。用格子代表值决定 \(a,n,pq,c=uet,\ b=(A-n)/c,\ w=(A-n)/(rc)\) 的物理区间和两枚对数。\(p\le q\) 在同一长列。另将长短列的尺度作二进分割。对真实行，受扰动的 \(a,\pi i,pq,b,w\) 均是某一母整数的除数，门槛为正幂尺度。\(n\) 及中央端点直接计数。相对宽度 \(O(\Delta L^H)\) 的除数端带在门槛 \(T\) 处只涉及 \(O(A(\Delta L^H+1/T))\) 个母整数。对数权的变化由同一除数矩支付。选 \(F\) 足够大，端点和替换误差合计 \(O_J(AL^{-J})\)。格子对物理窗口的选取与 \(f,\sigma\) 无关。每格的 \(t\) 只要求粗糙、区间及与 \(A\) 互素。\(r,u,j,e,\sigma,f\) 连同 \(g=(rue[f,\sigma],A)\) 都在第二列。模数的二进尺度最后全部合回。两列及长列的分解重数为相应整数的固定阶除数函数乘 \(\tau(g)^{O(1)}\)。在所有格子和 \(g\) 上合计色散误差，按需提高精度即为 \(O_J(AL^{-J})\)。[261 的硬端点与分列处理](261-three-modulus-factors-on-the-smooth-composite-rows.md)

最后恢复单位中心的完整 \(f\) 前缀。固定左标签和 \(n\)，右标签中暂固定 \(r,c,u,j,e,t,\sigma\)。令 \(b_0=(f,\sigma),\ f=b_0 j_1,\ (j_1,\sigma)=1\)，这里只取 \(\mu(f)\ne0\)。置
\[
 q_0=rc\sigma,\quad g_0=(q_0,A),\quad q'=q_0/g_0,\quad A'=A/g_0,
 \qquad d=(j_1,A'),\quad j_1=d l .
\]
则 \(g=g_0d,\ q/g=q'l\)，其中 \(q=rc[f,\sigma]\)。固定 \(b_0\mid\sigma,\ d\mid A'\) 平方自由且 \((d,\sigma)=1\)。对 \(g_0d\mid n,\ g_0d\le W,\ (n/(g_0d),q')=1\)，中心中的剩余和除 \(\mu(b_0)\mu(d)\) 外精确为
\[
     \sum_{\substack{l\le D/(b_0d)\\ (l,\sigma A'n/(g_0d))=1}}
                         \frac{\mu(l)}{\varphi(q'l)} .               \tag{7}
\]
这里只要求 \(l\) 与列出的整数互素，允许 \(l\) 与 \(q'\) 有公共素因子。因 \(b_0\le\sigma=A^{o(1)},\ d\le W\)，真实上限 \(\ge A^{.03}\)。260 式 (7) 的无条件 Möbius 前缀界给 \(O_J(L^{-J}/\varphi(q'))\)。合计时 \(g_0,d\mid n\)，\(q_0=g_0 q'\) 上的其余标签数 \(\ll\tau(g_0q')^{O(1)}\)，\(\sum_{q'\le A^{O(1)}}\tau(q')^{O(1)}/\varphi(q')\ll L^{O(1)}\)。左标签的固定阶矩可求和。合并全部中心即得 (3)。[260 式 (7) 的卷积证明](260-two-prime-residuals-in-the-square-root-band.md)

## 利用 \(rw\le\sqrt A\) 改善最大素因子上限

为证 (2a)，在 (4) 前用同一 Rankin 估计删去 \(u>A^\varepsilon\)，把 \(f\le D\) 换为精确的 \(f\le D_r\)。\(r,f\) 属于同一列，(5) 仍成立。此时 \(r f\le A^\eta\)，故
\[
 w_0\le 1/2+\eta+o(1),\quad
 7/16-\varepsilon-o(1)\le\rho_0\le 7/16+o(1).
\]
两个方差指数分别至多为 \(127/128-\varepsilon+o(1)\) 与 \(1-7\varepsilon/4+o(1)\)。在 (7) 中先固定 \(r\)，把上限换为 \(D_r/(b_0d)\)，它仍至少为 \(A^{.03}\)。因此模型项仍有任意负对数幂的节省。对模型中非零的合数 \(w\)，若 \(t=P^+(w)>D_r\)，则 \(w/t\ge D_r+1>A^\eta/r\)，从而 \(t<rw/A^\eta\le A^{1/2-\eta}\)。当 \(t\le D_r\) 时上界也成立。这给出 (2a)。

在 \(a,r\) 同时独立遍历两个固定正宽指数窗时，(1) 有 \(O(L^2)\) 个尺度对。此时 (2a) 保留了全部尺度，所缺的是 \(\mathcal T(G_\varepsilon)=o(A)\) 对每个充分大的偶数成立。新上限的极限指数 \(57/128\) 比 261 的 \(7/16\) 高 \(1/128\)，余项还带 \(M_{D_r}(w)\)。Pascadi 关于不平衡卷积的推论 1.4 将剩余类限制在 \(|a_0|\le x^{175/389}\)，此处 \(a_0=A/g\asymp_{\log}x\)，故该推论不能直接填补这段。[Pascadi，推论 1.4](https://arxiv.org/html/2611.34917v1#S1)

## 复核

在仓库根目录运行以下命令。

    python -B collab/codex/check_262.py

脚本核对了 7,650 个有理数单位中心、5,280 个余因子差分、3,579 个素数替换恒等式、272 组禁类以及 1,896 组相位，其中 1,320 组的粗糙模因子与其余因子有公因子。219 条缩放方程行同时核对了固定与移动截止的带符号恒等式。锁定的 Lean 4.36.0 编译通过八条局部引理，公理输出只涉及 propext、Classical.choice、Quot.sound。筛、色散和渐近估计见本文书面证明。[整数复算](check_262.py) · [Lean 引理](SwitchedEndpointSemiprime.lean)
