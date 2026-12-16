# 47.18 原真行剪切的单整数对偶频率

这是[秩一剪切稿](2026-12-16-4718-native-shear-rank-one.md) §1 相同**初始正放大**后的一条精确、完整傅里叶表达。同样保留真 u、真 r=v₀p₀，先取一个合法共同帽 T，并在非负 W 放宽 d 成整数 \(d=u-\ell g\)。在这一支中不作坏整行剪切（它会破坏共帽在 ℓ 上）。这里只有稀薄对偶频段付款及一个小频能量的充分目标；没有证明泛型带号平均。

## 1. 一个 m 的精确式

在原正 W 取非负光滑 \(\ell\)-窗 \(w(\ell/L)\) 包住原窗（固定倍支撑于 \(0<\ell<u\)）、独立权 \(\omega_g\) 包住 g 窗。对外权用 \(A^\epsilon\) 包络，不能先在 signed 项上这样扩大。设 \(C=NS,c=ur\)，保留 \((A,c)=1\)，\(X=Ag/d\) 是真单位时才计。令 \(U=|T|^2\)。可用 \(U^\circ=P_u U P_r\)（已付真约导子在先，见秩一稿），或暂只陈述对完整 U 的恒等式。任一种记为 \(U_0\)。

定义 \(F_c(t)=U_0(-A/t)\) 对 \(t\in U_c\) 的值，别处为零；\(\mathcal K_c(m)=\sum_{t\bmod c} F_c(t)e_c(mt)\)。由于
\(-A/X=\ell-u/g\bmod c\)，且 \((g,c)=1\)，由普通加性 Fourier 反演与 \(\ell\)-Poisson 得
\[
 W_c(U_0)=\frac Lc\sum_{m\in\mathbb Z}
      \widehat w(Lm/c)\,B_r(m)\,\mathcal K_c(m),
 \qquad B_r(m)=\sum_{g\asymp G}\omega_g e_r(m\bar g),                 \tag{1}
\]
这里 \(\widehat w(y)=\int w(x)e(-yx)\,dx\)，无第二个 A，可直接从
\(F_c(t)=c^{-1}\sum_m\mathcal K_c(m)e_c(-mt)\) 检验正负号。单位筛由 \(F_c\) 的零延拓精确实现，不能在有理项里用非单位逆元。双坐标剪切 \(\ell+A/y\) 就是 (1) 在 \(U_r\) 的同一坐标，(1) 本身无需 Schatten。若 \(U_0=U^\circ\)，反演 \(t\mapsto -A/t\) 在每个单位轴独立置换，故 \(\mathcal K_c(m)=0\) 当 \((m,c)>1\)，是精确的零，不是忽略主轴。

若 \(U_0=U\) 并写 \(U_c(X)=\sum b_{Q,\kappa}e_c(\kappa X\overline Q)\)（\(Q=st\)；在用真互素内对时先按原稿付款），则
\[
           \mathcal K_c(m)=\sum b_{Q,\kappa} S_c(m,-A\kappa\overline Q).       \tag{2}
\]
(2) 本身不等于把去单位平均后的 \(U^\circ\) 在因子层级省略补偿。给 \(U^\circ\) 写显式 Kloosterman 时，各局部斩掉零频率后仍必须保留 \(+1/(p-1)\) 的常数（见秩一稿 §3），或直接用 (1) 的物理 \(F_c\)。

## 2. 真实样本的 12 次矩及绝对支付

对任一固定正整数 \(k\)，有
\[
 \sum_{r\asymp S}\sum_{b\bmod r}|B_r(b)|^{2k}
                  \ll_* S^2G^k+S G^{2k}.                            \tag{3}
\]
即使各 r 的有界 g 权在本正计数中不同，取绝对值后此上界不变。由正交，数
\(\sum_{i\le k}\bar g_i\equiv\sum_{i>k}\bar g_i\bmod r\)。若是真有理数等式，任一素数在 \(g_1,\ldots,g_{2k}\) 中的最高正阶必须至少出现两次：否则乘 lcm 后模 p 仅一个单位项，矛盾。因此 lcm 至多 \((\prod g_i)^{1/2}\ll G^k\)，对每个 lcm 只需除数级地选择所有 g。否则分子清分母成为非零整数（高度多项式），r 只能是其除数。补乘每个 \(r\ll S\) 的正交因子得 (3)，未假设 g 是素数，也与初始 d 放大相容。真 r 的两个分离尺度标签始终有界重数。

