# #478 原全纯共同 B：单位 b 的深小几何反完成

**范围。** 沿 [unit-h 双中心](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/c5399fb7)、[实窗与精确 μ 反演](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5eaee753) 及 [真 .287 比较](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5602fccb) 的同一个 #478(4) 高左低 D、原 L-new 全纯余件。只处理
\[
  0<\mathcal X\le A^{-.540000},\qquad (A,b)=(b,rs)=1,
  \qquad q_s=rs .
\]
好实窗是同一 \(U_b\mu_*\gtrsim A^{1-\delta}\)，其中 \(U_b\asymp|b|\asymp dQ,\ Q\asymp q_b,\ \mu_*=A^\omega B_0 p/Y,\ (\delta,\omega)=(10^{-8},10^{-10})\)。已证极小实窗另付。没有 q_b 上限；由此付掉本范围内先前 \(q_b>.287000\) 的部分，不能推出普通 \( \mathcal X>A^{-.540000}\) 高 q_b，也不处理此处的小非单位 b。原完全 primed 低度仍先在原整窗付款；不在本 q_b/几何掩码上重新调用低次数。小几何权≥4及权二非首项可沿已付 [742b481b](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/742b481b) 独立去掉。以下也可直接在真 \(J_1(x)\) 或真首项 \(x/2\) 上作，二者都以实际 x 除掉后用同一归一光滑度。

