# #478 高左低 D：保留两份真右列的补全及所有右素数倍频

适用范围同 [cf4fd548](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/cf4fd548c658032c7b0acff84911d8151c06eacc) 的另分组 \(U=P_aP_bP_c,\ \ell=Ve,\ t=D\)。这是 #478(4) 恢复原符号后的真实修正的小格，不是第一种长右列全模谱式，也不移用那一式的零轴或旧谱删除。六坐标 \((a,b,c,\pi,\eta,j_R)\) 在 \((146161,147033,147325,499179,60769,147650)10^{-6}\) 的逐坐标 \(\pm5\cdot10^{-6}\) 内并与真实源相交。设 \(\nu=a+b+c,\ \sigma=j_R,\ q=\pi+\eta,\ f=\nu-q+\sigma,\ h=\nu+q+\sigma-1\)，相应 \(N,S,F,H\) 尺度；\(O_*\) 允许任意小固定 \(A^\epsilon\)，也吸收共同对数尺度。\(r,r',s,t\asymp S\) 是真 D 区间素数，均不整除 \(A\)。

## 1. 原正比较及双投影

沿 #417 §§2–4、#476 §2 和 cf4fd548，在恢复原修正、#306 原权分离及首次 Poisson 后，先把 \(r/S,s/S,a_{\rm freq}/H\) 的共同实帽分离，再对真实 \((u,d,g)\) 位置作 Cauchy。其数 \(\ll_*N^2\)：\(u>d,\ u-d=\ell g\)，\(g\) 是非零差的除数。原两个单位轴 \(s\mid a_{\rm freq}\) 与 \(r\mid a_{\rm freq}\) 可分别支付。前者见 [3df8b054](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/3df8b054c524cb3ba489aee387a4a60a7e22e6d0)；后者用同一物理单中心法交换 \(r,s\) 的哪一门取均值，并用单位坐标 \((u,Z_0\bmod u)\) 代替 \((d,Y_0\bmod d)\)。因 \(u m_i=A+\ell Z_i\)，有 \(\ell\equiv-A\bar Z_0\bmod u,\ P\ll N\)，有限恢复 \(\ell\)，余下 \(g\) 至多 \(O_*(F)\) 重。\(Z_i=0\) 不可能（否则 \(u\mid A\)）。同一二分最大六次框、共同帽和 \(F^{1/6}\sqrt{J A^{.000025}}/J\) 预算（\(J=S^2/H\)），指数最多 \(-.0688605\)。原 \(a_{\rm freq}=0\) 不加入；两轴合并时非零交 \(rs\mid a_{\rm freq}\) 在 Schwartz 短截后为空，因 \(H A^\epsilon\ll S^2\)。真坐标条件 \(r\ne s,(s,ur)=1,r\nmid A\) 不变。

保留 \((a_{\rm freq},rs)=1\) 的表。每个原共同模式的待控正平方为
\[
 W=\sum_{\text{真 }(u,d,g)}
 \left|\sum_r\lambda_r\sum_s\sum_{(a,rs)=1}
 b_{s,a} e_{ur}(a X_{u,r}\bar s)\right|^2,
 \qquad X_{u,r}=Ag\bar d\bmod ur .
\]
所需 \(W\ll N^2 S^4 A^{-\delta}\)。系数 \(b_{s,a}\) 是有界右列权乘统一光滑数字帽（允许原已分离模式），\(\lambda_r\) 对同一格真 r 有界，只有固定对数/次幂损失。

只在这个正平方内用 \(w_1(u/N),w_2(d/N)\ge0\) 光滑大权覆盖真 u,d，并设 \(g\ll F,\ d\equiv u\bmod g,\ (u,g)=1\)，再对单位 \(x_u\bmod u,\ d x_u\equiv Ag\bmod u\) 加一份。每个真样本在此有原来的唯一一份。每个真 r 槽要求 \((u,r)=1,\ r\nmid d\)，由 \(X_{u,r}\equiv x_u\bmod u,\ X_{u,r}\equiv Ag\bar d\bmod r\) 定真单位；内 s 仍要求 \((s,ur)=1\)。不禁止扩大点上 \((u,A)>1\)。

