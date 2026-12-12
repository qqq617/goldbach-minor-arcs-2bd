# 保留一个内因子的倒数相位和

本篇证明 [003 的移位除数公式](003-shifted-divisors.md) 所需的非零频率估计。目标是对逐个非零平移节省固定幂，允许两条外列带任意联合权。下文只用 [001 式 (1)](001-weighted-fixed-index.md) 的同一尖点版本。

## 1. 参数

固定
\[
 9/16\le\beta<23/40,\qquad
 0<\eta\le (23/40-\beta)/4\le1/320 .
\]
设 \(1\le\delta\le X^\eta,\ 1\le |a|\le 2X/\delta\)。另取任意小的固定 \(0<\xi<\eta/10\)。正整数 \(u,d,w\) 的倍区间尺度为 \(U,D,W\ge1\)，其中的 1 可以单列。规定
\[
 \begin{gathered}
  X^{.075}\ll U\ll X^{1/4},\qquad
  P=\delta UD\ll X^{9/16},\qquad Q=\delta W\ll X^\beta,\\
  1\le R\ll X^{\eta+\xi},\qquad H=R\delta UDW/X\ge1,\qquad
  H/U\ll R X^{-3\eta}.
 \end{gathered}                                                     \tag{1}
\]
设 \(|z_{u,h}|\le1,\ \sum_{d,w}|\lambda_{d,w}|^2\ll DW\)，\(h\) 为有符号整数。则
\[
 \left|\sum_{d,w}\lambda_{d,w}
       \sum_{\substack{u,\ 0<|h|\le H\\ (u,a)=(ud,w)=1}}
        z_{u,h}\,{\rm e}\left(\frac{ah\overline w}{ud}\right)\right|
                 \ll_{\beta,\eta,\xi,\epsilon} UDW \sqrt R\, X^{-\eta+\xi+\epsilon}.                            \tag{2}
\]
所有区间可缩短，零延拓后同样成立。\(R\) 是这一段频率与自然截断 \(\delta UDW/X\) 的比例上界。保留 \(\sqrt R\) 是为了与 [003 第 4 节](003-shifted-divisors.md) 中的 \(R^{-1/2}\) 配对。\(X^{o(1)}\) 表示对任意小的固定正数 \(\epsilon\) 允许 \(O_\epsilon(X^\epsilon)\)，不用于跨越零余量的端点。

## 2. 两个不同的零项

对 \(d,w\) 用 Cauchy 后，将非负平方以两个固定光滑大权 \(g(d/D),f(w/W)\) 扩大，均紧支于正半轴。记平方和为 \(V\)，归一化尺度 \(\mathcal D=DWU^2\)。只需 \(V\ll\mathcal D R X^{-2\eta+2\xi+o(1)}\)。写
\[
       s=u_1u_2,\qquad y=h_1u_2-h_2u_1,\qquad Y=HU.
\]
两个相位相减正好是 \({\rm e}(ay\overline w/(sd))\)，条件是 \((w,sd)=1\)，并有 \((s,a)=1\)。只用 \(u_i d\mid sd\)，不要求两个 \(u_i\) 互素。若 \(y=0\)，两个非零乘积相等，以除数界计至多 \(HU X^{o(1)}\) 组。因此这部分除以 \(\mathcal D\) 至多为 \(X^{o(1)}H/U\)。

对 \(y\ne0\)，按 \(s,y\) 合并内权为 \(b_{s,y}\)。对 \(w\) 作 Poisson 得
\[
 \sum_d g(d/D)\frac{W}{sd}
   \sum_{m\in\mathbb Z}\widehat f(mW/(sd))S(ay,m;sd).                \tag{3}
\]
这里 \(\widehat f(t)=\int f(x){\rm e}(-tx)\,dx\)。\(m=0\) 时用 Ramanujan 和绝对值 \(\le(sd,ay)\)，及
\(\sum_{d\asymp D}(d,ay)/d\ll\tau(|ay|)\)，每一组原标签的费用至多为 \(W X^{o(1)}\)。所以这个零项的相对代价至多为
\[
 X^{o(1)} H^2/D
 =R^2 X^{-2+o(1)}P Q^2 U/\delta
 \ll R^2 X^{-2+9/16+2\beta+1/4+o(1)} .                          \tag{4}
\]
不计 \(o(1)\) 的末指数至多为 \(-3/80\)，故 (4) 为 \(O(R X^{-2\eta})\)。又 \(H/U\ll R X^{-3\eta}\ll 1\)，两种零项均有余量。

## 3. 非零小差的重数

对 \(1/2\le K\ll Y\)，有
\[
        \sum_{s,\ |y|\asymp K}|b_{s,y}|^2
             \ll X^{o(1)}HU K.                                      \tag{5}
\]
这比仅在 \(K\asymp Y\) 用未分段的平方范数更方便。先固定 \(s\) 拆成 \(u_1u_2\)，在这些至多 \(\tau(s)\) 个拆法上用 Cauchy。固定 \(g_0=(u_1,u_2)\)，写 \(u_i=g_0v_i\)。若 \(y=g_0t\ne0\)，方程 \(h_1v_2-h_2v_1=t\) 的解数至多 \(O(1+Hg_0/U)\)，因为 \((v_1,v_2)=1\)。给定 \(g_0,t\)，先选 \(h_1,v_2\) 有 \(O(HU/g_0)\) 种。再分解 \(h_1v_2-t=h_2v_1\ne0\)，至多 \(X^{o(1)}\) 种。非零 \(t\) 至多 \(O(K/g_0)\) 个。将总解数乘上最大重数，再用
\[
       \sum_{g_0\ll U}g_0^{-2}(1+Hg_0/U)\ll\log(2X)
\]
即得 (5)。这一步需要 \(h_2\ne0\)，不把 \(y=0\) 混入估计。

