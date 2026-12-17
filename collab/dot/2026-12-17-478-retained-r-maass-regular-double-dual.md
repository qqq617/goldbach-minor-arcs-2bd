# #478 同一真实 a=1 Maaß 全 m：共享右合数层上两共用列同时变换

沿 [固定 A 短列的稀疏界](2026-12-17-478-retained-r-maass-full-m-sparse-fixed-a.md) 和 [原完整 m 比较](2026-12-16-478-retained-r-full-m-low-ap-maass-high-G-z.md)。保留同一高左低 D 六坐标格、真实 \(a=1,\ L=rr'st\) 四右新、非零 h、真 k/m 右单位、β 双单位均值投影，沿用项目 Dirichlet GRH 控实际 Möbius e 列。只改原第二正 Cauchy **交换后规则项**；第一稀疏真源范数、真实右单位恢复和原连续极点账不变。此为同一个完整 m 比较的一族新相关 \(G,z,d\) 条件，不推断一般高导子、原 \(a>1\) 或整个 #478。

## 1. 真共同模式与谱交换

沿 [f87e2f4 §2](2026-12-16-478-retained-r-full-m-low-ap-maass-high-G-z.md)，第一边用稀疏界稿式 (3) 的原真谱估计；第二边才固定 \(p=rs\asymp U\asymp S^2\)，合法扩大 \(p'=r't\) 为长度 U 的光滑正层平均。\(\mathcal Q=pU,\ L_0=XY/\mathcal Q\)，第一列 \(\chi(j)F(j/X)\) 为本原导子 \(d\ll G\) 的共用 smooth 列，第二列是真 β 帽，标准幅度支撑 \(m\asymp Y\)。有 \(X\ll_* K/D\le G S^2\) 且 \(Y\lesssim_* S^4/(Hz)\)。原层外共同除数若把两列实际缩短，以下 X,Y **指缩短以后**；相应 β 相位中的缩放是 p 中固定单位（不单位时原 β 严格零），原一切平方根长度因子照旧。第一 χ 的固定压缩非单位亦为零。每个真实原两符号和每个紧 dyad 光滑模式单独进行，原长尾先在完整 Voronoi 核付款。没有在扩大 \(p'\) 后保留会依赖它的原真右单位掩码，也不把 \(\overline{\chi(rr')}\) 当共同系数。

