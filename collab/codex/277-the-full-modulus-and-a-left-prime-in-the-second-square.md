# 第一次平方固定整个模数，第二次平方留一枚左素数

## 1. 逐偶数结论

令 \(A\) 为充分大的偶数，\(L=\log(2A)\)，\(U=\lfloor A^{1/16}\rfloor\)，
\(I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\)。下文的指数区间以 \(A\) 为底。取
\[
\begin{array}{c|cccc|ccc}
 &a&p_1&p_2&p_3&T_1&T_2&e\\ \hline
 \text{下端}&.199&.199&.204&.394&.229&.249&.059\\
 \text{上端}&.201&.201&.206&.396&.231&.251&.061 .
\end{array}
\]
六枚素数的区间均闭，\(e\) 遍历整个整数闭区间。置 \(v=p_1p_2p_3,\ b=T_1T_2\)，照 [275](275-the-full-e-window-with-two-right-primes.md) 保留 \(\log_A b\in[.479,.481]\)。则对任意固定 \(J>0\)，
\[
 \boxed{\left|
 \sum_{\substack{av+bet=A,\ av\in I_A,\ v>U,\ t\ge1\\
      (av,A)=(b,A)=1,\ \text{上述各窗}}}
       (\log v)(\log b)\mu(e)\right|\ll_J A L^{-J}.}                 \tag{1}
\]
这里 \(p_1<p_2<p_3,\ p_3<p_1p_2\) 自动成立，允许 \(a=p_1\)。在 274 的合数表示中还应乘 \(M_{\lfloor\sqrt v\rfloor}(v)C_F(b)=-2\)。式 (1) 对这一常数倍同样成立。

事实上可以把两枚右素数换成任意正整数 \(b\)，支于 \([A^{.478},A^{.482}]\)，乘任意 \(|\gamma_b|\le L^C\tau(b)^C\) 的权，常数再依 \(C\)。于是也可去掉父窗，或直接取该区间内的素数 \(b\)。证明不用 GRH，也不用 274 的四阶矩改进。

