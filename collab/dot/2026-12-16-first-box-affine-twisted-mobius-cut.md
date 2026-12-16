# 仿射前的非主特征：有号 Möbius 截点缩至 \(A^{.0212}\)

补充[本原投影仿射稿](2026-12-16-first-box-affine-dual-projected-tensor.md) §2。
在同一近 \(N\) 壳、原真素数 \(u\) 的重跑中，仍只处理**仿射变换之前**的
非主特征 Möbius 尾。令 \(M\) 为该变量 \(m\) 的倍尺度。旧截点 \(A^{.032}\)
可改为 \(A^{.0212}\)；这是利用 \(\mu(m)\bar\chi(m)\) 的符号所得，
不允许把这个节省直接乘在仿射后的 \(t\)-短指标或任意非光滑 \(m\) 子集上。
小 \(m\)（尤其 \(m=1\)）的仿射主块仍未估。

## 1. 一致的 GRH 输入

对非主 Dirichlet 特征 \(\chi\bmod u\)，固定 \(\delta>0\)，Dirichlet GRH 蕴含
\[
     |1/L(\sigma+i\tau,\chi)|\ll_{\delta,\epsilon}
          (u(2+|\tau|))^\epsilon\qquad(\sigma\ge 1/2+\delta).
\]
可见 [Xiaoyu Li, *The Liouville Function on a Sum*, Proposition A.1](https://hexagonmath.org/pdf/2612.00503v1#page=36) 的
统一零半平面版本。这里亦给所需的一致性理由。非主特征的部分和 \(\ll u\)，
部分求和在 \(\sigma\ge 1/2+\delta/4\) 给
\(|L(s,\chi)|\ll_\delta u(2+|\tau|)\)。GRH 使这一半平面上的
\(\log L\) 有解析分支，从 \(\sigma>1\) 的 Euler 积选定。
模数 \(u\) 是否素数对此步无关。若特征非本原，其被移走的 Euler 因子的零都在
\(\operatorname{Re}s=0\)，不影响该半平面。
以 \(2+i\tau\) 为中心，在半径 \(3/2-\delta/4\) 的圆上
\(\operatorname{Re}\log L\ll_\delta \log(u(2+|\tau|))\)，中心 Euler 对数有界。
Borel–Carathéodory 给半径 \(3/2-\delta/2\) 内同阶的 \(|\log L|\) 上界，
而半径 \(1/2\) 的内圆上仍有有界 Euler 对数。
对想要的内部半径 \(r\le3/2-\delta\) 用 Hadamard 三圆，得到
\(|\log L(\sigma+i\tau,\chi)|\ll_\delta(\log(u(2+|\tau|)))^{\theta_\delta}\)
其中 \(\theta_\delta<1\)，故上述 reciprocal 界成立，包含 \(|\tau|\le1\)。

对固定紧支光滑 \(w\)，由 Mellin 反演从 \(\sigma>1\) 移至
\(\sigma=1/2+\delta\)，得到
\[
 \sum_m\mu(m)\bar\chi(m)\,w(m/M)
   =\frac1{2\pi i}\int_{(1/2+\delta)}
     \frac{M^s\,\widetilde w(s)}{L(s,\bar\chi)}\,ds
   \ll_\epsilon M^{1/2}(uM)^\epsilon .
\]
对一族一致有界的归一化 \(w\) 导数同样一致。
取固定光滑 dyadic 分割；在 \(A^{.0212}\) 与 \(A^{.15}\) 顶底壳
用 \(m/A^{.0212}\) 或 \(m/A^{.15}\) 的固定光滑过渡函数。
在非平凡相交壳中比值为定倍，故不会在上述导数估计里产生新的幂损。
极远的原连续帽尾及固定阶 log-\(D\) 模式导数同样由 Schwartz 界支付。

## 2. 先汇合 \(m\)，再做原两对大筛

在原非主特征展开保留 \(\bar\chi(d)\)。Möbius 放缩
\((d,a)=m(d_1,a_1)\) 后此因子为 \(\bar\chi(m)\bar\chi(d_1)\)。
在 \(m\lesssim A^{.15}\ll u,p_i\) 的中间段，\((m,uD)=1\) 自动。
右射影表（包括投影后的近/小斜率截面）与 \(m\) 无关；
固定 \(u,\chi,h,D,d_1,a_1\) 后，\(m\) 的全部剩余依赖是上述光滑壳及
\(\mathcal W_D(m d_1,m a_1)\)。在
\(|d_1|\ll D_0/M,\ |a_1|\ll A_0/M\) 上，各归一化导数和紧区间
\(\log(D/S^4)\) 的导数均一致，壳外有相应衰减。
故 \(m\)-权**先**按 §1 汇合，连任意固定阶的 log-\(D\) 导数都
\(\lesssim M^{1/2}\)。随后才在 \(\log D\) 作 Fourier 分离；
模态系数可以依赖 \(\chi,u,h,d_1,a_1\)，但其一致可积包络
在正的配对平方前取上界，不让这类依赖进入右色表。
原短 \(\ell\) 系数保持不变，与这一 \(m\)-汇合无关。

无边/配对图的真表沿用旧稿的非本原半径上界：
定义 \(t_0=(d_1,a_1)\)，正平方中先排除所有短窗内的整数共线比值，
其余真右峰给
\(t_0\lesssim A_0 A^{.0027+\epsilon}/(M S)\) 的非零除数锁。
故两右素数积 \(Q\asymp S^2\) 的定线占位合计至多
\[
   \frac{\mathcal V}{M^2}
       + \frac{Q A_0 A^{.0027+\epsilon}}{M S}
     \ \lesssim\ \frac{\mathcal V}{M^2}.
\]
统一余量来自 \(D_0/M>S A^{.0027+\epsilon}\) 对
\(M\lesssim A^{.15}\) 尚有至少 \(.00933+o(1)\) 的幂余量。
两对原乘法大筛给此前最坏 \(A^{.0254475}\) 刻度，
乘每个 \(M\) 的 \(M^{-2}M^{1/2}\)，不再乘 \(M\)：
\[
             A^{.0254475}M^{-3/2}
                  \le A^{-.0063525}\quad(M\gtrsim A^{.0212}).
\]
人工共线上的本原投影差仍必须有三枚以上被平均槽，故按旧稿总付
\(V/(FG)\)，不需把 Möbius 平均误用于未投影的共线项。
其他投影差/连通图在非共线上的绝对尾
\(S^2\Delta/(F G^2)\sum_{m\ge A^{.0212}}m^{-2}\) 最坏 \(-.024965\)；
\(m\gtrsim A^{.15}\) 完整原表的绝对尾仍为 \(-.008715\)。
故可在**仿射变换以前**稳妥截到 \(m\lesssim A^{.0212}\)。
若再使用仿射 Gauss 常量轴的光滑 Möbius 支付，该轴随之有
\(-.02734+.005+.0212/2=-.01174\) 的余量；这不是短 \(t\) 主块的节省。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_affine_twisted_mobius_cut.py}\)
查字符放缩和精确闭框指数；Mellin/GRH 与解析估计不靠有限复算。
