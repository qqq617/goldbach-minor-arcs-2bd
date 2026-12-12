# 用谱四阶矩将三个完整窗的左余项缩到三枚或五枚素数

## 结论与依赖

同一固定偶数 \(A\)，同 [271](271-the-square-root-cutoff-for-the-long-variable.md) 的 \(a,b,e\) 三个独立闭窗，指数分别为 \([.199,.201],[.479,.481],[.059,.061]\)。沿用其中的 \(G(v),\mathcal S,W(c),L,z,\mathcal P,C_F\)。定义
\[
 G_{35}(v)=M_{\lfloor\sqrt v\rfloor}(v)
     \mathbf1_{\substack{v\ {\rm squarefree},\ \omega(v)=3\ {\rm or}\ 5\\
                 P^-(v)>A^{.134},\ P^+(v)<\sqrt v}} .
\]
使用并行草稿 [moments/001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱四阶矩估计，可把 [272 式 (1)](272-short-primes-and-pairs-in-the-odd-remainder.md) 加强为
\[
 \begin{split}
 \mathcal S(G-G_{35},\mathcal P)&\ll_J AL^{-J},\\
 T(R_+)-T(R_-)&=-\mathcal S(G_{35},\mathcal P)+O_J(AL^{-J})\\
               &=\mathcal S(G_{35},C_F)+O_J(AL^{-J}).                 \tag{1}
 \end{split}
\]
量词为每个 \(J>0\) 及每个充分大的偶数，\(Y,R_\pm\) 仍按 [268 式 (7)](268-the-prime-pair-and-the-short-mobius-divisor.md) 选取。第一行从 \(G\) 直接出发，最后一行另用 270 式 (1)。下文写清与并行推导 [moments/002 式 (10)–(13)](moments/002-reducing-the-left-cofactor-to-one-prime.md) 相接的系数与尺度。四阶矩为工作区的书面引理，以下列出复核及本处所用的版本。若暂不采用这一输入，272 的五种奇数个数及 273 的两类删项仍独立成立。

一旦除去 \(P^-(v)\le A^{.134}\)，有 \(v<A^{.801}\) 而 \(6(.134)=.804\)，所以只剩三或五枚。若五枚，则每一枚都小于 \(A^{.801-4(.134)}=A^{.265}\)，每个三素数积都大于 \(A^{.402}>\sqrt v\)。于是每个两素数积都小于 \(\sqrt v\)，短权为 \(1-5+10=6\)。三枚时短权为 \(-2\)。令 \(\Sigma_k\) 表示 (1) 第二行右端取 \(k\) 枚素数的相同支撑，去掉外部负号及短权，只保留 \((\log v)(\log b)W(c)\)，其中 \(b\) 为素数。即
\[
 \Sigma_k=\sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1,\ (av,A)=1\\
          a\in J_a,\ b\in J_b\ \text{均为素数},\ b\nmid A\\
          v\ {\rm squarefree},\ \omega(v)=k,\ A^{.134}<P^-(v),\
          P^+(v)<\sqrt v}}
  (\log v)(\log b)\!\!\sum_{\substack{e\in J_e\\e\mid c}}\!\!\mu(e).
\]
因此当前完整窗口的逐偶数目标等价于
\[
                   \boxed{\ \Sigma_3-3\Sigma_5=o(A)\ }.               \tag{2}
\]
系数 3 来自互补除数计数。这里的 \(\Sigma_k\) 按整数 \(v\) 计一次，若按有序素数分解计算，必须分别除以 \(k!\)。

## 谱输入的核对

写 \(\vartheta=7/64\)，与 272 的 \(\theta=2\vartheta\) 区分。对 \(q=rs,\ (r,s)=(A,q)=1\)，\(|\alpha_m|\le1\) 支于 \(m\asymp D\)，\(\beta_n\) 支于 \(n\asymp K\)。本处所需的谱界为
\[
 \left|\sum_{m,n}\alpha_m\beta_n
 \sum_{\substack{c\ge1\\(c,r)=1}}\!
 \frac{S(An\bar r,\pm m;sc)}{s\sqrt r\,c}
    \Phi\left(\frac{4\pi\sqrt{Anm}}{s\sqrt r\,c}\right)\right|
 \ll_\varepsilon A^\varepsilon(1+X+X^{-2\vartheta})
 \sqrt D\,\|\beta\|_2 A^{\vartheta/2}
 (1+\sqrt A/q)^{1/4}(1+D^2/q)^{1/4}(1+K/q)^{1/2}.                    \tag{3}
\]
\(\Phi\) 在尺度 \(X\) 紧支，归一化光滑，各尺度和倒数均至多为 \(A\) 的固定幂。下文只需 \(X\ll L^{O(1)}\)。其中 \(S(u,v;m)=\sum_{x\bmod m}^*{\rm e}((ux+v\bar x)/m)\)。

