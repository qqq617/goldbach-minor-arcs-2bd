# #478 四异右单位 k：短原差值与长对偶 m 的所有右素数非单位

沿[保留外右素数](2026-12-16-478-live-h5-retained-r-marked-k.md)、[零扭转](2026-12-16-478-live-h5-retained-r-beta-voronoi-zero.md)和[非零扭转短带](2026-12-16-478-live-h5-retained-r-nonzero-twist-short-m.md) 的同一 AP 正比较、相同的原高左低 D 真小格，六原坐标闭框各 \(\pm5\cdot10^{-6}\)，全部已分离物理帽照旧。设 \(N,S,F,H\)，\(P_o=rr',Q=st,L=rr'st\)，四右素数互异且不整除 A。\(q_*=aL,\ a\mid(g,u)\) 是已合法外补和数字恢复后的层；\(a\) 不是真数字。只取已留下的 \(k\ne0,(k,L)=1\)，恢复 \(\beta_n\) 已允许非单位 n、但始终 \(n\ne0\)。本注先付一切短原 n dyad，然后在同一 \(h_{\rm tw}\ne0\) 对偶列付长 m 上 \((m,L)>1\) 的全部真标记。**不**给四异长对偶单位 m 的符号估计。

## 1. 先付 \(|n|\lesssim H S^2 A^{-.110}\) 的真实几何块

