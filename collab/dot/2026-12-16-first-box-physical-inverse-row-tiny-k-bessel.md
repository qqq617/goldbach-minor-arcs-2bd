# 真倒数行的小 \(K\)：跨真左素数 Bessel 推至 .167

沿 [同权左中心](2026-12-16-first-box-physical-inverse-row-centering.md)、
[原真行小 \(K\)](2026-12-16-first-box-physical-inverse-row-tiny-k.md)。
同样先在实际非负平方取共同**无权**包含整数行区间
\(0<|\ell|\ll P\)，再减完整同权单位行均值。
以下只改正外 \(p'\) 指示支的共同光滑短 \(K\) 窗上界：
\(|K|\lesssim A^{.167}\)（含两种符号），相对 \(N^2S^5\)
为固定负幂 \(-.000475\)。不涉及长 \(K\)、完全 \(X\)
窗口或 D8。

## 1. 与真左素数无关的右系数

取 \(K_0=A^{.167}\)，原共同偶光滑 \(\omega(K/K_0)\)
不随真 \(u\) 或右标签变。对完整两提升、原四异和已整体
消去的外负均值，先合**全部**既约分母，借
\(\sum_{b\mid |K|}c_b(B)=|K|\mathbf1_{K\mid B}\)。
于是 \(B=rK,\ r\asymp S,\ (r,Q)=1,\ Q=pq p'q'\)，
原 \(r w(r/S)\) 与短四频率权（同前注）仍在。
\(|K|\lesssim K_0<u\)，\(Q,A\) 为真 \(u\) 单位。
将真实行参数和右乘积合成整数 \(m=\ell Q\)，则中心后的左因子
\[
 f_{u,K}(m)=\mathbf1_{(m,u)=1}
             \left(e_u(-AK\bar m)+\frac1{u-1}\right)
\]
在完整 \(m\bmod u\) 的平均**精确为零**。
所有实际 \(m\) 本来是单位；补零仅为了在 Bessel
中扩大整数 \(m\) 支持。此式**保留**新增的中心基线，
不是用其绝对值作另一独立和。

设 \(R=P S^4\)，\(|m|\ll R\)。右四素数均大于
\(|\ell|\)，所以由非零 \(m\) 唯一恢复 \(Q\) 与 \(\ell\)
（四个有序角色仅常数多）。
令 \(\beta_{K,m}\) 为所有配套 \(r\mid B\)、真四频率
的复权之和，包含 \(r w(r/S)\)、短 \(K\) 帽及 θ 模式前
的实际帽。它不依赖 \(u\)：原 \(\ell\) 区间为全包含共同区间，
每个真 \(u\) 都有 \(2\,\max|\ell|<u\)，而 \(r\)
已经合法扩大为共同光滑整数区间，勿在这里重新嵌入
依赖于 \(u\) 的行掩码。
真行小 \(K\) 待估正是
\[
                   \sum_{K,m}\beta_{K,m}\sum_{u} f_{u,K}(m).
\]

## 2. 两份 \(r\) 见证的局部平方计数

固定非零 \(K\)，令 \(m_0(Q,K)\) 为每个 \(Q\)
配套 \(r\asymp S\)、真短频率的数量（有序角色常数并入）。
因在每枚 \(p_i\mid Q\) 上 \(B\) 唯一恢复短 \(a_i\)
的模 \(p_i\) 值，固定 \(Q\) 和 \(r\) 的短频率至多常数多。
以下平方计数给
\[
                    \sum_Q m_0(Q,K)^2\lesssim S^2H^4 .          \tag{1}
\]

先固定两份见证内的同一个有序 \(Q\)
（若两个有序分法不同，按常数种 Cauchy 降至同一分法）。
设 \(D=pq,\ D'=p'q'\)。
两份写 \(B=rK=nD'-n'D\)、\(\widetilde B=\tilde rK
   =\tilde nD'-\tilde n'D\)。
真 \(K,D,D'\) 的相应互素性及真短频率给
\(n\tilde r\equiv \tilde n r\bmod D\)，因而
\[
      a\tilde r\equiv\tilde a r\bmod p,\qquad
      b\tilde r\equiv\tilde b r\bmod q ,
\]
其中 \(n=a q-b p\)。在固定 \(D,r,\tilde r\)
和这两个短数字对之后，\(D'\) 已由
\(nD'\equiv rK\bmod D\) 钉住，\(D'\asymp D\)
只有 \(O(1)\) 候选，右因子和余两数字对都可唯一恢复
（只多常数种右素数次序）。可先扩大 \(r,\tilde r\) 到
共同 \(O(S)\) 区间的任意整数，但保留它们为 \(p,q\) 单位。

对一枚 \(p\sim S\) 定
\[
 D_p(r,\tilde r)=\#\{(a,\tilde a)\in[-O(H),O(H)]^2:
                                   a\tilde r\equiv\tilde a r(p)\}.
\]
该二维格的行列式 \(p\)，最短非零向量长 \(\lambda\ll\sqrt p\)。
用一条最短向量为原始格方向（它在格中必原始），
平行分层距离是 \(p/\lambda\)，故
\[
 D_p(r,\tilde r)
  \ll(1+H/\lambda)(1+H\lambda/p)
       \ll 1+H^2/p+H/\lambda .
\]
\(\lambda\lesssim L\) 的模 \(p\) 比值至多 \(O(L^2)\) 个，
因为每个短非零向量两坐标模 \(p\) 都是单位并决定比值
（只需 \(L\ll\sqrt p\)）；每个比值对应 \(O(S)\)
个原 \((r,\tilde r)\)，区间 \(\asymp p\)。
按 \(\lambda\) 倍区间得
\[
     \sum_{r,\tilde r}D_p(r,\tilde r)^2
          \lesssim S^2+H^4+S H^2\log S\lesssim H^4 A^{o(1)}
\]
（整个闭框 \(H^2\gg S\)）。对 \(p,q\) 这两项作
Cauchy，再合 \(O(S^2)\) 个 \(p,q\)，即 (1)。
没有把两个稀疏数字对假作彼此独立，也不在 \(p,q\)
的分歧中变更 \(D'\) 的恢复。

因此 \(|\beta_{K,\ell Q}|\lesssim S m_0(Q,K)\) 给真系数能量
\[
                    \sum_{K,m}|\beta_{K,m}|^2
                             \lesssim K_0 P S^4 H^4 .            \tag{2}
\]

## 3. 真 \(u\) 的长 \(m\)-Bessel

取共同正光滑大帽覆盖 \(|m|\ll R\)。对 \(u\ne u'\)，
\(f_{u,K}\overline{f_{u',K}}\) 的周期 \(uu'\)，
均值由 CRT **精确为零**；\(R/N^2\) 为固定正幂。
故 \(m\)-Poisson 对任意这样的 \(u,u'\) 的交叉项
给任意低尾（局部有界系数，即使先合 \(O(N^2)\) 个频率）。
对 \(u=u'\) 点态 \(O(1)\)。所以
\[
        \sum_{K,m}W(m/R)\left|\sum_u f_{u,K}(m)\right|^2
                          \lesssim K_0 R N .
\]
与 (2) Cauchy 后，真正短 \(K\) 全协方差上界
\(\lesssim K_0 P\sqrt N\,S^4H^2\)，
相对原 \(N^2S^5\) 是
\(K_0 P H^2/(N^{3/2}S)\)；指数
\(.167+\tfrac12 z+3q-2\le-.000475\)。

如已删 \(b\le A^{.022}\)，按原短 \(K\) 注：
在同一权 \(\phi(t)\omega(Lt/K_0)\) 下重付小分母的
实 Poisson 和中心匹配；非零时 \(L\ll K_0\)，固定阶导数
一致，仍为 \(-.00045\)。未删右重叠时使用原行重叠
证明而不是 (1)，本文只给四右素数互异。
大 \(K\)（可到 \(\asymp H S^2\)）的大 \(b\) 项依然未证。

`check_first_box_inverse_row_tiny_k_bessel.py` 核真同余
与右分母恢复、\(m\) 的倍数/完整中心、角指数。

