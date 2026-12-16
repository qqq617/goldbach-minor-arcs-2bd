# 47.18 独立商 Gram：六步闭路的反向配对同频部分

接[独立商 Gram](2026-12-16-4718-independent-quotient-gram.md)和[共享 d 短帽](2026-12-16-4718-sparse-d-covariance.md)。本稿只支付六次迹中三个反向配对、且每对的对偶频率互为相反数的**指定子和**（仅异质或只共享短右素数的边）。“同频”指取共轭以后相同。没有得到整个六次迹、非同频配对或未配对闭路的解析上界；不闭盒。

## 1. 量纲、精确配对及截帽

沿用 \(q_Q=dQ,\ Q=st\asymp S^2,\ K=FM,\ M\asymp NS,\ d\asymp N\)；\(s,t\) 内部互素，各是一长一短右素数的积。每个 \(Q\) 的拆法只有有界多个，入同列后按有限次 Cauchy；以下写一固定拆法。记 \(H_0=HA^{-1/200}\)、\(B=S/H_0\)。频率高帽在 \(a=0\) 恒为零。把列写成
\[
 f_Q(z)=\sum_{x\bmod q_Q}^{*}D_Q(x)e_{q_Q}(zx),\qquad
 D_Q(x)=\sum_{a,a'}\beta_{Q,a,a'}\,e_{q_Q}(-A(at-a's)\overline x).
\]
固定共同光滑模式下，分别对 \(a,a'\) Poisson；列支撑可以截在 \(Y=A\bar x\) 在模 \(ds,dt\) 的居中代表 \(y_s,y_t\) 都为 \(O(N B A^\epsilon)\)，每个 \(|D_Q(x)|\ll H^2 A^\epsilon\)。从两高帽的 Fourier 衰减把其余点的逐点贡献做任意多项式小，再乘有限次总长度；这一截帽只依赖 \(d,Q,x\)，不依赖相邻列或行。若内列尚未有 \((A,st)=1\)，可在原真实行先删除质因数整除 \(A\) 的列：按[短对偶窗 §1](2026-12-16-47-18-short-dual-lift.md)的绝对包络，固定短因子总质量 \(\ll V A^\epsilon\)，固定长因子 \(\ll(H+R)A^\epsilon\)，总质量 \(\ll S A^\epsilon\)；除数式 \(Ag-ur y\ne0\) 由 \(u\nmid Ag\)，不要求该指定右因子与 \(A\) 互素。只有除数级因子整除 \(A\)，平方差相对成本 \((V+H+R)/S\) 有固定节省。此删法在 r 放大之前。d 本来与 A 互素。

令 \(G_d\) 为以 \(Q\) 标号、行固定为同一个真素数 \(u\ne d\) 及 \(u\nmid k\) 的加权 Gram，窗 \(w(k/K)\) 共同、实且非负，取 \(G_d(Q,P)=\sum w f_Q(k\bar u)\overline{f_P(k\bar u)}\)。对于 \(Q\ne P\)，\(L=d\operatorname{lcm}(Q,P)\)，有精确的
\[
 G_d(Q,P)=\sum_j U_{QP}(j),\qquad U_{QP}(j)=K\mathcal C_{QP}(j)\mathcal J_L(j),
\]
\[
 \mathcal C_{QP}(j)=
 \sum_{\substack{x\bmod q_Q,\ x'\bmod q_P\ {\rm units}\\
 (L/q_Q)x-(L/q_P)x'+j=0\bmod L}}D_Q(x)\overline{D_P(x')},
 \qquad
 \mathcal J_L(j)=\sum_{u\sim N}^{*}\widehat w(jK/(uL))(\mathbf1_{u\mid j}-1/u).
\]
这与独立商 Gram 的 Poisson 式相同；有共享右因子时只是换成最小公倍数，\(\sum_x/L\) 的正规化给同余指示。交换列及 \(j\mapsto-j\) 共轭整个 \(U\)，即使 \(w\) 不偶。某独有质因子使 \(j=0\) 完全无项（各 Q 有同枚数的互异右因子）。非零 \(j\) 只需保留 \(|j|\ll A^\epsilon LN/K\)；此处 \(|\mathcal J_L(j)|\ll A^\epsilon\) 按 \(u\mid j\) 的除数和及 \(\sum_u1/u\ll1\)，余部由光滑尾给任意幂小。绝不把 \(\mathcal J_L\) 的两部分分别当成原 Gram 的主项。

展开 \(\operatorname{Tr}(G_d-\operatorname{diag}G_d)^6\)。固定六边的一个配对方案，保留每对是相反方向的同一列对、且两个 \(j\) 互相为负的位置。此子和各项为三组 \(|U|^2\) 的乘积，确为非负；同方向重复不是本子和。设
\[
 E(Q,P)=\sum_j |U_{QP}(j)|^2
\]
并将不满足所研究边型的 \(E\) 置零。该子和按三条无向边的连通图计：四顶点是星或路径，三个顶点可成三角或有重边，两个顶点是重边。各情形均不超过常数乘 \(\sum_Q r_Q^3\)，\(r_Q=\sum_P E(Q,P)\)。例如路径用 \(\sum_{Q,P}E(Q,P)r_Qr_P\le\sum_Qr_Q^3\)；三角用 \(E(Q,P)\le r_Q\) 然后同样归到路径型，重边可视为允许顶点重合的树式。固定配对数为常数，重叠时因为子项非负可取上界。没有把不匹配的 \(j\) 纳入 \(E\)。

## 2. 同列短距计数

用环 \(\mathbb R/\mathbb Z\) 等宽分桶，宽 \(\asymp \xi=A^\epsilon N/K\)。若一对截帽位置能出现于 \(\mathcal C_{QP}(j)\) 的中央窗口，其 \(x/q_Q,x'/q_P\) 相差至多 \(O(\xi)\)（环距离；进同桶或有限邻桶）。记 \(\ell_Q=\sum_I n_Q(I)^2\)，其中 \(n_Q(I)\) 是列 \(Q\) 的截帽位置数。则其和其它列组的短距对数至多
\[
 \ll \sqrt{\ell_Q}\sqrt{\#\mathcal P\sum_{P\in\mathcal P}\ell_P}.
 \tag{1}
\]
循环末桶同开头相邻；桶宽按整数桶数取整，只有固定比值误差。以下 \(T\asymp NS/F\) 是 \(q_Q N/K\)，小幂可吸收。对每一固定 d，
\[
 L_d:=N T B^4,\qquad
 \sum_Q\ell_Q\ll L_d A^\epsilon,\qquad
 \max_Q\ell_Q\ll N B^2 (T/H_0+\sqrt{NS})A^\epsilon
                   \ll N B^2 T/H_0\, A^\epsilon.             \tag{2}
\]

证明：同列两个 x 的中心差 \(\Delta\) 满足 \(|\Delta|\ll T A^\epsilon\)。若 \(\Delta=0\)，截帽总点数每列 \(O(NB^2 A^\epsilon)\)，因 \(y_t\equiv y_s\bmod d\)；总 \(O(N S^2B^2 A^\epsilon)\)。非零 \(\Delta\) 时令
\[
 B_i=\Delta y_i y'_i-A(y'_i-y_i),\qquad i=s,t.
\]
必须 \(di\mid B_i\)。当两 \(B_i\ne0\) 时，先选 \(\Delta,y_s\)；模 d 求得 \(y'_s\) 唯一或无解，因为 \(A y_s\) 单位并须解 \((\Delta y_s-A)y'_s=-A y_s\)。在区间内提升 \(O(B A^\epsilon)\) 种；\(y_t,y'_t\) 分别同余模 d，再各 \(O(B A^\epsilon)\) 种。非零整数 \(B_s,B_t\) 的除数恢复 \(s,t\)。总 \(O(N T B^4 A^\epsilon)\)。若一个 \(B_i=0\)，\((\Delta y_i-A)(\Delta y'_i+A)=-A^2\) 给除数级的二元组，同側分母放 \(O(S)\)，其余两个短差给 \(O(T S B^2 A^\epsilon)\)；两个均零 \(O(T S^2 A^\epsilon)\)。这些和 \(\Delta=0\) 均更小。取居中差时加减 \(q_Q\) 不改变模 \(ds,dt\) 的整除。

对有指定共享短素因子组 \(g_s\mid s,g_t\mid t\)，\(g_s,g_t\in\{1,\hbox{一枚短质数}\}\)，\(G=g_sg_t\) 固定（也允许 1），有更精确的
\[
 \sum_{Q:\,g_s\mid s,\ g_t\mid t}\ell_Q\ll L_d/G\cdot A^\epsilon.       \tag{3}
\]
双非零时 \(y'_s\) 可在模 \(d g_s\) 解，\(y'_t\) 在模 \(d g_t\) 解，归入 \(\ell_Q\) 的位置全为单位，分母系数非单位时无解。分别只剩 \(O(B/g_s),O(B/g_t)\) 个提升，因 \(B\gg R\)，且 \(y_t\) 仍有 \(O(B)\) 种。若一 \(B_i=0\)，该侧分母的选择降为 \(O(S/g_i)\)，非零侧的一个 \(O(B)\) 选择降为 \(O(B/g_{\mathrm{other}})\)；若两者零，两侧分母自由数均降。零差列数亦仅 \(O(S^2/G)\)。

单列的最后界用一张帽即可：固定列一个 x，另一 x′ 落在长 \(O(T A^\epsilon)\) 的模 \(ds\) 整数区间，要求 \(A\overline{x'}\) 在模 \(ds\) 的长 \(O(NS/H_0)\) 的短区间。这给 \(O((T/H_0+\sqrt{NS})A^\epsilon)\) 个。详见一次完全 Fourier：对两个区间分别用模 \(m=ds\) 的正规化 Fourier；零对零 \(\ll T/H_0\)，其余 Weil 给 \(\ll m^{1/2}\tau(m)\sqrt{(a,b,m)}\)，因 \((A,m)=1\)。对 \(h\mid m\)，非零而 \(h\mid a\) 的 Fourier 模长和 \(\ll\log(2m)/h\)；零模系数至多 1。将 \(\sqrt{(a,b,m)}\le\sum_{h\mid(a,b,m)}\sqrt h\) 代入，两坐标同时非零和恰一坐标为零的余项均为 \(m^{1/2}A^\epsilon\)（相应除数和 \(\sum_{h\mid m}h^{-3/2}\)、\(\sum_{h\mid m}h^{-1/2}\)）。可能回绕分成至多两段，因 \(T/m\ll1\)。每列共有 \(O(NB^2)\) 个 x，得 (2)。

## 3. 异质及只共享短因子的乘数

一边固定 Q,P，令 \(G=(Q,P)\)，本节它只含短右因子。\(m_{QP}(j)\) 表示 \(\mathcal C_{QP}(j)\) 中的截帽位置数（不计其振幅）。对每侧，独有右质因子强制 \(x\) 模 \(Q/G\) 的单位值（否则无解）。所以 \(y_s,y_t\) 模 \(s/g_s,t/g_t\) 分别固定，同时 \(y_s=y_t\bmod d\)。写进两条模数的算术级数后，二元位置落在长 \(D_s\asymp Ng_s/H_0,\ D_t\asymp N g_t/H_0\) 的矩形及一个指数 d 的仿射格上，容许小幂。齐次格为
\[
    (s/g_s)b_s-(t/g_t)b_t\equiv0\bmod d .
\]
换 \(b_s/D_s,b_t/D_t\) 的缩放后，格的余体积 \(\asymp1/\mu\)，\(\mu=NG/H_0^2\)。矩形的任意平移内至多 \(O(1+\mu+1/\lambda_1)\) 点，\(\lambda_1\) 为最短非零向量长度。实证：若 \(\lambda_1\) 大于常数只可能有至多个点；否则最短向量在格中本原，伸成基。平行线间距是余体积除以 \(\lambda_1\)，在每条线上点间距 \(\lambda_1\)；相乘即该界。这包括只见到一条线的情况。两个代表决定 x 模 \(q_Q\)，并且在同一边上 x 决定 \(x'\)（同余能解时除 \(L/q_P\) 后唯一）。故 \(m_{QP}(j)\) 同时不超过两侧各自的上述最大值。

固定 d、固定 G 及其分配，若某列最大值 \(\ge X\gg1+\mu\)，有非零短向量 \(|b_i|\ll D_i/X\)。两 \(b_i\) 必均非零（两边未共享部分与 d 互素，且 \(D_i<d\)）；固定两 \(b_i\) 和 \(t/g_t\) 后，\(s/g_s\) 的模 d 类唯一。\(s/g_s,t/g_t\gg d\)，因为未共享部分至少含一枚长质数。这给这类列至多
\[
       n_X\ll (S^2/G)\cdot \mu/X^2\ A^\epsilon.
       \tag{4}
\]
低档 \(X\lesssim 1+\mu\) 直接 \(n_X\ll S^2/G\)。半范数小幂和截断放大的 \(A^\epsilon\) 均可在最终预算之前预留，尤其 \(D_i<d\) 有固定严格余量。

在一档 \(m_{QP}(j)\asymp X\) 的边及频率，\(|\mathcal C|^2\ll H^8 m_{QP}(j)^2 A^\epsilon\ll H^8 X m_{QP}(j) A^\epsilon\)。同一位置对决定唯一中央 \(j\bmod L\)，中央窗口小于 \(L\)（至多常数次），所以按 (1) 数全部此档 \(j\)；高档相邻列 P 必在 (4) 的子集。用 (3)，固定中心 Q 的对应边平方能量之和
\[
 \ll K^2H^8 X\sqrt{\ell_Q n_X L_d/G}\,A^\epsilon.
\]
相对于 \(K^2H^8 S\sqrt{\ell_Q L_d}\)，因子至多 \((1+\mu+\sqrt\mu)/G\ll 1/G+N/H_0^2\)。后者有界。每列右因子数是四，故可能共享集合与拆法均有界；频率重数档仅对数多个。于是所有本节边可以同时放进同一个对称 \(E\)；兼容同一闭路内不同类型的边。对 \(G=1\)，该论证也纳入短帽可能多击的所有例外 d，不只唯一峰的泛型列。

## 4. 预算与未解决子项

令 \(\tau=N S^2 H^2,\ C_0=S^2,\ R_0=NK\)。由 (1)–(4)，对固定 d 的指定配对子和
\[
 \sum_Q r_Q^3
 \ll (K^2H^8)^3 S^3 L_d^{5/2}(N B^2 T/H_0)^{1/2} A^\epsilon
 \ll C_0^4 R_0^3\tau^6\,(H/H_0)^{12}H_0^{1/2} A^\epsilon.
\]
相加 d 再开六次根并用 d 的 Hölder，按完整六次迹充分门槛同样归一，费用
\[
 \frac{FNH^2}{S^2}\cdot\frac{S^{4/3}}{\sqrt{NK}}
            \cdot (H/H_0)^2 H_0^{1/12}
 \le A^{-24388/12000000+O(\epsilon)}.
\]
使用独立外框 \(y\in[.266975,.267177],\pi\in[.498325,.498527],\eta\in[.061649,.061851],d_D\in[.211499,.215501],c_j\in[0,.001965]\)，\(\sigma=\pi+\eta-d_D-c_j,\ h=y+\sigma+\pi+\eta-1,\ f=y-d_D-c_j\)。指数就是 \(f/2+2h-7\sigma/6+.010+(h-.005)/12\)；最大在 \(y,\pi,\eta\) 同取上端并且 \(d_D,c_j\) 取下端。[配套脚本](check_4718_paired_sixth_cycle.py)还核验 (2)–(4) 中只需的严格标度不等式及配对共轭的有限同余版本。

这不是对迹范数作部分开根后声称已控制全算子：它只说明完整六次迹展开中，这一指定子和在同一预算内，应与余项分开。同一列原 Gram 对角仍由[共享 d 短帽 §1](2026-12-16-4718-sparse-d-covariance.md)的 \(-.012035,-.005620\) 支付。带共享长因子的边、反向配对但不满足 \(j'=-j\) 的项，以及未反向配对的六步闭路，均未在这里支付；尤其没有证得实际 fixed-A bulk 的符号平均。