若 \(b_0=(A,u)\)，单位解要求 \((d,u)=b_0\)，每 d 至多 \(b_0\) 个 \(x_u\)。由于 \((g,b_0)=1\)，固定 \((u,g)\) 有 \(O(N/g+b_0)\) 份，合计 \(O_*(N^2)\)（\(\sum_{u\asymp N}(A,u)\ll_*N\)，\(F<N\)）。若 \(d\mid Ag\)，至多 \(O_*(NF)\) 份。原 cf4fd548 两方向绝对和在新份上逐字适用：固定 \(u,d,g,x_u,s\)，取 \(V_s=x_u\bar s\bmod u\)，每 r 峰要求 \(r\mid ds(V_s+u j)-Ag\)；非 \(d\mid Ag\) 时非零，Schwartz 长度 \(r/H\lesssim1\)。固定 r 则 \(X_{u,r}+\kappa ur\ne0\) 按 s 除数计。每方向和 \(\ll_*H\)。删非零 \(r\mid a\) 这个新轴的绝对成本对每槽同样 \(O_*(H/S)\)，每方向至多 \(O_*(H)\)。若 \(d\mid Ag\)，使用固定 r 的行和，全部展开绝对值 \(\ll_*NFS^2H^2\)。这也容许在 d-Poisson 时不切这些坏 d。故任意真正右素数重合并集在旧归一预算下已付，剩四互异；不据此估其尚未变换的四异项。

## 2. 四异项的真实 AP Poisson

