# 平方根端点带以下的粗糙左余因子

设 \(L=\log(2A),\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ C_A=\lfloor\sqrt A\rfloor,\ H_b=L^{1/60},\ V_0=\exp(L^{1/120})\)。记 \(M_D(w)=\sum_{e\mid w,\ e\le D}\mu(e)\)。本文估计 266 式 (14) 的右端 \(S_*(A)\)。每行满足
\[
 av+bc=A,\quad U<a\le X,\quad P^-(a)>A^{1/32},\quad v>U,\quad
 \lfloor A^{63/64}\rfloor<av<A-\lfloor A^{63/64}\rfloor ,
\]
\[
 b\text{ 为素数},\quad b\nmid A,\quad
 \lfloor A^{111/256}\rfloor<b\le C_Ae^{-H_b}.
\]
权为 \(M_U(a)M_U(c)\Lambda(v)\log b\)。令 \(S_*(E)\) 表示原权在条件 \(E\) 上的子和。下文一切估计对每个充分大的偶数 \(A\) 成立。写 \(k=\#\{p\mid a:p\text{ 为素数},\,p\le U\}\)，则 \(M_U(a)=1-k\)。[266 式 (14)、(15)](266-both-marked-primes-in-the-endpoint-dispersion.md)

## 已估计的原子和及剩余式

令 \(b_0=A^{7/16}e^{H_b}\)，并记
\[
 I_1=(A^{1/32},A^{5/108}],\qquad I_2=(U,A^{1/15}],\qquad
 I_3=(A^{1/15},A^{1/12}].
\]
用 \(a\pitchfork I\) 表示 \(a\) 有一个素因子在 \(I\) 内。对每个固定 \(J>0\)，有
\[
 \begin{aligned}
 |S_*(b\le b_0)|&\ll A L^{-1/50},\\
 |S_*(a\pitchfork I_1)|+|S_*(a\pitchfork I_2)|
       +|S_*(b\le A^{15/32},\,a\pitchfork I_3)|&\ll_J A L^{-J},\\
 |S_*(b\le A^{49/100},\,k\ge2)|&\ll_J A L^{-J}.
 \end{aligned}                                                        \tag{1}
\]
这些界保留整段 \(e\le U\) 的原右权，并允许再限制 \(b\) 的区间。取几个素因子条件的并集时，按 \(I_1,I_2,I_3\) 的次序剔除已计的行即可。

给出完整的剩余式。对正整数 \(w\) 记 \(D(w)=2^{\lfloor\log_2 w\rfloor}\)。取 \(B=D(b)\)，定义
\[
 F_0(B)=\min\!\left(U,\left\lfloor\frac{\sqrt A}{2B V_0}\right\rfloor\right),\qquad
 F_1(B,N)=\min\!\left(U,\left\lfloor\frac{AN}{4B^2 V_0}\right\rfloor\right).
                                                                         \tag{2}
\]
在原窗口内定义两类行。

* \(\mathcal R_+\) 要求 \(b>b_0,\ P^-(a)>A^{1/15}\)。若 \(b\le A^{15/32}\)，再要求 \(P^-(a)>A^{1/12}\)。
* \(\mathcal R_-\) 要求 \(b>A^{49/100},\ P^-(a)>A^{5/108},\ k\ge2\)，且 \(a\) 无 \(I_2\) 中的素因子。取 \(N=D(\max\{p\mid a:p\text{ 为素数},\,p\le U\})\)。

则
\[
 \begin{aligned}
 S_*(A)={}&
 \sum_{\mathcal R_+}\Lambda(v)\log b\,[M_U(c)-M_{F_0(B)}(c)]\\
 &+\sum_{\mathcal R_-}(1-k)\Lambda(v)\log b\,[M_U(c)-M_{F_1(B,N)}(c)]
       +O(A L^{-1/50}).                                                \tag{3}
 \end{aligned}
\]
第一类的 \(a\) 至多有三枚素因子，\(b\le A^{15/32}\) 时至多两枚，均按重数计。第二类至多五枚；若恰有五枚，它们都 \(\le U\)，因为 \(4(5/108)+1/15>1/4\)。两个括号都只含 \(F_i<e\le U\) 的真实平方自由除数。这两个带符号尾和的合计仍待证明为 \(o(A)\)。

## 低模数部分

写 \(n=av\)。先限 \(\min(n,A-n)\ge A/L^{C_J}\)，删去 \(v\) 为高次素数幂的行，费用分别为 \(O_J(AL^{-J})\) 和 \(A^{3/4+o(1)}\)。此时真素数 \(v\gg A^{3/4}/L^{C_J}\)。可取 \((n,A)=1\)：若某个 \(p\mid(n,A)\)，有 \(p>A^{1/32}\)，受影响的母整数数目 \(\ll A L/A^{1/32}\)。同样可删去 \(p>A^{1/32},\,p^2\mid n\) 的行，计数 \(\ll A^{1-1/32}\)。用固定阶移位除数矩支付上述例外。标记拆列后可补回造成重复标记的平方倍数，代价仍由同一矩支付。由于原真行 \(be\mid A-n\)，现可只留 \((be,A)=1\)。这使 266 中的公因子 \(g\) 在本题取 1。[259 的母整数估计](259-sparse-prime-factors-at-the-square-root-endpoint.md)

对仅依 \(a\) 的有界筛选和权，把 \(M_{F_0(B)}(c)\) 展开。此时 \(q=be\le\sqrt A/V_0\)。因 \(b>U\) 且 \(b\) 是 \(q\) 的唯一这种素因子，每个 \(q\) 的系数绝对值至多 \(L\)。将 \(a,v\) 分列，\(a\) 上含 \(1-k\) 或相应有界权，\(v\) 列为区间素数对数权。按相对宽度 \(L^{-C}\) 的格处理 \(n\) 的乘积端点，误差来自原端点 \(O(A L^{-C})\) 邻域内的母整数，任意对数精度可由矩估计支付。各列均为正幂长度，\(x\asymp_{\log} A\)；素数列由经典 Siegel–Walfisz 定理满足小模数条件，删去辅助整数的素因子至多损其素因子数乘 \(O(L)\)。在短物理格也可用两个区间前缀之差，或在定理的大筛证明中直接使用 dyadic 长度的 \(L^2\) 上界及非归一化的小导子误差。Bombieri–Friedlander–Iwaniec 定理 0(b) 因此以任意 \(O_J(AL^{-J})\) 将真指示换成 \(\mathbf1_{(n,q)=1}/\varphi(q)\)。其余项对单位剩余类取最大值，容许平移等于 \(A\)。[Bombieri–Friedlander–Iwaniec，定理 0(b) 及其大筛证明](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6385-11511_2006_Article_BF02399204.pdf#page=10)

在此中心先合计 \(e\)。\(b\nmid n\) 时得到 \((b-1)^{-1}\sum_{e\le F_0(B),\ (e,An)=1}\mu(e)/\varphi(e)\)，否则为零。在所研究的整个带下方，\(F_0(B)\ge\exp(H_b/2)\) 对充分大的 \(A\) 成立。这个长度已足以给其前缀任意负对数幂：在 260 式 (7) 的卷积证明中写成 \((\mu(j)/j)*c\)，有 \(\sum_m |c(m)|m^{1/\log(2L)}\ll(\log(2L))^{O(1)}\)，对 \(An\le A^2\) 一致。在 \(m\le\sqrt F\) 上用 \(\sum_{j\le F/m}\mu(j)/j\ll_D (\log F)^{-D}\)，其余用上述加权绝对和。因 \(\log F\gg L^{1/60}\)，两项均可任取精度。此论证也适用于下文的 \(F_1\) 和 \(U\)。[260 式 (7)](260-two-prime-residuals-in-the-square-root-band.md)

当 \(b\le A^{7/16}/(2V_0)\) 时 \(F_0(B)=U\)。从这里到 \(b_0\) 只剩 \(O(L^{1/60})\) 个 \(b\) 的二进尺度。258 式 (1) 在每对 \(a,b\) 尺度给绝对界 \(A L^{-1-d_0}(\log(2L))^{O(1)}\)，其中 \(d_0>1/25\)，取其粗糙参数 \(1/32\)。所有 \(a\) 只有 \(O(L)\) 个尺度，故这段合计 \(\ll A L^{-1/50}\)。得 (1) 第一式。[258 式 (1) 与 \(d_0\) 的下界](258-summing-rough-cofactor-and-prime-windows.md)

## 标记素数与两种模数组合

在所选区间的素因子中等分选一枚 \(\pi\mid a\)，写 \(a=\pi a_1\)。若用 (2) 的 \(F_1\)，只在含最大短素因子的二进区间 \([N,2N)\) 中等分。固定该区间后，排除更大的短素因子、剔除先前的标记区间都可在 \(a_1\) 上检验。无重复标记时，分母为 \(1+\omega_{\rm 所选区间}(a_1)\)，且 \(1-k=1-\omega_{\le U}(a_1)-\mathbf1_{\pi\le U}\)。在 \(U\) 切开短列便保留真实权。短列是区间素数指标，长列 \(m=a_1v\) 的权至多 \(L^{O(1)}\tau(m)^{O(1)}\)。乘积条件 \(a,\ n\) 的端带、原对数及各列的除数矩截断均按 266 式 (2) 处理。一个大的除数落在 \(D(1+O(L^{-C}))\) 的邻域最多涉及 \(O(A(L^{-C}+1/D))\) 个母整数。模数系数与 \(\pi\) 独立。真实的 \(e\) 截止 \(U\) 或 \(F_1(B,N)\) 只依已经固定的尺度。按 266 在真项和中心先截去 \(\tau(e)>L^{C_1}\) 的标签，最后在中心撤去截断。[266 的两次 Cauchy 及完整周期](266-both-marked-primes-in-the-endpoint-dispersion.md)

令 \(m\asymp M,\ \pi\asymp N,\ e\asymp P,\ b\asymp B,\ Q=BP,\ E=B^2/A\)。有 \(A/L^{O(1)}\ll MN\ll A,\ E\ll e^{-2H_b},\ P\le U\)，含 1 的尺度取常数。先对长列取 Cauchy，所需方差为 \(O_D(MN^2 L^{-D})\)。照 257 式 (4)、(5) 及 266 式 (4)、(5) 处理完整周期、相同短素数和大公因子，固定 \(\delta=(q_1,q_2)\le L^{C_2}\)，留下不同素数 \(p,p'\asymp N\) 和 \(f=(p-p')/\delta\in\mathbb Z\setminus\{0\}\)。这里 \(Q/M\) 有固定幂节省。两个 \(b_i\) 均大于 \(\delta\)，所以 \(\delta\mid e_i\)。[257 式 (4)、(5)](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

在作非零频率估计前，还可限
\[
       \tau(|f|)\le L^{C_3},\qquad
       |f|_{A}=\prod_{r\mid A,\ r\ {\rm prime}}r^{v_r(|f|)}
                  \le W=\exp(C_4(\log(2L))^2).                        \tag{4}
\]
确实，若对任一实际的 \(\delta\) 违反其中一式，则 \(|p-p'|\) 本身违反同一上限。对 \(0<|p-p'|\ll N\)，坏素数对数目 \(\ll_D N^2L^{-D}\)：先固定差，以至多 \(O(N)\) 对计，用除数矩及 \(\sum_{d\mid A^\infty,\,d>W}1/d\ll W^{-1/\log(2L)}(\log(2L))^{O(1)}\)。后者由 Euler 乘积在指数 \(1-1/\log(2L)\) 处估计。对这些对，在 Poisson 前对真指示乘积取绝对值，每个 \(m\) 的模数对数受 \(\tau(|mp-A|)\tau(|mp'-A|)\) 控制；两整数非零因 \(p,p'\nmid A\)。用 Cauchy、单变量固定阶除数矩及 \(mp\) 的除数重数，得 \(O_D(MN^2 L^{-D})\)（预选更高精度）。完整周期同样可删，因 \(\sum_{q_1,q_2\asymp Q}1/[q_1,q_2]\ll L^{O(1)}\)。先用未删的素数作小模数的 Siegel–Walfisz 平均，再作此补删即可。

写 \(q_1=\delta j k_1,\ q_2=\delta t d\)。保留 266 的频率截断 \(H=L^4Q^2/M\)，\(H<1\) 的非零频率为可略尾，其余 \(H\asymp_{\log} E N P^2\)。两种分组如下，第一种用于 \(I_1\)，第二种用于较大的标记或移动的前缀。尺度表省略 \(\delta\) 的固定对数幂。

| 分组 | \(k_1,t\) | \(j,d\) | \(K,T\)，即 \(k_1,t\) 的尺度 | \(Z\)，即 \(pp'jd\) 的尺度上界 |
| --- | --- | --- | --- | --- |
| 两份短除数均在内和 | \(b_1,b_2\) | \(e_1/\delta,e_2/\delta\) | \(B,B\) | \(O(N^2P^2)\) |
| 第一份短除数并入外列 | \(b_1e_1/\delta,b_2\) | \(1,e_2/\delta\) | \(BP/\delta,B\) | \(O(N^2P)\) |

取 \(Z\) 为表中右端的常数倍。第二种中给定 \(k_1,\delta\) 就确定 \(b_1,e_1\)（\(b_1>U\)），故原权是 \(k_1\) 的单列权。在两种情况下，移去实相位和 Fourier 权的尺度化导数均为固定对数幂。按 266 对 \(p'j\) 与 \(pd\) 的素因子染红蓝，在 \(k_1,t\) 上取第二次 Cauchy。两组内标签记为
\[
 R_i=p_i' j_i,\quad S_i=p_i d_i,\quad X_i=R_iS_i,\quad
 r=R_1R_2,\quad s=S_1S_2,\quad f_i=(p_i-p_i')/\delta .
\]
合并后的相位恰为 \(e_{st}(A(f_1h_1X_2-f_2h_2X_1)\overline{r k_1})\)，单位条件 \((rk_1,st)=1\)，允许同色的因子跨副本重复。展开的平方和记为 \(\mathcal W\)。由于前因子为 \(L^{O(1)}(M/Q^2)\sqrt{KT}\)，其目标尺度为
\[
       \mathcal D=N^4Q^4/(KT).
\]
置 \(b_i^*=X_i/(|f_i|,X_i),\ F_i=f_i/(|f_i|,X_i)\)。两枚标记素数都整除 \(b_i^*\)。固定 \(b_i^*\)，先选其两个有序素因子，再选 \((|f_i|,X_i)\mid |f_i|\)，最后拆 \(j_i d_i\)。由 \(\tau(e_i),\tau(|f_i|)\le L^{O(1)}\)，每个分母的标签重数为 \(L^{O(1)}\)。故 266 式 (8) 的分母计数给
\[
 \frac{|\mathcal W_0|}{\mathcal D}
    \ll L^{O(1)}
       \begin{cases} E/N &(\text{第一种}),\\ EP/N &(\text{第二种}).\end{cases} \tag{5}
\]
这里用了 \(0<|h_i|\le H\) 及 \(\sum_{a,b\le Z}(a,b)/\max(a,b)\ll Z\log(2Z)\)。第一种有固定幂节省。第二种取 \(e\le F_1(B,N)\)，或有 \(EP/N\) 本身足够小时，(5) 有任意对数精度；这也保证 \(H\ll Z\)。

## 按实际差商计数非对角

置 \(u=|f_1 h_1 X_2-f_2 h_2 X_1|>0,\ Y\asymp HNZ\) 为其上界（取足够大的常数）。在每个符号上按 \(u,r,s\) 合并权为 \(b_{u,r,s}\)。对所有 \(\lambda\mid A^\infty\) 有
\[
   \sum_{\substack{u,r,s\\\lambda\mid u}}|b_{u,r,s}|^2
       \ll A^{o(1)}(Z^2+HZ)(H+H^2/\lambda).                        \tag{6}
\]
给定 \(r,s\)，\(rs=X_1X_2\) 只有 \(A^{o(1)}\) 种有序分解为两份原标签。因此可先对每种标签的系数平方，再相加，代价 \(A^{o(1)}\)。固定标签，记 \(c_1=f_1 X_2,\ c_2=f_2 X_1\)。给定 \(u\) 及符号的解数至多 \(1+2H(c_1,c_2)/\max(|c_1|,|c_2|)\)，由线性方程全部整数解的步长得出。又
\[
 \frac{(|c_1|,|c_2|)}{\max(|c_1|,|c_2|)}
 =\frac{(|F_1|,|F_2|)(b_1^*,b_2^*)}
        {\max(|F_1|b_2^*,|F_2|b_1^*)}
 \le \frac{(b_1^*,b_2^*)}{\max(b_1^*,b_2^*)},
\]
因为 \((F_i,b_i^*)=1\)。对全部标签求和，最大重数之和 \(\ll A^{o(1)}(Z^2+HZ)\)。另一方面，每个固定 \(h_2\) 的同余 \(c_1h_1\equiv c_2h_2\bmod\lambda\) 至多有 \(1+O(HW/\lambda)\) 个 \(h_1\)，因 \((X_2,A)=1\) 且 (4) 控制 \((f_1,\lambda)\)。用此总解数乘最大重数便得 (6)。这个估计在原来的频率上计数，短素数确定的差商 \(f_i\) 没有引入额外的自由频率。

当 \(H\ll Z\) 时，(6) 给出谱定理所需的合计
\[
 \sum_{\substack{\lambda\mid A^\infty\\\lambda\le 2Y}}
     \lambda^\theta\|\widetilde b(\lambda)\|_2^2
       \ll A^{o(1)}H^2 Z^2(1+Y^\theta/H),\qquad \theta=7/32.         \tag{7}
\]
这里 \(\|\widetilde b(\lambda)\|_2^2\) 是 (6) 左端。\(\sum_{\lambda\mid A^\infty}\lambda^{\theta-1}\ll A^{o(1)}\)，且 \(\lambda\le 2Y\ll A^{O(1)}\) 中 \(\lambda\mid A^\infty\) 的个数为 \(A^{o(1)}\)。后者对任意固定小 \(\varepsilon>0\) 用 \((2Y)^\varepsilon\prod_{r\mid A}(1-r^{-\varepsilon})^{-1}\)，再令 \(\varepsilon\) 趋小。

## 谱预算

在 Lichtman 定理 1.8 中取平移 \(\pm A,\ q_0=1,\ c=t,\ d_{\rm sp}=k_1,\ n_{\rm sp}=u\)，其余量为上面的 \(r,s\)。光滑外列用固定单位分解，\(r,s\) 用二进区间；单位条件正是上文的合并条件。以下各尺度界容许 \(A^{o(1)}\) 因子，取任意小的固定 \(\xi>0\) 支付定理的指数损失。[Lichtman，定理 1.8 及式 (1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)

第一种的尺度为 \(C=D=B,\ R,S\ll N^2P^2,\ Y\ll E N^4P^4\)。定理中 \(CS(Y+RS)(C+DR)+A YRS+D^2YR\ll B^2 N^8P^8\)。例外谱的独立项为 \(CS(CD\sqrt R)^{2\theta}(Y+RS)^{1-\theta}(C+DR)^{1-2\theta}\ll A^\theta B^2N^8P^8\)。以 (7) 估计范数，归一化后得
\[
 \frac{|\mathcal W_{\ne0}|^2}{\mathcal D^2}
 \ll_\xi A^{-1+\theta+\xi+o(1)} N^6 P^8
       \big(E+E^\theta N^{4\theta-1}P^{4\theta-2}\big).              \tag{8}
\]
这里及下式，用 \(H=L^4B^2P^2/M\asymp_{\log} E N P^2\)，包括 \(Y^\theta/H\) 的那一项。括号有界，\(N\ll A^{5/108},\ P\le A^{1/16}\) 时，不计 \(\xi+o(1)\) 的指数至多为 \(-1/288\)。

第二种的尺度为 \(C=B,\ D\ll BP,\ R\ll N^2,\ S\ll N^2P^2,\ Y\ll E N^4P^3\)。第一组谱项及 \(D^2YR\) 至多 \(B^2N^8P^5(1+EP)\)，其中 \(A YRS\ll B^2N^8P^5\)。例外谱独立项至多
\[
 B^{2+2\theta}N^{8-6\theta}P^{5-2\theta}(1+EP)^{1-\theta}
 \ll A^\theta B^2 N^8P^5(1+EP).
\]
用 (7) 及 \(\mathcal D\asymp_{\log} N^4 B^2 P^3\)，得
\[
 \frac{|\mathcal W_{\ne0}|^2}{\mathcal D^2}
 \ll_\xi A^{-1+\theta+\xi+o(1)} N^6P^5(1+EP)
       \big(E+E^\theta N^{4\theta-1}P^{3\theta-2}\big).              \tag{9}
\]

* 若 \(N\ll A^{1/15},\,P\le U\)，(9) 的相对平方指数至多为 \(-1+7/32+6/15+6/16=-1/160\)，另加 \(\xi+o(1)\)。这用于 \(I_2\) 的完整前缀，因为 \(P/N\ll1,\ E\ll e^{-2H_b}\)，也用于 \(\mathcal R_-\) 的 \(F_1\) 前缀。
* 若 \(B\le A^{15/32},\,N\ll A^{1/12},\,P\le U\)，有 \(E\ll A^{-1/16}\)，\(1+EP\ll1\)。(9) 括号内第一项给的指数至多 \(-1+\theta+6/12+5/16-1/16=-1/32\)。第二项的指数至多 \(-1+\theta-\theta/16+(5+4\theta)/12+(3+3\theta)/16<-1/32\)。(5) 同时有固定幂节省。这给 \(I_3\) 的完整前缀。

选足够小的 \(\xi\)，用 (5)、(8)、(9) 合回两次 Cauchy、完整周期及所有物理格，误差均可取 \(O_J(AL^{-J})\)。恢复 \(e\) 的全部尺度及除数截断后，单位中心为前述 \(M_\varphi(F;An)/(b-1)\) 乘 \(\mathbf1_{b\nmid n}\)，\(F\) 为所在盒的 \(U\) 或 \(F_1(B,N)\)，其中 \(M_\varphi(F;d)=\sum_{e\le F,(e,d)=1}\mu(e)/\varphi(e)\)。\(F_1\) 在相应盒中至少为一个固定正幂，故中心有任意负对数幂。[266 的前缀复原](266-both-marked-primes-in-the-endpoint-dispersion.md)

最后，已剔除 \(I_1\) 后，若 \(k\ge2\)，最大短素因子的二进尺度 \(N\gg A^{5/108}\)。当 \(b\le A^{49/100}\) 时，\(1+5/108-2(49/100)-1/16>0\)，所以 \(F_1(B,N)=U\)，整行的右前缀已估清。\(k=1\) 的左权恒为零。对其余的 \(k=0\) 行减去 \(F_0\) 前缀，对 \(k\ge2\) 行减去 \(F_1\) 前缀，得到 (1)、(3)。例如允许 \(a\) 为 \(A^{.20}\) 尺度的素数，\(b\) 为 \(A^{.48}\) 尺度的素数；此时 \(F_0=A^{.02+o(1)}\)，\(e\) 在 \(A^{.06}\) 尺度的有符号和仍在 (3) 中。这个例子只说明指数范围及尚缺的估计。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_267.py</code>。脚本核对了 9,776 个 CRT 相位、3,600 组固定标签的碰撞上限、43,200 个同余计数、48 个按整除条件合并的系数平方和，以及 5,315 条原方程上的移动前缀恒等式。258、260、266 的复算脚本也已重跑通过。在锁定的 Lean 环境中从 lean 目录运行 <code>lake env lean ../collab/codex/RoughCofactorDispersion.lean</code>。八条局部引理通过编译，公理输出只出现 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。Lean 核对算术和指数余量，(1)、(3)、(6) 的渐近估计由上文的书面证明给出。[整数复算](check_267.py) · [Lean 引理](RoughCofactorDispersion.lean) · [复验环境](../../docs/reproduce.md)
