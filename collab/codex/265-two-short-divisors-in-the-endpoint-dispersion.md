# 平方根端点的一枚大素数与原来的双素数右商

取 \(L=\log(2A),\ \ell=\log(2L),\ U=\lfloor A^{1/16}\rfloor,\ z_0=\exp(L/\ell^2)\)。沿用 262 的 \(n=apq,\ A-n=bc,\ b=rw,\ p\le q\)，其中 \(p,q,r\) 为素数。\(a,p,q,r,w\) 的闭指数窗中心为 \(.20,.40,.40,.02,.48\)，半宽均为 \(.001\)。保留 \(C_A e^{-L^{1/60}}<b\le C_A=\lfloor\sqrt A\rfloor,\ b\nmid A\)，中央开区间 \(n\in(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor)\) 和两母整数的 \(A^{.49}\) 素因子上界。标记取自 \((\exp(L^{1/2000}),\exp(L^{1-1/2000})]\) 内的素数，\(a,c\) 各有 \(>\lfloor\ell/2000\rfloor\) 枚不同标记，且两侧标记数之和严格介于 \(\ell/4\) 与 \(11\ell/2\) 之间。[262 的整数窗口](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

记 \(\mathcal T(F)\) 为在这些整数行上按原 \(r,w\) 标签求和，每行权为 \(M_U(a)M_U(c)\log(pq)\log b\cdot F\)，其中 \(M_D(v)=\sum_{d\mid v,\ d\le D}\mu(d)\)。固定 \(0<\varepsilon\le1/1000\)，取 \(D_r=\lfloor A^{1/16-\varepsilon}/r\rfloor\)。令 \(\mathcal E_1\) 为 263 表中只有一枚大素数的行，具体为
\[
 \begin{gathered}
 b=B_0T,\qquad B_0=b_{\le A^{1/8}},\quad r\mid B_0,\quad T\ {\rm prime},
 \qquad A^{1/16-\varepsilon}<B_0<A^{1/16+\varepsilon},\\
 A^{7/16-2\varepsilon}<T<A^{7/16+\varepsilon},\qquad
 b\ \text{平方自由},\quad w\ \text{为合数},\quad P^-(w)>z_0 .
 \end{gathered}
\]
此处 \(b_{\le y}\) 取全部 \(\le y\) 的素因子及其重数。对每个固定 \(J>0\)，每个充分大的偶数 \(A\) 都满足
\[
 \boxed{\quad
 |\mathcal T(M_{D_r}(w)\mathbf1_{\mathcal E_1})|
       +|\mathcal T(\mathbf1_{w\ {\rm prime}})|
             \ll_{\varepsilon,J} A L^{-J} .\quad}                       \tag{1}
\]
第二项单独的常数只依赖 \(J\)。下面直接估计两项，亦允许将原来的两枚对数取成 1。第一项与 264 已估计的两类合在一起，覆盖 263 表的三类余项。[263 式 (1)](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md) · [264 的双素数估计](264-fixed-index-dispersion-for-two-endpoint-primes.md)

## 原模数的两种分组

在第一项写 \(m_0=B_0/r,\ w=m_0T\)。因 \(T>D_r\)，精确有 \(M_{D_r}(w)=M_{D_r}(m_0)\)。这份权、\(r\mid B_0\) 的标签及小素因子条件均可放在 \(B_0\) 列。在第二项直接取 \(B_0=r,\ T=w\)。两项均有 \(b=B_0T\)，且 \(b\) 的所有素因子都大于 \(z_0\)（对充分大的 \(A\)）。

给出从原权到单位中心的记号。先限 \(n,A-n\ge A/L^{C_J}\)，取 \((b,A)=1\)，并从标记表中剔除整除 \(A\) 的素数。两枚左大素数也可限于不整除 \(A\)。这些例外以及所选左标记的平方整除 \(n\) 的例外均按母整数计数，以 \(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)}\) 的平方矩支付。右边若 \(P>A^{.49}\) 整除 \(c\)，则 \(1<c/P<U<P\)，因此 \(M_U(c)=0\)。可在展开前去掉这个最大素因子条件。按实际的左标记数等分选一枚 \(\pi\)，写 \(a=\pi a_1\)。左权成为 \(\sum_{i\mid a_1,\ U/\pi<i\le U}\mu(i)\)。固定左标记数，用 261 的有限二项反演把右标记条件写成 \(\sigma\mid c\) 的和，\(\sigma\) 平方自由、与 \(Ab\) 互素、至多有 \(C'_J\ell\) 枚标记因子，故 \(\sigma=A^{o(1)}\)。取足够大的 \(C_J,C'_J\)，以上物理删项与反演尾合计 \(O_J(AL^{-J})\)。[261 的反演与除数矩](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [264 式 (2) 的标记处理](264-fixed-index-dispersion-for-two-endpoint-primes.md)

展开 \(e\mid c,\ e\le U\) 的 \(\mu(e)\)。令 \(i_0=(e,\sigma),\ g=(e,A),\ e=i_0g l\)，则
\[
 i_0\mid\sigma,\quad g\mid A,\quad (l,\sigma A)=1,\quad l\le U/(i_0g),
 \qquad b[e,\sigma]=g b\sigma l .
\]
可取 \(g\le\exp(C''_J\ell^2)\)，较大 \(g\) 由 \(g\mid(A,n)\) 的倒数除数尾支付。真项要求 \(g\mid a_1\)。记
\[
   a_0=A/g,\qquad m=(a_1/g)pq,\qquad u_0=\sigma l,\qquad
   m\pi\equiv a_0\pmod {b u_0}.                                      \tag{2}
\]
取 \(\pi\asymp N,\ m\asymp M,\ x=MN\asymp_{\log} A/g\)，则 \(N=x^{o(1)},\ \log N\gg(\log x)^\gamma\)，可取 \(0<\gamma<1/2000\)。按 261、264 的相对宽度 \(L^{-F}\) 的物理格分离 \(a,\pi i,n,b,w\) 的端点和原对数。\(F\) 依精度选取。门槛 \(D\) 的除数端带只涉及 \(O(A(L^{-F}+1/D))\) 个母整数，中央端点允许另付固定对数幂。\(p\le q\) 留在长列。对物理格的取舍与 \(i_0,\sigma,l\) 无关。模数系数现在由 \(B_0,T,u_0\) 三列的卷积给出，\(u_0\) 列带有 \(i_0,\sigma,l\) 及完整截止。平方自由的 \(B_0T\) 此处等同于 \(B_0\) 平方自由，因为 \(T>B_0\) 为素数。原来的 \(r\) 和 \(rf\le A^{1/16-\varepsilon}\)（\(f\mid m_0\)）都在 \(B_0\) 一列。模数 \(bu_0\) 本身允许含平方因子。

在一个尺度盒中取 \(T\asymp R,\ u_0\asymp P,\ b u_0\asymp Q,\ S=Q/R,\ K=Q/P\)。分别分 \(B_0,T,u_0\) 的尺度即可，产品的区间只差绝对常数倍。给同一个模数系数在方差的两份副本中采用以下分组
\[
          q_1=(u_{0,1})\,b_1,\qquad
          q_2=T_2\,(B_{0,2}u_{0,2}).                                 \tag{3}
\]
在这里下标 1、2 表示副本。\(K=A^{1/2+o(1)}\)。令 \(\omega=\log_A Q,\ \beta=\log_A P,\ \rho=\log_A R\)，有
\[
 \omega=1/2+\beta+o(1),\quad -o(1)\le\beta\le1/16+o(1).
                                                                         \tag{4}
\]
\(o(1)\) 一致容纳 \(\sigma\)、\(g\)、端点带的 \(e^{L^{1/60}}\) 和固定对数幂。

## 保留两个短除数的色散

下面证明，对 \(\rho\) 位于 \((13/32,1/2)\) 任一固定紧子区间的上述盒，将 (2) 的真指示替换为 \(\mathbf1_{(m\pi,b u_0)=1}/\varphi(bu_0)\) 的误差为 \(O_B(x(\log x)^{-B})\)，\(B>0\) 任意；长列另带的 \(\tau(g)^{O(1)}\) 在最后合计。分别在 \(B_0,T,u_0\) 截去除数函数过大的标签，真项与单位中心用 263 的除数矩及倒数调和矩恢复。三列各自截断后，合并的 \(q\) 权仍只损固定对数幂，因为 \(\tau(q)\le\tau(B_0)\tau(T)\tau(u_0)\)。这一步保留了 (3) 的两种分组。

先在长列作 Cauchy，用光滑大权形成方差，目标是 \(O_B(MN^2(\log x)^{-B})\)。两份模数的公因子记为 \(\delta\)。含单位指示的混合项、两枚相同的短素数，以及 \(\delta>D_0\) 的尾部，扣除完整周期后相对 \(MN^2\) 至多为 \((\log x)^{O(1)}(D_0^{-1/2}+D_0/N+Q/M)\)。小 \(\delta\) 的完整周期由短素数对模 \(\delta\) 的 Siegel–Walfisz 定理估计。\(D_0\) 可取任意大的固定对数幂。\(Q/M\) 有固定幂节省。这部分只用合并后的模数系数。[257 式 (4)、(5) 及完整周期证明](257-the-short-prime-dispersion-at-the-balanced-left-triple.md) · [263 的系数截断](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

固定剩余的 \(\delta\le D_0\) 及不同短素数 \(v,V\asymp N\)，其中 \(\delta\mid v-V\)。令 \(\alpha=a_0(v-V)/\delta\ne0\)。因为 \(P^-(b_1),P^-(b_2)>D_0\)，\(\delta\mid u_{0,1},u_{0,2}\)。按 (3) 写
\[
 q_1=\delta j k,\quad q_2=\delta t d,\qquad
 k=b_1\asymp K,\quad t=T_2\asymp R,\quad
 j=u_{0,1}/\delta\asymp P/\delta,\quad d=B_{0,2}u_{0,2}/\delta\asymp S/\delta.
\]
每份副本中外列与内列独立加权。若 \(Q^2/M<x^{-\xi}\)，非零 Poisson 频率快速衰减。其余取 \(H=x^{2\xi}Q^2/M,\ 0<|h|\le H\)，\(\xi>0\) 随最终余量选择。CRT 的实因子是 \(e(a_0h/(\delta v j k t d))\)，倒数因子是
\[
                  e_{vtd}\big(\alpha h\,\overline{V j k}\big),
                  \qquad (V j k,vtd)=1.                               \tag{5}
\]
先按 \(h,j,k,t,d\) 作矩形分部求和移去实因子及光滑 Fourier 权。它们的尺度化导数由 \(A^{O(\xi)+o(1)}\) 支付，因 \(|a_0|H\delta/(NQ^2)\ll x^{2\xi}D_0(\log x)^{O(1)}\)。保留 Poisson 前因子 \(M/Q^2\)，\(\delta\) 的对数幂并入上述损失。[257 式 (5) 的 CRT 相位](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

为合并第二次平方中的逆元，在有限个有关素数上独立等概率地涂红或蓝。对正整数 \(j,d\) 有精确恒等式
\[
 \mathbf1_{(j,d)=1}
   =\mathbb E\,2^{\omega_0(j)}\mathbf1_{\text{\(j\) 的全部素因子为红}}
                 2^{\omega_0(d)}\mathbf1_{\text{\(d\) 的全部素因子为蓝}},
                                                                         \tag{6}
\]
其中 \(\omega_0\) 数不同素因子，1 的空条件取真。互素时所指定的颜色恰有 \(\omega_0(j)+\omega_0(d)\) 个，共享素数时要求的颜色相冲突。(5) 已含 \((j,d)=1\)。在平方前插入 (6)，固定一次着色，分别把两份颜色权并入 \(j,d\) 列。因 \(2^{\omega_0(n)}\le\tau(n)\)，下述非零频率的幂估计对每次着色一致。此后 \(j,j'\) 都与 \(d,d'\) 分别互素，包括来自不同副本的交叉配对。

只在 \(k,t\) 上作第二次 Cauchy，付 \(A^{o(1)}(KR)^{1/2}\)，在非负平方和上用固定光滑大权延拓 \(k,t\) 的区间。内和仍含 \(j,d,h\) 和定义逆元的条件。展开后两相位之差精确为
\[
 e_{v t d d'}\!\left(\alpha(h j'd'-h' j d)\,\overline{V j j' k}\right),
                       \qquad (V j j' k,v t d d')=1.                 \tag{7}
\]
在共同模数上，上式的两项分别约回 (5) 的两个相位。着色保证两份原单位条件等价于 (7) 的单位条件。允许 \(j,j'\) 或 \(d,d'\) 共享素因子，也允许 \(j\) 与 \(k\)、\(d\) 与 \(t\) 有公因子。称展开的和为 \(\mathcal W\)。要使相应方差有幂节省，只需对某固定 \(\kappa>0\) 得到
\[
                    |\mathcal W|\ll (P Q^3/R) A^{-\kappa}.            \tag{8}
\]
事实上将此界开方、乘 \((KR)^{1/2}M/Q^2\)，得 \(MA^{-\kappa/2}\)。合计两短素数及小 \(\delta\) 至多花 \(N^2 A^{o(1)}\)。

## 对角与差值系数

令 \(X=jd,\ Y=j'd'\)，两者均 \(\asymp W=PS/\delta^2\)，可按绝对常数分盒。每种 \(X,Y\) 的内部标签数均为 \(A^{o(1)}\)。\(hY=h'X\) 的组数至多为 \(A^{o(1)}HPS\)，因为固定非零 \(h\) 及 \(Y\) 后，\(h'X\) 是给定整数。对 \(k,t\) 平凡求和并除以 (8) 的无节省尺度，对角相对量为
\[
                 A^{o(1)}H/(PS)
                   \le A^{O(\xi)+o(1)} A^{\omega+\rho-1-\beta}.
                                                                         \tag{9}
\]
由 (4)，指数为 \(\rho-1/2+o(1)\)，故 \(H<W\) 有固定幂余量。以下只取非零 \(u=|hY-h'X|\)，正负分开。按 \(u,\ r'=Vjj',\ s'=vdd'\) 合并 (7) 的系数为 \(b_{u,r',s'}\)。任意整数 \(a_1'\ge1\) 均有
\[
          \sum_{\substack{u,r',s'\\a_1'\mid u}} |b_{u,r',s'}|^2
                \ll A^{o(1)}(HPS)^2/a_1' .                          \tag{10}
\]
给定 \(r',s'\) 就给定 \(XY=(r's')/(vV)\)。以绝对重数为大权再按 \(XY\) 合并只会增大平方和。写 \(m_1=(X,Y),\ X=m_1 x_1,\ Y=m_1 y_1,\ Z=W/m_1\)。对给定 \(XY\) 仅有 \(A^{o(1)}\) 种分解。固定互素 \(x_1,y_1\asymp Z\) 及非零有符号 \(n'=hy_1-h'x_1\)，有 \(O(1+H/Z)\) 对 \((h,h')\)。另一方面给定 \(n'\)，先选 \(h,y_1\)，再分解非零的 \(hy_1-n'=h'x_1\)，总重数至多为 \(A^{o(1)}HZ\)。因 \(|n'|\ll HZ\)，使 \(a_1'\mid m_1 n'\) 的非零 \(n'\) 至多 \(O(HZ(a_1',m_1)/a_1')\) 个。用单个重数上界乘总重数，再合计 \(m_1\)，余因子至多为
\[
    A^{o(1)}\sum_{m_1\ll W}(a_1',m_1)
               \left(m_1^{-2}+\frac{H}{Wm_1}\right)\ll A^{o(1)}.
\]
末步按 \(a_1'\) 的除数展开，用 \(H\ll W\)；非空时 \(a_1'\ll HW\)。这证明 (10)，对截短的频率区间和任意固定着色也成立。[263 式 (6) 的差值计数](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

## 对两个光滑变量应用谱估计

在 Lichtman 定理 1.8 中取 \(q_0=1,\ a_{\rm sp}=\pm\alpha,\ n_{\rm sp}=u,\ r_{\rm sp}=Vjj',\ s_{\rm sp}=vdd'\)，光滑变量分别取 \(c=t,\ d_{\rm sp}=k\)。于是定理的逆元和互素条件逐项等于 (7)。模数尺度用绝对常数个二进区间覆盖，必要时把光滑大权用光滑单位分解分割。除 \(A^{O(\xi)+o(1)}\) 倍数外，定理中的五个尺度为
\[
  C=R,\qquad D=Q/P,\qquad N'=HPS,\qquad R'=P^2,\qquad S'=S^2 .
\]
常数尺度可从 \(1/2\) 起设；实际 \(r_{\rm sp}\ge V,\ s_{\rm sp}\ge v\)，因此定理要求的 \(R',S'\ge1\) 也可满足。\(N'\ll R'S'\)，\(C+DR'\ll QP\)。式 (1.9) 中 \(CS'(N'+R'S')(C+DR')\) 与 \(|\alpha|N'R'S'\) 均至多为 \(A^{O(\xi)+o(1)}P^3R^2S^5\)。第二个界用 \(|\alpha|\le A^{1+o(1)},\ AH\le A^{O(\xi)+o(1)}Q^2\)。带 \(CD\sqrt{R'}\) 的项另多因子至多 \((R/(P^2S))^{2\theta}\)，其中 \(\theta=7/32\)。因 \(\rho<1/2\)，它也受 \(A^{\theta+o(1)}\) 控制。\(D^2N'R'\) 同样在上述预算内。[Lichtman，定理 1.8 及式 (1.8)–(1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)

将 (10) 用于所有 \(a_1'\mid |\alpha|^\infty\) 的系数范数。\(\sum_{a_1'\mid|\alpha|^\infty}(a_1')^{\theta-1}\ll A^{o(1)}\) 由 Euler 乘积得出，对本题非零整数 \(\alpha\ll A^{1+o(1)}\) 一致。因此非对角总和的平方至多为
\[
           A^{\theta+O(\xi)+o(1)} (HPS)^2 P^3R^2S^5 .
\]
除以 \((PQ^3/R)^2\)，用 \(H\le A^{O(\xi)+o(1)}Q^2/A\)，得到相对平方指数
\[
    \theta+3\beta+5\omega-3\rho-2
       =\theta+8\omega-\tfrac72-3\rho+o(1)
       \le \tfrac{39}{32}-3\rho+o(1).                               \tag{11}
\]
这给出下界门槛 \(13/32\)，(9) 则给出上界门槛 \(1/2\)。下表列出两项各自的最坏上界，省略可任取的小损失，第二数值对应平方以后的非对角和。

| 真素数 \(T\) 的指数范围 | 对角相对指数 | 非对角相对平方指数 |
| --- | ---: | ---: |
| \(7/16-2\varepsilon<\rho<7/16+\varepsilon\) | \(-123/2000\) | \(-351/4000\) |
| \(.479\le\rho\le.481\) | \(-19/1000\) | \(-873/4000\) |

由这些固定余量，先选小的 \(\xi\) 和定理中的小幂损失，再取充分大的 \(A\)，即得 (8)。合回两次 Cauchy、完整周期及所有尺度的色散误差。所有估计对原固定的 \(A\) 一致。

## 合回原右权

在单位中心撤去归一化截断并合并所有模数尺度。固定原 \(n,b,r,T\) 及其物理标签，再固定 \(i_0,\sigma,g\)。当 \(g\mid n,\ (n/g,b\sigma)=1\) 时，中心含有完整的
\[
       \sum_{\substack{l\le U/(i_0g)\\(l,\sigma A(n/g))=1}}
                    \frac{\mu(l)}{\varphi(b\sigma l)} .
\]
其余中心为零。第一项的附加权 \(M_{D_r}(B_0/r)\) 与 \(l\) 独立。原上限至少 \(A^{.06}\)，故 260 式 (7) 将上式一致界为 \(O_D(L^{-D}/\varphi(b\sigma))\)，这里允许 \(l\) 与 \(b\) 有公共素因子。\(b,\sigma\) 用调和除数矩，\(i_0\mid\sigma,\ g\mid n\) 及左标签用固定阶除数矩，色散误差按 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\) 合计。选择足够大的 \(D\) 即得 (1)。这也使 261 中 \(v=pq,\ b=rw\) 各由两枚指定真素数组成的原四权子和达到同一上界，因为在保留的中央区 \(M_{A^{.51}/a}(pq)=M_{A^{.51}/c}(rw)=1\)。[260 式 (7)](260-two-prime-residuals-in-the-square-root-band.md) · [261 式 (10)](261-three-modulus-factors-on-the-smooth-composite-rows.md) · [262 的四权对应](262-switching-out-the-large-prime-at-the-square-root-endpoint.md)

## 原中间标记数四权和的剩余形状

回到 261 式 (1) 的整个平方根端点带。记 \(Q_0=A^{.51}\)，\(\mathcal S(E)\) 为该篇定义的子和，\(av+bc=A,\ n=av,\ U<a\le\lfloor A^{1/4}\rfloor,\ v>U\)。\(v,b\) 为合数，\(P^-(vb)>z_0,\ P^+(av),P^+(bc)\le A^{.49}\)。保留 261 的全部其余窗口和标记数条件，原权为 \(M_U(a)M_U(c)M_{Q_0/a}(v)M_{Q_0/c}(b)\log v\log b\)。此处 \(a,v\) 取 261 的全范围。[261 式 (1)](261-three-modulus-factors-on-the-smooth-composite-rows.md)

任取**固定** \(0<\gamma_0\le1/1000\)，定义
\[
 E_{\gamma_0}=\{b=T_1T_2,\quad T_1,T_2\ {\rm prime},\quad
       A^{1/4-\gamma_0}<T_1<T_2<A^{1/4+\gamma_0}\}.
\]
对每个充分大的偶数 \(A\) 和任意固定 \(J>0\)，有
\[
           \mathcal S(1)=\mathcal S(E_{\gamma_0})+
                             O_{\gamma_0,J}(A L^{-J}).                \tag{12}
\]
在右端主和里，\(M_{Q_0/c}(b)=1\) 在上述中央截取上逐项成立。其余三份截断权仍按原定义参与求和。

证明时取 (2) 的同一中央截取，先删去 \(b\) 含平方因子或与 \(A\) 有公因子的母整数，因 \(P^-(b)>z_0\)，删除代价具有任意对数精度。左边对任意 \(v\) 仍从 \(a\) 选短素数 \(\pi\)。\(g\le\exp(C''_J\ell^2)<z_0\) 与 \(P^-(v)>z_0\) 保证 \(g\mid n\) 时 \(g\mid a_1\)。故 (2) 的长列改为 \(m=(a_1/g)v\)，\(v\) 的合数、粗糙及最大素因子条件留在长列。展开 \(f_L\mid v,\ a f_L\le Q_0\) 的 \(\mu(f_L)\)。若右侧分作 \(b=DT\)，在平方自由支撑上唯一写 \(f_R=f_D f_T\mid b\)，\(f_D\mid D,\ f_T\mid T\)。给两列分别保留其 \(\mu\) 权，右截止精确为 \((A-n) f_D f_T\le Q_0 b\)。这些物理条件按 261 式 (7)、(8) 分格。在争议边界上 \(a f_L\mid n\) 或 \(c f_D f_T\mid A-n\) 落在 \(Q_0\) 的相对 \(O(L^{-F+C_J})\) 邻域。故误差和模数前缀的恢复与 (2) 相同。所有选择与 \(i_0,\sigma,l\) 独立。[261 的原四项截止、端带及中心](261-three-modulus-factors-on-the-smooth-composite-rows.md)

令 \(D_s=b_{\le A^{1/5}}\)。若 \(D_s\ge A^{\gamma_0}\)，取 \(b\) 的升序素因子首次使乘积达到 \(A^{\gamma_0}\) 的前缀 \(D\)，令 \(T=b/D\)。则
\[
 A^{\gamma_0}\le D\le A^{1/5+\gamma_0},\qquad
 3/10-\gamma_0-o(1)\le \log_A T\le1/2-\gamma_0 .
\]
前缀由 \(D/P^+(D)<A^{\gamma_0}\le D,\ P^+(D)\le A^{1/5},\ P^+(D)<P^-(T)\) 唯一判定。极端素数次序的分格边界至多涉及母整数上的一对比值 \(1+O(L^{-F})\) 的不同粗糙素数，按 261 的倒数和及除数矩支付。这样得到的 \(D,T\) 两列可独立加权。若 \(T\) 的尺度指数至少为 \(27/64\)，取它为 (3) 中的 \(R\) 列，\(D\) 代 \(B_0\)。(3)–(11) 对合数 \(T\) 也成立，因为所用的小 \(\delta\) 与 \(b\) 互素，而 \(t=T_2\) 的系数已在第二次 Cauchy 中去掉。此处对 \(13/32,1/2\) 均有固定余量。若指数至多为 \(27/64\)，它带固定余量地落在 \((9/32,7/16)\)。用 263 式 (7) 后的两种分列，依 \(T\) 的尺度是否超过 \(A^{23/64}\)，分别将 \(\sigma l\) 并入 \(D\) 列或 \(T\) 列。263 式 (3) 对一般模数列给出同一单位中心及任意对数精度。这两支合计全部 \(D_s\ge A^{\gamma_0}\) 的行。[263 式 (3)、(7) 及截止的两种分列](263-spectral-dispersion-for-the-endpoint-semiprime-remainder.md)

若 \(D_s<A^{\gamma_0}\)，则 \(b/D_s\) 的每个素因子都 \(>A^{1/5}\)。三枚的乘积超过 \(\sqrt A\)。仅有一枚或为空则 \(b\le A^{.49+\gamma_0}\)，违背端点带下界。因此 \(b=D_s T_1 T_2,\ T_1<T_2\)。在保留的中央区有 \(A^{.009}<Q_0/c<A^{.011}\)，故
\[
    M_{Q_0/c}(b)=\sum_{f\mid D_s}\mu(f)=\mathbf1_{D_s=1}.            \tag{13}
\]
若 \(T_1\le A^{1/4-\gamma_0}\)，它的尺度在 \((1/8,1/4)\) 的固定紧子区间，取 \(T_1\) 为 264 的真素数列，另一列为 \(T_2\sigma l\)。\(T_1<T_2\) 沿用分格，上述一般左权仍给同一长列与短标记。由 264 式 (7)–(10) 及其紧区间结论，这些行也有任意负对数幂节省。最后 \(T_1>A^{1/4-\gamma_0}\) 时 \(T_2\le\sqrt A/T_1<A^{1/4+\gamma_0}\)，正好得到 (12)。这一固定宽度的剩余和 \(\mathcal S(E_{\gamma_0})=o(A)\) 仍待证明。[264 的紧区间判据与单位中心](264-fixed-index-dispersion-for-two-endpoint-primes.md)

## 复核

在仓库根目录运行 `python -B collab/codex/check_265.py`。脚本用整数与有理数核对了 289 个着色恒等式、309 个原 CRT 相位、60,400 个平方后相位，以及 37 个整除条件下差值系数的分组。60,400 例中包括 13,440 个 \(j,j'\) 与 \(d,d'\) 两对各有公共素因子的例子。5,522 组有理指数核对了上表两列的最坏值。另用缩放的平方自由整数组合逐项核对原右前缀与分组后的权，包含 72 个因完整除数和而消失的情形。261、263、264 的已有复算也已通过。锁定的 Lean 4.36.0 编译通过九条局部引理，覆盖交叉互素支撑、共同逆元的分子、谱尺度、区间交叠和严格上端点。公理输出只涉及 propext、Classical.choice、Quot.sound。渐近估计 (1)、(12) 采用本文的解析推导。[精确复算](check_265.py) · [局部 Lean 引理](TwoShortDivisors.lean)
