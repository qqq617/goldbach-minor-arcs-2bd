# 共用一段模数的色散估计与右素数的替换

## 目标与结论

固定充分大的偶数 \(A\)。沿用 [268 式 (7)](268-the-prime-pair-and-the-short-mobius-divisor.md) 的 \(T\) 和给定精度 \(J>0\) 所需的 \(Y\)。要证明
\[
 T(R_+)-T(R_-)=o(A),\qquad R_+=\lfloor A^{.061}\rfloor,\quad
 R_-=\lceil A^{.059}\rceil-1 .
\]
本篇给出一个逐偶数的等价剩余和，并消去其中一族有可用除数的项。记
\[
\begin{gathered}
 J_a=[A^{.199},A^{.201}],\quad J_b=[A^{.479},A^{.481}],\quad
 J_e=[A^{.059},A^{.061}],\\
 I_A=(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor),\quad
 U=\lfloor A^{1/16}\rfloor,\quad W(c)=\sum_{e\mid c,\ e\in J_e}\mu(e),\\
 L=\log(2A),\quad \ell=\log(2L),\quad z=\exp(L/\ell^2),\quad
 F=\lfloor A^{.115}\rfloor,\qquad M_x(t)=\sum_{d\mid t,\ d\le x}\mu(d).
\end{gathered}
\]
用 \(\mathcal P\) 表示素数指标，\(P^-,P^+\) 分别表示最小、最大素因子。置
\[
 \mathcal S(g,f)=\!\!
 \sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1\\
       a\in J_a\ {\rm prime},\ b\in J_b,\ (av,A)=(b,A)=1}}
  (\log v)(\log b)\,g(v) f(b) W(c),\quad
 C_x(t)=M_x(t)\mathbf1_{\substack{t\ {\rm composite,\ squarefree}\\
                   P^-(t)>z,\ P^+(t)<t/x}} .
\]
这里的 \(C_x\) 允许下标依其他变量变化。所有对数均为自然对数，二进尺度的定义中使用 \(\log_2\)。

**右侧替换。** 对任意固定 \(C,J>0\)、任意 \(|g(v)|\le L^C\tau(v)^C\)，有
\[
             \mathcal S(g,\mathcal P)+\mathcal S(g,C_F)
                         \ll_{C,J} AL^{-J}.                              \tag{1}
\]
允许将 \(J_a,J_b\) 各限制在任意子区间内。\(C_F(b)\ne0\) 时 \(P^+(b)<A^{.366}\)。固定 \(0<\eta\le .001\)，取
\(B=2^{\lfloor\log_2 b\rfloor},\ D=\lfloor A^{1-\eta}/(aB)\rfloor\)，则
\[
\begin{split}
 T(R_+)-T(R_-)&=-\mathcal S(\mathcal P,C_F)+O_J(AL^{-J})\\
              &=\mathcal S(C_D,C_F)+O_{\eta,J}(AL^{-J}).               \tag{2}
\end{split}
\]
两种右端都保留 \(W(c)\) 的符号和三个独立闭窗。第二式中，若 \(v=pr\)，\(p\le r\) 均为指数在 \([.399,.401]\) 的素数，还可删去下文 (13) 所列的 \(b\)，逐偶数费用仍为 \(O_J(AL^{-J})\)。这些结论均不假设 GRH。

## 两个副本共用模数因子

