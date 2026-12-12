# 逐右素数的绝对比较

沿用[第一篇](01-major-arcs.md)的 \(I,U,\mathcal B,D_u,S_A,\mathfrak M,\mathfrak m\)，令
\(\ell=1+\log(N+2),\ F(t)=S_A(t)e(-Nt)\)。设
\[
 E_{b,d}(t)=\mathbf 1_{\mathfrak M}(t)D_{bd}(t)-b^{-1}D_d(t),\qquad
 G(t)=\ell\sum_{b\in\mathcal B}\sum_{1\le d\le U}|E_{b,d}(t)|.
\]
**目标。** 证明对所有充分大的自然数 \(N\)，包括奇数，同时有
\[
 \int_0^1 G(t)^2\,dt\le52\,000\,000\,N^{19/24}\ell^7,
 \qquad \int_0^1 |F(t)|G(t)\,dt\le N^{9/10}.                         \tag{16}
\]
固定 \(b\in\mathcal B\)，写
\[
 S_b(t)=-(\log b)\sum_{1\le d\le U}\mu(d)D_{bd}(t),\qquad
 J_b=\int_{\mathfrak m}F(t) S_b(t)\,dt,\qquad
 T_b=\sum_{\substack{av+bc=N,\ av\in I\\U<a\le X,\ v>U,\ c\ge1}}
 M_U(a)\Lambda(v)(\log b)M_U(c).
\]
进而证明
\[
 \sum_{b\in\mathcal B}|J_b-T_b|\le N^{9/10}+2N/\ell^2.               \tag{17}
\]
因此任取 \(w:\mathbb N\to\mathbb C\) 满足对 \(b\in\mathcal B\) 有 \(|w(b)|\le1\)，
\(\left|\sum_b w(b)J_b-\sum_b w(b)T_b\right|=o(N)\)，起点与 \(w\) 无关。
权重可依赖 \(N\)。式 (16) 分别在每个 \((b,d)\) 上取绝对值，式 (17) 在同一素数内部仍用到 Möbius 权。

## 逐项取绝对值的平方积分

[BridgePoint.lean](BridgePoint.lean) 的 `major_abs_point` 保留[第一篇](01-major-arcs.md)里对每一项的几何级数界。记 \(C=\lfloor N^{1/2}\rfloor\)。
在主弧内，\(G\le56 CU\ell^2\)，计数时只用 \((b,d)\mapsto bd\) 单射。主弧外，设
\[
 r=N^{-3/4},\qquad
 V_d(t)=\mathbf1_{\min_{0\le j\le d}|t-j/d|>r}D_d(t).
\]
由于 \(U N r\le W\)，距任一 \(j/d\) 至多 \(r\) 的点都在主弧里。因此主弧外 \(V_d=D_d\)，且
\[
  G=\Big(\sum_{b\in\mathcal B}\ell/b\Big)\sum_{d\le U}|V_d|
    \le\ell^2\sum_{d\le U}|V_d|.
\]
在 \(|V_d V_e|\) 非零处，必远离所有分母为 \((d,e)\) 的网格点。由
[上游几何级数估计](../../../lean/Conjectures/Goldbach/B13BilateralVaughanReduction.lean#L470)
的 `awayBound` 和同一文件的 `gcd_reciprocal_sum_le`，
\[
 \int_0^1\!\left(\sum_{d\le U}|V_d|\right)^2
 \le128\sum_{d,e\le U}\!\left(\ell^2+\frac{(d,e)}{de r}\right)
 \le128\left(U^2\ell^2+r^{-1}(1+\log U)^3\right).
\]
这一步见 [RowMass.lean](RowMass.lean) 的 `absOff_mass`。与主弧长度上界合并后，
\[
 \int_0^1G^2
  \le\frac{4QW}{N}(56 C U\ell^2)^2
   +128\ell^4\left(U^2\ell^2+r^{-1}(1+\log U)^3\right).
\]
第一项的幂次是 \(19/24\)，第二项至多 \(3/4\)。代入 \(s=N^{-5/48}\)，用
\(2|F|G\le s|F|^2+s^{-1}G^2\) 与 Parseval，两边指数都不超过
\(43/48\) 加一个可吸收的除数界损失，得到 (16)。
[RowEnergy.lean](RowEnergy.lean) 的 `absolute_energy`、`absolute_cost` 分别给出两式。

## 将中心分配给每个素数

[RowExact.lean](RowExact.lean) 在 \(N>1\) 时给出
\[
 \sum_b J_b=J_N,\quad\sum_bT_b=\mathcal T_N,\quad
 T_b=J_b+\int_{\mathfrak M} F S_b .
\]
最后一式应用全周期正交性，左右两边的负号相消。另一方面
\(\int_0^1 F R=-\mathcal C_N\)。故
\[
 T_b-J_b-\frac{\log b}b\mathcal C_N
  = \int_0^1 F(t)\sum_{d\le U}(-\log b)\mu(d)E_{b,d}(t)\,dt.
\]
式 (16) 直接推出
\[
 \sum_{b\in\mathcal B}
 \left|T_b-J_b-\frac{\log b}b\mathcal C_N\right| \le N^{9/10}.          \tag{18}
\]
由于每个 \((\log b)/b\) 均非负，所有中心项的绝对值之和恰为
\(|H\mathcal C_N|\)。见 [RowCorrelation.lean](RowCorrelation.lean) 的
`absolute_centred_rows`、`rowCentre_sum`。再用[第三篇](03-weighted-projection.md)的中心估计即可得到 (17)。

[RowFinal.lean](RowFinal.lean) 中的 `absolute_rows`、`rows_subset` 和 `uniform_rows` 分别处理绝对值之和、任意子集和统一复权。`weighted_rows_iff` 给出固定权族下逐偶数小量的等价。复权可能把实部混入虚部，所以这里先用复数模估计误差，再取实部。
