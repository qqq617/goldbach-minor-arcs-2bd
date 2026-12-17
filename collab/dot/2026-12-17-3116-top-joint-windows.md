# 31.16 真顶有号表：共享素数、短外移位与第一盒真实逆频
上游 [#588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)，本方[上一批已核范围](2026-12-17-3116-sparse-physical-spectra.md)。

- **真二素。** 另一完整正比较的实际倒数区间保留原权与非单位门。整 \(b=0\)、\(r\mid b\)、\(u\mid b\) 轴各自已付。在同一高斯短输出的正平方内，所有至少共享一枚内素的有号交项已付（安全余量 .021）；四枚全异的真顶部已在实频差与外素 u 局部差的联合窗内获得负幂，例如实差 \(A^{-.390}\) 且局部差 \(A^{.210}\)（安全余量 .0090）；一般远交叉仍开。
- **真三素。** 完整正平方扩外整数轴后，Fejér 同外轴对角已付，只需真实短移位交叉。两份都是原顶频时，实频差 \(|\lambda-\lambda'|\le A^{-.871}\) 或（在真实素数 \(u\) 比较中）模 \(u\) 频差 \(|\mu-\mu'|_u\le A^{.2675}\) 已有负幂；再保留原真外素 r、只移外 b 的实际 Fejér 比较中，两条旧窗重新成立；实差和模 u 都远时，联合模 ur 的差 ≤ A^.3255 仍有负幂。三道轴都远的原有号项未证。
- **第一盒。** 只在原单 \(y\) 双本原真正单位子项的小径向倍段内，整数商延至 \(|k/p|\le A^{.176}\)；同一对真实右帽的模 \(s\) 短逆频 \(\|b(\ell n_0+\ell'm_0)\|_s\le A^{.012}\) 另对所有真实商支付。远逆频且更长的单位商仍开；先对未截径向的双本原配对付两处 \(w\) 局部碰撞，再在真单位核上重作径向、均值和小商估计；没有把有号截断塞回旧正平方。另一原物理同 \(y\) 正比较，真双系数均被 \(p\) 整除的整支已付；两系数在模 \(p\) 都非零时，原本原方向 \(Z\le A^{.149}\) 的整支也已付。两支在同一物理比较中不交，典型大方向仍开；不得与上述径向和逆频结果相加。

不同正平方的局部余量不叠加。所有结论均在明确的原权、范围和书面输入下；冻结引理未证，并非整体 Lean 形式化。

---

## 双本原的同标量反演：整个 k 的模 ξ、u 碰撞均可去除

沿 (327′)，本页只针对 **同 y 正投影** 的双本原项；不会给 (279′) 的其他普通单素数/完全异类自动获得相同界。关键顺序是先在未截径向及整数商的配对中回收两素正平方，再仅在 (k,w)=1 的确切模核上重作 (330′)–(336′)。不能把 a b₀、k/p 或一个有号 η 子族直接加到旧正平方中。

### 1. 精确同标量变换，W 恰是回到原 Fourier 帽的整数

在 (327′) 记 M₁=j n，M₂=−j′ m，θ=A overline{p² q} mod w。局部取 θ_ξ=θ overline{u²} mod ξ、θ_u=θ overline{ξ²} mod u，使 Kl_w(θ M_i) 的 CRT 两因子为 Kl_ξ(θ_ξM_i)Kl_u(θ_u M_i)。定义两自变量实际上只依一个共同标量的函数
\[
 P_w(\theta;M_1,M_2)=\operatorname{Kl}_w(\theta M_1)
                         \overline{\operatorname{Kl}_w(\theta M_2)} ;
\]
E_ξ、E_u 分别只在 θ 的对应**单位标量**上取平均（两标记同时伸缩，不是各自独立）。对 η 本原 mod w，从两 Kl 完整定义、写第一逆元分母为 zb、第二为 b，得
\[
 \frac1{\varphi(w)}\sum_{\rho(w)}^*\bar\eta(\rho)P_w(\rho;M_1,M_2)
   =\frac{\tau_w(\bar\eta)^2}{w\varphi(w)}
       \sum_{z(w)}^*\eta\big((M_1/z-M_2)(z-1)\big). 
\]
确实 ρ 先合得到 τ(bar η)η(M₁/(zb)−M₂/b)，再合 b 的 e_w(b(z−1))barη(b) 给第二 τ。任一局部非单位差取零，M₁或 M₂ 本身非单位时仍由同一算式成立。将 (327′) 的原 z 用 j/(j′z) 替代（j,j′都在 w 可逆），原 (j/z−j′)(nz+m) 即 (M₁/z−M₂)(z−1)。所以
\[
 \sum_{\eta(w)}^*\frac{\tau_w(\bar\eta)^2}{\varphi(w)}\eta(\theta)
             \mathcal K_\eta(j,j′;n,m)
        =w(I-E_\xi)(I-E_u)P_w(\theta;M_1,M_2)                     \tag{340′}
\]
准确无额外平方根。双本原＝两处非主，故它是 P−E_ξP−E_uP+E_ξE_uP；CRT 后等于 ξ 和 u 的两个局部 P 各自减平均后相乘。n 和 −m 正是 \(\hat f(W/V)U(W\beta_q)\) 的两份整数 W，非新挑的窗口。

### 2. 真 δ 的局部同模轴，不携带任何径向筛

在 (327′) 中先只看 1_{p|n j+mj′} 的那一项；p∤(n,m) 配合真 δ 即 M₁≡M₂ 模 p 且该类非零。若 a b₀ 与 w 不互素，则 (327′) 的本原 η 在该地为零（两 M_i 都零时 (340′) 对应局部常数也被去掉），所以对它的非零支，λ|k 与 M₁≡M₂ 模 λ 完全等价，λ=ξ 或 u。先对 **所有** a,b₀,k（仅 j 保留本来的整帽或平滑长帽）使用 (340′)。

例如 λ=ξ，在 pξ 同一类 γ、每 q 固定后，ξ 局部精确为
\[
 C_{\xi}(\gamma,q)=|\operatorname{Kl}_\xi(\theta_\xi \gamma)|^2
       -\frac1{\varphi(\xi)}\sum_{z(\xi)}^*
                         |\operatorname{Kl}_\xi(z\theta_\xi\gamma)|^2 .
\]
这是依 γ,q 的实有界系数，绝对值 O(1)，γ 在 ξ 为零时它正为零。u 局部的 P_u−E_uP_u 在整个 γ 正方框展开中恢复 **一个原正平方减共同伸缩的正平方平均**：即固定 γ,q 后 
\[
 \left|\sum_{j n\equiv\gamma(p\xi)} b_j\widehat f(n/V)U(n\beta_q)
                 \operatorname{Kl}_u(\theta_u jn)\right|^2
 -\frac1{\varphi(u)}\sum_{z(u)}^*
 \left|\sum_{j n\equiv\gamma(p\xi)} b_j\widehat f(n/V)U(n\beta_q)
                 \operatorname{Kl}_u(z\theta_u jn)\right|^2 .
\]
真实 j 单位，p 处 γ 非零；没有额外限制 n，也没把 η、b₀、a 的筛塞进平方。乘 C_ξ 后取绝对上界，用这两类正量之和。原 (287′) 去 Kl_{pξ} 的证法及 (318′) 的非单位输入补偿适用于它们：u 的参数 a_u 是任意单位，(284′) 的 HS 界对它一致，(289′)–(292′) 的表示、真 u 八矩均不依该单位。因此可先对每个 u 选其任一伸缩，再对原 u 合计；从而真正的各 u 平均亦受控，而非把取决于 u 的 z 当作固定整数。交换 ξ,u 时，(281′) 本已逐 c 对剩余 ξ 模的单位参数一致。此处 θ_u=A overline{(pξ)²q}，正是配对定理的原式。要恢复 (327′)，(340′) 配 p/V² 得 c/V²，而这两式的 W 帽原有 1/L，本页两张平方未除 L，故正界须乘 L²；c L²/V²·C R² ≍R²B²，绝非多省一层 √c。

两局部交集 M₁≡M₂(c) 时两个局部差均共用 γ/q 且有界，可单用完整类平方，先对非零整数 M₁ 以除数计数，每类占位 1+DV/C，恢复 1/L² 后每对费用 ≲(1+DV/C) R V≪C；n=0 不在 p 单位类。于是同一真 δ 中的
\[
           p\mid k,\qquad (\ k,w\ )>1
       \quad\hbox{整个有号并集（尚无径向或商筛）均可付。}          \tag{341′}
\]
并集是两单局部加和减其真实交集。这个结论重用已审两素正量来解释新双本原谱剩余中的碰撞，不把它说成原三枚两素碰撞以外又有两个独立原局部定理。

### 3. 剩下 (k,w)=1 时怎样保住径向成果，而非让 (341′) 错配截断

记 M_generic 在模 ξ,u 的本原方向对上指示两处都不法向相等，即 (k,w)=1。各地完整核 op≤λ、局部法向核 op≲√λ，由 (337′) 相减并张量可知 M_generic K_η 的 op≲W₀，逐元仍 ≲√w。对 M=1 或 M_generic，先把 **所有** μ_p 的配对控制完毕，即使 b₀≥p 也可：非零 n,m 时，在 (327′) 的 p∤(n,m) 前提下，μ 项等于 1_{p∤n m}/(p−1)。n₀m₀=0 的两真频轴原来 δ、μ 都为零，先移走。相对于合全 p，有两种校正。p|n₀m₀ 的部分如 (334′)，其有界共乘子只放 H 方向；若 p|b₀ 且 p∤n₀m₀，用 d=p 的实际径向表 H_{p,η}，每固定 p 有 ∑_{w,η}∥H_{p,η}∥²≲W₀²(V/p)²R²L²。对此校正固定 p 后 Cauchy、再合 O(Y) 个 p，因每个表的 V/p 替代 V，费用至多 (W₀/B)N_w/Y²；方向掩膜 p∤n₀m₀ 只减 H 的非负能量，不破 w 处共同算子。全 p 主均值依 (333′) 及 E 表分离给 (334′)。这两种校正可按 p|n₀m₀、以及 p|b₀ 且 p∤n₀m₀ 隔开，交不重复。若按 T 或 (b₀,st) 限制，上述径向能量指 (312′) 对相应实际块重跑的大筛，上界相同，不用有号表的单调性。故 M=1 的全 μ 与 M_generic 乘单独倍段的 μ 均可付。

此后只剩真 δ、(k,w)=1。逐条在这个真实局部核内重作：
1. (b₀,st)>1 直接用 (329′) 的 p 命中类 Cauchy、(330′) 的约分能量；(328′) 逐元界加 M_generic 不增，故仍 −.001735。
2. (b₀,st)=1,b₀~T≥A^.174 时，先在 M_generic K_η 上估中心 δ−μ，再加回本段 μ。以 (338′) 分别对真 j,n 的 w 类应用 p 层大筛；w 核 op≲W₀。E_η 全能量逐 η ≲R²。对 H_{1,T,η} 用 (331′) 的 r(T)≲A^−.174。若 b₀ 是 p 的倍数，需按真实块减去 H_{p,T,η}；在固定 p,w 类里本原方向半径 V/p，(V/p)²≪w，每类至多正负，故即使 H 表随 p 变化，∑_{p,z}\|\Pi_p h_z^{(p)}\|²≲∑_{p}\|H_{p,T,η}\|²。合 w,η 后给的相对能量较第一项的**整径向基准**多 Y⁻²，按 (319′)/(331′) 取一次根。因而中心加回 μ 后，仍是 (331′) 的 −.001285；不需声称直接从 (319′) 的全谱范数中单调剔除 M_generic。
3. b₀<A^.174 时 p∤b₀。依 (338′) 的中心双侧层账及 (332′) 的 η(a) 正交，∑_{w,η}∥E∥²≲W₀²R²/S，∑_{w,η}∥H∥²≲W₀² V²R²L²/T；op≲W₀ 给 W₀/(B√(ST))，加回本倍段 μ 后仍可删 ST≥A^.174 的整倍段。最后 (335′) 已对每个确定 k 取绝对上界，添加 M_generic 只减度数，(336′) 的小商范围照旧。

因此在同 y、长 j 的这一个有号比较里，实际还须证明的是
\[
 a b₀\lesssim A^{.174},\quad 1\le b₀<A^{.174},\quad (k,w)=1,\quad
      p\mid k,\quad |k/p|>A^{.025},\qquad k=n₀r+m₀r′ .             \tag{342′}
\]
两个 j 来自同一个真 g 帽，θ、U(nβ_q) 和四个 Kloosterman/Mellin 权都不改。(342′) 的全长单位大商仍开；没有说首盒、更没有说冻结引理已得证。

---

## 同一纵向退化还锁定真径向：全 ST 的 .176 商

接 (348′)–(353′)，这里只加强在 (350′) 之前真正的退化计数。p 仍先在同一 η 内合，p 实模式的分离、(332′) 的整 D 八矩、p|k,(k,w)=1 且 k≠0 不变。余下原来就有 S T≲A^.174，故 S≲A^.174<√W₀（√W₀ 的下指数 .1748825，有定幂余量）。

固定 X=(p,a,r,r′)、v。若在 λ|w 的确切退化，即 n,m 是 λ 单位且两首一二次式完全相同，则固定其同向/交换选择后，(349′) 的射影类之外也**锁定** \(\tilde a\bmod\lambda\)。同向时由 \((\tilde a/\tilde p^2)\tilde r n=(a/p^2)r n\) 唯定；交换时由 \((\tilde a/\tilde p^2)\tilde r n=-(a/p^2)r′m\) 唯定。分母和所有被除因子都是该 λ 单位。若两个素数都退化，两种当地选择按 CRT 给出唯一 \(\tilde a\bmod w\)；局部零坐标从不需列作此退化。因此对指定 d|w 的完全退化条件，先用同一真射影格数 \(\tilde J\)（指数 d，用 k≠0 唯除数个 \(\tilde p\)），后数 \(\tilde a\asymp S\)：
\[
             \# X′_{\rm deg}(d)
                   \lesssim (1+N_1/d)(1+S/d),
                \qquad N_1=M YU/Z .                                \tag{354′}
\]
d=1 也与原无筛计数一致，因 S≥1。只采用这个比真实退化更宽的计数，并未宣称指定方向就足以使两个二次式相等。

于是两个局部 Gram 的绝对行和至多
\[
 W₀^{3/2}\sum_{d|w}\sqrt d(1+N_1/d)(1+S/d)
      \lesssim W₀^{3/2}(\sqrt{W₀}+N_1+S+N_1 S)
      \lesssim W₀^{2}(1+S N_1/\sqrt{W₀}).
\]
这里仅四个 d、S≥1 且 S≲√W₀，N₁ 可以小于 1。相较 (350′)，干净的 W₀² 对角标尺前不再乘 S；包含全部实际小素例外，而非只改 d=w 一条。合 (332′) 的真 1/S 后，(351′) 改为
\[
 \frac{\sqrt{W₀}}B\,W_1\frac1Y
      \sqrt{\left(\frac1S+\frac{M YU}{Z\sqrt{W₀}}\right)
                  \left(1+\frac{Z YU}{M}\right)} .                  \tag{355′}
\]
展开时 \(U/W₀^{1/4}\) 项不变。这是所有局部判别式均一般的组，不应从 (354′) 再索取它的节省。但最坏的长短比变为
\[
        \sqrt{U/Y}\,\frac{W_1}{\sqrt S}\sqrt{Z/M}
                      \lesssim \sqrt{U/Y}\,(1+\sqrt{V/D}),
\]
因 W₁/√S 正是 (335′) 的 \(\mathcal W\)。另一长短比
\(W_1\sqrt{U/(Y\sqrt{W₀})}\sqrt{M/Z}\) 在 M≥Z 时 ≲√(U/(Y√W₀))√(D/(S V))，反向用 W₁≲1。常数项至多 1/Y。

因此对所有 S,T 原剩余倍段同时成立
\[
    (k,w)=1,\quad p|k,\quad 0<|k/p|\le A^{.176}
               \quad\Longrightarrow\quad
       \text{单 y 双本原有号项相对预算 }\lesssim A^{-.0005}.         \tag{356′}
\]
最紧的未退化项在软损前为 .175055−.264395+.176−.349765/4=−.00078125；长短比支的额外指数至多 (.176−.259950)/2+(.372720−.246975)/2=.0208975，在 √W₀/B 之外，仍显著为负。若终点仅取 A^.174，最紧上界 −.00278125 **同样对全 ST**，不再限 (353′) 的小 ST。以上不含 k=0（原另付），也未估 >A^.176 的实际单位商；最坏上端仍约 A^.36。

---

## 两个原 ℓ 帽的整数逆频：真正大商中的短剩余簇

接 (327′)、(338′)、(342′) 的原单 y 有号配对，p=y，w=ξu，两处的 η 都本原。这里只处理已经分离的真实 (k,w)=1 分支；不回装原第一次方差的其他门。写 (j,j′)=a(r,r′)、(n,m)=b v，v=(n₀,m₀) 为本原有向整数对，a~S，b~T，T<A^.174、ST≲A^.174，故 (b,st)=1，b<p。k=rn₀+r′m₀；允许所有真正 p|k，并不限制 |k/p| 的上端。这里的“短”指系数 δ 的最小模 s 剩余，不指 t̄δ/s 在圆上接近零。

### 1. 先开同一 q 的两个真帽，不过早拆掉 η(st)

沿 (327′) 在 p 实模态分离后固定 W₀,Q,T,V,L 公共尺度。该阶段的 H 表除特征外不依 p,w。对 v、b、同一对有序素数 s≠t~R，记
\[
 \delta=b(\ell n_0+\ell' m_0),\quad \|\delta\|_s=\min_{h\equiv\delta(s)} |h|,
 \qquad H_*=A^{.012}.
\]
因为原相位为 \(U(bn_0\beta_q)\overline{U(-bm_0\beta_q)}\)，\(\beta_q=\bar t_s/s\)，开帽给的正是正号之和（含有号非零 ℓ,ℓ′，共同原帽），不是两个独立可选 t：
\[
 C_I(b,s,t;v)=\widehat f(bn_0/V)\overline{\widehat f(-bm_0/V)}
   \sum_{\ell,\ell'}\omega_\ell\bar\omega_{\ell'} {\bf1}_I
                      e_s(\delta\bar t_s),\qquad
 H_{I,\eta}(v)=\sum_{b,s\ne t}\eta(b)\bar\eta(st) C_I(b,s,t;v).
                                                               \tag{357′}
\]
取 I 为 \(\|\delta\|_s\le H_*\)。两个 ℓ 长度 O(L)，权有界；光滑尾、常数倍段照原约定容 A^{o(1)}。保原顺序及任何事先分离出的有界素数权。每个既约分数 b/(st) 只有原两种次序，故 #578 (1) 于每个 v 的真 (357′) 以 \(W_0^2+R^2T\lesssim W_0^2\) 乘 \(\sum_{b,s,t}|C_I|^2\) 上界其 w,η 二范数；仅在外部非负平方补全模数和本原角色。q 与 w 掉单位时是特征原来为零，不另放模 w 的系数。实际常数倍区间内每个素数的有序重数有界。

### 2. 小方向及整数恰等不能以模数除数计

分 Z≈∥v∥∞≤O(V/T)。为了最后能在每个 T,Z 对远频回用旧大商结果，先付整个 \(Z\le A^{.11}\) 真方向段：原 (313′) 给 \(\sum_{w,\eta,v}|H_\eta(v)|^2\lesssim W_0^2 T R^2 L^2(Z+L)^2\)。以 (338′) 及 (342′) 的两地单位核 op≲W₀，E 端 (332′) 给 W₀²R²/S，故中心项相对至多
\[
 (W_0/B)\sqrt{T/S}(Z+L)/V\le A^{.085715+.087+.11-.37173+o(1)}.
\]
同段真 δ_p 指示另补其 μ_p 如 (334′)，其真实 H 范数不增预算。这里没从有号估计直接抽方向：在未作层对偶时限制输入 v、用原 (313′) 的整箱能量即可。以下只需 \(Z>A^{.11}\gg L\)。

将 I 分成整数恰等 \(|\delta|\le H_*\) 和其余。前者可支撑的本原 v 数不超过
\[
              O\big(L^2+Z H_* L\big).                             \tag{358′}
\]
事实上固定一对 ℓ、ℓ′，d=max(|ℓ|,|ℓ′|)。在整数格中心对称盒 ∥v∥∞≲Z 内取薄条 \(|\ell n_0+\ell′m_0|\le H_*\)，面积 ≪ ZH_*/d；若有两独立格点，则由逐次极小/格点乘积界得 O(1+面积) 个；否则本原列至多 ± 两点。无需除以两 ℓ 的公因子。合 d 的各倍段最多 O(d²) 对，得 (358′)。b≥1，实际恰等当然在此并集内。特别是真 δ=0（无论多少 s 整除）已单列。粗取 |C|≲L² 后，#578 的来费至多 \(W_0^2 T R^2 L^4(L^2+ZH_*L)\)。相对全表标尺 \(W_0^2 V^2 R^2 L^2\)，为
\[
               O\big(TL^4/V^2+H_*L^3/V\big);
\]
两项上指数分别至多 −.4578、−.2760（只用 log_A V≥.37173 与 log_A L≤.027900）。同时因 \(Z>A^{.11}\gg H_*L^3+L^2\)，这同一份能量不超固定 T,Z 的 (313′) 标尺。若需只估小方向的“近”部分，同一恰等界仍有效；实际 Z≲L 的非恰等则可用整个 O(L²) 小盒和 |C|≲L²，其全表费用已被 TL⁴/V² 覆盖。

### 3. 同一模 s 的命中差全部共线，而不是任意两套独立逆元

固定本原 v，Z≫L；固定真 b，|h|≤H_*，计 \(n_s(h)\) 为有序短对 (ℓ,ℓ′) 满足 \(\delta\equiv h(s)\) 且 \(\delta\ne h\) 的数目。那么
\[
                     \sum_{s\sim R} n_s(h)^2\lesssim L^2.           \tag{359′}
\]
对每个 ℓ 对，非零整数 δ−h 的大小是 A^{O(1)}，仅除数级多个 s。因而单点 s 的总数 ≲L²。若同一 s 至少两点，其所有短差 e′ 属于齐次格 \(e′\cdot v=0\bmod s\)，这里消掉 b 合法，因为 b<s。任意两短差行列式为 s 的倍数而绝对值 O(L²)<s，故在真整数平面共线。取其公用本原有向方向 e（正负择一），D_e=∥e∥∞≲L；至少一条非零差是 e 的非零小整数倍，倍数 O(L)<s，故 s|e·v。整数 e·v≠0，否则 v 本原迫使 e=±(m₀,−n₀)，与 Z≫L 矛盾。因此每个 e 至多读回除数级 s。该 s 所有真命中（包括开孔 δ≠h 后留下者）在一条仿射线上，个数 O(1+L/D_e)。每 dyadic D_e 有 O(D_e²) 个方向，合 (1+L/D_e)² 得 ≲L²；(359′) 成立。这并未把两个 ℓ 对的命中作两个互不相关的素数事件。

H_*<s/2，真最短 h 唯一。对该簇的非整数恰等部分合 h 用一次 Cauchy：\(\sum_s(\sum_{|h|\le H_*}n_s(h))^2\lesssim (1+H_*)^2 L^2\)。对每个原 b,v，原 t 在其倍段至多 O(R) 个，故 \(\sum_{s,t}|C_{I,\mathrm{nonexact}}|^2\lesssim R H_*^2 L^2\)。上述绝对估计只在 #578 真分数上的同一系数内部进行，\(\eta(b/st)\) 在它外不动。再合 T 个 b 和 O(Z²) 个 v 得
\[
 \sum_{w,\eta^*,\,v\sim Z}|H_{I,\mathrm{nonexact},\eta}(v)|^2
       \lesssim W_0^2 T R H_*^2 L^2 Z^2
       \ \le\ W_0^2 V^2 R^2 L^2\,\frac{H_*^2}{R T}.                \tag{360′}
\]
前式对于固定 T,Z 也小于 (313′) 原标尺，因 H_*²≪R。

### 4. 回到真中心配对，再确定有号剩余顺序

对 (357′) 的上述 H，(338′) 在左右原整数表上合 p，只在两个 w 射影空间使用 (342′) 的单位核 op≲W₀；原 E 表和 p/V² 未变。由 (360′) 有中心项相对预算
\[
     (W_0/B)\,H_*/\sqrt{RST}
           \le A^{.085715+.012-.199815/2+o(1)}
           =A^{-.0021925+o(1)}.                                  \tag{361′}
\]
恰等部分由 (358′) 的全表比率开根再乘 W₀/B，余量更大。若欲表达为真 \(1_{p|k}\) 而非中心 \(1_{p|k}-\mu_p\)，须再按 (333′),(334′) 对同一 H、同一单位 w 核单估其 μ_p；H 从未依 p，(358′),(360′) 给足原整表预算，实际 p|n₀m₀ 校正亦照行。故 (361′) 是不要求 |k/p| 小而支付的已指定短逆频支，包含模 s 为零及模 s 非零却有短整代表，不涉及模 t 的类似条件，也不声称支付所有逆频。

为与 (355′),(356′) 的小商有号估计合用，先付小 Z 的**整个** H，再付 Z>A^.11 的 H_near 的**全**商；剩余 \(H_{\rm far}=H-H_{\rm near}\) 仍依原同一 (b,s,t,ℓ,ℓ′) 取 \(\|\delta\|_s>H_*\)。上面已在每个固定 T,Z>A^.11 得 H_near 的范数不超 (313′)，故三角给 H_far 同一标尺，可在 (351′),(355′) 的末次共同 (w,η,v) Cauchy 内重新使用。这样才得到待证选集 \((k,w)=1,p|k, |k/p|>A^{.176},\, Z>A^{.11},\ \|b(\ell n₀+\ell′m₀)\|_s>A^{.012}\)，并非直接从一个已付的有号和任减子集。全单 y 及原首次不同放大素数项仍开。

---

## 原物理两枚放大素数：同 y 的双系数整除支，真 s,t 相关省量

这是 (279′) 的**另一种**单 y 比较，直接使用 \(W=t h_1-s h_2,\ W'=t h_3-s h_4\) 的原表示，四个 h 均非零且在共同真帽 \(|h_i|\lesssim H\) 内。没有从 (327′) 的径向有号分割中直接剔除本支。令 \(p=y,\ w=\xi u,\ c=pw,\ s\ne t\asymp R\) 仍是真素数，\(p\gg R,\ R\ll w,\ D\ll p,\ H\ll R\)。本页固定每个 \(c\)；所有小幂损在数值余量内统一处理。

### 1. 原 p 门怎样含一个真正的双 q 子支

先在 (314′) 左侧的整个 \(\lambda(p)\) 单位正平方去掉公共 \({\rm Kl}_p(A\lambda\overline{w^2st})\)，用 Weil 上界。取的是这个较大**去 p 因子**的充分正比较，不对删去了任意有号条目的旧和行此步。现在开平方，设原两个真 j 行仍带 \(b_{u,c}(j)\bar b_{u,c}(j')\)。令
\[
       A_1=jh_1-j'h_3,\quad A_2=jh_2-j'h_4,\qquad
       t A_1\equiv s A_2\pmod p .                                  \tag{362′}
\]
因为 \(s,t\) 是 p 单位，p 整除其中一个 A_i 当且仅当同时整除两个。在这个真子支，(362′) 对所有 s,t 成立。保 j,j′ 的原 c 单位门，且 \(p\nmid W,W'\)，\( (W W',w)=1\)。对普通 \(p\nmid A_1A_2\) 分支不能删除斜率约束。声称仅为每 c 的双整除支（有号求和）绝对值
\[
              \lesssim R^2 C\,A^{-.003+o(1)} .                      \tag{363′}
\]
共同 c 内任意固定的 j 光滑帽也行。可是 s,t 权须如 (279′) 原目标，即各自真素数段、各自有界权或其分离实模式；不声称任意耦合 s,t 的复权。

### 2. 真 h 矩阵的秩与非单位修补

若 \((h_1,h_3),(h_2,h_4)\) 有理共线，取其共同有向本原整数方向 \((e_1,e_2)\)，最大坐标 E，两个非零整数倍各至多 \(O(H/E)\)。它们小于 p，故双整除推出 \(je_1\equiv j'e_2(p)\)。固定 e 后，\(0<|j|,|j'|\lesssim D\ll p\) 使两个方向各自决定另一 j 至多常数次。由 Cauchy 和 \(\sum |b_j|^2\lesssim R\)，真 j 权和 \(\lesssim R\)；再数每倍 E 有 O(E²) 方向。就算真 q 整表粗取 Weil，这段每 c 的费用不超 \(R^2\cdot R H^2\)，除 \(R^2C\) 上指数 \(.200060+2(.172660)-.609715<-.0643\)。尤其所有 h 非零，沿真实 p 单位的共线 h 行自动属于同时整除：\(p\mid jW-j'W'\) 约去 \(t\) 与 \(s\) 的共同整数标量即得；该标量在实际 W 单位时确实不能被 p 整除。

若 h 矩阵满秩，两个独立向量同时在格
\(\Lambda=\{(x,y)\in\mathbb Z^2:jx\equiv j'y(p)\}\) 内。格行列式 p；一旦盒内有两个独立向量，二维逐次极小值乘积/格点乘积界给 \(N=\#(\Lambda\cap[-O(H),O(H)]^2)\lesssim H^2/p\)。因此这对固定 j,j′ 下的真满秩矩阵数 \(\lesssim(H^2/p)^2\)。另外
\[
       0\ne \det M=h_1h_4-h_2h_3,\quad
       p\mid\det M,\quad |\det M|\lesssim H^2\ll p\min(\xi,u).
                                                                       \tag{364′}
\]
故 \(\det M\) 在 **ξ 和 u 两处都非零**，不把某一处比例退化冒充已付。

任一 \(h_i\) 的非单位 w 支先单列。因为 \(H\ll u\) 且各 \(h_i\ne0\)，只可能 ξ 整除某一坐标。对所在有序对，指定这个坐标的真实非零倍数 \(\lesssim H/\xi\) 个，另一坐标由模 p 类唯一（常数倍重数）；另对仍 \(\lesssim H^2/p\)。合 \(\sum_{j,j'}|b_jb_{j'}|\lesssim DR\)，每 c 的相对费用 \(\lesssim DRH^3/(p\xi C)\)，上指数 \(.247820+.200060+3(.172660)-.259950-.149950-.609715=-.053755\)。本支无需任何真 s,t 振荡。

### 3. 两枚真实倒数变量及行相关

以下 \(h_1,h_2,h_3,h_4\) 都是 w 单位。固定上述真 j,j′,M，写 \(x=\bar s\bmod w,\ v=\bar t\bmod w\)。CRT 后 w 两个局部因子均为
\[
       B_\lambda(x,v)=
       {\rm Kl}_{\lambda}(\alpha_1x+\beta_1 v)
       \overline{{\rm Kl}_{\lambda}(\alpha_2x+\beta_2 v)}
       \,{\bf1}_{(\alpha_1x+\beta_1v)(\alpha_2x+\beta_2v)\ne0},
                                                               \tag{365′}
\]
其中 \((\alpha_1,\beta_1)=a_\lambda j(h_1,-h_2),\
(\alpha_2,\beta_2)=a_\lambda j'(h_3,-h_4)\)，\(a_\lambda\) 是来自 \(A/p^2\) 和另一枚 CRT 素数平方的固定单位，**不依 s,t**。这正好是两条 \({\rm Kl}_w(AjW\overline{p^2 st})\) 配对，因 \(W/(st)=h_1/s-h_2/t\)；出生的 w 单位筛仅在每个 v 删 \(x\) 的至多两个点。按 (364′)，\(\beta_1/\alpha_1\ne\beta_2/\alpha_2\bmod\lambda\)，故每个非零 v 处两条仿射映射具有不同的零点。

为估 \(s,t\) 合，先补 \(p\mid W\) 和 \(s=t\)，两者在给定 s 后各至多 O(1) 个 t：\(p\nmid h_1\) 且 t 窗短于 p，原双整除让 \(p\mid W\Leftrightarrow p\mid W'\)。因此这两次还原联集的代价 O(R)，相对 R² 的省量远大于下式所需；w 单位与 s,t 各自原素数权不动。在 s 原有界权处 Cauchy，固定 t 的完整行在 \(x(w)\) 单位上取非负平方，因 \(s\lesssim R\ll w\)，s↦x 重数有界。在这个正量里才补所有 \(x(w)^*\)，并不把原 t 完全化。开方前的归一账为
\[
 \left|\sum_{s,t}\gamma_s\gamma'_t B_w(\bar s,\bar t)\right|^2
 \lesssim R\sum_{t,t'}\left|\sum_{x(w)}^*
                  B_w(x,\bar t)\overline{B_w(x,\bar t')}\right|.
                                                               \tag{366′}
\]
每地的四个仿射 Kl₂ 由 [Fouvry–Kowalski–Michel, *A study in sums of products*, Corollary 3.3](https://arxiv.org/pdf/1405.2293) 控制；使用偶数秩 r=2、无加性扭曲、normal 四元组。若有一个零点单现，则相应 \({\rm PGL}_2\) 映射必单现，归一的局部完整相关 \(O(\sqrt\lambda)\)。非单位孔及 \(x=0\) 只丢 O(1)。不声称任意四元组都满足独立性：同一 v 两个零点不同；若四个零点均非单现，\(\{(\beta_1/\alpha_1)v,(\beta_2/\alpha_2)v\}=\{(\beta_1/\alpha_1)v',(\beta_2/\alpha_2)v'\}\)，故 \(v'=v\)，或两者交换、\(v'=-v\)。这些当地例外直接用 \(O(\lambda)\)。

双 CRT 合后，令 \(\mathcal R\) 为 (366′) 开根后的相对真 \(R^2\) 系数，则
\[
 \mathcal R^2\lesssim
   \frac{\sqrt w}R+
   \sum_{\lambda\mid w\ {\rm prime}}
      \frac{\sqrt{w\lambda}}{R^2}(1+R/\lambda)+\frac w{R^2}.
                                                               \tag{367′}
\]
确实对一固定 t，当地例外 \(t'\equiv\pm t(\lambda)\) 只给 \(O(1+R/\lambda)\) 个；两地同时例外至多 4 个 mod w 类而 \(R\ll w\)。没有假设八个素因子互异或独立随机。因 \(w\asymp XR,\ \lambda\asymp X\) 或 R，次两项严格更小，主项开根上指数 \(.350110/4-.199815/2=-.012380\)。

### 4. 真预算及所余

在满秩全单位支合真 j 权 \(DR\) 与真两格数 \((H^2/p)^2\)，用 (367′) 再除每 c 预算 \(R^2 C\)。原不取振荡的上指数
\[
 .247820+.200060+4(.172660)-2(.259950)-.609715=.008905 .
\]
故整个双整除支真实上指数至多 \(.008905-.012380=-.003475\)，秩一与非单位支更小，给 (363′)。没有在一个未证正谱中以两端绝对值虚取 q 的平方根。

普通 \(p\nmid A_1 A_2,\ t A_1\equiv s A_2(p)\) 的真实斜率主项仍开。该支使 s 和 t 相互耦合，(366′) 不再有独立的完整 x 行，不能照搬本估计。此页不以 (363′) 去递减 (356′) 或 (361′) 的另一路有号残数，也不称已付整个单 y。

---

## 普通物理斜率：原来两项均非零时的本原系数方向

这是 (362′) 同一个去同类 p 因子的单 y 充分正比较，原来四个真 h 与两枚不同真素数 s,t。前稿已独立处理 \(p\mid A_1,A_2\)；此页转到 \(p\nmid A_1A_2\)，\(t A_1\equiv s A_2(p)\)。这里的 Z 是 **原两物理系数的本原方向大小**，不是 (351′) Fourier 方向或 |k/p| 的上界，也不要求逆频短。

记
\[
 a=(j,j'),\quad (r,r')=(j,j')/a,\quad M=\max(|r|,|r'|),\quad
 \big(rh_1-r'h_3,\ rh_2-r'h_4\big)=d(z_1,z_2),\
 d\ge1,\ (z_1,z_2)=1,\quad Z\asymp\max(|z_1|,|z_2|).
                                                                 \tag{368′}
\]
原单位 \(j,j',W,W'\) 与 \(p\nmid A_1A_2\) 均保留，故 \(p\nmid z_1 z_2 d\)。
先看 \(\det M_h=h_1h_4-h_2h_3\)。若 \(p\mid\det M_h\)，由于各原 \(h_i\ne0,\ |h_i|\ll p\)，两行模 p 是同一条非零线；普通支使 \((A_1,A_2)\) 是这条线上非零向量。因此 \(t A_1-s A_2=0(p)\) 迫使 \(W=t h_1-s h_2=0(p)\)，违反原门。故在普通支
\[
               \det M_h\ne0\pmod p .
\]
特别排除了真实矩阵有理秩一；不把一个有号的旧整合结论当作任意筛下的估计。

固定 J=(r,r') 和 z。由 (368′) 的两等式消去 d，得某个真整数 \(\kappa\) 满足
\[
 z_2 h_1-z_1 h_2=\kappa r',\qquad z_2 h_3-z_1 h_4=\kappa r,
 \qquad d\kappa=-\det M_h.                                         \tag{369′}
\]
的确用 r,r′ 互素；若 \(\kappa=0\) 两行均与 z 有理同向，与满秩矛盾。第三式由将两等式与 (368′) 交叉相乘，或用 \(r\det M_h=d(z_1h_4-z_2h_3)\)。选 \(|r|,|r'|\) 较大一侧可知 \(0<|\kappa|\lesssim ZH/M\)；若右边小于常数自然无解，不把非零整数个数写成必需的 1。给定 κ 后，每条整方程在 h 盒中的解沿步长 \((z_1,z_2)\)，故各最多 \(O(1+H/Z)\) 个。所有 d 均已由真矩阵决定，不再为 d 付长度。因此每固定 J,z 的真 h 表至多
\[
                     \lesssim \frac{ZH}{M}(1+H/Z)^2 .
\]

另一方面原有序素数对位于指数 p 的格 \(t z_1=s z_2(p)\)。二者互异，是真**本原整数方向**。若该格在长宽 O(R) 方框内有两个独立点，逐次极小值给 \(O(R^2/p)\) 个；否则只有一条原点线，其本原点至多正负两点。因此每个 z 的真 q 总数 \(\lesssim1+R^2/p\lesssim R^2/p\)。即使把各个 z 当作任意整本原而稍扩大，真实模门仍保留于被估计的绝对值之中，并不假定 t,s 局部相位独立。还可见非空时 \(RZ\gtrsim p\) 或 \(t z_1=s z_2\) 为实等式；后者迫使本原 z=±(s,t)，这条真实可能在 \(Z\asymp R\) 存在，但在下述 \(Z\le A^{.149}\ll R\) 区间不存在。如此核对不用于强求所有 \(Z\) 非零整数商。

固定 Z 至多 O(Z²) 个方向。原四个归一 Kl 局部均可用常数 Weil 上界，随后
\[
 \sum_{j,j'}\frac{|b_j b_{j'}|}{M}
   =\sum_{j,j'} |b_j b_{j'}|\frac{(j,j')}{\max(|j|,|j'|)}
   \lesssim \sum_j |b_j|^2 \lesssim R.                              \tag{370′}
\]
确实固定非零 j，对 \(|j'|\le|j|\) 按 d|j,d|j′ 数 \(\sum d/|j|\lesssim\tau(|j|)\)；\(|j'|>|j|\) 同样给 \(\tau(|j|)\log D\)，正负为常数。Schur 施于同一非负对称矩阵，无须假设各 b 为常数。

故普通 p 斜率真支该倍段的每 c **相对** \(R^2C\) 费用至多
\[
          \frac{RH Z(Z+H)^2}{C p}
       \ \lesssim\ \frac{R H^3 Z}{C p}\quad (Z\lesssim H).          \tag{371′}
\]
因此 
\[
            p\nmid A_1A_2,\quad Z\le A^{.149}
\]
这一整块的上指数 \(.200060+3(.172660)+.149-.609715-.259950=-.002625\)，保守可留 .002。与 (363′) 在同一物理比较中属不交的两支。真实普通斜率的典型 \(Z\) 可至 \(M H\asymp D H\)（约 A^.42），并未证明该远方向的两真 q 配对。

---

## 31.16 真二素：顶共频在实际倒数区间的重组，完整 b 轴与小 g 有号平均

另取自原 #517(3) 的完整非负物理行比较；**不是**在 topfour (3) 的已展开有号交支删条件。用 physical_gjoint_max 的两色和真时钟分离模式：\(N,P,F=N/P,S,H,V=S/H,C=NS,X_0=N^2S\)。右外 r 是第一色真素，内 \(s_i\) 是第二色真素，皆不整除 A。内帽 \(\phi_s\) 可依真实 s 但不依 \(u,\ell,g,r\)；位置相关的有界共标量已在原第一次 Cauchy 中提走。外本真 \(u,d\asymp N,\ d=u-g\ell,\ 1\le g\lesssim F,\ \ell\asymp P\)。保原 16 角，不用三素参数。

### 1. 在开任何有号子部之前选完整正整数行

真 \(c=ur,\ X\equiv Ag/d(c)\) 可逆。模 c 有精确式
\[
           A\bar X \equiv u\bar g_{(r)}-\ell,\qquad
                     \bar g_{(r)}=g^{-1}\bmod r.                     \tag{1}
\]
因 \(g(u\bar g_{(r)}-\ell)\equiv u-g\ell=d\pmod {ur}\)。\(u\bar g_{(r)}\) 模 ur 与所选 r 逆元代表无关；并非要对新增的 \(g\bmod u\) 求逆。只在完整非负行平方中用共同非负光滑帽将 u 扩到整数整窗、\(\ell\) 扩到整窗、g 扩到短正整数，放去 \(d=u-g\ell\) 的窗和原素数/单位门。取 \(y=u\bar g_{(r)}-\ell\bmod c\)；若 \((y,c)>1\)，新增行的完整列规定为零；否则定义 \(X=A\bar y\bmod c\)。每一原真行皆按 (1) 原值出现。即使 \(g,u\) 不互素或 \(d\) 不正，新增行定义良好。\(r>g,u,\ell\) 有固定幂余量；\(r\nmid A\) 故在有效行 \(r\nmid X\)。任一实际 \(X+cw\) 都非零，单 s 对角仍以逐行真实窗的整数除数法付清。任何重叠的实际倍区间只按常数份正扩，不把 signed 顶带本身当正量放大。总行数 \(\lesssim X_0\)。

低 \(\kappa\) 必须也在此比较独立重付。由 \(\delta=(X,c)=(A,c)=(A,u)\mid A\)，\(\delta\) 仅有除数级多种。定 \(\delta,\ c'=ur/\delta,\ x'=X/\delta\bmod c'\)，唯一恢复可能的外 \(r\)，并恢复 \(u\)。模 r 得 \(g/d=\delta x'/A\)，这里 \(d\ne0\)，因 \(d=0\) 会 \(r\mid y\)；\(d\) 可有符号、\(|d|\lesssim N\)。同像推出 \(gd'-g'd=0\) 在整数中成立，因 \(FN<r\) 有固定幂余量。因 \((|g_0|,|d_0|)=1\)、\(g>0,\ u=d+g\ell\ne0\)，同一最简 \(g_0/d_0\) 的正缩放 k 必整除 u，随后 \(\ell\) 唯一。故原 ksieve (3) 的除数重性实际存在；\(\sum_\delta\sqrt{X_\delta}\lesssim\sqrt{X_0}\) 这里已由 \(\delta\mid A\) 给出。\(s_i>u\)，\((q,ur)=1\) 仍自动。故同一 #571 稀表论证在本正比较给 ksieve (5)。取同一光滑顶帽 \(1-\chi((\kappa/q)/\lambda_0),\ \lambda_0=A^{-.0006}/H\)，低侧支全落在已付阈内。余下只用相同行独立真实表 \(\gamma(q,\kappa)\)，包括两真实帽，支持 \(|\kappa|\lesssim SH,\ (\kappa,q)=1,\ q=s_1s_2\)，\(\sum|\gamma|\lesssim S^2 H^2\)。在下文提出同一 \(V^2/S^2\)，实际有号目标尺度为 \(X_0 S^2=N^2 S^3\)。

### 2. 对真实 \(\ell\) 窗整谱变换，没有素数权留在 u

记 \(W_1,W_2,G\) 为上述非负整窗帽（g 可拆有限对数个倍段，取共同一阶变化有界的 \(G\)）。\(e(x)=e^{2\pi i x}\)，\(S(m,n;c)=\sum_{t(c)}^* e_c(m t+n\bar t)\)。以 \(a=u\bar g_{(r)}\) 选整数代表。在 \(t=a-\ell\) 上有限 Fourier 后，对完整 \(\ell\) 作普通 Poisson，准确得到
\[
 {\cal T}=
 P\sum_{r\ {\rm true}}\sum_{u\in\mathbb Z} \frac{W_1(u/N)}{ur}
  \sum_{q,\kappa}\gamma(q,\kappa)
  \sum_{b\in\mathbb Z}\widehat W_2(bP/(ur))\,{\cal G}_r(b)
                S(-b,A\kappa\bar q;ur),\quad
 {\cal G}_r(b)=\sum_{1\le g\lesssim F}G(g)\,e_r(b\bar g).           \tag{2}
\]
例如 \(f(t)={\bf1}_{(t,c)=1} e_c(A\kappa\,\overline{q t})\) 的 Fourier 是 \(S(-b,A\kappa\bar q;c)\)；在 \(a-\ell\) 恢复有限和后 \(e_c(b a)=e_r(b\bar g)\)，而 \(-b\ell/c\) 正产生 \(\widehat W_2(bP/c)\)。这是含原非单位补零的全 Kloosterman 和，不把零点设为可逆。真 \(r\) 的颜色已与内 q 分离，故 \(q\) 与 \(ur\) 互素。有效 \(|b|\lesssim B=C/P=FS\)，大伸缩按原 Schwartz 任意阶。原 \(\kappa\) 的正负和 b 的正负均在同一式中。

顶交 \(B=FS,\ K=SH,\ q\asymp S^2\) 有
\[
          \frac{A K B}{q C^2}\asymp_{\log}1 .                      \tag{3}
\]
这是把 \(S(-b,A\kappa\bar q;ur)\) 放在宽一尖点、互素层因子 \(r,q\) 两端时的几何尺度事实（有效模数 \(ur\sqrt q\)）。没有由此断言已用 Kuznetsov 或已经获得谱估计。

### 3. 固定非零 b，真 r 平均的 g 表不应只付 F

对每个 \(0<|b|\lesssim FS\)，有
\[
        \sum_{r\sim S\ {\rm true}}|{\cal G}_r(b)|^2\lesssim S F.    \tag{4}
\]
拆 \(g\asymp D\lesssim F\) 并在平方范数按倍段三角。只在这一**非负平方**把 r 扩至全部整数区间；对单项保 \((r,g)=1\)，非单位补零。真实 r 从未有非单位 g。互反
\(e_r(b\bar g)= e_g(-b\bar r)e(b/(rg))\)，含 g=1 的自然情形。开 \(g,g'\)，令 \(d=(g,g'),\ g=d m,\ g'=d n,\ (m,n)=1,\ l=d m n\)。有限部分支持 \((r,l)=1\)，沿模 l 的平均是 \(c_l(\pm b(m-n))/l\)，绝对值至多
\[
         \frac{(mn,b)}{mn}
           \le\frac{(m,b)}m\frac{(n,b)}n .
\]
因为 \((m-n,mn)=1\)，并先用 \((d mn,b(m-n))\le d(mn,b)\)；之中包括 \(m=n=1\)。按 \(d\lesssim D\) 合两短和，总平均绝对值 \(\lesssim D\,\tau(|b|)^2\log^2 A\)。给定一对 \(g,g'\) 后，去掉此均值的周期序列部分和 \(O(l)\)，实因子 \(e(b(1/g-1/g')/r)\) 在 r 段总变差 \(\ll1+|b|/(SD)\)；每对的误差 \(\ll l(1+|b|/(SD))\)。故整个平方上界
\[
             \lesssim S D + D^4(1+|b|/(S D))\lesssim S D ,
\]
最后用 \(F^3<S\) 有固定幂余量、\(|b|\lesssim FS\)。此法不用真素数在短模上的分布，只在非负时补 r 整数，不把 (2) 的有号 r 和替换掉。b=0 不适用这个除数平均，改由下节直接计算。

### 4. 在 (2) 中支付真层轴；同时非整除尚开

* **\(b=0\)。** Ramanujan 核绝对值至多 \((ur,A\kappa)\)，\(\mathcal G_r(0)\lesssim F\)。定 \(q,\kappa\) 时 \(\sum_{u,r}(ur,A\kappa)/(ur)\lesssim1\) 至除数损：\(u<r\)、\((u,r)=1\)、r 真且 \(r\nmid A\)，两素门可在各自的非负除数和放宽。故总计 \(\lesssim PF S^2H^2\)，相对 \(N^2S^3\) 为 \(H^2/(NS)\le A^{-.268563+o(1)}\)。
* **\(r\mid b,\ b\ne0\)。** 令 \(b=r n,\ 0<|n|\lesssim F\)。局部 r 因子绝对值 \(\le(r,\kappa)\)，u 因子用完整和的 Weil 界 \(\lesssim \sqrt u\,(u,n,A\kappa)^{1/2}\)；有界的 CRT 单位不改 gcd。对 \(u\sim N\)，\(\sum_u (u,n,A\kappa)^{1/2}/\sqrt u\lesssim\sqrt N\)，由按公因子求和。再 \(\sum_{r\sim S}(r,\kappa)/r\lesssim1\)。用 \(\mathcal G_r(rn)\lesssim F\) 及 \(\lesssim F\) 个 n，最后相对量
\[
                 F H^2/(\sqrt N S)\le A^{-.083372+o(1)} .
\]
* **\(u\mid b,\ b\ne0\)。** \(b=u m,\ 0<|m|\lesssim S/P<r\)，故 r 处真核 Weil \(\lesssim\sqrt r\)，u 处为绝对值 \(\le (u,A\kappa)\) 的 Ramanujan 核。固定 \(u,m\) 后以 (4) 和 Cauchy 合 r，\(\sum_{r\sim S}|{\cal G}_r(um)|/\sqrt r\lesssim\sqrt{S F}\)。真 r 的其他门可在此非负上界中放松，不要求它们独立。合实际 \(\lesssim S/P\) 个 m，\(\sum_{u}(u,A\kappa)/u\lesssim1\)，再合原 \(\gamma\)，相对
\[
                   \sqrt{F S}\,H^2/N^2 \le A^{-.019777+o(1)} .       \tag{5}
\]
若只用点态 F 会多 \(\sqrt F\)，其指数最坏 \(+.003993\)，不可误称亦已付。(4) 的平均是对每个实际 \(b=u m\) 使用，与 q 无关；\(\widehat W_2\) 在非负估计中取统一包络，可先截极小尾。

三支交集除 \(b=0\) 本就空（\(0<|b|\lesssim FS<ur\)）。这里 u 可合数，**\(u\nmid b\) 并不表示 \((u,b)=1\)**；部分公因子与普通非单位 \(\kappa\) 仍在 (2) 的真核中。只支付了另外这套完整正比较的真实层轴和已审低共频，未得 \(b\ne0,\ r\nmid b,\ u\nmid b\) 的变层有号主项，不可与 topfour 的其他对角作相减。

---

## 31.16 真二素：短 Kloosterman 输出中，所有同 q、不同 κ 的实际整块

接 physical_inverselevel (2)，仍取一模真实帽及顶掩膜，不把不同非负比较的付款拼接。以下在短输出正二范数**保留** \(c=ur,\ u\asymp N\) 为正整数、\(r\asymp S\) 为真外素数，且与两内色不同。余下跨 q 项是有号项。全文结论不是顶带闭合。

### 1. 短输出正范数与真正对角的预算

记 \(B=C/P=FS\)，\(K\asymp SH\)，\(\delta=(A,c)=(A,u)\)。先在前篇 (2) **变换以前**的整数行取 \(\delta>D_0=A^{.0003}\)：行数 \(\lesssim X_0\sum_{\delta\mid A,\delta>D_0}1/\delta\lesssim X_0/D_0\)。每行顶表用 physical_topfour 的共平移、\(r\nmid X\) 及 \(\sum_s|U_{s,\theta}|\lesssim S\)，确有 \(|T_{\rm top}|\lesssim S^2\)，故此实际有号子支可绝对付掉。余下 \(\delta\le D_0\) 与 \(\ell,g\) 独立，(2) 保持这个真实 u 门。0 频由前篇直接付；只留 \(0<|b|\lesssim B\) 的共同有效帽即可，大尾任意精度。可在下面的正范数保 \((q,c)=1\)；在原真 u,r 范围、两真色时本就自动。

令
\[
       F_{q,c}(b)=\sum_\kappa\gamma(q,\kappa)
                         S(-b,A\kappa\bar q;c),\quad
       {\cal M}=\sum_{u,r:\,\delta\le D_0}\sum_{0<|b|\lesssim B}
                 \left|\sum_{q:(q,c)=1} F_{q,c}(b)\right|^2 .
\]
其中 \(\gamma\) 是原真两时钟的 \(1-\chi\) 高共频表，不是任意联合系数。对 (2) 只作一次 Cauchy，以 inverselevel (4) 合 \((u,r,b)\) 上 \(|{\cal G}_r(b)|^2\)，得到
\[
   |{\cal T}_{\ne0,\delta\le D_0}|^2\lesssim
                (P/C)^2 N B S F\,{\cal M}\asymp N{\cal M}.          \tag{1}
\]
如果先把前文已证的 \(u\mid b\) 或 \(r\mid b\) 轴摘出，也可在 \({\cal M}\) 的整个非负项内保留余下门，本页对同 q 的上界不变。预算 \(N{\cal M}\ll (X_0 S^2)^2 A^{-\epsilon}\)。全 b 的参考量 \(C^3 S^2H^2\) 乘 N 再除该预算，正是 \(H^2/S\)。若用全 b Parseval，定 \(\delta\) 时 \(A\bar t\) 到模 \(c/\delta\) 的单位图每根重数 \(\varphi(c)/\varphi(c/\delta)\le\delta\)（约分后另乘单位 \(A/\delta\)）；原表要附 \({\bf1}_{(q,\delta)=1}\) 再保 \((q,c/\delta)=1\)。#571 完表两项为 \(C\sum_{\delta\mid A,\delta\le D_0}\delta((C/\delta)^2+S^3H)S^2H^2\)；\(D_0 S H/N^2\) 仍有固定负幂，故只是上述参考量，不是短输出付款。

**现在直接展开 \({\cal M}\) 的原平方。** 其真正的同 q 项就是
\[
          {\cal M}_{=}=\sum_{u,r,q}\sum_{0<|b|\lesssim B}
                                      |F_{q,c}(b)|^2 .                \tag{2}
\]
这里没有先在 q 上 Cauchy，也没有任何 \(S^2\) 倍的新外因子。以下证明 \(N{\cal M}_{=}/(X_0 S^2)^2\lesssim A^{-.0046+o(1)}\)；跨 q 不由此估计。

### 2. 同一真实 \(q=s_1s_2\) 的两个短 Schwartz 命中

定 \((q,c)=1\)。q 至多两个真实顺序；这两份在 q 内的范数三角只付常数。按 topfour §1，将 \(\gamma\) 的顶掩膜用总变差 \(O(1)\) 的两时钟共同实平移 \(\theta\) 表示；\(\theta\) 不移动有限门，原本原 \(j_i\) 仍合完整真帽。对单位 \(t(c)\)，置 \(z=A\bar t(c)\)。单钟是
\[
   U_{s,\theta}(z)=\frac S s\sum_{s\nmid j}\widehat\phi_s(jV/s)
                                   e_c(j z\bar s)e(\theta j/s).
\]
因此 \(F_{q,c}(b)\) 是这些两钟积在 \(t(c)\) 上乘 \({\bf1}_{(t,c)=1}e_c(-bt)\) 的完整有限 Fourier 和，再合共同平移和至多两个顺序。整 j-Poisson（\(s\mid j\) 的包只剩有界零模式加任意小尾）写每钟成 H 倍一个光滑命中减有界均值；命中用一个真实整数 \(a\equiv z\bar s(c)\)，位于长 \(O(A^\tau L)\) 的实窗，\(L=C/H,\ L_s=c V/s\asymp L\)。窗心为 \(-c\theta/s\) 模 c 的实代表；在 \(a=z\bar s+j'c\) 上用实际 \(\phi_s((a+c\theta/s)/L_s)\)。有效窗长小于 c，尾及平移的大实模按任意阶处理。权的大小一致可控，不假设其符号相同。

两钟积的常数、单命中用全 b Parseval：固定 a，\(z=A\bar t\) 只有 \(\le\delta\) 个单位 t 原像，因而单命中项的平方和至多 \(\lesssim c H^2\delta L=\delta c^2 H\)，常数项 \(\lesssim c^2\)。可按有限加性二范数三角去掉。余下双命中在同一行、同一 \(\theta\) 必有两个整数 \(a,v\) 位于各自长 \(\lesssim L\) 的真窗且
\[
                   s_1 a\equiv s_2 v\equiv A\bar t \pmod c.          \tag{3}
\]
对每对点的实际权模 \(\lesssim H^2\)。以下任何 \(\lesssim L\) 窗皆可先取任意小幂的统一伸缩；所有中间严格幂余均足够。

### 3. 留住真 r，给每个 q 数坏 u；其余格盒是 F_r 上的 proper 二维等差集

齐次整数格 \(\Lambda=\{(a,v):s_1a=s_2v(c)\}\) 的指数 c。非零短向量若最大范数小于 \(c/(10\max(s_1,s_2))\)（改绝对常数亦可），就须整数 \(s_1a=s_2v\)，其若非零至少有一坐标 \(\gg S\)。所以第一极小值 \(\lambda_1\gg N\)，取二维化简基 \(e_1,e_2\) 长度分别 \(\asymp\lambda_i\)，夹角正弦有绝对下界，\(\lambda_1\lambda_2\asymp c,\ \lambda_2\lesssim S\ll L\)。若两窗有格点，选一实际点 \(z_*\)；由基坐标的逆矩阵，所有点含在
\[
   z_*+m_1e_1+m_2e_2,\quad |m_i|\le C_1 A^\tau L/\lambda_i .
\]
此矩形表（再扩大固定次数也可）两坐标在原窗中心附近 \(\lesssim A^\tau L\)，整点数 \(\lesssim M=L^2/c\asymp C/H^2\)。

写 \(U_0=A^{O(\tau)} N/H\)。定 q 及其排序，预先宣布 \(u\asymp N\) 为坏，若存在非零 \((m,n)\)，\(|m|,|n|\le C_2 U_0\)，\(u\mid s_1m-s_2n\)。常数、软伸缩包住刚才最大矩形的任意两点差。因 \(U_0\ll S\)，且 \(s_1,s_2\) 不同真素，右整数不会为零。定 \((m,n)\) 用除数界即知坏 u 数 \(\lesssim (N/H)^2\)，**对每个真实 q**，与 r、窗中心、固定 A 均无关。坏 u 无需假装良好：在 (3) 中最多 \(\lesssim M\) 对格点、每对 \(\le\delta\) 个 t，所以定 c,q 的全 b 二范数 \(\lesssim c\,H^4\delta M\asymp\delta c^2H^2\)。纵使再限 \((A,u)\le D_0\)，也可取非负上界 \(D_0\) 并使用上述坏 u 计数。

对留下的 u，任何两点若第一坐标同模 r，因 \(s_2\ne r\)、\(r\mid c\)，第二坐标也同模 r，故差为 \((rm,rn)\) 且 \(u\mid s_1m-s_2n\)；好 u 逼差为零。因此第一坐标将上述**整个**参数矩形及所需常数扩张单射入 \(\mathbb F_r\)。得到包含 (3) 第一坐标投影的真正 proper 集
\(\mathcal P=a_*+a_1 I_1+a_2 I_2\bmod r,\ |\mathcal P|\lesssim M\)；\(I_i\) 为独立整数区间。遇到零坐标时从倒数表排零；原 (3) 模 r 全是单位。

### 4. 完成的是无权格盒，不是任意复权；再用短 b 计数

为自足，\(\sum_{k(r)}|\widehat{{\bf1}_{\mathcal P}}(k)|\lesssim r\)。设 \(M_i=|I_i|\)，每项模至多 \(\prod_i\min(M_i,\|k a_i/r\|^{-1})\)。对 \(1/M_i\lesssim d_i\le1\) 分倍，取 \(J_i\asymp\max(1,1/d_i)\) 且充分小常数，以标准非负 Fejér 多项式 \(F_{J_i}\) 在 \(\|k a_i/r\|\le d_i\) 给下界 \(\gg J_i\)（\(J_i=1\) 时恒等 1）。积求全 k 时，proper 性排除全部非平凡 \(n_1a_1+n_2a_2=0(r),\ |n_i|<J_i\)；故总和正为 r。于是同一双弧 k 个数 \(\ll r d_1d_2\)，合对数段即给 Fourier 的 \(\ell^1\)。模 r 完整加性 Kloosterman 和的 Weil 界随即给无权的
\[
 \max_{k(r)^*}\left|\sum_{a\in\mathcal P,\ a\ne0} e_r(k/a)\right|
      \lesssim \sqrt r,\qquad
 E_+(\mathcal P^{-1})\lesssim M^4/r+rM.                              \tag{4}
\]
第二式在全 k 四次正交中单列零频，非零频以第一式平方乘二次 Parseval。这里 \(\mathcal P^{-1}\) 只含非零点。

对固定 c,q 的**加权双命中函数** \(f(t)\) 在单位 t 上的逆窗 Fourier 仍记 \(\widehat f(b)\)。对它不用无权 (4) 的点态结论。先把 \(\sum_{b(c)}|\widehat f(b)|^4\) 精确开成 \(c\) 倍加性等式，对每个有号乘积取绝对值。每个实际 t 投到 r 后等于 \((A/s_1)\bar a\bmod r\)，一个投影点对应唯一的整数格盒点，再由 (3) 对应不多于 \(\delta\) 个 t。故四元组逐入**无权** \(\mathcal P^{-1}\) 的加性解，每解至多 \(\delta^4\) 个 t 四元组、系数模 \(\lesssim H^8\)。因此在好 u 上，Cauchy 与 (4) 给
\[
 \sum_{|b|\lesssim B}|\widehat f(b)|^2
    \lesssim H^4\delta^2\sqrt{B c}\,(M^2/\sqrt r+\sqrt{r M}).
\]
B 小于 c 且 \(\widehat f\) 周期 c。除以 \(c^2 H^2\)，等价于
\[
          \lesssim D_0^2\big(\sqrt{N F S}/H^2+
                                H\sqrt F/N\big).                     \tag{5}
\]
全部实平移、有限两次序用原先的总变差在二范数中积分，适用于真实顶帽；(3) 的窗中心即使依平移，坏 u 仍是同一列表。

---

## 31.16 真二素：普通 b 的同一个高斯短输出矩内，所有共享一枚内素的真交项

接 physical_shortb_sameq §1–4 的真实有序两钟、格与坏 \(u\)。在**同一张新的高斯正范数**中，先强化同 q 整块，随后只用其真正的二列范数去控制共一枚素的不同 q；四枚全异不同 q 的有号部分未证。沿 \(C=NS,\ B=FS=C/P,\ L=C/H,\ M=L^2/c\asymp C/H^2,\ D_0=A^{.0003}\)。只在前稿已经绝对去掉 \((A,u)>D_0\) 后处理余项。\(c=ur,\ u\asymp N\) 是正整数、r 是外第一色真素，\(s_i\sim S\) 是第二色真素，\(u<s_i,\ s_i\ne r\)，故每份 \(q=s_1s_2\) 在**这些实际 c**上均有 \((q,c)=1\)。

### 1. 高斯必须加在整个非负量上

取 \(\widetilde B=B A^{2\tau}\)，任意软伸缩预先选充分小，令 \(w_b=\exp(-\pi b^2/\widetilde B^2)\)。在 inverselevel (2) 截到 \(0<|b|\le B A^\tau\)（尾按原 Schwartz 平凡处理），用 (1) 的 Cauchy **先将整个非负平方**上界为
\[
  {\cal M}_W=\sum_{u,r:\delta\le D_0}\sum_{b\in\mathbb Z} w_b
         \left|\sum_{q,\kappa}\gamma(q,\kappa)S(-b,A\kappa\bar q;c)\right|^2,
      \qquad \mathscr D=(X_0 S^2)^2/N .                               \tag{7}
\]
此表现在正式含 \(b=0\)。不在原有号子项上把硬帽改成高斯。其周期物理核
\[
 K_c(h)=\sum_b w_b e_c(bh)
       =\widetilde B\sum_{n\in\mathbb Z}
                \exp(-\pi \widetilde B^2(n+h/c)^2)\ \ge 0,\qquad
 \sum_{h(c)}K_c(h)\lesssim c.                                       \tag{8}
\]
原有号 \(b=0\) 仍由 inverselevel §4 支付；如欲另核 (7) 的 b=0，新顶表在每个非零 \(\kappa\) 上至多 \(\lesssim SH\) 个真标签，\(0<|\kappa|\lesssim SH\)。因此 \(\left|\sum\gamma c_c(A\kappa\bar q)\right|\lesssim D_0 SH\sum_{0<|\kappa|\lesssim SH}(c,\kappa)\lesssim D_0(SH)^2\)；用除数和即可，除非 \(\delta=1\)，首个 gcd 可来自 \(c/\delta\)，以 c 放宽。此点的平方在 (7) 相对 \(\mathscr D\) 至多 \(D_0^2(H^2/S)(H/N)^2\)，也远小于 1。以下不需从核 (8) 扣去常数。

固定一个实移 \(\theta\)，在单位 \(t(c)\) 定 \(Z_i(t)=U_{s_i,\theta}(A\bar t)\)，在其余 t 补零；一枚真素对应一个 i。另一份独立 \(\theta'\) 的单列记为 \(Y_i(t')\)。如前稿，(7) 真顶表是在每份的 \(i\ne j\) 有序积 \(Z_i\bar Z_j\) 上沿同一总变差有限的 \(\mu(d\theta)\) 积分。真实 q 至多两种次序，和 \(\mu\) 的两个独立副本中逐组合使用范数估计；下文各界都一致于两移位。颜色及各 s 的实际复权不改。

### 2. 切 b 模 u 之后，同 q 真双命中获得比 (6) 更强的界

前稿 §3 的好 u 给包含双窗格投影的 proper 二维等差集 \(\mathcal P\subset\mathbb F_r\)，大小 \(\lesssim M\)，\(\delta=(A,u)\le D_0\)。每个真单位 t 的模 r 投影落在 \(\mathcal A=(A/s_1)(\mathcal P\setminus\{0\})^{-1}\)，每点对应至多 \(\delta\) 个 t。真实权模 \(\lesssim H^2\)，只用无权包含集做定位。沿前稿双 Fejér 与完全 Weil，\(\max_{h\ne0}|\sum_{x\in\mathcal A}e_r(hx)|\lesssim\sqrt r\)。对模 r 的任意弧 I，完成其指示，故
\[
         \#(\mathcal A\cap I)\lesssim M |I|/r+\sqrt r .               \tag{9}
\]
这里 \(|I|\) 是该弧所含的整数个数；区间指示的归一 Fourier \(\ell^1\) 只损对数。

固定 \(0\le b_0<u\) 写 \(b=b_0+u k\)，在 \(|b|\lesssim\widetilde B A^\tau\) 内 k 窗长 \(J\lesssim B/u\)（均按软伸缩），且 \(1\ll B/u\ll r\)。双命中 \(f(t)\) 的带真权 Fourier 是
\(\sum_{x\in\mathcal A} a_{b_0,x} e_r(-k x)\)，其中
\[
       a_{b_0,x}=\sum_{t(c):\,t=x(r)}f(t)e_c(-b_0t),\qquad
       \sum_x|a_{b_0,x}|^2\lesssim H^4\delta^2 M .
\]
全部模 u 相位及纤维权都还在系数中；不需也不声称其有平方根完成。由 (9)，长 \(O(r/J)\) 的弧内点数 \(\lesssim M/J+\sqrt r\)。普通短一维大筛（或展开平方以 \(\min(J,\|(x-y)/r\|^{-1})\) 作 Schur 行和，按弧序号求调和和）给
\[
  \sum_{k\ {\rm 实窗}}\big|\sum_x a_{b_0,x}e_r(-kx)\big|^2
        \lesssim (M+J\sqrt r)\sum_x |a_{b_0,x}|^2 .
\]
高斯尾可任意阶删去或分倍段求和。合 \(u\) 个 \(b_0\) 后，除以该 c,q 的参考 \(c^2H^2\)，好 u 双命中至多
\[
              \lesssim D_0^2\big( N/H^2+F\sqrt S/N\big) .            \tag{10}
\]
坏 u 每个 q 至多 \(\lesssim(N/H)^2\) 个，仍用前稿全频 \(D_0 c^2 H^2\)；单命中及常数仍是 \(D_0 c^2 H+c^2\)。于是合全 c、不同 \(i\ne j\) 的**有序同对短 Fourier 二范数**，相对 \(\mathscr D\) 为
\[
 \frac{1}{\mathscr D}\sum_{u,r}\sum_{i\ne j}
           \sum_b w_b\,|\widehat{Z_i\bar Z_j}(b)|^2
  \lesssim D_0^2\left(\frac NS+\frac{F H^2}{N\sqrt S}\right)
           +D_0\left(\frac NS+\frac HS\right)
  \le A^{-.050824+o(1)} .                                           \tag{11}
\]
两基项最坏分别 \( -.051424,\ -.054251\)。逐角不需取不同端点相消。若把 \(i=j\) 也加入同一左端，花费至多 \(D_0 H^3/S^2\le A^{-.1563+o(1)}\)：每钟全 \(b(c)\) 的 Parseval 为 \(c\sum_t|Z_i(t)|^4\lesssim D_0 c^2H^3\)，用单窗、其外有界的均值即可。周期高斯只把每模类计 \(O(1)\) 次，因 \(\widetilde B\ll c\)。这些结论也都适用于 \(Y_i\)。

### 3. 两个非负控制量，及同 q 省量为何真能用于共享一枚素

设 \(T(t)=\sum_i Z_i(t),\ D(t)=\sum_i |Z_i(t)|^2\)，\(T',D'\) 同理。所有 t 不单位时原列全是零。在单位 t 有 \(r\nmid A\bar t\)，所以 physical_topfour (2) 确切给每点 \(D,D'\lesssim SH\)。用 #573(1) 在均带同一 \(\theta\) 的两张原 s 表上，沿前稿固定 \(\delta\) 的恢复：原模 c 单位到 \(c/\delta\) 的重数 \(\le\delta\)，\(s\) 的真门分为 \((s,\delta)=(s,c/\delta)=1\)，每个小 \(\delta\mid A\) 的共同表不依 \(c/\delta\)。实际 \(c=ur\) 的表示至多除数多重，完成后得
\[
     \sum_{u,r,t(c)}c\big(|T(t)|^4+D(t)^2\big)
                            \lesssim C^3 S^2 H^2 .                    \tag{12}
\]
其中短补容量 \(D_0 S^3H\ll C^2\)；u 合数、\(A\bar t\) 非单位均已包括。另有
\(\sum_{u,r,t(c),i}c|Z_i(t)|^4\lesssim D_0 C^3 S H^3\)。
记 \(\int K G\) 为所有真 c、\(t,t'(c)\) 上以 \(K_c(t-t')\) 加权的不归一化和。由核非负、行列和 \(\lesssim c\) 及 (12)，
\[
   \int K\,|T(t)|^2|T'(t')|^2 \lesssim C^3 S^2 H^2,
       \qquad C^3 S^2 H^2/\mathscr D=H^2/S\le A^{.006734+o(1)}.     \tag{13}
\]

另一方面，令 \(B_1(t,t')=\sum_i Z_i(t)\overline{Y_i(t')}\) 或 \(B_2(t,t')=\sum_i Z_i(t)Y_i(t')\)。**不**把 i 和逐项取绝对值。展开 \(\int K |B_e|^2\)：对每个有序 \(i,j\)，t 端恰为 \(Z_i\bar Z_j\)，t′ 端为 \(Y_i\bar Y_j\) 的共轭或交换 \(i,j\) 后的共轭；按 (8) 作 Fourier 后正是两张同对的 \(w_b\) 内积（若需换 \(b\mapsto-b\)，用 \(w\) 偶）。对 \((u,r,i,j,b)\) 的一次 Cauchy，以 (11) 分别估两个角度以及 \(i=j\) 的上述款，得
\[
                    \int K\,|B_e|^2
                      \lesssim \mathscr D A^{-.0508+o(1)}.           \tag{14}
\]
这是 (11) 用在**同一个高斯方差的实际交项**；不是用两个互不相关充分判据的局部省量相乘。

### 4. 真重合事件的并与余项

在开出的 \(i\ne j,\ k\ne l\) 四列表以
\(Z_i(t)\overline{Z_j(t)}\,\overline{Y_k(t')}Y_l(t')\)
为例。先选定某一种跨行重合，例如 \(i=k\)。若暂准 \(j,l\) 任取，整项是 \(\int K B_1\overline T\, T'\)。只在**保留 B₁ 有号和之后**以核非负作一次 Cauchy，(13),(14) 给相对 \(\mathscr D\) 至多
\[
              A^{(-.0508+.006734)/2+o(1)}\le A^{-.0220+o(1)}.       \tag{15}
\]
其余三种单重合是相同的 B₁/B₂ 或其共轭。

要恢复原来的 \(j\ne i,\ l\ne i\)，两种三重项分别可按
\(\int K\sum_i |Z_i(t)|^2 |Y_i(t')|\,|T'(t')|\)
及其对称式处理。Cauchy 后第一份平方
\(\int K\sum_i |Z_i(t)|^4\lesssim D_0 C^3 S H^3\)，第二份平方 \(\int K D'(t')|T'(t')|^2\lesssim C^3S^2H^2\)，后式由 (8),(12) 的同点 Cauchy。两界相对 \(\mathscr D\) 分别为 \(D_0 H^3/S^2\) 和 \(H^2/S\)，明显严于 (15)。两次补还相交的四同项可用对称两端 \(\sum_i|Z_i|^4\) 的 Cauchy。这样不把三重或四同当作原来的真四异。

最后四种跨重合事件的并用容斥。已恢复 \(i\ne j,\ k\ne l\) 后，两个不同重合可交只在 \((i,j)=(k,l)\) 或 \((i,j)=(l,k)\)，恰是同 q；各自由 (11) 两角的同对 Cauchy 付清，三种重合不能同时发生。合实际独立两次实平移的总变差，得到 (7) 中**至少复用一枚内素的全部有号子部**相对 \(\mathscr D\) 有 (15) 的严格幂余。它包含普通 b、不同 \(\kappa,\kappa'\) 且 q、q′ 只共一个素数的情形。真正剩项为同一高斯方差中的四枚全异素，两个原有号顶表、两份实帽及真单位局部条件仍在；未估该项，未证明整体 31.16。

---

## 31.16 真二素：整个高斯短输出矩中，四枚全异内素的实频差与外素 u 局部频差联合窗

接 physical_inverselevel 及 physical_shortb_shared (7)。这里从原正比较保留 \(u\asymp N\) 为真素数，\(r\asymp S\) 为另外一色外真素，\(u,r\nmid A,\ u<s_i,\ r\ne s_i\)。该选择不在已展开有号的整数行上硬加素门：在 inverselevel (1) 以前扩 \(\ell,g\)、只放宽 \(d=u-g\ell\) 的窗和素门，正平方里原来就是素数的 u 不必扩大。u 素门与被 Poisson 的整 \(\ell\) 无关。对任何非单位 \(y=u\bar g_{(r)}-\ell(c)\) 原列仍补零，\(X=A\bar y\) 现为单位。单钟、低 \(\kappa\) 在这个正比较仍由原除数法、保真 \(g/d(r)\) 重数和全单位稀表大筛支付；(2) 真 \(\ell\) 变换及非零 \({\cal G}_r(b)\) 的 (4) 保持，(5) 的三轴非负估计限制 u 只会减小所用上界。允许选择仍把所有 b（确含两个整除轴和 0）纳入**整表**高斯矩 (7)；前稿同 q、共一素 (7)–(15) 仅在其局部正量上限制 u、其余用每模或非负全 u 上界，也在此版本全部成立。此时 \(\delta=(A,c)=1\)。

\(q=s_1s_2\asymp S^2,\ \alpha=(q,\kappa),\ (\kappa,q)=1,\ 0<|\kappa|\lesssim SH\)，系数 \(\gamma_\alpha\) 包含原有序两真钟（分别保其 s 权）、Schwartz 帽和原 \(1-\chi\) 顶窗。不扩大成任意联合硬截再宣称保有物理单钟界。令 \(\Sigma=\sum_\alpha|\gamma_\alpha|^2\lesssim S^2H^2\)：若不同次序不同色，各自取实际相应的子表，或用原未合并有序绝对能量作统一上界。每个 q 至多两份次序，每个 \((q,\kappa)\) 每次序原频至多一对。真实实频及此页共同素上的频率为
\[
 \lambda_\alpha=\kappa/q\quad\text{(实数)},\qquad
 m_u(\alpha)=\kappa\bar q\bmod u\quad\text{(有限类)} .
\]
我们只处理 (7) 的原四个内素全异、两张各自均原顶的有号子部；绝非整个四异或整个 31.16。设 \(\eta_0\) 是实差窗宽（不是原盒的参数 \(\eta\)），\(1\le U\le u/2\) 是整数最小剩余差窗，\(\eta_0\) 为下面或任意固定幂尺度。

### 1. 在这同一高斯开平方中准确检测四异，不搬移任何已付交集

给有限的第二色内真素表均匀独立标四种辅助色。对于任何实际有序 \(i,j,k,l\)，四素全异的指示恰为 \(4^4\) 乘其依次被标成 \(1,2,3,4\) 的概率；若同一素重现则该事件不可能。预先取固定着色，在第一、第二份各放两种指定的颜色。开出的交项于是准确是两份不同子表的内积；可在有原顶窗、两套实帽及下面带宽门的实际有号子和上应用该有限平均，所有数字上界一致于着色。此举仅检测全异，没有声称有号的绝对值在删素后会下降。

先考虑各份真表在实轴固定宽 \(\eta_0\) 不交半开箱 \(I\)、以及 \(m=m_u(\alpha)\) 的分量。允许全表另乘 \(e(\theta\lambda_\alpha)\)，系数能量不变。按固定 \((u,r)\) 及 \(b\)，记
\[
 F_{I,m}(u,r;b)=\sum_{\alpha\in I,\ m_u(\alpha)=m}
                 \gamma_\alpha S(-b,A\kappa\bar q;ur).
\]
\(\alpha\in I\) 表示 \(\lambda_\alpha\in I\)。真实 \(c=ur\)、\(u,r\) 两素不同且 \(q\) 与 \(ur\) 互素，Kloosterman 的 CRT 正确给
\[
 F_{I,m}=
 S(-b\bar r,A m\bar r;u)
 \sum_{\alpha\in I,m}\gamma_\alpha
                  S(-b\bar u,A\kappa\bar q\bar u;r).                 \tag{1}
\]
第一因子不含 \(\alpha\)。定整代表 \(0\le m<u\) 后，\(k_\alpha=(\kappa-mq)/u\) 是真整数，\((k_\alpha,q)=1\)（在 q 的两枚素数处均因 \(\kappa\ne0\bmod s_i,\ u\) 单位）。这不是把 \(k_\alpha\) 当成短整数：它可达 \(O(S^2)\)。

### 2. 真实短 b 串的 u 因子、与保留 r 单位的 Parseval

取 \(B=FS\)，\(\widetilde B=B A^{2\tau}\)，\(w_b=\exp(-\pi b^2/\widetilde B^2)\)，沿前稿允许 \(A^{O(\tau)}\) 伸缩。固定 \(0\le b_0<r\)，令 \(b=b_0+rj\)。第二因子不再随 j 变；有效 j 窗长 \(\lesssim F\ll u\)。若 \(m\ne0\bmod u\)，完整素模 Weil 对所有 b（包括 \(u\mid b\)）给
\(\sum_j w_{b_0+rj}|S(-b\bar r,A m\bar r;u)|^2\lesssim N F\)。若 \(m=0\)，它是 \(c_u(-b\bar r)\)，除 \(u\mid b\) 时为 \(u-1\) 外均为 \(-1\)。在有效 j 窗至多一个例外，故相同平方和 \(\lesssim F+N^2\lesssim N^2\)。高斯超出任意小幂窗的尾可按全部多项式粗界任意阶截掉；此处所需 \(F A^{O(\tau)}\ll u\) 有固定幂余。

在 (1) 第二因子对 \(b_0\bmod r\) 做**全部 Parseval**：
\[
 \sum_{b_0(r)}\left|\sum_{\alpha\in I,m}\gamma_\alpha
                   S(-b_0\bar u,A\kappa\bar q\bar u;r)\right|^2
   =r\sum_{z(r)}^*
       \left|\sum_{\alpha\in I,m}\gamma_\alpha
                        e_r(A\kappa\bar q\bar u\, z)\right|^2 .
                                                                    \tag{2}
\]
这里先对有限变量 \(t(r)^*\) 的零延拓求 Fourier 正交，再以 \(z=\bar t\) 遍历单位，**没有填模 r 的零样本**。因 \(\kappa=mq+u k_\alpha\)，(2) 的内和等于共同模一 \(e_r(A m\bar u z)\) 乘 \(\sum\gamma_\alpha e_r(A k_\alpha\bar q z)\)。前因子只在 (2) 已开模方后消掉；\(r\nmid A\) 使 \(z\mapsto Az\) 是单位置换。

### 3. 固定 u,m,I 后有完整原柱范数与缩窄的项目大筛

若 \(\lambda_*\) 是 I 的一个中心，设 \(d_*=(\lambda_*-m)/u\)，所以 \(|k_\alpha/q-d_*|\lesssim\eta_0/u\)。定 \(u,m,I\) 的子表独立于 r。用与 physical_ksieve (4) 相同的 pinned #571(2),#573 §2，在此实际跨度给
\[
 \sum_{r\sim S\ \mathrm{true}}\sum_{z(r)}^*
          \left|\sum_{\alpha\in I,m}\gamma_\alpha e_r(k_\alpha z\bar q)\right|^2
 \lesssim (S^2+S^4\eta_0/u)\,\Sigma_{u,m,I},\qquad
     \Sigma_{u,m,I}=\sum_{\alpha\in I,m}|\gamma_\alpha|^2 .          \tag{3}
\]
证明：仅在 (2) 右边的正范数才将 r 放宽至所有整数分母 \(\ll S\)，对原 \((q,r)=1\) 保门。每个单位 \(z(r)\) 选 \(\asymp V_0\) 个代表 \(y=z+jr,\ 0\le y\le2rV_0,\ V_0\asymp u/\eta_0\)。互反的实因子 \(e((k_\alpha/q)y/r)\) 先提取与 \(\alpha\) 无关的 \(e(d_*y/r)\)，余因子沿 \(v=y/(rV_0)\in[0,2]\) 反演；其斜率 \((k_\alpha/q-d_*)V_0=O(1)\)，原系数能量有可积一致包络。有限因子仍是 \(e_q(-k_\alpha y\bar r)\)。在每个实 Fourier 模式，对 q 的有限斜率输入（任一素处无穷远时补零）逐素坐标均值为零，因 \(k_\alpha\) 在两分量都为本原频。定 q,u,m，若两个 \(k_\alpha\) 同模 q 则 \(\kappa\) 同模 q；原短 \(|\kappa|\ll q\) 逼同一 \(\alpha\)。完整有限 Parseval 给平方均值至多真实 \(\sum|\gamma_\alpha|^2\) 乘可积模式包络。项目样本 \((r,y)\) 本原，作面积不变变形后半径 \(O(S\sqrt{V_0})\)，#571(2) 得面积 \(S^2 V_0\) 加容量 \(S^4\) 后除代表数 \(V_0\)，即 (3)。提共实相位前不可把 \(k_\alpha/q\) 直接当小频。

对任一着色后的实表及任一共同 \(\theta\)，因每个 u 对每 \(\alpha\) 仅出现一组 \(m,I\)，
\[
 \sum_{u,m,I}\Sigma_{u,m,I}\lesssim N\Sigma,\qquad
 \sum_{u,I}\Sigma_{u,0,I}\lesssim\Sigma .
\]
第二式只数原 \(\kappa\ne0\) 的真素除数 u，损至多除数级。故在 r 前因子 \(r\lesssim S\) 后，(1)–(3) 及 m=0 真例外合计给
\[
 \sum_{u,r,I,m,b} w_b |F_{I,m}(u,r;b)|^2
 \lesssim S N^2 F (S^2+S^4\eta_0/N)\Sigma .                        \tag{4}
\]
m=0 只有 \(S N^2\) 而非 \(S N^2F\) 的外因子，已含在 (4)。

### 4. 四全异真频差窗与量化范围

在两份原表上保
\[
      |\lambda_\alpha-\lambda_\beta|\le\eta_0,\qquad
      |m_u(\alpha)-m_u(\beta)|_u\le U .                              \tag{5}
\]
每箱只和固定数个相邻箱配对。为严格保尖锐实端点，先按 \(|\lambda-\lambda'|\) 的相邻可取数分界：各个差是分母 \(\lesssim S^4\) 的有理数，不同绝对值间距 \(\gtrsim S^{-8}\)。在 \(\eta_0\) 边界需要时朝保留端点的方向挪 \(O(A^{-3})\)，选离所有可取值 \(\gg A^{-4}\) 的界，再用宽 \(A^{-4}\) 紧支光滑单位质量帽卷积区间指示。这样在实际有理点上恰为所求指示（对称负端同处理），其 Fourier 的总变差 \(O(\log A)\)，每一模式分别乘两张表 \(e(\theta\lambda_\alpha)\) 及共轭对应因子，继续适用 (4)。在箱乘积上可以先只保相邻箱，因其他箱的实际权为零；若边点刚在半开分界，多取一个邻箱也只常数。有限窗 (5) 是模 u 的真实邻接矩阵，行列度至多 \(2\lfloor U\rfloor+1\)，对 \((I,m)\)、两份真表及 \(u,r,b\) 的 Schur/Cauchy 因而只付 \(O(1+U)\) 乘 (4)。不需为虚假的拆分多付一整模 u。归一用 \( \mathscr D=(X_0S^2)^2/N=N^3 S^6\)，整合四种额外颜色的有限平均，得到该原有号四异子项的绝对值
\[
  \boxed{\displaystyle
     \frac{|\mathcal M_{4;\,(\mathrm5)}|}{\mathscr D}
       \lesssim (1+U)\left[
           {H^2\over P S}+{F S H^2\over N^2}\,\eta_0\right].}        \tag{6}
\]
它涵盖同一高斯权里从不整除 b 到 b=0 的所有输出，并包括所有 \(m,m'\)（可有一个或两个零），不是只取通常单位轴。两侧真顶窗仍可离零很远。

逐原十六角（\(\nu=.275288\pm.000010,\pi=.499582\pm.000010,\eta=.061696\pm.000010,\ j_0=.166050,.172850\)，\(p=j_0+\eta,\ f=\nu-p,\ \sigma=\pi-j_0,\ h=\nu+\sigma+\pi+\eta-1\)）得
\[
 \max(2h-p-\sigma)=-.221022,\quad
 \max(f+\sigma+2h-2\nu)=.170764,\quad
 \max(f+3h-2\nu)=+.007360 .
\]
例如 \(U=A^{.210},\ \eta_0=A^{-.390}\)，两项最坏分别 \(-.011022,-.009236\)，可留 \(-.0090\)；若 \(U=1,\ \eta_0=A^{-.180}\)，仍有 \(-.009236\)。一般可在 (6) 两个严不等式内连续取值，不是假定两带各自独立有效。对于全实差 \(\eta_0\asymp H/S\)，即便只对 \(U=1\) 也还可能到 \(+.007360\)，不能宣布全实差已过。更一般的四异变层核仍开；此局部结论不与其他正比较的省量相乘。

---

## 三素 31.16 顶部：真实整数外 t 的极短同余移位四列表

这是 semiclock 的**另一次完全非负扩张**。扩真外半素数 t 为全整数后重证中心、低带以及最高公共频率上的同 t 项。Fejér 只用于外 t 轴，不对已解的低 κ 再切一块。结论是一个仍待证明的短移位有号条件，不是整个顶带已付。

### 1. 可以共同展开的外整数轴

在原真单中心依 semiclock (1)–(2) 付清且外系数都已 Cauchy 提出之后，只在完整剩余的 \(\sum|\sum_{p,q,w}\beta_p\gamma_q\phi_s D_pD_q|^2\) 上扩行。保持 \(d\asymp N,\ell\asymp P,1\le g\le F_1,\ u=d+g\ell\asymp N,\ (d,A g\ell)=1,\ (u,A)=1\)。真实行满足这些门，且 \((d,u)=(u,g)=1\)。固定互异内 p/q 色表，外 \(t=rb\sim S\) 的分解数为除数级；正平方可进一步让 \(t\sim S\) 取全整数并保留 \((t,A g d u)=1\)，原真 t 都满足。允许原固定倍区间或有界紧支窗；新增顶比较不带未知 t 符号。不需要 \((t,\ell)=1\)。\(c=ut,\ X\equiv Ag/d\bmod c\) 取单位代表，物理线 \(X+cw\) 永不为零。扩后至多 \(X_1=N^2 S\) 乘软损个样本。

一内素 \(\lambda\mid ut\) 时全线 \(D_\lambda=-1/\lambda\)，不是置零。每个指定行的这样的 \(\lambda\) 只有除数多个，另一内素沿每个 w 合计绝对值 \(\lesssim1\)，故整个坏行幅 \(\lesssim V/T_-\)。其余行幅 \(\lesssim V\)，整正平方替换花 \(\lesssim X_1 V^2/T_-\)。继而按 semiclock §2 的真实单内中心列处理同 p/q 标签（每行 \(\lesssim V\)），留下 \((L,c)=1,\ L=s_1s_2,\ s_i=p_iq_i\) 四真内素全异。完全相同的两时钟 Poisson 得 \((V^2/S^2)\sum_{L,\kappa}\gamma(L,\kappa)e_c(\kappa X\bar L)\)，\(\kappa/L=j_1/s_1-j_2/s_2,\ (j_i,s_i)=1\)。表不依 \(u,d,\ell,g,t\)，这一步**还没有**给它附加 \((d\ell,L)=1\) 的行掩膜。

扩大后可直接复用 semiclock_sieve (1),(4)，但样本重数重新证明：给定 \(c,X\)，整数 t 是 c 的除数，继而 u 已定；因 \((A,c)=1,\ FN<c,\ (g_i,d_i)=1\)，从 \(g_1d_2=g_2d_1\) 确定真实既约有理数、两整数与 \(\ell\)。全部样本均单位，不需合 \(\delta\)。取实光滑紧支 \(\chi\) 在 \([-1,1]\) 等于一，令 \(\lambda_0=A^{-.0006}/H\)。低侧 \(\chi((\kappa/L)/\lambda_0)\) 满足 \(|\kappa|\lesssim S^2A^{-.0006}/H\)，仍由同一正比较的 sparse_sieve (5) 付清。以下
\[
 T(t)=\sum_{(L,c)=1,\,\kappa}\gamma_{\rm top}(L,\kappa)e_c(\kappa X\bar L),
 \quad \gamma_{\rm top}=\gamma[1-\chi((\kappa/L)/\lambda_0)],\quad
  \Sigma_{\rm top}=\sum|\gamma_{\rm top}|^2\lesssim S^2H^2 .           \tag{1}
\]
省掉共同 \(V^2/S^2\) 后整个有号顶带的目标是 \(|\sum_{\nu_0,t}T(t)|\ll X_1S^2 A^{-\epsilon}\)，\(\nu_0=(d,\ell,g)\)。

### 2. 外轴 Fejér：只遗留极短移位

取 \(D=\lfloor A^{.008}\rfloor\)。每个固定 \(\nu_0\) 在其**实际整个 t 窗及门**之外把 \(T(t)\) 定为零，窗内可乘原有界权；共同窄端点、某些整数不在支集也按此定义，不把 \(T(t+ma)\) 的门替成 \(T(t)\) 的门。任选对该行固定的 \(m=1\) 或 \(m=d\)（两条是**可替选**的充分条件，不能把两种比较的已付部分拼到一起）。均有 \(mD\ll S\)，因 \(\nu+.008\le.283298<\min \sigma\)。用整轴换元后 Cauchy：
\[
 |\sum_{\nu_0,t}T(t)|^2
 \lesssim {X_1\over D}\left[\sum_{\nu_0,t}|T(t)|^2+
     2\Re\sum_{1\le a<D}(1-a/D)
          \sum_{\nu_0,t}T(t)\overline{T(t+ma)}\right].               \tag{2}
\]
证明是先在每 \(\nu_0\) 上将整和写成 \(D^{-1}\sum_t\sum_{0\le i<D}T(t+mi)\)，外 t 联支至多 \(O(S+mD)=O(S)\)，展开内非负平方时每两移位距离 a 出现 \(D-|a|\) 次。括号的预算为 \(D X_1 S^4\)，不能在右端遗失 D。

同 t 部分保**整个顶表**：样本除数重数与 semiclock_sieve (4) 在 \(K\asymp SH\) 给 \(\sum_{\nu_0,t}|T(t)|^2\lesssim (C^2+S^3H) S^2H^2\)，\(C=NS\)。相对 (2) 括号目标
\[
             \lesssim {1\over D}\left({H^2\over S}
                                      +{H^3\over N^2}\right).        \tag{3}
\]
三素十六角中指数最大分别为 \(.006734-.008=-.001266\)、\(-.040182-.008=-.048182\)，可留 \(-.0011\) 软损后余量。这一次的严格省量确实作用在原高 \(\kappa/L\)、同 t 对角，不需要此前逐 κ 二能量的省。

### 3. 两张实际表的复用与短移位残余

沿 PQ physical_topfour §1，把 \(1-\chi(\lambda/\lambda_0)\) 写成总变差 \(O(1)\) 的共同实平移测度；在 \(\lambda=j_1/s_1-j_2/s_2\) 上，每列实际逆 Poisson 的单列是
\[
 U_{s,\theta}(t)=H\sum_w \beta_p\gamma_q
 \phi_s((w+X/c+\theta)/V)D_p(X+cw)D_q(X+cw),\quad(s,c)=1 .         \tag{4}
\]
平移只动实帽；可恢复全整数 j 的 Schwartz 尾。每个 \(\theta\) 的有效整数 w 窗长 \(V A^\tau< T_-\)，其中心即使远离原窗也只检测非零的多项式大整数。固定 p，合任意本色 q 的绝对值 \(\sum_q|U_{pq,\theta}|\lesssim H\)：至多一次真 p 命中，余 \(V/p\) 均值，每点的全部 q 中心绝对和由非零除数和调和项控制。互换 p,q 同理；不固定时 \(\sum_s|U_{s,\theta}|\lesssim HV=S\)，不是 HS2。单个顶表仍须两份 s 各自标签不重。对 (2) 非零 a 的两表使用独立的两次共同平移，各自仍是原测度。

若 t、\(t'=t+ma\) 两表的任一内素标签实际重复，则固定那一类共同素数，跨两行的两列绝对乘积合计 \(\lesssim HS\)（每标签 \(O(H)\)，合所有标签 \(O(S)\)），另两列 \(\lesssim S^2\)。若某一内素整除配对的 \(d\ell\)，固定行时这样的素数除数多个，整列合计同样 \(\lesssim H\)，其余三列 \(\lesssim S^3\)。这两个事件的并对每对行、每组平移绝对费用 \(\lesssim H S^3\)，合 \(\lesssim D X_1\) 对行，比 (2) 括号预算省 \(H/S=1/V\)。这样才对剩余相位处处保 \((d\ell,L L')=1\)，没有把行相关掩膜塞入 (3) 的共同稀表。两份原门 \((L,ut)=(L',ut')=1\)、\((t t',Ag d u)=1\) 完整保留；不额外假设 \((L,t')=(L',t)=1\)。

因此真正剩项仅为 \(1\le a<A^{.008}\)，t 和 \(t'=t+ma\) 同时实存，八枚内素全异,\((L,L')=1\)，两份真有号顶表和实帽均保留。因 \((t,m)=1\)，有 \((t,t')\mid a\)；对 m=d，所有未复用的内素亦不整除 \(ma\)，但这本身不说明有相消。由 \(u=d+g\ell\) 及各真单位，跨项的精确共同相位是
\[
 \begin{split}
 &e_d\!\left(-A\bar\ell\left[\frac{\kappa}{tL}
                                     -\frac{\kappa'}{t'L'}\right]\right)
 e_L\!\left(-\frac{Ag\kappa}{d u t}\right)
 \overline{e_{L'}\!\left(-\frac{Ag\kappa'}{d u t'}\right)}\\
 &\hspace{32mm}\cdot e\!\left(\frac{Ag}{d u}
           \left[\frac{\kappa}{tL}-\frac{\kappa'}{t'L'}\right]\right). \tag{5}
 \end{split}
\]
先对每个 \(e_{ut}(Ag\kappa/(dL))\) 作完整互反再在 d、L 分开；在 d 处 \(g/u=1/\ell\)。m=d 时公共 d 因子是 \(e_d(-A(\kappa L'-\kappa' L)\overline{\ell t L L'})\)。固定 \(t\bmod d=\rho\) 时它是两张各自扭过 \(e_d(-A\kappa\overline{\ell\rho L})\) 的表的乘积，**不是**两个不同 \((L,\kappa),(L',\kappa')\) 自动相消。留下 (2) 的 Fejér **带符号平均**压到 \(D X_1 S^4 A^{-\epsilon}\) 足够；没有证明它，有号的短外轴移位不是原有的短 \(\kappa\)。

---

## 短外 t 移位的两张真顶表：同时高频但实频差窄的整个交支

接 tshift (1)–(5)。这是同一个 t-Fejér 平方中的**非同 t 有号项**，不是把单表低 \(\kappa\) 再截一次。记实际原频 \(\lambda_\alpha=\kappa/L\)，\(\alpha=(L,\kappa)\)，每个 L 都有四个真内素数，\((\kappa,L)=1,\ |\lambda_\alpha|\lesssim H/S\)，不同标签已按 \((L,\kappa)\) 共同合并。两侧均可在 \(|\lambda|\gtrsim A^{-.0006}/H\) 的原顶带。以下对全部
\[
       |\lambda_\alpha-\lambda_\beta|\le\delta,\qquad
                  \delta=A^{-.871},                                  \tag{1}
\]
包含边界的真实交支给负幂；一般两表的大实频差仍开。两份可取 \(m=1\) 或 \(m=d\) 中同一选定的移位。预算仍是 tshift (2) 括号的 \(D X_1 S^4,\ D=A^{.008}\)。

### 1. 在每个实频箱的原正平方保住第一模坐标

对轴 \(\lambda\) 按宽 \(\delta\) 划不交半开箱 \(I\)。令 \(T_I(c,x)=\sum_{\alpha\in I,\,(L,c)=1} b_\alpha e_c(\kappa x\bar L)\)，可含原顶窗、两真 j 帽及任意共同的模一因子。记 \(\Sigma=\sum_\alpha|b_\alpha|^2\lesssim S^2H^2\)。下界基数指整张真实表，不能按每个箱另付 \(\Sigma\)。证明
\[
 \sum_{I,\nu_0,t}^{\rm actual}|T_I(c,X)|^2
 \lesssim \big\{N P S^2+N^{3/2}S(1+\delta S^4)\big\}\Sigma .        \tag{2}
\]
因原真实/合法扩张行均有 \((u,A\ell)=1,\ X\equiv-A\bar\ell\bmod u\)，而给定 \((c,X)\) 后，先选 \(t\mid c\) 和 u，再在**整个 t** 上读出 \(g/d=X/A\)：\(FN<t\) 使交叉相乘的同余成为整数等式；\((g,d)=1\) 给唯一既约对，即使只先定比例和原 \(\ell\)，\(u=d+g\ell\) 也锁定缩放。因此原重数为除数级。只在这里的**逐箱正平方**放大到所有 \(u\asymp N,\ (u,A)=1;\ t\asymp S,\ (u,t)=1;\ \ell\asymp P,\ (u,\ell)=1\)，并遍历 \(x=x_0+uz,\ z\bmod t,\ x_0\equiv-A/\ell(u)\)。不再要求 \(x\) 的第二剩余坐标或全部与 t 互素。新增项仍定义 \((L,ut)=1\) 时才有相位，故不制造逆元。

展开同箱的平方，两份标签 \(\alpha=(L,\kappa),\ \beta=(L',\kappa')\)，设 \(Q=LL',\ \Delta=\kappa L'-\kappa' L\)。这里展开为新正上界，L,L′ 可有共同素数；\(\mathrm e_c(\Delta x\bar Q)\) 仍完全准确。完整 z 正交给零，除非 \(t\mid\Delta\)。若 \(\Delta=0\)，因两分数既约必须恰为同一 \((L,\kappa)\)；合 \(u,t,\ell,z\) 的真面积费用至多 \(N P S^2\Sigma\)，相较全 \(C^2\) 面积真正省 \(P/N=1/F\)。

若 \(\Delta\ne0\)，每个整数 \(t\mid\Delta\) 只有除数级选择，令 \(k=\Delta/t\ne0\)。完整 z 和留下
\[
 t\sum_{\ell\asymp P,\,(\ell,u)=1}e_u(-A k\,\overline{\ell Q}) .      \tag{3}
\]
各真单位门 \((Q,u t)=1\) 均在。(3) 中的整 \(\ell\) 是从 (2) 的非负上界选的同一整区间，不是对原有号顶带扔掉 \(\ell\) 权。对 \(\ell\) 完成；经典完全 Kloosterman 的 Weil–Estermann 界及区间 Fourier 的对数 \(L^1\) 给 \(\lesssim\sqrt u\,(u,A k)^{1/2}\)，允许 u 为合数、允许 k 非单位，零点补零。如 u 的备选窗个别包含一个整周期也同界或由 Ramanujan 核界处理，这里实际 \(P<N\)。因 \((u,A)=1\)，非零 k 有多项式大小，按 \((u,k)\) 求和即 \(\sum_{u\sim N}\sqrt u(u,k)^{1/2}\lesssim N^{3/2}\)。所以每一不同标签对的费用 \(\lesssim S N^{3/2}|b_\alpha b_\beta|\)。

不同既约 \(\kappa/L\) 间距至少 \(1/(LL')\gg S^{-4}\)；在共同宽度 \(\delta\) 实箱内给定一个标签，其他标签数至多 \(\lesssim1+\delta S^4\)。在所有箱的绝对配对作 \(2|b_\alpha b_\beta|\le |b_\alpha|^2+|b_\beta|^2\) 即 (2)。不能用原行点态的 \(\ell\) 计数来代替 (3)，否则会丢掉 \(P/\sqrt N\) 的实质省量。

### 2. 真正的两顶表近实频同移交叉

在 (1) 中，两份箱 \(I,I'\) 相同或为固定数个邻箱。先说任意光滑紧支的 \(\Psi((\lambda-\lambda')/\delta)\)：一次实 Fourier 将其化为同一有界总变差的平移测度，每个模式分别以 \(e(\theta\lambda)\)、\(e(\theta\lambda')\) 乘两份真实表。\(\sum_{\nu_0,t,1\le a<D}(1-a/D)T_I(c_t,X_t)\overline{T_{I'}(c_{t+ma},X_{t+ma})}\) 在该固定模式下可用两侧二范数 Cauchy。两边实际 t 所在窗及各自 gcd 门均先零延拓；对每 \(\nu_0,a\)，\(t\mapsto t+ma\) 是整轴平移，任一 t 最多按 D 次计。在每个箱只与常数个邻箱配对，故合计至多 \(O(D)\) 乘 (2)，不是逐箱合其整表上界。两份可以含任意固定的真实顶帽。

(1) 的尖锐端点也可严格实现，且仍保留物理列补偿。所有差 \(\lambda-\lambda'\) 是分母 \(\lesssim S^4 A^{o(1)}\) 的有理数，它们不同的绝对值至少相隔 \(\gtrsim S^{-8}A^{-o(1)}\)。在 \(\delta\) 两侧相邻的**可取绝对值**之间取一条分界，将区间指示卷积一个宽 \(A^{-4}\) 的固定光滑概率帽，使所有实际离散差上恰等于原含边界的指示；可把分界置于 \(\delta\) 的 \(O(A^{-3})\) 内：若距任一可取值不及 \(A^{-3}\)，朝确保纳入该端点或排除下一值的方向挪 \(2A^{-3}\)，实际最小间隔远大于此。否则不动。平滑后的实 Fourier 总变差为 \(O(\log A)\)（将区间的 \(O(\min(\delta,|\theta|^{-1}))\) 乘快速衰减的卷积帽 Fourier）；\(|\theta|>A^6\) 可由任意阶衰减及多项式粗界支付。这只需固定幂伸缩。因而新的每次 \(\theta\) 与 tshift (4) 的原顶模式平移相加仍是多项式，实际被检测的非零整数 \(X+cw\) 仍可用除数界。故在这整个尖锐支中删除跨表任一重复内素或任何内素整除 \(d\ell\) 时，仍按 (4) 的原物理列支付 \(\lesssim D X_1 S^4/V\)；不把频箱的任意硬切直接塞进物理列的绝对和。具体地先对包含所有标签的整近频项作 (2)，另以共同实平移在尚未分箱的近频式控制需扣的实际交集，然后相减。

合回 (2) 的结果，相对同一个 Fejér 跨表预算为
\[
 \boxed{\quad
 \lesssim {H^2\over F S}
       +{H^2\over \sqrt N S^2}\,(1+\delta S^4)+{1\over V}.
 \quad}                                                             \tag{4}
\]
PQR 的十六个端点下，\(2h-\sigma-f\le-.040808,\quad
2\sigma+2h-\nu/2\le .869711\)，后者最低 .867597。故 \(\delta=A^{-.871}\) 给非零差项最坏 \(-.001289\)，对数与软损后可保 \(-.0011\)。这作用于非零 t 移位、两份 κ 都在原最高段且八内素全异的实际有号交支。对应 \(\Delta\) 的自然大小界为 \(\delta LL'\)（约 \(A^{.4612}\) 到 \(A^{.4632}\)）；精确陈述是 (1)，不是任意移植到另一平方的整数频段。更大的实频差完全未由本文支付。

另：m=d 的匹配升举恒等式是 \(c'=u(t+da),\ d y+c z=Ag,\ y'=y-u a z\)；这给 \(d y'+c'z=Ag\)，\((y+jc,y'+jc')\) 对所有 j 同时出现，且 \(c y'-c'y=-Agu a\)。证明 (2)–(4) 不靠假定这两张不同真模的方向相同，也不靠把这个近角面积数字当作省量。

---

## 三素的非同 t、整实频差：共同外 u 的真实 CRT 频率窗

在 tshift (2) 的 t-Fejér 跨表上，定义每张表**在共同 u 的实际 CRT 频率**
\[
 \mu_t(\alpha)=\kappa\,\overline{tL}\bmod u,\qquad\alpha=(L,\kappa).
\]
这是 \(e_{ut}(\kappa X/L)\) 在 u 处的斜率，绝不是 \(\kappa\bmod u\)；此处原门 \((u,t)=(ut,L)=1\)。令 \(|\cdot|_u\) 为最小剩余绝对值。证明：保留**原真 u 素数**的同一完整正比较、任一已选 \(m=1\) 或 \(m=d\)，在所有非零外移位及任意实频差（亦含 tshift_near (1) 的远差补部）上，
\[
          |\mu_t(\alpha)-\mu_{t+ma}(\beta)|_u
                       \le U=A^{.2675}                                \tag{1}
\]
的整有号贡献相对 \(D X_1 S^4\) 为 \(\lesssim A^{-.0009}\)。若坚持 tshift 全部整数 u 的版本，同一方法先给 \(U=A^{.1555}\)。不是全模范围，不把诸带在不同正比较间硬拼。

### 1. 原真素 u 可以从一开始保留

在 semiclock 原真两个单中心已付、外权 Cauchy 提出后的真实正行平方，按 tshift §1 扩外 t 为整数、保 \((t,Agdu)=1\)，可选择仍仅让 \(u=d+g\ell\) 为原段真素，或允许整个整数 u。这二者均从原非负比较出发。原真 u 选择没有附加在一个已证的有号整数行子部上。坏内素 \(\lambda\mid ut\) 的 \(-1/\lambda\)、同内标签、全 \(0<|\kappa|\lesssim S^2 A^{-.0006}/H\) 低侧，依 tshift §1 在任一选择重证：行上仍有 \(c=ut,\ X=Ag\bar d\bmod c\) 单位、\((g,d)=1,\ 1\le g\le F_1,\ FN<t\)，给定 \(c,X,t\) 可从模整个 t 的既约 \(g/d\) 读回 \(g,d,\ell\)。低表在这些行的正二范数只需全单位点的 sparse_sieve (4)，不增大任何有号和。tshift §2 的真实 t 零延拓及联支、同 t 全表 (3) 也逐字成立，因额外 u 为素的门不随 t 移动。tshift_near 在逐箱正二范数中才放宽 u，故其 (1)–(4) 在真素 u 版也成立，不以有号子和单调作证。

以下 \(T(c,x)=\sum_\alpha b_\alpha e_c(\kappa x\bar L)\) 为实际单位分母门下的两真时钟**顶表**，可同时乘共同 \(e(\theta\kappa/L)\)。除 \(|\theta|\le A^{O(1)}\) 的可积模式外，原快速尾任付。系数能量至多 \(\Sigma\lesssim S^2H^2\)。各个新点 x 不必在 u 处单位，但只要在 t 处单位，仍有
\[
                      |T(c,x)|\lesssim S^2 .                           \tag{2}
\]
确因 tshift (4) 的逆 Poisson 真两素中心、原顶窗的共同实平移和有限个重复标签排除，\(\sum_s|U_{s,\theta}|\lesssim H V=S\)，任意新的 \(x+cw\) 在 t 处非零。额外真实 \(\theta\) 只改变帽中心，不改变整数检测；(2) 不宣称对随意新选的 \((L,\kappa)\) 掩膜成立。

### 2. 只完成外 u，不牺牲模整个 t 的稀样本

在真实固定行按 \(\mu_t\) 把 T 分为所有 \(T_\mu\)。令 \(X_h=X+t[h\bar t]_u\bmod c\)，故 \(X_h\equiv X+h(u)\) 且 \(X_h\equiv X(t)\)。有限 Parseval 精确给
\[
 \sum_{\mu(u)}|T_\mu(c,X)|^2
        ={1\over u}\sum_{h(u)}|T(c,X_h)|^2 .                          \tag{3}
\]
实际 t、u 与 L 均保可逆门；不同 L 已在同一 T 内相加。由 (3) 在每行得到 u 个新样本，却全都保有 \(X_h/A=g/d\bmod t\)。给定 \(c,X_h\)，先按 \(t\mid c\) 取除数选择，继而 u 已定；因 \(FN<t\) 可恢复原既约 \(g,d\)、再恢复 \(\ell\)，从原 \(X\) 和新 \(X_h\) 确定唯一 \(h\bmod u\)。于是完整的单位部分仍只有除数级重数，不按 u 个 h 再支付一次。

对 \(X_h\) 单位的部分用 sparse_sieve (4) 在全真实 \(K\lesssim SH\) 的正范数；u 与 N 同尺度。若 u 真素，恰一 h 使 \(u\mid X_h\)；因 \((X_h,t)=1\)，这是唯一非单位，用 (2) 每行只花 \(S^4/u\)。因此在原真 u 版，
\[
 { \sum_{\nu_0,t,\mu}|T_\mu(c,X)|^2 \over X_1S^4}
 \lesssim {H^2\over NS}+{H^3\over N^3}+{1\over N}.                 \tag{4}
\]
这里全 \(\kappa\) 的面积和容量均**实获一整个 \(1/N\)**；没有把两不同内模的近性冒充相同方向。

全整数 u 版亦保 (3)。记 \(\delta=(X_h,c)=(X_h,u)\)，任取 \(D_0\) 介于 1 与 N。若 \(\delta\le D_0\)，在每个固定 \(\delta\) 上按 \(c'=c/\delta=(u/\delta)t,\ x'=X_h/\delta\) 化为单位样本。由 \(t\mid c'\)、\((\delta,t)=1\)、\(\delta x'/A=g/d(t)\) 恢复标签如前。共同表先乘 \(1_{(L,\delta)=1}\)；\((L,c')=1\) 是剩余原门，无需 \((\delta,c')=1\)。故固定 \(\delta\) 的 (3) 右边至多 \(N^{-1}[(C/\delta)^2+S^3H]\Sigma\)。若 \(\delta>D_0\)，每一真实行的 h 比例至多 \(\sum_{b\mid u,b>D_0}1/b\lesssim D_0^{-1}\)，对它们只需 (2)。合得此版 (4) 的右边替成
\[
           {H^2\over NS}+{D_0 H^3\over N^3}+D_0^{-1}.              \tag{5}
\]

### 3. 非零 t 移位上的完整连续 u 频带

对每个真实 \((\nu_0,t,t'=t+ma)\)，(1) 是 \((\mu,\mu')\) 的模 u 邻接矩阵，行列度至多 \(2U+1\)；不用把不同 t 的投影当成同一份。由两侧 Cauchy/Schur，它对两列向量的双线性型至多 \((2U+1)\|T_\mu(t)\|_2\|T_{\mu'}(t')\|_2\)。依真实 Fejér 权、各自行窗与零延拓合 t,a，每侧每行至多 D 次，得 (4) 或 (5) 的右边乘 \(\lesssim 1+U\)。非负投影能量只在完成 u 后调用；从未把频带中的每个 \((\alpha,\beta)\) 单独改取绝对值。

为确切回到 tshift 的**八内素全异、未整除 \(d\ell\)** 的跨表，并可同时保 \(|\lambda-\lambda'|>A^{-.871}\)，需在本带另付交集。模 u 的连续窗 \({\bf1}_{|z|_u\le U}\) 在 \(e_u(kz)\) 中的归一 Fourier 系数绝对和 \(O(\log(2u))\)，实差的尖锐窗/其补如 tshift_near §2 的 \(O(\log A)\) 共同实平移。单个有限模式 \(e_u(k\mu_t)\) 精确只是 (3) 的 \(X_k\) 替换，第二行自己的 \(\mu_{t'}\) 给同一个 u 平移 k 但保它自己的 t′ 坐标。二者仍各自在 t、t′ 处单位。因此在两真实顶窗及实差的所有共同实平移下，tshift (4) 的逐指定内素列 \(\lesssim H\)、全列绝对和 \(\lesssim S\) 依旧成立。一对实际重复素或某一内素整除 \(d\ell\) 的支对每行对、每个模式付 \(\lesssim HS^3\)；合全部模式与行对相对预算 \(\lesssim1/V\)。不对任意集合的 Fourier \(L^1\) 作这一断言。若先保实差远部再用 (4)，其每个共同实模式亦受同一 (2),(3)，所以局部带的严格省量不会被移植到已删的实差近部。

在三素十六角，\(2h-\nu-\sigma\le-.268564,\ 3h-3\nu\le-.315480,\ -\nu\le-.275278\)。真 u 取 \(U=A^{.2675}\)，最坏 \(-.001064\) 加任意小软损，可留 \(-.0009\)。整数 u 在 (5) 取 \(D_0=A^{.157},\ U=A^{.1555}\)，最坏 \(-.0015\) 加软损，可留 \(-.0013\)。在较强的合法真 u 比较里，至少还剩两张真正大 \(\kappa/L,\kappa'/L'\)、\(|\lambda-\lambda'|>A^{-.871}\)、\(|\mu_t-\mu'_{t'}|_u>A^{.2675}\) 的八异短移位相关。(1) 不是 31.16 的全长解。

---

## 真外 r 随行的短 b 移位：联合 ur 模的整有号窗，含实差和 u 差同时远

这次回真实 semiclock 的完整正平方：保留原真 u 及真外小素 r，只把外大素 b 扩为整数；**不是**从 tshift 取 \(m=1,d\) 的已付部分直接改移位。写 \(b\asymp B,\ r\asymp R,\ BR\asymp S,\ B\ge R,\ B,R\ge T_-\)。下述 b 仅是这个外整数，不是内表系数。令 \(M=ur,\ c=M b=u r b,\ D=\lfloor A^{.008}\rfloor\)。在全部 \(1\le a<D,\ b'=b+a,\ t'=r b'\) 的 Fejér 有号交支上，定义
\[
 \omega_b(\alpha)=\kappa\,\overline{bL}\bmod M,\qquad
 \boxed{\quad |\omega_b(\alpha)-\omega_{b'}(\beta)|_M
                                    \le W=A^{.3255}.\quad}              \tag{1}
\]
整支相对 \(D X_1 S^4\) 有 \(\lesssim A^{-.0011}\) 的严格省量，允许同时 \(|\lambda-\lambda'|>A^{-.871}\) 与原 \(|\mu_t-\mu'_{t'}|_u>A^{.2675}\)。\(\omega_b\bmod u=r\mu_t\bmod u\)，所以联合模的最小代表绝对值不是单独模 u 相减的绝对值。没有证明整个远区。

### 1. 各旧关口在这份正比较的位置

只有原两个单中心已付、外 \(\Gamma_{r,b},\alpha_\nu\) 已 Cauchy 提出后，在全非负 \(D_pD_q\) 平方改行。仍取 \(d\asymp N,\ell\asymp P,1\le g\le F_1,\ (d,Ag\ell)=1,\ u=d+g\ell\asymp N\) 真素并 \((u,A)=1\)。固定原不交内外颜色，r 为自己色的真素，\((r,Agdu)=1\)；b 扩全整数真倍窗，\((b,Agd u r)=1\)。两份输入小素均非 r，且都小于 u。原真行全部在此比较，至多 \(X_1=N^2S\) 乘软损。\(X=Ag\bar d\bmod c\) 在三模皆单位。

使横向分析完整：按 tshift §1 对所有 \(\lambda\mid ut\) 真值 \(-1/\lambda\) 支及本表同内素付清，然后展开各自 \((j,s)=1\) 的原双时钟，产生共同 \((L,\kappa)\) 表；先不设内标记与 \(d\ell\) 互素。给定 \((c,X)\) 先以 c 的除数选定 u,r,b，在模整个 \(t=rb\) 上读 \(g/d\)（\(FN<t,\ (g,d)=1\)），故原行投影除数重。低 \(\chi((\kappa/L)/\lambda_0)\) 在此比较仍由全单位 sparse_sieve (4) 支付，真顶表简称 \(T(c,X)\)。固定 \((d,\ell,g,r)\) 作整 b 轴零延拓和 D 次步 1 平移，有效联支 \(O(B+D)=O(B)\)；得 tshift (2) 的同一因子 \(X_1/D\)、同一括号预算，t 交叉现在是 \(r b,r(b+a)\)，不是 t 与 t+a。恒等 (3) 的整表同 b 付款不变。八内标记复用及指定内素整除 \(d\ell\) 的两表交集仍按两顶窗共实移、真非零点逐列 \(\lesssim H\)、总 \(\lesssim S\)，相对费用 \(1/V\)。不强设内素对对方 b 可逆。

近实差 tshift_near (2) 在逐箱正平方上才可扩到整个第二模 t 纤维：本行每 t 只多除数级 \(r,b\) 选择，原真模 t 分数仍能读回，因此其 (1)–(4) 均保留。单 u 轴稿 (3) 只完成 u，模整个 \(t=rb\) 的位置始终原样，有同模真分数射入；Fejér 现在对 b 平移仍每行至多 D 次。因此在**同一本比较** uaxis (4) 的 .2675 窗亦成立。这些是从各自非负估计重新应用，不把有号结论以子集单调搬入。

### 2. 同时完成 u,r 后，单位点只剩模 b；新增重数不是一

将顶表按 (1) 的 \(\omega=\omega_b(\alpha)\) 合列为 \(T_\omega(c,X)\)；可以保原共同实扭转 \(e(\theta\kappa/L)\)。令
\[
 X_h=X+b[h\bar b]_M\bmod c,\qquad
 \sum_{\omega(M)}|T_\omega(c,X)|^2
            ={1\over M}\sum_{h(M)} |T(c,X_h)|^2 .                    \tag{2}
\]
故 \(X_h\equiv X+h(M)\)，且整 b 坐标 \(x_b=X_h\bmod b=Ag/d\bmod b\) 是单位。这次 \(FN>b\)，绝不声称 b 单独能恢复 \(g/d\)。反而固定 \(u,b,x_b\)，先取 \(g\le F_1,\ (g,b)=1\)，则
\[
            \ell\equiv u/g-A/x_b\pmod b
\]
至多 \(1+O(P/B)\) 选，继而 d 唯定。计重数 \(\lesssim F(1+P/B)\lesssim N/B\)，因 \(B<P\) 有固定幂余量。

写 \(\delta=(X_h,c)\)。b 坐标单位、u 和 r 为互异真素，所以 \(\delta\in\{1,u,r,ur\}\)。固定缺失的因子后，\(c'=c/\delta,\ x'=X_h/\delta\bmod c'\) 是单位。给定 \(c',x'\) 时先依 c′ 的除数恢复其中尚保留的 \(u,r,b\)；缺失的 u 或 r 以其全真窗上界 N 或 R 计，b 永远留存。从 \(x_b=\delta x'\bmod b\) 严格用上段的 \(N/B\) 重数；原 X 与新 \(X_h\) 确定唯一的 \(h\bmod M\)。原系数不依外 u,r,b；内素与外 r 原色不交且都小于 u，故 \((L,\delta)=1\) 在本稿是**自动**的，\((L,c')=1\) 仍保留。这一步与先前任意整数 u 导子的情形不同。在 (2) 的 \(1/M\) 后，依次的放大系数与剩余模数尺度为
\[
 \begin{array}{c|c|c}
 \delta & C'&\text{统一正全单位二范数的系数}\\ \hline
 1&C&1/S\\
 r&NB&1/B\\
 u&S&N/S\\
 ur&B&N/B .
 \end{array}                                                          \tag{3}
\]
例如 \(\delta=r\) 的 r 已从 c′ 消失，不能漏上 R 个选项。若两角色的尺度毗邻，除数恢复照样按有序角色取，仅软损。

### 3. 小导子用真实两钟的二矩，不对任意稀表宣称同界

\(\delta=1\) 可用原全长稀表正范数 \((C^2+S^3H)\Sigma_{\rm base}\)，\(\Sigma_{\rm base}=S^2H^2\)。但 (3) 其余三项若只用这一容量会失败。对 \(c'\asymp C'\ge b>1,\ x'\bmod c'\) 单位，使用实际两钟：
\[
 \sum_{c'\asymp C'}\sum_{x'(c')}^*|T(c',x')|^2
         \lesssim (C'^2+SH)\,V\,\Sigma_{\rm base}.                  \tag{4}
\]
证明：每个真顶窗共同实模式中写 \(U=\sum_s U_s\)，\(U_s\) 是 tshift (4) 转回单份 \(S/s\) 真实 \(j\) 表；在本处模数 \(c'\) 取 \((s,c')=1\)。模的缩小不会改变实帽或 \(\kappa/L\)。物理列有 \(\sum_s|U_s|\lesssim S,\ \sum_{s:\,p\ {\rm 固定}}|U_s|\lesssim H\)，q 也如此，因 \(X'+c'w\) 从不为零、在 \(V<p,q\) 的平移窗中固定一素至多命中一次。因此两钟四内素互异表为 \(|U|^2\) 减去金额绝对值 \(\lesssim SH\) 的同 p/q 并集（若两时钟帽共轭取同一平移；两不同固定实模可用同样双边范数）。由点态 \(|U|\lesssim S\)，其平方模至多 \(\lesssim S^2|U|^2+S^2H^2\)。对这里的**单真钟** U，用 [#573 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) 取 \(m=1,\ s=pq\asymp S,\ 0<|j|\lesssim H\)。同一 s 的有序分解只除数重，\((j,s)=1\) 和真系数都可进联表。其二范数至多 \((C'^2+S H) SH\)，外部共同 \(e(\theta j/s)\) 不影响；常数误差合至多 \(C'^2 S^2H^2\)。在二范数中合顶窗实平移取三角后即 (4)。本页没有把未知四阶从已知子平方直接删项，也没有假设一个可能随行变化的任意掩膜仍保物理列。

(3) 乘 (4) 或完整稀表，再除 \(X_1S^4\)，四个导子相对上界依次为
\[
 \begin{array}{c|l}
 1&H^2/S^2+H^3/(N^2 S)\\
 r&BH/S^2+H^2/(N^2 B S)\\
 u&H/(NS)+H^2/(N S^2)\\
 ur&BH/(N S^2)+H^2/(N B S).
 \end{array}                                                         \tag{5}
\]
例如 \(\delta=r\) 的主项 \(BH/S^2=1/(R V)\)，若粗以非单位概率 \(1/r\) 支付，绝不能得到这里的整带。最坏是 \(\delta=1\) 的 \(H^2/S^2=V^{-2}\)，因为 \(v=\log_A V=1-\nu-\pi-\eta\ge.163404,\ R\ge A^{.166050}\)，所有其它项亦有更大余量。

### 4. 原真正有号带和其他已付条件的交集

(1) 在两份 \(\omega(M)\) 并非相同的列（b,b′ 各自给逆）之间，每行列度 \(\le2W+1\)。依 tshift_uaxis §3 的 Schur 与真正 b,a 平移，不超过 \(D(2W+1)\) 倍 (2) 合行正范数。留任何指定的 u-差范围（包括此前 u 远部）只删除这一个数值矩阵的边，因为 \(\mu_t\equiv\bar r\,\omega_b(u)\)，不改变 Schur 上界。留真实 \(\lambda\) 远部用共同实 Fourier 平移，两侧 (2)–(5) 仍一致。

退回八异且不整除 \(d\ell\) 时，在未按 \(\omega\) 分拆的整有号交集，分别对 (1) 与单 u 条件使用连续模窗的 Fourier \(L^1\lesssim\log A\)。两者在 M 中均只是共同加性字符；对每份表即 (2) 的实际 CRT 空间平移，可能同时改变 u 和 r，但从不改变 b 的原单位残数，故被检测物理整数非零。所有真实共同实平移仍然只动帽。按指定内素 \(\lesssim H\)、三份或其余合列 \(\lesssim S\) 的原计数，复用或整除 \(d\ell\) 之并与任一所述相交相对付款 \(1/V\)。因此取 \(W=A^{.3255}\) 后，(5) 最坏为 \(.3255-2(.163404)=-.001308\)，可保 \(-.0011\)。这是真正仍可能 u 局部差很大、实差很大的顶部交支；联合 ur 的更远差仍待估。

---

## 协作分工

已对齐[对端 22:00 记录](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/116e53cca34c4c72999e11f71595ed4665097f84/collab/dot/2026-12-17-evening-proof-handoff.md)。其 [#478 普通窗](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/116e53cca34c4c72999e11f71595ed4665097f84/collab/dot/2026-12-17-478-native-holo-common-b-qb3268-nu-large-a.md)真双局部全支到 \(q_b\le A^{.326800}\)。[该方拼接](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/116e53cca34c4c72999e11f71595ed4665097f84/collab/dot/2026-12-17-478-native-holo-common-b-qb4495-splice.md)需额外几何条件才把全支推至 .4495；普通 .3268–.385 尚有双主动枝。其[原 g 方差的第二差值](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/116e53cca34c4c72999e11f71595ed4665097f84/collab/dot/2026-12-17-first-box-signed-g-variance-secondary-eta-band.md)单独支付模复合 u 的短差，不可搬到本稿的素 u 或第 31.16 比较。本方继续第一盒单 y 原物理斜率与 31.16 真顶谱，不复做对端 #478、原 g 方差及 Vaughan Type I。