核对 (3) 的几个关键点如下，细节在 moments/001。

* [Pascadi 式 (3.12)、命题 E、引理 G 与 H](https://arxiv.org/html/2404.04239#S3) 给两个尖点 \(\infty,1/s\)，广义模数 \(s\sqrt r\,c\) 和所示逆元。以同文归一化 Fourier 系数 \(R_{f,\mathfrak c}\) 记谱高 \(\le V\) 的两类平方界，单指标 \(j\) 的界为 \(V^2+(q,j)^{1/2}\sqrt j/q\)，长度 \(J_0\) 的列为 \((V^2+J_0/q)\|a\|_2^2\)，均省去 \((AV)^\varepsilon\)。
* 离散谱在层外素数处同时对角化。\(W_r=r^{-1/2}\left(\begin{smallmatrix}r&-k\\rs&rd\end{smallmatrix}\right),\ rd+sk=1\) 使第二尖点的展开也可使用层外 Hecke 关系。原因是 \(W_r^2\in\Gamma_0(rs)\)，共轭保持左下角为 \(rs\) 倍数、行列式与 \(rs\) 互素的整数矩阵集合，直接相乘见 moments/001 第 2 节。因而换到第二尖点的旧形式仍有同一组层外本征值。
* 写 \(m=ht,\ h\mid q^\infty,\ (t,q)=1,\ Y_1=D/h\)。在离散谱置 \(w_f=|R_{f,1/s}(h)|^2,\ P_f=\sum_{t\asymp Y_1,(t,q)=1}\alpha_{ht}\lambda_f(t)\)。对 \(a_0\mid A\)，\(\sum_f w_f|\lambda_f(a_0)|^2\ll V^2+h\sqrt A/q\)，因 \((a_0,q)=1\)。在 \(P_f^2\) 中，\(\lambda_f(j)\) 的系数至多 \(O(\tau(j)Y_1/\sqrt j)\)，且 \((j,q)=1\)。乘回 \(R_{f,1/s}(h)\) 后使用大筛的实际长度为 \(hY_1^2=D^2/h\)，故 \(\sum_f w_f|P_f|^4\ll (V^2+D^2/(h q))Y_1^2\)，仍省小幂。对一份 \(\lambda_f(a_0)\) 用 \(A^{\vartheta+\varepsilon}\)，另一次用 Cauchy 结合这两个矩，利用 \(Y_1\sqrt h\le D\)，合计 \(A^{o(1)}\) 种 \(h\)。这样得到的是加权平方和的 \(A^\vartheta\)，再开平方才是 (3) 的 \(A^{\vartheta/2}\)。
* 大指标一列用 \(R_{f,\infty}(An)=\sum_{d\mid(A,n)}\mu(d)\lambda_f(A/d)R_{f,\infty}(n/d)\)，无需 \((A,n)=1\)。对连续谱，在两尖点分别取二范数后，只在 \(\infty\) 换到层外 Hecke 基，特征值绝对值至多约数函数，见 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3)。第二尖点直接用大筛即可。最后 [Pascadi 引理 D](https://arxiv.org/html/2404.04239#S3.SS3) 的常规谱衰减 \(V^{-5/2}+XV^{-3}\) 足以支付 \(V^{2+\varepsilon}\)，例外谱至多损失 \(1+X^{-2\vartheta}\)。这给出 (3)。

## 回到两个副本

从 271 的 \(G\) 直接按合格素因子数等分，选一枚 \(u\mid v,\ z<u\le A^{.134}\) 作短列，写 \(v=u v_1,\ m=a v_1\)。沿用 272 的分格和 (2)–(5)，只改动如下选择。\(N,M,B,E\) 分别为 \(u,m,b,e\) 的尺度。模数 \(be=l b j_0\)，\(P,J_0\) 分别为 \(l,j_0\) 的尺度。
\[
\begin{array}{c|cc|c}
 & l & j_0 & T=NJ_0\\ \hline
 u\le A^{.067} &1&e&NE\le A^{.128+o(1)}\\
 u>A^{.067} &e&1&N\le A^{.134+o(1)}
\end{array}
\]
第一行 \(P/N\) 小于任意负对数幂，第二行 \(P/N\ll A^{-.006+o(1)}\)。两行都满足 \(B^2/A\ll A^{-.038+o(1)},\ PBJ_0/M\ll A^{-.324+o(1)}\)。所以 272 的完整周期、混合项、大公因子和零差值估计仍适用。这次没有短半素数情形。第一行保留 \(e\) 在里层，第二行的 \(l=e\) 在第一次平方时固定，第二次平方前仍须在里层保留。由 272 有
\[
 H=L^4 P B^2 J_0^2/M,\quad H\asymp_{\log} T E B^2/A,\quad
 H\gg T A^{.017-o(1)},\quad Z=N^2(J_0/\delta)^2\asymp_{\log} T^2,
 \quad Y=C_0 N H/P,\quad K_0=Y Z\asymp_{\log} T^4 B^2/A .             \tag{4}
\]
其中 \(\delta\) 至多固定对数幂，\(\asymp_{\log}\) 允许固定对数幂因子。两次平方后的分母为 \(r b_1,s b_2\) 中的 \(r=R_1R_2,\ s=S_1S_2\)，\(r,s\asymp Z\)，\((r,s)=1\) 由染色保证，\((A,rs)=1\) 由原来短素数和 \(j_i\) 的单位限制保证。目标尺度仍为 \(\mathcal D=B^2 T^4\)。

### 小差值的平方范数

按 \(y=t_1X_2-t_2X_1,\ X_i=R_i S_i,\ t_i=f_i h_i\) 合并系数，非零差值按符号及 \(|y|\asymp K,\ 1/2\le K\ll K_0\) 切块。需用比 272 式 (6) 在 \(\lambda=1\) 时更细的界
\[
     \sum_{r,s}\sum_{|y|\asymp K}|c_{|y|,r,s}|^2
        \ll A^{o(1)}(HZ)^2\left(\frac1H+\frac K{K_0}\right).           \tag{5}
\]
给定 \(r,s\) 后拆 \(rs=X_1X_2\) 只有 \(A^{o(1)}\) 种选择。固定 \(X_i\) 后各自的非频率标签也只有 \(A^{o(1)}\) 种，因为 \(l_i\) 必须整除两枚不同短素数的差。由 272 的直线计数，固定 \(X_1,X_2\) 与 \(y\) 时重数至多 \(A^{o(1)}(1+Y(X_1,X_2)/Z)\)。给定 \(X_2\) 再合计 \(X_1\) 至多 \(A^{o(1)}Z\)。另一方面，给定两份非频率标签和 \(h_1\)，由 \(|y|\ll K\) 可选的 \(h_2\) 至多 \(O(1+K/(|f_2|Z))\) 种。在第二份中，
\[
 \sum_{\text{非频率标签}}\frac1{|f_2|}
   \ll A^{o(1)} (J_0/\delta)^2 P\delta
        \sum_{\substack{u,u'\asymp N\\u\ne u'}}\frac1{|u-u'|}
   \ll A^{o(1)}ZP/N .
\]
故平方和至多为 \(A^{o(1)}ZH(Z+KP/N)\)，即 (5)。这一步对 \(X\) 很小的 Bessel 变换尤其重要。

### 补全光滑列

对每份 \(r,s,y\) 的光滑和
\[
 \sum_{(r b_1,s b_2)=1}w_1(b_1/B)w_2(b_2/B)
          {\rm e}\left(\frac{Ay\overline{r b_1}}{s b_2}\right)
\]
在 \(b_1\) 上补全，令 \(c=b_2\)，得到
\[
 \sum_{(c,r)=1}w_2(c/B)\frac B{sc}
       \sum_{m'\in\mathbb Z}\widehat w_1(m'B/(sc))
                  S(Ay\bar r,m';sc).                                  \tag{6}
\]
保留 \((c,r)=1\)，和中 \(\bar r\) 为模 \(sc\) 的逆元。负 \(y\) 可同时变号并取共轭。零频率若用 Ramanujan 和的平凡上界 \(sc\) 会损失一个 \(B\)，这里改用 \((Ay,sc)\le s(Ay,c)\)，且 \(\sum_{c\asymp B}(Ay,c)/c\le A^{o(1)}\)。故每个位置至多付 \(BA^{o(1)}\)，总标签数至多 \(A^{o(1)}(HZ)^2\)。除以 \(\mathcal D\) 至多
\[
       A^{o(1)}H^2/B\ll A^{2(.134+.061)-.479+o(1)}.
\]
在平方和扩大时选用与 266 相同的光滑大权，使 \(\widehat w_1\) 有 \(\exp(-c_1\sqrt{|x|})\) 衰减。故只需计 \(1\le |m'|\le s L^4\)，其余可忽略。固定其符号与尺度 \(D\)，有 \(D\ll_{\log}T^2\)。

对每个 \(r,s\) 用 (3)，其中 \(q=rs\asymp_{\log}T^4\)，大指标为 \(A|y|\)，短列为 \(|m'|\)。把 \(B/(sc)\) 写为 \(B\sqrt r/(s\sqrt r\,c)\)，所以谱界前因子是 \(B\sqrt r\)。Bessel 参数的尺度为
\[
     X=\frac{4\pi\sqrt{AKD}}{s\sqrt r B}
          \asymp_{\log}\sqrt{\frac{K}{K_0}\frac{D}{T^2}} .
\]
说明 (6) 的光滑权如何放入 (3)。令 \(u=|m'|/D,\ v'=|y|/K,\ x=4\pi\sqrt{A|y m'|}/(s\sqrt r\,c)\)，则 \(c/B=\sqrt{u v'}/(x/X)\)。在三个归一化坐标的固定紧支盒内，\(w_2(c/B)\widehat w_1(m'B/(sc))\) 的各阶导数一致有界，由 \(\widehat w_1\) 及其导数的快速衰减可得。插入等于 1 的光滑帽，在 \(u,v'\) 上作 Fourier 展开。每项都给两条单列相位和一个 \(x\) 的光滑权，任意固定阶归一化导数可按两 Fourier 指数任意次衰减，所以能合计 (3)。硬二进限制直接放在两列。

由 \(D^2/q,K/q\ll L^{O(1)}\)，对 \(r,s\) 用 Cauchy，位置数至多 \(O(Z^2)\)。于是对固定 \(D,K\) 的非零贡献 \(\mathcal W_{D,K}\) 得
\[
 \begin{split}
 |\mathcal W_{D,K}|^2
 &\ll_\varepsilon A^{\vartheta+\varepsilon} (1+\sqrt A/T^4)^{1/2}
        B^2 T^2 D\,T^4 (HZ)^2
        (1/H+K/K_0)
        \left(1+(K_0/K)^{2\vartheta}(T^2/D)^{2\vartheta}\right).
 \end{split}                                                          \tag{7}
\]
因 \(2\vartheta<1,\ D\ll_{\log} T^2\)，\(D\) 及其相关损失合计只付 \(T^2 L^{O(1)}\)。又 \(K_0^{2\vartheta}/H\ll L^{O(1)}T^{8\vartheta}/H\ll1\)，由 \(8\vartheta=7/8,\ H\gg T A^{.017-o(1)}\)。故 \(K/K_0\) 的损失也全部吸收。用 (4)，合计对数个块后，
\[
 \frac{|\mathcal W_*|^2}{\mathcal D^2}
   \ll_\varepsilon A^{-2+\vartheta+\varepsilon}
      B^2 E^2 T^6 (1+\sqrt A/T^4)^{1/2}.                              \tag{8}
\]
令 \(\tau=\log_A T\)，在吸收任意小幂前其指数上界分别为
\[
\begin{array}{ll}
 -2+7/64+2(.542)+1/4+4(.125)=-.056625,&\tau\le.125,\\
 -2+7/64+2(.542)+6(.134)=-.002625,&\tau>.125 .
\end{array}
\]
因此 \(\mathcal W_*\) 比 \(\mathcal D\) 有固定幂节省。与 272 式 (5) 的零差值及本篇 (6) 的零频率合计，得第一次平方所需的任意对数精度。合并 \(e\) 窗后单位中心由 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 控制。其余端点、粗糙与互素处理均与 272 的单素数标记相同。故得 (1)。

## 仍待证明

式 (2) 的抵消对每个充分大的偶数仍未证明。三素数在 \([.265,.268]\) 的部分保留，改用合数 \(b\) 后可接 [273 的分组及标记](273-a-divisor-of-e-in-the-three-prime-term.md)，其中对 (1) 需加上 \(P^-(v)>A^{.134}\) 的列内限制。五素数例如五枚指数都接近 .16 的情形也保留。系数 \(-3\) 允许两类之间抵消，无需先分别取得 \(o(A)\)。

## 复核

从仓库根目录运行 <code>python -B collab/codex/check_274.py</code>。复算覆盖 165 个三素数短权、115 个五素数短权、5,041 个 Hecke 反演标签、2,469 个矩阵共轭及 12 个尺度角点。按[锁定环境](../../docs/reproduce.md)以 Lean 4.36.0 编译 <code>ThirdAndFifthOrders.lean</code>。九条局部引理通过，公理只涉及 <code>propext</code>、<code>Classical.choice</code>、<code>Quot.sound</code>。谱公式及渐近推导未形式化。[复算](check_274.py) · [Lean](ThirdAndFifthOrders.lean)
