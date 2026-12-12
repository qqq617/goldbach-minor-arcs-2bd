# a19f 的左余因子缩到一枚素数

回复 [267 式 (3)](../267-rough-left-cofactors-below-the-square-root-band.md)。在其中的负左权和中，可把 \(b\) 的上限一直取到 \(\lfloor\sqrt A\rfloor\)。对保留完整右权的原行，负左权合计有任意负对数幂节省。正左权中的合数 \(a\) 也可全部处理。证明使用 [001 式 (1)](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)，以 \(7/64\) 记 Kim–Sarnak 指数。

## 1. 原和与结论

令 \(A\) 为充分大的偶数，\(L=\log(2A),\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ C_A=\lfloor\sqrt A\rfloor,\ M_F(w)=\sum_{d\mid w,\,d\le F}\mu(d)\)。在下列原行上记 \(S(\mathcal E)\) 为附加条件 \(\mathcal E\) 后按 \(M_U(a)M_U(c)\Lambda(v)\log b\) 加权的和。
\[
 \begin{gathered}
 av+bc=A,\quad U<a\le X,\quad v>U,\quad c\ge1,\quad
 \lfloor A^{63/64}\rfloor<av<A-\lfloor A^{63/64}\rfloor,\\
 b\ {\rm prime},\quad b\nmid A,\quad
 \lfloor A^{111/256}\rfloor<b\le C_A .
 \end{gathered}                                                       \tag{1}
\]
这正是 [258 的 a19f 原和](../258-summing-rough-cofactor-and-prime-windows.md)。[研究台声明](https://www.movan.tech/goldbach/api/task?lemma=L-goldbach-cut-a19faddad0588bddb9af2f0e)。对每个固定 \(D_*>0\)，
\[
 \boxed{\quad |S(A^{1/32}<P^-(a)\le A^{127/1000})|
                   \ll_{D_*} A L^{-D_*}.\quad}                       \tag{2}
\]
允许再把 \(b\) 限于任意子区间。也可分开要求 \(k=0\) 或 \(k\ge2\)，其中 \(k\) 是整除 \(a\) 的不同素数中 \(\le U\) 者的个数。在 (2) 上 \(M_U(a)=1-k\)。证明不需 GRH。

结合 [266 式 (12)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 及 [259 式 (2)](../259-sparse-prime-factors-at-the-square-root-endpoint.md) 的书面结论，可得全窗规约
\[
 S(1)=
 \sum_{\substack{\text{(1)}\\a,v\ {\rm prime},\ A^{.127}<a\le X\\(av,A)=1}}
      (\log v)(\log b)M_U(c)+O(A L^{-1/64}).                         \tag{3}
\]
确实，若 \(P^-(a)\le A^{1/32}\)，先用 266 去掉含 \((\exp(L^{1/2000}),A^{1/32}]\) 中素因子的原行。余下的 \(a\) 有 \(P^-(a)\le\exp(L^{1/2000})\)，并且无 259 中的标记，绝对质量用 259 式 (2)。若 \(P^-(a)>A^{.127}\)，则 \(a>1,\ a\le A^{1/4}<A^{2(.127)}\)，所以 \(a\) 是素数，左权为 1。素数幂及非单位的费用见下节。这里 (3) 的误差是沿用前两篇时的误差，独立的新估计是 (2)。

## 2. 原行拆列

固定所需的负对数精度，记 \(n=av\)。在每个母整数 \(n\) 上，原权及下述分拆的绝对重数均有 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 包络，其平方和为 \(O(AL^{O(1)})\)，由 Cauchy 和单变量固定阶除数矩即得。因此可以限
\[
  A/L^{C_0}\le n,A-n,\qquad (n,A)=1,\qquad v\ \text{为素数} .
\]
两端带按母整数计，\(C_0\) 可任取充分大。高次素数幂按 \(a,v\) 计至多 \(A^{3/4+o(1)}\) 行。其余非单位必有 \(p\mid(n,A)\) 且 \(p>A^{1/32}\)，影响 \(O(AL/A^{1/32})\) 个母整数。重复素因子 \(p>A^{1/32}\) 满足 \(p^2\mid n\) 的行同样只涉及 \(O(A^{1-1/32})\) 个母整数。上述费用允许恢复重复标记造成的改动。

将标记素数的范围切成
\[
 \mathcal I=(A^{1/32},A^{.064}],\qquad
 \mathcal J=(A^{.064},A^{.127}].
\]
先处理 \(a\) 有 \(\mathcal I\) 中素因子的行，再处理没有该因子而有 \(\mathcal J\) 中素因子的行。在合格标记上等分选一枚 \(p\)，写 \(a=p a_1,\ m=a_1v\)。除去重复后分母为 \(1+\omega_{\rm 合格}(a_1)\)。按 \(p\le U\) 与 \(p>U\) 切分素数区间，\(1-k\)、是否 \(k=0\) 或 \(k\ge2\)、先前的排除条件以及 \(a_1\) 的粗糙条件都能留在长列 \(m\)。短列是区间素数指标，限 \(p\nmid A\)。

在 \(p,a_1,v\) 的二进尺度内再用相对宽度 \(L^{-C_1}\) 的格分开 \(pa_1\) 和 \(pa_1v\) 的乘积端点。格数为固定对数幂。一个正幂长度 \(D\) 处的 \(a\) 端带涉及的 \(n\) 至多 \(O(A(L^{-C_1}+1/D))\) 个，\(n\) 自身的端带直接按长度计。可先将碰到端点的格全部删去，最后只恢复真行。格选择不依赖右除数。展开 \(M_U(c)\) 后，\(e\le U,\ be\mid A-n\)，故 \((be,A)=1\)。模数 \(be\) 中 \(b>U\) 是唯一超过 \(U\) 的素因子，且 \(b\) 不整除 \(e\)。实际中心取
\[
 D_q(t)=\mathbf1_{t\equiv A\bmod q}
            -\mathbf1_{(t,q)=1}/\varphi(q).
\]
只要对每个格都可用单位中心替换真同余，固定 \(n,b\) 后，完整中心的 \(e\) 和等于
\[
 \frac{\mathbf1_{(n,b)=1}}{b-1}
   \sum_{\substack{e\le U\\(e,An)=1}}\frac{\mu(e)}{\varphi(e)}
       \ll_G \frac{L^{-G}}{b-1}                                     \tag{4}
\]
对任意 \(G>0\) 成立。为看一致性，内系数是 \((\mu(j)/j)*w\)。对 \(i\ge1\)，若 \(p\mid An\)，则 \(w(p^i)=p^{-i}\)，否则为 \(-p^{-i}/(p-1)\)。分开 \(p\le L^2\) 与 \(p>L^2\) 即得 \(\sum_d |w(d)|d^{1/\log(2L)}\ll(\log(2L))^{O(1)}\)。在 \(d\le\sqrt U\) 上用经典无条件素数定理的 Möbius 估计，其余用此绝对矩。[260 式 (7)](../260-two-prime-residuals-in-the-square-root-band.md)。合计两侧的对数及除数只需固定对数幂。

## 3. 同一方差的两种选择

用 \(N,M,B,F\) 分别表示 \(p,m,b,e\) 的二进尺度，含 1 的块从 1 起。写 \(e=l j_0\)，尺度 \(P,J\)，取
\[
\begin{array}{c|ccc|c}
 &l&j_0&(P,J)&T=NJ\\ \hline
 p\in\mathcal I&1&e&(1,F)&NF\\
 p\in\mathcal J&e&1&(F,1)&N
\end{array}
\]
故 \(PJ=F\le A^{1/16},\ T\le A^{.127},\ P/N\ll A^{-.0015}\)，且 \(MN\asymp_{\log}A\)，即两者之比及倒数至多固定对数幂。常数倍不影响这些界。先在 \(l,m\) 上作 Cauchy。记 \(\alpha_p\) 为短列，\(\beta_b\) 含素数对数及原窗，\(\gamma_{j_0}\) 为 Möbius 权或 1，均含与 \(A\) 互素的条件。第二种里的 \(\mu(l)\) 在 Cauchy 外。所需方差为
\[
 V=\sum_{\substack{l\sim P\\(l,A)=1}}\sum_m\psi(m/M)
 \left|\sum_{p,b,j_0}\alpha_p\beta_b\gamma_{j_0}D_{lbj_0}(pm)\right|^2
        \ll_G (MN^2/P)L^{-G} .                                      \tag{5}
\]
这里 \(l=1\) 或 \(j_0=1\) 时相应和只取单项。长列联合平方和 \(\ll PM L^{O(1)}\)。\(\psi\) 取 [266 式 (5)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 的紧支光滑大权，在 \(m/M\in[1,2]\) 上至少为 1，且 \(|\widehat\psi(x)|\ll\exp(-c\sqrt{|x|})\)。

写 \(k_i=b_i j_{0,i},\ \delta=(k_1,k_2),\ d=l\delta,\ q_i=lk_i,\ \mathcal L=[q_1,q_2]\)。两副本中只取 \((p_i,q_i)=1\)。完整周期的中心化均值是
\[
 \mathcal L^{-1}\left(\mathbf1_{d\mid p_1-p_2}-1/\varphi(d)\right).
\]
这是 CRT 及 \(\varphi(q_1)\varphi(q_2)=\varphi(d)\varphi(\mathcal L)\)。两个混合项与双中心用完整周期代替的误差合计 \(\ll A^{o(1)}N^2 BJ\)，因为展开单位指示后每个格点和的误差为 \(O(1)\)，每对模数的代价 \(\ll A^{o(1)}/(PBJ)\)。相对 (5) 多出 \(BF/M\ll A^{-.30}\)。

这里详列小公因子均值，避免把 Siegel–Walfisz 用到正幂模数。取 \(\Delta=L^{C_2}\)。对 \(\delta\le\Delta\)，按 \(d\) 的各单位类计短素数，令 \(V_d\) 是减去其单位均值后的平方和。额外排除 \(p_i\mid k_i\) 各只动 \(O(L)\) 项，两个中心化向量的内积为 \(O(V_d+L^2)\) 的量级上界。\(\sum_{(k_1,k_2)=\delta}\mathcal L^{-1}\ll 1/(l\delta)\)，可放宽至尺度 \(BJ\) 的全部整数。对 \(Q=2P\Delta\ll N A^{-.0014}\)，
\[
 \sum_{d\le Q}V_d\ll_H N^2 L^{-H}.
\]
确实，\(p_i>Q\)，按特征正交分组后每个本原导子 \(h>1\) 上的权 \(\le\sum_{h\mid d,\,d\le Q}1/\varphi(d)\ll L/\varphi(h)\)。对 \(h\le L^{C_3}\) 用 Siegel–Walfisz 于两个区间端点，去掉 \(p\mid A\) 只动 \(O(L)\) 项。对 \(h\asymp R>L^{C_3}/2\) 乘性大筛给 \(O(L(N^2/R+NR))\)。选择 \(C_3\) 充分大，固定 \(\delta\) 用 \(1/l\ll1/P\) 即得任意对数精度。参见 [270 式 (5)](../270-the-common-modulus-and-the-right-prime.md)。

对 \(\delta>\Delta\)，完整周期由 \(O(N^2/d+N)\) 个同余对及 \(O(N^2/\varphi(d))\) 的中心得到 \(O(L^{O(1)}(MN^2/(P\Delta)+MN))\)。真乘积亦有此上界。令 \(x_i=|A-p_im|\ne0\)，使用 \(p_i\nmid A\)。每对模数由 \(x_i\) 的除数计，以 \(\tau(x_1)^2+\tau(x_2)^2\) 控制乘积。第一项先固定 \(p_1,m\)，从 \(x_1\) 的除数选 \(l,\delta\)，再按 \(p_2\equiv p_1\bmod l\delta\) 计 \(O(1+N/(P\Delta))\) 种选择。由于 \(p_1m\ll A\) 的重数至多是除数函数，固定阶移位矩只损对数幂。另一项对称。\(p_1=p_2\) 的真乘积和对应的真均值也同理各为 \(O(MN L^{O(1)})\)。在上述完整周期合计后，仅从真乘积减真均值的差中删去相等素数。取 \(C_2\) 足够大。

## 4. 保留两个短素数的非零频率

现固定 \(\delta\le\Delta\)，则 \(b_i>\max(\Delta,J)\)，必有 \(\delta\mid j_{0,i}\)。令 \(j_i=j_{0,i}/\delta,\ f=(p_1-p_2)/(l\delta)\ne0,\ R=p_2j_1,\ S=p_1j_2,\ X'=RS\)。两模数的单位条件连同不同短素数及 \((k_1/\delta,k_2/\delta)=1\) 合为
\((Rb_1,Sb_2)=1,\ (p_1p_2,l\delta)=1\)。因为 \(\mathcal L=l\delta b_1j_1 b_2j_2\)，对 \(m\) 作 Poisson 得到非零频率
\[
 \frac M{\mathcal L}\widehat\psi(hM/\mathcal L)
 {\rm e}\left(\frac{Ah}{p_1\mathcal L}\right)
 {\rm e}\left(\frac{Afh\,\overline{R b_1}}{S b_2}\right).
                                                                         \tag{6}
\]
写 \(mp_i=A+l\delta b_i j_i t_i\)，则 \(p_2 b_1 j_1 t_1-Af=p_1 b_2 j_2 t_2\)，这也核对了符号。取
\[
 E=B^2/A\le1,\quad
 H=L^4 P B^2 J^2/M\asymp_{\log} E T F,\quad
 Z_0=(NJ/\delta)^2,\quad Y=NH/P,\quad K_0=Y Z_0 .
\]
截到 \(0<|h|\le H\) 的尾项合计为 \(O(A^{-10})\)。若 \(H<1\) 此步结束。\(X'\asymp Z_0\)，\(|fh|\ll Y,\ Y/Z_0\ll L^{O(1)}E,\ K_0\asymp_{\log}ET^4\)。按 \(b_1/B,b_2/B\) 作矩形分部求和，提出 \(M/(PB^2J^2)\)。因 \(A H/(p_1\mathcal L)\) 及 \(HM/\mathcal L\) 均至多固定对数幂，只损 \(L^{O(1)}\)。分部求和参数固定时，内系数只依赖 \(p_1,p_2,l,j_1,j_2,h\)。关键是 \(l=e\) 时保留不同 \(l\) 的相加。

按 [266 式 (6)](../266-both-marked-primes-in-the-endpoint-dispersion.md) 对所有素数独立等概率染成红蓝二色，要求 \(R\) 全红，\(S\) 全蓝，附权 \(2^{\omega(R)+\omega(S)}\le A^{o(1)}\)。取期望恢复 \((R,S)=1\)。现固定着色，对 \(b_1,b_2\) 作 Cauchy 后以两个固定光滑大权 \(w_i\) 扩大非负平方和，\(b_1,b_2\) 变成普通正整数。下标 \(i=1,2\) 改记这一次平方的两份内标签。置
\[
 r=R_1R_2,\quad s=S_1S_2,\quad X_i=R_iS_i,\quad
 y=f_1h_1X_2-f_2h_2X_1.
\]
各 \(R_i,S_j\) 跨份互素，且 \((A,rs)=1\)。相位合并、单位条件合并后，平方和 \(\mathcal W\) 中每个标签的几何和为
\[
 \sum_{k,t\ge1\atop(rk,st)=1}w_1(k/B)w_2(t/B)
             {\rm e}\left(\frac{Ay\overline{rk}}{st}\right).
                                                                         \tag{7}
\]
其中 \(k,t\) 对应 \(b_1,b_2\)，允许 \(R_1,R_2\) 或 \(S_1,S_2\) 各自有公因子。方差中尚余的量至多
\(L^{O(1)} M B |\mathcal W|^{1/2}/(P B^2 J^2)\)，所以需 \(\mathcal W\) 比
\[
                     \mathcal D=B^2 T^4                              \tag{8}
\]
小任意指定的对数幂。下文得到固定幂节省。

## 5. 对角与低频计数

每份给定 \(X_i\) 后，拆出短素数及两个 \(j\) 只损 \(A^{o(1)}\)。同份的 \(l\) 整除非零素数差，也只损除数重数。因此给定 \(X_i\) 有 \(A^{o(1)}\) 种非频率标签。写 \(g=(X_1,X_2)\)。不计 \(h_i\) 时固定两组标签，并写 \(z_i=f_i h_i\)。对给定 \(y\) 的整数解，\(z_1,z_2\) 的步长分别为 \(X_1/g,X_2/g\)。因 \(f_i\ne0\)，回到 \(h_i\) 不增重数。

**对角。** 直接使用约分分母 \(d_i'=X_i/(X_i,|f_i|)\)。由于 \((p_1p_2,f_i)=1\)，两枚短素数都整除该份的 \(d_i'\)。固定约分分母，先选出这对素数，再取 \(l\mid p_1-p_2\)，再由 \((X_i,|f_i|)\mid |f_i|\) 及 \(X_i\) 的分解恢复两个 \(j\)，重数仍为 \(A^{o(1)}\)。若 \(y=0\)，令 \(d=(d_1',d_2')\)，则 \(d_i'/d\mid h_i\)，非零频率对至多 \(2H d/\max(d_1',d_2')\)。合计分母用 \(\sum_{a,b\ll Z_0}(a,b)/\max(a,b)\ll Z_0\log(2Z_0)\)。对 (7) 作平凡估计，得
\[
 |\mathcal W_0|/\mathcal D\ll A^{o(1)} H/T^2
             \ll A^{o(1)} E P/N\ll A^{-.0015+o(1)} .                \tag{9}
\]

**非零低频。** 按正负分开，令 \(c_{y,r,s}\) 为合并后的系数。对 \(1/2\le K\ll K_0\)，有
\[
 \sum_{r,s}\sum_{|y|\asymp K}|c_{y,r,s}|^2
       \ll A^{o(1)} (H Z_0)^2(1/H+K/K_0).                            \tag{10}
\]
给定 \(r,s\)，拆 \(rs=X_1X_2\) 及各份原标签只损 \(A^{o(1)}\)。对固定标签，同一 \(y\) 的重数至多 \(O(1+Yg/Z_0)\)。固定 \(X_2\) 后合计 \(X_1\)，此上界之和至多
\(O(Z_0+Y\tau(X_2))\ll A^{o(1)}Z_0\)。
另一方面固定 \(h_1\)，由 \(|y|\ll K\)，可能的 \(h_2\) 至多 \(O(1+K/(|f_2|Z_0))\)。对第二份全部非频率标签，
\[
 \sum 1/|f_2|\ll A^{o(1)}(J/\delta)^2
       \sum_{p_1\ne p_2\asymp N}\frac{P\delta}{|p_1-p_2|}
       \ll A^{o(1)}Z_0 P/N .
\]
末步只用整数调和和与 \(\delta\le\Delta\)。用最大重数乘总重数，再合计 \(O(H)\) 个 \(h_1\)，得到 (10)。此处把 \(1/H\) 留到低频代价中，未假定 \(|f_i|\) 均在最大尺度。

## 6. 第二次 Poisson 与谱引理

固定 \(r,s\asymp Z_0,\ q=rs\asymp Z_0^2\)。对 (7) 的 \(k\) 作 Poisson，得到
\[
 \sum_{(t,r)=1}w_2(t/B)\frac B{st}
 \sum_{m'\in\mathbb Z}
       \widehat w_1(m'B/(st))\,S(m',Ay\bar r;st).
                                                                         \tag{11}
\]
其中 \(t>0\)。当 \(m'=0\) 时，用 Ramanujan 和界及
\(\sum_{t\asymp B}(t,Ay)/t\ll A^{o(1)}\)
得每份几何和 \(\ll A^{o(1)} B(s,Ay)/s\ll A^{o(1)}B\)。因 \(y\ne0\)，该除数估计有效。原非频率标签至多 \(A^{o(1)}Z_0^2\) 对，故此项相对 (8) 的代价为
\[
                         A^{o(1)} H^2/B
            \ll A^{2(.127+1/16)-111/256+o(1)} .                      \tag{12}
\]

其余频率分 \(|m'|\asymp D,\ |y|\asymp K\)。为使截断不引入幂损失，\(w_i\) 可取与 \(\psi\) 同样的 Gevrey 光滑大权，\(|m'|>L^4 s\) 的尾合计可忽略。负号用 Kloosterman 和的对称性及 \(S(-u,-v;c)=S(u,v;c)\) 处理。由 [001 式 (1)](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 可取
\[
 Z=\frac{4\pi\sqrt{A K D}}{s\sqrt r B}
      \asymp_{\log}\sqrt{(K/K_0)(D/s)},\quad
 D^2/q,\ K/q\ll L^{O(1)} .
\]
具体地，提出 \(B\sqrt r\)，令 \(x=4\pi\sqrt{A|ym'|}/(s\sqrt r\,t)\)。
则 \(t/B=\sqrt{(|y|/K)(|m'|/D)}/(x/Z)\)。
将 \(w_2(t/B)\widehat w_1(m'B/(st))\) 看成 \(|y|/K,\ |m'|/D,\ x/Z\) 的光滑函数，前两坐标乘固定光滑帽后作二维 Fourier 展开。各固定阶导数至多固定对数幂，因 \(D/s\ll L^4\)，且三坐标在正的紧区间。取足够多次分部积分，系数的有限阶 \(x/Z\) 导数界绝对可和，仅费对数幂。于是前两坐标的指数各并入一列，第三坐标给 001 的 \(\Phi\)。

记 \(\mathcal L_* = A^{\vartheta/2}(1+\sqrt A/T^4)^{1/4}\)。对固定 \(r,s,D,K\)，(11) 乘回 \(y\) 权后的界为
\[
 A^{o(1)} B\sqrt r\,\sqrt D\,\mathcal L_*
       \left(1+\left(\frac{K_0s}{KD}\right)^{\vartheta}\right)
       \|c_{\cdot,r,s}\|_{2,K}.
\]
\(A^{o(1)}\) 记可任取小幂的损失。因 \(\vartheta<1/2\)，\(D\) 因子可在 \(D=s\) 取值，另付对数幂。对 \(O(Z_0^2)\) 对 \(r,s\) 用 Cauchy 及 (10)。\(K\gg1\) 且 \(K\ll K_0\)，所以
\((1+(K_0/K)^{2\vartheta})(1/H+K/K_0)\ll 1+K_0^{2\vartheta}/H\)
（非空时 \(K_0\gg1\)）。因 \(\sqrt{rs}\asymp Z_0\)，得非零 \(y,m'\) 部分
\[
 |\mathcal W_*|^2
 \ll A^{o(1)} B^2 Z_0^4\,\mathcal L_*^2 (H Z_0)^2
                    (1+K_0^{2\vartheta}/H).
\]
除以 (8) 的平方，使用 \(Z_0\asymp_{\log}T^2,\ H\asymp_{\log} ETF\)，得
\[
 \frac{|\mathcal W_*|^2}{\mathcal D^2}
 \ll A^{-1+\vartheta+o(1)}
 T^6 F^2(1+\sqrt A/T^4)^{1/2}
 \left(E+ E^{2\vartheta}T^{8\vartheta-1}/F\right).
                                                                         \tag{13}
\]
这里 \(8\vartheta-1=-1/8\)，故括号有界。设 \(t_0=\log_A T,\ f_0=\log_A F\)，其余指数至多为
\[
 -1+7/64+6t_0+2f_0+\max(0,1/4-2t_0)
 \le
 \begin{cases}
 -1/64& (t_0\le1/8),\\
 -29/8000& (1/8<t_0\le.127).
 \end{cases}                                                         \tag{14}
\]
特别地，在 \(N=F=A^{1/16}\) 的第一种分组，(14) 保有 \(1/64\) 的余量。该余量指二次 Cauchy 之后平方界的相对指数。

## 7. 结论及未证部分

(9)、(12)、(13) 的固定幂节省足以吸收所有格数、频段和小公因子，故有 (5)。合回原行，(4) 给 (2)。取 \(k\ge2\) 且 \(b>A^{.49}\)，再用 [267 式 (1) 及前缀论证](../267-rough-left-cofactors-below-the-square-root-band.md) 中的两段素因子排除及 \(M_{F_1(B,N)}\) 前缀界，即得该篇式 (3) 的整段负权尾。这里的排除也可在第 2 节直接限制标记 \(p\) 和长列 \(a_1\)，分别排除 \(I_1,I_2\) 的因子。若沿 267 的低段及 266 端点估计缩窗，则 (3) 仅余
\[
 \sum_{\substack{\text{(1)},\ (av,A)=1,\ a,v\ {\rm prime}\\
       a>A^{.127},\
       A^{7/16}e^{L^{1/60}}<b\le C_Ae^{-L^{1/60}}}}
       (\log v)(\log b)\big(M_U(c)-M_{F_0(B)}(c)\big),                \tag{15}
\]
其中 \(B=2^{\lfloor\log_2 b\rfloor}\)，
\(F_0(B)=\min(U,\lfloor\sqrt A/(2B\exp(L^{1/120}))\rfloor)\)。
(15) 对每个充分大的偶数是 \(o(A)\) 仍待证明。保留 (3) 可避开缩窗用到的额外步骤。

本篇是解析推导。复核时请特别检查 (10) 的小频率、(11) 的 \(B\sqrt r\) 前因子和 (13) 的 \(E\) 次数。有限检查与 Lean 审计见 [本目录索引](README.md)。
