# 固定平移的短除数和对双线性权的消去

沿用 [主弧比较](01-major-arcs.md) 的 \(L,U,X,I,\mathcal C_N,\mathcal T_N\)。这里给出不依赖长列为素数的估计。平移 \(N\) 与截断一起变化，以下不取 \(N\) 的均值。

## 1. 结论

对每个固定 \(B\ge1\)，任取依赖于 \(N\) 的复系数
\[
 |\alpha_a|\le L^B\tau(a)^B,\qquad
 \sum_{v\le Y}|\beta_v|^2\le Y L^B\quad(1\le Y\le N),
\]
以及每个 \(a\) 上的整数区间 \(J_a\subset[1,(N-1)/a]\)，允许空区间。存在常数 \(c>0\) 使对每个充分大的 \(N\)
\[
 \boxed{\quad\left|\sum_{U<a\le X}\alpha_a
      \sum_{v\in J_a}\beta_v M_U(N-av)\right|
       \ll_B N\exp(-c\sqrt L).\quad}                                 \tag{5}
\]
\(\beta_v\) 必须是各行共用的一列，区间则无此限制。取 \(\alpha_a=M_U(a),\ \beta_v=\Lambda(v)\)，用 \(\Lambda(v)\le\log v\) 即满足 \(B=2\)。按 \(v>U,\ av\in I\) 选 \(J_a\)，(5) 给 \(|\mathcal C_N|\ll N\exp(-c\sqrt L)\)。因此由上篇式 (4) 及 \(H\ll L^2\)，可能减小 \(c\) 后
\[
 \boxed{\quad\left|\int_{\mathfrak m}S_A S_B e(-N\alpha)\,d\alpha
            -\mathcal T_N\right|\ll N\exp(-c\sqrt L).\quad}            \tag{6}
\]
这给出冻结任务 2bd154 与 a19f 在原量词下的无条件等价。先取实部，再对两个方向分别用三角不等式和 \(\varepsilon/2\) 即可。这里的等价是书面证明。两题的共同剩余估计在文末列出。

## 2. 唯一需要的定量素数定理输入

