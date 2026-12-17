# #478 真全纯顶带：重做 Petersson 后的严格大几何参数分量

沿 [强左比较](2026-12-17-478-retained-r-strong-left-poisson.md) 的同一 #478(4) 六坐标格，不拆原 AP 导子。原 \(L=rr'st\) 四个不同真右素数、\(p=rs,\ p'=r't,\ P_o=rr'\)，所有这些素数与 A 互素。下文只涉及原**全纯偶权，含权二**。先在同一原和中按 [全 AP 短 m](2026-12-16-478-retained-r-holomorphic-all-ap-144.md) 和 [全 AP 真 K](2026-12-17-478-retained-r-all-ap-small-k.md) 去掉已付原物理 dyad。同一原剩余全纯项再重做 Petersson。在新几何参数 \(\mathcal X\ge A^\delta\) 的任意固定 \(\delta>0\) 区域得固定幂余量；这是**重新展开的几何分量**，并非原正 W 的子域，也不估切换后 \(\mathcal X\lesssim A^\delta\) 的过渡或小参数。原 Maaß、别的 #478 与冻结命题均不在本注。

## 1. 同一原真谱先复原单位轴，再得到完整不同尖点的 Petersson

原真实剩余满足
\[
 Y\gtrsim_* S^2 A^{.144000},\qquad Y\lesssim_*T=S^4/(Hz),\qquad
 0\le \zeta+(f-g_*)/2+\Delta_K\le .003200+o(1),
\]
\(z=M/(HS^2),\ \zeta=-\log_A z,\ g_*=\log_A G,\ \Delta_K=\log_A(GS^2/K)\)，三项皆非负至固定倍或任意小幂。\(f=\log_A F,\ \sigma=\log_A S,\ h_0=\log_A H,\ r_0=2\sigma-h_0,\ R=S^2/H\)。\(G\) 已在真强左样本付小端；此处高 K/raw 条件也直接给 \(K\gg G^2 S^\epsilon\)、\(K/S\gg G^2 S^\epsilon\)。

