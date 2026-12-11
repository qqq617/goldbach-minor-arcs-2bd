# 平方根端点两枚右素数的逐偶数估计

取 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ C_A=\lfloor\sqrt A\rfloor\)。令 \(s=T_1,t=T_2,\ w=st,\ b=rst,\ n=apq\)。记 \(S(A)\) 为下列行上的
\[
                  \sum M_U(a)M_U(c)\log(pq)\log b,\qquad
                  M_U(x)=\sum_{i\mid x,\ i\le U}\mu(i).
\]
保留 \(apq+cb=A,\ p\le q,\ b\nmid A,\ C_Ae^{-L^{1/60}}<b\le C_A\) 和 \(n\in(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\)。\(p,q,r,s,t\) 均为素数，\(a,p,q,r,s,t,w\) 的闭指数窗中心依次为 \(.20,.40,.40,.02,.23,.25,.48\)，半宽均为 \(.001\)。保留 \(P^+(n),P^+(A-n)\le A^{.49}\)。标记集为 \(\mathcal P=(\exp(L^{1/2000}),\exp(L^{1-1/2000})]\cap\mathbb P\)。\(a,c\) 各有 \(>\lfloor\ell/2000\rfloor\) 枚不同标记，且标记数之和严格介于 \(\ell/4\) 与 \(11\ell/2\) 之间。这是 263 第三行在指定窗口内的和，额外的 \(M_{\lfloor A^{1/16-\varepsilon}/r\rfloor}(st)\) 恒等于 1。[263 的整数行及原符号](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

对每个固定 \(J>0\)，每个充分大的偶数 \(A\) 都满足
\[
                         |S(A)|\ll_J A L^{-J}.                         \tag{1}
\]
若将 \(\log(pq)\)、\(\log b\) 中的任意一项或两项取成 1，(1) 同样成立。这两个物理权只用于分格和固定对数幂的系数上界。证明将 \(s\) 独立放在一列，\(t\) 留在另一列。两次 Cauchy 后，固定平方展开中来自两份 \(s\) 列的素数 \(d,d'\)。对光滑长变量作一次 Poisson，将大平移放到 Kuznetsov 公式的固定指标，再用固定指标的谱二次矩。

## 原整除条件与方差

可先限 \(A/L^{C_J}\le n,A-n\)，并取 \((b,A)=1\)。前者的例外母整数数目为 \(O(A/L^{C_J})\)，后者要求某枚 \(\ge A^{.019}\) 的 \(A\) 的素因子整除 \(A-n\)。原权及下述各类标签的绝对和在每个母整数上由 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 支配，其平方和为 \(O(AL^{O(1)})\)。同理可去掉整除 \(A\) 的标记，或标记的平方整除母整数的例外。左边在 \(a\) 中按实际标记数等分选一枚 \(\pi\)，写 \(a=\pi a_1\)。原左权精确成为 \(\sum_{i\mid a_1,\ U/\pi<i\le U}\mu(i)\)。右侧可以先撤去 \(P^+(c)\le A^{.49}\)，因为若 \(P>A^{.49}\) 整除 \(c\)，则 \(1<c/P<U<P\)，这里用到了右标记，因而 \(M_U(c)=0\)。[261 的母整数估计](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [262 的标记及硬端点](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

固定左标记数，按 261 的有限二项反演把右标记条件写成 \(\sigma\mid c\) 的和，\(\sigma\) 为至多 \(C'_J\ell\) 枚标记之积，\(\sigma=A^{o(1)},\ (\sigma,Ab)=1\)。反演尾为 \(O_J(AL^{-J})\)。展开 \(e\mid c,\ e\le U\) 的 \(\mu(e)\)，置 \(i_0=(e,\sigma),\ g=(e,A),\ e=i_0g l\)。于是 \(i_0\mid\sigma,\ g\mid A,\ (l,\sigma A)=1,\ l\le U/(i_0g)\)。真项要求 \(g\mid n\) 和
\[
       m\pi\equiv a_0\pmod{ys},\qquad
       m=(a_1/g)pq,\quad a_0=A/g,\quad y=rt\sigma l .               \tag{2}
\]
可取 \(g\le\exp(C''_J\ell^2)\)，较大 \(g\) 用 \(g\mid(A,n)\) 及 261 的倒数除数尾支付。两枚左大素数也可取不整除 \(A\)，所以 \(g\mid a_1\)。\(i_0,\sigma,l\) 的系数、精确上限和两枚素数 \(r,t\) 都在 \(y\) 列；\(s\) 列是真素数。两列可有公共素因子。独立区间上的重数至多为固定阶除数函数乘固定对数幂，长列可另带 \(\tau(g)^{O(1)}\)。

用相对宽度 \(L^{-F}\) 的格分离 \(a,n,b,w,\pi i\) 的乘积条件和原对数，\(F\) 依精度选取。真项的除数端带在正幂门槛 \(D\) 处只涉及 \(O(A(L^{-F}+1/D))\) 个母整数，中央加法端点用 \(O(AL^{-F})\) 的加宽，按需容许 \(L^{C_J}\) 损失。格子对物理窗口的决定独立于 \(i_0,\sigma,l\)。\(p\le q\) 留在长列。全部物理格、二进尺度及标记数的组合只有 \(L^{O_J(1)}\) 个。以下证明每个这样的格上可以任意负对数精度把 (2) 换成单位中心。[261 式 (3)、(10)](261-three-modulus-factors-on-the-smooth-composite-rows.md)

令 \(m\asymp M,\ \pi\asymp N,\ x=MN,\ y\asymp R,\ s\asymp S,\ Q=RS\)。\(x\asymp_{\log} A/g,\ \exp((\log x)^\gamma)\le N=x^{o(1)}\)，可取 \(0<\gamma<1/2000\)。用 \(A\) 为底记 \(\omega=\log_A Q,\ \eta=\log_A S\)。由端点带、\(\sigma=A^{o(1)}\)、\(l\le U\)，有
\[
  1/2-o(1)\le\omega\le9/16+o(1),\qquad
  .229-o(1)\le\eta\le .231+o(1).                                    \tag{3}
\]
先分别在模数两列截去过大的除数函数，在真项与单位中心均可用 263 的除数矩恢复。合并第一份模数 \(q_1\) 时其权可按固定对数幂归一化，第二份 \(q_2\) 仍保留两列。对长列作 Cauchy 后目标方差为 \(O_B(MN^2(\log x)^{-B})\)。按 \(\delta=(q_1,q_2)\) 取完整周期，混合的单位项、相同的短素数以及 \(\delta>D_0\) 的尾部除以 \(MN^2\) 至多为 \((\log x)^{O(1)}(D_0^{-1/2}+D_0/N+Q/M)\)。取 \(D_0\) 为足够大的对数幂。小 \(\delta\) 的完整周期用短素数的 Siegel–Walfisz，得到任意负对数幂。[257 式 (4)、(5) 的完整周期](257-the-short-prime-dispersion-at-the-balanced-left-triple.md) · [263 式 (4)、(5) 的两次 Cauchy](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

余下固定两枚不同短素数 \(v_1,v_2\asymp N\) 和 \(\delta\le D_0,\ \delta\mid v_1-v_2\)。写 \(f=(v_1-v_2)/\delta,\ q_1=\delta k,\ q_2=\delta z d\)，其中 \(d\) 是 \(s\) 列的一枚素数。因 \(d>D_0\)，有 \(\delta\mid y,\ z=y/\delta\)。对 \(m\) 作 Poisson，若 \(Q^2/M<x^{-\xi}\)，非零频率快速衰减；否则取 \(H=x^{2\xi}Q^2/M,\ 0<|h|\le H\)。\(\xi>0\) 可任意小。合并剩余类的频率相位为
\[
 e\!\left(\frac{a_0 h}{\delta v_1 k z d}\right)
 e_{v_1zd}\!\left(a_0 f h\,\overline{v_2 k}\right),\qquad
 e_D(b)=\exp(2\pi i b/D).
\]
将第一因子和 Fourier 光滑权用矩形分部求和分离，代价含 Poisson 前因子为 \((M/Q^2) A^{O(\xi)+o(1)}\)。对 \(k,z\) 用 Cauchy 去权，花 \((QR)^{1/2} A^{o(1)}\)，在非负平方和上分别用固定光滑大权延拓这两个区间。展开平方，所需估的和 \(\mathcal W\) 的相位为
\[
 e_{v_1 z d d'}\!\left(a_0 f(hd'-h'd)\,\overline{v_2 k}\right),
                    \qquad (v_2 k,v_1 z d d')=1 .                   \tag{4}
\]
\(k\asymp Q/\delta,\ z\asymp R/\delta\)。\(d,d'\asymp S\) 为真素数，均与 \(a_0\) 互素。剩余系数只依赖 \(h,d,h',d'\)，可受 \(A^{o(1)}\) 控制。因上一步已经分离实权，\(k,z\) 上保留的是光滑大权。为使这部分方差有幂节省，只需证
\[
                          |\mathcal W|\ll (Q^3/R)A^{-\rho}             \tag{5}
\]
对某个固定 \(\rho>0\) 成立。事实上将 (5) 开方乘回 \((QR)^{1/2}M/Q^2\) 即为 \(M A^{-\rho/2}\)，短素数对和小 \(\delta\) 的求和至多花 \(N^2 A^{o(1)}\)。以下尺度中 \(A^{O(\xi)+o(1)}\) 容纳上述小参量、固定阶导数和可任取的小谱损失。

## 相等素数及第二次 Poisson 的零频

写 \(h_0=\max(0,2\omega-1)\)，则 \(H=A^{h_0+O(\xi)+o(1)}\)，且 \(2H<\min(d,d')\)。若 \(hd'=h'd\)，必有 \(d=d',h=h'\)。代价 \(\ll QRSH A^{o(1)}\)，相对 (5) 的无节省尺度为 \(H/S\)。若 \(d=d',h\ne h'\)，先把 (4) 约成模 \(v_1zd\) 的相位。该模数与 \(k\) 的区间长度只差 \(A^{o(1)}\) 倍。对 \(k\) 完成求和，用 Weil 界；因 \(d\nmid a_0 f(h-h')\)，每个 \(z\) 的费用至多为 \(A^{o(1)}\sqrt Q\,(z,a_0 f(h-h'))^{1/2}\)。对非零整数 \(j\ll A^{O(1)}\)，有 \(\sum_{z\asymp R/\delta}(z,j)^{1/2}\ll (R/\delta)A^{o(1)}\)。相等素数的非对角相对量故为 \(A^{o(1)}H^2/(S\sqrt Q)\)。两者都有固定幂节省。[Pascadi，引理 F 的 Weil 与 Ramanujan 界](https://arxiv.org/html/2404.04239#S3.SS4)

现在固定不同的 \(d,d'\)。置 \(B=v_1dd',\ V=v_2,\ a_* = |a_0 f|,\ u=|hd'-h'd|>0\)，按符号分开。由于 \(d,d'\nmid a_0,\ d,d'>|f|\)，且 \(v_i\nmid a_0 f\)，有 \((a_*,BV)=(B,V)=1\)。又 \((u,dd')=1\)。对模 \(C=Bz\) 的 \(k\) 作 Poisson，令 \(P\asymp Q/\delta\) 为其尺度。只留 \((C,V)=1\)，所得几何和含
\[
          \frac P C\, S(m,\pm a_*u\overline V;C)\,
             \widehat\psi(mP/C),\qquad B\mid C,\quad C/B\asymp R/\delta .
                                                                         \tag{6}
\]
这里 \(m\) 是新 Fourier 指标。\(m=0\) 时，固定 \(h,h',d,d'\) 对 \(z\) 的绝对和至多为
\[
 P A^{o(1)}(B,a_*u)/B\ll Q A^{o(1)}/S^2 .
\]
这用 \(\sum_{z\asymp R/\delta}(z,a_*u)/z\ll A^{o(1)}\)。合计 \(d,d',h,h'\) 只花 \(QH^2 A^{o(1)}\)，相对量为 \(A^{o(1)}H^2/(Q S)\)。

## 非零频率的固定指标估计

记 \(C_0\asymp BR/\delta,\ M_0=C_0/P=S A^{o(1)},\ K_0\asymp HS\)。在 \(m\ne0\) 时截去 \(|m|>M_0 A^\xi\) 的快速衰减尾。分符号和二进块 \(|m|\asymp D,\ u\asymp K\)。固定 \(d,d'\) 后，以 \(c_u\) 收集合并到同一差值的系数。带符号差值决定 \(h\bmod d\)；由 \(2H<d\)，每个差值至多有一个 \((h,h')\)。固定 \(h\) 后 \(h'\) 的步进使差值间隔为 \(d\)。于是
\[
       \|c\|_{2,K}^2\ll A^{o(1)}\min\{K,\ H(1+K/S)\}.               \tag{7}
\]
这里和下文中常数倍二进区间在 \(K\ge 1/2\) 处也适用。

对这块，(6) 去掉前因子 \(P\) 后的谱界为
\[
 A^{O(\xi)+o(1)} (1+Z^{-2\vartheta})\,\sqrt D\,\|c\|_{2,K}\,
       (1+\sqrt{a_*}/B)^{1/2}(1+DK/B)^{1/2},
 \qquad \vartheta=7/64,\quad Z\asymp\frac{\sqrt{a_*DK}}{C_0\sqrt V}.
                                                                         \tag{8}
\]
给出降模细节。把 \(z\) 的光滑权及 \(\widehat\psi(mP/C)\) 写成 \(|m|/D,u/K\) 与 \(4\pi\sqrt{a_*|m|u}/(C\sqrt V)\) 的函数。对前两变量作光滑 Fourier 分离，末一自变量的测试函数支撑于 \(\asymp Z\)。所需尺度化导数与分离的总损失为 \(A^{O(\xi)+o(1)}\)，因为 \(|m|P/C\ll A^\xi\)，支撑远离零的归一化变量在固定紧集内。两次 Selberg 恒等式用的除数可写为
\[
 D_1\mid(m,a_*u,C),\quad D_a=(D_1,a_*),\quad D_0'=D_1/D_a\mid u,\qquad
 j_0\mid (a_*/D_a,\ (|m|/D_1)(u/D_0'),\ C/D_1).
\]
第二次是 Möbius 反演，带 \(\mu(j_0)\)。令 \(C'=C/(D_1j_0),\ \kappa=(B,D_1j_0)=(B,D_0'),\ B'=B/\kappa\)。新模数条件精确为 \(B'\mid C',\ (C',V)=1\)，外层取 \((D_1j_0,V)=1\)。新指标为
\[
       a'=\frac{a_*}{D_a j_0},\qquad
       j=\frac{(|m|/D_1)(u/D_0')}{j_0}.
\]
单位 \(\bar V\) 随模数约化，几何侧变成 \(S(a',\pm j\bar V;C')/C'\)，且 Bessel 自变量不变。用层 \(B'V\) 的尖点 \(\infty,1/B'\)，上述经典和等于 \(S_{\infty,1/B'}(a',\pm j;C'\sqrt V)\)。其归一化只多 \(\sqrt V=A^{o(1)}\)。两尖点的宽度参数均为 \(1/(B'V)\)，\((a',B'V)=1\)。[028 式 (1)、(2) 的 Selberg 恒等式与反演](028-selberg-fixed-index.md) · [Pascadi，引理 B 式 (3.12)](https://arxiv.org/html/2404.04239#S3.SS2)

令 \(\beta_j\) 为新卷积系数。给定 \(j\) 后，两商的乘积为 \(j_0j\)，故
\[
 \|\beta\|_2^2\ll A^{o(1)}(D/D_1)
                   \sum_{D_0'\mid u}|c_u|^2,\qquad
 \frac{j}{B'V}\ll\frac{DK}{B}.
\]
用固定指标 \(a'\) 的谱矩和 \(j\) 侧的谱大筛，在谱高 \(T\ge1\) 的两侧开方。尺度因子分别至多为 \(\sqrt{\kappa}(1+\sqrt{a_*}/B)^{1/2}\) 和 \((1+DK/B)^{1/2}\|\beta\|_2\)，另有谱高 \(T^{2+o(1)}\) 及任意小幂。固定 \(D_a,j_0,\kappa\) 后，由 Cauchy 及除数界，
\[
 \sum_{\substack{D_0'\le 2D\\\kappa\mid D_0'}}(D_0')^{-1/2}
       \left(\sum_{D_0'\mid u}|c_u|^2\right)^{1/2}
       \ll A^{o(1)}\kappa^{-1/2}\|c\|_{2,K}.
\]
其余选择只涉及 \(a_*\) 或 \(B\) 的除数。全纯、连续和常规 Maaß 谱用光滑变换的 \(T^{-5/2}\) 高频衰减，例外谱用 \(1+Z^{-2\vartheta}\)。这里 \(Z\le A^{O(\xi)+o(1)}\)，上述小幂预算足以覆盖变换进入高频衰减前的谱高。得到 (8)。固定指标矩对每个 \(a'\) 成立，平均变量是层内的谱形式。[Topaçoğulları，引理 2.5、2.9](https://arxiv.org/html/1506.02608v1#S2) · [Pascadi，命题 E、引理 G、H](https://arxiv.org/html/2404.04239#S3.SS4)

在自然顶端 \(D=M_0,\ K=K_0\) 有 \(Z=A^{O(\xi)+o(1)}\)，其倒数亦至多 \(A^{O(\xi)+o(1)}\)。这用 \(a_*=x^{1+o(1)},\ xH/Q^2=x^{2\xi}N\)。因 \(\vartheta<1/2\)，\(D^{1/2}(M_0/D)^\vartheta\) 可在顶端估计。对小 \(K\)，(7) 给
\[
  \|c\|_{2,K}\big(1+(K_0/K)^\vartheta\big)
               \ll A^{o(1)}(H+\sqrt H S^\vartheta).
\]
确实，\(\sqrt{HK/S}\) 的部分在 \(K\asymp HS\) 最大；\(\min(\sqrt H,\sqrt K)\) 的部分在 \(K\asymp H\) 控制。变量侧大筛因子可取顶端 \(A^{O(\xi)+o(1)}(1+H)^{1/2}\)。将 (8) 乘回 \(P\)，合计 \(O(S^2)\) 对不同素数及各频段，非零频率总量至多为
\[
  A^{O(\xi)+o(1)} Q S^{5/2}(H+\sqrt H S^\vartheta)
                  (1+\sqrt A/S^2)^{1/2}(1+H)^{1/2}.                 \tag{9}
\]

除以 \(Q^3/R=Q^2 S\)，在 \(1/2\le\omega\le9/16,\ \eta<1/4\) 上，(9) 的两个指数（另有 \(O(\xi)+o(1)\)）为
\[
  E_1=2\omega+\tfrac12\eta-\tfrac54,\qquad
  E_2=\omega+(\tfrac12+\vartheta)\eta-\tfrac34 .                     \tag{10}
\]
两者均随 \(\omega,\eta\) 递增。取 \(\omega=9/16,\ \eta=.231\)，分别得 \(-19/2000\) 和 \(-2991/64000\)。对角、相等素数的非对角、\(m=0\) 三项的相对指数依次为 \(h_0-\eta,\ 2h_0-\eta-\omega/2,\ 2h_0-\omega-\eta\)，在 (3) 中也严格为负。因而可先选充分小的 \(\xi\) 和谱估计的小幂，再取充分大的 \(A\)，使 (5) 一致成立。这里的 \(19/2000\) 是二阶矩内部的指数余量。

## 恢复单位中心与适用范围

合并全部模数尺度，撤去临时除数截断。在中心固定左标签和 \(n,b,\sigma,i_0,g\)。有 \(g\mid n,\ (n/g,b\sigma)=1\) 时，剩余 \(l\) 和为
\[
              \sum_{\substack{l\le U/(i_0g)\\(l,\sigma A(n/g))=1}}
                             \frac{\mu(l)}{\varphi(b\sigma l)} .
\]
其他行中心为零。这里允许 \(l\) 与 \(b\) 有公因子，物理窗口全部与 \(l\) 独立。因 \(i_0 g=A^{o(1)}\)，上限至少 \(A^{.06}\)，260 式 (7) 将它一致界为 \(O_D(L^{-D}/\varphi(b\sigma))\)，其中 \(D\) 可任意大。用调和除数矩合回 \(b,\sigma,i_0\)，由 \(g\mid n\) 处理中心的 \(g\) 标签；色散误差按 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\ll\ell^{O(1)}\) 合回。连同原格子的边界误差即得 (1)。[260 式 (7) 的无条件 Möbius 前缀估计](260-two-prime-residuals-in-the-square-root-band.md) · [261 式 (10) 的中心合计](261-three-modulus-factors-on-the-smooth-composite-rows.md)

同一证明允许 \(\eta\) 在 \((1/8,1/4)\) 的任一固定紧子区间。下端保证 \(H/S\) 有幂节省，上端保证 (10) 的第一项有幂节省。由此还能合计 263 表内两类含两枚大素数的行。对 \(B_0=r,\ w=T_1T_2\)，较小素数满足 \(7/32-\varepsilon<\log_A T_1\le .481/2\)。对 \(b=B_0T_1T_2,\ B_0>r\)，其指数在 \((7/32-\varepsilon,7/32+2\varepsilon)\) 内，且 \(M_{D_r}(w)=M_{D_r}(B_0/r)\)。两者均取 \(s=T_1\)，把 \(B_0,T_2\) 及右权一并放在 \(y\) 列，保留 \(r\mid B_0\) 的原标签。\(T_1<T_2\) 用原来的分格分离，两枚不同素数在同一格的总例外由母整数有一对比值 \(1+O(L^{-F})\) 的素数支付，平方例外亦可支付。其余条件包括 \(B_0\) 只含 \(\le A^{1/8}\) 的素因子，都分别在对应列或物理窗口上。于是这两类各自为 \(O_{\varepsilon,J}(AL^{-J})\)。263 表中只含一枚大素数、\(B_0\) 约为 \(A^{1/16}\) 的一类仍待处理。[263 的三类范围](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

## 复核

在仓库根目录运行 `python -B collab/codex/check_264.py`。脚本比较了 6,560 个有理相位，其中 2,224 个例子的外因子与大素数有公因子。在整数圆分多项式商环中，4,392 个带单位和两种符号的 Kloosterman 降模等式逐个相等。另检查了 194 个二进差值范数、235 条缩放偶数方程行和全指定窗口的有理指数网格。261、263 的原同余和中心脚本也通过复跑。锁定的 Lean 4.36.0 已编译八条局部引理，包含降层整除等价、低频分段和全窗指数余量。公理输出仅涉及 propext、Classical.choice、Quot.sound。式 (1) 的解析证明在本文。[有限复算](check_264.py) · [Lean 引理](FixedIndexEndpointPrimes.lean)
