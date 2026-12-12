# 把 Möbius 除数移到第二次平方的内列

## 1. 两个整段和一般判据

沿用 [007 式 (1)](007-odd-numbers-of-prime-factors-over-the-full-window.md) 的集合、\(I_A,L,U,X,\mathcal B,W\)。可用 [008](008-a-longer-short-prime-range.md) 的 \(R_1\) 代替 \(R\)。记 \(x_0=\log_A a,\ x_i=\log_A p_i\)，并置
\[
 \begin{split}
 \mathcal D_3&=\{.248\le x_i\le .252\quad(0\le i\le3)\},\\
 \mathcal D_5&=\{.1635\le x_i\le .170\quad(0\le i\le5)\}.
 \end{split}
\]
本篇证明，对于每个充分大的偶数 \(A\)，
\[
 \boxed{\left|\sum_{\mathscr A_3\cap\mathcal D_3}(\log v) W(av)\right|
 +\left|\sum_{\mathscr A_5\cap\mathcal D_5}(l(v)-3)(\log v) W(av)\right|
 \ll A L^{-1/2}.}                                                     \tag{1}
\]
此处 \(a\le X\)，两段均取原窗 \(\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\ e\le U\)。在第二段 \(l(v)=0\)。这两项的估计本身只用 [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱四阶矩。由原 a19f 规约到 007 的其他步骤仍各有其依赖。

一般地，取独立素数区间的有限个有序槽，每枚素数均 \(>A^{.126}\)，不整除 \(A\)。设若干槽组成 \(u=ds\)，其中 \(s\) 为单枚，\(d\) 至少有一枚。其余槽之积为 \(m\)。准许相同的素数出现在不同槽。写 \(\alpha_u\) 为这样的 \(u\) 的标签计数，必要时对各槽先作分部求和。设
\[
 s\asymp S,\quad d\asymp D,\quad N=DS,\quad m\asymp M,\quad
 NM\asymp_{\log} A,\quad b\asymp P,\quad e\asymp E,\quad 1\le E\le U .
\]
约定 \(\asymp_{\log}\) 容许固定对数幂。取 \(\iota=0\) 或 \(1\)，置
\[
 \begin{gathered}
 T=SE^\iota,\quad D_0=DE^{1-\iota},\quad C=NE=D_0T,\quad
 F=N/P,\quad H=L^4 PE^2/M,\quad \vartheta=7/64,\\
 \mathfrak L(T)= A^{\vartheta/2}(1+\sqrt A/T^2)^{1/4}.
 \end{gathered}
\]
对任意固定 \(J>0\)，可取足够大的固定 \(B\)，使以下条件足以应用单位类中心。对某个固定 \(\epsilon_0>0\) 要求
\[
 \begin{gathered}
 P\gg A^{111/256},\quad P\ll\sqrt A,\quad F\ge L^B,\qquad
 E\sqrt{NE}/M\le A^{-\epsilon_0},\\
          F^2 H/T\le A^{-\epsilon_0},\qquad
    \mathfrak L(T)\, F H\sqrt T/D_0\le A^{-\epsilon_0}.                \tag{2}
 \end{gathered}
\]
若 \(H<1\)，后两项无须检验。允许固定对数幂的扰动。这里并未要求 \(F\) 大于 \(A\) 的某个固定正幂。

确切地，取 \(w,\psi\) 为固定非负光滑紧支大权，支于正轴上，\(\psi\) 可取二阶 Gevrey 帽。置
\[
 D_j(y)=\mathbf1_{y\equiv A\bmod j}
       -\mathbf1_{(y,j)=1}/\varphi(j).
\]
对任意 \(|\lambda_e|\le1\) 支于 \((e,A)=1\) 的一个区间 \(e\asymp E\)，有
\[
 \mathcal V=\sum_{(l,A)=1} w(l/P)\sum_m\psi(m/M)
       \left|\sum_{u,e}\alpha_u\lambda_e D_{le}(mu)\right|^2
                  \ll_{J,\epsilon_0}\frac{MN^2}P L^{-J}.              \tag{3}
\]
\(\iota=0\) 是 [281 式 (7)](../281-a-left-prime-in-a-single-residue-class.md) 配合 001 的版本，\(\iota=1\) 则将一份右除数与左素数一起留到第二次平方。后者的对角项节省一整个 \(E\)，代价是加长了谱短列。两种分配可按每个 \(E\) 块分别选择。

## 2. 第一次平方和余类

写 \(\delta=(e_1,e_2)\)。每枚左素数都大于 \(e_i\)，故 \((u_i,e_j)=1\)。沿 281 式 (3)–(6) 作第一次平方。下面说明全部尺度的改动，特别是 (2) 首行只给对数比分离这一点。

* 完整周期是模 \(j=l\delta\) 的单位类方差乘 \(M\int\psi/[le_1,le_2]\)。对 \(\delta\le\Delta=L^{B_1}\) 用 \(\sum_{(e_1,e_2)=\delta}1/[le_1,le_2]\ll1/(l\delta)\)。把模数放宽到 \(Q\ll P\Delta\)。用 [277 第 2 节](../277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的本原导子分拆，诱导中的非平凡除数 \(t\mid u\) 至少是 \(A^{.126}\)，故其费用 \(\ll N^2 A^{-.252+o(1)}\)。主分量中导子不超过 \(L^{B_2}\) 的非主本原特征在 \(s\) 上用 Siegel–Walfisz，删去整除 \(A\) 的素数至多动 \(O(L)\) 项。其余由乘性大筛为 \(L^{O(1)}(N^2/L^{B_2}+NQ)\)。先取 \(B_1,B_2\) 足够大，再取 \(B\) 远大于它们。这里 \(NQ\) 前只有固定对数幂。
* \(\delta>\Delta\) 的真乘积及其周期均值、\(u_1=u_2\) 或 \((u_1,u_2)>1\) 的真乘积及其均值，相对 (3) 右端无节省的尺度合计 \(\ll L^{O(1)}(1/F+1/\Delta+A^{-.126})\)。详言之，固定 \(m,u_1\)，有 \(x_i=|A-mu_i|\ne0\)，因 \((u_i,A)=1,\ u_i>1\)。由 \(le_i\mid x_i\) 先按 \(x_1\) 的除数取 \(l,\delta\)，再数 \(u_2\equiv u_1\bmod l\delta\)。大 \(\delta\) 时只有 \(O(1+N/(P\Delta))\) 种。共素因子 \(p\) 时 \(p\mid u_1,\ p\nmid l\delta\)，有 \(O(1+N/(Pp))\) 种。每个 \(u_i\) 的标签数有常数界。余下 \(e_i\) 的选择用 \(\tau(x_1)\tau(x_2)\le\tau(x_1)^2+\tau(x_2)^2\) 后作对称计算。移位除数矩只损对数幂。周期均值先按 \(l,e_i,u_1\) 求和再用同一同余计数。删除共素因子的操作仅在真乘积减真周期中做。
* 双中心的取均值误差为 \(O(A^{o(1)}N^2/P)\)。混合项照 281 式 (4) 在 \(l\) 上补全。第二份的单位条件引入 \(t\mid e_2,\ (t,le_1)=1\)，有 \(0<|h|\le L^4 t P E/M\)，模 \(u_1t\) 的 Weil 界连同 \((h,u_1t)^{1/2}\) 在频率内合计。实相位的变差是固定对数幂，因 \(NM\asymp_{\log} A\)。补全的长度 \(O(P)<u_1t\)，相对费用 \(\ll A^{o(1)}E\sqrt{NE}/M\)。故第一行 (2) 足够。

对余下的真乘积减真周期，写
\[
 u_1=c_0,\quad u_2=ds,\quad e_i=\delta r_i,\quad
 c_0-ds=l\delta f\ne0,\quad \mathcal L=l\delta r_1r_2 .
\]
因 \((c_0,ds)=1\)，单位条件恰为 \((c_0 r_2,ds r_1)=1\)，另保留不整除 \(A\) 的条件。按 281 第 3 节用 \(\sum_{t\mid(l,A)}\mu(t)\) 展开 \((l,A)=1\)，弃 \(t>A^\xi\)，其中 \(\xi>0\) 是任意足够小的定常数。真计数内 \(t\mid m\)，固定 \(m,c_0\) 按除数取 \(l,e_1,\delta\)，再数 \(u_2\) 的 \(O(F)\) 个选择及 \(e_2\) 的除数选择。周期项内有 \(O(P/t)\) 个 \(l\)。相对费用 \(\ll A^{-\xi+o(1)}\)。此时仍是相容的两个格点条件，不再要求 \((l,A)=1\)。

格点 Poisson 提出 \(M/(PE^2)\)。非零频 \(0<|h|\le H\) 的相位由 281 的 CRT 等式为
\[
        {\rm e}(Ah/(c_0\mathcal L))
                  {\rm e}_{c_0r_2}(A f h\,\overline{ds r_1}).
\]
若 \(H<1\) 只有迅速衰减的尾项。以下按 \(1\le |f|\asymp G\ll F/\delta\) 和符号分段。固定 \(c_0,d,r_2,f,t,\delta\) 后，
\(l=(c_0-ds)/(\delta f)\) 为 \(t\) 的整数倍等价于
\[
                  s\equiv c_0\bar d\bmod \delta |f|t.                \tag{4}
\]
若 \(d\) 不可逆，因 \((c_0,d)=1\) 根本没有原项。注意 (4) 限制的是 \(s\)，也在 \(\iota=1\) 时保持原样。

## 3. 同时处理 \(s,r_1,h\)

记
\[
 c=c_0r_2,\quad d'=d r_1^{1-\iota},\quad y=s r_1^\iota,\qquad
 C'=C/\delta,\quad D'=D_0/\delta^{1-\iota},\quad T'=T/\delta^\iota .
\]
有 \(C'=D'T'\)。下文仅在幂节省估计中省略 \(\delta\) 的固定次幂。设 \(\iota=1\) 时内标签为 \((s,r_1)\)，\(\iota=0\) 时为 \(s\)。用 \(\gamma\) 表示内标签，\(y=y(\gamma)\)，\(\sigma(\gamma)=s\)。每个 \(y\) 有 \(A^{o(1)}\) 种标签，均满足 \((y,A)=1\)。

在固定外列上，实相位及 Poisson 权除光滑帽外只含
\(l/P,h/H,\delta r_1/E\) 的归一化光滑函数，导数至所需阶数皆为固定对数幂。\(l/P\) 关于 \(s\) 单调仿射，仅在固定紧区间上非零。故同 277 第 3 节对 \(s,h\) 以及内列中的 \(r_1\) 作混合分部求和与子矩形的有限 Fourier 分离。即使 \(G\ll F\)，总变差也无 \(F/G\) 损失。所有模式只须处理同一组与外列无关、模至多 1 的内权 \(\lambda_{\gamma,h}\)，以及 (4) 的一个指定余类。条件 \((r_1,r_2)=1\) 已计入 \((c,d'y)=1\)。对 \(\iota=1\) 此条件保持在内列。

提出 \(M/(PE^2)\) 后目标是 \(N^2 E^2=C^2\) 乘一个节省因子。对 \(f,c_0,d,r_2\) 以及在外列时的 \(r_1\) 作 Cauchy，外位置至多 \(O(G C'D')\)。把 (4) 指定类的平方换成全部类的平方和，然后按 \(c,d'\) 合并并放宽至非负光滑大权，每项重数 \(\ll A^{o(1)}\)。与 281 相同，负号可取共轭。现在只须对于二进 \(G\) 控制
\[
 \begin{split}
 \mathcal W={}&\sum_{f\asymp G}\sum_{(c,d')=1}
          w_1(c/C')w_2(d'/D')\sum_{j\bmod \delta f t}
     \left|\sum_{\substack{\gamma,\ (y,c)=1\\\sigma(\gamma)\equiv j\bmod\delta f t}}
       \sum_{0<|h|\le H}\lambda_{\gamma,h}
                     {\rm e}_c(A f h\,\overline{d'y})\right|^2,\\
 \mathcal D={}&(D')^2(T')^3/G,\qquad
                       \mathcal W/\mathcal D\ll A^{-\epsilon_1}.       \tag{5}
 \end{split}
\]
取 \(\epsilon_1>0\) 稍小于 \(\epsilon_0\)。必要时再减小 \(\xi\) 以支付 \(t\) 的求和。

展开两份内列，记 \(z=y_1y_2,\ k=h_1 y_2-h_2 y_1\)。合并相位为
\({\rm e}_c(Afk\overline{d'z})\)，附加 \(f\mid s_1-s_2\)，可以在按位置取绝对值后略去其余同余限制。即使 \(k=0\) 不仅来自相同标签，频率对数也至多 \(2H(y_1,y_2)/\max(y_1,y_2)\)。由 \(\sum_{y_1,y_2\ll T}(y_1,y_2)\ll T^2\log(2T)\)，对角的相对费用至多
\[
          A^{o(1)}\,\frac{G C'D'T'H}{\mathcal D}
             \ll A^{o(1)} F^2 H/T.                                  \tag{6}
\]
其中允许全部 \(f\)。这解释了为何把 \(r_1\) 移到内列能改变可处理的范围。

## 4. 差值频率与谱界

取 \(K_0=8TH,\ 0<|k|\asymp K\ll K_0\)，按 \(f,\gamma_1,\gamma_2\) 分别合并成频率 \(f|k|\) 的列 \(b\)，两个符号分开。下面使用的界为
\[
 \sum_{\substack{f,\gamma_1,\gamma_2\\\delta f t\mid s_1-s_2}}
                \|b\|_2\, (K_0/K)^\vartheta
                       \ll A^{o(1)} T^2 H.                            \tag{7}
\]
若 \(s_1\ne s_2\)，则每对内标签的 \(f\) 数至多 \(A^{o(1)}\)。由 [004 式 (8)](004-the-long-integer-factor.md) 的格点计数，平方范数之和至多
\(A^{o(1)}T^2H^2(1/T+K/K_0)\)。该计数对每对 \(y_1,y_2\) 分别合并频率，故准许内权依赖所取模式。由 Cauchy、\(H\ll T,\ 2\vartheta<1/2\) 得所需界。

若 \(s_1=s_2\)，则有 \(\ll A^{o(1)} G T^2/S\) 个位置。每个位置按 \(h_1\) 计 \(h_2\)，可能的频率对至多 \(O(H(1+K/T'))\)，每个差值的重数至多 \(2H\)。故
\[
 \|b\|_2\ll A^{o(1)}H^{3/2}(1/H+K/K_0)^{1/2}.
\]
乘以 \((K_0/K)^\vartheta\) 后，合计在 (7) 的右端之外多出的因子至多
\[
            A^{o(1)}\frac G S\big(\sqrt H+(TH)^\vartheta\big)\ll1.
\]
确实 \(F\sqrt H\ll\sqrt T\)，而 \(F(TH)^\vartheta\ll\sqrt T\,T^\vartheta\) 由 \(H\ge1\) 与 \(\vartheta<1/2\) 得出。因 \(S>A^{.126}/O(1),\ E\le A^{1/16}\)，有 \(T^{1/2+\vartheta}\ll S A^{-.01}\)。这证明了 (7)，不需假设 \(H<S\) 或 \(h_i\) 与层互素。

在 \(d'\) 上补全得到
\[
       \frac{D'}c\sum_{j\in\mathbb Z}
        \widehat w_2(jD'/c)\,S(A f k\,\bar z,j;c),\qquad (c,z)=1 .
\]
非零差值下 \(j=0\) 的费用逐位置 \(\ll D' A^{o(1)}H^2\)，用 Ramanujan 和与 \(\sum_{c\asymp C'}(Afk,c)/c\ll A^{o(1)}\)。位置总数为 \(O(A^{o(1)}T^2)\)，故相对费用 \(\ll A^{o(1)}G H^2/(D_0T)\)，由 (2) 有幂节省。

对 \(0<|j|\asymp J_0\ll_{\log}T\)，在 001 式 (1) 取 \(r=z,\ s_*=1,\ q_*=z\asymp_{\log}T^2\)，第二指标列的长度 \(K'\asymp G K\)。由 (2)，\(K'\ll T^2,\ J_0^2\ll_{\log}T^2\)。层 \(z\) 与 \(A\) 互素，可有平方因子。平移只取 \(A\)，\(f\) 落在频率上。变换的尺度为
\[
 Z=\frac{4\pi\sqrt{A f K J_0}}{\sqrt z C'}
    \asymp_{\log}\left(\frac G F\,\frac K{K_0}\,\frac{J_0}T\right)^{1/2}.
\]
在 \(|j|/J_0,|k|/K\) 上的光滑分离按 277 第 6 节。乘回 \(D'\sqrt z\)，并用 (7) 后合计 \(K,J_0\)。非零谱项相对费用
\[
 \begin{split}
 \frac{|\mathcal W_*|}{\mathcal D}
  &\ll A^{o(1)}\,\mathfrak L(T)\,
       \frac{D_0 T\sqrt T\, T^2 H}{D_0^2 T^3/G}(F/G)^\vartheta\\
  &\ll A^{o(1)}\,\mathfrak L(T) F H\sqrt T/D_0 .                       \tag{8}
 \end{split}
\]
合并 (6)–(8)，得到 (5)，继而得到 (3)。

## 5. 应用于两个整窗

去除 \(av<A/L^{B_0}\)，用 [002 第 2 节](002-reducing-the-left-cofactor-to-one-prime.md) 的移位除数矩支付。重复素数包括 \(a=p_i\) 同样按平方因子删除。在四槽或六槽中取最大的半数为 \(u\)，其中任意一枚为 \(s\)，余下的为 \(m\)。有 \(u\ge\sqrt{av}\)。对四槽取 \(\iota=0\)，六槽取 \(\iota=1\)。

令 \(\nu=\log_A N,\ \sigma=\log_A S,\ \pi=\log_A P,\ \rho=\log_A E,\ \tau=\sigma+\iota\rho\)。忽略一致 \(o(1)\) 后，(2) 中三个需要固定幂节省的指数依次为
\[
 \frac32(\nu+\rho)-1,\quad
 3\nu-1-\pi+2\rho-\tau,\quad
 \frac7{128}+\frac12(1/4-\tau)_+ +\nu+\rho+\frac32\tau-1.            \tag{9}
\]
用 \(111/256\le\pi\le1/2,\ 0\le\rho\le1/16\) 得下表。每行的上界分别计算，不要求同时达到。

|槽数| \(\nu\) 上界 | \(\sigma\) | 混合项 | 对角项 | 非零谱项 |
|---:|---:|---:|---:|---:|---:|
|4| .504 | [.248,.252] | \(-.15025\) | \(-.04459375\) | \(-.0008125\) |
|6| .510 | [.1635,.170] | \(-.14125\) | \(-.00459375\) | \(-.0153125\) |

将素数次序、原端点和 \(\mathcal D_i\) 限制用相对宽 \(L^{-B_3}\) 的物理格分离。相邻素数穿格的费用由 [007 第 2 节](007-odd-numbers-of-prime-factors-over-the-full-window.md) 的相近因子计数或直接按两除数计算。这里 \(p_k^2<v\) 在中央带自动成立，六槽时 \((p_4p_5)^2<v\) 也自动成立。拆开 \(\log v\) 并在短列素数上分部求和。格数为固定对数幂。先定 \(B_0,B_3\) 和所需的 \(J\)，再按 (3) 选 \(B\)。

### \(F\) 小的边界

凡 \(N\le\sqrt A L^{B+2}\) 的格整体另计，和 \(b,e\) 的选择无关。设共有 \(2h\) 个槽。最大的 \(h\) 枚之积和最小的 \(h\) 枚之积的比至多 \(L^{O(1)}\)，而该比不小于最大和最小素数之比。因此所有槽都在
\[
                 [A^{1/(2h)}L^{-C_1},A^{1/(2h)}L^{C_1}]
\]
内，其中 \(C_1\) 是固定常数。每枚素数在这一区间上的倒数和是 \(O_{C_1}(\log L/L)\)，用素数计数的 Chebyshev 上界分二进即可。

固定前 \(2h-1\) 枚，积为 \(w_0\)。最后一枚 \(p\le A/w_0\)，满足 \(p\equiv A\bar w_0\bmod e\)。这里 \((e,Aw_0)=1\) 来自真行和槽长。给定 \(p\)，整除 \(A-w_0p\) 的原窗大素数 \(b\) 至多两枚。因此先去掉 \(b\) 的整除要求并计至多 \(2L^2\) 的权，再对 \(e\le U\) 用 [Brun–Titchmarsh 不等式，Xi–Zheng 式 (1.2)](https://arxiv.org/html/2404.01003#S1.E2) 在最后一枚素数上计数。因 \(\log(A/(w_0 e))\gg L\)，该计数至多 \(O(A/(w_0\varphi(e)L))\)。用 \(\sum_{e\le U}1/\varphi(e)\ll L\)，得薄区真行的总绝对质量
\[
        \ll A L^2\left(\frac{\log L}{L}\right)^{2h-1}
        \ll A L^{-1/2}.                                              \tag{10}
\]
这一步允许任意固定的对数比分离，未扔掉一个固定宽度的指数区间。

余下格中 \(F\ge L^B\) 对所有 \(P\) 成立。按 \(m,b\) 用 Cauchy 和 (3) 换成单位中心，外权二矩 \(\ll MP L^{O(1)}\)。在每格内合回全部 \(e\le U\) 后，用 002 第 2 节的 \(\sum_{e\le U,(e,Aav)=1}\mu(e)/\varphi(e)\ll_J L^{-J}\)，故单位中心可忽略。这里合回的是自 \(1\) 至 \(U\) 的全段。最后加回穿格费用与 (10) 即得 (1)。

(2) 也可用于筛选其他有固定余量的盒。它本身不包含所有三、五素因子项。