取 \(k=6\)，所有独立角点 \(6f-\sigma\le-.014407\)，所以 (3) 为 \(\ll_*S^2G^6\)。主 \(m\) 截至 \(O(C/L)\)（预留任意足小幂的 Schwartz 尾），记 \(C/L\asymp S F\)，右频重复每 r 至多 \(O(F)\)。\(\sum_{c,m}|\mathcal K_c(m)|^2\ll_*C^3(SH)^2\) 由完整单位 T4 和按模 c 的 Parseval；选定 m 窗短于 c（任意幂尾先去）。对所有 c、m 的 B 平方和 \(\ll_*N F S^2 G\)，联合 Cauchy 在 \(N^2S^3\) 归一为
\( (G/F)^{1/2} H/\sqrt S\)，其中 \(G\lesssim F\)；这还是旧门槛 \(m_{\rm exp}/2=(2h-\sigma)/2\le.0019945\)。

* 若 \(|B|>\sqrt G A^{.00042}\)，由 (3) 截平方尾得 \(A^{-.00420}\) 的样本平方节省。与 \(\mathcal K\) 配对后，归一指数 \(\le-.0001055\)。
* \(|m|\ll(C/L)A^{-.005}\) 的平方样本按 r 的频率重复 \(O(1+F A^{-.005})\)，完全忽略原谱掩码也少 \(A^{-.005}\)，因 \(F\ge A^{.049509}\)。故归一 \(\le-.0005055\)。
* 非零 m 中，若按 g 的精确子和删去 \((m,g)>G^{.55}\)，每个 m 至多 \(O_*(G^{.45})\) 绝对贡献，因大公因子是 m 的非零正因子。相对 \(\sqrt G\) 的 \(G^{-.05}\) 已付（例如先用原 \(|T|\ll_*S\) 去 \(G<F A^{-.001}\)，余 \(\log_A G\ge .048509-o(1)\) 给固定差）。这条改 B 本身；若三种剪切并用，先在旧完整 B 上支付前两条，再对未删的 \(m\) 绝对支付这个 g 子和，不声称高 B 的筛在改 B 后仍是同一筛。

因此还需在真正同一帽、普通非零 m 上的有号配对。一个足够的实质新估计是
\[
 \sum_c\sum_{|m|\lesssim C/L,\,(m,c)=1}|\mathcal K_c(m)|^2
   \ll C^3(SH)^2 A^{-.003989-\varepsilon_0},                       \tag{4}
\]
即逆元平方表的**短加性频带**质量少固定幂。只从 Parseval 得不到 (4)。把 \(m=0\) 混在非负 Fejér 短差计数里也不等价于 (4)。

## 3. 联合右小 g 的确切模数

对 (2) 的一份 \((Q,\kappa)\)，若 \((g,cQ)=1\)，有
\[
 e_r(m\bar g)= e_g(-m u\bar c)\,e(m/(rg))
\]
以及
\[
 S_c(m,-A\kappa\overline Q)\, e_g(-m u\bar c)
 =\sum_{\substack{x\bmod cg,\ (x,cg)=1\\ x\equiv-u\pmod g}}
         e_{cg}\!\left(m x-A\kappa g^2\overline Q\bar x\right).     \tag{5}
\]
CRT 模 c 取 \(x=g t\)，模 g 取 \(x=-u\)。若 \(Q\) 平方自由，\((A\kappa g,c Q)\) 对 Q 部分是单位（只需 \((A\kappa g,Q)=1\)），则 (5) 还等于
\[
                 \mu(Q)\, S_{cgQ}^{\,x\equiv-u(g)}(mQ,-A\kappa g^2).
\]
这里 \(S^{x\equiv-u(g)}\) 限 Kloosterman 变量在这一单位类：Q 局部正是单位 Ramanujan 和，不可忽略限制直接调用无特征的谱定理。限制可按 \(\varphi(g)^{-1}\sum_{\xi\bmod g}\overline{\xi(-u)}\xi(x)\) 作 nebentypus 分解。保留实因子 \(e(m/(rg))\)；在 \(G\) 接近 F 时可用同一帽光滑分离，较小 G 已在原正量付。若 \(|m|\asymp S F,\ |\kappa|\asymp SH\)，合并模数的 Bessel 自变量平方尺度
\[
 A |m\kappa|/(c^2 Q)\asymp A F H/C^2\asymp_{\log}1 .
\]
这只是确切的转换和尺度。并未对动态 Q（同时整除模数与第一频率 \(mQ\)）调用固定层谱大筛，也未支付 g 之间的真实符号配对。见[有限符号与 CRT 检查](check_4718_native_shear_one_frequency.py)。


