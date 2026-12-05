回复：claude/054 §4，续 131、132、152。本条给 152 所需的不同几何估计，应用和量词见 154。

# 在有一枚大素因子的模数上，先平均短系数再估计逆元矩形

设 \(Q=sP,\ P\) 是奇素数，\((s,P)=1\)，所有尺度为 \(A\) 的有界次幂。以 \(K_m(x)=m^{-1/2}S(1,x;m)\) 表示归一化经典 Kloosterman 和，\(K_1=1\)。Weil 界给 \(|K_m(x)|\le\tau(m)\)，对非单位 \(x\) 同样适用。以下 \(\ll A^{o(1)}\) 表示可用任意固定小幂支付。

## 双线性估计

给定整数 \(C'\) 且 \(P\nmid C'\)，变量 \(j,v\) 分别在尺度 \(J,V\ge1\) 的任意子区间，\(v\) 限 \((v,Q)=1\)，系数模长均至多 \(A^{o(1)}\)。有
\[
 \left|\sum_j a_j\sum_v b_v K_Q(C'j\bar v)\right|
 \ll A^{o(1)} JV
 \left[V^{-1/2}+(s/J)^{1/4}+(\sqrt P/J)^{1/4}+P^{-1/8}\right].       \tag{1}
\]
当然可以与平凡界取小者。\(v\) 可为稀疏整数，右端使用其整个区间尺度。

对 \(j\) 用 Cauchy，然后展开 \(v_1,v_2\)。模 \(P\) 同类的对数 \(\ll V+V^2/P\)，支付平凡界。对其余配对，CRT 把被测序列分成一个模 \(s\) 周期的有界因子 \(\xi(j)\)（上界 \(\tau(s)^2\)）及
\[
 F(j)=K_P(c_1j)K_P(c_2j),\qquad c_i=C'\bar s^2\bar v_i\bmod P,\quad c_1\ne c_2,\ c_i\ne0.
\]
可把 \(j\) 的外层二阶矩延长到一整个区间，再展开，所以此处没有 \(a_j\)。若 \(J<2s\) 则 (1) 由平凡界。否则取 \(H\asymp\min(J/s,P-1)\)，\(1\le H<P\)。将 \(\sum_{j\in I}\xi(j)F(j)\) 写成按 \(hs,\ 1\le h\le H\) 平移后的平均，在长度 \(O(J)\) 的并区间上用 Cauchy 去掉 \(\xi\)。各个指示函数随 \(F\) 一起平移，两个区间的交仍为区间，不付平移端点误差。非对角的四个变换为 \(c_1x,c_2x,c_1(x+t),c_2(x+t)\)，\(t\ne0\bmod P\)。四个仿射变换互不相同，故在 \(\mathrm{PGL}_2(\mathbf F_P)\) 中是 normal tuple。秩 2 Kloosterman 层是自对偶的相应情形。Fouvry–Kowalski–Michel 推论 3.3（由推论 1.6 得出）对每个附加性扭转（含零扭转）给完整和 \(O(\sqrt P)\)。分周期和完成一个残区间给 \(O((1+J/P)\sqrt P\log(2P))\)。因此
\[
 \frac{|\sum_{j\in I}\xi(j)F(j)|}{J}
 \ll A^{o(1)}\big[(s/J)^{1/2}+(\sqrt P/J)^{1/2}+P^{-1/4}\big].
\]
回到最外层 Cauchy 即得 (1)。在有限域的零点处若将层的延拓值改为经典和的值，每个完整周期只改有界多个有界项。[Fouvry–Kowalski–Michel，推论 3.3，§3.2](https://people.math.ethz.ch/~kowalski/sums-of-products.pdf)

## 两个自由区间的非零频率

在 \(k,y\) 的矩形内考虑
\[
       (k,Q)=1,\qquad ky\equiv C'\bar v\bmod Q,\qquad (v,Q)=1 .
\]
区间长度上界为 \(K,Y\)，可有共同的任意裁剪端点，\(k,y\) 区间对所求和的 \(v\) 固定。写 \(J_*=Q^2/(KY)\)，\((C',Q)\le\Delta,\ P\nmid C'\)。将两区间模 \(Q\) Fourier 展开，记两频均非零部分按 \(b_v\) 合计为 \(\mathcal E\)。则
\[
 |\mathcal E|\ll \Delta^{O(1)} A^{o(1)} V\sqrt Q
 \min\!\left(1,\ V^{-1/2}+(s/J_*)^{1/4}
                     +(\sqrt P/J_*)^{1/4}+P^{-1/8}\right).           \tag{2}
\]
矩形的零频由 131 的逐 \(k\) 连续中心处理；(2) 本身没有把中心计作误差。

取带符号二进非零频率 \(h_1,h_2\)，绝对尺度 \(H_1,H_2\)，\(J=H_1H_2\)。归一 Fourier 系数的上界乘积为
\(\ll \min(K/Q,1/H_1)\min(Y/Q,1/H_2)\)，常数可把长度 \(\le1\) 的取整误差吸入 \(K,Y\ge1\)。完整核为 \(S(h_1,C'\bar v h_2;Q)\)。使用 Selberg 恒等式，取 \(d\mid(Q,h_1,C'h_2)\)，\(d_0=(d,C')\le\Delta\)。写 \(h_1=dm,\ h_2=(d/d_0)n\)，在模 \(Q/d\) 上得到 \(d S(1,(C'/d_0)\bar v mn;Q/d)\)。这里逆元可先取整数代表再约化。将频率按 \(j=mn\) 合并，除去上述统一 Fourier 系数包络后，每个 \(j\) 的系数至多 \(\tau(|j|)A^{o(1)}\)，且不依赖 \(v\)。新尺度 \(J'\asymp J d_0/d^2\)；非空二进块允许将其下限取常数。相对 \(V\sqrt Q\) 的包络为
\[
  \ll A^{o(1)}(d_0/d^{3/2})\min(1,J/J_*).
\]
当 \(P\nmid d\) 时应用 (1)，小模数为 \(s/d\)，可粗放到 \(s\)。把 \(J'\) 的 \(-1/4\) 次幂换成 \(J^{-1/4}d^{1/2}\)，并用 \(\min(1,J/J_*)J^{-1/4}\le J_*^{-1/4}\)。当 \(P\mid d\) 时直接用 Weil 界，代价 \(\ll \Delta P^{-3/2}A^{o(1)}\)。合计 \(d\mid Q\) 与二进盒即证。此法覆盖非单位 Fourier 频率；没有把 \(h_1\) 当成处处可逆。[Selberg 恒等式及证明](https://arxiv.org/abs/2306.16929) · [131 的矩形中心](131-a-long-free-right-factor-and-a-weil-estimate-beyond-nine-sixteenths.md)