对固定 \(\eta,K>0\)，一致地有
\[
 \sup_{\substack{N^\eta\le y\le N^K\\1\le D\le N^K}}
 \left|\sum_{\substack{s\le y\\(s,D)=1}}\frac{\mu(s)}s\right|
 \ll_{\eta,K} \exp(-c_{\eta,K}\sqrt L).                               \tag{7}
\]
\(D\) 是整数。经典无条件 Mertens 函数界
\(\sum_{n\le t}\mu(n)\ll t\exp(-c_0\sqrt{\log t})\) 见
[Lee–Leong，arXiv:2208.06141](https://arxiv.org/abs/2208.06141)，对数因子由减小常数吸收。分部求和给 \(\sum_{n>y}\mu(n)/n\ll\exp(-c_1\sqrt{\log y})\)，而 \(\sum_{n\ge1}\mu(n)/n=0\) 由该收敛性与 \(1/\zeta(1+t)\to0\ (t\downarrow0)\) 得到。故 \(D=1\) 成立。

一般情形用 \(\mu(s)\mathbf1_{(s,D)=1}=(\mu*\mathbf1_{\mathcal S_D})(s)\)，其中 \(\mathcal S_D\) 为所有素因子均整除 \(D\) 的正整数集合，含 1。取 \(\delta=1/\log L\)。有
\[
 \sum_{h\in\mathcal S_D}h^{-1+\delta}
 =\prod_{p\mid D}(1-p^{-1+\delta})^{-1}\le L^{O_K(1)} .
\]
事实上对 \(p\le L^2\) 用 \(p^\delta\le e^2\) 并对 \(1/p\) 取整数调和上界即可，\(p>L^2\) 时只剩 \(O_K(L)\) 个因子且每个 \(p^{-1+\delta}\le e^2/L^2\)。在卷积中 \(h\le\sqrt y\) 用 \(D=1\) 的结论，余下 \(h\) 的倒数和至多 \(y^{-\delta/2} L^{O_K(1)}\)，乘 \(O_K(L)\) 仍可忽略。这就证明 (7)。这里没有使用算术级数上的素数定理。

## 3. 逐行相关的有限公式

在 \(A<a\le 2A\) 内取一块，与原 \(a\) 窗相交。可取 \(U\le A\le X\)。置 \(V=N/A,\ Z=N^{1/64}\)。对 \(a_i\) 写 \(J=J_{a_1}\cap J_{a_2}\)，考察
\[
 G(a_1,a_2)=\sum_{v\in J}M_U(N-a_1v)M_U(N-a_2v).
\]
固定 \(e_i\le U,\ \mu(e_i)\ne0\)，写 \(g_i=(a_i,e_i),\ r_i=e_i/g_i\)。要有解必须 \(g_i\mid N\)。当 \(g_i\mid(a_i,N)\) 时，选择 \(r_i\) 须有 \((r_i,a_i)=1\)，因为 \(e_i\) 平方自由。反过来，给定满足这些条件的 \(g_i,r_i\)，且 \(\mu(g_i r_i)\ne0\)，必有 \((a_i,g_i r_i)=g_i\)。余下同余为
\[
 (a_i/g_i)v\equiv N/g_i\pmod{r_i}.
\]
特别允许 \(r_i=1\) 及 \(N/g_i\) 非单位。令 \(d=(r_1,r_2)\)，\(r_1=d s,\ r_2=d t\)。两同余兼容当且仅当
\[
 d\mid \Delta,\qquad
 \Delta=(N/g_1)(a_2/g_2)-(N/g_2)(a_1/g_1).
\]
兼容时 \(v\) 在模 \(d s t\) 的唯一剩余类上。故
\[
 G(a_1,a_2)= |J|\, \mathcal G(a_1,a_2)+O(U^2),                          \tag{8}
\]
其中误差的常数可取 1。有限的密度和为
\[
 \mathcal G=
 \sum_{\substack{g_i\mid(a_i,N)\\g_i\le U}}\mu(g_1)\mu(g_2)
 \sum_{\substack{d\mid\Delta,\ (d,a_1a_2)=1\\d\le U/\max(g_1,g_2)}}
  \frac{\mu(d)^2}d
 \sum_{\substack{t\le U/(g_2d)\\(t,a_2d)=1}}\frac{\mu(t)}t
 \sum_{\substack{s\le U/(g_1d)\\(s,a_1dt)=1}}\frac{\mu(s)}s .             \tag{9}
\]
当 \(\Delta=0\) 时所有正 \(d\) 均整除它。式 (9) 内 \((s,t)=1\) 只施加一次，\(g_i\mid a_i\) 已吸收 \((g_i,d)=1\) 及与己侧余因子的互素。对每一对 \(e_i\) 在区间 \(J\) 直接计数，不要求 \(J\) 含完整周期。

## 4. 逐点估计与合计

先去掉 \((a,N)>Z\) 的行。这个块内这样的 \(a\) 至多
\(\sum_{g\mid N,\,g>Z}2A/g\le 2A\tau(N)/Z\)。由 \(|M_U(N-av)|\le\tau(N-av)\)，\(N-av\ge1\)，以及 \(\sum_{v\le V}|\beta_v|\le V L^{B/2}\)，总费用至多 \(N^{1-1/64+o(1)}\)。下文 \(N^{o(1)}\) 仅用在有固定幂节省的项。

在余下的行中 \(g_i\le Z\)。若 \(a_1\ne a_2\)，则 \(g_1g_2\Delta=N(a_2-a_1)\ne0\)。对 (9) 作如下两段估计。
- \(d\le Z\) 时，\(U/(g_1d)\ge U/Z^2\ge N^{1/40}\) 对充分大的 \(N\) 成立。因 \(a_1 d t\le XU\)，(7) 对最内层一致成立。其余两个倒数和各至多 \(O(L)\)。
- \(d>Z\) 时，\(0<|\Delta|\le N X\)，因而 \(\sum_{d\mid\Delta,\,d>Z}1/d\le \tau(|\Delta|)/Z=N^{-1/64+o(1)}\)。对 \(s,t\) 分别取调和上界。

因此对所有剩余的不同 \(a_i\)，
\[
 |G(a_1,a_2)|\ll V\,\tau(a_1)\tau(a_2)\exp(-c_2\sqrt L)+U^2 .             \tag{10}
\]
\(g_i\) 的个数用 \(\tau(a_i)\) 控制，不能直接用 \(N^{o(1)}\) 吸收指数型小量。同一 \(a\) 的对角由 (9) 直接得
\[
 |G(a,a)|\ll V \tau(a)^2 L^3 +U^2 .
\]

现在对 \(v\) 用 Cauchy。所需的是
\[
 \sum_{1\le v\le V}\left|\sum_a \alpha_a\mathbf1_{v\in J_a} M_U(N-av)\right|^2
 =\sum_{a_1,a_2}\alpha_{a_1}\overline{\alpha_{a_2}}G(a_1,a_2).
\]
左侧按 \(v\in J_a\) 求和，因而区间外不需定义负数上的除数和。由固定阶除数矩
\(\sum_{a\le 2A}\tau(a)^k\ll_k A L^{O_k(1)}\)，总量至多
\[
 \ll_B VA^2 L^{O_B(1)}
       \left(\exp(-c_2\sqrt L)+\frac1A+\frac{U^2}{V}\right).
\]
这里固定整数 \(k\) 的矩界可由 \(\tau(a)^k\le d_{2^k}(a)\) 与调和求和推出，实数次幂取整到上方即可。\(A\ge U,\ V\ge N^{3/4}\) 给两个固定幂节省。再乘上 \(\beta\) 的平方和开方，合计 \(O(L)\) 个块，得 (5)。

## 5. 尚待证明的部分

(6) 没有控制长素数还留在真同余中的贡献。具体缺口为
\[
 \forall\varepsilon>0\ \exists N_0\ \forall N\ge N_0,\quad
 2\mid N\Longrightarrow
 \left|\sum_{\substack{av+bc=N,\ av\in I\\U<a\le X,\ v>U,\ b\in\mathcal B,\ c\ge1}}
 M_U(a)\Lambda(v)(\log b)M_U(c)\right|\le\varepsilon N .
\]
若将 (8) 的 \(e_i\) 直接改为 \(b_i e_i\)，每对同余的 \(O(1)\) 误差就可能累积到 \((CU)^2\)，而 \(V\) 最小仅约 \(N^{3/4}\)。因此这里没有把对短除数的论证外推到完整 a19f。