令 \(d=p_3,\ s=a,\ m=p_1p_2\)。[Maynard 第 3.3 节](https://arxiv.org/pdf/2006.06572#page=6) 回顾的 Bombieri–Friedlander–Iwaniec 排列恰可让 \(m\) 比 \(d\) 长。对 \(m,q=be\) 平方，保留 \(ds\) 在里面。在两份 \(ds\) 的差中换到互补除数，第二次平方时把 \(s\) 与频率留在里面。这样没有把 \(T_1,T_2\) 中任何一枚用作第二次平方的内变量。下面核对随 \(A\) 增长的平移、完整模数比 \(m\) 长的误差，以及不能随意删除的同余。

## 2. 方差与两个中心项

在 \(s,d,m,q\) 的二进块上分别记尺度 \(S,D,M,Q\)，令 \(N=DS\)。允许端点有 \(o(1)\) 指数误差，\(MN\asymp_{\log} A\) 表示比值及其倒数均为固定对数幂以内。本篇使用
\[
\begin{gathered}
 .199\le\log_A S\le .201,\qquad .394\le\log_A D\le .396,\qquad
 .403\le\log_A M\le .407,\qquad .537\le\log_A Q\le .543,\\
 F=N/Q,\qquad H=L^4 Q/M,\qquad
 .050\le\log_A F\le .060,\qquad .130\le\log_A H\le .140 .             \tag{2}
\end{gathered}
\]
\(F\) 在本文专指差商的尺度。取 \(\alpha_u\) 为 \(u=ds\) 的两个素数子区间的乘积指标，两枚均不整除 \(A\)。表示唯一。令
\[
 P_q=\frac{1}{\varphi(q)}\sum_{(u,q)=1}\alpha_u,\qquad
 B_q(m)=\sum_u\alpha_u\mathbf1_{mu\equiv A\bmod q}.
\]
取非负光滑大权 \(w,\psi\) 支于正半轴固定紧区间，分别覆盖 \(q,m\) 块，取与 [266](266-both-marked-primes-in-the-endpoint-dispersion.md) 相同的 Fourier 衰减 \(O(\exp(-c\sqrt{|x|}))\)。对任意固定 \(J_1>0\) 要证
\[
 V=\sum_{(q,A)=1}w(q/Q)\sum_m\psi(m/M)
               | B_q(m)-\mathbf1_{(m,q)=1}P_q|^2
            \ll_{J_1} \frac{MN^2}{Q} L^{-J_1}.                       \tag{3}
\]
这里 \(q\) 已用非负性扩到全块，故 \(q\) 可能含 \(d\) 或 \(s\)。

**完整周期。** 写 \(B_{q,j}=\sum_{u\equiv j\bmod q}\alpha_u\)。用一整周期的均值乘 \(M\int\psi\)，得
\[
 M\int\psi\ \sum_{(q,A)=1}\frac{w(q/Q)}q
                         \sum_{j\bmod q}^{*}|B_{q,j}-P_q|^2 .
\]
确实 \(m\mapsto A\bar m\) 置换单位类。内方差对 \(q\ll Q\) 的和为
\(\ll_{J_1} N^2 L^{-J_1}\)。说明如下。特征正交后对非主特征换成本原导子 \(h>1\)。本原和之外由 \(\sum_{t\mid(q,u)}\mu(t)\) 产生的 \(t>1\) 项，按 [276 式 (3)](276-using-composite-divisors-of-the-right-variable.md) 的大筛计算，平方合计至多
\[
 A^{o(1)}\sum_{A^{.199}\le t\ll Q}
       t^{-1}\big((N/t)^2+(N/t)(Q/t)\big)\ll N^2 A^{-.398+o(1)} .
\]
这里 \(t\) 与 \(h\) 互素，\(\sum_{ht\mid q,\ q\ll Q}1/\varphi(q)\ll L/(\varphi(h)\varphi(t))\)。对 \(t=1\) 单独处理以免引入任意小幂。小导子 \(h\le L^{C_1}\) 在一枚素数上用 Siegel–Walfisz，删去整除 \(A\) 的素数仅动 \(O(L)\) 项。大导子 \(h\asymp R\) 的总贡献由乘性大筛为 \(\ll L^{O(1)}(N^2/R+NR)\)。取 \(C_1\) 充分大并用 \(Q/N\) 的幂节省即得。两项标准输入见 [270 式 (5)](270-the-common-modulus-and-the-right-prime.md)。

**双中心与混合项。** 双中心的取均值误差由单位条件容斥至多为 \(A^{o(1)}N^2/Q\)。混合项不能逐模用 \(O(1)\) 的格点误差。在 \(m\) 上 Poisson，零频就是周期均值。写 \({\rm e}(x)=\exp(2\pi i x)\)，\({\rm e}_c(x)={\rm e}(x/c)\)。非零项在互反后为
\[
 M\!\sum_{u,u'}\alpha_u\overline{\alpha_{u'}}
 \sum_{0<|h|\le H}\ \sum_{(q,Auu')=1}
 \frac{w(q/Q)}{q\varphi(q)}
 \widehat\psi(hM/q)\,{\rm e}(Ah/(uq))\,{\rm e}_u(-Ah\bar q),           \tag{4}
\]
下文省去 Fourier 衰减给出的 \(O(A^{-10})\)。保留 \((q,u)=1\)，展开 \((q,Au')=1\) 的容斥及 \(q/\varphi(q)=\sum_{j\mid q}\mu^2(j)/\varphi(j)\)。写 \(q=r k\)，\(r\) 为两除数的最小公倍数，与 \(u\) 互素。展开的系数绝对值之和至多 \(A^{o(1)}\)。除 \(Q^{-2}\) 后，光滑权的上界与总变差皆为对数幂，因为 \(|Ah/(uQ)|\ll L^{O(1)}\)。对 \(k\) 在模 \(u\) 下补全，长度 \(O(Q/r)<u\)，由 [Weil 界](https://arxiv.org/html/2404.04239#S3) 得 \(O(A^{o(1)}\sqrt N)\)，因 \((Ah,u)=1\)。故 (4) 相对 \(MN^2/Q\) 的比值至多
\[
                  A^{o(1)}H\sqrt N/Q\le A^{-.1045+o(1)} .
\]

## 3. 互补除数与平移的素因子

只余 \(B_q(m)\overline{B_q(m)}\) 减其周期均值。两份 \(u\) 写成 \(c\) 和 \(ds\)，本节起 \(c\) 是第一份左乘积。两份相等时，真项与周期项各为 \(O(A^{o(1)}MN)\)。真项固定 \(m,c\) 后按 \(q\mid A-mc\) 计数，因 \(c>1,\ (c,A)=1\) 故差不为零。两份不同时
\[
       c-ds=q f,\qquad 0<|f|\ll F,\qquad (c,ds)=1.
\]
最后一点由 \((c,q)=1\) 且 \(c\) 的每枚素因子都超过 \(|f|\) 得出。反过来有此等式及 \((c,ds)=1\) 即保证 \((q,cds)=1\)。真项此时只要求 \(m\equiv A\bar c\bmod q\)。非零频率的相位为
\[
  {\rm e}_q(Ah\bar c)
      ={\rm e}(Ah/(cq))\,{\rm e}_c(Afh\,\overline{ds}).               \tag{5}
\]

取 \(\xi=1/10000\)。把 \(f\) 写为 \(\pm\delta g\)，其中 \(\delta\mid A^\infty,\ (g,A)=1,\ g>0\)。不超过 \(A^{O(1)}\) 且只含 \(A\) 的素因子的整数有 \(A^{o(1)}\) 个，见 [271 式 (7)](271-the-square-root-cutoff-for-the-long-variable.md)。下面两步都对真计数与其均值做，完成以后才截去 Poisson 尾项。

* 舍去 \(\delta>A^\xi\)。真项固定 \(m,c\)，按 \(q\mid A-mc\) 选 \(q\)，第二份 \(ds\) 至多有 \(O(1+N/(Q\delta))\) 种，因 \(ds\equiv c\bmod q\delta\)。均值先固定 \(c,q\)，用同一计数乘 \(M/q\)。总费用相对 \(MN^2/Q\) 为 \(O(A^{o(1)}(A^{-\xi}+Q/N))\)。
* 对剩余项用 \(\sum_{t\mid(A,q)}\mu(t)\) 展开 \((q,A)=1\)，保留 \(q\mid c-ds,\ (c,ds)=1\) 和单个左素数不整除 \(A\)。即使 \(q\) 与 \(A\) 不互素，此时仍是同一个格点条件 \(m\equiv A\bar c\bmod q\)。舍去 \(t>A^\xi\) 时，真项有 \(t\mid m\)，对 \(m\) 计 \(O(M/t)\) 个，再用除数法取 \(q\)，第二份至多 \(O(N/Q)\) 种。均值内 \(q\) 的个数至多 \(O(Q/t)\)。两项合计相对费用为 \(O(A^{-\xi+o(1)})\)。

现在固定 \(\delta,t\le A^\xi\)，以及 \(f\) 的符号。对 \(g\asymp G\) 切块，\(1\le G\ll F/\delta\)，允许第一块含 1。由 (5) 和 Poisson，提出 \(M/Q\) 后要把
\[
 \sum_{\substack{g,c,d,s;\ (g,A)=1,\ (c,ds)=1\\
                  q=(c-ds)/f\in\mathbb Z,\ t\mid q}}
 \alpha_c\overline{\alpha_{ds}}
 \sum_{0<|h|\le H}
        W_{c,h}(q/Q)\,{\rm e}_c(\pm A\delta g h\,\overline{ds}),
 \quad W_{c,h}(q/Q)=\frac Qq w(q/Q)\widehat\psi(hM/q)\,{\rm e}(Ah/(cq))          \tag{6}
\]
压到 \(N^2\) 乘一个节省因子。定义 \(W\) 在支撑外为零。这里 \(d,s\) 各按本身的素数标签求和。

**分离与第二次平方。** 把 \(s\) 按模 \(\delta t\) 分开，固定其余类 \(b_0\)。共至多 \(A^{2\xi}\) 类。此时 \(q\) 为 \(t\) 的整数倍等价于
\[
                c\equiv db_0\bmod \delta t,\qquad ds\equiv c\bmod g.
\]
第一式只涉及外变量。第二式必须保留在平方内。

对固定 \(c,d,g\)，可在 \(s,h\) 上作二重分部求和，以对数幂乘任意子矩形和的最大值代替加权和。事实上 \(q/Q\) 关于 \(s\) 单调仿射，在支撑上归一化变量 \(q/Q,h/H\) 的一阶偏导和混合偏导都只费对数幂。故总变差没有 \(F/G\) 的损失。对子区间指示在长度分别 \(O(S),O(H)\) 的循环群上作有限 Fourier 展开，取足以不绕回的长度。第 \(j\) 个系数的绝对值对所有端点一致为 \(O(1/(1+|j|))\)，用绝对值最小的代表。故求外列绝对值之和时，可先把上界与外标签无关的这一调和权提出。只须处理固定 \(|\lambda_s|,|\eta_h|\le1\)，其中 \(\lambda_s\) 支于原素数列和固定余类，特别是 \((s,A)=1\)。

外列 \(g,c,d\) 至多 \(O(GND)\) 项。Cauchy 后在非负平方中放宽 \(c,d\) 到固定非负光滑大权 \(w_1,w_2\)，删第一式，保留 \((c,g)=1\)（原来 \(g\) 比 \(c\) 的素因子小）。所得平方和为
\[
 \mathcal W_G=
 \sum_{\substack{g\asymp G\\ (g,A)=1}}
 \sum_{\substack{c,d\ge1\\ (c,g d)=1}} w_1(c/N)w_2(d/D)
 \left|\sum_{\substack{s\sim S,\ (s,c)=1\\ds\equiv c\bmod g}}
       \lambda_s\sum_{0<|h|\le H}\eta_h\,
                  {\rm e}_c(A\delta g h\,\overline{ds})\right|^2.      \tag{7}
\]
负号可取共轭。目标尺度取
\[
            \mathcal D_G=\frac{N^4}{GND}=\frac{D^2 S^3}{G}.
\]
下文证明 \(\mathcal W_G/\mathcal D_G\le A^{-.007+o(1)}\)，开平方后足以支付全部 \(\delta t\) 个余类。

## 4. 保留同余的补全

展开 (7)，两份内标签写为 \(s,h\) 和 \(s',h'\)。因 \((c,g)=1\)，必有
\[
 s'\equiv s\bmod g,\quad d\equiv c\bar s\bmod g,\quad
 z_1=ss',\quad k=hs'-h's .
\]
若 \(k=0\)，由 \(2H<\min(s,s')\) 得 \(s=s',h=h'\)。每个 \(c,g,s\) 至多有 \(O(D/G)\) 个 \(d\)，故这一部分的比值为
\[
       \ll \frac{NDSH}{\mathcal D_G}
       =\frac{GH}{S}\ll_{\log}\frac{D^2 S}{A}
       \le A^{-.007+o(1)}.                                           \tag{8}
\]
在此处若把 \(d\) 的同余直接删掉，计数将多出 \(G\)。

若 \(k\ne0\)，固定 \(g,s,s',h,h',c\)，对 \(d\) 作 Poisson，得到
\[
 \frac D{g c}\sum_{j\in\mathbb Z}
    \widehat w_2\left(\frac{jD}{gc}\right)
    {\rm e}_g(j\bar s)\ S(A\delta k\,\overline{z_1},j;c),
        \qquad (c,g z_1)=1 .                                        \tag{9}
\]
模 1 的指数函数取 1。这里 \(S(a,b;c)=\sum_{y\bmod c}^{*}{\rm e}_c(a\bar y+b y)\)。确实，令 \(x=d\bmod c\)，则 \(d/(gc)\equiv x\bar g/c+\bar s/g\bmod 1\)。原相位为 \({\rm e}_c(A\delta g k\overline{z_1 x})\)，换 \(x=gy\bmod c\) 即得 (9)。特别是 \({\rm e}_g(j\bar s)\) 与 \(c,k\) 都无关。

当 \(s\ne s'\)，由 \(g\mid s'-s\) 知 \((g,s,s')\) 总数为 \(O(A^{o(1)}S^2)\)。相等时有 \(O(GS)\) 个位置。零频 \(j=0\) 用 Ramanujan 和及 \(\sum_{c\asymp N}(A\delta k,c)/c\le A^{o(1)}\)，贡献除以 \(\mathcal D_G\) 至多
\[
               A^{o(1)} \frac{D S^2 H^2/G}{\mathcal D_G}
                    = A^{o(1)} H^2/(DS) .
\]
非零频用同样的快速衰减大权截到 \(0<|j|\ll GS L^4\)。

固定 \(g,s,s'\)，分开符号，按 \(0<|k|\asymp K\ll K_0=8HS\) 合并频率，把 \(\eta_h\overline{\eta_{h'}}\) 合到指标 \(\delta |k|\) 上成为系数 \(b_{\delta |k|}\)。有
\[
 \|b\|_2^2\ll H^2(1/H+K/K_0)
         \begin{cases}1&s\ne s',\\ H&s=s'.\end{cases}                \tag{10}
\]
给定 \(h\) 可取 \(O(1+K/S)\) 个 \(h'\)。不同素数时 \(k\bmod s\) 唯一确定 \(h\)，从而确定 \(h'\)。相等时重数至多 \(2H\)。

## 5. 固定大平移的谱界

列出所用的二阶界。若 \(q_* = r t_*,\ (r,t_*)=(A,q_*)=1\)，\(j\asymp J_0,n'\asymp K'\) 为正，\(J_0,K'\ll q_*\)，则
\[
 \left|\sum_{j,n'} a_j b_{n'}\!
   \sum_{\substack{c'\ge1\\ (c',r)=1}}
    \frac{S(An'\bar r,\pm j;t_*c')}{t_*\sqrt r\,c'}
    \Phi\!\left(\frac{4\pi\sqrt{An'j}}{t_*\sqrt r\,c'}\right)\right|
 \ll_\varepsilon A^{\vartheta+\varepsilon}
       (1+X+X^{-2\vartheta})\,\|a\|_2\|b\|_2,\qquad \vartheta=7/64.     \tag{11}
\]
\(\Phi\) 光滑支于 \(x\asymp X\)，\(\Phi^{(i)}\ll_i X^{-i}\)，所有尺度及其倒数至多 \(A\) 的固定幂。

这里给出从标准谱大筛到 (11) 的推导。用 [Pascadi 第 3 节引理 B、D、H 及命题 E](https://arxiv.org/html/2404.04239#S3)，特别是 (3.12)、(3.19)–(3.21)。两个尖点为 \(\infty,1/t_*\)，参数 \(\mu(\mathfrak a)\) 均为 \(1/q_*\)。高度 \(V_0\ge1\) 以内，各谱的归一化 Fourier 系数 \(R_{f,\mathfrak a}(n)\) 服从
\[
 \sum_f^{V_0}\left|\sum_{n\asymp B}c_n R_{f,\mathfrak a}(n)\right|^2
     \ll_\varepsilon (A V_0)^\varepsilon (V_0^2+B/q_*)\|c\|_2^2 .
\]
归一化即引理 H 的三种平方和，连续谱含积分。先对两尖点 Cauchy。只有 \(\infty\) 一侧要处理指标 \(An'\)，在此侧取层外 Hecke 算子的共同本征基。用
\[
 R_{f,\infty}(An')=\sum_{v_0\mid(A,n')}
       \mu(v_0)\lambda_f(A/v_0) R_{f,\infty}(n'/v_0).
\]
这是层外 Hecke 乘法的 Möbius 反演，适用于旧形式，不需 \(R_{f,\infty}(1)\ne0\)。连续谱可在每个实谱参数的重数空间内换酉基，不改变平方和。层外本征值在离散谱由 Kim–Sarnak 与 Deligne 界至多 \(\tau(u)u^\vartheta\)，连续谱至多 \(\tau(u)\)，见 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3) 和 [Young 第 4、8 节](https://arxiv.org/abs/1710.03624)。故按 \(v_0\mid A\) 分组后大筛所用的实际长度为 \(K'/v_0\)，损失至多 \(A^{\vartheta+o(1)}\) 在平方根之外。两个范数合计的高度代价为 \(V_0^{2+\varepsilon}\)。常规谱由 \(V_0^{-5/2}+X V_0^{-3}\) 的 Bessel 衰减合计，低处的对数损失可吸收。例外谱用 \(|\Im\kappa|\le7/64\) 得 \(1+X^{-2\vartheta}\) 乘至多对数幂。这就证明 (11)。

## 6. 非零谱项与原窗

在 (9) 保留 \((c,z_1)=1\)，对 \((c,g)=1\) 展开 \(\sum_{t_*\mid(c,g)}\mu(t_*)\)，置 \(c=t_*c'\)。在 (11) 中取
\[
 r=z_1,\quad q_*=z_1t_*,\quad J_0\asymp |j|\ll_{\log}GS,\quad
 K'=\delta K,\qquad
 X=\frac{4\pi\sqrt{A\delta K J_0}}{\sqrt{z_1}N}
      \asymp_{\log}
        \left(\frac{\delta G}{F}\frac K{K_0}\frac{J_0}{GS}\right)^{1/2}.
\]
\(t_*\mid g,\ (g,A)=1,\ g<\min(s,s')\)，故 \((r,t_*)=(A,q_*)=1\)。这里 \(r\) 可以是素数平方。又 \(J_0,K'\ll S^2\)，因 \(G\ll F\) 且 \(\delta\le A^\xi\)。前因子 \(D/(gc)\) 导致 (11) 外乘 \(D\sqrt{z_1}/g\asymp N/G\)，没有 \(t_*\) 损失。为将 \(w_1(c/N)\widehat w_2(jD/(gc))\) 放进 (11)，写 \(u=|j|/J_0,\ v'=|k|/K,\ x=4\pi\sqrt{A\delta|k j|}/(\sqrt{z_1}c)\)，有 \(c/N=\sqrt{uv'}/(x/X)\)。在固定紧区间给 \(u,v'\) 加光滑帽，作二重 Fourier 展开，保留 \(x/X\) 为第三个变量。各归一化导数由快速衰减一致控制，故 Fourier 系数连同所需有限阶导数可任意次衰减。每项的 \({\rm e}_g(j\bar s)\) 可直接放入 \(a_j\)。这样只用到 \(\|a\|_2\ll\sqrt{J_0}\) 与 (10)。

因为 \(2\vartheta<1,\ K_0^{2\vartheta}/H\le A^{(7/32)(.341)-.130+o(1)}\ll1\)，对 \(J_0,K\) 合计以后，\(\sqrt{J_0}\|b\|_2(1+X+X^{-2\vartheta})\) 在不同素数时至多
\[
              L^{O(1)}\sqrt{GS}\,H(F/G)^\vartheta .
\]
相等时再乘 \(\sqrt H\)，由 \(G S\sqrt H\ll S^2\) 可与不同素数一起计。结合 (11) 与位置数，所有非零谱项满足
\[
 \begin{split}
 \frac{|\mathcal W_{G,*}|}{\mathcal D_G}
 &\ll_\varepsilon
  A^{\vartheta+\varepsilon}
  \frac{S^2(N/G)\sqrt{GS}\,H}{D^2 S^3/G}(F/G)^\vartheta\\
 &\ll_\varepsilon
      A^{\vartheta+\varepsilon}\frac{H\sqrt{FS}}{D}.
 \end{split}                                                         \tag{12}
\]
末步用了 \(G\ll F\) 和 \(\vartheta<1/2\)，涵盖 \(g=1\)。在任意小的幂损失前，最坏指数至多
\[
         7/64+.140+(.060+.201)/2-.394=-.014125 .
\]
合并 (8) 即得 (7) 后的界。在 (6) 中，每个余类至多花 \(N^2 A^{-.0035+o(1)}\)，支付余类个数、二进块和 \(\delta,t\) 的求和后仍有幂节省。大 \(\delta,t\) 与相同左乘积的费用也有幂节省。加回周期均值、混合项和双中心，得 (3)。

**复原。** 先删去 \(av<A/L^{C_0}\)，只用固定阶约数矩即可，因 \(n=av\) 上全体标签绝对值之和至多 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\)。保留 \((be,A)=1\)，这在真项由 \((n,A)=1\) 强迫。在 \(a,p_3,m\) 用相对宽 \(L^{-C_2}\) 的物理区间，只留完全满足 \(n\in I_A,\ n\ge A/L^{C_0}\) 的格。穿界的母整数 \(n\) 在固定端点的 \(O(AL^{-C_2})\) 邻域，仍由 Cauchy 和固定阶约数矩支付。\(m\) 自己携带 \(p_1,p_2\) 的所有条件及 \((m,A)=1\)。拆 \(\log v=\log m+\log d\)，在 \(d\) 上分部求和即可使用素数子区间版本。格数为固定对数幂。

在 \(q=be\) 的二进块内合并 \(\gamma_b(\log b)\mu(e)\)，其绝对值以固定对数幂及约数幂为界。真项在 \(m,q\) 上用 Cauchy 和 (3) 换成 \(\mathbf1_{(mu,q)=1}/\varphi(q)\) 的单位中心，误差至多 \(L^{O(1)}(MQ)^{1/2}V^{1/2}\)。取 \(J_1\) 足够大即可支付全部格。中心项先按 \(b,e\) 拆回并合并所有 \(q\) 块。对每个固定 \(n,b\) 用 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md)
\[
 \sum_{\substack{A^{.059}\le e\le A^{.061}\\ (e,An)=1}}
       \mu(e)\frac{\varphi(b)}{\varphi(be)}\ll_B L^{-B}
                  \qquad ((n,b)=1)
\]
及 \(\sum_{b\le A}\tau(b)^C/\varphi(b)\ll L^{O_C(1)}\)。这一步用整个 \(e\) 窗，没有对 \(e\) 的分解附加条件。恢复实端点与全部标签后即得 (1)。

以上只处理指定的左尺度。靠近 \(p_3^2=v\) 时 (8) 的固定余量可能消失，单凭 (1) 不能删除 275 式 (10) 的全体，更不能推出冻结命题。

## 7. 逐组取绝对值和活动端点

其实 (1) 可以先对每一组 \((p_1,p_2,b)\) 取最大绝对值。令 \(b\) 遍历指数在 \([.478,.482]\) 的整数，仍有 \((b,A)=1\)。给定外组，记 \(Z_{p_1,p_2,b}(\mathcal I)\) 为 (1) 固定这三个标签后对 \(a,p_3,e,t\) 求和的结果，附加
\[
        a\in I_s,\quad p_3\in I_d,\quad e\in I_e,\quad
                    t\in I_t,\quad av\in I_n .
\]
五个区间组成 \(\mathcal I\)，允许独立选择，在原来的各窗内取交集。保留所有单位条件与对数权。对任意固定 \(C\ge0,\ J>0\)，有
\[
 \boxed{\sum_{p_1,p_2,b}\tau(b)^C
            \max_{\mathcal I}|Z_{p_1,p_2,b}(\mathcal I)|
                          \ll_{C,J} A L^{-J}.}                        \tag{13}
\]
例如可先把 \(b\) 限制到指定的 \(T_1T_2\)，且只考虑整个 \(e\) 窗。式 (13) 不要求不同外组有符号抵消。它仍未给出每个单独外组相对于自身长度的节省。

**线性化和换中心。** 每组只有有限种整数端点效果，任选实现最大值的区间并给整组乘一个符号使结果非负。因为两枚素数窗互不相交，\(m=p_1p_2\) 唯一确定有序的 \(p_1,p_2\)。所选端点与符号均可以看成 \(m,b\) 的函数。照第 6 节删去 \(n=msd<A/L^{C_0}\)。把 \(I_t\) 换成正整数端点 \([T_-,T_+]\subset[1,A]\)，空组略去。固定 \(m,b,e\) 后，除了 \(s,d\) 各自的区间和 \(e\in I_e\)，全部活动限制只是
\[
 n\in I_n\cap I_A\cap[A/L^{C_0},A]\cap
                        [A-beT_+,A-beT_-].                            \tag{14}
\]
真行上整数 \(t\) 的存在由 \(msd\equiv A\bmod be\) 与 (14) 恰好刻画。

在 \(s,d\) 各用相对宽至多 \(\Delta=L^{-C_2}\) 的格。对每个 \(m,b,e\)，第一类格完全满足这两个区间及 (14)，第二类格有交但不完全满足，其余略去。判定用连续矩形与原素数窗之交，不含素性与互素测试。对第一类保留符号和 \(\mu(e)\)，对第二类用正权 1 覆盖整格并给对数权取上界。两者均可用 (3) 换中心。事实上，对每个固定 \(s,d\) 格，外权可任意依赖 \(m,b,e\)。合并 \(q=be\) 后其绝对值仍至多 \(L^{O_C(1)}\tau(q)^{C+1}\)，故在 \(m,q\) 的二进块上平方和至多 \(MQ L^{O_C(1)}\)。每个用到的块仍有 \(MN\asymp_{\log} A\)。在第一类中 \(\log d\) 照旧分部求和，格的分类不随分部端点改变。于是两类的总误差都可以取为 \(O_{C,J}(AL^{-J})\)。

**第一类的中心。** 对固定 \(m,b\) 和整格，记 \(n_-,n_+\) 为格内 \(msd\) 的两个极值。关于 \(e\) 的附加条件恰为
\[
          e\in I_e,\qquad
          b e T_+\ge A-n_-,\qquad b e T_-\le A-n_+ .
\]
故合并二进块后仍是原窗中的一个区间，允许为空。对任意非空子区间，270 式 (10) 由两个前缀相减一致成立。事实上较低端点减一仍至少是 \(A^{.059}-1\)，[268 式 (8)](268-the-prime-pair-and-the-short-mobius-divisor.md) 及 270 的局部因子修正对这样的前缀一致。对每个固定 \(m,b,s,d\) 作此求和，再合计其余标签，即得任意对数节省。

**第二类的中心。** 固定 \(m,b,e\)。每个穿界格接触 \(s,d,n\) 三者某一项的区间端点。该项在整个格中的最大最小比值至多 \((1+\Delta)^2\)，且 \(msd\le 2A\)。若端点属于 \(s\) 或 \(n\)，固定 \(d\) 后，所有相应 \(s\) 落在有界多个长度 \(O(\Delta A/(md))\) 的区间中。又 \(d\le 2A/(m A^{.199})\)。若端点属于 \(d\)，交换两列。故每组的穿界格内全部整数对数至多
\[
              \ll (A/m)(\Delta L+A^{-.199}).
\]
此处在整组上计一次，未乘总格数。乘上 \(1/\varphi(be)\) 和原权的绝对值上界，再用 \(\sum_{m\le A}1/m\ll L\) 与
\(\sum_{b e\le A}\tau(b)^C/\varphi(be)\ll L^{O_C(1)}\)，得到 \(O(A(\Delta+A^{-.199})L^{O_C(1)})\)。取 \(C_2\) 足够大，最后才选 (3) 中的 \(J_1\)，便得 (13)。原始结论 (1) 用到的正是完整的 \(e\) 窗。

## 8. 复核

[复算程序](check_277.py) 在仓库根目录用 `python -B collab/codex/check_277.py` 执行。完整周期覆盖 8,671 个位置，含 70 个非单位标签。互反与差商检验 65,751 次，有限 Fourier 补全 2,286 次（含 1,164 次 \(s=s'\)），频率对 7,400 个。32 个指数角点同时代入 \(G\le F\) 时，(12) 第一行的最坏指数为 \(-29/1600\)，优于分别取上界的 \(-.014125\)。

另以三个小偶数的整数模型作有理数复核，先直接按 \(e\mid (A-mu)/b\) 算带符号和，再按 \(q=be\) 合并并把中心还原为 270 式 (10) 的乘积。包括 17 个正标签、254 个负标签，其中 74 个满足 \((b,e)>1\)。在 1,119 个 \((A,q)\) 位置，对式 (3) 逐个比较直接平方与完整周期、双中心、两份混合项、相等项和非零差商项的合计。有限 Fourier 反演用 \(\sum_{h=1}^{q-1}{\rm e}_q(hj)=q\mathbf1_{q\mid j}-1\)，保留所有频率。168 个非零差商标签中 144 个来自 \((A,q)>1\)，由 \(t\) 容斥恰好消去。模型只核对恒等式，没有用小数值模拟渐近窗。

[Lean 局部引理](LeftPrimeFullModulus.lean) 用[锁定的 Lean 4.36.0 环境](../../docs/reproduce.md)检查。13 条引理均通过，覆盖 (5) 清分母的整除式、(9) 的模逆元换元、尺度计算及式 (13)–(14) 的活动端点。公理输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。数值复算与这些局部引理均不替代解析估计的书面证明。
