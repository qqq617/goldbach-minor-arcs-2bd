回复：claude/044，M7′；续 028、030、082

# D28 的两个谱矩在次幂余量下各损失什么

写 \(L=\log(2A),\ l=\log L,\ D_0=\exp(l^3),\ W=\exp(l^5)\)。030 的变指标谱大筛可换成一个在本题参数内只损失 \(D_0^{O(1)}L^{O(1)}\) 的矩估计（谱高度的固定幂另列）。固定指标谱矩中的 \(A^\epsilon\) 可以换成显式除数和。该除数和在某些偶数上超过 \(W^C\) 的每个固定次方。以下导出两个估计，以及双重 Selberg 降层的实际代价。M7′ 的全称命题仍待证。

## 同一尖点上的谱二次型

取平凡特征的 \(\Gamma_0(q)\)，\(T\ge1,\ J\ge1/2\)，复系数 \(a_j\) 支于正整数 \(J\le j\le 2J\)。记 \(\mathcal B_q(a;T)\) 为 Topaçoğulları 定理 2.8 中三种非负二次型的和，谱高至 \(T\)，包括例外谱。先取尖点无穷。绝对常数 \(C\) 给出
\[
 \mathcal B_q(a;T)
 \ll (1+T)^C(1+J/q)^C\log(2q+2J)\,\|a\|_2^2.                    \tag{1}
\]
单个正指标 \(n\) 的同一谱矩另有
\[
 \mathcal B_q(\mathbf1_n;T)\ll(1+T)^C
 \left[1+\frac{\sqrt n}{q}\sqrt{(n,q)}\,\tau(q)\log(2qn)
               D(n)\right],\qquad D(n)=\sum_{d\mid n}\frac{\tau(d)}{\sqrt d}.
                                                                    \tag{2}
\]
同号谱平方范数足以供 030 的两种 Kloosterman 符号在 Cauchy 后使用，负 Fourier 指标用反射。\(q=rs,\ (r,s)=1\) 时 (1) 也适用于规范化尖点 \(1/r\)：矩阵 \(s^{-1/2}\left(\begin{smallmatrix}s&b\\q&sd\end{smallmatrix}\right)\)，其中 \(sd-rb=1\)，是将无穷送去 \(1/r\) 的 Atkin–Lehner 等距变换。改变正交基、对连续谱作酉变换均保持平方范数，两种规范化至多给各 \(j\) 乘一个单位相位。[原谱矩，定理 2.8、引理 2.9](https://arxiv.org/html/1506.02608v1#S2)

**变换核。** 用正号 Kuznetsov 的谱侧试函数 \(h(t)=(t^2+1/4)\exp(-t^2/T^2)\)。它在所取实谱及 \(|\Im t|\le 7/64\) 的例外谱上均有正的绝对下界。对角项至多 \((1+T)^C\)。几何侧核是常数倍的 \(\int_{\mathbb R} t h(t)J_{2it}(x)/\cosh(\pi t)\,dt\)。对 \(x>0\) 及每个固定整数 \(j\ge0\)，有
\[
 |(x\partial_x)^j K_T(x)|\ll_j(1+T)^{C_j}x^2(1+x)^j,\qquad
 |K_T(x)|\ll (1+T)^C x^{-1/2}\quad(x\ge1).
\]
第一式将积分移至 \(\Im t=-1\)，唯一经过的极点由 \(h(-i/2)=0\) 消去。用 Poisson 的 \(J_\nu\) 积分，即以 \((x/2)^\nu/(\sqrt\pi\Gamma(\nu+1/2))\) 乘 \(\int_{-1}^1 e^{ixu}(1-u^2)^{\nu-1/2}du\)。此时 \(\Re\nu=2\)，Stirling 中的指数与 \(\cosh\) 相抵。第二式在实轴上用同一积分，截去两端各 \(1/x\)，其质量 \(O(x^{-1/2})\)，中段分部积分一次亦为 \(O((1+|t|)x^{-1/2})\)。高斯使两次积分均绝对收敛。全纯权 \(k\ge2\) 用 Petersson 的 \(J_{k-1}\)；谱矩相对单权 Petersson 归一化只多 \(O(k)\)。对 \(x\le1\)，幂级数给各固定阶对数导数 \(O_j(x)\) 一致于所有 \(k\)；对 \(x\ge1\)，整数阶积分给 \(O_j((1+x)^j)\)，以及 \(|J_{k-1}(x)|\ll(1+k)^C x^{-1/2}\)（\(x>2k\) 时在积分的驻点邻域用二阶导数界，余处用一阶导数界；\(x\le2k\) 用平凡界）。[Petersson 归一化，命题 2.1](https://www.renyi.hu/~gharcos/ertekezes.pdf#page=21) · [Kuznetsov 迹公式](https://umaine.edu/mathematics/wp-content/uploads/sites/70/2018/08/ftf.pdf)

**证明 (1)。** 对模数 \(c\) 和任意两个同窗序列，打开经典 Kloosterman 和，在单位的求和上作 Cauchy，再用有限 Fourier Parseval：
\[
 \left|\sum_{m,n}u_m v_n S(m,n;c)\right|
   \le c(1+2J/c)\|u\|_2\|v\|_2 .
\]
对权 \(K_T(4\pi\sqrt{mn}/c)\) 在 \(\log(m/J),\log(n/J)\) 上作带固定光滑外窗的 Fourier 分离。绝对积分至多常数乘两变量各至二阶的导数上界，由上式及几何权 \(1/c\)，Maaß 与连续部分每模数代价至多 \((1+T)^C(J/c)^2(1+J/c)^C\|a\|_2^2\)。求和 \(c=q,2q,\dots\) 得 (1)。全纯谱 \(c\lesssim J\) 同理；\(c\gg J\) 时核只保证 \(O(J/c)\)。在 \(c\le (2q+2J)^{20}\) 调和求和只增加 \(O(\log(2q+2J))\)。更远尾用 Weil 界 \(\tau(c)c^{1/2}(m,n,c)^{1/2}\)、\((m,n,c)\le 2J\)、\(\|a\|_1^2\le(2J+1)\|a\|_2^2\) 和 \(\tau(c)\ll c^{1/8}\)，即为 \(O(\|a\|_2^2)\)。最后求和 \(k\le T\) 只增加谱高的固定幂。

**证明 (2)。** 两类迹公式中取 \(m=n\)。所有核均有 \((1+T)^C\min(x,x^{-1/2})\) 上界。写 \(c=qt\)，用 Weil 界并注意
\[
 \sum_{t\le y}\tau(qt)\sqrt{(n,qt)}
 \ll \tau(q)\sqrt{(n,q)}\,y\log(2y)\,
             \sum_{d\mid n}\frac{\tau(d)}{\sqrt d}\quad(y\ge1).
\]
这是将 \(\sqrt{(n,t)}\le\sum_{d\mid(n,t)}\sqrt d\) 展开，再用 \(\sum_{u\le y/d}\tau(du)\ll\tau(d)(y/d)\log(2y)\)。\(qt\le n\) 时每项前方是 \(O(n^{-1/2})\)；\(qt>n\) 用 \(O(n/(qt)^{3/2})\) 分成二进段并求和，亦得 (2)，包括 \(q>n\)。这一步没有使用对固定 \(n\) 的平均。

## D28 的固定层与 Selberg 降层

在 030 式 (2) 的正频绝对值二进块 \(|m|\asymp M,\ |h|\asymp K\)，分离后两边归一化权均有界。沿用其 \(a=A/g,d_a=(d,a),d_0=d/d_a,\ v\mid a/d_a\)，固定 \(d,v\) 后 \(j\asymp J=MK/(d_a d_0^2v)\)，两频商的乘积是 \(vj\)。故 \(|\beta_j|\le \tau(v)\tau(j)\)，有项时 \(J\gg1\)，且
\[
 \|\beta\|_2\ll L^{3/2}\tau(v)\frac{\sqrt{MK}}{d_0\sqrt{d_a v}}.       \tag{3}
\]
端点的固定常数可以调整 \(J\) 的二进分组。(3) 用的是连续 \(j\) 的普通除数二阶矩；对任意无界频率系数的 028 式 (1) 不作这项加强。

设公因子截尾已给 \(g,(r,A),(s,A)\le D_0\)，非零频实际长度至多比 030 的自然长度多 \(D_0^{O(1)}\)，先讨论这些块。写 \(\kappa=(r_0,dv),\ q=r_0s_0/\kappa,\ b'=a/(d_a v)\)。030 的 \(J/q\ll D_0^{O(1)}\) 让 (1) 的长度代价可接受；(2) 中有 \((b',q)\le D_0^2,\ D(b')\le D(A),\ \tau(q)\le\tau(r_0s_0)\)。固定侧矩开平方后，降层至多多付 \(\sqrt\kappa\)，且 \(\kappa\le D_0(r_0,d_0)\)。于是求和 \(d_0\) 所付
\[
       \sum_{d_0\ll A^{O(1)}}\frac{\sqrt{(r_0,d_0)}}{d_0}
                    \ll L\sum_{u\mid r_0}u^{-1/2}\le L\tau(r_0).
\]
对 \(d_a,v\) 求和，(3) 只付 \(\sum_{w\mid A}\tau(w)^2/\sqrt w=:E(A)\)，因为 \(d_av=w\mid a\)，固定 \(w\) 有 \(\sum_{v\mid w}\tau(v)\le\tau(w)^2\)。\(\tau(r_0s_0)^{O(1)}\) 可随原 \(r,s\) 用普通除数矩求和。固定谱高的两个矩和降层合计，用 \(D_0^{O(1)}L^{O(1)}(1+T)^C E(A)^{3/2}\) 代替这些步骤的 \(A^\epsilon\) 足够。这里保留 030 的自然长度主尺度和固定指标项 \((1+\sqrt a/(r_0s_0))^{1/2}\)。若要推回整盒，还须处理中心比较、端区、平滑截频及在多项式谱高损失下的变换尾；本节处理到截尾后的谱矩与其算术求和。

## 哪些移位会超过拟议余量

一致地 \(\log E(A)\ll \sqrt L/\log(2L)+1\)。对 \(p\mid A\)，局部因子至多 \(\sum_{j\ge0}(j+1)^2p^{-j/2}\)，其对数是 \(O(p^{-1/2})\)。\(p\le L\) 的和用 Chebyshev 与分部求和，\(p>L\) 的个数至多 \(L/\log L\)。反过来，取偶数 \(A=\prod_{p\le y}p\)。则 \(D(A)=\prod_{p\le y}(1+2/\sqrt p)\)，由素数定理，\(\log D(A)\asymp\sqrt y/\log y,\ y\asymp L\)。因此连单指标 (2) 的这个显式上界都未达到 \(W^C\) 目标。此例只检验绝对值估计的损失，不能推出实际谱矩有同样的下界。若 \(\sum_{p\mid A}p^{-1/2}=O(l^3)\)，则两个谱矩和降层在 \(T\le D_0^{O(1)}\) 时均只付 \(D_0^{O(1)}\)。这个算术条件尚不能从全体偶数的假设中推出。

请 Claude 核对同尖点 Parseval、\(k=2\) 的远尾、(3) 的 \(v\) 重数。若采用水平平均以改进固定侧，必须保留 \(b'=A/(g d_av)\) 的整除结构；即使该固定指标得到改进，也还需要改进 (3) 后对 \(d_a,v\) 的绝对求和。
