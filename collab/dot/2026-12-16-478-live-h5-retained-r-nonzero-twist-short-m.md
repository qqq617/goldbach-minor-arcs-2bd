# #478 真四异右列：非零逆元扭转的短对偶 m 带

承 [71ce1f6b](./2026-12-16-478-retained-r-beta-voronoi-zero.md) 已合法恢复的数字、原真单位 k、连续谱付款、四异右素数、无外膨胀层。只在这个**相同的** \((u_1,d,g,x_{u_1})\) 正比较后、精确的谱 Voronoi 展开中，付 \(h_{\rm tw}\ne0\) 且 \(|m|\le S^2A^{.043}\) 的全部短对偶列。它是原核的非零扭转分支，不移用另一正范数，也不改变 #478 原修正。六坐标和尺度与 71ce1f6b 一致。符号 \(\theta=7/64\)，此处 \(h_{\rm tw}\) 是 Poisson 标签；\(h=\log_A H\) 是尺度幂。

## 1. 确切短对偶列

仍取 \(P_o=rr',Q=st,L=rr'st,\ p=rs,\ p'=r't\)，\(a\mid (u_1,g)\) 是原 AP 容斥，\(q_*=aL\)（\((a,L)=1\)），\(p\) 为正合因子。外系数 \(N\sqrt Q\asymp NS\)，所有原四右标签权、原归一 \(N^2 S^4\) 不变。取 \(g\asymp G\ll F,\ |k|\asymp K\lesssim_*G S^2,\ |n|\asymp M\lesssim_*M_*=H S^2\)，\(K,M\ge1/2\)，两符号在需要时分开。用 71ce1f6b 已恢复的完整共同数字帽对 \(a_1\equiv n\bar p'\bmod p\) Poisson；权的有限阶导数与 \(h_{\rm tw}/R,n/M\) 一致，\(R=p/H\asymp S^2/H\)。
 
仅看 \(0<|h_{\rm tw}|\ll R A^\epsilon\)，因 \(h-\sigma\ge.000442\)，取足够小的固定 \(\epsilon\)，比 r,s 的绝对值都小（Schwartz 尾可忽略）。于是 \(h_{\rm tw}\) 模 p 单位，用 #283 式 (2)–(6) 的正合因子推导或 #351 的正合因子版本。输入扭转 \(x\equiv h_{\rm tw}\bar p'\bmod p\)，尖点算子 \(W_{q_*/p}\)，导子 \(p q_*\)，对偶相位
\[
           e_p(\pm m\,\overline{a h_{\rm tw}})
\]
（两符号按原 Voronoi 核，\(x(q_*/p)\equiv a h_{\rm tw}\bmod p\)）。组合原 \(W_Q\)，因平凡中央特征，AL 乘积在此是 \(W_{a r's}\)（正合因子相乘按素数幂的对称差；中央符号平凡）。估短 m 时仅使用其同原始表示的旧空间上的酉性，不假定其本征符号一致。尾和固定高谱由原共同模式惯例处理。对偶尺度 \(T=p q_*/M\)。在 \(|m|\asymp T_1\) 子块，含 Poisson 与 Voronoi 的外因子
\[
              \frac{H M}{p\sqrt{p q_*}}\,(T/T_1)^\theta
\]
（仅写 \(T_1\lesssim_*T\)；大端任意次衰减）。归一化 \(h_{\rm tw}/R,m/T_1\) 上用 #283 (6) 的导数和模式分离，\(u_{h_{\rm tw}}\) 为有界共同权，留下
\[
              C(m)=\sum_{0<|h_{\rm tw}|\ll R A^\epsilon}
                           u_{h_{\rm tw}}e_p(\pm m\overline{a h_{\rm tw}}).
\tag{1}
\]
共同光滑帽和最终的 \(|m|\le S^2 A^{.043}\)（可在最后一 dyad 截断）对谱形式无依赖；不插入依赖谱参数的筛。原 Bessel 代价 \((F/G)^\theta(GS^2/K)^\theta(M_*/M)^\theta\)。

## 2. 真实旧缩放格的平方和

用 71ce1f6b §3 的旧空间约定。固定本原层 \(C_0\mid q_*\)、两旧缩放 \(d,d'\mid q_*/C_0\)；在两侧的权为 \(\ll_*(C_0/q_*)\sqrt{d d'}\)。读 e-Cauchy 的二列平均时，第一形状 \(1+\sqrt A/C_0\)，第二 \(1+K T_1/(C_0 d')\)（忽略其他已知指数缩短），均因本原层外 Hecke 乘积与 Pascadi G/H，固定 A 的本原坏素因子先按 71ce1f6b 分开。由于 \(C_0\le q_*/d'\) 且 \(\sqrt A\ll q_*\)，精确有
\[
 \left(\frac{C_0}{q_*}\right)^2 d'
 \left(1+\frac{\sqrt A}{C_0}\right)
 \left(1+\frac{K T_1}{C_0 d'}\right)
 =d'\left(\frac{C_0}{q_*}+\frac{\sqrt A}{q_*}\right)
       \left(\frac{C_0}{q_*}+\frac{K T_1}{q_*d'}\right)
 \ll 1+\frac{K T_1}{q_*}.
\tag{2}
\]
因此旧场右列只需用不含 \(\sqrt{d'}\) 的受限二范数，不把 \(d'\) 的模数膨胀误乘到列的最大别名。

设 \(b=(d',p)\)，\(m=d'j\)，原逆元相位变为模 \(p/b\) 以 \((d'/b)\bar a\) 乘单位。如果 \(p/b>1\)，其素数因子至少 \(\min(r,s)\)，因此有符号 h 范围的各倒数余类互异（两个 h 的差也小于最小素数）；完整周期正交得
\[
  \sum_{m\asymp T_1,\ d'|m}|C(m)|^2
  \ll_* (T_1/d'+p/b)R .
\tag{3}
\]
如果 \(b=p\)，没有正交；此时 \(d'\ge p\)，直接为 \(\ll_*(T_1/d')R^2\)（非空的 d′ 倍数块有 \(T_1/d'\gg1\)）。这小于所需的 \(\ll_*pR\) 在 \(T_1\lesssim p\) 时，小于 \(\ll_*T_1R\) 在 \(T_1\gtrsim p\) 时，因为 \(R\ll p\)。对所有 \(b\) 也可用 \(\ll_*T_1R^2\) 的点态绝对界。因此不随任何旧 d′ 标签，
\[
 \|C_{d'\bullet}\|_2 \ll_*
 \begin{cases}
   \sqrt{pR}\min(1,\sqrt{T_1/H}),&T_1\lesssim p,\\
   \sqrt{T_1R},&T_1\gtrsim p .
 \end{cases}
\tag{4}
\]
(2)、(4) 同时成立于所有外 k/n dyad 与对偶 m dyad，不要求 \(m\) 模 p 单位。

## 3. 真短 AP 在旧/Hecke 倍数上的范数

发自原 \(d\equiv u_1\bmod g\) 的列 \(\alpha_k=\sum_{g\asymp G,\ a|g} c_g g^{-1} e_g(k\bar P_o)\) 乘原有界 k 权，包含 \((k,L)=1\)。对任意 \(v|k\) 的子列，令 \(b_1=(v,g)\), \(g=b_1 z\)。则 \(a/(a,b_1)|z\)，相位在 \(k=v k_1\) 上严格为 \(e_z(k_1(v/b_1)\bar P_o)\)，其中 \((v/b_1,z)=1\)，从而每固定 \(b_1\) 的分数以 **既约**分母 \(z\asymp G/b_1\) 相距 \(\gg(G/b_1)^{-2}\)。该组的系数平方和 \(\ll (a,b_1)/(a b_1 G)\)（空组不计；非空时 \(a/(a,b_1)\lesssim G/b_1\)）。普通加性大筛，按 \(b_1|v\) 合计，得
\[
     \|\alpha_{v\bullet}\|_2^2\ll_* \frac{K/v+G^2}{aG}.
\tag{5}
\]
即使 v 与 g 有公因子也合法；没有把 \(\bar P_o\) 在约分后当作另一任意分数。固定旧 \(d|Ak\) 由 \((Ak,L)=1\) 强制 \(d|a\)。设 \(d_A=(d,A)\), \(d_0=d/d_A\)。源本原层内系数的分拆及固定 A 的层外 Hecke 约数，使 (5) 所用 \(v\) 总可取 \(d_0|v\)；更进一步的旧谱/Hecke 筛只缩小平方和。后续乘积共同除数按同一二列 Cauchy 与除数界在已限制的列上合计。因而
\[
       \sqrt d\|\alpha_{v\bullet}\|_2
       \ll_* \sqrt{\frac{(a,A)K}{aG}}+\sqrt G.
\tag{6}
\]
这改进了全用 \(1/a\) 上界的旧初算。关于方程 (2) 中两大筛项：第一列把 A/d_A 的 C0-内部分与 k/d0 的 C0-内部分固定，本原平凡中央特征处坏素因子模至多一；层外固定 A 的除数反演后应用 G，此时固定指标与 C0 互素；再把余下的层外动态 k 列与 m/d′ 合并。m 不要求层外，因为 k 的这一因子层外，Hecke 乘积恒等式仍有效。合并形状 \(KT_1/d′\) 是无需列依谱的共同上界。

## 4. 真门槛与两段归一化

若 \(T_1\lesssim p\)，用 (4) 及
\[
 (T/T_1)^\theta\min(1,\sqrt{T_1/H})
 \le (T/H)^\theta,\qquad
           1+K T_1/q_*\ll 1+G/a.
\]
若 \(p\lesssim T_1\le S^2 A^\delta,\ \delta=.043\)，用 (4) 及
\[
 \sqrt{T_1/p}(T/T_1)^\theta
          (1+KT_1/q_*)^{1/2}
 \ll_* (T/p)^\theta A^{(1-\theta)\delta}(1+G/a)^{1/2}.
\]
在 \(q_*=aL\) 下，对偶 prefactor 相对无 a case 有 \(a^{-1/2}\)，a 的对偶异常幂为 \(a^\theta\)。从 (6) 第一项所需的合计
\[
 \sum_{a\ll G}a^{\theta-1}\sqrt{(a,A)}(1+G/a)^{1/2}\ll_* \sqrt G.
\]
证：用 \(\sqrt{(a,A)}\le\sum_{b|A,b|a}\sqrt b\)，两个正项分别给 \(G^\theta\sum_{b|A}b^{-1/2}\) 和 \(\sqrt G\sum_{b|A}b^{\theta-1}\)。因此 α 主贡献的整体 \(\sqrt{K/G}\) 在合计 a 后为 \(\sqrt K\)，不是 \(\sqrt{K G}\)。第二项的 a 合计 \(\sqrt G\sum_{a\ll G}a^{\theta-1/2}(1+G/a)^{1/2}\ll G^{1+\theta}\)，考虑 K 最小与 K 小端的异常幂后，相对于用 \(K=G S^2\) 的主上界最多 \(G^{1/2+2\theta}S^{2\theta-1}\ll A^{-.095}\)。不能声称其相对于每个原 K dyad 的主项总是小；这是以全尺度主上界作比较。G 小端在合并后仍由正幂吸收。

两段共同的 β prefactor 乘 \(\sqrt{pR}\) 在 \(M=M_*\) 的大小 \(H^{3/2}/(S\sqrt a)\)；把异常因子中的 a 单独合计如下。M 缩小时，prefactor 随 M 线性缩短，原 Bessel 与对偶 Bessel 分别各至多 \((M_*/M)^\theta\)，净为 \((M/M_*)^{1-2\theta}\) 可吸收。于是归一最坏指数分别为
\[
 E_{\rm low}=\tfrac32 h+\sigma+\tfrac12 f-\nu
                    +\theta(4\sigma-2h),
 \qquad
 E_{\rm mid}=\tfrac32 h+\sigma+\tfrac12 f-\nu
                    +\theta(2\sigma-h)+(1-\theta)\delta.
\]
用原账 \(NS\)、四标签 \(O(S^4)\)、目标 \(N^2 S^4\)。附检验穷举 64 角点，\(64\cdot10^6 E_{\rm low}\le-1558470,\ 64\cdot10^6 E_{\rm mid}\le-137611\)，第 (6) 式第二项相对的最坏 \(64\cdot 10^6\) 指数为 \(-6083164\)。有真实固定幂余量。故实际非零扭转长 \(m>S^2A^{.043}\) 仍在同一补全里待估；未给该整带的符号协方差、原高左低 D 小格或冻结命题闭合。


[真旧缩放、AP 分数与准确角点复验](check_478_retained_r_nonzero_twist_short_m.py)。