记 \(g\asymp G\ll F,\ |k|\asymp K\lesssim_*G S^2,\ |n|\asymp M\lesssim_*M_*=HS^2\)，\(K,M\gtrsim1\)。原新恢复数字帽 \(n=a_1r't-a_2rs\)，每个 n 至多一份，因为两解的差步长至少 \(S^2\)，而 \(H A^\epsilon\ll S^2\)。固定一个数字后，M 窗内另一数字区间 \(O(1+M/S^2)\)，故
\[
   \|\beta\|^2\ll_*\min\{M,H(1+M/S^2)\}.
\tag{1}
\]
没有对 n 加单位滤，也没有添 \(n=0\)（固定非零 n 的除数界在此必要）。

用 cd2ca22b 的原两尖点 Selberg：\(d\mid(Ak,n,C)\)，\(d_A=(d,A)\)，\(d_0=d/d_A\)，再一除数 \(v\mid A/d_A\)。由于 A,k 均是 L 单位，\(d,v\) 与 L 互素，下降层 \(aL/\gcd(a,dv)\)。该文 §4 的实际固定指标因子 \(\sqrt{(q',A')A'}/q'\ll\sqrt A/L\)；合并长度除下降层 \(\ll KM/(aL d_0)\)，因为 \(\gcd(a,dv)\le d_A d_0 v\)。不许在新数字恢复后用 \((n,L)=1\) 消掉 d 或缩短 β。

对 \(\alpha_k=\sum_{g\asymp G,a|g} c_g g^{-1} e_g(k\bar P_o)\) 沿 a595a68f §3 的既约分数大筛，\(\|\alpha_{d_0\bullet}\|^2\ll_*(K/d_0+G^2)/(aG)\)，允许 \(d_0\) 与 g 共因子。若 \(d_0\lesssim K/G^2\)，第二项由第一项支付，再对 d0 限制范数二列用 Cauchy：
\(\sum d_0^{-1/2}\|\beta_{d_A d_0\bullet}\|\ll_*\|\beta\|\)，由 n≠0 的除数级重数及调和和。若 \(d_0\gtrsim K/G^2\) 或 K 很短，此时 \(KM/(aLd_0)\ll_*G^2 M/(aL)\ll1\)（严格 \(2f+h+2\sigma<4\sigma\)）；只需 \(\|\alpha_{d_0\bullet}\|\ll_*\sqrt{K/d_0}/a\) 的真范围上界，再共用同一个 Cauchy。这样没有把 G² 间距误乘在所有 Selberg 除数上。

谱上界（除几何 NS 外因子）对 a 求和为
\[
 \ll_* Z^{-2\theta}\,\|\beta\|\sqrt{K/G}
         \left(\sqrt G+\sqrt{KM/L}\right)
\]
（补常数于 \(Z^{-2\theta}\)；\(\sum_{a\le G}a^{-1/2}\sqrt{1+KM/(aL)}\ll_*\sqrt G+\sqrt{KM/L}\)，以及大 d0 的调和和）。\(Z^2\asymp_{\log}(G/F)(K/(GS^2))(M/M_*)\)。小 K,G 两段皆吸收。对 \(S^2\lesssim M\le M_*A^{-\eta}\), \(\eta=.110\) 写 \(z=M/M_*\)，归一成本由两项控制：
\[
          \frac{HS^2}{N}\bigl(\sqrt F\,z^{1/2-\theta}
                             +\sqrt{FH}\,z^{1-\theta}\bigr).
\]
对 \(M\lesssim S^2\), 合并比中 M/S² 的因子有界；(1) 的小 n 交点 \(M\asymp H\) 是最坏，给 \(S^2 N^{-1}\sqrt{F H}\,S^{2\theta}\)。三个闭框最坏的 \(64\cdot 10^6\) 指数依次 \(-1659536,-438832,-1583070\)。故可先删除这些原 n dyad（保留 n=0 原本已不加入）。71ce1f6b 的 h0/连续及 a595a68f 短 m 付款本来允许任意这一原 n dyad 子集；先除本段后取它们的原补即可，不能把一个完整 dyad 的原谱估计误说成它的长 m 子谱估计。可用共同平滑分割 \(z\) 上的边界只损常数倍。

## 2. 长 m 中任何一个真右素数标记

保留 \(M\gtrsim M_*A^{-.110}\)，\(m\asymp T_1\gtrsim S^2 A^{.043}\)，且 \(h_{\rm tw}\ne0\)。原 p=rs，\(T=p q_*/M,\ R=p/H\)。同 a595a68f 的 \(h_{\rm tw}\) 截断 \(0<|h_{\rm tw}|\lesssim_* R\) 比 r、s 短固定幂，原扭转 \(e_p(\pm m\overline{a h_{\rm tw}})\)，prefactor \(HM/(p\sqrt{p q_*})\)。取一枚真实右素数 \(p_0\in\{r,r',s,t\}\) 整除 m，同时可要求按固定顺序确是第一枚整除 m 的右素数。第二列的额外 m 掩码只删整数，适用于以下所有 Parseval、Cauchy 和层内系数分解，四组于是精确互斥，不重复计算交集。

固定本原层 \(C_0\mid q_*\) 与两列旧缩放 \(d,d'\mid q_*/C_0\)。令 \(D=[d',p_0]\)、\(b=(D,p)\)。第二列真实支撑 \(D\mid m\)。若 \(b\ne p\)，倒数模 \(p/b\) 仍注入，同一相位帽的旧格二范数平方 \(\ll_* (T_1/D+p/b)R\)。若 \(b=p\)，无正交，直接 \(\ll_*(T_1/D)R^2\)；但 \(D\ge p\) 且 \(p_0R\ll p\)（真实 \(H>S\) 的固定余量），故它也有上界 \(O_*((T_1/p_0+p)R)\)。对任何 \(d'\)，统一
\[
       \|C_{D\bullet}\|\ll_* \sqrt{R T_1/S}+\sqrt{Rp}.
\tag{2}
\]
非空格边界的 \(+1\) 在 \(D\lesssim T_1\) 吸收，不假设 \(m/d'\) 在 p 上仍单位。额外乘任何由最小标记选出的 m 子集不会扩大此二范数。

* 若 \(p_0\mid C_0\)，级别 \(q_*=aL\) 的 \(p_0\)-次幂恰一次，d′ 不含它。本原平凡中央特征局部 \(\lambda(p_0^j)=\lambda(p_0)^j,\ |\lambda(p_0)|=p_0^{-1/2}\)。从第二列 \(m/d'\) 抽出 \(\lambda(p_0)\) 后输出指标长度少 p0；合并长度因子成为 \((1+K T_1/(q_*p_0))^{1/2}\)。该谱因子在原始表示上独立于旧基，毋须把旧向量当成 λ 本征向量。
* 若 \(p_0\nmid C_0\)，保留 C0/q*≤1/p0。a595a68f 的严格旧权恒等式
\[
 (C_0/q_*)^2 d'
   (1+\sqrt A/C_0)(1+K T_1/(C_0d'))
 \le (C_0/q_*+\sqrt A/q_*)(1+K T_1/q_*)
\]
直接给 \((S^{-1}+\sqrt A/L)^{1/2}\) 的额外旧层因子（而非全丢旧权）；不管 p0 是否已在 d′ 中。这里第一固定指标与 C0 互素是 71ce1f6b 的本原层坏素数明确分拆之后的固定 A 部分。原 AL 的旧矩阵仅用酉性。各支均适用 a595a68f 的 \(\sqrt d\|\alpha_{v\bullet}\|\le\sqrt{(a,A)K/(aG)}+\sqrt G\)；k,g 真 AP 条件没有重置。

## 3. 对偶短端权、a 求和、长非单位真预算

记 \(\sigma=\log_A S,\ \nu=\log_A N\)，\(r_0=2\sigma-h=\log_A R\)，\(\theta=7/64\)，\(\delta=.043\)，\(\eta=.110\)。对新 p0 取 \(D_{\rm red}=S,\ \mathfrak l=\sigma/2\)；对旧 p0 取 \(D_{\rm red}=1,\ \mathfrak l=\min(\sigma,4\sigma-.5)/2\)。参数平方根因子至多 \(1+\sqrt{K T_1/(q_*D_{\rm red})}\)，旧/新另省 \(A^{-\mathfrak l}\)。把 (2) 两项与这一 \(1+\sqrt{\cdot}\) 展开，不能同时取小 T1 的异常谱代价与大 T1 的长度税的最大值。

1. 对 \(\sqrt{R T_1/S}\) 的两项，\((T/T_1)^\theta\) 可与 \(T_1^{1/2}\) 或 \(T_1\) 合并，均在 \(T_1\asymp T\) 最大（长尾以任意次衰减）。乘 Voronoi prefactor 后是 \(H z^{1/2}/\sqrt S\)。不含产品项时原 Bessel \(z^{-\theta}\) 付无损，含产品项时 \(\sqrt{K T/(q_*D_{\rm red})}\lesssim_* (F R/(zD_{\rm red}))^{1/2}\)，正好余额 \(z^{-\theta}\le A^{\eta\theta}\)。此路 prefactor 不再含 \(a^{-1/2}\)，须用 \(\sum_{a\le G}\sqrt{(a,A)/a}\ll_*\sqrt G\)，故 α 总主范数 \(\sqrt K\)，**确实把所需的 \(\sqrt F\) 保留**。两指数基线 \(h+\tfrac32\sigma+\tfrac12 f-\nu-\mathfrak l\)，第二项另加 \((f+r_0-\log_A D_{\rm red})/2+\eta\theta\)。
2. 对 \(\sqrt{Rp}\)×产品项，\(T_1^{1/2-\theta}\) 同样在 T 最大。乘 prefactor 后是 \(H^{3/2} z/(S\sqrt a)\)，再乘产品和原 z 异常没有小 M 损失。现在 \(\sum_{a\le G}\sqrt{(a,A)}/a\ll_*\!1\)，α 主范数 \(\sqrt{K/G}\)。指数 \(\tfrac32 h+\sigma-\nu-\mathfrak l+(f+r_0-\log_A D_{\rm red})/2\)。
3. 对 \(\sqrt{Rp}\)×常数项，长 m 下限允许取异常因子 \((aR A^{-\delta}/z)^\theta\)，再用 \(\sum_{a\le G}a^{\theta-1}\sqrt{(a,A)}\ll_* G^\theta\)，以及 \(z^{1-2\theta}\lesssim_*\!1\)。指数 \(\tfrac32 h+\sigma-\nu-\mathfrak l+\theta(f+r_0-\delta)\)。

所有 a 和皆按 A 的除数拆分，不能抹去旧提升的 \(d_A\)。α 的 G² 误差用它的 \(\sqrt G\) 上界，a 求和相对于 full‑K 主上界额外至多 \(G/S\)；若取最小 K dyad 的异常代价再乘 \((GS^2)^\theta\)，最坏指数仍负（\((1+\theta)f-(1-2\theta)\sigma\le-.084\)）。小 G 由正幂吸收；原和中四标签数 \(O(S^4)\)，几何因子 NS，归一 \(N^2 S^4\)，以上全按这份来源。闭框角点中最危险为**旧缺 p0 的第一类产品项**，\(64\cdot10^6\) 最大指数 \(-151088\)（约 -.002361）。附检验也核四类分段和两种层情形。故删除所有 \((m,L)>1\) 的长 m。还要证明的是同一原修正中的 \(h_{\rm tw}\ne0,\ |m|>S^2A^{.043},\ (m,L)=1\) 的四异有号协方差；没有说它已被一般谱二范数所控。


[短原差值、旧缩放、真标记及有理角点复验](check_478_retained_r_long_m_nonunit.py)。