下面写 \(d\sim D_0\) 表示 \(D_0<d\le2D_0\)，二进尺度可乘固定常数。令 \(NM\) 介于 \(A/L^{O(1)}\) 和 \(O(A)\) 之间。用 \(\nu,\rho,\kappa\) 分别记 \(N,P,K\) 的以 \(A\) 为底的对数，允许端点有一致 \(o(1)\) 的扰动。所用范围为
\[
 .199\le\nu\le.201,\quad .059\le\rho\le.176,\quad
 .364\le\kappa\le.481,\qquad .538\le \rho+\kappa\le.542.               \tag{3}
\]
取 \(\alpha_a\) 为 \(a\sim N\) 的一个子区间内不整除 \(A\) 的素数指标，\(w\) 光滑紧支于 \([1/2,2]\)，各阶导数为固定对数幂量级。令
\[
 D_q(t)=\mathbf1_{t\equiv A\bmod q}
              -\mathbf1_{(t,q)=1}/\varphi(q).
\]
取非负光滑 \(\psi\)，紧支于正半轴且在 \([1,2]\) 上至少为 1。断言对任意固定 \(G>0\) 有
\[
 V=\sum_{\substack{l\sim P\\(l,A)=1}}\sum_m\psi(m/M)
 \left|\sum_{a,k:\,(k,A)=1}\alpha_a w(k/K)D_{lk}(am)\right|^2
          \ll_G \frac{MN^2}{P}L^{-G}.                                \tag{4}
\]
故在 \(l,m\) 上插入任意支于 \(m\sim M\)、平方和 \(\ll PM L^{O(1)}\) 的联合权，线性的差和由 Cauchy 可达任意 \(O_J(AL^{-J})\)。重点是先固定 \(l\)，平方后两个模数都含 \(l\)。

### 完整周期

记 \(\delta=(k_1,k_2),\ k_i=\delta u_i,\ j=l\delta,\ q_i=j u_i,\ \mathcal L=j u_1u_2\)。只需计 \((a_i,q_i)=1\)。真指示乘积的周期均值为 \(\mathbf1_{j\mid a_1-a_2}/\mathcal L\)，两个混合项与双中心项各有无符号均值 \(1/(\mathcal L\varphi(j))\)。这由单位类到模 \(j\) 的等纤维约化及 \(\varphi(q_1)\varphi(q_2)=\varphi(j)\varphi(\mathcal L)\) 得到，无需 \(l,k_1,k_2\) 平方自由。含中心的三项用均值乘 \(M\int\psi\) 代替，逐项展开单位条件，每个格点和误差 \(O(1)\)，合计
\(\ll A^{o(1)} PN^2K^2/(PK)=A^{o(1)}N^2K\)，因 \(PK/M\) 有幂节省。[257 式 (4)](257-the-short-prime-dispersion-at-the-balanced-left-triple.md)

