# #478 真全纯顶带：原第一数字的短帽，以及 h 尺度变化的兼容性

沿 [强左真 L](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/70d941dd) 和 [真全纯顶带](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0a47b0d4) 同一个真实高左低 D 六坐标格。只针对真 \(L=rr'st\)-new **全纯**顶带：原 \(z,K,Y\) 和单位两列仍在同一物理谱书写中。以下先独立支付原第一数字的真实 \(|a_1|\ll H A^{-.008000}\) 平滑部分；其余原帽可以按真实第一数字倍长重新分离成零处消失的数字帽。最后一节核对把这些帽用于重 Petersson 和低度中心所需的 h 尺度变化。不据此给 Maaß 或冻题结论。

## 1. 一个真第一数字变短，而 raw n 不改定义

固定原 \(p=rs,p'=r't\)。写 \(a_1=H_1 v\)，\(H_1=H A^{-.008000}\)；\(\psi_1(v)\) 可为原帽乘固定短 cutoff，归一导数一致。第二帽仍在 H 上，\(n=a_1p'-a_2p\)，原 \(|n|\asymp M_1=z H S^2\) 及两个真实符号模式不变。固定 \(n\) 的原 Poisson 是
\[
 \beta_n=\frac{H_1}{p}\sum_h e_p(h n\overline{p'})\,
 \widehat F_n(hH_1/p),
\quad
 F_n(v)=\psi_1(v)\overline{\psi_2((H_1 v p'-n)/(Hp))}.
\tag{1}
\]
沿此前的真实右非单位 raw 轴付款，恢复所有 \(n\ne0\) 时用的只是各 \(n\) 至多一个数字表示及原两个 H 大罩的支持计数；窄 \(a_1\) 只缩这些正计数，谱大筛在这一处本可取任意该支撑的复权。因此可在恢复后的同一真全纯项使用 (1)。没有补入 \(n=0\)。\(F_n\) 的 \(v,n/M_1\) 归一固定阶导数仍有界，因为 \(H_1/H\le1\)；\(h\) 真宽 \(R_1=p/H_1\) 和 Fourier Schwartz 模式不按旧 R 强行切断。

这里先在**整个原**实际谱段除掉原 \(h\) 截止以外已付的 Schwartz 尾（不省略原 \(m/Y\) 的固定谱窗）；再把数字帽在 raw n 扭转中线性拆短支和长支。两支延用真 h 单位谱窗，宽 h 延拓在两支精确复合回原帽；不能只用旧 R 的 h 窗先把短数字变换，再宣称得到 \(\sqrt{H_1/H}\) 效益。若要求恢复任何非单位 h，可用下节独立估计，不把它们强塞到单位 h 的 Voronoi 导子。

## 2. 全纯谱比较的真小数字节省

记 \(R_p=p/H\asymp R,\ T=pL/M_1\asymp S^4/(Hz)\)。主项真单位 h 仍用 \(P=p\)。令 \(e=(h,p)\) 对任何真 \(h\ne0\)，若在 Fourier 主窗 \(|h|\lesssim_* R_1\ll p\)，则 \(e=1,r,s\)；余尾用原平滑任意幂。写 \(h=e j,\ P=p/e\)，则 \((j,P)=1\)，原 additive twist 分母 P。这里 \(P=p\) 用已证原单位双素尖点，\(P=r\) 或 s 用 [#283 (2)–(6)](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 的真正正合素数分母；\(W_*=L/P=e p'\)，\(\mathscr C=P L\)。合成原 \(W_Q\) 与 \(W_{W_*}\) 仍是同一 L-new 空间中真实 Atkin–Lehner，酉且不会额外加 level；实际相位为 \(e_P(-m\overline{e j})\)，反射支只换共同符号。因原 x 为 \(j\overline{p'}\)，(2) 中的共轭是 \(\overline{x W_*}=\overline{ej}\pmod P\)，不是把减弱分母后的导子继续写 pL。\(h=0\) 则 \(P=1,W_*=L,\mathscr C=L\)。

每个 e≠p 的前因子是 \(H_1 M_1/(p\sqrt{PL})\)，真对偶长度 \(T_e=PL/M_1=T/e\)（谱权小幂余量、超顶 Schwartz 尾照原）。固定 \(h=e j\) 的公共 \(j/(R_1/e),n/M_1\) smooth 模式合法，h 帽既不来自素数 GRH，也不插入依赖 m 的算术筛。原 h 模 P 的逆元在区间 \(\ll_* R_1/e\ll P\) 内至多常数重数。按模 P 正 Parseval，
\[
 \left\|\sum_{j}\omega_j e_P(-m\overline{e j})\right\|^2_{m\asymp Y_e}
 \ll_* (Y_e+P)R_1/e
 \ll_* T_e R_1/e.
\tag{2}
\]
第二步用 \(T_e/P=L/M_1\gg A^{.14}\)；对 m 的既存单位门删减只缩本正范数。权二也可在 \(\Re w=\epsilon\) 用普通尖点 Voronoi gamma，无小端极点，\(Y_e/T_e\) 到第一非空块的损失只是 \(A^{o(1)}\)。原 H 下该列由 \((H M_1/(p\sqrt{p L}))\sqrt{T R_p}=\sqrt{H M_1/p}\) 控制；现在
\[
 \frac{H_1 M_1}{p\sqrt{PL}}\sqrt{T_e R_1/e}
      =\sqrt{H_1 M_1/(pe)}.
\tag{3}
\]
\(h=0\) 单独为 \(H_1M_1/(p\sqrt L)\sqrt{L/M_1}=H_1\sqrt{M_1}/p\)，相对旧列为 \((H_1/H)/\sqrt{R_p}\)。无 h 除数计经过零。

真 \(\alpha\) 与 K 不动，\(K\gg G^2\)；固定 A 的逆 Hecke、Deligne 及真实 AP 间距沿 [全 AP 低 K 的原 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/fdf2fd6e)，仍是 \(\sqrt{K/G}\)。谱 H 用同一 L，\(K,T_e\le L A^{-\delta}\)，无需乘积长度或改变原固定 A。原第一 Bessel 给 \(\mathsf Z\ll_*\sqrt{zK/(FS^2)}\)。由原 \(NS\) 外尺度及四标签归一，对 e=1, r, s 的实际相对界是
\[
 \ll_* \frac{HS^2}{N}\,z\sqrt{G/F}\frac{K}{G S^2}
             \frac{\sqrt{H_1/H}}{\sqrt e}.
\]
故整段短第一数字的全纯顶带付 \(\max(h_0+2\sigma-\nu_{\rm left})-.004000=.002923-.004000=-.001077\)；两个坏 h prime 还额外付 \(S^{-1/2}\)。若原支已保持 h 单位，这只是同一允许运行中额外复算，不表示有两个新非单位主项需要重新加入。

即使在单位 h 分支，欲另删 \(r'\mid h\) 或 \(t\mid h\)，用真 h-选择的稀薄长 \(O(R_1/S)\) （无非零样本时空），其 modulo p 的重数同上，仍得 (2) 的单位型导子、但多节省 \(S^{-1/2}\)。这项证明对任何 \(H A^{-.008000}\lesssim H_1\lesssim H\) 一样成立：真非零 h 倍数若存在，其带 Schwartz 权的数 \(\ll_*R_1/S\)，不加一个任意自由原点。所以后续可以假设 h 真单位于四个 prime，且真实 h 宽可以略过 S；不会误称原 \(R\) 还控制每个新 \(H_1\) 的 h。

## 3. 剩下的真长数字 dyads，稍长 h 不毁已有接口

在同一个原 Fourier 帽内先扣短 cutoff，余部按 \(H_1\in[H A^{-.008000},H]\) 作真实有号 smooth dyads；它们的 \(\psi_1(0)=0\) 严格成立，\(\psi_2\) 仍是 H 大罩。不得在 H-归一中将整个长支视作导数一致；用各真 \(H_1\) 自己的 \(\psi_1(v)\) 和 \(R_1=p/H_1\)。保留原 \((H_1/H)\) 这一 β 新前因子。

给定固定 \((r,r',s,t),n_{\rm raw}\) 等模式，在任何 \(P_1\mid p\) 的实际旧列/轴估计中，\(P_1>1\) 时
\[
 (H_1/H)^2 R_1(1+R_1/P_1)
     =R_p(H_1/H+R_p/P_1)\ll R_p ,
\]
因 \(P_1\gtrsim_* S\)。若 \(P_1=1\)，则 \((H_1/H)R_1=R_p\) 恢复原 \(\ell^1\)。故原重 Petersson 恢复两局部单位平均 (分别 \(1/(\ell-1)\))、纯 h 相位的右非单位 m、辅助旧源的第二列估计在同一 β 前因子下保持：\(Y/e_1+P_1\) 的原缩格因子未变，唯一改变的 h 重数正被上式吸收。第一列 α 及其单位恢复不变。真几何 r/s 的仿射载体不再用 \(|h|<r',t\) 排零，而用上节已经付掉 \((h,L)>1\) 后真实 \(r',t\nmid h\)；两条原零矛盾是整除 h 而不是大小斜率。原大几何、人工大 D 的逐 h 绝对预算只用 \(R_1\) 替代 R，再由 \(H_1/H\) 逐项抵消。真 W 项不在正检查后添加新 prime 图。

在低次数 Hecke–ANOVA 上，≤2 的逐 h 绝对计数同样抵消。三次数不再声称包络严格不交；对每个模板，交叉仍给整数 \(\gamma=\pm(\begin{smallmatrix}1&0\\c&1\end{smallmatrix})\)、\(|c|\ll_*Y/p\)，且 \(c\equiv h_2-h_1\) 于 active r/s，\(c\equiv0\) 于 active r′/t。若两 h-prime 被选，\(rs\gg |c|+R_1\) 给整数 \(c=h_2-h_1\)，另一个 passive-output prime 使 \(h_2-h_1\) 为其倍数；若只一个 h-prime，另两个真 prime 的乘积强迫 \(c=0\)，再得 \(h_2-h_1\) 为该 h-prime 倍数。故重叠重数 \(O_*(1+R_1/S)\)，每个 h 的自身重数仍固定。左 \(\ell^2\) 包络按 Cauchy 在同一正期得到 \(\sqrt{R_1(1+R_1/S)}\)；乘 \(H_1/H\) 至多 \(O_*(\sqrt R)\)。原三个中心的全窗负幂保持。这里也不对任何后续 b/q 新掩码调用低次数付款。

结论：真实短第一数字的全纯顶带已付，其余可在上述同一原比较切成真正 \(\psi_1(0)=0\) 的 dyads。任何进一步共同 B 的 h 平均必须用新的 \(R_1\) 与这一 \(H_1/H\) 前因子，而不是重用旧短 h 支持。还没有估尽全纯顶谱或冻结命题。


[Exact conductor, packet and Poisson audit](check_478_native_holo_short_raw_digit.py).
