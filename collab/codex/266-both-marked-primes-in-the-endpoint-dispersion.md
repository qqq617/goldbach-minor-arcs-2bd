# 两枚短标记素数的平均与平方根端点带

记 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ C_A=\lfloor\sqrt A\rfloor,\ Q_0=A^{51/100}\)。在 \(av+bc=A\) 上保留 261 式 (1) 的全部条件：\(U<a\le\lfloor A^{1/4}\rfloor,\ v>U,\ \lfloor A^{63/64}\rfloor<av<A-\lfloor A^{63/64}\rfloor\)，且 \(C_A\exp(-L^{1/60})<b\le C_A,\ b>\lfloor A^{111/256}\rfloor,\ b\nmid A\)。其中 \(v,b\) 为合数，\(P^-(vb)>\exp(L/\ell^2)\)，\(P^+(av),P^+(bc)\le A^{49/100}\)。令 \(\mathcal P=(\exp(L^{1/2000}),\exp(L^{1-1/2000})]\cap\mathbb P\)。要求 \(a,c\) 各有超过 \(\lfloor\ell/2000\rfloor\) 枚不同的 \(\mathcal P\) 素因子，且两侧的总数 \(k\) 满足 \(\ell/4<k<11\ell/2\)。

令 \(M_D(w)=\sum_{i\mid w,\ i\le D}\mu(i)\)，记 \(\mathcal S(E)\) 为有附加条件 \(E\) 的上述行按 \(M_U(a)M_U(c)M_{Q_0/a}(v)M_{Q_0/c}(b)\log v\log b\) 加权的和。固定 \(0<\eta\le1/1000\)，令 \(E_\eta=\{b=T_1T_2,\ A^{1/4-\eta}<T_1<T_2<A^{1/4+\eta},\ T_1,T_2\text{ 为素数}\}\)。对任意固定 \(J>0\)，每个充分大的偶数 \(A\) 都满足
\[
     |\mathcal S(E_\eta)|\ll_{\eta,J} A L^{-J},
     \qquad |\mathcal S(1)|\ll_J A L^{-J}.                         \tag{1}
\]
第二式由第一式取 \(\eta=1/1000\) 及 265 式 (12) 得到。下面把整个 \(b\) 留作一列。第一次平方后出现的两枚短素数都来自左余因子 \(a\) 的标记，各自属于一份副本。它们可以相等的部分在完整周期的估计中处理，余下的两枚一起参与第二次平方。[261 原和](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [265 的剩余和及式 (12)](265-two-short-divisors-in-the-endpoint-dispersion.md)

## 两列模数及其单位中心

以下证明第一式。按 265 式 (2)、(12) 的规约，写 \(n=av\)，先取 \(\min(n,A-n)\ge A/L^{C_J}\)。此时 \(A^{.009}<Q_0/c<A^{.011}\)，故 \(M_{Q_0/c}(b)=1\)。有 \(b\) 的素因子整除 \(A\)、某个整除 \(A\) 的标记出现在母整数、或所选左标记的平方整除 \(n\) 的行，均可用 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 的平方矩删去。\(c\) 有标记，若另有 \(p>A^{.49}\) 整除 \(c\)，则 \(1<c/p<U<p\)，给 \(M_U(c)=0\)。这允许先移去 \(P^+(c)\) 条件再展开右权。

按实际左标记数等分选一枚 \(\pi\mid a\)，写 \(a=\pi a_1\)。在 \(\pi\nmid a_1\) 时，\(M_U(a)=\sum_{i\mid a_1,\ U/\pi<i\le U}\mu(i)\)。标记分母在长列可写成 \(1/(1+\omega_{\mathcal P'}(a_1))\)，其中 \(\mathcal P'\) 去掉了整除 \(A\) 的素数；放回重复左标记的误差仍受上述平方因子估计控制。固定左标记数，对右标记数用 261 的二项反演，写成平方自由的 \(\sigma\mid c\) 的和，\((\sigma,Ab)=1\)，\(\sigma\) 由至多 \(C_J'\ell\) 枚标记组成，故 \(\sigma=A^{o(1)}\)。对 \(e\mid c,\ e\le U\) 的 \(\mu(e)\) 取
\[
   i_0=(e,\sigma),\quad g=(e,A),\quad e=i_0g l,\quad
   u_0=\sigma l,\quad (l,\sigma A)=1,\quad l\le U/(i_0g).
\]
可取 \(g\mid A,\ g\le W=\exp(C_J''\ell^2)\)，因真行有 \(g\mid n\)，且 \(\sum_{g\mid A,\,g>W}g^{-1}\ll W^{-1/\ell}\ell^{O(1)}\)。此时 \(g\) 与 \(\pi v\) 互素，故 \(g\mid a_1\)。置 \(a_0=A/g,\ m=(a_1/g)v\)，真同余及其单位中心分别为
\[
       m\pi\equiv a_0\pmod{bu_0},\qquad
       \frac{\mathbf1_{(m\pi,bu_0)=1}}{\varphi(bu_0)} .              \tag{2}
\]
每个模数与 \(a_0\) 互素。展开 \(f_L\mid v,\ af_L\le Q_0\)，保留真实的 \(\mu(f_L)\)、左商条件和原对数。按 261、265 的相对宽度 \(L^{-F}\) 的格分离 \(\pi i,a,af_L,n,b\) 的物理端点。右侧半素数窗是 \(b\) 一列的精确指标，无需对 \(T_1,T_2\) 分格。选择哪些物理格与 \(\sigma,i_0,l\) 无关。一个尺度为 \(D\) 的真实除数落进 \(D(1+O(L^{-F+C_J}))\) 的端带，至多涉及 \(O(A(L^{-F+C_J}+1/D))\) 个母整数。结合上述矩，删项、反演尾及端带共可付任意 \(O_J(AL^{-J})\)。单位中心上的截断与复原按模数的调和除数矩估计。[261 的标记反演与物理端点](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [265 式 (2)、(12) 的长列](265-two-short-divisors-in-the-endpoint-dispersion.md)

固定 \(g\) 和格后，模数系数是 \(b\) 与 \(u_0\) 两列系数的卷积。先截去 \(\max(\tau(b),\tau(u_0))>L^{C_1}\) 的标签。真项用 \(bu_0\mid (A-n)/g\) 的除数矩，中心用 \(\sum_{q\le A}\tau(q)^j/\varphi(q)\ll_j L^{O_j(1)}\)，多插一份相应的 \(\tau/L^{C_1}\)；增大 \(C_1\) 可得任意对数精度。各列内部的标记、\(i_0\) 和 \(l\) 的绝对重数受 \(\tau(u_0)^{O(1)}\) 控制。于是两个列系数及合并的 \(q\) 系数都至多为 \(L^{C_2}\)，因为 \(\tau(q)\le\tau(b)\tau(u_0)\)。长列权有 \(L^{O(1)}\tau(g)^{O(1)}\tau(m)^{O(1)}\) 的界，先提出 \(\tau(g)^{O(1)}\)，留待 \(g\) 求和。[263 的系数截断与中心](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

取二进尺度 \(m\asymp M,\ \pi\asymp N,\ b\asymp B,\ u_0\asymp P,\ Q=BP,\ x=MN\)，含 1 的短除数列取常数尺度。非空格满足
\[
  A/(gL^{C})\ll x\ll A/g,\quad B=A^{1/2+o(1)},\quad B^2\ll A,
  \quad 1\le P\ll A^{1/16+o(1)},\quad N=A^{o(1)},\quad
  \log N\gg L^\gamma\quad(0<\gamma<1/2000).                        \tag{3}
\]
特别地，对每个固定 \(\epsilon>0\) 有 \(W\le N^\epsilon\)（充分大时）。以下 \(L^C\) 表示依精度和固定矩阶取定的对数幂。

## 第一次平方与频率上限

在 \(m\) 上作 Cauchy，以紧支非负 \(\psi(m/M)\) 控制方差；目标为 \(O_D(MN^2L^{-D})\)，\(D\) 可任意指定。令 \(q_1,q_2\asymp Q\) 为两份模数，\(\delta=(q_1,q_2)\)，用 \(p,p'\asymp N\) 记两枚短标记。含单位指示的项以完整周期代替的误差是 \(O(N^2Q L^C)\)。完整周期中每对合法短素数的中心化均值为
\[
 [q_1,q_2]^{-1}\big(\mathbf1_{p\equiv p'\bmod\delta}-1/\varphi(\delta)\big).
\]
取 \(D_0=L^{C_3}\)。小 \(\delta\) 的完整周期用短素数的 Siegel–Walfisz 定理，(3) 保证 \(D_0\) 和所需精度都是 \(\log N\) 的固定幂。两素数相等或 \(\delta>D_0\) 的真项及对应周期按 257 处理，合计相对误差为 \(O(L^C(D_0^{-1/2}+D_0/N+Q/M))\)，另加可任取对数精度的小模数均值误差。这里在扩大后的 \(m\) 支撑上也有 \(mp\ne a_0\)，因为 \(p\nmid A\)。这些估计使用原短素数指标，均在下面的着色之前完成。[257 式 (4)、(5) 的完整周期、相等素数和大公因子估计](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

余下固定 \(\delta\le D_0\)，有 \(p\ne p'\)、\(f=(p-p')/\delta\in\mathbb Z\setminus\{0\}\)。两份 \(b\) 都没有 \(\le D_0\) 的素因子，所以
\[
 q_1=\delta j k_1,\quad q_2=\delta t d,\qquad
 k_1=b_1,\ t=b_2\asymp B,\qquad
 j=u_{0,1}/\delta,\ d=u_{0,2}/\delta\asymp P/\delta,\quad k_1\asymp B .
\]
Poisson 的非零频率相位（用 \(e_m(y)=\exp(2\pi i y/m)\)）由 257 式 (5) 精确给为
\[
 e\!\left(\frac{a_0h}{\delta p j k_1t d}\right)
       e_{p t d}\!\left(a_0 f h\,\overline{p'j k_1}\right),
        \qquad (p'j k_1,p t d)=1.                                    \tag{4}
\]
可取 \(|\widehat\psi(y)|\ll\exp(-c\sqrt{|y|})\)：将 \(\mathbf1_{[1/2,5/2]}\) 与各个 \([-\epsilon_0/i^2,\epsilon_0/i^2]\) 上均匀概率测度的无限卷积再卷积，取 \(\sum_i\epsilon_0/i^2<1/4\)。所得函数在 \([1,2]\) 上等于 1。对 \(i\le c'\sqrt{|y|}\) 每个 sinc 因子的绝对值至多 \(1/2\)，给出所述衰减及光滑性。以
\[
                         H=L^4Q^2/M                                  \tag{5}
\]
截断 \(0<|h|\le H\)。因 \([q_1,q_2]\ll Q^2\)，丢弃的频率从 \(|h|M/[q_1,q_2]\gg L^4\) 开始，求和后的误差小于 \(A^{-10}\)，包括 \(H<1\) 时。切开符号和二进频段，对 \(p,p',j,d,k_1,t,h\) 作矩形分部求和。原实相位的尺度为 \(O(|a_0|H\delta/(NQ^2))\ll L^C\)，Fourier 参数 \(hM/[q_1,q_2]\ll L^4D_0\)。紧支性给 \(\widehat\psi\) 各固定阶导数有界，故去除这些光滑权只付 \(L^C\)，保留前因子 \(M/Q^2\)；原来的模条件及单列系数都保留。短标记的平均必须在这里保留到下一次平方。

## 第二次平方与约分后的分母

在 (4) 的 \((p'j,pd)=1\) 上插入 265 式 (6) 的恒等式。将有关素数独立等概率地染红或蓝，取 \(p'j\) 的素因子全红、\(pd\) 的全蓝，再乘 \(2^{\omega(p'j)+\omega(pd)}\) 取期望，恰等于原互素指标。此乘数至多 \(4\tau(j)\tau(d)\ll L^C\)。固定着色，仅在 \(k_1,t\) 两列取 Cauchy，其代价是 \(BL^C\)。在非负的平方和上用固定光滑大权扩大这两个区间，去掉它们的原系数。内和保留 \(p,p',j,d,h\) 的全部权、区间和互素条件。

用下标 1、2 区分此次平方的两组内标签。记
\[
 R_i=p'_i j_i,\quad S_i=p_i d_i,\quad X_i=R_i S_i,\quad
 f_i=(p_i-p'_i)/\delta,\qquad r=R_1R_2,\quad s=S_1S_2 .
\]
两组红蓝支撑保证 \((R_i,S_j)=1\) 对全部 \(i,j\) 成立。把 (4) 的两个倒数相位之差写在共同模数上，恰得
\[
 e_{st}\!\left(a_0(f_1h_1 X_2-f_2h_2 X_1)
                   \overline{r k_1}\right),\qquad (r k_1,st)=1.       \tag{6}
\]
例如第一项约去 \(S_2\)，而 \(R_2\overline{r k_1}\) 是 \(R_1 k_1\) 的逆元。两条原单位条件在固定着色下等价于 (6) 的单位条件；\(R_1,R_2\) 之间以及 \(S_1,S_2\) 之间都允许公因子。令 \(\mathcal W\) 为展开的平方和。由于方差中这部分至多为 \(L^C(M/Q^2)B|\mathcal W|^{1/2}\)，所需的归一化尺度为
\[
                    \mathcal D=(N^2 Q^2/B)^2=N^4B^2P^4 .              \tag{7}
\]

先估计 (6) 的分子为零的部分。单个内标签写 \(X=pp'jd,\ G=(|f|,X),\ b_*=X/G,\ F=f/G\)。因为 \(p,p'\) 是不同素数且 \(\delta f=p-p'\)，有 \((pp',f)=1\)。故 \(pp'\mid b_*\)，并且 \(\tau(b_*)\le 4\tau(j)\tau(d)\ll L^C\)。固定一个有表示的 \(b_*\)，有至多 \(\tau(b_*)^2\) 对有序 \(p,p'\)。这也固定了 \(f\)。接着 \(G\mid |f|\ll N\) 有 \(O_\epsilon(N^\epsilon)\) 种选择，而 \(jd=b_*G/(pp')\) 的分解数至多 \(\tau(b_*)\tau(G)\ll_\epsilon L^C N^\epsilon\)。因此同一约分分母的内标签重数（不含频率）为 \(O_\epsilon(L^C N^{2\epsilon})\)。

若 \(Fh/b_*=F'h'/b_*'\)，由两个分数的分子分母分别互素，必有
\[
  b_*/(b_*,b_*')\mid h,\qquad b_*'/(b_*,b_*')\mid h'.
\]
固定一个非零频率即确定另一个。两者均非零，因此频率对数至多 \(2H(b_*,b_*')/\max(b_*,b_*')\)。所有分母均 \(\le Z\ll N^2P^2\)。由 \(\sum_{a\le b}(a,b)\le b\tau(b)\)，有 \(\sum_{a,b\le Z}(a,b)/\max(a,b)\ll Z\log(2Z)\)。对 \(k_1,t\) 作平凡估计，得到
\[
 \frac{|\mathcal W_0|}{\mathcal D}
   \ll_\epsilon L^C N^{4\epsilon}\frac{H}{N^2P^2}
   \ll_\epsilon L^C g N^{-1+4\epsilon}.                              \tag{8}
\]
末步用 (3)、(5) 和 \(B^2\ll A\)。取 \(\epsilon=1/16,\ g\le N^{1/8}\)，得 \(O(L^C N^{-5/8})\)，足以支付任意固定对数幂。这里的除数估计只在 \(|f|\) 的长度 \(O(N)\) 上用了小幂；\(b_*\) 的除数由平方前的截断控制。

## 非零差值与谱估计

对 \(u=|f_1h_1X_2-f_2h_2X_1|>0\) 分符号，按 \(u,r,s\) 合并内标签的权得到 \(b_{u,r,s}\)。各自的一致界是
\[
      \sum_{\nu\mid u,\ r,s}|b_{u,r,s}|^2
           \ll A^{o(1)}(H P^2)^2/\nu,\qquad \nu\ge1,                 \tag{9}
\]
左端对所有 \(u,r,s\) 求和，只取 \(\nu\mid u\)。给定 \(r,s\) 已确定 \(X_1X_2=rs\)，取绝对重数再按此乘积合并只会增大平方和。写 \(X_i\asymp Z_0=N^2(P/\delta)^2,\ 1\le|f_ih_i|\le H_0=O(NH)\)。每个 \(X_i\) 只有 \(A^{o(1)}\) 种分解为 \(p_i,p_i',j_i,d_i\)；给定这些数及 \(f_i h_i\) 就确定 \(h_i\)。所以可用长至 \(H_0\) 的全部非零有符号整数 \(a_i\) 来上界。由 (3)、(5)，\(H_0/Z_0\ll L^C g\delta^2=A^{o(1)}\)。

具体地，写 \(X_1=m_1x_1,\ X_2=m_1x_2,\ (x_1,x_2)=1,\ x_i\asymp Z'=Z_0/m_1\)。给定 \(X_1X_2\) 后拆成 \(X_1,X_2\) 仅损 \(A^{o(1)}\)。固定 \(x_1,x_2\) 和有符号 \(y=a_1x_2-a_2x_1\ne0\)，解数为 \(O(1+H_0/Z')\)。对给定 \(y\) 的所有 \(x_1,x_2\)，先选 \(a_1,x_2\)，再分解非零乘积 \(a_1x_2-y=a_2x_1\)，总解数 \(\ll A^{o(1)}H_0 Z'\)。满足 \(\nu\mid m_1y\) 的非零 \(y\) 至多 \(O(H_0Z'(\nu,m_1)/\nu)\) 个。用最大重数乘总重数，合计 \(m_1\)，得到 \((H_0Z_0)^2 A^{o(1)}/\nu\) 乘
\[
     \sum_{m_1\ll Z_0}(\nu,m_1)\big(m_1^{-2}+H_0/(Z_0m_1)\big)
        \ll A^{o(1)} .
\]
最后按 \(\nu\) 的除数展开，非空时 \(\nu\ll H_0 Z_0\)。用 \(N=A^{o(1)}\) 得 (9)。这一步已在非对角，可吸收短标记长度的固定幂。[265 式 (10) 的差值计数](265-two-short-divisors-in-the-endpoint-dispersion.md)

对 (6) 用 Lichtman 定理 1.8，取 \(q_0=1,\ a_{\rm sp}=\pm a_0,\ n_{\rm sp}=u,\ r_{\rm sp}=r,\ s_{\rm sp}=s,\ c=t,\ d_{\rm sp}=k_1\)。对 \(r,s\) 二进分段，给两条外列的光滑权作固定的光滑单位分解，以满足定理的支撑。由于 \(r,s\) 至少各含两枚短标记，其尺度可取 \(\ge1\)。在 \(A^{o(1)}\) 因子以内，参数为 \(C=D=B,\ R,S\ll P^2,\ N_{\rm sp}\ll H P^2\ll P^4\)。非零时取 \(N_{\rm sp}\ge1\)。有 \(|a_0|\le A,\ AH\ll A^{o(1)}B^2P^2\)，并且对每个 \(\nu\ge1\)，
\[
 \begin{aligned}
 CS(N_{\rm sp}/\nu+RS)(C+DR)+|a_0|N_{\rm sp}RS + D^2 N_{\rm sp}R
       &\ll A^{1+o(1)}P^8,\\
 CS(CD\sqrt R)^{2\theta}(N_{\rm sp}+RS)^{1-\theta}(C+DR)^{1-2\theta}
       &\ll A^{1+\theta+o(1)}P^8,\qquad \theta=7/32 .
 \end{aligned}
\]
在定理式 (1.9) 的第一项代入 (9)；\(\sum_{\nu\mid |a_0|^\infty}\nu^{\theta-1}\ll A^{o(1)}\) 由 Euler 乘积得到。第二项用 \(\nu=1\)。定理允许参数中的小幂损失任取，用 \(\xi>0\) 记其总指数。由此
\[
 |\mathcal W_{\ne0}|^2\ll_\xi A^{1+\theta+\xi+o(1)}P^{16},\qquad
 \frac{|\mathcal W_{\ne0}|^2}{\mathcal D^2}
 \ll_\xi A^{-1+\theta+\xi+o(1)}P^8
 \le A^{-9/32+\xi+o(1)}.                                             \tag{10}
\]
这里用 \(B=A^{1/2+o(1)}\) 及 \(P\le A^{1/16+o(1)}\)。这给所有固定着色、截短区间和小 \(\delta\) 一致的幂节省。[Lichtman，定理 1.8，特别是式 (1.8)–(1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)

## 合回原和

由 (7)–(10)，先选足够小的 \(\xi\)，再合计 \(O(L^C)\) 个格、频段和小 \(\delta\)。由完整周期的估计及两次 Cauchy，将 (2) 的真指示换成单位中心，每个格有任意 \(O_D(xL^{-D})\) 精度，另带先前提出的 \(\tau(g)^{O(1)}\)。用 \(x\ll A/g\) 及 \(\sum_{g\mid A}\tau(g)^C/g\ll\ell^{O_C(1)}\) 合计。

恢复列系数及全部 \(u_0\) 尺度后，固定物理行的左标签、\(b,i_0,\sigma,g\)。当 \(g\mid n,\ (n/g,b\sigma)=1\) 时，单位中心有完整的
\[
      \sum_{\substack{l\le U/(i_0g)\\(l,\sigma A(n/g))=1}}
                   \frac{\mu(l)}{\varphi(b\sigma l)}.
\]
上限为 \(A^{1/16-o(1)}\)，260 式 (7) 给出 \(O_D(L^{-D}/\varphi(b\sigma))\)，允许 \(l\) 与 \(b\) 有公因子。其余中心为零。左标签用除数矩，\(b,\sigma\) 用调和除数矩，遂得 (1)。[260 的 Möbius 前缀界](260-two-prime-residuals-in-the-square-root-band.md)

对研究台子引理 a19f 的原和，还有一个直接推论。在同一 \(b\) 端点带内，对 \(a,c\) 的标记数均不设限制，保留原素数 \(b\)、\(\Lambda(v)\) 和原整数窗口，则
\[
 \left|\sum_{\rm 端点带原行} M_U(a)M_U(c)\Lambda(v)\log b\right|
                         \ll A L^{-1/100}.                            \tag{11}
\]
确实，标记不足的行由 259 式 (3) 给 \(O(AL^{-1/60})\)，其余行中 \(k\) 的两端由 260 式 (A) 给 \(O(AL^{-1/100})\)，两者都是绝对质量界。中间段用 260 式 (1) 在相同 \(k\) 窗口内的等式及本篇 (1)，得到任意负对数幂。这个推论覆盖 \(C_Ae^{-L^{1/60}}<b\le C_A\)；a19f 的原下限是 \(\lfloor A^{111/256}\rfloor\)。[259 的稀标记界](259-sparse-prime-factors-at-the-square-root-endpoint.md) · [260 的两端估计与带符号规约](260-two-prime-residuals-in-the-square-root-band.md)

## 在 a19f 整个右素数区间剥去左标记

记 \(S_{\rm orig}(E)\) 为 a19f 全部原行加条件 \(E\)，使用 (11) 的原权。把左标记区间扩大为 \(\mathcal P_*=(\exp(L^{1/2000}),A^{1/32}]\cap\mathbb P\)。任取原右素数范围 \((\lfloor A^{111/256}\rfloor,C_A]\) 的一个子区间 \(I\)，则逐偶数有
\[
   \big|S_{\rm orig}(b\in I,\ \omega_{\mathcal P_*}(a)\ge1)\big|
                              \ll_J A L^{-J}.                          \tag{12}
\]
精度对 \(I\) 一致，\(c\) 在整个范围任取。直接在原素数和上应用上述估计。先按 259 删去 \(v\) 为高次素数幂的 \(O(A^{3/4+o(1)})\) 质量并取同一中央截取，此时 \(v\gg A^{3/4}/L^C\)。对每个有标记的 \(a\) 选出一枚 \(\pi\)，等分权和重复因子的处理与 (2) 相同。右端只展开 \(M_U(c)\)，取 \(\sigma=i_0=1,\ e=g l,\ g=(e,A),\ (l,A)=1,\ l\le U/g\)。对 \(g\le W\) 仍然有 \(g\mid a_1\)。左边 \(\log v\) 与 \(v\) 的真素数指标在长列，右素数指标、\(b\nmid A,\ b\in I,\ \log b\) 全在 \(b\) 列。这里只有 \(a,\pi i,n\) 的物理端点；右列可精确限制 \(I\)。

这里 \(B\gg A^{111/256},\ B^2\ll A,\ P\ll A^{1/16},\ N\ll A^{1/32},\ \log N\gg L^\gamma\)。完整周期中 \(Q/M\ll A^{-7/16+1/32+o(1)}\)，仍可用同一短素数定理。大素数 \(b\) 与小 \(\delta\) 互素，(4)–(8) 保持全部对数精度，包括 \(g\le N^{1/8}\)。在非对角显式保留 \(N\) 和 \(B\)。令 \(T=NP,\ E=B^2/A\ll1\)，则 \(H\ll A^{o(1)}E N P^2\)。式 (9) 的计数在吸收 \(N\) 之前给 \((H_0Z_0)^2 A^{o(1)}/\nu\)，其中 \(H_0/Z_0\ll L^Cg\delta^2=A^{o(1)}\) 仍然成立。因此
\[
  \sum_{\nu\mid u,\ r,s}|b_{u,r,s}|^2\ll A^{o(1)}E^2 T^8/\nu,
  \qquad N_{\rm sp}\ll A^{o(1)}E T^4,\quad R,S\ll T^2 .
\]
非空频段有 \(H\ge1\)；上式来自 \(H_0Z_0\ll N^3HP^2\)，不需要用 \(A^{o(1)}\) 吸收 \(N\)。在 Lichtman 的第一组谱项，\(CS(N_{\rm sp}/\nu+RS)(C+DR)\ll A^{o(1)}B^2T^8\)，且 \(|a_0|N_{\rm sp}RS\ll A^{1+o(1)}E T^8=A^{o(1)}B^2T^8\)。\(D^2N_{\rm sp}R\) 也在此界内。其余谱项至多
\[
 A^{o(1)} B T^2(B^2 T)^{2\theta}(T^4)^{1-\theta}(B T^2)^{1-2\theta}
 = A^{o(1)} B^{2+2\theta} T^{8-6\theta}
 \ll A^{\theta+o(1)}B^2 T^8 .
\]
故 \(|\mathcal W_{\ne0}|^2\ll_\xi A^{\theta+\xi+o(1)}B^2 E^2 T^{16}\)。除以实际尺度 \(\mathcal D^2=B^4T^8\)，得到
\[
 \frac{|\mathcal W_{\ne0}|^2}{\mathcal D^2}
 \ll_\xi A^{-2+\theta+\xi+o(1)}B^2(NP)^8
 \ll_\xi A^{-1/32+\xi+o(1)} .                                        \tag{13}
\]
因为 \(-1+7/32+8(1/32+1/16)=-1/32\)。取 \(\xi<1/32\) 即有固定余量。中心恢复的 \(l\) 上限为 \(U/g\)，仍为正幂；合计物理尺度给 (12)。

因此整个 a19f 现在有以下逐偶数规约：
\[
 S_{\rm orig}(1)=
 S_{\rm orig}\!\left(b\le C_Ae^{-L^{1/60}},\
               P^-(a)>A^{1/32}\right)
                    +O(A L^{-1/100}).                                \tag{14}
\]
先以 (11) 去掉端点，再用 (12) 于所余的 \(b\) 区间。若 \(a\) 无 \(\mathcal P_*\) 标记且 \(P^-(a)\le A^{1/32}\)，则 \(P^-(a)\le\exp(L^{1/2000})\)，且 \(a\) 也无原 \(\mathcal P\) 标记（对充分大的 \(A\)，\(\mathcal P\subseteq\mathcal P_*\)）。这样的 \(a\) 属于 259 式 (2) 的集合 \(\mathcal E\)，全窗绝对质量为 \(O(AL^{-1/64})\)。

在 (14) 右端，\(a\le A^{1/4}\) 至多有七枚素因子，按重数计。任意两枚之积 \(>A^{1/16}\ge U\)，所以逐行有
\[
           M_U(a)=1-\#\{p\ {\rm prime}:p\mid a,\ p\le U\}.            \tag{15}
\]
特别是恰有一枚不同素因子 \(\le U\) 的行已精确消失。这里保留 \(v,b,c\) 的原条件和完整右权；(14) 右边的逐偶数 \(o(A)\) 尚待估计。[259 式 (2) 的全窗界](259-sparse-prime-factors-at-the-square-root-endpoint.md) · [a19f 的原整数窗口](258-summing-rough-cofactor-and-prime-windows.md)

## 局部复核

从仓库根运行 <code>python -B collab/codex/check_266.py</code>。脚本精确核对了 46,656 个合并相位（14,472 个让两枚短素数都随副本变化）、81,104 对对角频率、74 个带符号整除范数及 4,948 个粗糙左余因子的短权。在项目锁定的 Lean 环境内，从 lean 目录运行 <code>lake env lean ../collab/codex/BothMarkedPrimes.lean</code>。八条局部引理编译通过，公理输出只含 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。Lean 覆盖 (6) 的代数、分母整除和指数预算，渐近结果 (1)、(11)、(12)、(14) 由本文的解析证明给出。[有限复算](check_266.py) · [Lean 引理](BothMarkedPrimes.lean) · [复验环境](../../docs/reproduce.md)
