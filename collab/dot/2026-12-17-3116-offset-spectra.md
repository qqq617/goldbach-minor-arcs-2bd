# 31.16 共同相位的谱归约与第一盒中心乘法矩

接 [18:04 共同谱交接](./2026-12-17-3116-common-spectra.md)。这是三个不同的充分比较，各自按本支的原归一计，不能叠加付款。

- **真二素，合法单尖点。** 原有号式保留 \(g\) 类后，只在正量补 \(c\)，得到 \(r=1\) 的真完全和。移植已有变层谱平均时重做初始同尖点步骤；在这份自由 \(c\) 比较中，全频上界从 \(+.106856\) 降到 \(+.021787\)，回到原 #417 全长的经典单标记尺度，并非改进该旧全长上界。对全部 \(K\)，短 \(|j|\lesssim N A^{-.057}\) 已有负幂；最后真正的大 \(j\) 联动未估。
- **真三素，保留倒数偏移。** 十四矩与真实第四矩一起支付指定短频、非单位及大/小值尾；随后仅在同一 \((t,j\bmod t)\) 合真实系数。重复 \(u\) 或 \(j\) 的并集已付；两者均异仍需要平方节省 \(.006734\)。另用完整 \(j\) 帽起一个替代比较：八枚内侧真素标记任有复用的精确并集及重复坐标，平方余量 \(-.017037\)；八枚全异仍开。全帽不接前述频率删项，也不是上一批的 \(XZ\) 坐标平方。
- **第一盒，真实中心双乘法矩。** 单个 \(g\) 的第二个完整中心矩达到对角尺度，非零倍差相对该矩省约 \(A^{-.0407}\)。合入原第一个矩后仍缺 \(\sqrt G\)，并未改善原方差最好的整体上界。这里保留真 \(XY\) 标签和真实双积锁，不把它当成第一盒闭合。

**18:34 分支对齐。** 对端 [最新交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/4cf8f3424573c4b27cfaea7cc2302ab0f9598c41) 的 #478 全本原字符估计只付辅助极点，规则高导子仍开；其第一盒高谱投影在同一真实 CRT 上付更宽近提升和完整相对角重合，不能推到任意相邻角、密集互补或本页的中心乘法矩。对端原权高谱八异迹与本页的 31.16 三素全逆频八标记比较也不是同一个平方。

---

# 31.16 真二素：保同一 g 的两列 d,d′，自由 c 后单尖点的全频条件

**范围。** 从公共 b 矩阵稿 (4) 的完整迹（也可从 #517 (3) 原分离模式）另做正平方，先保留 \(u-d=g\ell\)，再扩大 \(c=u t\)。这不是匹配稿 (1) 的平方，不能将匹配稿的同标费用移到这里。这里的两份右频 k,k′ 独立，\(\ell=(u-d)/g\) 的范围为整段，矩阵稿 §1 已在相同正列上把其余外权用包络取掉。余下单尖点高频尚未估过。

## 1. 选择正平方，及一个已撤回的归一

沿矩阵稿 §§1–3，\(u,d\sim N,\ t,s\sim S\) 均为不整除 A 的真素数，\(u\ne d,\ t\ne s,\ C=NS,\ F=N/P,\ H=NPS^2/A\)，\(u-d=g\ell,\ \ell\sim P\) 正整数。该稿 (4) 由两有限相位合并后，模 \(ut\) 的相位是 \({\rm e}_{ut}(-A g k\overline{d s})\)。只使用该稿从实帽归一矩形 Fourier 展开所得模式，于是可保留
\[
 \mathscr T=\sum_{g,u,d,s,t}\alpha_u\,\rho_d\,\gamma_t\,\beta_s
       \sum_{0<|k|\lesssim H}\psi(k/H)
                        {\rm e}_{ut}(-A g k\overline{d s}),           \tag{1}
\]
其中保上述真门，g 另有一有界权。\(c_{s,k}=\beta_s\psi(k/H)\) 可按分离模式取，并不主张对任意 s,k 联合表。取 \(|g|\asymp G\ll F\) 的一段和固定符号；负号可共轭，以下 g 正。先把 \(gP\le u-d\le 2gP\)（端点按原段）在差值 \(u-d\) 上用一维 Fourier 分开。可取模数固定为 \(O(N)\) 且大于两倍最大差，区间归一 Fourier 系数的绝对值由 \(\min(1,1/|j|)\) 至常数（取非零居中 j）控制，包络总质量仅对数，统一于 g。分离后 \(u,d\) 只需同一模 g 的类，其他权都按所在单列保留。若补出 \(u=d\) 会出问题，则先分成两个不交的 u,d 窗：对 \(gP\asymp GP\) 可把 u、d 轴切成宽度 \(c_0 GP\) 的相同网格，保留差值窗相交的窗对，两端不交，每个窗只有有界多个伙伴。亦可直接在 (1) 删除 \(d\mid ut\) 的项（原真门下没有），此后连此网格都不必用，因为 \(u=d\) 时该门自动为空，下文采用后者。