## 4. 同一尖点上的两个指标

置 \(M_0=X^\xi U^2D/W\)。由 \(\widehat f\) 的快速衰减，(3) 中 \(|m|>M_0\) 的尾合计为 \(O_\xi(X^{-10})\)。这包括 \(M_0<1\) 时的所有非零指标。截断后按符号、\(|m|\asymp M\ll M_0,\ |y|\asymp K\ll Y\) 分开。固定 \(s\)，在 [001 式 (1)](001-weighted-fixed-index.md) 中取层 \(q=s\)、固定指标 \(|a|\)、第二列长度 \(K\)，令
\[
 Z=\frac{4\pi\sqrt{|a|KM}}{sD},\qquad
 T=|a|\max(1,Z^{-2}),\qquad l=\frac{M}{M_0},\quad j=\frac{K}{Y}.
\]
负号用 \(S(-x,-z;c)=S(x,z;c)\) 处理。提出 \(W\)，其余权可写成 \(m,y\) 两列及光滑 Bessel 截断的绝对可和组合。具体地，令
\(r_1=|m|/M,\ r_2=|y|/K,\ x=4\pi\sqrt{|aym|}/(sd)\)。
此时 \(d/D=\sqrt{r_1r_2}/(x/Z)\)，且
\(mW/(sd)=\pm (MW/(sD))r_1/(d/D)\)。
前两个坐标乘固定光滑帽再作 Fourier 展开。三个坐标 \(r_1,r_2,x/Z\) 位于固定的正紧区间，所有固定阶导数一致有界，因为
\(v^t\widehat f^{(t)}(v)\) 有界。对前两个坐标分部积分，每个 Fourier 系数连同第三坐标的前两阶导数均绝对可和。前两个指数并入两列，第三坐标提供 001 的 \(\Phi\)。不在 \(s\) 上要求一致的 Fourier 系数。

由定义
\[
 Z^2\asymp X^{\xi} R|a|\delta jl/X,\qquad
 1+Z\ll (X^\xi R)^{1/2},\qquad T\ll X/(jl),\qquad K/s\ll H/U\ll1.           \tag{6}
\]
对 \(O(U^2)\) 个 \(s\) 作 Cauchy，用 (5) 得
\(\sum_s\|b_{s,\cdot}\|_{2,K}\ll X^{o(1)}U HU\sqrt j\)。
记 (3) 中这一非零块乘回权后的和为 \(V_{M,K}\)，则
\[
 \frac{|V_{M,K}|^2}{\mathcal D^2}
 \ll R X^{\xi+o(1)}\frac{H^2M_0}{D^2}jl
   \left(\frac X{jl}\right)^\vartheta
   \left(1+\frac{\sqrt{X/(jl)}}{U^2}\right)^{1/2}
   \left(1+\frac{M_0^2}{U^2}\right)^{1/2}.                           \tag{7}
\]
这里用到的额外小尺度因子至多为常数，因为 \(j,l\ll1\) 且 \(1-\vartheta-1/4>0\)。

## 5. 上端点的余量

把
\[
 \frac{H^2M_0}{D^2}=R^2 X^{-2+\xi}U^3PQ,\qquad
 M_0/U=X^\xi P/Q
\]
代入 (7)。保留 \(P\) 与 \(Q\) 各自的上界，使用
\[
 U^3(1+\sqrt X/U^2)^{1/2}\ll X^{3/4},\qquad
 PQ(1+(P/Q)^2)^{1/2}\le PQ+P^2\ll X^{9/16+\beta}.
\]
于是
\[
\begin{split}
 \frac{|V_{M,K}|^2}{\mathcal D^2}
 &\ll R^3 X^{3\xi-2+\vartheta+3/4+9/16+\beta+o(1)}
  =R^3 X^{3\xi+\beta-37/64+o(1)}\\
 &\ll R^3 X^{3\xi-5\eta+o(1)}
 \ll R^2 X^{-4\eta+4\xi+o(1)}.                                      \tag{8}
\end{split}
\]
因为 \(37/64-23/40=1/320\ge\eta\)，以及 \(23/40-\beta\ge4\eta\)。格数 \(O(\log^2(2X))\)。按 (1)、(4)、(8) 合回，即有 \(V\ll\mathcal D R X^{-2\eta+2\xi+o(1)}\)，再开一次平方得到 (2)。在原 \(9/16\) 处，未扣频率损失的平方指数为 \(-1/64\)。这里的谱条件单独看只需 \(\beta<37/64\)，但兼顾 [003 第 5、6 节](003-shifted-divisors.md) 的两种小因子处理需要 \(\beta<23/40\)。