原两位差分 Poisson 的非零扭转 \(h\) 满足 \(0<|h|\ll_*R<S\)。截尾余量由 \(h_0-\sigma\ge .000442\)，固定稍小幂可以从整个真实 Schwartz 帽移出；不是改变主级支撑。原几何 \(W_{st}\) 成对的谱式及其 Voronoi 归一见 [真零扭转与两符号归一](2026-12-16-478-live-h5-retained-r-beta-voronoi-zero.md) 和 [#283](../codex/283-voronoi-on-the-difference-of-two-frequencies.md)。原 \(e_p(h n\bar p')\) 的精确正合 Voronoi \(W_{p'}\) 导子 \(p^2p'=pL\)，对偶相位为 \(e_p(-m\overline{h\bar p'p'})=e_p(-m\bar h)\)，负号可改 h 的有号支集。故新谱第二尖点为 \(W_{Q_1}=W_{st}W_{p'}\)，\(Q_1=r's\)。全纯原 \(k,n\) 整体负号的一支将两个指数反射到正整数 \(k,m>0\)，保留 \(\epsilon=\pm1\) 在真实 \(e_g(\epsilon k\bar P_o)\) 上；h 的确切反射各自作帽，绝不把两个原帽设成相同。原 L-new 的 \(W_{Q_1}\) 是真正本征作用。

对同一真 L-new 可恢复纯 β 相位、再恢复原 k/m 的所有右非单位，误差各有固定幂余量，具体如下。所有此处范数按原四真标签，不能挪到新 C 的几何切分来证明。
* 真单位 m 上两个单位均值投影由 \(e_\ell(m\bar h)\) 加 \(1/(\ell-1)\)，\(\ell=r,s\)，相位常单位不影响。h 的固定权有界，非零且每个小模 \(\ell\) 的逆元至多常数重数。漏一个相位的第二列范数至多 \(O_*(\sqrt{Y R}/S)\)，两相位全漏至多 \(O_*(\sqrt Y R/S^2)\)。用原 Deligne/真谱 H 每层 Cauchy，已付原总预算。这是恢复完整相位的绝对误差，不假称中心平均等于零。
* 原 k 右非单位用一个最先标记真素数 \(e\mid k\)，保留其它任意删减。真 \(L\)-new 有 \(\lambda_f(e k')=\lambda_f(e)\lambda_f(k')\) 与 \(|\lambda_f(e)|=e^{-1/2}\)；\(e\nmid A\)。原 \(\alpha_{e\bullet}\) 的 additive spacing（[全 AP 真 K §1](2026-12-17-478-retained-r-all-ap-small-k.md)）给 \(\ll_*\sqrt{K/(eG)}+\sqrt G\)。原 Hecke 固定 A 反演不加层长成本（原真全纯用 Deligne）；原 \(K/e\gg G^2\)，得固定幂。原 m 右非单位同样按最先标记，\(P=p/(p,e)\)，h 相位完整二范数 \(\|\beta_{e\bullet}\|^2\ll_*(Y/e+P)R\)（若 \(P=S\) 则 h 倍段短于 P，若 \(P=p\) 更短），再乘 \(e^{-1/2}\)。真 top 参数给 \(\sqrt{Y/e+S^2}/(\sqrt e\,\sqrt Y)\ll_*S^{-1+o(1)} A^{.002}\)，已足。k/m 两个恢复依次做，另一列的全表均仍满足原二范数；交集不是用未证有号小项相减。

这使 re-Petersson 输入为**完整的整数 k,m dyad**与真实相位，原 \(g\sim G\) 权为 \(1/g\) 乘已分离 smooth 模式；除今次物理整轴恢复外不换原符号权。用完整 level L 的 Petersson，再扣其**辅助旧源**，不是原 n 保留右表中旧源的形式替换。任意真 proper \(C_0\mid L\) 的 lift \(d_1,e_1\mid L/C_0\) 各给 \((C_0/L)\sqrt{d_1 e_1}\)（平方自由正规化/旧 Gram、Cauchy 谐权、真实 \(W_{Q_1}\) 酉，见同一 [真旧源基础](2026-12-16-478-live-h5-retained-r-beta-voronoi-zero.md) §3）。\((A,L)=1\) 使第一旧和只取 \(d_1\mid k\)。原 Deligne 与层外 Hecke 外提 \(A\) 后用 H：第一 \(\sqrt{d_1}\|\alpha_{d_1\bullet}\|\ll_*\sqrt K\)（点态即可），第二
\[
 \sqrt{e_1}\|\beta_{e_1\bullet}\|
 \ll_* \sqrt{YR}\,
       \sqrt{1+e_1 P/Y}\sqrt{1+R/P},
 \qquad P=p/(p,e_1).
\]
此为按 h 逆元碰撞后加完整周期；\(P=1\) 时非空 \(e_1\ll Y\) 得至多 \(\sqrt R\)，\(P>1\) 时 \(P\ge S,\ e_1 P\le L\)。两条谱 H 因子用 \((1+K/C_0)^{1/2}(1+Y/C_0)^{1/2}\) 的保守未缩上端。故相对原每标签不投影 \(\sqrt{K/G}\sqrt{YR}\)，辅助旧源指数最多 \(-113021/(2\cdot10^6)\)（checker）。不存在把新增非单位老格假作 d=e=1；完整不同尖点无 Petersson δ 对角。

## 2. 全几何大参数：正负相位和原双 Poisson 尺度

对各有限原权高块 \(\kappa\le A^{o(1)}\)，原真实模式的指数权不依赖这里的几何 x。套 [Petersson / Kuznetsov 同号尖点](https://arxiv.org/html/2404.04239#S3.SS3) 和原 \(W_{Q}\) 矩阵核算换 \(Q=Q_1\)，新的广义模为 \(\sqrt{Q_1}C\)，\(rt\mid C,\ (C,Q_1)=1\)。核 \(S(Ak\bar Q_1,m;C)\)，几何因子同归一常数 \(1/(\sqrt{Q_1}C)\)，Bessel 为 \(J_{\kappa-1}(4\pi\sqrt{Akm/Q_1}/C)\)。所有锐 dyad 以原 smooth 分割实现。固定真 r,r′,s,t,g,h，开 \(x\bmod C\) 的单位和，作 k,m 双 Poisson。令 \(B=C/r\)（真 \(t\mid B\)）。按可能重标 h 符号，Poisson 频率为 \(\lambda/(Cg),\mu/(Cs)\)，整数满足
\[
 \lambda\equiv g A\overline{Q_1}x+\epsilon C\overline{P_o}\pmod {Cg},
 \qquad
 \mu\equiv s\bar x+B\bar h\pmod {Cs}.
 \tag{1}
\]
两个 CRT 累加式对 \((C,g)>1\) 仍真；逆元分别在原 \(C,g,p\) 中定义。反过来 \((\mu,C)\) 不必为一，但给定 \(\mu,h,B,C\)，因 \((s,C)=1\)，(1) 第二式模 C 唯一确定 \(x\) 或无解。此处不为 g 或 A 中与 C 共享的素数多收 x。

令
\[
 \mathcal X=\frac{\sqrt{A K Y/Q_1}}C,\quad
 L_\lambda=g\sqrt{AY/(KQ_1)},\quad L_\mu=s\sqrt{AK/(YQ_1)} .
\]
在 \(\mathcal X\ge A^\delta\) 用标准大参量 J 展开及误差界（[DLMF §10.17](https://dlmf.nist.gov/10.17)，先取原权截断小于 δ 的定幂），有两支 \(O(\mathcal X^{-1/2})e(\pm 2\mathcal X\sqrt{uv})\) 符号振幅（\(u=k/K,v=m/Y\) 在固定正紧区间；高阶展开与余项可任意幂）。原真实实帽可在原合法模式内合并到 smooth 有界两维帽；取足量有限导数，所有 \(*\) 小幂可选远小于 δ 与下文指数余量。双 Poisson 两个归一对偶参数 \(A_1=\lambda K/(Cg)\), \(A_2=\mu Y/(Cs)\)。换 \(R_a=\sqrt{uv}\), \(T_a=\sqrt{u/v}\)，相位变 \(R_a(\pm2\mathcal X-A_1 T_a-A_2/T_a)\)。若 \(|A_1|,|A_2|\not\asymp\mathcal X\) 或符号不配，原二维梯度或 ratio 梯度分部积分可任意去尾。匹配支在 ratio 方向的非退化临界为 \(T_a=\sqrt{A_2/A_1}\)，二阶规模 \(\mathcal X\)；照一维 stationary phase 展到任意阶，系数对紧的径向变量各固定阶导数 \(O_*(\mathcal X^{-1/2})\)，无界外临界用原光滑帽零延拓。径向相位准确线性，斜率 \(\pm2\mathcal X-\operatorname{sgn}(A_1)2\sqrt{A_1 A_2}\)。由径向分部积分，除任意小幂扩的窗口 \(|\sqrt{A_1 A_2}-\mathcal X|\ll_*1\) 外任意衰减；留下每项积分 \(\ll_* K Y/\mathcal X\)。原 C 及频率尺度全为多项式，先在任意次分部积分后把无限远 Schwartz 尾加完，不以硬截止丢项。两支同时得到
\[
 |\lambda|\asymp L_\lambda,\quad|\mu|\asymp L_\mu,\quad
 |r'\lambda\mu-Ag|\ll_* Ag/\mathcal X .
 \tag{2}
\]
J 的两个符号选不同频率象限，但 \(\lambda\mu>0\) 相同；原负 k 的 \(\epsilon\) 不出现在 (2) 的正积。最后乘 Petersson 的 \(1/(\sqrt{Q_1}C)\) 后每个 Poisson 项绝对 \(\ll_*\sqrt{K Y/A}\)：一重比例 stationary 的 \(\mathcal X^{-1/2}\) 和原 J 的另一个 \(\mathcal X^{-1/2}\) 各用一次，没有额外把 \(\mathcal X^{-1}\) 计第二遍。

## 3. 保留 g 与两个真右因子的共同整数锁

从 (1) 模 \(B,C,g\) 分别得到
\[
 r'\lambda\mu-Ag=BJ,\qquad B\equiv\epsilon r'\lambda\pmod g,\qquad
 r\mid Jh-r'\lambda,\quad s\mid h\mu-B.
 \tag{3}
\]
具体，模 C 乘首式的 \(g A\bar Q_1 x\) 与次式，差 \(r'\lambda\mu-Ag\equiv B g A\bar s\, x\bar h\pmod C\)；因 \(C=rB\)，可整除 B 得 r 的式（不能除模 r 的 B），且 J≠0，因 r 不除所余单位。s 的式来自第二式模 s。对非零大几何频率，固定 \(B,J,r',\lambda,\mu\) 后遍历 \(0<|h|\ll_*R\)，两个 prime carrier 均非零：若 \(Jh=r'\lambda\)，则 \(J(h\mu-B)=Ag\)，故 \(r'\nmid J\) 且 \(r'\mid h\)，矛盾；若 \(h\mu=B\)，则 \(\mu(r'\lambda-hJ)=Ag\)，而真 \(t\mid B\) 且 \(t\nmid Ag\)，故 \(t\mid h\)，亦矛盾。每个 h 的 r,s 及 \(t\mid B\) 都只有绝对常数个同尺度大素因子（所有整数受固定幂罩）；不逐独立估 r/s 整体。C=rB 确定，不再增加模数重数。

令 \(d_0=(B,g)=(\lambda,g),\ g'=g/d_0,\ B'=B/d_0,\ \lambda'=\lambda/d_0\)。由 (3) 和 \((B',g')=1\) 得 \(J\equiv\epsilon\mu\bmod g'\)。写两个真整数
\[
 B'=\epsilon r'\lambda'+g' b,\qquad J=\epsilon\mu+g' j .
\]
精确得
\[
 bJ=-A-\epsilon r'\lambda' j,\qquad
      \epsilon r'\lambda' j\equiv-A\bmod |b| .
 \tag{4}
\]
\(b\ne0\) 因 \(r'\nmid B\)；右边首式非零由 \(r'\nmid A\)。因双 Poisson 的大 \(\mathcal X\) 及 \(K\lesssim_*GS^2\)，固定真实 dyad C（各右比值最多常数）时 \(B=C/r\ll C/S\) 较 \(r'L_\lambda\) 小 \(\ll_*\mathcal X^{-1}\)。故 \(B_*:=r' L_\lambda/G\) 控 \(|b|\asymp B_*\)。由 (2) 得到 J 的近顶上端；原近顶条件允许其中比例达 \(A^{.0032}\)，**须保留该比例**。具体由 \(J=(r'\lambda\mu-Ag)/B\) 得
\[
 |J|\ll_* L_\mu\,\frac{g\,r\,r'}{K},\qquad
 |j|\ll_*\frac{L_\mu d_0}{G}\,\max(1,GS^2/K).
 \tag{5}
\]
固定 b，\(B'\) 的正 dyad 区间约束 \(\lambda'\) 在个别长度
\[
 L_1\ll_* \frac{C}{S d_0 r'}\ll_*
       \frac{L_\lambda}{d_0\mathcal X}\frac K{G S^2}.
 \tag{6}
\]
帽 dyad 支持的真实 r 可变，但取整个 \(r\asymp S\) 只宽常数；没有另选同余模。设 \(L_2\) 为 (5) 的右端，则 \(L_1 L_2\ll_* A/(S\mathcal X)\)，因为 \(L_\lambda L_\mu/G\asymp A/S\) 且两真实补偿比例乘积有界。只在 (6) 未去掉 \(K/(G S^2)\) 后可用这一预算；若分别把 (5) 当无代价，会在低 K 边界错估。

对每个固定 \(g,r',d_0,b\)，用不完全模双曲线数 (4)。为处理 \((A,b)>1\) 真层，细分 \(\delta_1=(\lambda',b)\), \(\delta_2=(A/\delta_1,b/\delta_1)\)，两者乘积整除 \(A\) 与 b，\(r'\nmid b\) 在有解时自动。写 \(\lambda'=\delta_1 x_1,\ j=\delta_2 y_1,\ q=|b|/(\delta_1\delta_2)\)，模 q 成单位双曲线 \(x_1 y_1\equiv-\epsilon A/(\delta_1\delta_2)\overline{r'}\)。留 x_1 在原余单位条件只会缩绝对数。长于 q 的整周期先计，未完区间作固定有限傅立叶完备化 + Weil 得
\[
 \ll_*\frac{(L_1+\delta_1)(L_2+\delta_2)}{|b|}
                  +\sqrt{|b|/(\delta_1\delta_2)} .
\]
q=1 直接计；其余完成后零频主项为 \(\varphi(q)/q^2\) 倍区间长度积，非零频由 \(\sum_{d\mid q}\sqrt d\) 的带倒频权和付 \(O_*(\sqrt q)\)。对 \(b\asymp B_*\) 且 \(\delta_1\delta_2\mid b\) 和后只需 \(L_1 L_2+L_1+L_2+1+B_*^{3/2}\)；所有原 \(\delta_1,\delta_2\mid A\) 和 \(d_0\mid g\) 只丢除数级，长度上端按每支固定。对 \(\lambda',j,b\)，(4) 定 J，从而定 \(\mu\)，并定 B。没有假定两真实 prime carrier 独立。一次合计 g,r′ 固定后计数
\[
 \ll_* \frac{A}{S\mathcal X}+B_*^{3/2}
\]
（在真实近顶格 \(L_1+L_2+1\ll_*B_*^{3/2}\)，见 exact checker）。 
   
## 4. 归一完全对消，只对大几何有幂余量

记 \(\varkappa=\log_A K,\ Y_{\log}=\log_A Y\)。\(B_*\asymp\sqrt{AY/K}\)。近顶有
\[
 Y_{\log}-\varkappa\le r_0-f+.006400+o(1),
\]
因为 \(Y\le S^2A^{r_0+\zeta}\)，\(\varkappa=g_*+2\sigma-\Delta_K\)，原三非负条件给 \((f-g_*)+\zeta+\Delta_K\le .006400+o(1)\)。原 64 独立角得
\[
 \max\left(\tfrac34(1+r_0-f+.006400)-(1-\sigma)\right)
      =-\frac{33204}{4\cdot10^6}.
\]
所以 \(B_*^{3/2}\ll_* (A/S) A^{-.008301}\)。乘 \(\sum_{g\sim G}1/g\ll1,\ S\) 个 r′、\(R\) 个 h、每项 \(\sqrt{KY/A}\) 及已经吸收的真实 prime 重数，整个大几何 dyad 的谱和相对原真正范数标尺 \(S^4\sqrt{K/G}\sqrt{Y R}\) 至多
\[
      O_*\left(\frac{\sqrt{A G R}}{S^4}(\mathcal X^{-1}+A^{-.008301})\right).
\]
原全纯最弱权二，在同一真实 \(K,Y\) 块的谱标尺换成 \(N^2S^4\) 时因子为 \(O_*(HS^2/N\cdot z\sqrt{G/F}\cdot K/(G S^2))\)，即 [全 AP 真 K 式 (4)](2026-12-17-478-retained-r-all-ap-small-k.md) 的同一真实前 arch。可用原全纯 Voronoi 的 \(w=\epsilon\) 线，Gamma 商分子在权二也无极点；原后 \((Y/T)^{1/2-\epsilon}\) 只≤小幂，不给任意单独大端留数付假尾。这里 \(R=S^2/H,\ A F H=N^2S^2\) 的真实尺度归一使两个因子相乘正好为 \(zK/(F S^2)\ll_*1\) 乘括号。故 \(\mathcal X\ge A^\delta\) 的整个合计得 \(A^{-\min(\delta,.008301)+o(1)}\)（原 smooth 帽及有限 dyad 取严格幂余量），再加 §1 完全独立的旧/轴付款。对 \(\mathcal X\asymp1\) 即使把大参数主式形式推到交界，\(\mathcal X^{-1}\) 不给幂；真实小几何也不能套这里的 stationary phase。未给整条全纯顶谱或整个 #478 下结论。

[Exact carrier, old-level and corner checks](check_478_native_holo_repetersson_large_geometry.py).
