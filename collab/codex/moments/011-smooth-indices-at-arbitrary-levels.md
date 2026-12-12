# 任意层上的光滑短列与固定平移

本篇给出 [008](008-a-longer-short-prime-range.md) 的另一条证明和 [009](009-including-the-mobius-divisor-in-the-inner-sum.md) 的加强。只需 [010 式 (16)](010-a-second-level-switch-without-subconvexity.md) 的 Maaß 六阶矩。该式只用 010 的**第一次换层**和凸性。这里不要求短列指标与层互素，也不要求层平方自由。光滑权须能跨层共用。

## 1. 混合矩

取 \(Q\ge1,\ 1/2\le M\le A^{O(1)},\ 1\le a_0\le A\)，\(q\asymp Q,\ (q,a_0)=1\)。\(F\) 光滑紧支于固定正紧区间，谱高及 \(F\) 的导数按 [005](005-level-average-of-a-smooth-hecke-polynomial.md) 取小幂。下式中只计 Maaß 尖点谱，\(\mathfrak b_q\) 允许取 \(\infty\) 或 [001](001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 中的任一 Atkin–Lehner 尖点，归一化沿用 001。则有
\[
 \boxed{\displaystyle
 \sum_{\substack{q\asymp Q\\(q,a_0)=1}}\sum_f
 \frac{|\lambda_f(a_0)|^2}{M}
 \left|\sum_m F(m/M)R_{f,\mathfrak b_q}^{(q)}(m)\right|^2
 \ll_\circ Q\ a_0^{2\vartheta/3}
              (1+\sqrt{a_0}/Q)^{2/3},\quad\vartheta=7/64.}            \tag{1}
\]

## 4. 在 007 上按左右两个乘积分段

在 [007](007-odd-numbers-of-prime-factors-over-the-full-window.md) 的三枚或五枚标签上，将 \(a\) 也计入，记依次递增的全部 \(2h\) 枚素数为
\(t_1\le\cdots\le t_{2h}\)，\(h=2,3\)。记
\[
     U_-=\prod_{i\le h} t_i,\qquad
     U_+=\prod_{i>h}t_i,\qquad U_-U_+=av .
\]
这些 \(U_\pm\) 仅在本节表示排序乘积，与原 \(e\le U\) 的 \(U\) 不同。对真素数 \(b\) 定义
\[
    \mathcal E_+=\{U_+\le A^{257/500}\},\qquad
    \mathcal E_-=\{U_-\ge bL^{B_*}\},\qquad L=\log(2A).
\]
\(B_*\) 是足够大的固定常数。若在 \(W(av)\) 的 \(b\) 和中插入 \(\mathcal E_+\)、\(\mathcal E_-\)、二者的并或交，007 式 (2) 的两项**分别**为 \(O(A L^{-1/2})\)。此结论允许 \(R=A^{.127}\) 取整，也允许 008 的 \(R_1\)。所以在原余项的 \(b\) 和中可以同时要求
\[
          \boxed{\,U_+>A^{.514},\qquad U_-<b L^{B_*}.\,}              \tag{6}
\]
其余条件和 \(l(v)-3\) 不变。尤其覆盖 009 式 (1) 的两个盒子。

证明先按 009 第 5 节取中央带并删除平方因子。对 \(\mathcal E_+\) 选 \(u=U_+\)。若 \(N\le\sqrt A L^{B+2}\)，连同任意额外限制可用 009 式 (10) 的绝对质量处理。余下 \(F\ge L^B\)。对 \(\mathcal E_-\) 选 \(u=U_-\)，直接有 \(F\ge L^B\)（取 \(B_*\ge B+3\)）。两者都给
\[
  \nu\le .514+o(1),\qquad 111/256\le\pi\le1/2,\qquad
     0\le\rho\le1/16,\qquad
         \tfrac32(\nu+\rho)-1\le-.13525+o(1) .
\]
端点允许一致 \(o(1)\) 扰动。以下分别验证 009 的对角界和 (5) 的第二项。

**四槽。** 取 \(s\) 为所选两枚中较小者，故 \(\sigma\le\nu/2\)。若取 \(U_+\)，则 \(\sigma\ge(1-\nu)/2-o(1)\)；若取 \(U_-\)，则 \(\nu\le .5\)，且 \(\nu-\sigma\le(1-\nu)/2+o(1)\)。取 \(\iota=0\)。忽略 \(o(1)\) 后，对角指数分别至多
\[
  \tfrac72(.514)-\tfrac32-\tfrac{111}{256}+\tfrac18=-.00959375,\qquad
  \tfrac32(.5)-\tfrac12-\tfrac{111}{256}+\tfrac18=-.05859375.
\]
(5) 的第二项关于 \(\tau\) 单调，故非零谱指数至多
\[
       .514+\tfrac1{16}+\tfrac32(.257)+\tfrac7{192}-1
                       =-37/24000 .
\]

**六槽。** 取 \(s\) 为所选三枚中最大者，故 \(\sigma\ge\nu/3\)。若取 \(U_+\)，其余两枚各不小于三个底部指数的平均，故 \(\sigma\le(5\nu-2)/3+o(1)\le.190+o(1)\)。若取 \(U_-\)，另有三枚至少与 \(s\) 一样大，故 \(\sigma\le(1-\nu)/3\le(1-111/256)/3+o(1)<.190\)。取 \(\iota=1\)。对角及非零谱指数分别至多
\[
 \begin{split}
 &\tfrac83(.514)-1-\tfrac{111}{256}+\tfrac1{16}=-41/96000,\\
 &.514+\tfrac1{16}+\tfrac32(.190+1/16)+\tfrac7{192}-1=-199/24000 .
 \end{split}
\]
两组均保留了统一的固定余量。

**分格。** \(\mathcal E_+\) 的乘积端点可按 009 的调和除数计数支付。对 \(\mathcal E_-\) 的移动端点，在穿格真行中 \(U_-/(bL^{B_*})=1+O(L^{-C})\)。写 \(u_-=U_-,\ m_-=U_+\)。固定 \(u_-\) 后有 \(O(1+u_-L^{-B_*-C})\) 个候选整数 \(b\)，又有 \(m_-u_-\equiv A\bmod b\)。因 \(u_- b\le A,\ b\nmid A\)，有 \(O(A/(u_- b))\) 个 \(m_-\)。所以受影响母整数至多 \(O(A^{1-111/256} L+ A L^{1-C})\)，不需 \(C\) 大于 \(B_*\)。移位约数矩给出所需精度。\(p_k^2<v\) 与每一对质因子的 \((p_i p_j)^2>v\) 都只比较两组互补乘积，穿格计数同 007 第 2 节。在固定格中 \(l(v)-3\) 为常数。格数与所需精度先确定，继而选 \(B_*\)。其余步骤及合回整个 \(e\le U\) 的单位中心同 009。这也证明对交集的结论，并集由容斥得到。
\(\ll_\circ\) 同 010。对非负和可限于层的任意子集。若同一层出现 \(A^{o(1)}\) 个不同尖点，依次取各位置再相加即可。

在原始层 \(l\asymp P\) 记 \(w_g=|R_{g,\infty}^{(l)}(1)|^2\)，
\(P_g(X)=X^{-1/2}\sum_m F(m/X)\lambda_g(m)\)。因为 \(g\) 是新形式，\(P_g\) 取全部指标，其 Mellin 反演使用完整 \(L(w,\pi_g)\)。移线到 \(\Re w=1/2+\epsilon\)，以所需小幂截断虚部，在 \(l,g\) 上用 Minkowski 和 010 式 (16)，得
\[
      \sum_{l\asymp P}\sum_{g\ {\rm new}} w_g |P_g(X)|^6\ll_\circ P
                     \qquad (X\ll A^{O(1)}).                          \tag{2}
\]
若 \(X\) 太小则为空和。因新形式的 \(L\) 函数整，移线没有极点；所需尾由固定阶光滑性和凸性消去。对 \((l,a_0)=1\)，由 001 的单指标二阶界、
\(\sup|\lambda_g(a_0)|\ll_\circ a_0^\vartheta\) 与 Hölder 得
\[
 \sum_{l\asymp P,\,(l,a_0)=1}\sum_{g\ {\rm new}}
          w_g|\lambda_g(a_0)|^2|P_g(X)|^2
   \ll_\circ P\, a_0^{2\vartheta/3}(1+\sqrt{a_0}/P)^{2/3}.             \tag{3}
\]

对每个 \(q\) 在完整的同时本征空间上用 Atkin–Lehner 酉性换到 \(\infty\)。令 \(q=l e_0\)。[010 式 (11)](010-a-second-level-switch-without-subconvexity.md) 的同一个旧空间公式，在线性式取平方前给出提升 \(d\mid e_0\) 的归一化短和
\[
       M^{-1/2}\sum_{d\mid m} F(m/M)\sqrt d\,R_g^{(l)}(m/d)
                   =R_g^{(l)}(1)P_g(M/d).
\]
因此每个原始形式在较高层的全部费用至多
\(A^{o(1)} w_g|\lambda_g(a_0)|^2 e_0^{-1}
\sum_{d\mid e_0}|P_g(M/d)|^2\)。固定 \(e_0,d\) 用 (3)，\(P=Q/e_0\)，可在 \(P\) 为有界正数时把尺度放宽至 1。合计 \(e_0\) 时由
\[
        \sum_{e_0\ge1}\frac{\tau(e_0)}{e_0^2}
               (1+e_0\sqrt{a_0}/Q)^{2/3}
         \ll (1+\sqrt{a_0}/Q)^{2/3}
                        \sum_{e_0\ge1}\frac{\tau(e_0)}{e_0^{4/3}}
\]
得到 (1)。这个证明不把旧形式的层内项写成第一 Fourier 系数乘本征值。

## 2. 008 的简化

在 008 中取 \(Q=N^4,\ \mathcal Q\) 为各对 \(r,s\) 产生的层。\(q\) 有至多常数个位置，\(a_0\mid A,\ (q,A)=1\)，\(N\gg A^{.127}\)。共用 \(F\) 的 Fourier 分离已在 008 第 1 节说明。由 (1)，其式 (2) 可改为
\[
                  \mathcal I\ll_\circ A^{2\vartheta/3}.
\]
连续及全纯谱仍按一般大筛处理，因使用的 \(M\ll_{\log} N^2\)。所以相对平方指数至多
\(-1+6\kappa+1/8+7/96=-29/60000\)，同样可取 \(\kappa=167/1250\)。该证明不必单独区分层中的重复素数、旧形式中缺的一枚素数，或三元组中的层内消因子。代价是使用 010 第 2–4 节。

## 3. 009 的加强

在 009 式 (2) 和 (8) 中可把 \(\mathfrak L(T)\) 改为
\[
 \mathfrak L_{\min}(T)=\min\left\{
         A^{\vartheta/2}(1+\sqrt A/T^2)^{1/4},\
         A^{\vartheta/3}(1+\sqrt A/T^2)^{1/3}\right\}.                \tag{4}
\]
其他限制均保留。证明分两类位置。

* \(s_1\ne s_2\)。同一个 \(z=y_1y_2\asymp_{\log}T^2\)，先拆 \(y_1,y_2\) 及其标签，再用 \(f\mid s_1-s_2\)，故有 \(A^{o(1)}\) 个位置。009 第 4 节在 (7) 前已给
\(\sum \|b\|_2^2\ll_\circ T^2H^2(1/T+K/K_0)\)。
在光滑的 \(|j|/J_0,\,|k|/K\) 上用共同 Fourier 基，\(c/C'\) 权利用 Bessel 自变量还原。可按 [006 第 2、3 节](006-eliminating-two-long-factors.md) 先把 \(|j|/J_0\) 乘固定光滑帽，再逐模式处理。于是 \(j\) 列可写成 \(\sum_j F(j/J_0)R_{g,\mathfrak b_z}(j)\)，\(F\) 在全部位置上相同。\(f,z\) 的差异留在 Bessel 帽的变换中，按 009 给出的共同尺度先取一致上界。谱高和模式的大频率尾同 006。把大指标用 001 的 Hecke 反演拆为 \(a_0\mid A\) 后，在所有位置和谱上 Cauchy，\(j\) 列取 (1)，另一列用 \(K'\ll T^2\) 时的一般大筛，长列范数由上式给出。连续和全纯谱仍用 Ramanujan 界。所得 (8) 即带 (4) 第二项的版本。
* \(s_1=s_2\)。对这一类保留 009 的逐层四阶矩。需核对 009 式 (7) 后节省的因子足以支付 (4) 的比值。由 \(F\sqrt H\le\sqrt T,\ H\ge1\)，只需
\[
  \frac{T^{1/2+\vartheta}}{S}
             A^{\vartheta/6}(1+\sqrt A/T^2)^{-1/12}\ll1.
\]
写 \(\tau=\log_A T,\ \sigma=\log_A S\)。有 \(\sigma\ge.126-o(1),\
\tau\le\sigma+1/16\)。左边的相对指数
\[
    \frac{39}{64}\tau-\sigma+\frac7{384}
                         -\frac{(1/2-2\tau)_+}{12}
                  \le -\frac{1211}{384000}+o(1).
\]
直接用 \((1/2-2\tau)_+\ge1/2-2\tau\)，再取 \(\tau=\sigma+1/16,\ \sigma=.126\) 即可。若 (4) 第一项本就较小，直接用 009。

由此 009 式 (9) 的第三指数可换为
\[
     \nu+\rho+\tfrac32\tau-1+
     \min\left\{\tfrac7{128}+\tfrac12(1/4-\tau)_+,\
                  \tfrac7{192}+\tfrac23(1/4-\tau)_+\right\}.          \tag{5}
\]