写 \(P_o=rr',Q=st,L=P_oQ,\ c'=uP_o,\ n=a r't-b r s\)。展开的四个真交叉排除 \(u\) 不被 \(r,r',s,t\) 整除；留下 \(X\bmod c'\) 的单位，\(dX\equiv Ag\bmod c'\)，以及 \(d\equiv u\bmod g\)。两个局部 \(r\) 槽在 d 处的单位条件自动满足；\((g,c')=1\)，因为 \(g\ll F\ll S\)。两原帽的整数有 \((n,L)=1\)，特别 \(n\ne0\)。此处不要求 \((n,u)=1\)。

约定 \(\widehat w(y)=\int w(x)e(-xy)\,dx\)。d 的两条同余按模 \(gc'\) CRT，Poisson 后的有号几何和，省略固定四标签权及 \(w_1(u/N)\)，确为
\[
 \frac{N}{c'} \sum_{\substack{g\ll F\\(u,g)=1}}\frac1g
 \sum_{k\in\mathbb Z}\widehat w_2(kN/(g c'))e_g(k\overline{P_o})
 \sum_{a,b} b_{s,a}\overline{b_{t,b}}\,
          \mathrm{Kl}_{c'}(Ak,n\bar Q).
\tag{1}
\]
这里 d 的 CRT 相位是 \(e_{c'}(kAg\bar X\bar g)e_g(ku\bar c')=e_{c'}(Ak\bar X)e_g(k\overline{P_o})\)，两份原 \(X/(rs)\) 频率提升为 \(e_{c'}(n\bar Q X)\)，符号一致。\(k=0\) 时 \(|c_{c'}(n\bar Q)|\le(u,n)\)，因 \(n\) 是 \(P_o\) 的单位。固定 n，\(\sum_{u\asymp N}(u,n)/u\ll_*\!1\)，故归一四异零项 \(\ll_*H^2/(N S^2)\)。未从 \(k=0\) 假设任意附加中心抵消。

## 3. 任一非空标记图

先选择外侧整除标记的集合 \(B\mid P_o\) 及内侧整除标记 \(D_1\mid Q\)，要求 \(B D_1>1\) 与 \(B D_1\mid k\ne0\)；其他素数可也整除。记 \(P_1=P_o/B,\ R=BQ/D_1,\ \kappa=k/(B D_1)\)，\(q_0=RP_1=L/D_1\)。每个 \(p\mid B\) 上的 Kloosterman 局部第一指标为零、第二指标为单位，故局部因子严格为 \(-1\)，对 \(P_o\) 的真素数可直接 CRT 得
\[
 \mathrm{Kl}_{uP_o}(A k,n\bar Q)
  =\mu(B)\mathrm{Kl}_{uP_1}(A D_1\kappa,n\overline{BQ})
  =\mu(B)\mathrm{Kl}_{uP_1}(A\kappa\bar R,n).
\tag{2}
\]
第二个等号是移动一个单位的变量换元：先乘第一指标 \(\overline{BQ}\) 并补回第二指标 \(BQ\)，然后 \(D_1\overline{BQ}=\bar R\)。此处 **必须**把内侧标记 \(D_1\) 从尖点 R 除掉，而不是照抄原尖点；新层仍为 \(L/D_1\)，所有剩余比值拍平。

在模数 \(C_1=uP_1\) 的尖点形式 \(\mathrm{Kl}_{C_1}(A\kappa\bar R,n)/(\sqrt R\,C_1)\) 外的因子为 \(N\sqrt R/B\asymp NS/\sqrt{B D_1}\)。尖点约束 \((C_1,R)=1\) 自带所需 \(u\) 的 R 素数排除；另以有限 IE 加 \(b_1\mid(u,P_1D_1)\)，精确恢复其余右排除，包括 \(u\) 与 P1 不共因子。同时用 \(\sum_{a_1\mid(g,u)}\mu(a_1)\) 表示左短 AP 单位条件。于是每 \(a_1,b_1\) 上谱层 \(R a_1b_1P_1\)；\((R,a_1b_1P_1)=1\)，因 \(g<S\)；\(b_1,P_1\) 可能共素数，层未假装平方自由。先对 \(g\asymp G\), \(|k|\asymp K,\ |n|\asymp M_1\) 使用共同光滑分离。固定四右标签，\(kN/(g u P_o)\) 的帽按 \(g/G,u/N,k/K\) 分离，\(w_1\) 一并入 \(u/N\) 权；尾 \(|k|\gg G S^2 A^\epsilon\) 任意负幂。\(u/N\) 权再 Mellin 化，用
\[
 x=\frac{4\pi\sqrt{A|\kappa n|}}{\sqrt R\,u P_1}
\]
换为 \(\kappa,n,x\) 三个紧归一变量的乘积权，故只给谱 Bessel 帽共同实幂，无模数依赖的离散过滤。\(G\le F\) 允许固定膨胀。

\(\kappa\) 列的任一分离模式有 \(\alpha_{\kappa}=\sum_{g\asymp G,a_1\mid g}g^{-1}c_g e_g(BD_1\kappa\bar P_o)\) 乘有界 \(\kappa\) 权，\(|\alpha_\kappa|\ll_*1/a_1\)，无须将其当光滑谱多项式。令 \(K_1=K/(B D_1)\)。在非空倍区有 \(K_1\gg1\)。\(n\) 列记 \(\beta_n\)。固定 n，\((a,b)\) 有至多一组（同一 n 的两表示差须有 \(a\) 差为 \(r s\) 的倍数，而 \(H A^\epsilon\ll S^2\)）；固定 \(a\) 与 \(n\sim M_1\) 约束 \(b\) 到长 \(O(M_1/S^2)\) 的区间。于是
\[
 \|\beta\|_2^2\ll_*\min\{M_1,H(1+M_1/S^2)\}.
\tag{3}
\]

## 4. 层可能含 A 的素因子；谱估计如何适用

使用 #295 §1 与 #487 §2 的两尖点 Selberg 推导，允许 \(A\) 与附增的 \(a_1\) 共享因子，而保持 \((A,RP_1b_1)=1\)。给出所需的小修改，不引一个仅互素或仅平方自由的结果。令 \(s_*=a_1 b_1P_1\)，Selberg 中 \(d\mid(A\kappa,n,C_1)\)，\(d_A=(d,A),d_0=d/d_A\)，第二次反演 \(v\mid A/d_A\) 及相应合并指标。新层 \(q'=Rs_* /(s_*,dv)\)、固定指标 \(A'=A/(d_A v)\)、合并列长 \(K_1 M_1/(d_A d_0^2 v)\)。由于 \((a_1,b_1P_1)=1\) 且 \((A,b_1P_1)=1\)，令 \(g_a=(a_1,dv)\)，\(g_b=(b_1P_1,dv)=(b_1P_1,d_0)\mid d_0\)。则 \(q'=q_0 a_1 b_1/(g_a g_b)\) 且 \((q',A')\le a_1/g_a\)。[Pascadi 命题 E 与引理 G、H](https://arxiv.org/html/2404.04239#S3.SS4) 的固定指标项有 **\((q',A')^{1/2}\) 因子**。精确有
\[
 \frac{\sqrt{(q',A') A'}}{q'}
 \le \frac{g_b\sqrt A}{q_0 b_1\sqrt{(a_1/g_a)d_Av}}
 \le \frac{g_b\sqrt A}{q_0},\qquad
 \frac{K_1 M_1/(d_A d_0^2 v)}{q'}\le\frac{K_1 M_1}{q_0}.
\]
后一式直接用 \(g_a g_b=(s_*,dv)\le d_A d_0 v\)。由于 \((R,s_*)=1\)，下降层上仍是同一对标准尖点、\(\mu(\mathfrak a)=1/q'\)；固定指标和二范数大筛包括原层及下降层的全纯、Maaß、旧形式与连续谱，不需地方平方自由或新形式假设。系数合并用两列整除的 #487 计数。固定 \(d_A,v,g_b\) 后，对 \(g_b\mid d_0\) 的两列整除范数作 Cauchy；固定 κ 或 n 被数的次数至多除数级，得 \(\sqrt{g_b}\|\alpha_{g_b\bullet}\|_2\|\beta_{g_b\bullet}\|_2\ll_*\sqrt{K_1}\|\beta\|_2/a_1\)。\(d_A,v,g_b\) 分别只有固定整数除数级选择。故原来的归一估计为
\[
 \ll_* (1+Z+Z^{-2\theta})\,\frac{\sqrt{K_1}}{a_1}\|\beta\|_2
       (1+\sqrt A/q_0)^{1/2}(1+K_1M_1/q_0)^{1/2},\quad \theta=7/64.
\tag{4}
\]
\(a_1\) 和 \(b_1\) 再求和仅调和/有限成本。

真实 Bessel 平方尺度 \(Z^2\asymp_{\log}(G/F)(K/(G S^2))(M_1/(H S^2))\)，与 \(B,D_1\) 无关。\(1+Z\) 只小幂；\(\sqrt{K_1}\) 同时吸收小 \(K\) 和小 \(G\) 的损失（\(1/2>\theta\)）。对 (3) 乘 \((H S^2/M_1)^{2\theta}\) 的平方尺度：\(M_1\gtrsim S^2\) 用随 \(M_1\) 的密度；\(H\lesssim M_1\lesssim S^2\) 最坏在 \(M_1\asymp H\)，为 \(H S^{4\theta}\ll H^2\)；\(M_1\lesssim H\) 用 \(M_1\) 且 \(2\theta<1\)。严格 \(h>4\theta\sigma\)。故短 Bessel 子带无新幂成本；尾和统一模式于平方前/后各按上述合法位置处理。

四标签数 \(O(S^4)\)。提出 (2) 前的尺度，除以 \(N^2 S^4\)，由 (4) 得
\[
 \ll_* \frac{H S^2 \sqrt F}{N B D_1}
              (1+\sqrt A D_1/S^4)^{1/2}(1+FH/B)^{1/2}.
\]
若 \(B\asymp S^i, D_1\asymp S^j\)，闭框 \(2\) 倍指数（百万分之一）最大值如下：
\[
\begin{array}{c|rrrrrrrr}
(i,j)&(0,1)&(0,2)&(1,0)&(1,1)&(1,2)&(2,0)&(2,1)&(2,2)\\\hline
10^6(2E)&-27820&-175475&-232510&-470785&-618440&-556543&-794798&-942443 .
\end{array}
\]
零模指数 \(2h-\nu-2\sigma\) 也严格负。按 15 个非空真右素数标记做精确 IE 得整个 \((k,L)>1,\ k\ne0\) 并集的带号和有可用的固定幂节省。这是已合法扩大后的同一 W 的付款，留 **\(k\ne0,\ (k,L)=1\)** 的四异主部；不是原线性和的新逐样本截止，更没有已估的高左低 D 完整修正。书面谱输入，未 Lean 形式化。


[CRT、层公因子与有理指数复验](check_478_retained_r_marked_k.py)。
