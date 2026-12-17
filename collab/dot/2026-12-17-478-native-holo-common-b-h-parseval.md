# #478 共同 B：有 r/s 局部导子的有效阶延长到 .518000

续 [同一低本原阶](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6c8f2c5b) 的双中性中心 \(I_rI_s E_{r'}E_t\) 和完全相同全窗低次数 subtraction、同一 \(D\mid A\) 截断及好 \(b\) 图。保留 \(0<|\nu|\)、\(q=M/(\nu,M)\)、\(\mathcal X\le1\)、\((A,b)=(b,rs)=1\)、\(|b|\mu_0\gtrsim A\)，其中 \(M=|b|rs,\ \mu_0=B_0rs/Y\) 仍是该笔记的新整数 \(j_0,B\) Fourier 尺度。这里把 \(q_s=(q,rs)>1\) 的截止提高到 \(q\le A^{.518000}\)；既不假定原数字帽在零消失，也不处理 \(q_s=1\) 的一般高阶。只估该完全相同的新有号几何分解，不把其它已付薄带视为相容掩码。

## 1. 回原数字 Poisson，再在实际 n 积分中保留 h

给定真实 \(p=rs,p'=r't,L=pp'\)。暂记原有号 raw 列的变量为 \(n_{\rm raw}\)，取原数字
\(n_{\rm raw}=a_1p'-a_2p\)。
在原合法实模式里，两数字帽可取 \(\psi_1(a_1/H)\overline{\psi_2(a_2/H)}\)，另可含原平滑 raw dyad 或其它与 h 无关的系数。以
\[
 F_{n_{\rm raw}}(v)=\psi_1(v)\,
       \overline{\psi_2((H v p'-n_{\rm raw})/(Hp))}
\]
记实际 Fourier 帽。保持已经原样恢复的 \(n_{\rm raw}\ne0\)（不恢复两个原零数字），\(a_1\equiv n_{\rm raw}\overline {p'}\pmod p\) 的真 Poisson 给
\[
 \frac Hp\sum_{h\in\mathbb Z}
 e_p(h n_{\rm raw}\overline{p'})\,\widehat F_{n_{\rm raw}}(Hh/p).
\tag{1}
\]
每个原允许的平滑模式同式；若数字帽不先分离，\(F\) 也可直接取其沿上述真直线的限制。固定 \(r,r',s,t\)、同一个真实 raw 尺度和 \(n_{\rm raw}\) 时，\(F_{n_{\rm raw}}\) 与 \(b,\nu,B\) 无关。原 \(|h|\ll_*R=p/H<S\) 的非零单位支是上游真实 β；保留真实原 h 帽（也可保留上游 Schwartz 截尾），不加入旧 \(h=0\) 项。该原帽的上端与图中 \(\nu,b\) 无关。

在 [原零扭转、恢复和尖点归一](2026-12-16-478-live-h5-retained-r-beta-voronoi-zero.md) 及 [真全纯重 Petersson](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0a47b0d4) 的同一单位 h 扭转，Voronoi 把 \(e_p(h n_{\rm raw}\bar p')\) 换成 \(e_p(-m\bar h)\)（同时反射负指数支时可一致取 \(h\mapsto-h\)），附加真 \(W_{p'}\)、外因子与 Bessel 均不依赖 h；连续 raw 积分内仍是 \(\widehat F_{n_{\rm raw}}(Hh/p)\)。先把真实 raw 积分及原 \(u\) 实积分留在外面，再对固定这些实变量及真实四标签操作重 Petersson 和 \(k,m\) 的双 Poisson。可先做原 Schartz 尾/有限权切，余下所有交换在有限和和紧平滑积分中成立。因这些积分是线性的，既无需把复 h 帽变为正系数，也不用假定 h/B 的两份模式独立。原 \(k,m\) 实帽的 B 导数计数与前注相同：终端 Bessel 小几何提供 \(\mathcal X^2\)，原 Bessel 与 Voronoi Bessel 只保留原预算的 \(\mathsf Z\) 与 \(O_*(1)\) 权。若仍使用原有限 Mellin 模，在固定 \(u,n_{\rm raw},r,r',s,t\) 后它们只乘进两个共同实列；没有依赖 h 的另一个不等价剪裁。两支 \(\epsilon\)、h 的反射在以下保号或更换 \(\eta\mapsto-\eta\) 即可。

令 \(p=rs\)，在前注的恒等式 \(xj_*\equiv-A\bmod M\) 中
\(j_*=j_0+\epsilon b\overline h_p,\ x=B-gb\tau\)。
因此真正 \(j_0\)-Poisson 相位分得
\[
 e_M(-A\nu\bar x)\; e_p(-\epsilon\,\operatorname{sgn}(b)\nu\overline h_p).
\tag{2}
\]
第一项及 \(x\) 的单位条件与 h 无关；第二项正由整数位移提出，远非把两个物理局部单位当成彼此平均。即使 \(q_s=rs\) 也保持这条同一 \(h\) 求和。

## 2. 两个真实整数合并后才对 h 应用 Parseval

固定 \(r,r',s,t,g,D,u,n_{\rm raw}\) 与前注的同一个 B 实 dyad、一个 \(|b|\asymp U\) dyad 及 b 符号。四个 prime 权可先不分离。因为 \((b,rs)=1\)，写 \(q=q_b q_s\)，其中 \(q_b\mid |b|\)，\(q_s\in\{r,s,rs\}\)。再写 \(|b|=q_b d,\ \nu=d(p/q_s)\nu_0,\ (\nu_0,q)=1\)。这一同余表示对真 q 精确且唯一，\(\nu_0\ne0\)。式 (2) 的真实 h 和变成
\[
 {\cal H}(\eta)=\sum_{h \ {\rm true\ unit}}
      \widehat F_{n_{\rm raw}}(Hh/p)\, e_{q_s}(\eta\bar h),\qquad
 \eta=-\epsilon\operatorname{sgn}(b)d\nu_0 .
\tag{3}
\]
取共同 h 变量在原尺度 \(R_p=p/H\)（和可任意固定小幂的已付尾）。真 h 帽的加权平方和 \(O_*(R_p)\)；在模 \(q_s\ge \min(r,s)\) 的同一类至多常数重数或同样的 Schwartz 质量。故对完整 \(\eta\bmod q_s\)，原 h 逆元置换给
\[
 \sum_{\eta\bmod q_s}|{\cal H}(\eta)|^2\ll_*q_s R_p.
\tag{4}
\]
模 \(q_s\) 的 h 单位是真门的推论，而非把其它 \((h,p)>1\) 项加入。先固定四素数和 literal raw 积分再用 (4)：即使 \(\widehat F\) 随 \(p'\) 或实模式变化，也不影响同一个 \(b,\nu\) 批次中它严格固定。

前注 B 非零 Fourier 总误差，对固定 \(b,\nu,r',t\) 是 \(\sqrt q(1+|\nu|J_0/M)^{-C}\) 乘上述 (3)，其中 \(J_0=|b|\mu_0/B_0\)；任何 \(b,\nu\) 依赖的实 Jacobian、\(\lambda(B)\) 或 B 逆元相位已在逐项非零模绝对界中，被界的是它而不是 h 帽。将 \(q_b\) 先定一个值，\(q_s\) 已固定，从该 Fourier Schwartz 权取倍段 \(V\ge1\) 上界
\[
 0<|\nu_0|\ll V q/J_0,\qquad d\asymp U/q_b .
\]
若区间很短，非零整数数仍 \(\ll Vq/J_0\)，不存在额外原点。并且
\[
 0<|\eta|\ll (U/q_b)\,V(q/J_0)= V q_s B_0/\mu_0 = V q_s Y/p .
\tag{5}
\]
\(Y/p\gtrsim_*A^{.144000}\)；这一真实乘积范围长于 \(q_s\)，不是在短 \(\nu_0\) 区间盲套完整 Parseval。每个非零整数 \(\eta\) 只有除数级 \((d,\nu_0)\)，\((\nu_0,q)=1\)、实际余数和 AP 筛在非负上界里可再放宽。由 (4) 分完整模 \(q_s\) 周期并 Cauchy，
\[
 \sum_{d,\nu_0}|{\cal H}(\eta)|
 \ll_* (Vq_sY/p)\sqrt{R_p}.
\tag{6}
\]
负 \(\nu_0\) 与正 \(\nu_0\) 可同算；长的 Schwartz \(V\) 尾由前注的固定阶反复积分分部付。在基项原有的有限 poly 范围外用足够阶尾，不对 \(\eta=0\) 调用除数界。

用现在的一个 \(q_b\asymp Q_b\) dyad，先按上式对每个真 \(q_b\) 求 \(d,\nu_0\)。原 \(J_0/M\asymp (\mu_0/B_0)/p\) 与 b dyad 无关，乘 \(\sqrt q\)，对 \(q_b\) 至多 \(O(Q_b)\) 种：
\[
 \frac{\mu_0}{B_0 p}\,\sqrt{Q_bq_s}\,
       Q_b\,\frac{q_s B_0}{\mu_0}\sqrt{R_p}
 \ll_*\frac{(Q_bq_s)^{3/2}}p\sqrt{R_p}.
\tag{7}
\]
这是真 \(b=q_b d\) 的密度抵消，未在已经逐 b 算全除数以后再重复算一次整个 \(q_b\) 区间。各固定 b,\(\nu\) 的零 B Fourier 主项则不需要 (4)；直接用 \(|{\cal H}|\ll_*R_p\)，原相同两符号密度差和 p∣b 的强制均值已经给全 q 通用的 \(\mathcal X^2 B_0/(A S^2)\) 小界。特别 p∣b 时仍在逐 q,B 界中先置 active 为零；(7) 只是在非零模统一绝对界下对其它正和放宽，不要求被动素数在 q 上可逆。同样，\(D,d\) 额外单位包含排除可逐 b 多损除数级，再作 (6)；\(d\) 在那些包含排除式中是另一记号，不是此节的 \(|b|/q_b\)。

## 3. 真门槛与适用范围

只在 (7) 以后合 \(r',t\) 的 \(O(S^2)\) 标签、\(r,s\) 的 \(O(S^2)\) 标签、\(g\) 的原 \(1/g\) 和共同实帽。因 \(p\asymp S^2\)，结果在 \(\sqrt{KY/A}\mathcal X^2\) 前为
\(O_*(S^2 q^{3/2}\sqrt R)\)，不是原逐 h 的 \(O_*(S^2 q^{3/2}R)\)。固定 \(\nu=0\) 已由前注单独付款，本篇所有 divisor/Cauchy 均不用它。按同一保真的尺度 \(R A\sqrt{KY/A}\) 后，新的相对损失是
\[
 O_*\!\left(\mathcal X^2\,\frac{S^2 q^{3/2}}{A\sqrt R}\right).
\]
在 \(q\le A^{.518000},\,\mathcal X\le1\) 下，独立角检查给 \(2\sigma+1.5(.518)-1-\iota/2\le-.0012665\)，\(\iota=2\sigma-h_0\)。前注的 \(D\) 小除数、多倍段、归一化真积分、已付原几何位置均使用同样尺度。

因此这是同一共同 B 图中**全部三种真 \(q_s=r,s,rs\)** 的实际延长。\(q_s=1\) 时 (3) 为常数 h 和，(4) 不给这一步均方根。普通 \(q>A^{.518000}\)、其它 \((A,b),(b,rs)\)/实帽图和冻结命题均仍开。

复算：独立 64 角的两倍百万分子实际最大为 −2543，即 −.0012715；正文较保守的 −.0012665 亦有效。相位/除数有限复算见配套检查。

[Exact h phase, product fibres and corner audit](check_478_native_holo_common_b_h_parseval.py).