第二范数中的合成列为原 \((XYR)^{-1/2}\) 归一的 \(\sum_{jm=n}\)（\(R=p/H\)），保留共同的两个光滑帽。有真正共同的 beta 单位表
\[
 \mathcal B_p(m)=\sum_{h\ne0}u_h
 \prod_{\ell\in\{r,s\}}\left[e_\ell(a_\ell m\bar h)+\frac1{\ell-1}\right]1_{\ell\nmid m},
 \qquad 0<|h|\ll_*R,\quad |u_h|\ll_*1,
\tag{1}
\]
\(a_\ell\) 是固定单位标量，两个恰为同一个 \(e_p(w m\bar h)\) 的 CRT 分量。原实际阶段 Fourier/Mellin 分离只使 \(u_h\) 与两个归一 smooth 帽各自固定，允许有限阶导数和模式成本均为任意小幂；不假定 h 的权本身光滑。真 \(r,s\) 各新源只在扩层前用于真右标记，之后 (1) 作为共用输入。按 [#345 §4](../codex/345-a-periodic-column-and-an-arbitrary-column.md)、[#286 §§3–5](../codex/286-averaging-over-one-prime-of-the-level.md) 的同样两次低平凡连续主积分相消，交换到 \(P=p l,\ l\asymp L_0/Z\)，\(\Omega=V^2/Z,\ V\ge1\) 谱高倍段；\(P V^2\asymp XY\Omega/U\)。对角 \(U\)、原共同低连续误差 \(O_*(U+L_0)\) 均留原值。若 \(Y\lesssim S^3/d\)，原单变换的规则项 \(d^2 Y^2/S^6\lesssim 1\) 已够；只需实际 \(Y\gtrsim S^3/d\) 的新估计。若 \(L_0\le1\) 直接原层乘积大筛，无需交换。

## 2. 本原源/真投影的逐层归一

对 \((l,p)=1\) 的层，采用 [#285 式 (6)–(9)](../codex/285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的精确旧系数递推（也参见 [#465 §§2–4](../codex/465-transforming-both-columns-with-variable-external-primes.md) 的相同归一）。固定本原源 \(C\mid P\)、\(D_0=P/C,\ D_o\mid D_0,\ b_1b_2=B=D_o k k_2^2,\ k\mid(b_1,b_2)\)，\(Z_0=D_o k^{2\theta}/(D_0B)\le D_0^{-1}\)，\(\theta=7/64\)。共同的 Möbius 因子整数 \(v\asymp V_c\) 在同一个内和里，\(I=X/(b_1 V_c), T=Y/(b_2 V_c)\)，只计非空。每个倍段、局部选择的需估式为
\[
 E=\frac{Z_0 B}{V^2XYR}
 \sum_{\pi}^{V,*} w_\pi\left|
 \sum_{v\asymp V_c}\mu(v)\!\!
       \sum_{j,m}F(b_1 v j/X)G(b_2 v m/Y)\chi(b_1 v j)
               \mathcal B_p(b_2 v m)\lambda_\pi(j)\lambda_\pi(m)
                         \right|^2.
\tag{2}
\]
允许原 \((v,CD_o)=1\) 和腿部固定权。星号删去已在两次换层对扣的双平凡低连续源。\(w_\pi=|R_\pi(1)|^2\)；本原乘积谱大筛是 #285 (5)，没有把一般旧 Fourier 系数假作乘性。真 (1) 使 \((b_2v,p)>1\) 的**整块严格零**；先限制 \((b_2v,p)=1\)，之后再展开。若 \((b_1v,d)>1\)，同理整块零；余 \(\chi(b_1v)\) 只是可放在第二表的单位标量。

局部恒等式
\[
  \big(e_\ell(A_\ell m\bar h)+\tfrac1{\ell-1}\big)1_{\ell\nmid m}
 = e_\ell(A_\ell m\bar h)
  -\tfrac{\ell}{\ell-1}1_{\ell\mid m}+\tfrac1{\ell-1}.
\tag{3}
\]
取活动素积 \(e\)、标记素积 \(\delta\)、常数分支素积 \(\lambda=p/(e\delta)\)，均平方自由互素。标记先在真 m 列按局部 Hecke 分开：若 \(\ell\mid C\)，确切 \(\lambda_\pi(\ell m)=\lambda_\pi(\ell)\lambda_\pi(m)\)；若 \(\ell\nmid C\)，另有 \(-1_{\ell\mid m}\lambda_\pi(m/\ell)\)。于是第二真长度变为 \(T/\Delta,\ \delta\mid\Delta\mid\delta^2\)，系数至多 \(O_*(\delta^\theta/\lambda)\)；若唯一标记 \(\delta=\ell\mid C\)，局部次数恰一，系数可用 \(O_*(\ell^{-1/2})\)。这是真 m 的缩放，活动相位变为 \(e_e(w b_2 v\Delta m\bar h)\) 固定单位 w，仍带原 smooth 帽。没有投影与变换交换的推断。\(e=1\) 的所有 h 相位按常数处理。

任意 \(e\mid p\)，在真实 \(v,h\) 单位子集，两种逆元占用 \(v\bar h\) 或 \(h\bar v\) 的完整同余碰撞数都
\[
 \ll_* V_c R(1+V_c R/e).
\tag{4}
\]
不是 r、s 两份碰撞数相乘。交叉乘积整体模 e 后，固定一个 v、一个 h，剩乘积落同一整数类，区间长 \(O_*(V_c R)\)；每个非零合格乘积以固定除数界付款。h 原非零，任意合法支集只缩上界。\(e=1\) 也可直接用 \(V_c^2R^2\)。因此长度 M 的第二表归一平方不超过 \((M+e)V_cR(1+V_cR/e)\)，局部单位筛全保留。h、v 的固定权（包括 \(\mu(v)\)、\(\chi(v)\) 和经 smooth 分离得到的模式）可任意有界。归一变量 \(v/V_c,j/I,m/(T/\Delta)\) 的 smooth Fourier 分离把仅 v 变化的尺度拨到同一个 v 标量；(3) 的整除进入 \(\Delta\) 和固定分支，从未改变 h 与 v 的共同线性表。

## 3. 大 v 及全部低活动分支直接估

由 (2)–(4) 和 #285 (5) 得每个分支
\[
 E\ll_*\frac{Z_0}{V_c}\frac{\delta^{2\theta}}{\Delta\lambda^2}
  \left(1+\frac{U D_0}{\Omega B V_c^2\Delta}\right)
  \left(1+\frac{e b_2 V_c\Delta}{Y}\right)
  \left(1+\frac{V_c R}{e}\right).
\tag{5}
\]
全活动 \(e=p\)，\(\delta=\lambda=\Delta=1\)，且 \(V_c\ge p^{1/4}\) 时，将 (5) 展开。去掉 \(\Omega^{-1}\) 的四项至多 \(1+R/p+p/Y+XR/Y\)，长度余项至多
\(U/V_c^3+UR/(pV_c^2)+Up/(YV_c^2)+UR/(YV_c)\)。因 \(U\asymp p\asymp S^2,\ R\ll_* S,\ X\ll_*G S^2,\ Y\gtrsim S^3/d,\ d\le G\le F\)，且真框 \(2f<\sigma/2\)，全部 \(\ll_* p^{1/4}\)。

若 \(e\asymp S\)，\(1+V_c R/e\ll_* V_c\)。直接得到
\[
 E\ll_*\frac{\delta^{2\theta}}{\lambda^2}
  \left(\delta^{-1}+\frac{eX}{Y}
     +\frac{U}{\Omega\delta^2}
     +\frac{Ue}{\Omega Y\delta}\right).
\tag{6}
\]
若 \(\delta=1\)，则 \(\lambda\asymp S\)，足够。若 \(\delta\asymp S\)，则 \(\lambda=1\)：当 \(\delta\mid C\)，上述 \(\delta^{2\theta}\) 可换 \(\delta^{-1}\)；当 \(\delta\nmid C\)，\(\delta\mid D_0\) 且 \((b_2,p)=1\)，原 \(Z_0\le1/D_0,\ Z_0 b_2\le1/\delta\)，故 (6) 前两项另省 \(1/\delta\)。余 \(S^{2\theta}\ll p^{1/4}\)，且 \(Ue/(Y\delta)\ll d/S\)。若 \(e=1\)，非空意味 \(Y/(b_2 V_c\Delta)\gtrsim1\)，所以 (5) 的第二括号有界，给 \(E\ll_* \delta^{2\theta}R\lambda^{-2}(\delta^{-1}+U/(\Omega\delta^2))\)，\(\delta=1,S,p\) 三种都足够。即八个非全活动分支只用直接估，不需要它们有符号抵消。

## 4. 小 v 全活动：两列同变和真实常数

限 \(V_c\le p^{1/4}, e=p\)。(1) 全活动项在 p 上是一个精确本原加性相位，\((l,p)=1\) 确保每枚真 p 素数在 C 中至多一次。置 \(\kappa=p/(p,C)\mid D_0,\ W=C/(C,p)\)，\((W,p)=1\)。按 [#283 §§2–3](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 的同一个正合因子矩阵（此处直接核合数）：对真正单位 \(x=w b_2v\bar h\bmod p\) 取 \(\bar x_W\equiv(xW)^{-1}\bmod p\)，令 \(b=(x\bar x_W W-1)/p\)。\(M(x)=W^{-1/2}\bigl(\begin{smallmatrix}xW&b\\pW&\bar x_W W\end{smallmatrix}\bigr)\) 的行列式为 1，\(C\mid pW\) 且 \(W\) 精确正合；对任意两 x，矩阵商是 \(\Gamma_0(C)\)，下左元为 \(pW\) 乘两个末系数之差。直接代入得到 \(M(x)(-\bar x_W/p+i/(p^2 W y))=x/p+iy\)，故其作用只给共同的 \(W\) 和同一归一化。第二导子确为 \(p^2 W=p\kappa C\)，第二对偶相位 \(e_p(\pm w_1 h m'\overline{b_2 v W})\)，\(w_1\) 为一个同所有 v,h 共用的固定单位；原原始两符号各自变换，没有交换异号 Kuz 系数的归一。新 β 长
\[
 T_*=\frac{p\kappa C V^2}{T}\asymp\frac{p}{U}\frac{\kappa X\Omega b_2 V_c}{D_0}.
\]
归一化 \(m'\asymp M=\beta_0 T_*\) dyad 的前因子为
\(\ll_* \sqrt{T/T_*}\,\beta_0^{-\theta}\)。理由：β 在真实 Bessel Mellin 线 \(\Re w=\theta+\epsilon\)，Gamma 商是 \(O_*(V^{2\Re w-1})\)；原 \(T/\sqrt{p\kappa C}\) 乘此和 \((M T/(p\kappa C))^{-\Re w}\) 得所示前因子。高 V 且 \(|\Im w|\ll V\) 用 Stirling，\(|\Im w|\) 与 V 可比或更大用共同 smooth Mellin 帽任意次衰减；若 V 小至任意小幂，损失吸收在 \(*\)。例外 \(|\Im t_\pi|\le\theta\) 在所选线左。真实大端 \(M>T_* A^\epsilon\) 任意次右移付款；非空小频块 \(\beta_0 T_*\gtrsim1\)。连续本原源 \(C=d_\xi^2\) 在好 l 必与 p 互素，故第二加性 twist 不存在非平凡来源的极点（可由 Dirichlet 系数、固定单位模 p 分离判断，见 [#285 §5](../codex/285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)）；双平凡低来源已按两原换层同时扣除，高来源极点在实际 smooth Mellin 帽远尾。原第一列的真正极点在 (2) 用正平方分开，**仍按旧极点预算估计**，不在本节双变的规则项中删去。

第一列取真实本原 \(\chi\) 乘法函数方程的规则项，和原 [真 primitive-AP §2](2026-12-16-478-live-h5-retained-r-maass-joint-alpha-primitive-mid-m.md) 同一局部 \(e' C'\mid C d^2\)；即便 d 与 C 不互素也不把扭转假作未分歧。再去 \(b'\mid d^\infty\) 的旧单位闭补得到共同核 \(\bar\chi(j')\lambda_\pi(j')\)，长度至多 \(I_*=C d^2 V^2/I\)。归一第一原列 \(I^{-1/2}\sum_j\) 在 Mellin \(\Re w=1/2\) 的共用系数为 \(j'^{-1/2+i\xi}\) 帽，已知局部权 \((e'b')^{\theta-1/2}\le1\)，所以二范数 \(\ll_*1\)。\(C',e',b'\) 先按实际有限层标签分；基谱依赖留在有界 gamma/AL 标量。非空短 \(j'\) 块不需要任意小的 \(j'/I_*\) 增益。用原归一 v、m′、j′ 的 smooth Fourier 分离（或原 Mellin 帽直接分开 \(I,T\) 中的 v 幂），第一列的 \(\chi(b_1v)\) 仍只作固定 v 标量，未使第一共用序列依赖 v。第二对偶对全部真实 \((v,h)\) 用 (4)，不是分开 v 后的三角。Γ 比的分离在形状紧区间 \((v/V_c,m'/M)\) 保留 \(V,\beta_0\) 的提取因子；以 Mellin 垂直变量控制所用有限阶归一导数。

由 #285 (5)、旧前因子 \(Z_0B/(XYR)\) 与 \(B V_c^2 I T=XY\)，得到
\[
 E\ll_* \frac{Z_0}{V_c}
 \left(1+\frac{\Omega d^2 p\,\kappa B V_c^2}{U D_0}\beta_0\right)
 \beta_0^{-2\theta}(\beta_0+p/T_*)
 \left(1+V_cR/p\right).
\tag{7}
\]
确切第一二范数乘原未归一第一列的因子平方为 \(O_*(I)\)；第二二范数平方至多
\((T/T_*)(M+p)V_cR(1+V_cR/p)\beta_0^{-2\theta}\)。这是 (7) 中 \(V_c^{-1}\) 的来源。\(k\mid b_2\) 且与 p 互素，故 \(k\mid D_0/\kappa\)。含长度项由 \(\Omega d^2 V_c+d^2p/X\) 控（分别用 \(D_o k^{2\theta}\kappa/D_0^2\le1\) 与 \(Z_0b_1\le1\)）。无长度项中真短别名用 \(\beta_0\gtrsim 1/T_*\)，上界
\(\ll_*1+p^{2\theta}(p/X)^{1-2\theta}\Omega^{2\theta-1}\)，没有假设所有短块都长过 p。因 \(2\theta<1/4\)，合 §§3–4，对好层规则项
\[
    E\ll_* d^2 p^{1/4}(1+p/X)(1+\Omega+\Omega^{-1}).
\tag{8}
\]

## 5. 合计坏层、真极点和本框的完整 m

好层用 #286 (3) 的实际交换 Bessel：\(Z\ge1\) 耗 \(Z^{-1}(1+V^2/Z)^{-D}\)，\(Z\le1\) 可取 \(Z^{10}(1+V)^{-D}\)。乘 \(V^2(1+\Omega+\Omega^{-1})\) 后谱段只对数损失；小 Z 另有正幂，按 \(O(L_0/Z)\) 层计数得到 (8) 的 \(L_0\) 倍。如果 \(p\) 的任一素数整除 l，**不用**新 β 双变，也不用普通 H 再猜密度足够；用原 [primitive-AP §2](2026-12-16-478-live-h5-retained-r-maass-joint-alpha-primitive-mid-m.md) 的逐层规则 \(V^2(1+d^2Y/X)\)（真正单个乘法 χ，没有 \((d,l)\) 加性分母税）。坏 l 层数 \(O_*(L_0/(SZ))\)。故归一到原 \(U\) 后，坏层额外只在 \(d^2Y^2/S^7\) 和 \(L_0/(S U)\)，表内严格小，见 checker。真通用第一极点和两次低平凡连续扣项用原文，没有要求 \((l,p)=1\) 方可付款。综上第二范数的**规则平方**相对代价
\[
  1+O_*\left[\frac{L_0}{U}
     +\frac{d^2p^{1/4}(X+p)Y}{S^6}+\frac{d^2Y^2}{S^7}\right].
\tag{9}
\]
当某原共同除数 \(j_0\) 使实际 \(Y/j_0\) 降到 \(S^3/d\) 下，回原规则估（用真实压缩 β 的二范数，而不声称短于 p 的窗口已有完整周期）。共同合计按 \(\sum_{j_0} j_0^{-1/2}\|\beta_{j_0\bullet}\|_2\ll_*\|\beta\|_2\)：对 \(j_0^{-1/2}\) 作 Cauchy，每个真 m 被数至多除数次。其余 (9) 税对 X,Y 单调，故可恢复未压缩上端，不附加共同除数成本。

记 \(g_*=\log_A G,\gamma=\log_A d,\zeta=-\log_A z,\ r_0=2\sigma-h\)。由 [短列稀疏真谱](2026-12-17-478-retained-r-maass-full-m-sparse-fixed-a.md) 的同一 \(E_0=h+2\sigma-\nu-g_*/2+\theta(f-g_*)+3\gamma/2-(1/2-\theta)\zeta\)，坏层 \(d^2Y^2/S^7\) 在以下表格都 ≤1；新规则指数为
\[
 E_{\rm reg}=E_0+\max(0,\gamma+(g_*+\sigma/2-h+\zeta)/2).
\]
真实极点 \(E_{\rm pole}=E_0+\zeta/2\)，真移动标记 \(E_{\rm unit}=E_0-\sigma/2+\max(0,(g_*+r_0-\sigma+\zeta)/2)\) 全沿旧归一。每行 \(g_*\ge 10^{-6}g_{\min},\ \gamma\le 10^{-6}\gamma_{\max},\ \zeta\le10^{-6}\zeta_{\max}\)，其余端点为 \(g_*\le f,\gamma,\zeta\ge0\)。最后三列为 \(128\cdot 10^6\max E\)。

| \(g_{\min}\) | \(\gamma_{\max}\) | \(\zeta_{\max}\) | reg | pole | unit |
|---:|---:|---:|---:|---:|---:|
|26000|3700|20000|−548222|−268222|−8084130|
|26000|3000|40000|−682622|−122622|−7938530|
|26000|2500|50000|−778622|−78622|−7894530|
|28000|1500|70000|−1126622|−146622|−7834530|
|28000|2500|55000|−934622|−164622|−7852530|
|18000|1550|20000|−337022|−57022|−8384930|
|20000|2100|25000|−387422|−37422|−8237330|
|27000|2000|60000|−952622|−112622|−7864530|

在相同真 \(G\ge A^{.026},d\le A^{.0037}\) 下，完整 m 的原差值条件可从 \(z\gtrsim A^{-.001}\) 改为 \(z\gtrsim A^{-.020}\)；另一真实行可到 \(z\gtrsim A^{-.070}\)。本稿估的是该同一正比较下的原完整 Maaß 谱分量，并不单独假定双首项真有号抵消，也不把未列的较高 AP 导子或 a>1 当完成。

[Exact powers, composite collision, projected residues and old-factor checks](check_478_retained_r_maass_regular_double_dual.py).