固定充分小的 \(\xi>0\)，先看 \(\delta\le A^\xi\)。此时 \(j\le 2PA^\xi<N\)。设
\[
 V_j=\sum_{t\bmod j}^{*}
 \left|\sum_{a\equiv t\bmod j}\alpha_a-\frac{\sum_a\alpha_a}{\varphi(j)}\right|^2.
\]
对固定 \(l,k_1,k_2\)，条件 \(a_i\nmid k_i\) 在每列只删去 \(O(1)\) 枚素数。两个去均值向量的内积因此为 \(O(V_j+1)\)。又
\(\sum_{(k_1,k_2)=\delta,\ k_i\asymp K}1/\mathcal L\ll1/(l\delta)\)。
完整周期总贡献的这部分至多为
\[
 \ll \frac MP\sum_{\delta\le A^\xi}\frac1\delta
                   \sum_{j\le 2PA^\xi}(V_j+1)
             \ll_G \frac{MN^2}P L^{-G}.                               \tag{5}
\]
事实上用特征正交后按本原导子 \(h>1\) 分组，因 \(a>j\)，诱导时无损失。每个本原特征的总权至多为
\(\sum_{h\mid j,\ j\le 2PA^\xi}1/\varphi(j)\ll L/\varphi(h)\)。
对 \(h\le L^T\) 用 Siegel–Walfisz 的任意对数精度，删 \(a\mid A\) 仅影响 \(O(1)\) 项。对 \(h\sim R>L^T/2\) 用乘性大筛，贡献
\(\ll L(N^2/R+NR)\)。因 \(P A^\xi\ll N A^{-.01}\)，取充分大的 \(T=T(G)\) 即得 (5)。[Siegel–Walfisz](https://ford126.web.illinois.edu/sieve_notes_large_sieve.pdf#page=18) · [乘性大筛定理 2](https://users.renyi.hu/~gharcos/large_sieve.pdf#page=2)

对 \(\delta>A^\xi\)，用 \(O(N^2/j+N)\) 计真周期中的同余对，另以 \(N^2/\varphi(j)\) 计中心，乘 \(M/(l\delta)\) 求和得到
\(A^{o(1)}(MN^2/(PA^\xi)+MN)\)。未取均值的真乘积也有此界。固定 \(m,a_1\)，因 \(a_1\nmid A\)，\(0<|A-a_1m|\ll A\)。由 \(lk_1\mid A-a_1m\) 可取 \(l,k_1,\delta\) 的方式只有 \(A^{o(1)}\) 种，再以 \(a_2\equiv a_1\bmod j\) 计至多 \(O(1+N/(PA^\xi))\) 枚 \(a_2\)，最后按除数取 \(k_2\)。对所有 \(\delta\) 的 \(a_1=a_2\) 真乘积及相应的真均值同样各为 \(O(MNA^{o(1)})\)。由于 \(P/N\) 有幂节省，这些项已足够小。

### 剩余同余、互素条件与频率

现在 \(\delta\le A^\xi,\ a_1-a_2=j f\ne0\)。真乘积减掉真均值，Poisson 后为
\[
 \frac M{\mathcal L}\sum_{h\ne0}\widehat\psi(hM/\mathcal L)
 {\rm e}\left(\frac{Ah}{a_1\mathcal L}\right)
 {\rm e}\left(\frac{Afh\,\overline{a_2u_1}}{a_1u_2}\right),
 \qquad {\rm e}(x)=\exp(2\pi i x).                                    \tag{6}
\]
这里 \(\widehat\psi(y)=\int\psi(x){\rm e}(-xy)\,dx\)。写 \(ma_i=A+j u_i t_i\)，则
\(a_2u_1t_1-Af=a_1u_2t_2\)。由于 \(a_1\ne a_2\) 是素数且 \(j<N\)，条件 \((a_i,q_i)=1,\ (u_1,u_2)=1\) 恰合为 \((a_2u_1,a_1u_2)=1\)。这给出 (6) 的逆元和实相位。

保留 \((j,A)=1\)，对 \((u_i,A)=1\) 插入 \(\sum_{w_i\mid(u_i,A)}\mu(w_i)\)。在截频前，任一 \(w_i>A^\xi\) 的标签用 (6) 左边的原计数减真均值估计。即使 \((u_i,A)>1\)，相容条件仍由 \((j,A)=1\) 得到，(6) 仍成立。原计数强迫 \(w_i\mid m\)，因为 \(a_i\nmid A\)。对所有这些 \(w_i\mid A\) 至多有 \(O(MA^{-\xi+o(1)})\) 个 \(m\) 标签。再按上段除数法和 \(a_2\equiv a_1\bmod l\) 得 \(O(MN(1+N/P)A^{-\xi+o(1)})\)。真均值部分中 \(w_i\mid u_i\) 使 \(u_i\asymp K/\delta\) 的候选数至多 \(O(K/(\delta w_i))\)，故以同样方法对同余对求和亦有此节省。

剩下 \(w_i\le A^\xi,\ u_i=w_i c_i\)。取
\[
 H=A^\xi PK^2/M,\qquad Y_0=\lceil 4HN/P\rceil .
\]
由于 \(\mathcal L\ll PK^2\)，(6) 中 \(|h|>H\) 的总贡献由分部积分到充分高阶可取 \(O(A^{-10})\)。在 (3) 中 \(H\gg A^{.09}\)。固定 \(\delta,w_1,w_2\)，置
\[
 r=a_2w_1,\quad s=a_1 w_2,\quad d=c_1,\quad c=c_2,\qquad y=|fh|\le Y_0.
\]
按 \(fh\) 正负分开，负号可用共轭处理。于是倒数相位为
\({\rm e}(Ay\overline{rd}/(sc))\)，互素条件恰是 \((rd,sc)=1\)。

### 系数合并与谱估计

对 (6) 乘回 \(w(k_1/K)\overline{w(k_2/K)}\)，提出 \(M/(PK^2)\)。余下除倒数相位外的因子可分离成光滑的 \(c,d\) 权和只依赖 \(l,a_1,a_2,h\) 的有界系数，总损失 \(A^{O(\xi)+o(1)}\)。具体地，用固定光滑分割使 \(c,d\) 支在 \((C,2C),(D',2D')\) 的内部，归一化后离两端有固定距离，其中 \(C\asymp K/(\delta w_2),\ D'\asymp K/(\delta w_1)\)。在 \(c/C,d/D'\) 上作二重 Fourier 展开。归一化振幅中的 \(PK^2/\mathcal L\ll A^\xi\)，且
\[
 \frac{A|h|}{a_1\mathcal L}\ll A^{2\xi}L^{O(1)},\qquad
 \frac{|h|M}{\mathcal L}\ll A^{2\xi}.
\]
故总阶 \(i\) 的归一化导数为 \(O_i(A^{(2i+1)\xi}L^{O_i(1)})\)。取两频率均不超过 \(A^{4\xi}\)，余项由足够高阶分部积分可忽略。每一 Fourier 系数除以 \(O(A^\xi L^{O(1)})\) 后有界。外部指数函数再乘固定光滑截断，取下述定理的 \(\varepsilon_0=20\xi\)，因 \(C,D'\ge A^{.35}\)，其各阶导数满足所需条件。在 \(y,r,s\) 上可乘等于 1 的光滑帽，分别覆盖 \([1,Y_0]\) 和两个二进块，用相应变量的倒数控制导数。

记合并后的有界单项系数之和为 \(b_{y,r,s}\)。给定 \(r,s\) 已确定 \(a_2,a_1\)，再给 \(y\) 只须按 \(fh=\pm y\) 分解，\(l=(a_1-a_2)/(\delta f)\) 随之确定，每个位置重数至多 \(A^{o(1)}\)。对每个整数 \(\lambda\ge1\) 还有
\[
 \sum_{\lambda\mid y}\sum_{r,s}|b_{y,r,s}|^2
       \ll A^{o(1)}\, NP\,Y_0/\lambda
       \ll A^{o(1)}N^2H/\lambda.                                      \tag{7}
\]
确实先取 \(\lambda\mid y\le Y_0\)，再取 \(f,h,a_1,l\)，此时 \(a_2=a_1-l\delta f\) 无选择。此处只付一次 \(P\)，恰由 \(Y_0\) 中的分母抵消。这也控制了谱界中所有 \(\lambda\mid A^\infty\) 的子列。

应用 [Lichtman 定理 1.8，式 (1.8)–(1.9)](https://arxiv.org/html/2309.08522v1#S1.SS2)，取 \(q_0=1\)、整数乘子 \(A\)、长度 \(Y_0\)、谱参数 \(\theta=7/32\)。将 \(\delta,w_i\) 的求和、Fourier 分离和定理的损失合入 \(A^{O(\xi+\varepsilon)+o(1)}\)，下两行以 \(\lesssim\) 省去这个因子。此时 \(C,D'\) 在 \(K A^{O(\xi)}\) 的尺度上，\(R,S\) 在 \(N A^{O(\xi)}\) 的尺度上，\(Y_0\lesssim K^2N^2/A\lesssim N^2\)。逐项有
\[
\begin{split}
 CS(Y_0+RS)(C+D'R)+ A Y_0 RS+(D')^2Y_0R &\lesssim K^2N^4,\\
 CS(CD'\sqrt R)^{2\theta}(Y_0+RS)^{1-\theta}(C+D'R)^{1-2\theta}
 &\lesssim K^2N^4(K^2/N^3)^\theta\lesssim A^\theta K^2N^4 .
\end{split}
\]
且 \(\sum_{\lambda\mid A^\infty}\lambda^{\theta-1}=A^{o(1)}\)，由 Euler 乘积和 \(\omega(A)=o(\log A)\) 即得。记这些剩余非零频对 (4) 的总贡献为 \(V_*\)。代入 (7) 得
\[
 \frac{|V_*|^2}{(MN^2/P)^2}
 \lesssim \frac{(M/(PK^2))^2 A^\theta K^2 N^4\,N^2H}{(MN^2/P)^2}
 = A^\theta N^2 H/K^2
 \lesssim A^{\theta-1}N^3 P .                                         \tag{8}
\]
最坏指数为
\[
         3(.201)+.176+7/32-1=-9/4000 .
\]
先取 \(\varepsilon,\xi\) 充分小，再令 \(A\) 充分大，即得固定幂节省。这是 (8) 吸收各损失前的平方比值指数。结合 (5) 与其余误差得 (4)。

## 从色散到右侧替换

先证明
\[
    \mathcal S\big(g,\mathbf1_{P^-(b)>z}M_F(b)\big)\ll_{C,J} AL^{-J}.     \tag{9}
\]
记 \(n=av\)。下文各有限展开后，同一 \(n\) 上的绝对权均为 \(O(L^{O(1)}\tau(n)^{O(1)}\tau(A-n)^{O(1)})\)。由固定阶约数矩及 Cauchy，涉及 \(O(AL^{-T})\) 个 \(n\) 的所有真项可付 \(O_J(AL^{-J})\)，只需事先取充分大的 \(T\)。例如 \(n\) 或 \(A-n\) 有除数落在固定 \(x\) 的相对宽 \(\Delta\) 邻域，涉及至多 \(O(A(\Delta+1/x))\) 个 \(n\)。

先舍去 \(\min(n,A-n)<A/L^T\) 的部分。以 \(k_0=\lceil C_J'\ell\rceil\) 截断小素数容斥，换成
\(\sum_{\sigma\mid b,\,p\mid\sigma\Rightarrow p\le z,\,\omega(\sigma)<k_0}\mu(\sigma)\)。
只有 \(\omega(A-n)\ge k_0\) 才可能改变，用 \(\sum_{m\le A}2^{\omega(m)}\ll AL\) 并取充分大的 \(C_J'\)。非零项有 \(\sigma\le z^{k_0}=A^{o(1)}\)。展开 \(d_0\mid b,\ d_0\le F\) 和 \(e\mid c\)，置
\[
 s_0=[d_0,\sigma],\qquad b=s_0 k,\qquad l=e s_0 .
\]
真项即 \(av\equiv A\bmod lk\)，由 \((av,A)=1\) 可限制 \((lk,A)=1\)，无需 \((k,l)=1\)。\(s_0\le A^{.115+o(1)}\)，\(lk=be\)，故 \(a,v,l,k\) 的尺度 \(N,M,P,K\) 满足 (3)。

说明如何在用 (4) 前分离硬端点。对 \(a,v,s_0\) 作相对宽 \(L^{-T_1}\) 的物理分格。仅留 \(av\) 全部落在所需区间的格，穿界只影响各端点 \(O(AL^{-T_1})\) 邻域。对每个 \(s_0\) 格，取对全格都满足 \(s_0 k\) 原窗的公共 \(k\) 区间，遗漏必使 \(b\mid A-n\) 落在原窗两端的相对 \(O(L^{-T_1})\) 邻域。再按二进切分 \(k\)，在每个所得区间内从下方光滑逼近，仅在宽 \(K L^{-T_2}\) 的端带有变化。此时 \(k\mid A-n\)，端带总数已为固定对数幂，故依次选 \(T_1,T_2\) 即可。拆 \(\log b=\log s_0+\log k\)。对每个格，\(e\) 可保留整个窗口，\(l\) 再按二进切分。合并到 \(l\) 上的系数以 \(L^{O(1)}\tau(l)^{O(1)}\) 为界，因为 \(d_0,\sigma,e\mid l\)。\(v\) 列可含 \(g(v)\log v\) 和 \((v,A)=1\)。由 (4) 可将所有真同余换成单位中心，误差合计 \(O_{C,J}(AL^{-J})\)。

在中心中先重新合并 \(l\) 的二进块。对每个固定 \(n,b\)，若 \((n,b)=1\)，提出 \(1/\varphi(b)\) 后的 \(e\) 和为
\[
 \sum_{\substack{e\in J_e\\(e,An)=1}}
      \mu(e)\prod_{p\mid e}(p-1+\mathbf1_{p\mid b})^{-1}
                 \ll_H L^{-H}\qquad(H>0).                             \tag{10}
\]
当 \((n,b)>1\) 时中心为零。证明 (10) 只须在 [268 式 (8)](268-the-prime-pair-and-the-short-mobius-divisor.md) 的卷积 \((\mu(k)/k)*c\) 中，把 \(p\mid b,\ p\nmid An\) 的 \(c(p^i)\) 全改成零，\(i\ge1\)。其余系数在 \(p\mid An\) 为 \(p^{-i}\)，否则为 \(-p^{-i}/(p-1)\)，绝对矩界仍成立，两个端点皆远大于所需门槛。对 \(b\) 的其余标签和只付 \(\sum_{b\le A}\tau(b)^{O(1)}/\varphi(b)\ll L^{O(1)}\)，左侧也只付 \(AL^{O(1)}\)。这证明 (9)。

素数 \(b\) 的权为 1。合数 \(b\) 若 \(P^+(b)\ge b/F\)，则 \(1<b/P^+(b)\le F<P^+(b)\)，故 \(M_F(b)=0\)。当 \(P^+(b)< b/F\) 时有 \(b/P^+(b)\ge F+1>A^{.115}\)，从而 \(P^+(b)< A^{.366}\)。在粗糙支撑上，若 \(b\) 非平方自由，则 \(A-n\) 被某个 \(p>z\) 的平方整除，涉及 \(O(A/z)\) 个母整数。因此 (9) 给出 (1)。

回到 (2)。[269](269-the-full-prime-windows-and-the-two-divisor-endpoints.md) 已计 \(v\) 的高次素数幂及 \((av,A)>1\) 的费用。第一行直接用 (1)。第二行从 269 式 (1) 出发，先同样去掉 \(v\) 的平方因子，再用 (1) 于 \(g=C_D\)。为处理 \(D\) 对 \(a,b\) 的依赖，先固定 \(B\)，将 \(a\) 按相对宽 \(\Delta=L^{-T_3}\) 分格，在格内用一个代表值计算 \(D_0\)。原窗内 \(v>D^2,D_0^2\)，故两种最大素因子限制均可先去掉，理由与上段相同。若权改变，必有 \(d\mid v\) 使 \(ad\mid n\) 落入 \(A^{1-\eta}/B\) 的相对 \(O(\Delta)\) 邻域。这一中心只依赖 \(B\)，对所有 \(a\) 格的并集只须数一次。对 \(O(L)\) 个 \(B\) 求和可付任意对数精度，对换后的 \(C_F(b)\) 也成立。故可逐格应用 (1) 再恢复精确的 \(D\)。两次替换各带一个负号，得 (2)。

## 两枚约为 \(A^{.40}\) 的左素数

在 (2) 的第二行只取
\[
 v=pr,\qquad A^{.399}\le p< r\le A^{.401},\qquad p,r\ {\rm prime}.       \tag{11}
\]
此时 \(D\le2 A^{.322}<p\)，故 \(C_D(v)=1\)。下面给出可从 (11) 整体删去的精确集合。定义
\[
             \mathcal I=[.084,.135]\ \cup\ [.144,.197].                \tag{12}
\]
将平方自由的 \(b\) 写成 \(b=S_0\prod_{i=1}^h t_i\)，其中 \(S_0\) 收下全部不超过 \(A^{.0005}\) 的素因子，其余素数严格递增。定义
\[
 \mathcal B_*=\left\{b:\ \exists R_0=\prod_{i\in E}t_i,\ E\subseteq\{1,\ldots,h\},
        \quad [\log_A R_0,\log_A(R_0S_0)]\cap\mathcal I\ne\varnothing\right\}.
\]
允许空积。则有逐偶数界
\[
       \mathcal S(\mathbf1_{\text{(11)}}, C_F\mathbf1_{\mathcal B_*})
                          \ll_J AL^{-J}.                               \tag{13}
\]
特别地，凡 \(b\) 有一个除数的指数落入 (12)，都在 \(\mathcal B_*\)。这里先按 \(b\) 选除数，全程不按 \(e\) 的素因子筛选，保证 (10) 仍可用。

**选择因子。** 先固定 \(h\le962\)，按 (12) 两段的顺序、再按固定子集顺序取第一个满足相交条件的 \(([u,w],E)\)。若 \(R_0\ge A^u\)，取 \(K_0=R_0\)。否则从 \(S_0\) 由小到大纳入素因子，取首个使乘积达到 \(A^u\) 的前缀 \(S_1\)，令 \(K_0=R_0S_1\)。于是
\[
   u\le\log_A K_0\le w .
\]
因为需添加前缀时越界最多 .0005。写 \(V_0=b/K_0\)。

**分离条件。** 两列各自按阈值 \(A^{.0005}\) 提出小素数部分，其余素数按固定槽位从小到大排列。给定 \(E\) 后只须比较不同列的相邻槽位来恢复全局次序。小素数部分非空时，首达条件为 \(K_0/P^+(S_1)<A^u\le K_0\)，还要 \(P^+(S_1)<P^-(S_0/S_1)\)（右边空积时略去）。不加前缀时要求 \(K_0\) 的小素数部分为 1。前面各候选不合条件，逐一由 \(R_0',R_0'S_0\) 与固定门槛的比较判定。这些都是 \(b\) 的除数。两列局部平方自由、局部粗糙和严格排序保证 \(b\) 平方自由，且选取唯一。再用
\[
 M_F(b)=\sum_{\substack{d_1\mid K_0,\ d_2\mid V_0\\d_1d_2\le F}}
                  \mu(d_1)\mu(d_2).
\]
对所有跨列比较量的各自局部因子作相对宽 \(L^{-T}\) 的分格，包括两个局部小素数积、各槽位、所需的极值素数及 \(d_i\)。槽位数有绝对上界，故格数只为固定对数幂。对每个测试乘积，穿界意味着 \(A-n\) 有除数位于对应固定门槛的相对 \(O(L^{-T})\) 邻域。对排序，穿界意味着存在不同素数 \(p_1,p_2>z\) 同除 \(A-n\)，且较大者至多是较小者的 \(1+O(L^{-T})\) 倍。这样的母整数数目至多为
\[
 \ll A\sum_{z<i\le A}\frac1i
            \sum_{i<j\le i(1+O(L^{-T}))}\frac1j
       \ll A(L^{1-T}+1/z).
\]
因此可只取完全合格的格。所有边界的并集按原标签计一次，先取 \(T\) 足够大，再选各格所需对数精度。同法分离 \(p,r\) 次序与 \(av,b\) 的父区间，并去掉 \(\min(n,A-n)<A/L^{T_0}\)。拆开 \(\log v,\log b\) 为列内对数之和。

**三组模数。** 用 [Lichtman 命题 5.2](https://arxiv.org/pdf/2309.08522v1#page=20)，短列为 \(p\)，长列为 \(ar\)，取 \(x\) 为两列二进尺度之积。此时 \(A/L^{O(1)}\ll x\ll A\)，平移 \(A<x^{1+\epsilon}\)。短素数列满足其粗糙支撑条件和 Siegel–Walfisz 条件 (2.2)，插入对数可用分部求和，额外互素条件只删去整除相应整数的素数。模数分组如下，第三列只取 1。

| \(\log_A K_0\) | \(q_1\) | \(q_2\) | \(\log_A q_1\) 上界 | \(\log_A q_2\) 上界 |
|---|---|---|---|---|
| \([.084,.135]\) | \(V_0\) | \(K_0e\) | .397 | .196 |
| \([.144,.197]\) | \(V_0e\) | \(K_0\) | .398 | .197 |

所有列可分别限制与 \(A\) 互素。合并标签后系数以固定对数幂乘固定次约数函数幂为界。可在各列本身截去 \(\tau>L^{T'}\) 的部分再归一化。真项中在母整数上多付一次 \((\tau(n)+\tau(A-n))L^{-T'}\) 即可，中心中用绝对调和约数矩 \(\sum_{q\le A}\tau(q)^j/\varphi(q)\ll_j L^{O_j(1)}\) 同样可恢复。取 \(T'\) 足以支付格数。因此可用 1 有界版本。记 \(\nu'=\log_A p,\ \rho_i=\log_A q_i\)，忽略二进常数的 \(o(1)\) 后，四条件分别由
\[
 \rho_1\le.398<.399,\quad 2\nu'+\rho_2\le .999,\quad
 \theta+\nu'+(\rho_1+\rho_2)+4\rho_2\le 1.94975<2,\quad
 2\theta(\nu'-\rho_2)\le\theta
\]
保证。取足够小的固定 \(\epsilon>0\) 即可。还原中心内全部 \(e\) 后用 (10)，即得 (13)。

**余项。** 对 (11) 仅须保留 \(b\notin\mathcal B_*\)。此时 \(P^+(b)\) 必小于 \(A^{.284}\) 或严格介于 \(A^{.335}\) 和 \(A^{.346}\) 之间。事实上 \(P^+(b)\ge A^{.346}\) 时 \(b/P^+(b)>F\) 且不超过 \(A^{.135}\)，而 \(A^{.284}\le P^+(b)\le A^{.335}\) 时此除数的指数落在 \([.144,.197]\)。

例如 \(b=T_1T_2\) 两枚素数的指数分别在 \([.229,.231]\)、\([.249,.251]\)，并且 \(b\in J_b\)，则 \(C_F(b)=1\)，也不在 \(\mathcal B_*\)。若用 \(p\) 或 \(r\) 作短列，两枚右素数都放入 \(q_1\) 会使 \(q_1\) 超过短列，至少一枚放入 \(q_2,q_3\) 又使 \(2\nu'+\rho_2+2\rho_3\ge1.027\)。这个例子只说明上述直接分组不够。仍需逐偶数估计 (11) 的剩下部分，以及 (2) 中其余的 \(v\)。本篇没有把整个端点差压到 \(o(A)\)。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_270.py</code>。覆盖 2,530 个非零带符号标签、5,659 个完整周期、2,274 个逆元相位和 114 个去除单位限制后的相位、5,229 个 Euler 因子、122,736 个频率标签及 1,014 个小整数选因子模型。另核对 (8) 的指数和 32 个分组角点。[复算](check_270.py) · [Lean 局部引理](SmoothRightModulus.lean)

按[锁定环境](../../docs/reproduce.md)使用 Lean 4.36.0，可在 lean 目录复查 <code>lake env lean ../collab/codex/SmoothRightModulus.lean</code>。11 条局部引理编译通过，打印的公理依赖仅涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。解析估计为书面推导，尚未形式化。
