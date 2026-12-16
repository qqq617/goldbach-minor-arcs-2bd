# 真倒数行小 \(K\)：先合真短行、再用 Bessel 到 .298

沿 [同权真行中心](2026-12-16-first-box-physical-inverse-row-centering.md)
与 [小 \(K\) 的系数二次](2026-12-16-first-box-physical-inverse-row-tiny-k-bessel.md)。
同样在**原非负行平方**先取与 \(u\) 无关的共同无权
包含区间 \(I=\{0<|\ell|\ll P\}\)、再减完整同权单位行均值。
本文仅改善真正倒数行四异的共同光滑短 \(K\) 截分，
到 \(K_0=A^{.298}\) 并相对 \(N^2S^5\) 明确节省
\(A^{-.0006325+o(1)}\)；整个大 \(K\) 与 D8 都未付。

## 1. 先合真实 \(\ell\) 不引入系数重复

采用共同偶帽 \(\omega(K/K_0)\)。完整两提升的
外负素数波先整体消去，再对真实 \(p'\mid X\) 正支
合所有 \(b\mid |K|\)：
\(\sum_{b\mid |K|}c_b(B)=|K|\mathbf1_{K\mid B}\)。
于是两符号均 \(r=B/K>0,\ r\asymp S\)，真实短四频率
\(B\ne0\)，每频率因子 \(r w(r/S)\omega(K/K_0)\)。
原右标签与频率权是与 \(u,\ell\) 都无关的共同帽。
在这里必须**先合** \(\ell\)，不要把同一个系数
在 \(\ell Q\) 上重复使用 \(P\) 次再 Cauchy。
写原系数和 \(\beta_{K,Q}\)，包含实际右因子、四短
频率，\(Q=pqp'q'\asymp S^4\)，同一 \(Q\) 的有序角色
只有常数多种。所有 \(u\) 在真区间，\(u\nmid A\)；
\(\ell\in I\) 的整数模每个 \(u\) 相异且非零，
\(P_I=|I|\ll P\)。

每个真 \(u\) 的合行中心因子为
\[
 h_{u,K}(Q)=\mathbf1_{u\nmid K}\mathbf1_{u\nmid Q}
       \left(\sum_{\ell\in I} e_u(-AK\overline{\ell Q})
                                  +\frac{P_I}{u-1}\right).
\]
在真正四右素数 \(Q\) 上 \(u\nmid Q\) 自动成立，
在 Bessel 时扩为周期函数，非单位补零。
比 .167 的计算更大的 \(K_0\) 可跨过 \(u\)；
这里 \(u\mid K\) 不是用大小假设，而是之前的同权单位行
平均**精确**杀掉。保留联合 \(+P_I/(u-1)\)。
小窗和式成为
\(\sum_{K,Q}\beta_{K,Q}\sum_u h_{u,K}(Q)\)。

## 2. 两个正二次及端点

若 \(u\nmid K\)，令 \(t=\bar Q\) 遍历单位，
\(B_u(t)=\sum_{\ell\in I}e_u(-AK\bar\ell t)\)。
因 \(\bar\ell\) 相异，确切有
\[
 \sum_{t\ne0} B_u(t)=-P_I,\qquad
 \sum_{t\ne0}|B_u(t)|^2=uP_I-P_I^2 .
\]
故 \(h_{u,K}\) 的**完整**周期均值严格为零，
并且周期二次恰为
\[
     \frac1u\sum_{Q\bmod u}|h_{u,K}(Q)|^2
          =P_I-\frac{P_I^2}{u-1}\le P_I .
\]
\(u\mid K\) 时两者均零。
以光滑正罩覆盖 \(Q\asymp S^4\)。
在互异真 \(u,u'\) 上，CRT 给联合周期
\(uu'\) 的交叉均值零；\(S^4/N^2\) 是固定正幂，
Poisson 消除非零频率任意小，即使给 Fourier 系数
朴素 \(O(P^2)\) 与多项式频数。
对 \(u=u'\) 用上述完整二次（或其 Poisson 主项），得
\[
          \sum_{K,Q}W(Q/S^4)\left|\sum_u h_{u,K}(Q)\right|^2
                         \lesssim K_0 S^4 N P .
\]

原 [固定 \(K\) 两份见证计数](2026-12-16-first-box-physical-inverse-row-tiny-k-bessel.md)
给 \(\sum_Q m_0(Q,K)^2\lesssim S^2H^4\)，
这里 \(m_0\) 是真实 \(r\) 因子与四频数的见证数，
以 \(r\) 为整数的非负放大已经允许。
其证明只用 \((K,Q)=1\)，**不**用 \(K<u\)；
原本 \(n\tilde r\equiv \tilde n r\bmod D\) 与
两短格各自的 \(H^4\) 二次完全相同。
每个见证权 \(\ll S\)，故
\(\sum_{K,Q}|\beta_{K,Q}|^2\lesssim K_0 S^4H^4\)，
这次没有重复 \(\ell\) 的 \(P\) 因子。
两式 Cauchy，得 \(\lesssim K_0 S^4H^2\sqrt{NP}\)。
相对 \(N^2S^5\) 的最坏指数
\[
        .298+\tfrac12 z+\tfrac12\sigma+\tfrac52 q-2
                    \le-.0006325 .
\]

若已经剔除 \(b\le A^{.022}\)，仍扣的是**同一个**
\(\omega(K/K_0)\) 下的这部分。原真假 \(\ell\) 两侧小分母证明
统一用 \(\phi(t)\omega(Lt/K_0)\)，活跃时 \(L\ll K_0\)，
各阶导数统一；中心校正的两零模仍确切相等。
故在此窗口中同权小 \(b\) 仍按 \(-.00045\) 支付。
没有把区间 \(|K|\le A^{.167}\) 的估计直接外推。

`check_first_box_inverse_row_tiny_k_aggregated.py` 核合行
精确方差、真 \(u\) 交叉 CRT 均值和新角落。