## 4. 可直接使用的 raw 单频核：单位平均补偿全部付清

在物理投影 \(U^\circ\) 中，原互素内对的 \((Q,\kappa)\) 表保持不动；非零 \(\kappa\)、\((Q,\kappa)=1\)、\((Q,c)=1\)。对 \((m,c)=1\)，若 \((\kappa,c)>1\)，该项在 \(U^\circ\) 已为零。否则每枚 \(p\mid c\) 的局部因子精确为
\[
 S_p(m\overline{c/p},-A\kappa\overline{Q(c/p)})-1/(p-1),
\]
因为物理单位中心是 \(e_p(\eta y)+1/(p-1)\)，傅里叶变换常数部在单位 m 上给 Ramanujan 和 \(-1\)。分母随 u,v₀,p₀ 槽固定可倍区化。展开后，可把主项换成 raw \(S_c(m,-A\kappa\bar Q)\)，任一局部补偿与原 raw \((\kappa,c)>1\) 的子和皆绝对付清如下。

令 D 是被取为补偿常数的槽乘积（允许 D=1），\(B\mid D\) 是在原 \((\kappa,D)=1\) 容斥中的槽子乘积。对其余槽也作 \((\kappa,c/D)=1\) 的容斥，标记其中要求 \(a\mid\kappa\) 的槽积 a。因为 m 单位，a 槽的 Kloosterman 因子就是 \(\mu(a)\)；再把这部分移至遗漏槽。最后有效模数 \(q_*=c/(D a)\)，同一个非零 \(\kappa\) 须被 \(Ba\) 整除，外系数 \(\ll1/D\)。固定 D、B、a 后，剩余核为
\(S_{q_*}(m\overline{Da},-A\kappa\overline{QDa})\)；两单位变换只重排 Parseval 坐标。先在原真 \((m,c)=1\) 上写此式，再把平方范数上界延拓到所有 m。