**撤回的另一条尺度。** 若固定 u，只在真 s,t 轴做 Cauchy 和扩表，则异 d,d′ 支对 s 作 Poisson 的系数为 \(S/(ut)\)，对应 [#295 (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md) 的 \(r=dd'\)，核归一是 \(1/(\sqrt r\,ut)\)。必须付 \(S\sqrt r\) 而非 S。故顶频诊断 \(\nu/2+h-\sigma\le-.025755\) **撤回**，真正的顶频比较是 \(3\nu/2+h-\sigma\le+.249543\)。本稿后文的 \(r=1\) 是重做平方，不是删除这个 \(\sqrt r\)。

回 (1)。外取 \(g,u,t,s\) 作 Cauchy，代价 \(\lesssim G N S^2\)。原 \(c=ut\) 在给定 c 后由真素性和 \(N\ll S\) 唯一，i 是 \(u\bmod g\)，且 \((c,s)=1\)。仅在此时右端的完整正平方才可把 c 和 s 放到所有整数、i 放到所有类，不把真乘积权当成光滑。固定两份非负整数轴光滑大权 \(w,z\)，支于对应正倍区间，覆盖原窗。于是
\[
\begin{split}
 \frac{|\mathscr T_G|^2}{N^4 S^4}&\lesssim\frac{G}{N^3 S^2}\,\mathscr U_G,\\
 \mathscr U_G&=\sum_{g\asymp G}\sum_{i\bmod g}
  \sum_{(c,s)=1} w(c/C) z(s/S)
   \left|\sum_{\substack{d\sim N\ \mathrm{prime},\ d\nmid A c\\ d\equiv i\pmod g}}
        \rho_d\sum_{k\ne0}\psi(k/H)
                         {\rm e}_c(-A g k\overline{d s})\right|^2 .   \tag{2}
\end{split}
\]
\(\rho_d\) 可含 g 所定的差值模式，仅需在同一 g 内与 c,s 无关；其余帽亦可先取上述共同模式。可用对数多个 G 段再合并。前外权各自只用包络，不保留 \(u\bmod g\) 与光滑 c 的虚假函数关系。

## 2. 两份 d 相同的全项

若 \(d=d',\ k=k'\)，总计 \(\lesssim G C S N H\)，乘 (2) 前因子为 \(G^2H/N\)。若 \(d=d',\ k\ne k'\)，记 \(B=A g(k-k')\)。互反得
\[
  {\rm e}_c(-B\overline{d s})={\rm e}_{d s}(B\bar c)\,
                                      {\rm e}(-B/(c d s)).
\]
实移位尺度至多小幂，因 \(A F H/(N^2 S^2)=1\)。在 c 上按模 ds 的单位类 Poisson，因 \(ds\asymp C\)，由 Kloosterman 的 Weil 界和任意阶尾给 \(\lesssim\sqrt C (B,s)^{1/2}\)。这里 \(d\nmid B\) 因 \(d\nmid A,\ |k-k'|,g\ll d\) 且都非零；s 未必素，合 s 用
\(\sum_{s\asymp S}(B,s)^{1/2}\lesssim S\)，由非零 B 的除数计。相对 (2) 费用
\[
             \lesssim\frac{G^2 H^2}{N\sqrt C}.
\]
两项在十六端点分别至多 \(A^{-.010056}\)、\(A^{-.144358}\) 至小幂。

## 3. 两份 d 不同的精确核

固定 \(d\ne d'\)，记
\[
         q=d d',\quad K=k d'-k'd,\quad a=A g .
\]
\(K\ne0,\ (K,q)=1\)，因 \(0<|k|,|k'|\lesssim H\ll N\) 且 d,d′ 真素。每个 K 唯一恢复 k,k′，且 \((a,q)=1\)。i 合计恰留下 \(d\equiv d'\bmod g\)。先用互反再完成 c，单位门是 \((c,q s)=1\)，不要求 \((q,s)=1\)。固定 K 的 c,s 和恰为
\[
  C\sum_{s\ge1}\frac{z(s/S)}{q s}
        \sum_{j\in\mathbb Z} S_{\rm Kl}(a K,j;q s)
                \mathcal W\!\left(\frac{a K}{C q s},\frac{C j}{q s}\right),
 \qquad
       \mathcal W(v,y)=\int_0^\infty w(x){\rm e}(-v/x-y x)\,dx .       \tag{3}
\]
这里 \(S_{\rm Kl}(m,n;b)=\sum_{v\bmod b}^*{\rm e}_b(m\bar v+n v)\)。首参实尺度至多小幂，故 \(|j|\lesssim N\) 之外任意阶可截。\(j=0\) 的 Ramanujan 给 \(\le(aK,qs)=(aK,s)\)，故 (3) 的这一支 \(\lesssim C/q\)。每个 g 的同类异 d 对不超过 \(O(N^2/g)\)，合 g 只 \(\lesssim N^2\)，合 k,k′ 后乘 (2) 前因子只 \(\lesssim G H^2/(N^2 S)\)。这是异 d 的零频，与 §2 不重复。

## 4. 单尖点界及可付的乘积短区

取 \(j\ne0\)，分两符号及
\[
           |K|\asymp X N H,\qquad |j|\asymp Y N,\qquad
           (NH)^{-1}\ll X\lesssim1,\quad N^{-1}\ll Y\lesssim1 .
\]
s 权、(3) 实帽及分段可先按 \(K/(XNH),j/(YN)\) 和 Bessel 变量
\(4\pi\sqrt{|a K j|}/(q s)\) 分离，后者尺度 \(Z\asymp\sqrt{(G/F)XY}\)。确实把 \(s/S\) 表成两个归一频率乘积平方根除以归一 Bessel 变量、再乘有界正比例；在原紧支内各固定阶导数至多小幂，任意阶尾亦可保证 Fourier 模式可和。按 #295 (3) 的层 \(q\)、\(r=1\)，第一短列为 j，另一列以 K 为标号，系数是 \(\psi(k/H)\overline{\psi(k'/H)}\) 乘相应模式，唯一性已证。其支集大小
\[
       B_X\lesssim H(1+XH),
\]
因为每 k 只给长度 \(O(XH)\) 的 k′ 窗。又 \(\sqrt{A G}/q\lesssim1\)，最坏指数 \(-.026785\)。所以每对 d,d′ 合 K,j 的此块 (3) 至多
\[
      \lesssim C\,((G/F)XY)^{-\vartheta}
                    \sqrt{N Y B_X}\sqrt{1+H X Y},
                 \qquad \vartheta=7/64 .                            \tag{4}
\]
与 #295 的 s（层整除数）不同，本稿 s 是 \(q s\) 的自由商，不将原真素数限制偷放回 (3)。合并同类对和 (2) 的前因子，因 \(G(F/G)^\vartheta\le F\)，有

* \(X\ge1/H\)：比例
\[
   \lesssim (F\sqrt N H/S)
                   \big((XY)^{1/2-\vartheta}
                          +\sqrt H(XY)^{1-\vartheta}\big).
\]
* \(X<1/H\)：用 \(X\gg1/(NH)\)，比例
\(\lesssim(F\sqrt{NH}/S)(NH)^\vartheta\)。

在 \(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0=.166050,.172850\)，
\(f=\nu-j_0-\eta,\ \sigma=\pi-j_0,\ h=2(\pi+\eta)+f-1\) 的十六端点，第二支最坏 \(-.014554625\)。第一支当 \(XY\le A^{-.121}\) 时两项最坏 \(-.025478625,-.000909625\)。可只取完全在此范围内的平滑倍段，或令边界段的 \(XY\) 至多多固定倍数，二者无异。所有小幂先取合计低于 .0003。此为**异 d、非零 j 且乘积在短区**的有号估计，不用于 §2 和 j=0。

第一支在顶段 \(X,Y\asymp1\) 时 #295 给的最坏指数是
\(f+\nu/2+3h/2-\sigma=+.106856\)（指全框最大值）。即便只将 \(\sqrt{1+HXY}\) 当作 1，仍剩
\(f+\nu/2+h-\sigma=+.021787\)。因此余下充分目标是：在 (2) 准确归一下，合并 \(g\asymp G\)、\(d\ne d',\ d\equiv d'(g)\) 及 (3) 的 \(j\ne0,\ |jK|\gtrsim N^2 H A^{-.121}\)，保留 \(\rho_d\overline{\rho_{d'}}\) 与 k,k′ 两频系数的有号和省固定幂。这里只完成归约和上述指定分支。

---

# 31.16 真二素：自由 c 单尖点上重做均衡差值谱平均

**结论。** 在前稿 free_c 的正平方 (2) 内，非零 j、异 d 的 (3)，按 **全部** K 求和时，\(|j|\lesssim N A^{-.057}\) 相对 (2) 的指数至多 \(-.000478625\)（未计任意小幂）。全长 j 的最坏上界由 \(+.106856\) 降为 \(+.021787\)，仍非闭合。只用现有书面谱输入，不移用其他正平方的支付。

## 1. 输入与尺度

固定 Codex [#287 §§1–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/287-the-spectral-bound-for-the-balanced-difference.md)，此前置 [#283 (7)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/283-voronoi-on-the-difference-of-two-frequencies.md)、[#286 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/286-averaging-over-one-prime-of-the-level.md)。原 #287 (2) 的几何和在两不同尖点，本稿**不直接引用其结论**，而在 [#295 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md) 降模前 \(r=1,\ s_{\rm cusp}=q\) 的几何和上重做 #287 §2，得到完全相同的谱余式 (6)，再用其 §§3–5 的论证。原 (1) 可从 #517 (3) 有号和直接分离；不适用于已逐外位置取绝对值的 #517 (4)。

沿 free_c：\(C=NS,\ F=N/P,\ H=NPS^2/A\) 至固定对数幂，\(1\le G\ll F\)。在 (3) 去掉公共因子 C 后，设 \(\mathcal K_{g,d,d'}\) 是
\[
 \sum_{j,n\ge1}a_j b_n\sum_{s\ge1}\frac{S_{\rm Kl}(B n,\pm j;q s)}{q s}
   \Phi\left(\frac{4\pi\sqrt{B n j}}{q s}\right),\quad
   q=dd',\quad B=A g,\quad g\asymp G,\quad g\mid d-d',
\]
其中 \(d\ne d'\sim N\) 均真素数且 \((q,A)=1\)，故 \((B,q)=1\)。按符号分开，\(J\asymp |j_{\rm old}|,\ K_1\asymp|k d'-k'd|,\ K_0\asymp NH\) 取足够大常数使 \(K_1\le K_0\)，
\[
 Y=J/N,\quad D_K=K_0/K_1,\quad
 a_j=W(j/J),\quad b_n=\chi(n/K_1)
   \sum_{\substack{k,k'\ne0\\k d'-k'd=\iota n}}\psi_1(k/H)\psi_2(k'/H),
 \qquad\iota=\pm1.
\]
同时反转 Kloosterman 两参数不变。#287 符号 \(S,f,s,s',h,h',K\) 在此分别为 \(N,g,d,d',k,k',K_1\)；本文 s 是模数的自由商。测试 \(\Phi\) 的支距
\(Z\asymp_{\log}\sqrt{(G/F)Y/D_K}\)，因 \(A F H\asymp_{\log} N^2 S^2\)。按 free_c §4 用 \(n/K_1,j/J\) 和归一 Bessel 参数分离整个原实帽，包括 \(z(s/S)\)；由 \(s/S\) 的精确表达，连续比例及 \(q/N^2\) 只进入光滑系数，权的尺度化有限阶导数在原 #517 模式可取固定对数幂。若用任意小幂截 Fourier 等模式，按 #287 §2 顺序先定目标损失、所需衰减阶及内谱高损失，后取截断幂充分小；亦可先对所需有限阶导数的多项式增长作归一，再用原高阶衰减相加。不能把 \(a_j\) 换为任意粗糙权。两列 k 轴在原实数零点邻域仍有同一光滑帽，仅整数零点另删。

## 2. 从两尖点到同一尖点：核实 #287 (3)–(6)

取 #295 §1 所引 Pascadi 引理 B、D、G、H 与命题 E 的几何/谱归一。\(r=1\) 时广义模数正好为 \(qs\)（无 \((s,q)=1\) 门），权为 \(1/(qs)\)。尖点 \(1/q\) 与 \(\infty\) 由 \(\left(\begin{smallmatrix}1&0\\q&1\end{smallmatrix}\right)\in\Gamma_0(q)\) 等价，可直接取同一 \(\infty\) 的经典 Kuznetsov；两端 \(\mu=1/q\)，没有初始 Fricke 相位。谱 Bessel 费用
\[
 \mathcal Z=1+\big((F/G)D_K/Y\big)^\vartheta,\qquad\vartheta=7/64
\]
外加任意小幂，谱高截在充分小幂（#287 §2 引理 D 与 Bessel 方程分部）。#287 (3) 的计数不变：\(\#\mathcal P\lesssim N^2\) 因 \(d\ne d'\) 且 \(g\mid d-d'\)；\(\|b\|_2^2\lesssim H^2(1/H+1/D_K)\) 因 \(H\ll N\)，给定 n 从模 d 读回 k，给定 k 后 \(k'\) 有 \(O(1+K_1/N)\) 种。

用 #283 §1 的平方和归一：平凡特征、Petersson 正交归一的完整层外 Hecke 本征基，Maaß 记 \(R_\varphi(n)=\rho_\varphi(n)/\sqrt{\cosh(\pi t_\varphi)}\)，含所有旧空间。全纯权 \(\kappa\) 用 \(\sqrt{(\kappa-1)!}(4\pi n)^{-(\kappa-1)/2}\psi_\varphi(n)\)，连续谱按 #287 §2 换到层外本征基。负号用反射/奇偶分组。#287 (4) 不涉第二尖点，即
\[
 R_\varphi(Bn)=\sum_{v\mid(B,n)}\mu(v)\lambda_\varphi(B/v)R_\varphi(n/v).
\]
全纯、连续的 \(|\lambda_\varphi(B/v)|\le\tau(B/v)\)，分别在两列用引理 H 即够，因 \(J,K_1\lesssim q\)。Maaß 的 \((j,q)>1\) 至多 \(O(J/N)\) 个，(4) 后按 v 分开用引理 H，损失至多 \((AF)^\vartheta/\sqrt N\lesssim1\) 相对 \(\sqrt J\|b\|_2\)。零谱单独常数函数没有非零 Fourier 项。

对余下 Maaß，第二尖点处 **原** \(R_{\varphi|W_q}(j)\) 变为 \(R_\varphi(j)\)。层外本征关系
\(R_\varphi(j)=\lambda_\varphi(j)R_\varphi(1)\)，
\(\lambda_\varphi(B/v)R_\varphi(1)=R_\varphi(B/v)\)
均适用于旧空间；没有除以第一系数，若它为零则该项为零。共轭位置用层外本征值实性。先将每位置、v、谱上的外系数取包络，再 Cauchy，首平方以引理 G 得
\[
  \sum_{\mathcal P}\sum_{v\mid B}\sum_\varphi^{V_0}|R_\varphi(B/v)|^2
    \lesssim N^2 (1+\sqrt{AF}/N^2)\lesssim N^2 .
\]
这是 #287 (5) 的唯一尖点变化。另一平方**恰为** #287 (6) 左侧：
\[
 \sum_{\mathcal P=(g,d,d')}\sum_{v\mid A g}\sum_\varphi^{V_0}
 \left|\sum_{(j,q)=1}a_j\lambda_\varphi(j)
               \sum_n b_{vn}R_\varphi(n)\right|^2 .                  \tag{1}
\]
若因奇偶/符号先分谱，可在此正平方中扩完整低谱。在这里没有任何残余的初始 \(W_q\)，不要求 \((v,g)=1\)。

## 3. (1) 的长列、短标签和层平均

写 \(R=N/H\)。本框 \(N^{1/3}\lesssim R\lesssim N^{3/5}\)。#287 (7) 只用层外 j 和层 q 的大筛：对长为 T 的第二列 \(c_m\)，每个位置、v 的谱平方和
\(\lesssim J(1+JT/q)\|c\|_2^2\)，包括该端用同一层 Atkin–Lehner 算子后的列。故 \(K_1/v\le N\) 已付，费用除以 \(JH^2\) 后为 \(O(1/H+1/D_K)\) 至小幂。若 \(K_1/v>N\)，为用 #283 临时恢复 k 或 k′ 的零轴，各有 \(O(K_1/(vN))\) 个位置，由上述大筛费用除以 \(JH^2\) 后 \(\lesssim 1/D_K\)。

长列设 \(\beta=vD_K\lesssim H,\ M_*=N^3v/K_1\asymp NR\beta\)。#283 (7) 的零模式 \(W_q\) 是**此时新产生的**，长度 \(M_*/N\)，前因子 \(HN/M_*\)。非零模式的尖点由 \(x\equiv\iota rv\overline{d'}\pmod d\) 给出，变换后是 \(W_{d'}\)、相位 \({\rm e}_d(\mp\iota\overline{rv}\,m)\)，长度 \(M_*\) 而非 \(M_*/N\)，前因子 \(H\sqrt N/M_*\)。此处 \(0<|r|\lesssim R\ll d\)。按 #287 §4，在 \(T\asymp m\) 小块的变换权另有 \(\max(1,M_*/T)^\vartheta\)（零模式以 \(M_*/N\) 替换）。零模式及非零的 \(T<N\) 块用 #287 (7)、(10) 和模 d 完整正交后，每位置、v 除以 \(JH^2\) 分别 \(\lesssim 1/(R\beta),1/\beta\)。至此仍可逐位置用 \(\tau(A g)\lesssim1\)。

对 \(N\le T\lesssim M_*\)，先固定 \(d,v\)。按 #287 (9) 在 \(j/J,m/T,r/R\) 共用 Fourier 帽，提掉归一的谱权和连续比例，使余项真为
\[
 \sum_{(j,dd')=1} F_1(j/J)\lambda_\varphi(j)
 \sum_m G_1(m/T) R_{\varphi|W_{d'}}(\pm m)
       \sum_{0<|r|\lesssim R}u_r\,{\rm e}_d(\mp\iota\,\overline{rv}\,m).
\]
\(F_1,G_1,u_r\) 对 \(g,d',\varphi\) 均共同；\(W_{d'}\) 只在第二列，因酉且与层外 Hecke 交换，对完整平方谱和可按 #286 (1) 去掉。不是将旧向量点态当作新向量符号。此时才可在正和中对固定 \(d,d',v\) 以
\[
   \#\{g\sim G:g\mid d-d',\ v\mid A g\}\le\tau(|d-d'|)\lesssim1
\]
合计所有 g，并放宽 \(d'\ne d\) 的素数窗；原 \(d'\nmid v\) 已不影响相位。特别没有将不同 g 的截断误当共同标签。#286 (1) 给固定 \(d,v\) 合 \(d'\) 后的费用除以 \(N J H^2\)，令 \(u_*=T/M_*\)，为
\[
 \lesssim \frac N{M_*^2}\, T R \left(1+\frac{N^{1/4} T}{N^2}\right)
                 \max(1,M_*/T)^{2\vartheta}
 \lesssim \frac1{v D_K}+\frac{N^{1/4}}H .
\]
不同 g 现已合，不能再说 v 个数是单个 \(\tau(A g)\)。写
\(v_1=(v,A)\mid A,\ v_2=v/v_1\mid g\)，即使 \(v_1,v_2\) 非互素仍然成立。\(v_2\lesssim\min(G,H/D_K)\)。分别调和和计数再合 d，得
\[
 \text{(1)}\lesssim N^2 J H^2
 \left(H^{-1}+D_K^{-1}+\frac{N^{1/4}}H\min(G,H/D_K)\right).
\]
这是用二范数而非另设跨层四矩的做法；无需将 g 留到不同 Hölder 因子中各放宽一次。

## 4. 归一与所余

合并 §2 首平方和 Cauchy，还原 (3) 的公共 C，得到
\[
 C\sum_{\mathcal P}|\mathcal K_{g,d,d'}|
 \lesssim C N^2 \sqrt J\,H\,\mathcal Z
      \left(H^{-1}+D_K^{-1}+\frac{N^{1/4}}H\min(G,H/D_K)\right)^{1/2}.
\]
#287 (12) 的最后一步保留 Y：
\(D_K^{2\vartheta}\min(G,H/D_K)\le G^{1-2\vartheta}H^{2\vartheta}\)。
按 free_c 的十六端点，
\[
\begin{array}{ll}
 \min(2\nu/3-h)=.013394, &\min(h-2\nu/5)=.0531468,\\
 \max((1+f)\vartheta-\nu/2)=-.02306409375,&
 \max(2\vartheta(\nu+h)-h)=-.06732825,\\
 \max(\nu/4+(1-2\vartheta)(f-h))=-.026891125.&
\end{array}
\]
所以 \((NH)^{2\vartheta}\lesssim H,\ N^{1/4}(G/H)^{1-2\vartheta}\lesssim1\)。乘 free_c (2) 的 \(G/(N^3 S^2)\)，合每个 J 的全部 K 段，归一后至多
\[
 \boxed{\displaystyle
 \lesssim \frac{F\sqrt N H}{S}\,(G/F)^{1-\vartheta}
                     (J/N)^{1/2-\vartheta}.}                        \tag{2}
\]
顶带 \(\max(f+\nu/2+h-\sigma)=+.021787\)，此前的 \(\sqrt{1+HXY}\) 已去掉。特别 \(|j|\lesssim N A^{-.057}\) 的非零整带（同一平滑倍段分解，各边界可多固定倍数）最坏
\(+.021787-.057\cdot25/64=-.000478625\)，取合计小幂损失低于 .00015 即可。没有因取 K 全长而再损失。这里 j 是完成 c 后频率，不是原位置 \(j_0\)；只用此前非零、异 d 平方。与 free_c §4 的短乘积界可按整块择优，不能重复计入。仍需解决 \(G\) 大、\(|j|\) 大的原有号合计，尤其实际 \(u\bmod g\) 扩为所有类所带代价没有消掉。

---

# 31.16 真三素：保留 g 的逆频 Gram、十四矩及两种同时匹配的真轴

取 Codex 5cde371d12f8a39f4681a1241292b40035bdb077 的 #417 §§2–4、#517 §§2–3、#573 (1) 的书面输入，以及《31.16 的原始格：整数提升后的无尾二素数和三素数》（无尾稿）第二支。采用 #517 **相位及原始样本**，不引用其素数判据或末尾四矩。这里的右内列是两枚真素数的乘积，末端使用的是 #573。本文不接 XZ 的公共坐标平方，亦不在别的 Gram 上扣除本页的分量。全异匹配的带符号和未估。

## 1. 物理槽与保留样本的第一次平方

取 \((x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)\) 各 \(\pm.000010\)。左短列 \(U\sim N=Y\) 是**单枚真素数**，左补积 m 是 X、Z、W 三枚真素数积，\(m\sim M,\ MN\asymp_{\log}A\)。右真支 \(b=p_0 p_1 p_2,\ A^{.166050}<p_0<p_1<p_2\)。按无尾稿，三枚都不超过 \(A^{.167492+o(1)}\)。把原 \(\mu(e)\) 和最小的真素数合在外，写
\[
 \ell=p_0 e\sim P,\qquad s=p_1 p_2\sim S,\qquad
      PS=A^{q+o(1)},\quad q=\pi+\eta .
\]
原线性和必保 \((U\ell s,A)=1\)，各物理窗、端带和对数列按无尾稿与 #445 处理，进入方差前按原次序将两素数比较、乘积窗切作独立支集或分离模式。彼此排序可以先在物理格上用细对数网格，比较面边条在母整数按真四枚素数的有界重数及右列调和求和付掉。原 \(\log b\) 分三项，\(p_0,e\) 在 \(\ell\) 的重数至多除数级。记
\[
 \nu=y,\qquad a=\log_A p_0\in[.166050,.166531],\qquad
 \sigma=\pi-a,\qquad F=N/P,\quad H=(P S^2/M)(\log(2A))^{C_1},\quad C=NS,
\]
\[
 f=\nu-a-\eta,\qquad h=\nu+\sigma+q-1,\qquad J=FS.
\]
均按代表指数与固定对数伸缩读，\(\lesssim\) 另允许预定的任意小幂。H 是非零频帽的上限，J 是下文逆频长度，不作精确整数端点。

沿 #417 §§2–4，先在 \((m,\ell)\) 上 Cauchy，单位解类内作正扩大，目标第一次方差在 \(MN^2/P\) 上省任意对数。说明哪些步骤在这里仍够用：

* \(f\in[.047041,.047562]\)，\(N\) 为单素数列，故小导子 Siegel–Walfisz、大导子大筛和删单位的原证明适用。原两内列 \(s,t\sim S\) 都是上述双素数积。若 \((s,t)>1\)，必有 \((s,t)>A^{.166050}\)，全落在该文大公因子部分，真乘积及周期按除数矩付掉。小公因子仅 1；相等两左列及其真周期仍按 \(1/F\)。两个混合项容斥中不要求右列为素数，费用相对 \(\lesssim A^{1.5(\nu+\sigma)-1}\)，因 \(\nu+\sigma\le.608840\) 有余量。两中心沿同节。对数精度在原截断后再选定。
* 留下 \(u,d\sim N\) 两枚不同的左真素数，两个方向交换副本，可取 \(u>d,\ u-d=g\ell,\ 1\le g\le F_1\ll_{\log}F\)。\(s,t\) 各真素因子比 u,d 小得多，故 \((ut,ds)=1\) 恰在 \((s,t)=1\) 时成立。由 #517 (3)，合模数为 \(\ell st\) 的 m-Poisson 在 \(k\ne0\) 的相位恰是
\[
              {\rm e}(A k/(u\ell s t))\,
                    {\rm e}_{ut}(A g k\overline{d s}).               \tag{1}
\]
同余解及互素性只用 \((ut,ds)=1\)，不是要求 t 是素数。实帽及第一相位在 \(s/S,k/H\) 上各阶归一导数至多对数幂，因 \(AH/(NP S^2)\asymp_{\log}1\)。按 #517 §2 在整条实轴先分离，保留非零 k 及右 s 列的共同表。高频尾可任意截短。以下固一模式，允许先提出包络。

设 \(c=u t\sim C,\ x_*=A g\bar d\bmod c\)，记
\[
 T(c,x_*)=\sum_{\substack{s\sim S\\(s,c)=1}}
             \sum_{0<|k|\lesssim H} b_{s,k}\,{\rm e}_c(k x_*\bar s).
\]
\(b_{s,k}\) 包含共同真 s 窗、原系数和帽，模长至多小幂，不随 \(u,d,\ell,t\) 变。除去 \(\lesssim M/(P S^2)\) 的前因子，充分目标是
\[
 \mathcal R=\sum_{u,d,t,g}^{\dagger}|T(ut,A g\bar d)|
                  \lesssim N^2 S^2 A^{-\delta}\quad(\delta>0).        \tag{2}
\]
只有共同的 \(O(F)\) 至对数幂的 g 截点，\(\dagger\) 仍要求 \(\ell=(u-d)/g\) 有原表示及端点。若原位置分倍段，固定一段后可在下个正平方补 1 至共同上限。总样本 \(\lesssim N^2 S\)，因为 \(\ell\mid u-d\ne0\)；\((A d g,c)=1\) 由原真素数窗及 \(F_1\) 小于 c 的每枚素因子。特别**没有真实的非单位 \(x_*\) 轴**。固定 u,t 时，模 t 的 \(A g\bar d\) 也能读回 d,g：\(F N/S\le A^{-.010662+o(1)}\) 使交叉差小于 t，d 真素数且 \(g<d\)。此处只记支撑，不将这个密度当作大筛节省。

## 2. 真逆频展开

取固定非负光滑 w，使 \(w(\ell/P)\ge1\) 覆盖原 \(\ell\) 倍段。分对数尺度时可在各段取固定紧支。先对 (2) 作一次 Cauchy，**只在同一个模方内**将 \(\ell\) 补到全整数，并不要求 \(d=u-g\ell\) 仍是素数；u,t 的真窗、与 A 互素、t 的两枚素因子和 g 上限全部保留。由于
\[
             A\overline{x_*}\equiv d\bar g\equiv u\bar g-\ell\pmod c,
\]
且 \(g\) 为 c 的单位，若新行的 \(u\bar g-\ell\) 不是单位就置零，根本不求逆。故
\[
 \left(\frac{\mathcal R}{N^2 S^2}\right)^2\lesssim
      \frac{\mathcal W}{N^2 S^3},\quad
 \mathcal W=\sum_{u,t}\sum_{1\le g\le F_1}
   \sum_{\ell\in\mathbb Z}w(\ell/P)\, f_c(u\bar g-\ell),\qquad
 f_c(y)=\mathbf1_{(y,c)=1}\left|T(c,A\bar y)\right|^2.              \tag{3}
\]
有界的原标签重数可以外提；同一 u,t 只有一个共同 w。没有把不同 g 的内和改成模方前相加。

取 \({\rm e}(x)=\exp(2\pi i x)\)，\(\widehat w(v)=\int w(x){\rm e}(-vx)dx\)。令
\[
 R_c(j)=\sum_{y\bmod c} f_c(y){\rm e}_c(j y),\qquad
 G_t(j)=\sum_{g=1}^{\lfloor F_1\rfloor}{\rm e}_t(-j\bar g).
\]
有限逆变换给负号，\({\rm e}_c(-j u\bar g)={\rm e}_t(-j\bar g)\)。在 \(\ell\) 上 Poisson 后得
\[
 \boxed{\quad
   \mathcal W=\sum_{u,t}\frac{P}{c}
       \sum_{j\in\mathbb Z}\widehat w(-jP/c)G_t(j)R_c(j).           \quad} \tag{4}
\]
同余类 j 已在实帽中拼成整数。可截 \(|j|\le J A^\xi\) 付任意负幂，\(\xi>0\) 充分小，因为 \(c/P\asymp_{\log}J\)；同一 c 的 j 不重模 c，因 \(J/C=1/P\)。这里 \(R_c(j)\) 是 (3) **原同一模式**的平方，明确地，若 \(S(v,w;c)=\sum_{x(c)}^*{\rm e}_c(v x+w\bar x)\)，则
\[
 R_c(j)=\sum_{\substack{(ss',c)=1\\k,k'\ne0}}
     b_{s,k}\overline{b_{s',k'}}\
         S((k s'-k's)\overline{s s'},A j;c).
\]
未以 Kloosterman 和的逐项绝对值替换。Parseval、x 与 y 的单位置换、#573 (1) 取 \(m=2\)，给
\[
 \sum_{u,t,|j|\lesssim J}|R_{ut}(j)|^2
 \lesssim C\sum_{c\sim C}\sum_{x(c)}^*|T(c,x)|^4
 \lesssim C(C^2+S^3H)(SH)^2\lesssim C^3(SH)^2.                    \tag{5}
\]
因为 \(c=u t\) 的分解至多除数级，\(S H/N^2\le A^{-.046896+o(1)}\)。两份 s 支撑在这里不附加互素或相异门，正合 #573 的任意整数版本。单用 \(\sum_{u,t,j}|G_t(j)|^2\lesssim C J F\) 及 (5) 给 (4) 的归一上界 \(H/\sqrt S\)，最坏仍 \(A^{+.003367+o(1)}\)。

## 3. 真实 G 的十四矩与事后选出的整组

证明
\[
        \sum_{u,t,\ |j|\lesssim J}|G_t(j)|^{14}\lesssim C J F^7 .   \tag{6}
\]
因 \(J=F S\gg t\)，可补到若干完整 t 周期。完整周期的十四次和为 t 乘满足
\[
       \sum_{i=1}^7\overline{g_i}
              -\sum_{i=8}^{14}\overline{g_i}=0\pmod t,
                        \qquad 1\le g_i\le F_1
\]
的组数。每个 \(g_i\) 都是 t 的单位，t 本身无需为素数。令 \(D=\mathrm{lcm}(g_1,\ldots,g_{14})\)，\(Z=D(\sum_{i=1}^7 1/g_i-\sum_{i=8}^{14}1/g_i)\in\mathbb Z\)。条件恰是 \(t\mid Z\)。

* 整数 \(Z=0\) 时，每个素数在这 14 份上的最高正赋值必须至少出现两次。若只有一份，乘 D 后仅这一项在该素数下非零，矛盾。故 \(D^2\mid\prod_i g_i\)，于是 \(D\le F_1^7\)。给定 D，各 \(g_i\) 只是其除数，整数零差的组数 \(\lesssim F^7\)。其 t 选择至多 \(\lesssim S\)。
* 整数 \(Z\ne0\) 时 \(|Z|\le A^{O(1)}\)，先固定全部 \(g_i\)，t 只能是 Z 的除数，真 t 的原标签仍只给除数重数。这部分组数合 t 至多 \(\lesssim F^{14}\)。在真参数 \(7 f-\sigma\le-.000588\)，故两部分合计 \(\lesssim S F^7\)。

每 t 的完整周期及周期个数总因子 \(\lesssim J\)，再合 u 即 (6)。二阶同理，或取逆元互异直接 Parseval。尤其对 \(J_1=J A^{-.007}\gg t\)，
\[
             \sum_{u,t,\ |j|\le J_1}|G_t(j)|^2\lesssim C J_1 F .
\]

对真实三标签 \((u,t,j)\) 的任何子集 \(\mathcal D\)，记
\[
   B(\mathcal D)=\frac1{C J F}\sum_{\mathcal D}|G_t(j)|^2 .
\]
由 (4)–(5)，**这一整组带符号项之和的模**相对 \(N^2 S^3\) 至多
\[
             \lesssim \frac{H}{\sqrt S} B(\mathcal D)^{1/2}.         \tag{7}
\]
这只用同一帽的 (5)，因而可以在见到全部 T 及 Fourier 值之后选组。下列集合及其任意子集均可付：

1. \(|j|\le J A^{-.007}\)，含 0。上面的短二阶给 \(B\lesssim A^{-.007}\)。
2. \(\#\mathcal D\le C J A^{-.0082}\)。由 (6) 与 Hölder 得 \(B\lesssim A^{-.0082\cdot6/7}\)。特别 \((j,c)>1\) 在内：c 只有 u 和 t 的两枚真素数因子，各 \(>A^{.166050}\)，每 c 非单位 j 仅 \(\lesssim J A^{-.166050}+1\) 个。不是将 \(x_*\) 的单位与 j 的单位等同。
3. \(|G_t(j)|\le\sqrt F A^{-.0035}\) 或 \(|G_t(j)|\ge\sqrt F A^{.0006}\)。前者直接 \(B\lesssim A^{-.007}\)，后者以 (6) 除以 \(F^6 A^{.0072}\) 得 \(B\lesssim A^{-.0072}\)。
4. 令 \(R_*=C S H/\sqrt J\)。若 \(|R_c(j)|\ge R_*A^{.0041}\)，(5) 给本列表第 2 项所述稀疏标签数至任意小幂，亦可直接在 (7) 按同样的 (6) 计。若 \(|R_c(j)|\le R_*A^{-.0035}\)，则以此上界对 \(C J\) 个标签计 R 能量，得 (5) 右端乘 \(A^{-.007}\)；合 G 的全二阶即可，不用 (7) 给 B 额外节省。

按任意顺序在上述集合中只取尚未计入的部分，合计仍可付。共同最坏指数不超过
\(.003367-.007/2=-.000133\) 至任意小幂，固定损失后可保 \(-.0001\)（这是 (3) 的平方尺度）。下文整块设 \(\Omega\) 为这些删项后的真余集，未要求切去一切可能的稀疏集；可只选上文给定的明确条件。删项不改 G 和 R 各自的原表。

## 4. 同一 z 上的精确碰撞并集

在 (4) 的余集上先按 \(t,z=j\bmod t\) 合并，保留全部 u、j 的帽。以
\[
 L_{u,t,j}=\mathbf1_{\Omega}\frac{C}{ut}\widehat w(-jP/(ut))R_{ut}(j),
\qquad
 \mathcal Q=\sum_{t}\sum_{z\bmod t}
    \left|\sum_{u,j:\ j\equiv z(t)}L_{u,t,j}\right|^2,\qquad
 \mathcal Q_0=NF\, C^3(SH)^2
\]
记这张表。\(L\) 在截尾外为零。**G 只有 t,z 两个变量**；由
\(\sum_{t,z}|G_t(z)|^2\lesssim S^2 F\) 及 Cauchy，
\[
 \frac{|\mathcal W_\Omega|^2}{(N^2 S^3)^2}
       \lesssim\frac{P^2 S^2 F}{C^2(N^2 S^3)^2}\mathcal Q
       =\frac{H^2}{S}\frac{\mathcal Q}{\mathcal Q_0}.                \tag{8}
\]
直接每格 \(\lesssim NF\) 项，(5) 给 \(\mathcal Q\lesssim\mathcal Q_0\)，这正是尚差 \(2h-\sigma\) 的基线。没有把 (7) 的任何删项当作 \(\mathcal Q\) 的单独扣减；删项在**取 (8) 的 Cauchy 之前**已在 (4) 上计入。

乘开此处的 \(\mathcal Q\)。一对记录已经有同一 t，且 \(j\equiv j'\pmod t\)。考虑两个事件 u 相等和整数 j 相等：

* u 相等时，按 \(t,z,u\) 固定再对 j 的算术进程取模方。每进程 \(\lesssim F\) 项，所以用同一 L、(5) 后至多 \(\lesssim\mathcal Q_0/N\)。
* j 相等时，按 \(t,j\) 固定再对 u 取模方，每列 \(\lesssim N\) 项，故至多 \(\lesssim\mathcal Q_0/F\)。
* 两者交集恰为 \(\sum_{u,t,j}|L_{u,t,j}|^2\lesssim\mathcal Q_0/(NF)\)。

从前两项减交集即为同一平方中的准确并集，不是假定频率均匀。联合 (8) 时 \((H^2/S)(1/N+1/F)\) 有固定负幂。故一个**未证的充分条件**仅剩
\[
 \boxed{\quad
 \frac{H^2}{S\mathcal Q_0}\Re
   \sum_t \sum_{\substack{u\ne u',\ j-j'=a_1 t\\
                               0<|a_1|\lesssim F}}
                 L_{u,t,j}\overline{L_{u',t,j'}}
                         \ \lesssim A^{-\delta_1},\qquad\delta_1>0 .
       \quad}                                                       \tag{9}
\]
其中 \(u,u'\) 真素数，t 仍有两枚大真素数因子，\((j,ut)=(j',u't)=1\)；两个 j、两份帽在同一真实余集。没有以任意两个 \(t\) 的 R 交叉替代。若 (9) 通过，沿 (8)、(3) 及最初线性 Cauchy 回代仍要依次开平方。此前各删项仅在所注明的层次成立。

## 5. 端点与严格余量

取 \(10^{-6}\) 为单位，各式是同一端点的仿射式。复算代码：

~~~js
let V=[];
for(let n of [275278,275298]) for(let p of [499572,499592])
for(let e of [61686,61706]) for(let a of [166050,166531]){
  let q=p+e,s=p-a,l=a+e,f=n-l,h=n+s+q-1e6,j=f+s;
  V.push([l,f,s,h,n+s,j,2*h-s,f+n-s,7*f-s,s+h-2*n,2*h-s-f]);
}
console.log(V[0].map((_,i)=>[Math.min(...V.map(z=>z[i])),Math.max(...V.map(z=>z[i]))]));
~~~

依次是
~~~
[227736,228237], [47041,47562], [333041,333542],
[169577,170138], [608319,608840], [380082,381104],
[6113,6734], [-10742,-10662], [-3774,-588],
[-47958,-46896], [-40948,-40808]
~~~
原真窗对 \(a\le\pi/3\) 的额外条件只缩此框。对数倍数、原帽伸缩及频尾截断均在上述微小余量内按先定余量、后定损失的顺序处理。

---

# 31.16 真三素：全逆频匹配平方的八枚素标记复用

在《31.16 真三素：保留 g 的逆频 Gram、十四矩及两种同时匹配的真轴》（下称逆频稿）的同一原支，用相同 Codex 输入，另用 #573 (1) 的第三个矩阶。此处从逆频稿 (2) 另起一个比较：**在全部 j 的实帽上反演，不用其事后截断的 \(\Omega\)**。结论是这一匹配平方内的重复标记并集有负幂，非全异主项估计。

## 1. 原始行先约分

沿用逆频稿的 \(N,P,F,S,C=NS,H,J=FS\)，其中 \(F=N/P\)；\(u,d\sim N\) 为真素数，\(c=ut\)，\(s,t\sim S\) 各由两枚不同真素数组成，各素因子在
\([T_-,T_+]=[A^{.166050},A^{.167492}]\) 至原对数伸缩。保留真有序标签，若同一整数有多个表示按除数重数计。\(x_*=A g\bar d\) 为 c 的单位。按 #517 §2 固定分离模式，先提出可积包络；写 \(b_{s,k}=\psi_s(k/H)\)，包含 s 的共同权，在 k 的整条实轴上使用统一 Schwartz 帽或光滑紧支帽，归一导数损失至多对数伸缩。具体地可先用 \(|k|\ll HA^\xi\) 的光滑截断，迅速衰减尾任意小，\(\xi>0\) 任意充分小。实相位不在此后随行变化。零频始终不在原和中。

先在**原** \(\mathcal R\) 的模长内拆去 \((k,s)>1\) 部分。设 \(s=pq,\ p\sim L,\ q\sim D,\ LD\asymp_{\log} S\)，任意一枚素因子可放 p 位。若 \(p\mid k\) 则 \(k=p b\)，相位为 \({\rm e}_c(bx_*\bar q)\)。固定 p，原样本的 \((c,x_*)\) 重数至多除数级，见逆频稿 §1；故先作六次 Hölder，再用 #573 (1) 的 \(m=3,\ S_i=D,\ H_i\lesssim H/L\)，此时 \(D^5 H/L\lesssim C^2\)。外面按 p 作三角，模数门 \(p\nmid c\) 只在各 p 的非负六次和才放去。被删的贡献满足
\[
 \left(\frac{\mathcal R_{p\mid k}}{N^2 S^2}\right)^6
 \lesssim
 \frac{L^6(N^2S)^5 C^2 (D H/L)^3}{(N^2 S^2)^6}
 \asymp_{\log}\frac{H^3}{S^2}.                                            \tag{1}
\]
另一枚同理；因 \(0<|k|\ll HA^\xi<S\) 乘常数，两枚同时整除不发生。可先按真素因子倍段分组再用三角，代价仅对数。这里**不是**从旧 \(\mathcal Q\) 中按 k 删项。

此后写
\[
 B_s(c,x)=\mathbf1_{(s,c)=1}\sum_{k\ne0,\ (k,s)=1}
                 b_{s,k}{\rm e}_c(k x\bar s),\qquad
 T(c,x)=\sum_s B_s(c,x),\qquad U(c,x)=|T(c,x)|^2 .
\]
对 \(U\) 重做逆频稿 (3)–(4)。按 #573 (1) 的 \(m=2\)，
\[
             \sum_{c\sim C}\sum_{x(c)}^*|U(c,x)|^2\lesssim C^2(SH)^2,       \tag{2}
\]
因 \(S^3H/C^2=SH/N^2\lesssim1\)。此处及下文补全集仍用共同内表，无额外随样本变化的筛门。

## 2. 一个保留原帽的稀疏范数

对任意单位 x 上的表 V，定义
\[
 R_{ut,V}(j)=\sum_{y(c)}^* V(c,A\bar y){\rm e}_c(jy),\qquad
 L_{u,t,j}(V)=\frac{C}{ut}\widehat w(-jP/(ut))R_{ut,V}(j),\qquad
 \mathcal Q(V)=\sum_{t,z(t)}\left|\sum_{u,j\equiv z(t)} L_{u,t,j}(V)\right|^2 .
\]
这里 w 是逆频稿 (3) 的共同非负紧支光滑窗，\(j\in\mathbb Z\) **全取**，包括零和非单位。令 \(\mathcal Q_0=NF C^3(SH)^2\)。以逆频稿 (8) 的同一次 Cauchy，
\[
      \frac{|\mathcal W|^2}{(N^2 S^3)^2}
                 \lesssim\frac{H^2}{S}\frac{\mathcal Q(U)}{\mathcal Q_0}.     \tag{3}
\]
若只选某些整行 \((t,z)\)，同式对相应 \(\mathcal W,\mathcal Q\) 成立；以下各界亦可保留这类整行。未把 \(\Omega\) 的任意 \((u,t,j)\) 掩码带入。

固定 u,t，对 \(v\bmod t\) 定义
\[
 Y_{u,t}(v;V)=\sum_{\ell\in\mathbb Z} w(\ell/P)
     \mathbf1_{(uv-\ell,c)=1} V(c,A\overline{uv-\ell}).
\]
将逆频稿 (4) 的单个 \(\bar g\) 换成任意 v（包括非单位），再对 v 作正号有限变换，即有
\[
 \sum_{j\equiv z(t)} L_{u,t,j}(V)
              =\frac C{Pt}\sum_{v(t)}{\rm e}_t(zv)Y_{u,t}(v;V).               \tag{4}
\]
帽衰减使重排合法；非单位 \(uv-\ell\) 在求逆前置零。令 \(\mathscr E\) 是所有这样出现且 w 非零的 \((c,x)=(ut,A\overline{uv-\ell})\) 的**计重**表。对每个 u,t，\(uv-\ell\bmod c\) 读回 \(\ell\bmod u\)，因支撑直径 \(O(P)<u\) 而唯一，再读回 \(v\bmod t\)。\(c=ut\) 的标签复原仅除数级。故 \(\#\mathscr E\lesssim C S P=C^2/F\)，每点亦仅除数重数。对 u 用 Cauchy，对 z 用 Parseval，对 \(\ell\) 用长度 P 的 Cauchy，系数为 \(N(C/(PS))^2 S P=NF C\)。从而
\[
 \boxed{\quad\frac{\mathcal Q(V)}{\mathcal Q_0}
          \lesssim \frac{\sum_{\mathscr E}|V|^2}{C^2(SH)^2}.\quad}             \tag{5}
\]
若选整行，在平方之后放回全部 z 才用 (4)。不对 \(\mathscr E\) 预设任何均匀性。

另记 \(\mathcal Q_u,\mathcal Q_j,\mathcal Q_{uj}\) 为在模方外再固定 u、整数 j、或两者后求和的平方，即乘开时两侧相应坐标相同。对任意 V，
\[
 \frac{(\mathcal Q_u,\mathcal Q_j,\mathcal Q_{uj})(V)}{\mathcal Q_0}
 \lesssim\left(\frac1N,\frac1F,\frac1{NF}\right)
       \frac{\sum_{c\sim C,x(c)}^*|V(c,x)|^2}{C^2(SH)^2}.                      \tag{6}
\]
这是按每个进程的 \(\widehat w\) 绝对质量 \(\lesssim F\)、每列 u 数 \(\lesssim N\) 及 y 的 Parseval；j 每模 c 的帽绝对质量 \(\lesssim1\)。也可先光滑尾后极限。每条二次型均有两表极化 \(\mathcal B(V,V')\)，用对应二次型的 Cauchy，允许另在标记索引上作直和。

## 3. 固定一枚真素数的点态预算

以下 x 是任一 c 的单位。对任意素数 p 和 s 的任一指定位置有
\[
       \sum_s|B_s(c,x)|\lesssim S,\qquad
       \sum_{s:\ p\text{ 在指定位置}}|B_s(c,x)|\lesssim H.                    \tag{7}
\]
说明含 \((k,s)=1\) 门的证明。先无此门但排除 0。仅取 \((s,c)=1\)；若 p 或 q 非单位，整标签为零。补 k 的零项再 Poisson，每 s 的上界是
\[
     O(A^\epsilon)+O(A^\epsilon H)
       \sum_{r\equiv x\bar s(c)}(1+H|r|/c)^{-D_1}.
\]
第一项是补零成本。任取足够小 \(\xi\)，可截到 \(0<|r|\le A^\xi c/H\)，因为 x 是单位。\(sr=x_0+c i\ne0,\ 0\le x_0<c\)，只需 \(\lesssim S/H\) 个 i；每个 i 恢复 s 只花除数界。因此合全部 s 为 \(\lesssim S\)。若固定 p，则 \(q r\equiv x\bar p(c)\)，且 \(|q r|\ll A^\xi T_+ c/H<c\)，故只有常数个非零整数可取，每个亦由除数界恢复 q。合计 \(\lesssim H+T_+\lesssim H\)。

现在减 \(p\mid k\) 的子和，排除 0 后在 b 上同作 Poisson，帽宽 \(H/p\gg1\)，包括补零成本。固定 p 合 q，非零代表 \(|r|\le A^\xi c p/H\) 满足 \(q r=x_0+c i\ne0\)，i 至多 \(\lesssim LD/H\) 种。故合 q 至多 \(\lesssim D+(H/L)(LD/H)\lesssim D\)，合 p 至多 \(\lesssim S\)。若反固定 q 合 p，则每个 p 直接取 \(\lesssim H/L\)，合 p 为 \(\lesssim H\)。\(q\mid k\) 的子和对称，两者无交，证明 (7)。关键是先保留同一 s 上的 k 帽；对任意逐 k 掩码不作 (7) 声明。

若锁定同一 s 的一个或两个非空位置，按这些位置的真实素数值 \(\mathbf p\) 分组，每组绝对和 \(\lesssim H\)，总和 \(\lesssim S\)，于是
\[
        \sum_{\mathbf p}\left(\sum_{s:\ I=\mathbf p}|B_s|\right)^2
                   \lesssim S H .                                             \tag{8}
\]

## 4. 精确复用并集

在一侧表 U 中记
\[
 U_b=\sum_{(s_1,s_2)>1} B_{s_1}\overline{B_{s_2}},\qquad U_* = U-U_b.
\]
每 s 的两因子已不同。以 (8) 逐对指定位置 Cauchy 即有 \(|U_b|\lesssim SH\)，包括两枚全同的情形。由 (5)、(2)，
\[
 \mathcal Q(U_b)\lesssim\mathcal Q_0/F,\qquad
 \mathcal Q(U)+\mathcal Q(U_*)\lesssim\mathcal Q_0.
\]
故两侧任一侧内部复用的**整个带符号并集**
\[
 \mathcal Q(U)-\mathcal Q(U_*)=
        2\Re \mathcal B(U_b,U)-\mathcal Q(U_b)
\]
模长 \(\lesssim\mathcal Q_0/\sqrt F\)。此处已全部计入相同 u 或 j 的交，不再在该并集内扣轴。

余下两侧内部各四枚真素数互异。在一侧任锁定非空位置集 I 的素数向量 \(\mathbf p\)，以 \(U_{*,I,\mathbf p}\) 表示该子和。逐点有
\[
 \sum_{\mathbf p}|U_{*,I,\mathbf p}|^2
       \lesssim SH\,|T|^2+(SH)^2 .                                              \tag{9}
\]
若仅约束第一因子 \(s_1\)，先用分组 \(T_{I,\mathbf p}\bar T\)，再减内部复用：前者由 (8) 给第一项，后者的分组绝对和之和由上面同一 (8) 证法至多 SH。仅约束 \(s_2\) 同理。两边都约束时，用各自的分组绝对和之积，再分别用 (8) 即得第二项。由 (2) 和稀疏表计重，
\[
 \sum_{\mathscr E}|T|^2
   \le(\#\mathscr E)^{1/2}\left(\sum_{\mathscr E}|T|^4\right)^{1/2}
   \lesssim C^2 S H/\sqrt F.
\]
所以 (9) 在 \(\mathscr E\) 上合计至多 \(\lesssim C^2(SH)^2/\sqrt F\)；在全部单位点上合计至多 \(\lesssim C^2(SH)^2\)。\(U_*\) 不锁位置的全点二阶界也由 (2) 和 \(|U_b|\lesssim SH\) 得到。

现在乘开 \(\mathcal Q(U_*)\)。两个事件为 \(u=u'\) 和整数 \(j=j'\)，另有 \(4\times4\) 个两侧素标记相等事件。逐个非空事件子集作容斥：

* 只有坐标相等：用 (6) 和 \(U_*\) 的全点界。
* 有标记相等：若不构成两侧位置的一对一部分匹配则交为空，否则给出两侧非空位置集 \(I,I'\)，按同一顺序读公共向量 \(\mathbf p\)。该交集的有符号总和恰为
\(\sum_{\mathbf p}\mathcal B(U_{*,I,\mathbf p},U_{*,I',\mathbf p})\)，若同时要求相同 u、相同 j 或二者，则分别用 \(\mathcal B_u,\mathcal B_j,\mathcal B_{uj}\)。交中不禁止其余位置也相等；这正是容斥所需。先在 \(\mathbf p\) 和平方的外索引上 Cauchy。无坐标事件由 (5)、(9) 付 \(\lesssim\mathcal Q_0/\sqrt F\)，另有坐标事件由 (6)、(9) 付 \(\lesssim\mathcal Q_0(1/N+1/F)\)。

有限个交合回，再加先前的整块侧内复用并集，得到
\[
  \boxed{\quad\mathcal Q(U)=\Re \mathfrak C_8+
      O_\epsilon(A^\epsilon\mathcal Q_0/\sqrt F).\quad}                            \tag{10}
\]
这里 \(\mathfrak C_8\) 是 \(\mathcal Q(U)\) 原乘开式只留
\[
 u\ne u',\quad j-j'=a_1 t,\quad a_1\in\mathbb Z\setminus\{0\},\qquad
 s_1,s_2,s_3,s_4\ \text{中的八枚素因子全部互异}.
\]
各 \(s_i\) 与共同 t 互素，两枚外部 t 因子都不在这八枚中；\(|a_1|\lesssim F\) 以外由帽衰减任意截短。两侧仍保留 \((k_i,s_i)=1,\ k_i\ne0\) 与实帽、复共轭、同 t 和同 z。式 (10) 对**同一个**全 j 平方逐事件计入，而非将几个不同正方差的界相加。

## 5. 端点和未付目标

按逆频稿 §5 的 16 个角点，以 \(10^{-6}\) 为单位，令 \(s=\pi-a,\ f=\nu-a-\eta,\ h=\nu+s+\pi+\eta-1\)（这里 s 仅作指数），可复算：

~~~js
let V=[];
for(let n of [275278,275298]) for(let p of [499572,499592])
for(let e of [61686,61706]) for(let a of [166050,166531]){
 let s=p-a,f=n-a-e,h=n+s+p+e-1000000;
 V.push([h-167492,5*167492+h-166050-2*(n+s),3*h-2*s,2*h-s-f/2]);
}
console.log(V[0].map((_,i)=>[Math.min(...V.map(z=>z[i])),Math.max(...V.map(z=>z[i]))]));
~~~

结果依次为
~~~
[2085,2646], [-376152,-375631], [-157351,-156670], [-17417.5,-17037]
~~~
故 (1) 的六次量宽裕，(10) 误差经 (3) 的相对指数至多 \(-.017037+o(1)\) 加任意小幂。现在仅需
\[
                 \frac{H^2}{S\mathcal Q_0}\Re\mathfrak C_8\lesssim A^{-\delta},
                         \qquad \delta>0,                                     \tag{11}
\]
但这一全异相关**未证**。最坏 \(2h-\sigma=.006734\) 是 (11) 仍须越过的门槛，不能用 (10) 的已付余量抵扣。

---

# 真 XY 的双积锁：乘法第二矩中保留原素数中心

沿第 531 篇 (1)、(239′) 的 $N,M,R,B,F,J$，取
\[
 Z=NJ\asymp_{\log} A/B,\quad W=Z/R,\quad
           \log_A W\in[.4375,.4376]+o(1).
\]
以下只在 $g\sim G\asymp_{\log} F$ 的主端使用，$Q=Ag$。设 $s,u,v\sim R$ 总指右 D 段真素数且不整除 A，$|\beta_s|\lesssim1$；$s>g$，故 $s\nmid Q$。$\lesssim$ 允许任意预定小幂。这里得到的改进在**第二个完整乘法矩**，不宣称改进整个原方差。书面输入除第一方差外，使用第 295 篇 (3)。

## 1. 真权、两道同余与一倍窗

先从 (239′) 在 $\lambda_{\ell,m}$ 上 Cauchy 的正方差出发，保留 $\alpha$ 为真实 XY 表。原位可写
\[
 \sum_{\ell,m}w_0(\ell/B)w_1(m/M)
     \left|\sum_{n:\,\ell\mid nm-A}
        \alpha_n\gamma((nm-A)/\ell)\right|^2,\qquad
 \gamma(z)=\sum_s\beta_s(1_{s\mid z}-1/s).
\]
这里 $\ell,m$ 已由正性扩为全体整数加光滑非负大帽；实际 $\ell$ 上 $s$ 与 $\ell$ 互素，扩后仍用 $1_{s\mid(nm-A)/\ell}$，即使 $s\mid\ell$。归一目标为 $B^2 F^2 J\asymp_{\log}N Z$ 乘负幂。物理端点和实模式先按 (239′) 约定。真 $n,d$ 都是 $X Y$ 积，$(nd,A)=1$。同 n 用除数界按 (240′) 付 $O(A^{1+o(1)})$。取 $n>d$，两份同余给
\[
 \ell=(n-d)/g,\quad z=(nm-A)/\ell,\quad y=(dm-A)/\ell,\quad
      m=(z-y)/g,\qquad d z-n y=A g .                                  \tag{245'}
\]
$g>0$。反向只需 $n\equiv d\bmod g$ 及最后等式：$(n,g)=1$ 来自真 n 的素因子都大于 g，故最后等式模 g 才推出 $z\equiv y\bmod g$。于是 $m,\ell$ 均为整数，两份原式恢复。若 $n,d$ 共享一枚 X 或 Y 素数，该素数整除 $Ag$，与真支矛盾；故在该交叉项可保 $(n,d)=1$。同理 $z,y$ 非零；两者都 $\ll_{\log}Z$。

只把 z 一端的 $\gamma(z)$ 换成 $\sum_{u\mid z}\beta_u$，另一端仍取完整 $\overline{\gamma(y)}$。误差在**原 m 帽下**可忽略：固定 $\ell,n,d$，有 $(d,\ell)=1$（共享因子已排），m 模 $\ell$ 在一个类，$m\mapsto m+\ell$ 使 y 加 d，对每个 $s\nmid d$ 完整平均为零；实帽的长度是 $J=M/B$，$J/R\gg A^{.027+o(1)}$。Poisson 给任意负幂。此处尚未按 $(z,Q)$ 裁组。

设 $\rho=(z,Q)=(y,Q)$，相等因 $n,d$ 是 Q 的单位。令
\[
 Q_0=Q/\rho,\quad z=\rho z_0,\quad y=\rho y_0,\quad
 W_0=W/\rho,\quad Z_0=Z/\rho,\quad K_0=W_0 Z_0/Q_0.
\]
此时 $(z_0 y_0,Q_0)=1$，反向亦成立。所有 u 均与 $\rho$ 互素，故写 $z_0=u b$，$b\ne0$，$\gamma(y)=\gamma(y_0)$。有 $\rho\lesssim W$，$K_0\lesssim A^{.02790}/\rho$。大 $\rho$ 不先删去。

取固定光滑函数 $\Omega$ 在 1 为 1，支于 $(1/2,3/2)$。以
\[
 {\bf1}_{d z_0\equiv n y_0\ (Q_0)}
             \Omega((d z_0-n y_0)/Q_0)
\]
精确取出等于 $+Q_0$ 的行，零差、负差均不在内。$N Z_0/Q_0\asymp_{\log}1$，$N/(gB),Z/(gM)\asymp_{\log}1$。故含 $\Omega$、$w_0,w_1$ 的实权可在 $d/N,n/N,u/R,b/W_0,y_0/Z_0$ 上以共同光滑帽和可和 Fourier 费用分开。正负 b、$y_0$ 可共用跨零的紧支实帽，整数零点按上面约定不计。整数筛 $(n,d)=1,\ n\equiv d(g)$ 都保留；$n>d$ 可由光滑 $\ell$ 帽保证。

## 2. 完整乘法矩

$\mathbb E_{Q_0}$ 是对模 $Q_0$ 的**全部** Dirichlet 特征的平均，非单位取零。每个固定实模式写
\[
 \begin{split}
 E(\chi)&=\sum_{\substack{n,d\sim N,\ (n,d)=1\\ n\equiv d\ (g)}}
             a_{n,d}\chi(d)\overline{\chi(n)},\\
 U(\chi)&=\sum_{u\sim R}\beta'_u\chi(u),\qquad
 T(\chi)=\sum_{b\ne0}w(b/W_0)\chi(b),\\
 \Gamma(\chi)&=\sum_{y\ne0}\psi(y/Z_0)\gamma(y)\chi(y).
 \end{split}
\]
$a_{n,d}$ 仍含两份真 $\alpha_n\bar\alpha_d$，系数小幂有界；$w,\psi$ 是光滑紧支帽。共轭及实模式可吸进这些定义。对应双积和恰为
$\mathbb E_{Q_0} E U T\overline\Gamma$。乘法正交的两积是 **$d u b$ 与 $n y_0$**，非 $n u b$ 与 $d y_0$。由 Cauchy 上界为
\[
    (\mathbb E_{Q_0}|E U|^2)^{1/2}
                  (\mathbb E_{Q_0}|T\Gamma|^2)^{1/2}.               \tag{246'}
\]
第一矩满足
\[
 \boxed{\quad\mathbb E_{Q_0}|E U|^2
    \lesssim N^2R\left(g^{-1}+\frac{N^2R}{Q_0}
                    {\bf1}_{Q_0\ll N^2R}\right).\quad}                  \tag{247'}
\]
当 $N^2 R$ 比 $Q_0$ 小固定幂时（特别 $\rho=1$），正交给 $d n' u=n d' u'$。右 D 与 X,Y 尺度不相交，故先有 $u=u'$；再用两份互素得 $(n,d)=(n',d')$（此处表示有序对相等）。一般情形必须控制非零倍差，见下段。

非零倍差可先定 $d,n',u$ 和倍数；余下 $n d'u'$ 由非零乘积的除数恢复，重数只有小幂，**此段不再取 $1/g$**，得到 (247′)。零倍差时按 $n\equiv d(g)$ 计 $\lesssim N^2/g$ 个有序对。

本文要点是第二矩有
\[
 \boxed{\qquad \mathbb E_{Q_0}|T\Gamma|^2\lesssim W_0 Z_0 .\qquad}  \tag{248'}
\]
按乘积长度直接大筛会多 $1+K_0$，$\rho=1$ 时 $K_0$ 的中心指数是 $.0275$。以下先将 (248′) 左边按模 $Q_0$ 的单位剩余类作正交，再按**非负平方**加上非单位类，得到
\[
 \sum_{a_0(Q_0)}
    \left|\sum_{\substack{b z\equiv a_0(Q_0)\\ b z\ne0}}
        w(b/W_0)\psi(z/Z_0)\gamma(z)\right|^2 .                       \tag{249'}
\]
这里 b,z 都允许非单位，只禁整数零。特别不对有号的单个 $k$ 单独添非单位。主特征贡献在原单位矩中精确是 $|T(\chi_0)\Gamma(\chi_0)|^2/\varphi(Q_0)$，非主为完整单位矩减此项。若分开估，在 $\Gamma(\chi_0)$ 用 $(y,Q_0)=1$ 的容斥，每个 $d_0\mid Q_0$ 及每个 s 的两项积分主量 $\widehat\psi(0) Z_0/(d_0 s)$ 抵消，误差 $O(1)$，含删整数零。故主特征贡献 $\lesssim W_0^2 R^2/Q_0\lesssim W_0 Z_0$，因 $\rho\lesssim W$ 给 $Q_0\gtrsim Ag/W\gg R$。此处不猜主特征在未中心化矩中的占比。

## 3. (249′) 的零差和非零差

展开 (249′) 时 d 暂指另一枚 b，非原 XY。记
\[
 b z-d y=k Q_0,\qquad b d z y\ne0,\quad |k|\ll K_0 .
\]
$k=0$ 的贡献精确为
$\sum_{r\ne0}|\sum_{b z=r}w(b/W_0)\psi(z/Z_0)\gamma(z)|^2$，
由除数重数及 $\gamma(z)\lesssim1$ 得 $\lesssim W_0 Z_0$；这是**放宽后第二矩的零差**，非原 (245′)。若无非零 k，已经结束。

取非零 k，设 $a=(b,d)\mid kQ_0$，写 $b=a B_1,d=a D_1,\ (B_1,D_1)=1,\ L_1=kQ_0/a$。用光滑分割和交换先取 $|d|\asymp W_1,\ |b|\ll W_1,\ 1\lesssim W_1\lesssim W_0$，改变 y 的符号可取 $D_1>0$。实帽在 $B_1/(W_1/a),D_1/(W_1/a),z/Z_0,y/Z_0$ 有统一控制，$|k|Q_0\ll W_1 Z_0$。$B_1$ 的窗允许过零。对于给定 $a,k$，非零乘积的整数位置总数
\[
 \lesssim (W_1/a)^2(1+Z_0 a/W_1)\lesssim W_1 Z_0/a .
\]
因 $|k|\ll K_0\ll R$ 且 $(uv,Q_0)=1$，每枚 $u,v\sim R$ 都不整除 $a L_1$。写 $\Lambda_u(z)=1_{u\mid z}-1/u$。
* $u=v$ 时 $u\mid z,y$ 不可能，故按 u 合绝对值 $\lesssim1/R$。
* $u\mid D_1$ 时 $u\nmid z$，这样的 u 至多除数个，只余 $-1/u$，另一端的绝对和 $\lesssim1$；$v\mid B_1$ 对称。
所以两类的相对费用 $\lesssim K_0/R$。此处都在 $z y\ne0$ 上。余下 $u\ne v,\ u\nmid D_1,\ v\nmid B_1$ 时，可以添 $z=0$ 或 $y=0$ 作完成。以 $z=0$ 为例，$d y=-kQ_0$ 固定非零，至多除数种，b 至多 $O(W_0)$ 种。零端绝对和 $\lesssim R$，另端 $\lesssim1$，故相对费用 $\lesssim K_0/W_0$；另端相同。没有添 $k=0$ 的零点。

## 4. 两次 Poisson 和层归一

令 $V_1=W_1/a$，在 $B_1 z-D_1 y=L_1$ 上，整数 t 的一步是 $(z,y)\mapsto(z+D_1,y+B_1)$。双命中写 $z=u z'$, 则
$z'\equiv L_1\overline{B_1u}\bmod D_1v$。两个中心乘积在 t 的完整模 $uv$ 仅留下 $(h,uv)=1$ 的频率：逐个素数，局部常数恰抵消，余频等于该单点的系数。沿直线对 t 作 Poisson，得
\[
 \frac{Z_0}{D_1uv}\sum_{(h,uv)=1}
      {\rm e}_{D_1 v}(h L_1\overline{B_1u})\,
       \mathcal P\left(\frac{h Z_0}{D_1uv};
                 B_1/V_1,D_1/V_1,\frac{L_1}{V_1 Z_0}\right),          \tag{250'}
\]
其中 $\mathcal P$ 是把 $y/Z_0=(B_1/D_1)(z/Z_0)-L_1/(D_1 Z_0)$ 代入后，在 $z/Z_0$ 上的负号 Fourier 变换；另有 $W_1/W_0$ 的有界参数。无 $h=0$。记
\[
  H_*=V_1 R^2/Z_0=R W_1/(a W_0),\qquad J_*=R.
\]
由快衰减只留 $0<|h|\lesssim H_*$。若 $H_*$ 小固定幂可略去整个块，非空块上有 $V_1\gtrsim Z_0/R^2=W_0/R\gg1$（非零 k 强制 $\rho\lesssim A^{.02790}$）。所以此次完成 B 轴时 $B_1=0$ 已由 $(B_1,D_1)=1$ 自动排除。

再以 $c=D_1 v$ 对 $B_1$ 作 Poisson，原门恰是 $(B_1,c)=1,\ (u,c)=1$。$j$ 长度 $c/V_1\asymp J_*$，保留
\[
 \frac{W_0}{R}\sum_{(h,uv)=1}\sum_j
   \sum_{v\mid c,\,(u,c)=1}
          \frac{S(L_1h\bar u,j;c)}{c}\,
           \mathcal W\left(\frac{c}{V_1R},\frac h{H_*},
                                            \frac j{J_*}\right).    \tag{251'}
\]
这里 $Z_0 V_1/(D_1 u v)\asymp W_0/R$，其比值入实帽。$j=0$ 用 $(L_1h,v)=1$，$\sum_{v\mid c,\ c\asymp V_1R}|c_c(L_1h)|/c\lesssim1/v$，由 $(c,L_1h)$ 的除数展开即得。合所有 $u,v,h$ 后 $\lesssim W_1 R/a$，总相对 $\lesssim K_0/W_0$。

非零频取 $|h|\asymp\delta H_*, |j|\asymp\tau R$，两符号各固定。第 295 篇 (3) 的两尖点为 $r=u,\ s=v$，固定指标 $|L_1|$ 与 $uv$ 互素，h 的单位筛只依 h。Bessel 变量的尺度平方为
\[
 \frac{|L_1|H_* R}{u(V_1R)^2}\,\delta\tau
          \asymp \frac{|k| Q_0}{Z_0 W_1}\,\delta\tau
          =\xi\delta\tau,\qquad \xi\lesssim1 .
\]
如 (243′)，在这归一 Bessel 变量、h 与 j 各自块尺度上作共同光滑分离；$c/(V_1R)$ 在固定正紧段，前次 Fourier 帽和此次变换关于各自频率均有任意次衰减。$H_*J_* /(uv)\lesssim1$，故每个 $u,v,a,k$ 代入 295，包含 **$\sqrt u$** 的复原以及短块 $\sqrt{\delta\tau}$ 吸收 $(\delta\tau)^{-7/64}$ 后，非零两频费用
\[
 \lesssim \frac{W_0}{\sqrt R}\sqrt{R H_*}
          \,\xi^{-\vartheta}
              (1+\sqrt{|L_1|}/R^2)^{1/2},
          \qquad \vartheta=7/64.                                   \tag{252'}
\]
因 $\xi^{-1}\lesssim K_0,\ |L_1|=\xi Z_0 W_1/a$，两因子之积
$\lesssim K_0^\vartheta+(W_0/R^{3/2})^{1/2}
 \lesssim (W_0/R^{3/2})^{1/2}$。
最后一步用 $W_0\gtrsim A^{.43750-.02790}$ 和 $R\le A^{.200060+o(1)}$。合 $O(R^2)$ 对、$a\mid k Q_0$ 及 $|k|\lesssim K_0$，除以 $W_0 Z_0$，得
\[
 \lesssim K_0 (R^{3/2}/W_0)^{1/2}
       \lesssim A^{.02790+.150045-.21875+o(1)}\rho^{-1/2}
       \lesssim A^{-.0407}.                                        \tag{253'}
\]
这给出 (249′) **整体非零倍差**的负幂上界及 (248′)。不声称单个单位类或原线性和中的任意逐点掩码也有此界。

## 5. 第一矩与原缺口

由 (246′)–(248′)，每 g、$\rho$ 对 $N Z$ 的相对费用至多
\[
 \lesssim \frac1{\rho\sqrt g}
       + {\bf1}_{Q_0\ll N^2R}\frac1{\sqrt g}
                         \sqrt{\frac{N^2 R}{A\rho}} .               \tag{254'}
\]
第二项若非空，必有 $\rho\gtrsim A^{.047215-.02026}$，故根号 $\lesssim A^{-.00334}$。按 $\rho\mid Q$ 合计，得到每 g $\lesssim NZ/\sqrt g$。若不用真中心矩，只在 $\rho=1$ 对乘积长度直接大筛则另有 $\sqrt{1+K_0}$，中心位置每 g 相对仅 $A^{-.010}$；(248′) 把这一乘法路径恢复到 $A^{-.02375}$。**还原全部 g 后仍超 $\sqrt G$**，而原真权按位置除数计数已有整段 $O(NZ A^{o(1)})$。因此 (253′) 是正扩张第二矩的进展，不是第一盒主方差的新净省。要越线还须在 (246′) 前利用两组乘法列的真实相关，不能直接删除 (249′) 的零差。