## 1. 共同 B 上的反向互反
固定原真四不同右素数 \(r,r',s,t\asymp S\)，\(p=rs\)，原 \(g\sim G\)、原 raw-n/u 实积分位置及允许的平滑模式，并按 \(E_{r'},E_t\) 分四支。写 \(j,i\in\{0,1\}\) 分别表示 r′、t 主动；被动分别带 \(-(r'+1)^{-1},-(t+1)^{-1}\)。旧 D 是原 ≤ \(A^{.001}\) 的单位 Möbius 因子，\(D\mid A,D\mid B\)。在单位 b 时 \(D\mid\mu\) 因 \(Bj_0+\epsilon b\mu=-A\) 自动成立。固定 \(d\asymp D_0=U_b/Q,\ \nu_0\ne0,\ |\nu_0|\asymp V=Y/D_0\)，令
\[
 b=\vartheta q_b d,\quad \nu=d\nu_0,\quad (\nu_0,q_bp)=1,\quad
 C_d=g\vartheta d,\quad
 \tau\equiv1\ (r),\quad\tau\equiv0\ (s).
\]
符号 \(\vartheta=\operatorname{sgn}b\)；原精确支撑给 \(m_*=\epsilon\vartheta d\nu_0\asymp Y>0\)，不另给硬 μ 切口。由 \(G<S,\ (b,p)=1,\ (A,p)=1\)，\(C_d\) 为 p 单位。

先在原双中性几何去掉 \(r\mid B\)（**在**取 conductor 前）。\(s\mid B\) 不可能：真 s 线和 h 单位推出 \(s\mid\mu\)，与行列式矛盾。若 \(r\mid B\)，先由 B 选 r 的除数级候选，\(a=\epsilon(B-gb)\) 为 r 单位，真 r 线 \(Jh\equiv a\) 若有解则令 h 一个单位类。原 [异常 b](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9909644c) §2 的 \((b,B,j_0)\) 绝对双曲线计数完全不改：取真 \(L_B\asymp B_0,\ L_j\ll(A+U_b\mu_*)/B_0\)，r′ 主动保留 \(a=r'\lambda\) 以取 \(L_a\ll B_0/S\)，被动用其真 \(1/(r'+1)\)；t 若主动从 B 取除数，若被动合调和权。h 的逐素先后严格按 unit-h 注的 weighted divisor 序：原 W 与 \(E_s^U W\) 保持 r 坐标，先在真短 \(h_0\) 上取 r 的一个类（质量 \(O_*(1+R_1/S)\)），后者再对 O(S) 个 s-coordinate lift 在实际非零载体上读取 s，抵其 \(1/(s-1)\)；\(E_r^U W\) 先由 \(h_0\mu-B\ne0\) 读取 s，再对 h 的 r-coordinate lift 选一个类，质量 \(O_*(R_1/S)\)。这里 raw \(h_0\mu=B\) 原本也可用旧零载体界；因 \(r\mid B\)、\(r\nmid\mu\) 时要求 \(r\mid h_0\)，即使不调用这个额外零也不增旧预算。双均值在 O(S²) 个 lifts 中选 O(S) 个，乘 \(R_1/S²\)，再由实际非零 s 载体计。因原子尺度 \(\omega_1=H_1/H,\ R_1=p/H_1\)，相对旧预算省 \(R^{-1}+S^{-1}\)。真原 λ/μ 尾只在这个绝对删减先截，反演的 signed 主图不截。用深小几何 \(\mathcal X\le1\) 仅缩小这些上界。故此后 \(B\) 可取 p 单位，\(r'\) 主动时 \(B\) 为 r′ 单位由 \(BJ=a\mu-Ag,r'\mid a\) 强制。

令 \(x=B-gb\tau\)，旧 \((x,|b|p)=1\) 在本支等价于 \((B,b)=1,\ (B-C_d q_b,r)=1\)。j Poisson 精确留下 \(1/Y\)、真 h 公共
\[
  {\cal H}(\eta)=\sum_{h\in U_p}W_n^\circ(h)e_p(\eta\bar h),
  \qquad\eta=-\epsilon\vartheta d\nu_0,
\]
以及下式左边的两相位。由模 \(q_b s\) 的 x 等于 B、模 r 的差为 \(-C_d q_b\)，一次 CRT 与普通互反精确得到
\[
 e_{p q_b}(-A\nu_0\bar x)e\!\left(\frac{A\nu_0}{p q_b B}\right)
 =e_B(A\nu_0\overline{p q_b})\,
 e_r\!\left(v\,\overline{B(B-C_dq_b)}\right),
 \qquad v=-A\nu_0 C_d\bar s .
\tag{1}
\]
特别是实相位已消掉；不能在 q_b Fourier 帽内再计一份它的导数。\(v\) 为 r 单位，\(\nu_0\) 可有两符号。

## 2. 真 q_b Poisson、外部字符和尖点
为 \((B,d)=1\) 取逐固定 d 的 \(a\mid d\) Möbius 列 \(a\mid B\)。\((A,b)=1\) 强制 \((a,D)=1\)，若 t 主动则 \(t\mid d\) 无项，故 t 与 aD 也互素。为 \((q_b,A\nu_0)=1\) 取 \(e\mid A\nu_0,(e,p)=1\) 的平方自由 Möbius 列；s 单位用独立 \(\delta_s\in\{1,s\}\) 的 AP 容斥，r 单位留在下述本地表。集合实际 N-th \(\nu_0\) 先固定，没有将 e 全体外取上界再对 \(\nu_0\) 乘重复损失。若 r′ 主动，则由 \(B\equiv C_d q_b\bmod r'\) 及 \(r'\nmid B\) 可先要求 \(r'\nmid d,q_b,e\)，而 \(g<r'\)。若 t 主动，则 \(t\mid e\) 空，因为 \(q_b\) 必与 B 互素。令
\[
 U=e\delta_s r'^{\,j},\qquad
 b_0=aD t^i,\qquad Q_*=p r U.
\]
\(q_b\bmod U\) 是一个类 q_0：模 \(e\delta_s\) 为零，主动 r′ 下 \(q_0\equiv B/C_d\bmod r'\)。B 真连续变量的整数行保持 \(b_0\mid B, (B,Q_*)=1\)：\((B,p)=1\) 上节已证；\((B,e)=1\) 是真实 \(e\mid q_b\) 与 \((B,q_b)=1\) 合成；r′ 主动已证 B 为单位。任一 \((b_0,Q_*)>1\) 列实际空，不作非共素 cusp 假设。

固定 B，将 r 表
\[
 F_B(q)=\mathbf1_{q\ne0,\,B-C_dq\ne0\ (r)}
 e_r(v\overline{B(B-C_dq)})
\]
按 \(\widehat F_B(\ell)=r^{-1}\sum_q F_B(q)e_r(-\ell q)\) 展开。用 \(y=(B-C_dq)/B\) 得
\[
 \widehat F_B(\ell)=r^{-1}\{e_r(-L) S_r(L,v/B^2)-e_r(v/B^2)\},\qquad L=\ell B/C_d\bmod r .
\tag{2}
\]
被减项是真禁止 q=0，并非一个常数。q_b 在模 \(BrU\) 作 Poisson。对整数对偶 \(k\) 只剩 \(\ell=-k/(BU)\bmod r\)，因此 \(L=-k/(UC_d)\) 与 B 完全独立。B 部分的 complete sum 为
\(S_B(k\overline{rU},A\nu_0\bar p)=S_B(k,A\nu_0\overline{Q_*})\)，另有
\(e_U(k\overline{Br}\,q_0)\)。该额外相位在 j=0 为 1，在 j=1 正好 \(e_{r'}(k\overline{C_dr e\delta_s})\)，亦不依赖 B。真实变换为
\[
 \frac{Q}{B U}\,\widehat\Psi\!\left(\frac{kQ}{B r U};B,d,\nu_0\right)\,
  \widehat F_B(-k/(BU))\,S_B(k,A\nu_0\overline{Q_*})
\tag{3}
\]
乘上述独立线性相位。这里 \(\widehat\Psi\) 是对 \(q_b/Q\) 的变换；\(BrU\) 完整和的 r 因子抵掉 Poisson 的 r，绝不再除 r。原 \(1/Y\)、\(\mathcal H\) 及外 \(\sqrt{KY/A}\mathcal X^2\) 都在 (3) 外另保留。

对非零 k，将 (2) 展为 \(\chi(B)\)。只有偶字符，且所有 k 共用 \(\sum_\chi \sup_k |c_\chi(k)|\ll1\)，不是点态 \(\ell^1_\chi\) 后换 Cauchy 次序。若 L 非零，Kl 项第 χ 个系数在前因子 \(e_r(-L)/r\) 内为
\[
 (r-1)^{-1}\sum_{\psi^2=\chi}\tau(\psi)^2\bar\psi(Lv),\quad
 \tau(\psi)=\sum_{z\ne0}\psi(z)e_r(z).
\]
这是先映 \(B\mapsto B^2\) 再对 Kl 的两独立变量作高斯和。被减项同理仅一个 \(\tau(\psi)\bar\psi(v)\)；若 L=0，Kl = −1，只改其平凡 χ，仍保留被减项。故各系数在 k 上一致 \(\ll 1/r\)，无论 \(k\equiv0(r)\) 或不是。若 k 恰为整数 0，直接由 (2) 得 \(|\widehat F_B(0)|\le2/r\)，留到 §4。

对 \(\mathcal L=b_0Q_*\)，两尖点 \(\infty,1/b_0\) 不等价，且对 \(\chi\bmod r\) 真奇异。证法是 [Drappeau, Lemma 4.3](https://arxiv.org/pdf/1504.05549) 的准确缩放：
\[
 S_{\infty,1/b_0}(k,A\nu_0;B\sqrt{Q_*})=
 \chi(B/b_0)e(A\nu_0 b_0/Q_*)S_B(kQ_*,A\nu_0).
\]
此处 \(S_B(kQ_*,A\nu_0)=S_B(k,A\nu_0\overline{Q_*})\) 由余类换元。固定的 χ 与 cusp 相位因子可原样拿出，不混用真假 \(\nu_0\) 尺度。(3) 的 \(1/B\) 因此正是新迹公式 \(1/(B\sqrt{Q_*})\) 乘 \(\sqrt{Q_*}\)，对 k=0 则仍为原 \(1/B\)。

## 3. 换尖点的非零 k 正谱比较
置 \(J_* = B_0 rU/Q,\ Z_*=\sqrt{A Y/(p B_0 U_b)}\)。所有同余模 AP 先固定，真实 \(\nu_0\) 是单个非零整数，第二尖点指标恰为 \(A\nu_0\)。对 \(|k|\asymp J_* w,\ w>0\)（两符号各自），Bessel 几何参数 \(\asymp Z_*\sqrt w\)。由真实 \(U_b\lesssim_* B_*/\mathcal X\)，\(B_*=\sqrt{A Y/K}\)，及 \(\mathcal X\asymp\sqrt{AKY}/(S^2 B_0)\)，有
\[
 Z_*\gtrsim_* \mathcal X,\qquad B_0Q\lesssim_* A V/(p\mathcal X^2).
\]
好实窗给 \(Z_*\lesssim_* A^{(\delta+\omega)/2}\)，并不假定 \(Z_*\le1\)。

真实 compact b/q_b/B scales 的归一导数先做：λ 相位中的
\(\lambda K/(rBg)=\epsilon K/(gP_o)-\epsilon\vartheta d q_b K/(P_o B)\)。
在有效档 \(dQ\,K/(P_o B_0)\lesssim_*1\)；全部 Schwartz 尾按真多项式高度先付款，也可让该量进同一个 Fourier 衰减。μ 反演后的 \(m_*= \epsilon\vartheta d\nu_0\) 在真紧窗口内，这一 \(\nu_0,d\) 固定后不增 B 或 q_b 导数。旧原小 \(\mathcal X\) 的整数阶真实核或权二首项除 \(\mathcal X\) 后归一各阶导数有界；好实窗 cutoff 由 \(|b| \mu_*/A^{1-\delta}\) 的倍率写，也不增失。令 \(X=4\pi\sqrt{A|k\nu_0|/Q_*}/B\)，以 \(B/B_0\asymp\sqrt{|k|/(J_*w)}\,Z_*\sqrt w/X\) 改坐标。一组共同且紧的 \((X/(Z_*\sqrt w),\,|k|/(J_* w))\) 帽可在第二坐标 Fourier 分离。其 Fourier 模式的总变差（含固定 4 次前坐标导数）至多 \(O_M((1+w)^{-M})\)，由原 q_b 变换在第一频率的 Schwartz 得；截止相交仅常数倍。这样每个模式保留 k 系数与同一 X-test，不能把 arbitrary b 位置系数假作光滑。

用 [Drappeau, Prop. 4.7](https://arxiv.org/pdf/1504.05549) 与 [Topaçoğulları, Lemma 2.7](https://arxiv.org/pdf/1512.05770)。前者在 ∞ 的任意 k 系数二范数上乘 \(T^2+\sqrt{q_0^{\mathrm{char}}}\,J/\mathcal L\)，后者对任意**单个** \(n\ne0\) 在 \(1/b_0\) 给 \(T^2+\sqrt{(\mathcal L,n)}\sqrt{q_0^{\mathrm{char}}|n|}/\mathcal L\)，以上可损任意小幂；尖点的 \((b_0,Q_*)=1\) 已核。两式都涵盖 Maaß、Eisenstein、全纯，不取 new-only，也不把原低度或原 spectral old 投影移到这个新级。两尖点不等价，无 diagonal。Drappeau Lemma 4.4 的 real transform \(O((1+|\log X|)\min(1,(1+X^{3/2})/(1+|t|)^3))/(1+X))\) 和 exceptional \(O((1+X^{-2|\Im t|})/(1+X))\) 对两符号均足；取几何 \(T\) 档，\(T^{-3}\) 吸收两平方根最多 \(T^2\)。\(|\Im t|\le\theta=7/64\)，当 \(w\le1\) 可收 \(Z_*^{-2\theta}w^{-\theta}\)（\(Z_*>1\) 的至多 \(A^{O(\omega+\delta)}\) 另付）；\(\ell^2(k)\) 给 \(\sqrt{J_*w}\)，故小 \(w\) 可和。较大 w 的多项式变动由真 Schwartz 衰减付。

这里 \(q_0^{\mathrm{char}}\mid r\)，绝非无 nebentypus 费用。令 \(L_{\rm bas}=r^2 s r'^{\,j}t^i\)。第一个长列误差至多
\(\sqrt r\,J_*/\mathcal L\le \sqrt r\,B_0/(p Q t^i)\)；e、\(\delta_s\) 在 J*/level 里完全抵掉。固定指标的 gcd 严格有
\[
 (\mathcal L,A\nu_0)\le a D e\cdot(\nu_0,r'^{\,j}t^i);
\]
r 与 s 无贡献因为原 \(p\nmid A\) 且 \((\nu_0,p)=1\)，a,D,e 全因子在分母只帮助。故第二项至多 \(\sqrt{r A V}\sqrt{(\nu_0,r'^{\,j}t^i)}/L_{\rm bas}\)。用 \(m=(\nu_0,r'^{\,j}t^i)\) 分四种真实 mark，至多在 Cauchy 后多 \(m^{1/4}\)。无需假设 A 与新级互素，无需先分离 \(\lambda(A)\)，也没有丢掉 \(\chi(B)\)。
 
真 \(d,\nu_0\) 只到此以后才相加。对固定四素数及 raw 积分，\(\omega_1^2\|W_n^\circ\|_2^2\ll_*R\)。按 \(\nu_0\) 的 mark m，非零积 \(d\nu_0\) 属 m 倍数且在 \(O(Y)\)，每积仅 divisor-level 表示，m 为 p 单位。complete p Parseval 和 Cauchy 直接给
\[
 \sum_{d,\nu_0:\,m\mid\nu_0}\omega_1\,|{\cal H}(-\epsilon\vartheta d\nu_0)|
 \ll_* (Y/m)\sqrt R\,\sqrt{1+pm/Y}.
\]
因 \(Y\gtrsim_*p A^{.144}\)，再乘 \(m^{1/4}\) 仍 \(\ll_*Y\sqrt R\)；这不要求固定 \(\nu_0\) 的 a 或 e 系数与 d 平滑独立。恰相反，这些系数和 Cauchy 的上界已在固定 d、\(\nu_0\) 时付清。所有 a、e、D 分支逐点仅除数级，真原 g 权是 \(\sum_{g\sim G}1/g\)。

## 4. 整数 k=0 独立付，及原预算
在 (3) 的 k=0 仍保留 \(1/B\)，Kloosterman 是 \(c_B(A\nu_0)\)。对固定非零 \(\nu_0\)，任意 B 档
\[
 \sum_{B\asymp B_0}|c_B(A\nu_0)|/B
 \le \sum_{u\mid A\nu_0}u
     \sum_{\substack{B\asymp B_0\\u\mid B}}B^{-1}\ll_*\!1.
\]
若整数区间有项，则 \(u\ll B_0\)，故这在真实 +1 端也不另损；不需要 Möbius cancellation。除原 Q/U 外还有 \(|\widehat F_B(0)|\le2/r\)。允许放宽主动 t 的 B 密度和 b₀ 旧门，但 U 内仍含 \(r'^j\)，被动权绝未删。把 e、a 真除数求和、\(Y\sqrt R\) 和四标签合起来，除允许 \(RA\sqrt{KY/A}\) 后，这条至多
\[
 O_*\!\left(\mathcal X^2 S^{1+i}Q/(A\sqrt R)\right)
 \ll_* S^2 B_*\,\mathcal X/(A\sqrt R).
\tag{4}
\]
没有从带 \(1/(B\sqrt{Q_*})\) 的已切换表达生造 k=0 对角项。

对 k 非零，(3) 的新迹 prefactor 乘 \(\ell^2(k)\) 为
\(Q\sqrt{Q_*}\sqrt{J_*}/U=r\sqrt{p B_0Q}\asymp S^2\sqrt{B_0Q}\)；这严格消掉所有 e、\(\delta_s\) 的算术“加长”。合真正四标签 \(S^4\)、被动价 \(S^{i+j-2}\)、真 \(1/Y\) 及不带其他税的 \(Y\sqrt R\)，仍除 \(R A\sqrt{KY/A}\)，得到
\[
 O_*\left[\frac{S^{4+i+j}\sqrt{B_0Q}}{A\sqrt R}
 \mathcal X^2 Z_*^{-2\theta}
 \Big(1+\frac{\sqrt{rAV}}{L_{\rm bas}}\Big)^{1/2}
 \Big(1+\frac{\sqrt r\,B_0}{pQ t^i}\Big)^{1/2}\right].
\tag{5}
\]
原谱到物理总因子仍是 \(O_*(zK/(FS^2))\le O_*(1)\)，与已验共同 B 相同；完全不同的交换级没有第二次拿原 Arch 收益。

按 \( \log_A R=\iota,\ v_{\max}=4\sigma-h_0+.003200,\ \beta_{\rm tr}=1-\pi-\eta+\sigma+.001600\) 及 \(\log_A(B_0\mathcal X)\le\beta_{\rm tr}\)，令
\[
 g_s=\frac14\max(0,\sigma+1+v_{\max}-2(3+i+j)\sigma).
\]
对 (5) 的最后括号以 1 或根号第二项分开；依次用 \(\sqrt{B_0Q}\lesssim_*\sqrt{AV/p}/\mathcal X\) 及 \(\sqrt{B_0Q}\sqrt{\sqrt r B_0/(pQt^i)}\asymp B_0/S^{3/4+i/2}\)。两对数上端是
\[
 (3+i+j)\sigma-(1+\iota)/2+v_{\max}/2+g_s-.540000(25/32),
 \qquad
 (13/4+i/2+j)\sigma+\beta_{\rm tr}-1-\iota/2+g_s-.540000(25/32).
\]
这里仅一次用了 \(Z_*^{-2\theta}\lesssim_*\mathcal X^{-2\theta}\)；\(\mathcal X^{25/32}\) 在更深档可几何和。式 (4) 可用真的 \(K\gtrsim_*A^{.024800}S^2\)。原 64 独立 exact corners 相对的两个 (5) 及 (4) 最大分子依次为（分母 \(4\cdot10^6\)）
\[
\begin{array}{c|r r r}
 (i,j)&(5)\text{ 的 }1&(5)\text{ 的长项}&(4)\\\hline
 (0,0)&-611172&-997665&-3021960\\
 (0,1)&-315862&-702355&-3021960\\
 (1,0)&-315862&-997665&-3021960\\
 (1,1)&-20552&-702355&-3021960 .
\end{array}
\]
真 mode 算法上述至多固定 4 阶 x 导数（+Schwartz 去 k/q 两远尾）和 \(Z_*\lesssim_*A^{(\delta+\omega)/2}\) 的固定微小损失；沿已有 real 窗 .0000101 保守余量仍留 >.0051。任意小 \(A^\varepsilon\) 损失先取足够小。旧独立大 C Weil 尾仍可保持：例如单纯原 Petersson Weil，在完全光滑 k,m（先以 m 的除数去 Weil gcd）及 \(C=rB\) 真 \(t\mid B\) 上给同一尺度 \(S^{1/2}(KY)^{3/4}A^{-1/4}\mathcal X^{1/2}\)，其 X 前最大指数 .400768，仅靠它需要约 \(\mathcal X<A^{-.802}\) 的严格阈值。本文没有用这条粗界来覆盖 \(\mathcal X\asymp A^{-.540000}\)，或断言粗界是最优；任意更远有限 Weil 尾可独立照旧先去，交叠处取任一 bound。

结论：在原 true both-local、**单位 b** 的共同 B，同一真实权二首项/holo top，深小 \(\mathcal X\le A^{-.540000}\) 全 q_b 付掉。这个深窗及原 .287 带均不估普通高 q_b；不推整个 #478，也不推冻结命题。

[Exact CRT, finite Fourier rows and rational corners](check_478_native_holo_deep_qb_switch.py).