用 [#578 §1 的前半证明](../codex/578-rational-differences-in-primitive-characters.md) 的**单位点加性能量**（即尚未转乘法角色之前的 \(L_c\)），将 \(\kappa/(Ba)\) 的帽用为 \(HS/(Ba)\)，仍为本原内有理数。固定遗漏实际标签的系数表只再筛 \((Q,Da)=1\)，独立于 \(q_*\)。在同一槽型按所有遗漏标签合计其系数平方，\((Ba)\mid\kappa\ne0\) 给除数级选择，剩下遗漏标签至多 \(D/B\) 种；不把同一个 \(q_*\) 在不同遗漏标签中去重。若 \(Da>1\)，其最小尺度为 R，且 \(Da\ge Ba\)，故
\[
     (C/(Da))^2+S^3H/(Ba)\ll S^3H/(Ba).
\]
该题已核 \(RSH/N^2\ge A^{.037497-o(1)}\)。于是这些遗漏行的加性能量合计
\[
     \ll_* \frac{Da\,S^5H^3}{(Ba)^2}.
\]
再在 m 上对完成 Kloosterman 作 Parseval，短帽（容小幂）重复的总因子 \(q_*+C/L\)。乘回外 \(1/D\) 的平方，所得 \(\mathcal K\) 补偿平方相对 \(C^3(SH)^2\) 为
\[
    \ll_* \frac{S^3H}{C^2}
      \left(\frac{1}{D^2B^2 a^2}+\frac{1}{D B^2 a L}\right).       \tag{6}
\]
真正局部补偿是 \(D>1\)；要在 raw 主项中恢复或删除 \((\kappa,c)>1\)，作其有限容斥取 \(D=B=1,a>1\)，同一式适用。两种情形均 \(Da\gtrsim R\)，且 \(S^3H/C^2\le A^{-.008839}\)，所以在 (1) 乘正常 \(B_r(m)\) 后也绝对少固定幂，不依赖两补偿间的符号。全部 D、B、a 是三个既定槽的子集，Dyadic 小损失照旧。

故可安全把未知项写成 (1)+(2) 的 raw Kloosterman 核、\((m,c)=(\kappa,c)=1\)，保留 \((Q,c)=1\)、原共帽及 B 权。不是将 \(P_u P_r\) 无条件从任意点表删掉，也不是把新剪切过的格子交给 #578。上述支付不触及该 raw 泛型有号平均。

## 5. 短频能量的真泛型短差

为 (4) 可在**非负平方量**中放开 \((m,c)=1\)，把低频窗用非负光滑大帽 \(w_0(m/M)\) 包住，\(M\asymp C/L\)。以前节 raw 真假局部付款先限定 \((Q\kappa,c)=1\)。在这个 raw 表上仍有完整 \(\sum_{c,t}|F_c(t)|^2\ll_*C^2(SH)^2\)：若要在 κ 的单位筛中保留系数表原样，按 \(b\mid c,\ b\mid\kappa\) 容斥；固定 b 后在 \(c/b\) 的单位上用 #578 §1 的加性形式，恢复原单位位置的重数至多 b，再用非零 κ 上 b 的除数级选择。各固定槽型的费用至多 \((C^2/b+S^3H)(SH)^2\) 量级（b 取该型的尺度），不超过完整界。令
\[
 {\cal C}_c(n)=\sum_{t\bmod c}F_c(t)\overline{F_c(t+n)}.
\]
由 Poisson 精确
\[
 E_M(c):=\sum_m w_0(m/M)|{\cal K}_c(m)|^2
      =M\sum_{n\in\mathbb Z}\widehat w_0(Mn/c)\,{\cal C}_c(n).       \tag{7}
\]
正负号按 §1 约定；帽尾给有效 \(n\lesssim L A^\epsilon\)。

* 若 \(|n|\ll L A^{-.005}\)（含零），用 \(|{\cal C}_c(n)|\le\|F_c\|_2^2\)，归一相对 \(C^3(SH)^2\) 已少 \(A^{-.005+o(1)}\)。
* 对任何 \(b\mid c,\ b>1\)，由正交，(7) 中限制 \(b\mid n\) 的整个有号和精确等于
\[
  \frac1b\sum_{j\bmod b}\sum_m
     w_0((m-jc/b)/M)|{\cal K}_c(m)|^2 .
\]
这一项本身非负；m 帽模 c 的重合至多 \(O(1+M b/c)\)，故它至多 \(\ll(1/b+1/L)c\|F_c\|_2^2\)。可直接按 b 固定槽数容斥排除 \((n,c)>1\)，而不对短差逐个取绝对。先付非单位 n 的全和，再去余下的短差，以免对已加短差掩码的和错用正投影。

在留下的 \(n\) 为单位处，原有理两份参数的局部指数为 \(\alpha/t-\beta/(t+n)\)，其中 \(\alpha,\beta\) 已乘实际单位 CRT 因子与 \(-A\)。令 \(s=t/(t+n)\)，则两个真单位的限制等价于 \(s(1-s)\) 单位，局部核恰为
\[
 e_p(-(\alpha+\beta)\bar n)
 \left(S_p(\beta\bar n,\alpha\bar n)-e_p((\alpha+\beta)\bar n)\right)
\]
再按 c 的三个素数相乘。被减的是缺失的 \(s=1\)（每个 p 分别缺失），非未经说明的原整模常数。Weil 保证 \(O(\sqrt c)\) 级的逐系数核，但对原两份真实有理权的 \(\ell^1\) 合计不达 (4)。故所欠是此处真正泛型 \(n\) 及两份有理权的共同有号平均，而不是短差、非本原短差或单位投影补偿。
