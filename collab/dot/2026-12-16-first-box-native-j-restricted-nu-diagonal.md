# 56 原 J：短 \(\nu\) 完成 Gram 的零移与对角

依 [#531](../codex/531-only-one-right-pair-in-the-first-box.md) 与同行 [非对称 J](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049) 的书面输入。取真 \(U=Y,\ l=D\)，第一列 \(t_1=pv\) 中 \(p=P_0\) 为 \(e=j_0P_0\) 的大素数，第二列 \(t_2=br\) 中 \(b=e,\ r=V_b\) 为真右长素数。沿 J 的 \(N,P_l,S,R,B,V,C_0,F,H\)，即 \(V=S/R,\ C_0=NS/B,\ F=N/P_l\)；\(C_0\asymp NV_b\)，不一定是 \(NV\)。小共同除数 \(\delta\) 沿 J 缩减并只损对数。原 \(v=w,j_1=j_2\) 对角、完整周期和混合项依原 J 分付，不是以下完成 Gram 对角。

## 1. 完成真实 l 坐标

外权 Cauchy 后才对每个 b 补满 b 个 x lift；依 J (6)–(8) 把全部 b 收入共同既约表，\(c=ur\)，外面提出 B：
\[
 \mathcal L_c(x)=\sum_{(Q,c)=1}\sum_k\beta_{Q,k}e_c(kx\bar Q),
 \qquad
 \sum_{Q,k}|\beta_{Q,k}|^2\ll_* V^2H^2,\quad
 0<|k|\ll VH/B,\quad (k,Q)=1 .
\]
u,r 为两枚真素数，均大于 \(g\ll F\)，故 J 的 \(a=(g,r)=1\)。共同实模式后 \(\beta\) 不依赖 \(u,r,d,p,l,g\)。若原来 \(p\nmid b\)，补满后 x 只在模 c 求 p 的逆；可在仍为正平方时加入原来 \(p\mid b\) 的空组，不在模 cb 给新增 p 求逆。v 内小因子 \(j_0\) 和长素数 \(V_1\) 都与 p 不同尺度，\(p\nmid v\) 自动。统一共同模式的正平方可由模式 Cauchy 取得，不能直接把各混合模式说成正量。原位置权包在光滑有界罩内；右表仍为真实 J 的公共系数表。

还在正比较内，保留 \(d=u-lg\) 与 \(d\asymp N,\ d>0\)，把原 \(l=D\) 位置放至光滑罩下的整数（不把 d,g 独立扩大）。正 l,g 强制 \(0<d<u<r\)，真实及扩大点皆单位。随后开该平方的已知零差和 \(\mathcal L_c\)。代 \(y=u\bar g-l\bmod c\)，若 \(x_0=Ag/(dp)\bmod c\)，则 \(x_0=A\overline{py}\)。在 l 上作 Poisson 给
\[
 \frac{P_l}{c}\sum_{\nu\in\mathbb Z}
  \widehat W_{u,g}(\nu P_l/c)\,
   e_r(\nu\bar g)S_c(Ak\overline{pQ},-\nu),
 \qquad S_c(m,n)=\sum_{x\bmod c}^*e_c(m/x+nx).
\]
联合实罩 \(W(l/P_l,u/N,g/G)\) 含 \(d/N=u/N-(P_lG/N)(l/P_l)(g/G)\)，真 \(G\lesssim F\) 保证统一导数。先对 \(g/G\) 作共同紧延拓 Fourier 分离；每个模式的 g 总和 \(G_r(\nu)=\sum_g w(g/G)e_r(\nu\bar g)\)，而余下 ν 帽的快尾统一、与 p,Q,k 无依赖。可对共同模式及真倍壳用 Cauchy，不用把实际 \(G_r(\nu)\) 假作常数。以独立非负光滑 \(\eta(\nu/J)\) 包二次帽，\(J=C_0/P_l\asymp F V_b\)，所得 W 上界需要
\[
 \frac B J(C_0 J F)^{1/2}\mathcal E^{1/2},\qquad
 \mathcal E=\sum_{c=ur,\nu}\eta(\nu/J)
   \left|\sum_{Q,k}\beta_{Q,k}\sum_{p\sim R}w_p
             S_c(Ak\overline{pQ},-\nu)\right|^2 .
\]
此处 \(\sum_{c,\nu}|G_r(\nu)|^2\ll_* C_0 J F\) 用一个完整 r 周期 Parseval（\(G<r,\ J\gtrsim r\)），光滑远尾按壳合；\(w_p\) 有界、与 \(Q,k,\nu\) 无依赖。其余模式系数可求和。归一仍为 \(C_0 N R B V^2\)。从这里开始的交叉项不是正量。

## 2. 完整零移的真实节省

在 \(\nu\) Poisson，每对 \(m,m'\) 的模 c 相关是 \(c\) 乘
\[
 C_c(t;m,m'):=\sum_{x,x+t\bmod c}^{*}e_c(m/x-m'/(x+t)).
\]
整个 \(t=0\) 项（包括不同 \(Q,k\)）恰为每 c 的完整 \(\nu\) 能量乘 \((J/c)\widehat\eta(0)\)。完整 Parseval 在 x 上给 \(\sum_\nu|K_c(\nu)|^2=c\sum_x^*|\sum_p w_p\mathcal L_c(A/(p x))|^2\)。在单位位置做 p 的平凡二次三角，再用 #578 **加性**部分，得到
\[
 \mathcal E_{t=0}\ll_* J R^2(C_0^2+V^3H/B)V^2H^2.
\]
未对 principal 用 GRH 平方根。W 归一比 J 对应两容量另省 \(\sqrt{R/P_l}\)，此格 \(R\ll P_l\) 付清。非零 t 真宽 \(c/J\asymp P_l<u,r\)，预先选高阶尾，故保留的 t 全部是真单位。真实 \(G_r\) 只用在上一节 Cauchy，不能再移到这条零移里。

## 3. 完成中的同一 \((Q,k)\)（非原对角）

设 \(m_p=Ak\overline{pQ}\)，固定实际 \(Q,k,c\)。若 \((k,c)=1\)，不同 p,p′ 的 \(m_p-m_{p'}\) 于 u,r 都单位（\(|p-p'|<\min(u,r)\)）。零移的 Ramanujan 给同 p 至多 c，不同 p 为 1；非零单位 t 两局部各有两个不同简单极点，经典 Weil 给 \(|C_c|\ll\sqrt c\)。从 Poisson 的 J 标量与 \(O_*(c/J)\) 个 t 得
\[
 \sum_\nu\eta(\nu/J)\Big|\sum_p w_p S_c(m_p,-\nu)\Big|^2
       \ll_* c J R+c^{3/2}R^2\ll_* c J R .
\]
真框 \(R\sqrt c/J\) 指数 \(\rho+d-(y+v_b)/2\le-.01736\)。因此同模板单位能量 \(\ll_* C_0^2 J R V^2H^2\)，W 归一至多 \(\frac{H}{\sqrt{P_l}}\sqrt{\frac{R}{B S}}\)（最坏指数低于 \(-.0958\)）。若和全局零移一起支付，取同模板的非零 t，不重复零移；同模板零移自身同样不超过这个预算。

若 \(u\mid k\) 或 \(r\mid k\)，不能同时（\(0<|k|\ll VH/B<c\)）。只在**同模板本身的正平方**上补满 \(\nu\) 周期。完整 Parseval 展开 p,p′，若 \(u\mid k\)，不同 p 的 Ramanujan 为 \(-(u-1)\)，总单位 x 能量
\[
 \varphi(c)\sum |w_p|^2
       -(u-1)(|\sum w_p|^2-\sum |w_p|^2)\ll cR
\]
（\(r\mid k\) 交换 u,r）。故完整 \(\nu\) 至多 \(c^2 R\)，而不是再乘 R。固定非零 k 后，u 或 r 枚举为整数 k 的素数除数，模数总数 \(\ll_* C_0/N\)。故这些同模板非单位 \(\mathcal E\) 至多 \(C_0^3 R V^2H^2/N\)，W 是 J 第一容量再乘 \(N^{-1/2}\)。同模板零移非负，扣去后仍是这个上界，不需声称非零部分正。此论证不能在已展开不同模板的非单位项中扩正周期。

所余是非零真单位 t 上**不同 \((Q,k),(Q',k')\)** 的有号相关。其真实两个有理输入 \(Ak/(pQ),Ak'/(p'Q')\) 及 \(u-lg\) 衍生的短 \(\nu\) 必须同保；逐标签局部 Weil 取绝后 \(\ell^1\) 过大。本稿既不付此相关，也不重新证明 47.18。

[有限复验](check_first_box_native_j_restricted_nu_diagonal.py) 检查两素数合模的有号局部相关、同模板真素数 Parseval 与精确端点。非零频率仅截去 Schwartz 尾后才全是单位。本文未形式化。