# 31.16 真四异的原频差窗、四素 Poisson 输出与第一盒绝对法障碍
上游仍固定为 [#588](https://github.com/qqq617/goldbach-minor-arcs-2bd/tree/5cde371d12f8a39f4681a1241292b40035bdb077)。本方[22:34 核对稿](2026-12-17-3116-circular-top-and-signed-feedback.md)载此前各自的真实母比较及已付款。

- **二素。** 整圈近差从中心化提升到原谱：有限 \(m\) 差远时，每个真实模数只选一个圆周中心，宽 \(A^{.296}\) 的原有号区间已付（安全余量 .0014）。在同一个原 Gaussian 比较先独立付掉整个 \(h=0\)，剩余真实非零 \(h\) 的 \(r\) 本地 CRT 差窗宽 \(A^{.202}\) 已付（.0015），可同时保原整圈远差和指定实差条件。不能把含额外窗的任意原 \(h=0\) 都按同一符号处理。另在合法中心化远差比较内，实际仿射整圈窗（可取反对角）可到 \(A^{.303}\)，靠先合 \(h\) 的相消；真实 Mellin 高峰 \(|G_c|\ge A^{.175}\) 也有节省。低峰的双本原 Jacobi 矩仍开。
- **三素。** 原短移动素数比较合法组合成四个真外素的整 \(\ell\)-Poisson，保真实 \(g\) 帽和旧谱门。输出 \(n=0\) 以及整个非本原并集 \((n,J)>1\) 已付（.0060）；实际本原输出中，任意一个长度至 \(A^{.3710}\) 的固定整数段另付（幅度 .0012），可位于真正顶部。完整本原输出中，也可在任一移动素数的固定生成元下保留一段连续非主特征标，宽 \(A^{.1500}\)（.0010）；可依真实外素标签选段，不可依内变量或逐频挑选。两移动素数角色各自远时，在真实归一角色差上也能付一个宽 \(A^{.1580}/B\) 的圆周带（.0010），兼容一个旧 \(n\) 段或其补。不能遍历平移窗口或特征标段来覆盖一般输出。
- **第一盒。** 在明列的非退化原帽下，典型大差真四异核心逐项取绝对后超过目标预算至少 \(A^{.53}\)。这是对一种估计策略的严格障碍，不是有号原式的反例。保号的三坐标表示方差给了新的充分目标，其中四个整数 \(W\) 相同且至多一侧换右积的非自配族已付其所需的预算；另有一处实在尖峰说明未经分割的 \(W\) 方差目标不能成立；该尖峰在原有号和中可直接付掉。剩余有号主项尚未证。

各结果保留各自真实母比较、权与书面输入；冻结引理未证，也不声称整体 Lean 形式化。

## 二素：在真实原谱中补回整圈窗

### 原整圈频差：双层除数平均确切补回两个单均值，保旧有限远部

沿 fourcenter，\(\omega=\kappa\bar q\bmod c,\ c=ur\asymp C=NS\)，两真外素互异且 \((c,A)=1\)。原四内素均异用四份独立辅助颜色有限平均，真 \(\gamma,\gamma'\) 各保两钟、平滑顶帽。\(K_b(\omega)=S(-b,A\omega;c)\)，原 Gaussian \(w_b\) 的核 \(K_c(h)\) 同 fourshift (2)；\(B=C/P,\ \Sigma=S^2H^2,\ \mathscr D=N^3S^6\)。给每一个实际 \(c\) 可选任意固定整圈中心 \(d_c^*\)（可取零或指向远处，不依各内标签或 b）。本页证明原标签的真正交
\[
 D_c=\{d\bmod c:\ |d-d_c^*|_c\le Z=A^{.296},\
                         |d\bmod u|_u>U=A^{.219}\},\qquad
          \omega_c(\alpha)-\omega_c(\beta)\in D_c .                  \tag{1}
\]
实差任意，亦可保原既定实差远/近门：先作已审的共同实 Fourier，给两真谱表同一实扭，以下取固定实模式、界全一致。本稿**不是**不加 u 远门的原对角结论；u 远确保 \(d\ne0,\ u\nmid d\)。\(Z/u\ge A^{.020702+o(1)}\)。不同中心不能作有节省的无代价遍历。

### 1. 已有中心化边的可平移版本

在 (1) 的原有号和，定每份 \(d_c(\omega)\) 为真实谱合并系数（下文整数差 d 用同字母但非此系数）。令 \(d_c^\circ=d_c-T(c,0)/c\)，\(T(c,x)=\sum d_c(\omega)e_c(\omega x)\)。fourcenter (4) 对两份各有 \(\sum_{c,\omega}|d_c^\circ(\omega)|^2\lesssim C\Sigma\)。对 \(r\nmid d\) 的边直接应用该篇 (5)，逐 c 最大行列度 \(O(1+Z)\)。在可平移 (1) 内若 \(r\mid d\)，每行最多 \(O(1)\) 条这样的边，因为 \(Z\ll r\)，跨最小代表切口也只两段；\(u\nmid d\) 仍保。h=0 两真 Ramanujan 此时只付 \(O(Br)\)，非零 h 时允许 r 坐标两端皆零，给 \(O(C^{3/2}\sqrt r)\) 而不是普通 \(C^{3/2}\)。所以新的中心化交至多
\[
 \frac{C\Sigma}{\mathscr D}\{(1+Z)(B+C^{3/2})+BS+C^{3/2}\sqrt S\}
                      \lesssim A^{-.0014}.                           \tag{2}
\]
\(\sqrt S\ll Z,\ BS\ll Z C^{3/2}\)。这里只是中间量；现准确补回 (1) 真原系数，不能将 (2) 看作未中心化的有号单调。

### 2. 有号 Fourier 展开、单零空间点的真实数论样本

分别作两个实际有限窗的 Fourier，整圈区间给指数 \(k_0\)（取整数最小代表 \(|k_0|\lesssim C\)），u 远窗给 \(\ell\)（\(|\ell|\lesssim N\)）；两端共模
\[
             k=k_0+r\ell,\qquad
 {\bf1}_{D_c}(d)=\sum_{k_0(c),\,\ell(u)}
            a_{c,k_0}\,b_{u,\ell}\ e_c(kd).                          \tag{3}
\]
归一系数的共同非负包络可取（区间调和公式）
\[
 |a_{c,k_0}|\lesssim a_{k_0}=\min(Z/C,(1+|k_0|)^{-1})\
       {\bf1}_{|k_0|\lesssim C},\quad
 |b_{u,\ell}|\lesssim b_\ell=
       \big({\bf1}_{\ell=0}+\min(U/N,(1+|\ell|)^{-1})\big)
       {\bf1}_{|\ell|\lesssim N}.
\]
\(\sum a,\sum b\lesssim\log A,\ \sum a^2\lesssim Z/C\)；所有依赖 c 的区间中心只影响模一。代表如有二义择一。先在原两表与中心化两表的**差**中使用 (3)；在每个模式及 \(t,t+h\bmod c\) 皆单位时，差额正是
\[
 T(c,A/t+k)\overline {T'(c,A/(t+h)+k)}
  \ {\bf1}_{A/t+k=0(c)\ {\rm 或}\ A/(t+h)+k=0(c)} .
\]
先合 b 后带同一非负 \(K_c(h)\)。这是同一原投影的精确补偿，不将 \(T(c,0)\) 谬当零。\(|h|\lesssim PA^\varepsilon\) 以外的多项式总表用高斯任意阶去掉；在窗内 \(K_c(h)\lesssim BA^{O(\varepsilon)}\)，非零整数 h 在两处皆单位。

当 \(h\ne0\) 只有一端可零，零在第一端迫 k 单位、\(t=-A/k\bmod c\)。第二端输入
\[
            y=\frac{h k^2}{h k-A}\bmod c                             \tag{4}
\]
是单位，分母须为单位。另一方向以 \(-h\) 及交换两表完全相同。用 \(|T(c,0)|\lesssim\Sigma\)，故第一端单零的真实绝对总费用最多 \(\lesssim\Sigma\sum_{c,y(c)^*} n_c(y)|T'(c,y)|\)，其中
\[
 n_c(y)=B A^{O(\varepsilon)}
     \sum_{\substack{k_0,\ell,\,0<|h|\lesssim PA^\varepsilon\\
          k=k_0+r\ell,\ (k(hk-A),c)=1\\ y(hk-A)\equiv hk^2(c)}}
                       a_{k_0}b_\ell .
\]
原 c 的共素和模窗条件保至此步，过估计均在这个非负采样质量中。注意 \(k_0\ne0,\ hk_0-A\ne0\) 也是必要条件，否则相应 k 或分母在 r 已非单位。

### 3. 两层非零整数除数、两种准确有理等号

断言
\[
                  \sum_{u,r}\sum_{y(c)^*}n_c(y)^2
                        \lesssim C^2(1+Z/P).                          \tag{5}
\]
证明：记
\[
 R(k,h;k',h')=hh'kk'(k-k')-A(hk^2-h'k'^2).
\]
这是 (4) 两份的整分子行列式。给所有整数下标取上列公共包络后的二矩，满足 \(r\mid R(k_0,h;k_0',h')\)，再定 r 后 \(u\mid R(k_0+r\ell,h;k_0'+r\ell',h')\)。先若两**整数**都非零，按此顺序只能各取除数多种实际素 r,u；y 由第一份合法数据唯一。整数及非零除数都在多项式范围（不必估素数密度）。所有下标的共同 \(\ell^1\) 及 h、h′ 的真实牌数给 \(B^2 P^2\lesssim C^2\)。

有理等值的统一计数如下。在非零整数 \(v,h\) 且 \(hv-A\ne0\) 上，给定**实有理数** \(z=hv^2/(hv-A)=a/b\) 写成最简非零分数。若另一组同值，则
\[
                  h'v'(b v'-a)=-Aa .
\]
\(-Aa\ne0\)；\(v'\) 是它的有符号整数除子，且每个 \(v'\) 唯定 \(h'\)。有理值的分子 \(a\) 多项式大，故按有向整数对 \((v,h)\) 的等值图正反度均除数级。

若第一整数 \(R(k_0,h;k_0',h')=0\)，对 \(v=k_0\) 直接用此图（上述 r 门已排 \(k_0(hk_0-A)=0\)）。忽略所有 \(\ell,\ell'\) 的关联花两份 \(\sum b\)，c 最多 \(O(C)\) 个。图上以两端平方均值或 Schur 控制 \(\sum a_{k_0}a_{k'_0}\)，给 \(O(P\sum a^2)\) 至软损，故此类至多 \(C B^2 P(Z/C)\)。

若第二整数 \(R(k_0+r\ell,h;k_0'+r\ell',h')=0\)，先定真 r，把实际 k **作为整数**合回
\[
 \widetilde a_{r,k}=\sum_\ell b_\ell a_{k-r\ell},\qquad
 \|\widetilde a_{r,\cdot}\|_{\ell^2(\mathbb Z)}
                  \le \|b\|_1\|a\|_2 .
\]
k 可以超出最小代表范围但仍多项式大；单位门排 \(k(hk-A)=0\)。对 \(v=k\) 用同一实有理等值图，定 r 后 u 放宽至 \(O(N)\)，合 r 至多 \(O(S)\)，仍花 \(C B^2P(Z/C)\)。两等值情况在非负二矩可分别上估而允许交叠。两款合计为 \(C^2(1+Z/P)\) 附软损，证得 (5)。若先把 \(r\ell\) 当常数再对 c 作单层除数，在此并不合法。

由 (5)、two-prime physical_ksieve (4) 对**单位 y**的真实 \(\sum_{c,y}|T'(c,y)|^2\lesssim(C^2+S^3H)\Sigma\lesssim C^2\Sigma\)，两种单零合计相对至多
\[
         {H^3\over N S}\sqrt{1+Z/P}\lesssim A^{-.064303+o(1)}.      \tag{6}
\]
这不要求对任意依 c 的新谱权使用大筛：全部 c 依赖已在 \(n_c\) 的二矩中，另一侧 \(T'\) 仍是本身真帽及实扭的固定表。

### 4. 不用绝对频谱来补 h=0 的双零

\(h=0\) 时两点同时零，二表差中只计一次，且每个单位 \(k\bmod c\) 正好一个 \(t(c)^*\)，非单位 k 无项。此时必须先在**有号** (3) 合共同频，再付 \(|T(c,0)T'(c,0)|\)；所有依 c 的真实窗权本来就在该和。由有限正交
\[
 \sum_{\substack{k_0(c),\,\ell(u)\\(k_0+r\ell,c)=1}}
     a_{c,k_0}b_{u,\ell}
  =\frac1c\sum_{d\in D_c}c_c(d),\qquad
 \left|\frac1c\sum_{d\in D_c}c_c(d)\right|
                         \lesssim (Z+r)/c .                           \tag{7}
\]
因 u 远无 \(u\mid d\) 或 \(d=0\)，\(r\nmid d\) 的每项为 1；可能 \(r\mid d\) 的仅 \(O(1)\) 个，每项 \(-(r-1)\)。中心零时甚至没有后一类。\(K_c(0)\lesssim B\)，故双零相对只花
\[
             \frac{B(Z+S)H^4}{N^3 S^2}
                       \lesssim A^{-.097799+o(1)} .                  \tag{8}
\]
不得以 \(\sum|\widehat{\bf1}_{D_c}|\) 在此代掉 (7)。若不加 u 远且含 d=0，该真频的 Ramanujan 值为 \(\varphi(c)\)，并无相同结论；虽然原 \(d_c(0)=0\) 由 \(0<|\kappa|<c\)，中心化 \(d_c^\circ(0)=-T(c,0)/c\) 一般非零，且标签 \(\omega=0\) 与整圈差 \(d=0\) 是两件事。

(2),(6),(8) 合在同一套真实 (1) 把其原有号贡献付到 \(A^{-.0014}\)；PQ 十六角参数详 fourcenter (6)，三项软损前最坏分别 \(-.001686,-.064304,-.097800\)。因此可在原四内素全异、原 u 远及任意旧共同实差条件下，排除指定这个**原谱标签**的整圈带（包括可选远处中心）。未证为 u 差远、在所选整圈带之外的四异高高一般有号相关；没有相减不同正比较，也未得整体 31.16。

---

## 二素：同一母比较的 r 局部频差

### 大整圈差的真 r 局部轴：两层除数加两域二次方程

沿 fourcenter/fourraw 记号。仍是原四内素全异的两张有号顶表，\(c=ur,\ u\asymp N,\ r\asymp S,\ (c,A)=1,\ m=\omega\bmod u,\ \omega=\kappa/q\bmod c\)，同一高斯的 \(K_c(h)\) 合全部 b，\(\mathscr D=N^3S^6,\ \Sigma=S^2H^2,\ C=NS,\ B=C/P,\ U=A^{.219}\)。对原标签，另设
\[
 n=n_c(\alpha)=\omega_c(\alpha)\bar u\bmod r,\qquad
 |m-m'|_u>U,\qquad |n-n'-n_c^*|_r\le W=A^{.202}.                  \tag{1}
\]
\(n_c^*\) 每 c 可任意固定且不依内标签、b；这是 CRT 的真实局部频率（没有说未缩放的 \(\omega\bmod r\) 也有相同短代表）。(1) 每行在整圈约 \(NW\) 个邻居，可以包括实际整圈远、u 差远及实差远。先在同一个完整 m 远和中将整个物理 \(h=0\) 项独立付掉，再证明 (1) 的 \(h\ne0\) 部分相对 \(\mathscr D\) **绝对** \(\lesssim A^{-.0015}\)，它也可与既定的一条原整圈远带相交。对未去 h=0 的子项有明确的相干补偿，一般不能声称其绝对值同阶。

### 1. 先从整个 m 远母和取走真正 h=0

记 \(T(c,x)=\sum_\alpha\gamma_\alpha e_c(\omega_\alpha x)\)，此表可含任一旧共同实差窗/补部的实 Fourier 扭。fourcenter (4) 已证
\[
                 \sum_{u,r,x(c)\ne0}|T(c,x)|^2\lesssim C^2\Sigma.   \tag{2}
\]
先在只有 m 远门的**完整原** \(h=0\) 和对 \({\bf1}_{|m-m'|_u>U}\) 作真实有限 Fourier，模式 \(\ell(u)\) 只将物理输入移至 \(A/t+r\ell(c)\)。\(t(c)\) 单位，它在 r 处仍非零，且逆 t 的遍历单射。因此两端 Cauchy、\(K_c(0)\lesssim B\) 与 (2) 给原 h=0 相对 \(\lesssim B C^2\Sigma/\mathscr D\lesssim A^{-.221022+o(1)}\)。依 c 的系数用共同 \(\ell^1\) 调和包络或逐 c 先用遍历全非零点的界。四独立位置颜色如前，另一端不要求相同；旧尖锐实差/补部用固定模式后仍是 (2) 的原实移。

以下故可精确在余下的**同一高斯非零 h 核**按 (1) 与补部分开。并非 \(K(h){\bf1}_{h\ne0}\) 仍有正的 b-Fourier 系数；用正性时先回到全高斯，再单列 h=0。

### 2. r 非零整组及 r 零组的两种真实能量

取 (1) 的 m 远门一个固定 \(\ell(u)\)，整圈谱先中心化 \(d_c^\circ(\omega)=d_c(\omega)-T(c,0)/c\)。记
\[
 F_n^\ell(c,b)=\sum_{\omega:\ \omega\bar u=n(r)}
          d_c^\circ(\omega)e_u(\ell\omega)\,S(-b,A\omega;ur).
\]
这是中间中心化表，尚非原标签窗；§3 补回。同一固定 \(\ell\)（甚至每 c 固定）有
\[
 \begin{split}
 E_1&=\sum_{u,r,b}w_b\sum_{n\ne0}|F_n^\ell(c,b)|^2
                       \lesssim B C^2\Sigma,\\
 E_0&=\sum_{u,r,b}w_b |F_0^\ell(c,b)|^2
     \lesssim S^2 N\{(N^2+S^2H)\Sigma+N S V\Sigma\}.               \tag{3}
 \end{split}
\]
令 \(b=b_0+u j,\ b_0\bmod u\) 选一套代表，j 有效长 \(\lesssim B/N\ll r\)。当 \(n\ne0\) 时真 r 局部因子 \(S(-b\bar u,A n;r)\) 平方合 j 至多 \(O(S B/N)\)（软损含高斯尾）；u 因子只依 \(b_0\)。对 \(b_0\) 完整 Parseval 给 u 与 \(z(u)^*\)，外 r 已撤去后的正平方才将 n 补全；再在 n 正交给 \(1/r\) 与 \(v(r)\)。整套物理点为 \(X=r\ell+A z\bmod u,\ X=v\bmod r\)，相位就是 \(e_c(\omega X)\)。中心化使 \(T^\circ(c,0)=0\)，余点按 (2)，因此前系数 \(O((SB/N)u/r)=O(B)\)。

对 \(n=0\)，r 因子是 Ramanujan，固定 \(b_0\) 后平方合 j 至多 \(O(S^2)\)（至多一次尖峰，或按高斯伸缩分段）。u Parseval 给 u 个因子及真实 \(j'=\ell+A\bar r z\bmod u,\ z(u)^*\)。原 \(r\mid\kappa\) 表在 \(j'\ne0\) 保留；所减常数对 m 的整和为零。写本原 \(k_\alpha=\kappa/r,\ |k_\alpha|\lesssim S H/r\lesssim H\)，且 \(\sum_{r}\Sigma_r\lesssim\Sigma\) 因每个真非零 \(\kappa\) 仅除数多种 r。对每个 r、非零 \(rj'(u)\)，physical_ksieve (4) 的稀表给 \((N^2+S^2H)\Sigma_r\)，合 r 即 (3) 首项。

若 \(j'=0\)，实际所见的是**局部偏差**
\[
 R_r=\sum_{r\mid\kappa}\gamma_\alpha-T(c,0)/r
       =r^{-1}\sum_{x(r)^*}T(r,x),\qquad
                 \sum_r |R_r|^2\lesssim S V\Sigma .                 \tag{4}
\]
真 q 与 u 自动互素；与 r 的原门及颜色保留，故不随 u 新造筛。后一式用 Cauchy 和 fouraxis (3) 的真一钟小导子 \(\sum_{r,x^*}|T|^2\lesssim (S^2+SH)V\Sigma\)，不是假设每 r 的真实 \(\kappa\) 均匀。每 u 的 \(j'=0\) 至多一次，N 个 u，得 (3) 后项。因此 \(E_1/\mathscr D\lesssim A^{-.221022+o(1)}\)；\(E_0/\mathscr D\lesssim H^2/S^2+H^3/N^2+H/N\lesssim A^{-.040182+o(1)}\)。

对 (1) 的 r 图，定 c 每行列至多 \(2W+1\)。在完整**正** b 权上两端皆非零的有号量先 Schur 付 \((1+W)E_1\)，均零只 \(E_0\)，一端零按 r 的这一行或列付 \(\sqrt{(1+W)E_1E_0}\)。独立四种辅助颜色与两端原实帽均保。m 模态按 \(\ell^1\) 合回；这一全 h 的中心化量相对至多 \(A^{-.0190+o(1)}\)。再从它确切减去其中心化 h=0：在 m 和 n 的两个真有限 Fourier 后，同一 \(x=A/t+k\) 在 t 上是无重复的整圈样本，\(T^\circ(c,0)=0\) 恒成立，即使 k 单位亦无碍。用 (2) 如 §1 得其绝对款 \(B C^2\Sigma\)。故**中心化非零 h** 亦已付；未声称高通是正平方。

### 3. 补原非零 h：局部频率各自真实，任何一处整数等号时另一处二次图稀

用 (1) 真实双 Fourier。第一（m 远）的频为 \(\ell(u)\)，并取第二（r 窗）的 \(v(r)\)。其整圈共同模式 k 的两真余数为
\[
               k=r\ell\bmod u,\qquad k=v\bmod r,
\]
因 \(e_u(\ell d)e_r(v\bar u d)\) 正给该 CRT 变换。\(d_c^\circ\) 到原 \(d_c\) 的非零 h 补偿沿 fourraw (3),(4)：单端零时 k 及 \(hk-A\) 单位，另一端为 \(y=hk^2/(hk-A)(c)\)，亦单位；另一种单零以 \(-h\) 互换。于是 \(v=0(r)\) 或 \(\ell=0(u)\) **各自都被 k 单位门排掉**。取整数最小代表，两个非零频的共同正 Fourier 包络分别记 \(\beta_\ell,\alpha_v\)，其 \(\ell^1\) 各软，且
\[
             \sum_{\ell\ne0}\beta_\ell^2\lesssim U/N,\qquad
             \sum_{v\ne0}\alpha_v^2\lesssim W/S .                    \tag{5}
\]
即 \(\min(U/N,(1+|\ell|)^{-1})\)、\(\min(W/S,(1+|v|)^{-1})\) 在固定 O(N)、O(S) 窗；大 m 补部的单位原子恰为已排的 \(\ell=0\)。任一 c、r 窗中心只改模一。仍以 \(B\) 乘共同窗 \(0<|h|\lesssim P\) 支配 \(K_c(h)\)，各处软伸缩/任意阶尾同 fourraw。

以 \(n_c(y)\) 记上述非负的 \((\ell,v,h)\) 采样质量（权 \(B\beta_\ell\alpha_v\)，保真正单位门）。则
\[
                  \sum_{u,r,y(c)^*} n_c(y)^2
                            \lesssim C^2(1+UW/P).                     \tag{6}
\]
确沿 fourraw，令 \(R(a,h;a',h')=hh'aa'(a-a')-A(ha^2-h'a'^2)\)。两个采样同 y 迫 \(r\mid R(v,h;v',h')\)，定 r 后又迫 \(u\mid R(r\ell,h;r\ell',h')\)。两整数皆非零时，依序除数读回 r、u；各 \(v,\ell\) 的 \(\ell^1\) 与 h、h′ 个数给 \(B^2P^2\)。

若第一整数真零，对 \((v,h)\mapsto hv^2/(hv-A)\) 的实有理等值图如 fourraw §3 正反皆仅除数重（\(v(hv-A)\ne0\) 由 r 门）。固定 c 及每对该图的 \(v,h;v',h'\)，另在模 u 仍须满足 \(R(r\ell,h;r\ell',h')=0\bmod u\)。给 \(\ell\) 的相同 y_u 是单位，另一输入 \(x=r\ell'\) 须解
\(h'x^2-y_u h'x+A y_u=0\bmod u\)，真素 u 且 \(h'\) 单位，最多两根；反向同理。各真实整数最小代表至多一，权 Cauchy/Schur 给 \(O(\sum_{\ell\ne0}\beta_\ell^2)\)，不论 h、h′ 是否相同。再以实等值图度数给 \(O(P\sum_v\alpha_v^2)\)。若第二整数真零，先定 r，对 \((r\ell,h)\) 作同一实等值图（u 门排去真实零分母），模 r 则固定 v、v′ 同样解次数二的非恒零方程，给 \(O(\sum_v\alpha_v^2)\)。两类皆可将 u,r 放宽至 \(O(C)\) 个；其相对 (5) 的总款是 \(C B^2P(U/N)(W/S)=C^2 U W/P\)。这证明 (6)，没有将依 r 的频率 \(r\ell\) 在 r 未知时当固定整数。

以 \(\sup_c|T(c,0)|\lesssim\Sigma\)，余端单位 y 的真表二能量 \((C^2+S^3H)\Sigma\lesssim C^2\Sigma\)。故两类原单零的相对款为
\[
               \frac{H^3}{NS}\sqrt{1+U W/P}
                          \lesssim A^{-.001803+o(1)}.                 \tag{7}
\]
沿 PQ 完整十六角，最大为 \(-.001804\)。综上 (1) 的原非零 h 块有安全 \(-.0015\)，无须任何同相假设；是在 §1 先剥整个 h=0 后可继续的同一剩余比较。

### 4. 真整圈近交的重付与未剥 h=0 的相干项

若要同时保留 fourraw (1) 的原整圈远部，不从有号子集直接减。先给交集加整圈真 Fourier \(k_0(c)\)：同一 k 的两坐标改为 \(k_0+v(r),\ k_0+r\ell(u)\)。中心化整个近交在原完整高斯按 fourraw (2) 逐边 Schur（多加一项 r 掩膜只减非负绝对界），其 h=0 仍可如 §2 末以 (2) 付。对于单零，两整非零的 R 用刚才相同次序读 r,u。当 r 上的整数等号出现，以 \(w=k_0+v\) 合其整数权，由 Young \(\|a_{\rm circle}*\alpha\|_2\le\|\alpha\|_1\|a_{\rm circle}\|_2\)，\(\sum a_{\rm circle}^2\lesssim Z/C,\ Z=A^{.296}\)。先放掉 u 同余及 \(\ell\) 关联、使用全部 \(\ell^1\)（这次 \(\ell=0\) 可出现，因为 k 有 \(k_0\)），实等值图给 \(C B^2 P(Z/C)\)。当 u 上整数等号出现，定 r 合 \(w=k_0+r\ell\)，相同离散平移 \(\ell^2\) 界且放掉 v 关联；v=0 同样可在，仍 \(C B^2P(Z/C)\)。相应真实单位门在 r 或 u 分别排 \(w(hw-A)=0\)。故该原非零 h 的近交绝对仍受 fourraw (2),(6) 控制。由精确相减才得 (1) 的非零 h 项**同原整圈远门、任意旧实差门**。此前整圈近项目从母项去除若改用剥 h=0 的表达，其自身原 h=0 已在 fourraw (7),(8) 和 (2) 后的单遍非零点界支付。

为免误报另写未剥 h=0 时的实际情形。中心化 h=0 在任意双 Fourier 后仍 \(\lesssim B C^2\Sigma\)。原 h=0 与中心化之差即双零，其每 c 精确系数为
\[
      K_c(0)c^{-1}
          \left(\sum_{a:\ |a|_u>U}c_u(a)\right)
          \left(\sum_{b:\ |b-n_c^*|_r\le W}c_r(b)\right)
                                      T(c,0)\overline{T'(c,0)}.       \tag{8}
\]
若 \(n_c^*=0\)，第一括号负、第二括号为 \(r-\#I>0\)。仅当原无附加实窗或不同的左右实扭、确是同一母正平方两表时，恢复四色之和后，\(T\overline{T'}\) 的四异总系数等于未加辅助色的 \(|T(c,0)|^2\) 减真实共素部分。绝对谱重标记至多 \(O(S^3H^4)\)（三枚素、四真短频），合所有 c 及 \(K_c(0)\) 相对 \(\lesssim BH^4/(N^2S^2)\le A^{-.156043+o(1)}\)。因而该特例原未剥 h=0 的 (1) 可以用**单侧上界**；不把 (8) 当绝对误差，不用于任意不同左右表或再加一条未知符号实掩膜。一般的合法剩余是 §1–4 中已剥整个 h=0 的普通真四异、m 远、r 的所选窗之外、所选原整圈亦远的有号核。未证其一般补部，未闭全 31.16。

---

## 二素：中心化远差中的真实圆周仿射窗

### 普通大差上保 h 的有号相消：整圈仿射带的双迹及真实 q-van der Corput

用 fourmellin §1 的同一诚实次序：原完整 u 差远先由 fourcenter (2) 精确写成中心化；在该表达式内可保原 r-CRT 差、整圈差及实差的指定远部。先不作乘法 Mellin 变换。本页直接估这个普通中心化核中新的矩阵边
\[
  |\omega'-a_c\omega-b_c|_c\le Z=A^{.303},\qquad (a_c,c)=1 ,        \tag{1}
\]
每实际 \(c=ur\) 选一组 \(a_c,b_c\bmod c\)，独立于单条边、实际短 b 和物理 h。特别 \(a_c=-1\) 是与目前 \(\omega-\omega'\) 远、两个局部差也远完全相容的**反对角**短带。\(a_c=1\) 则比此前 \(A^{.296}\) 更宽。不是任意多实际斜率可免费叠加。结论相对 \(\mathscr D=N^3S^6\) 为 \(\lesssim A^{-.0014}\)，指同一中心化精确分解的一项，**不**冒称原未中心化 \(\omega'+\omega\) 子部。真正改进在于不对每个非零 h 先取绝对；该粗做法在 .303 的最坏指数是 \(+.005314\)。

沿 \(C=NS,\ B=C/P,\Sigma=S^2H^2,\ d_c^\circ,d_c'{}^\circ\) 带真正四内素的固定辅助色与两侧原帽。fourmellin (1) 前后的轴估计可在原三个远窗共同 Fourier 后先支付任一端非单位的交叉；亦可连 (1) 本身先作有限 Fourier，左右各多一个（一般不同的）c 依赖加法扭，轴估计对两侧每 c 的任意扭分别一致，额外系数归一 \(\ell^1\) 仅对数。所以下面两端 \(\omega,\omega'\) 可都取单位。原完整 b 高斯仍在；在对完整有号 h 平方之前不截单个 b 或分系数的符号。

### 1. 每个真非零 h 在两处的相位与截口

定 c 和真单位 \(\omega\)，写 \(\alpha_p=A\,\overline{c/p}\bmod p,\ z_p=\alpha_p\omega\)，均为单位。由 fourshift (2),(3) 得从原完整 b 合过的矩阵
\[
 {\cal C}_c(\omega,x)
 = K_c(0)c_c\bigl(A(\omega-x)\bigr)
       +\sqrt c\sum_{h\ne0} K_c(h)\,g_{u,h}(x)\,g_{r,h}(x),         \tag{2}
\]
其中 h 的多项式小尾可任意阶截于 \(0<|h|\lesssim P A^\varepsilon\)，所以 \(2|h|<u,r\)，
\[
 g_{p,h}(x)=e_p(-(z_p+\alpha_p x)/h)\,
          {\rm Kl}_p(z_p\alpha_p x/h^2)-p^{-1/2},\qquad
 {\rm Kl}_p(t)=p^{-1/2}S(1,t;p).
\]
这是因 \(v=(t+h)/t\) 删除 \(v=1\) 的实际常数 \(-p^{-1/2}\)，不是两张独立的随机 Kl。对所有 \(x\in\mathbb F_p\)，\(|g_{p,h}|\lesssim1\)，因 \(z_p\ne0\)。我们将**整份** \(\sum_h K_c(h)g_{u,h}g_{r,h}\) 放在下面的平方里。

(1) 对固定的输入给 \(x=x_0+d j\bmod c,\ j\in I\)，\(|I|\lesssim Z,\ (d,c)=1\)：原行步长是 1，反向列是 \(a_c^{-1}\)，绝对值的列可由该真 Gaussian 矩阵的 Hermitian 对称交换两端。核可正向取全部 \(j\in I\) 作行列绝对上界，即使原有额外远差门也不影响；在这种上界里额外添的 \(x\) 不必是单位，固定的入口 \(\omega\) 仍是单位。\(h=0\) 的行绝对和 \(\lesssim B(C+Z)\)：对每个 \(e\mid c\)，\(e\mid\omega-x_0-dj\) 在 I 中至多 \(1+O(Z/e)\) 个，Ramanujan 模至多 \((c,\omega-x)\)。未声称手工掩膜的未中心化 h=0 小。

### 2. 两不同 h 的 r 迹乘积不是一双盲取 Weil

令 \(h'\ne\pm h\) 为真有号整数；由 \(2P A^\varepsilon<r\)，
\(\beta_h=z_r\alpha_r/h^2\ne\beta_{h'}\bmod r\)。记
\[
 F_p(j)=g_{p,h}(x_0+d j)\overline{g_{p,h'}(x_0+d j)}.
\]
在 r 本地，以 O(\(r^{-1/2}\)) 一致逐点误差，\(F_r(j)\) 等于两枚实归一 Kl
\({\rm Kl}_r(\beta_h(x_0+d j)){\rm Kl}_r(\beta_{h'}(x_0+d j))\)
乘一枚真正的线性加性相位。对任一整数 \(0<|\ell|\lesssim Z/u\)，\(d\ell u\ne0(r)\)。于是 \(F_r(j+\ell u)\bar F_r(j)\) 的线性相位之积是**常数**；四个 Kl 的真正仿射变换
\[
 \beta_h(x_0+d j),\quad\beta_{h'}(x_0+d j),\quad
 \beta_h(x_0+d j+d\ell u),\quad
 \beta_{h'}(x_0+d j+d\ell u)
\]
在 \({\rm PGL}_2(\mathbb F_r)\) 两两不同：不同 \(\beta\) 给不同斜率，同一 \(\beta\) 的两个截距差非零。故 [Fouvry–Kowalski–Michel, *A study in sums of products*, Corollary 3.3](https://arxiv.org/pdf/1405.2293)（秩 2、四因子）给任一附加线性加性模式的完整 r 和 \(O(\sqrt r)\)。这也适用于零附加频，因为每个真变换均单现。归一 Kl 在 0 的记号如与文献取值不同，只牵涉有限多个输入点，代价 \(O(1)\)；前面的统一 \(O(r^{-1/2})\) 点态误差合整 r 亦仅 \(O(\sqrt r)\)。

对 I 与其平移的交作区间完成，\(|I|\lesssim Z\ll r\)，因此
\[
  \left|\sum_{j\in I\cap(I-\ell u)}
                     F_r(j+\ell u)\bar F_r(j)\right|
                       \lesssim \sqrt r .                            \tag{3}
\]
仅有区间 Fourier 的对数；(3) 不用 u 处也有 Kl 四重独立。相反在 u 处只需 \(F_u(j)\) 为有界的 u 周期函数：在其余类上 Cauchy，再于各余类内开平方，给
\[
 \left|\sum_{j\in I}F_u(j)F_r(j)\right|^2
   \lesssim u\left\{Z+\sum_{0<|\ell|\lesssim Z/u}
        \left|\sum_{j\in I\cap(I-\ell u)}
                      F_r(j+\ell u)\bar F_r(j)\right|\right\}
   \lesssim u Z+Z\sqrt r\lesssim N Z .                              \tag{4}
\]
这里 \(Z\gg u,\ u\gg\sqrt r\)，有固定余量。只在 \(h'\ne\pm h\) 取 (4)；\(h'=h,-h\) 均直接按 \(O(Z)\) 收，正负真实 h 从未被错误合并。

### 3. 真有号 h 平方及原归一

由 \(\sum_{h(c)}K_c(h)\lesssim c,\ \sup_h K_c(h)\lesssim B\)，平方保留真 h 和后对上列区间有
\[
  \sum_{j\in I}\left|\sum_{h\ne0}K_c(h)
                g_{u,h}(x_0+d j) g_{r,h}(x_0+d j)\right|^2
             \lesssim B C Z + C^2(NZ)^{1/2}.                         \tag{5}
\]
前项只来自两种 \(h'=\pm h\)；后项才是不同物理位移的实际相关。依 (2) 和行内 Cauchy，真实完整边核的行或列绝对和不超过
\[
       \lesssim B(C+Z)+ C\sqrt B\, Z+C^{3/2} N^{1/4}Z^{3/4}.
\]
用中心化 Schur 及 \(\sum_{u,r,\omega}|d_c^\circ(\omega)|^2\lesssim C\Sigma\)（另一表同），(1) 的有号款相对最多
\[
 \frac{H^2}{\sqrt N\,S^{3/2}}\bigl(Z/\sqrt P+N^{1/4}Z^{3/4}\bigr)
                 +\frac{BC^2\Sigma}{\mathscr D}
                       \lesssim A^{-.0014}.                           \tag{6}
\]
PQ 十六角上最后一项至多 \(-.221022\)，括号第一项 \(<-.108\)，第二项在 \(Z=A^{.303}\) 的最坏值 \(-.0016115\)。\(a_c,b_c\) 可依 c 而变，对每个 c 只取一个这样仿射窗口。真实 r 迹的可证平均而非逐 h 绝对，才使该 .303 带越过原 .297686 的上限。

余下的单位中心化项可同时保 (1) 的补与此前三条差补。需继续 fourmellin (2)–(6) 时，对 (1) 的补作有限 Fourier，左右只是各自再加不同的加性扭（若频 k，则分别为 \(-a_c k\) 与 \(-k\)，统一共轭约定），其归一系数有共同调和 \(\ell^1\) 包络。各侧 (1) 型完整能量、单零组、乘法 Parseval 和每个比值的六矩均分别一致，Jacobi 符号不改。这样是在**先付仿射近部、再对其补把 Jacobi 全部重推**的同一合法分解，不是从先前按角色切过的有号矩里任意删一批原边。(6) 未控一般大反对角及全本原交叉，未闭全 31.16。

---

## 二素：中心化远差中的乘法高峰

### 同时大差的乘法普通核：两端及比值均本原，Jacobi 相位与真短 h 的第六矩

用 fourcenter (2) 从**完整原 m 远**的四异和起步：每个原 u 局部组在合整 r 时准确可用 \(d_c^\circ\) 替代。这一等式可先用于任一共同实差 Fourier 扭，或不要求实差筛。然后在中心化表达式内，fourrproj §2 在完整 Gaussian 已付任一指定 r-CRT 差窄带（全 h）；fourcenter/fourraw §1 的中心化整圈窄带 Schur 亦许可再加任何依两位置的真实 r 门。因此可顺序去掉两带，剩**同一中心化完整 Gaussian**在 m、r-CRT 和整圈差均远的有号交。这是原 m 远母量的精确充分余项，不是在各个 raw 谱有号子窗上逐边擅自减均值。若另走原非零 h 的 raw 归约，所需单均值、h=0 及整圈近交另见 fourraw、fourrproj；这里不需要混用两种分解。

将三个有限差补部逐一作实有的共同有限 Fourier。一个模式内，两端分别为
\[
 d_{c,k}(\omega)=d_c^\circ(\omega)e_c(k\omega),\qquad
 d'_{c,k}(\omega)=d_c'{}^\circ(\omega)e_c(k\omega).
\]
k 可依真 \(u,r\) 及三个固定外模式；谱表本身先中心化、后调相，不是对任意已调相的 raw 表去其新均值。所有外窗有四篇前稿共同整数 \(\ell^1\) 对数包络，实扭包含在原两真谱 \(\gamma,\gamma'\) 中。因此以下可在固定每组模式内作有符号归约；所有各步误差均对任意每 c 的 k 一致，最后按真实系数合回。记 \(\Sigma=S^2H^2,\ \mathscr D=N^3S^6,\ C=NS,\ B=C/P,\ \widetilde B=B A^{2\tau}\)。保原真 \(A,u,r\) 单位及四异辅助色。

### 1. 两输入或 b 在任一外素非单位的实际贡献

由 fourcenter (4) 和全 b Parseval，任一允许的调相表有
\[
 \sum_{c,\omega}|d_{c,k}(\omega)|^2\lesssim C\Sigma,\qquad
 \sum_{u,r,b} w_b\left|\sum_\omega d_{c,k}(\omega) S(-b,A\omega;c)\right|^2
                   \lesssim C^3\Sigma\le\mathscr D A^{.006734+o(1)}. \tag{1}
\]
第二式中每个 b 类的高斯权和 \(O(1)\)，完成后两次普通有限 Parseval，上界亦适用于任何只在整圈位置删列的中心化表。

对于 \(\omega=0(r)\) 的整块，r 扭恒为 1，另一素的任意真扭只是 fourrproj (3),(4) 中 \(j'=\ell+A\bar r z\) 一次平移。该块的真实短 b 正量相对 \(\lesssim H^2/S^2+H^3/N^2+H/N\le A^{-.040182+o(1)}\)。对 \(\omega=0(u)\) 对称：写 \(b=b_0+rj\)，每个 \(b_0\) 的 u Ramanujan 平方合 j \(\lesssim N^2\)；r Parseval 给 r。非零 r 物理点用 \(u\mid\kappa,\ k_\alpha=\kappa/u,\ (k_\alpha,q)=1,\ \sum_u\Sigma_u\lesssim\Sigma\)，其稀表费 \(N^2 S (S^2+S^3H/N)\Sigma\)。r 点经平移恰为零时，每 u 的真实局部偏差 \(R_u=u^{-1}\sum_{x(u)^*}T(u,x)\)，故 \(\sum_u|R_u|^2\lesssim N V\Sigma\)（真一钟 #573 \(m=1\)，\(SH<N^2\)），补 \(O(N^2 S^2 N V\Sigma)\)。除预算三项分别 \(H^2/(NS), H^3/N^2, H/S\)，同样 \(\le A^{-.040182+o(1)}\)。两轴交 \(\omega=0(c)\) 处原 \(d_c(0)=0\) 因 \(0<|\kappa|\lesssim SH<c\)，而 \(d_c^\circ(0)=-T(c,0)/c\)。其单块全 b 正量 \(\lesssim C\Sigma^2\)，因 \(\sum_bw_b|c_c(b)|^2\lesssim c^2\)，故相对 \(H^4/(N^2 S)\ll1\)。三个近来相减/相加的正平方以二范数三角，交叉再用 (1) Cauchy。于是原模式的完整有号内积可以换为两端 \((\omega,c)=(\omega',c)=1\)，总误差相对 \(\le A^{-.0165+o(1)}\)。未向未中心化的常数质量作这个 \(\ell^2\) 声称。

两角都只留单位后，\(b=rj\) 的 r 局部是恒 \(-1\) 而非 r 尖峰。按同一 u 位置合 r 纤维时 Cauchy 只付 r，再在 j 完整扩 u 模用两次有限 Parseval，算子平方范数至多 \(u^2\)（真 Gaussian 每 j 类的总权有界）。故该 b 子列的单端正量 \(\lesssim N^2 S C\Sigma\)，相对 \(H^2/S^2\)；\(b=uj\) 同理 \(\lesssim S^2 N C\Sigma\)，相对 \(H^2/(NS)\)。\(b=0\) 两处都为 \(-1\)，也可直接以 \(O(C)\sum|d^\circ|^2\) 估；两个子列在非负范数允许重叠上界，有号内积 Cauchy。现在仅在真正 \((b\omega,c)=1\) 处作 Mellin。

### 2. 精确 Gauss 系数，两个本地字符均须非主

对每个 \(c=ur\) 的单位群角色按 Dirichlet 规则在非单位补零，记 \(\tau_c(\chi)=\sum_{x(c)^*}\chi(x)e_c(x)\)。取 \(x=-A b\omega\) 后 \(S(-b,A\omega;c)=S(1,x;c)\)；因
\(\sum_{x(c)^*}\chi(x)S(1,x;c)=\tau_c(\chi)^2\)，反演给每张表
\[
 D_c(\chi)=\sum_{\omega(c)^*}d_{c,k}(\omega)\bar\chi(\omega),\qquad
 a_c(\chi)=\frac{\tau_c(\chi)^2}{\varphi(c)}\bar\chi(-A)D_c(\chi),
 \quad F(c,b)=\sum_{\chi(c)}a_c(\chi)\bar\chi(b).                    \tag{2}
\]
例如 \(D_c\) 展为原 \(\gamma\) 的单位谱和时，还必须带减去的
\((T(c,0)/c)\sum_{\omega(c)^*}e_c(k\omega)\bar\chi(\omega)\)；不能只写 raw 的 \(\chi(\kappa)\) 符号。乘法 Parseval 给 \(\sum_{c,\chi}|D_c(\chi)|^2\lesssim C^2\Sigma\)。在每个真素 p，局部主角色的 Gauss 值（加性频 CRT 单位）是 \(-1\)，非主角色 Gauss 模为 \(\sqrt p\)。所以 \(|\tau_c(\chi)|^2=\mathrm{cond}(\chi)\)（在这两个相异素的平方自由模上），\(\varphi(c)\asymp c\)。若有一当地角色为主，(2) 模前因子 \(\lesssim1/N\)。完整单位 b 的 Parseval 故令所有此类 \(\chi\) 的单端正量 \(\lesssim C^3\Sigma/N^2\)；合与另一完整端的混合仍远低于 \(\mathscr D\)。以下 \(\chi,\chi'\) 均在两地非主。

定 \(\eta=\bar\chi\chi'\)。若 \(\chi=\chi'\)，真实 b 系数只是 \(O(B)\)（软伸缩），该整对角相对 \(\lesssim B C^2\Sigma/\mathscr D=H^2/(PS)\)。若仅 \(\eta_r=1,\ \eta_u\ne1\)，
\[
 \sum_b w_b\eta(b)=\sum_b w_b\eta_u(b)
                      -\eta_u(r)\sum_j w_{rj}\eta_u(j).
\]
第一和对真正非主 \(\eta_u\) 的模 u Poisson：零频恰为 0，\(B/u\gg A^\delta\)，高斯尾任意阶。第二和模至多 \(O(B/S)\)。这一图每 \(\chi\) 只有 \(O(N)\) 个 \(\chi'\)（r 成分固定），列亦然，故 Schur 相对 \(\lesssim (NB/S) C^2\Sigma/\mathscr D\le A^{-.27926+o(1)}\)。恰在 u 为主时相同证明换 u、r，给 \(O(B/N)\) 的真单位修补、\(O(S)\) 邻居，相对 \(\le A^{-.16277+o(1)}\)。两种均没有将 b 补成所有整数后忘记去掉另一素的倍数。至此两端本原且比值也本原；若 \(\eta(-1)=-1\)，原 b 高斯偶，整个共同 b 和**严格为零**。

### 3. 非平凡真正高峰比值也可统一支付

对剩余的本原偶 \(\eta\)，Gaussian 普通 Poisson 为
\[
  \sum_b w_b\eta(b)=\frac{\widetilde B}{c}\tau_c(\eta)G_c(\bar\eta),
  \qquad G_c(\bar\eta)=\sum_{h\ne0}\bar\eta(h)
              \exp(-\pi(\widetilde B h/c)^2).                       \tag{3}
\]
这里 h=0 为零，短 h 仍是两素单位或给角色零值。估计任何本原比值都满足的总尾，而非点态宣称 \(G_c\) 都小。对每个固定 c，先以 Gaussian 截 \(|h|\lesssim P A^\varepsilon\)，再把非负的六矩扩至模 c 所有角色（主角亦可在该非零 h 截断和定义）。三重有号乘积 \(n=h_1h_2h_3\ne0\) 的系数模 \(\lesssim\tau_3(|n|)\) 附符号常数和软损。乘法正交数 \(n=n'(c)\) 且单位，每类至多 \(O(1+P^3/c)\) 个原有号整数。因此
\[
      \sum_{\eta(c)}|G_c(\bar\eta)|^6\lesssim (c+P^3)P^3 .           \tag{4}
\]
额外非本原/主 \(\eta\) 只用于 (4) 的非负上界，非其 b-Gauss 恒等式。对任意一行 \(\chi\)，在 \(|G_c(\bar\eta)|\ge J_*=A^{.175}\) 的本原 \(\eta\) 上，用 (4) 及 (3) 得 b 系数绝对行和 \(\lesssim (B/\sqrt C)(C+P^3)P^3/J_*^5\)，列亦然。以 (2) 两真表在 (1) 的单位能量，整个高峰比值有号子部相对至多
\[
  \frac{C^2\Sigma}{\mathscr D}\frac B{\sqrt C}
                  \frac{(C+P^3)P^3}{J_*^5}
                    \lesssim A^{-.003305+o(1)} .                     \tag{5}
\]
PQ 十六角上 \(3\log_A P>\log_A C\)，
\(\max\{\log_A(C^2\Sigma B P^6/(\sqrt C\mathscr D))/5\}=.1743388\)。
这里是全四异且三个原有限大差（允许真大实差）在这份 Mellin 比值高峰投影内的实质误差界；典型的较小 \(G_c\) 仍需有号计算。

### 4. 不能逐比值绝对的普通 Jacobi 矩

定义 \(J_c(\chi,\bar\chi')=\sum_{x(c)}\chi(x)\bar\chi'(1-x)\)，两者仍非单位补零。两端及比值均本原时，由 Gauss/Jacobi 关系
\[
 \tau_c(\chi)^2\overline{\tau_c(\chi')}^2\tau_c(\bar\chi\chi')
       =c\,\chi(-1)\tau_c(\chi)\overline{\tau_c(\chi')}
                             J_c(\chi,\bar\chi').
\]
例如先用 \(\overline{\tau(\chi')}=\chi'(-1)\tau(\bar\chi')\)，
\(\tau(\chi)\tau(\bar\chi')=J(\chi,\bar\chi')\tau(\chi\bar\chi')\)，再用 \(\tau(\theta)\tau(\bar\theta)=\theta(-1)c\)。各素 CRT 单位不改上述整个 c 的精确恒等式。因此在每次共同加法/实模式和每 c 的还待估项为
\[
 \frac{\widetilde B}{\varphi(c)^2}
 \sum_{\substack{\chi,\chi',\,\eta=\bar\chi\chi'\ {\rm 皆本原}\\
                 \eta(-1)=1,\ |G_c(\bar\eta)|< A^{.175}}}
    \chi(-1)\eta(-A)\,\tau_c(\chi)\overline{\tau_c(\chi')}\,
 J_c(\chi,\bar\chi')\,D_c(\chi)\overline{D'_c(\chi')}\,
                               G_c(\bar\eta).                         \tag{6}
\]
\(D'_c\) 用另一真实颜色及中心化系数。下一步要对它保留两素 Jacobi 符号与 \(h\) 的有号总和，再合所需 u,r/外模式；不声称 (6) 对任意各模筛或每 c 已省，也不以 (3) 或 (5) 取代普通双本原主项。

---

## 三素：从原正比较做整 ℓ Poisson

### 真短 b 移位的整 ℓ 变换：把原两套有号相位合成四真外素的一个 Kloosterman 核

接 tshift_baxis、fullaxis、outerprimitive、realaverage；本次在**完整非负**三素母比较上选可 Poisson 的 ℓ 帽，不是在先前有号的 d 素数子和上丢素权。\(u\sim N,r\sim R,b,b'\sim B\) 均为真实外素且均不除 A，四角色在实际非零移位中互不相同；\(S\asymp RB,\ F=N/P,\ V=S/H,\ C=NS,\ X_1=N^2 S,\ D=A^{.008}\)。两内表仍各用两真半素数 \(s_i=p_iq_i\)、独立原小素系数、有号真短频与原共同顶滤；八内素全异。文末只余**完整的一般四素核**，不是整体 31.16 的证明。

### 1. 真母比较的扩张在 ℓ 变换以前

依 semiclock §1 在原真行付掉两个单中心，外行系数已 Cauchy 提出。只在剩余完整 \(D_pD_q\) 的非负平方，保 u,r,b 的原真颜色与固定倍区间，令 \(g\le F_1\lesssim F,\ \ell\asymp P\) 各取原窗的非负光滑上包络，\(d=u-g\ell\)。**原 d 窗也不直接扔掉**：选非负光滑 \(W_d(d/N)\)，在原 d 窗上至少为 1，支在固定的正倍区间，故仍 \(d\asymp N,\ d>1\)，允许真正整数 d。若原固定端点有多段，只用常数份正比较。可先在这个**尚未开平方**的上界保 \(d\nmid A\)：原两真大素满足，且后面在有号层的补偿另证。实际 \(g,\ell<u,\ g<r,b\)，故 \((g,u)=(g,d)=(\ell,u)=(d,\ell)=1\) 自动，\(d\nmid A\) 保证 \(d\nmid Ag\)，不需要更强的 \((d,A)=1\)。若 \((d,urb)>1\)，整行定义为零；否则 \(X=Ag\bar d(urb)\) 是单位。单个 \(\ell\)/g 正帽可用于原端点的正上包络，b、r 依各自原固定倍格支撑及颜色，所有成对 b 真素条件在 Fejér 内两端零延拓。此扩张无须让真内帽、谱系数依新增的 \(\ell\) 变化。

在这份正比较内重得各前稿关口。相同内素和中心补偿只需真实 \(X+cw\ne0,\ V<T_-\)。每个 \(c=urb,X\) 用模整个 \(t=rb>FN\) 的既约 \(g/d\) 读回 d,g、再得 \(\ell\)，可用原低带稀表。定 \((u,\ell,g,r)\) 在完整 b 轴 Fejér；\(W_\ell W_g W_d\) 与 b 无关，用作外部 Cauchy 两侧的**同一非负测度**，不必假装两端有独立 d。每个 b 真窗联支 \(O(B+D)\)，原括号预算 \(D X_1 S^4\)，同 b 项仍用全单位稀表。真实近实差、u 差、联合 \(M=ur\) 差、移动 b 及整 c 圆周差分别沿各稿正箱/投影范数，只将平滑有界外行权在**非负时**放宽；样本读回和六种真缩导子完全同前。六外长本原的补集仍逐 outerprimitive 的 63 个交：所需整数 \(Ag+s d\ne0\) 正由 \(d\nmid A,\ (d,g)=1\) 提供；实际两端共享 u/r 只用一次稀性。realaverage 的 \(\eta=A^{-.7080}\) 使用完整 t 读回与 \(\ell\) 的整 Weil 正上界，不假称新光滑 d 权在原有号和恒定。这些是在同一正比较内重新使用各非负论证，不是把不同 Fejér 权的有号片段相减。

八内素全异可在原有号交用各位独立辅助色精确挑出。剩余五远、每端三外斜率绝对值 \(>A^{.020}\) 的交上，**可在变换前不保 \((d\ell,LL')=1\)**：原有这个附加筛与无此附加筛的整交之差，由 realaverage §4、outerprimitive §§3–4 在同一各帽 Fourier 模式逐个真指定内素支付（非零点该列 \(\lesssim H\)，整零奇点按实际除数计）。故无该筛的整交也是一个充分原权残项。下文支付的是其确切变换的真子部，不单称带 \(d\ell\) 行筛的任意一个 n 分量已有同一支付。

### 2. 恢复四外素核全本原所需的一个共同 r 相等面

记 \(\mu_b=\kappa\overline{rbL}(u)\)、\(\rho_b=\kappa\overline{ubL}(r)\)。已有 u 远差给 \(\mu_b\ne\mu'_{b'}(u)\)，但联合 ur 远本身**不给** \(\rho_b\ne\rho'_{b'}(r)\)。在同一剩余交另付 \(\rho_b=\rho'_{b'}\)：先不加六外短标记筛，在 fullaxis (7) 的固定旧实与有限/圆周模式下，u、两端 b/b′ 坐标全单位时，按各自 \(\rho(r)\) 合列，匹配度仅 1。正 Parseval 在每行完成 r 后除 r，模整个 \(ub\) 的两旧固定平移均可摘回，\(FN<ub\) 给既约行射入。单位新点费用 \(\lesssim R^{-1}(C^2+S^3H)\Sigma\)，每行唯一 r 非单位新点仍在 ub 单位、物理费 \(\lesssim S^4/R\)。归一至多 \(H^2/(RS)+H^3/(N^2 R)+1/R\)。

若旧 u 或 b/b′ 坐标已亡，只在原跨项用共同有限平均 \(r^{-1}\sum_{h_r(r)}e_r(h_r(\rho_b-\rho'_{b'}))\)，这在两端只加同一 h_r 于 r 坐标，别的模不动。各整数代表以 \(O(1/R)\) 的共同包络、\(O(R)\) 个值求和。无整零时由外素除 \(Ag+s d\ne0\) 的旧行数仅付 \(F/N+1/B\)。单整零时定 \(d,g\) 再按 u,r,b 三个非零载体的除数，另端 b 邻居至多 D，付款 \(F H^2/(NS)\)；双整零的 b,b′ 仍有**相同**旧整数移位，\(bb'>FN\) 读唯一 \(g,d\) 后付 \(H^4/(N^2 R)\)，如 fullaxis (8)。最后与六外长本原交时，在未分组的相等面用同一共同 r Fourier 移重新应用 outerprimitive 的 63 交，只有旧 \(s_r\) 加了固定 \(h_r\)，各原计数及非相等的行门不变。实帽与 \(d\ell\) 补偿亦同。这才可在真正残余谱门内要求 \(\rho_b\ne\rho'_{b'}(r)\)；没有把整数 u 与素数 r 的零点判别混用。

### 3. 允许整 ℓ Poisson 前，d 整除 A 的真实额外行

记 \(R_{\nmid}\) 为上述保 \(W_d,\ d\nmid A\)、全部原真五远、六外长、r 非碰撞的剩余交，已无附加 \(d\ell\) 内筛。令 \(R_{\rm all}\) 只放回 \(d\mid A\) 而保持同一 \(W_d,W_\ell,G\) 及 \((d,urb b')=1\)。这不是在有号量上施单调：下证两者之差确实小。用此前真实共同 Fourier（含可选 r 相等面或补）后两端旧坐标为
\[
 (Ag/d+s_u,\ Ag/d+s_r,\ Ag/d+s_b)_{u,r,b\text{ 或 }b'},\quad
 s_u=h_M+h_u+k_c,\quad s_r=h_M+h_r+k_c,\quad s_b=k_b+k_c.          \tag{1}
\]
每个 \(d\mid A,\ d\asymp N\) 时，\(n_0=Ag/d\) 是实际非零整数，\(|n_0|\gg A/N\)。这类行总数相对仅 \(1/N\)：先按 A 的真除数定 d，再定 \(\ell,g\) 得 \(u=d+g\ell\)，合 r 及 \(O(BD)\) 移位真素对，即 \(\lesssim PF S D\asymp N S D\)。

若三项整数 \(n_0+s_e\) 都非零，(1) 的所有除数计数仍有其真实非零载体；两个真实 b,b′ 同亡时模 \(bb'\) 的既约 \(g/d\) 读回不要求 \((A,d)=1\)。具体地，未选任何六短标记时，两点均非整零只用 \(1/N\) 的行数；一端整零，定 \(d\mid A,g\) 后三外素皆按除数选，另一邻居至多 D，即使两端皆零总相对也至多 \(F H^4/(N^2 S)\)。要保六外长门，逐其非空短标记交；若 (1) 两端全单位，outerprimitive (6) 在本稀行点态至多 \(S^2(1+H^2 W^3/C)\)，\(W=A^{.020}\)，仍花 \(1/N\)。若非正规，用该稿 (6)–(8) 的同样数行（只在实际载体不为零处），亦足。共同真 r 移只改变 \(s_r\)。

若某个**整数** \(n_0+s_e\) 恰零，不按其除数计。因为 \(|h_M|+|h_u|+|h_r|\ll NR\ll A/N\)，在 u 或 r 处整数等号指定一个 \(|k_c|\gg |n_0|\) 的实际连续圆周 Fourier 模式；在 b 处则指定 \(k_b+k_c=-n_0\)。两个原圆周精确区间/补的归一系数在整数 k 上各有 \(O((1+|k|)^{-1})\) 包络（含 \(k=0\) 的单位点质量及光滑尾），
\[
 \sum_{k+k'=-n_0}(1+|k|)^{-1}(1+|k'|)^{-1}
            \lesssim \log(2+|n_0|)/(1+|n_0|).
\]
u/r 处的另一个未指定圆周模式仅其原 \(O(\log A)\) 的绝对和。其余 \(h_M,h_u,h_r\) 有固定倍窗可和包络，六个真标记有限 Fourier 也只损对数。故按每个原行先合这些精确等号模式，空间点纵然整零也只付谱绝对质量的乘积 \(S^4H^4\)；在 \(d\mid A\) 的实际 \(1/N\) 行数后相对为 \(\lesssim H^4/A\)。多项式大小外的共同模式可按任意阶尾截，所有其余非零载体仅有软除数损。此证也适用于下面某些空间素坐标直接丢弃时，任何**仍要求**的载体若为零的分支。故 \(R_{\nmid}\) 已确切归约为 \(R_{\rm all}\) 加已付误差，原 d 窗全程仍在 \(W_d\)。

### 4. 一个精确四素 Kloosterman 核

定 \(u,r,b,b'\) 及两张实际内谱，令
\[
  T=rbb',\quad J=uT,\quad
  z=b'\kappa\bar L-b\kappa'\overline {L'}\pmod J .
\]
整个 \(LL'\) 与 J 互素来自原颜色和大小。在 u、r 处 z 分别是 \(\mu_b-\mu'_{b'}\)、\(\rho_b-\rho'_{b'}\) 乘单位；在 b、b′ 处分别是 \(b'\kappa/L,\ -b\kappa'/L'\)，由六外长门非零。故 \((Az,J)=1\) 是真实条件。两原相位的乘积正是 \(e_J(Ag z\bar d)\)。取任一 \(a_g=u\bar g_{(T)}\) 的整代表，\(g(a_g-\ell)\equiv d\bmod J\)；\(g<F_1<\min(u,r,b,b')\) 单位，故原两端 \(d\) 单位门等价于 \(a_g-\ell\) 为 J 单位。

令 \(W_{u,g}(v)=W_\ell(v) W_d((u-gPv)/N)\)。它及任意固定阶导数一致有界、紧支不变，因 \(gP/N\lesssim1\)。\(G(g)\) 保实际正短 g 帽。对 \(f(y)={\bf1}_{(y,J)=1}e_J(Az\bar y)\) 作完整有限 Fourier，再对整个真实有权 \(\ell\) 作 Poisson，给每对谱的逐 \(u,r,b,b'\) 精确变换
\[
 \boxed{\quad
 \sum_{\ell,g}G(g)W_{u,g}(\ell/P)f(a_g-\ell)
 = {P\over J}\sum_{n\in\mathbb Z} S(-n,Az;J)
       \sum_{1\le g\le F_1}G(g)\widehat W_{u,g}(nP/J)e_T(n\bar g).
 \quad}                                                              \tag{2}
\]
\(S(m,n;q)=\sum_{v(q)^*}e_q(mv+n\bar v)\)。\(\widehat W_{u,g}\) 可真实依赖 g,u；没有提成不合法的共同 g 系数。有效 \(n\) 长为 \(J/P=FT\) 乘任意小幂，尾统一任意阶。所有五远/六长/r 非碰撞真谱门只依内标签与 \(u,r,b,b'\)，**不依 \(\ell,g,n\)**；各真系数与 Fejér \(1-a/D\)、两 b 真标记、外 u,r 窗始终保留。至此只有 (2) 的整有号 n 表待估。下一稿支付该式中 \(n=0\) 以及 \((n,J)>1\) 的整个实际输出并集，不把普通 n 上的主项称为闭合。

---

## 三素：完整非本原 n 输出

### 四外素真 ℓ–Kloosterman 的全部非本原输出：原谱门不动，按 δ 反变换

沿 ellkloo (2) 的**同一个**有权短 \(b'=b+a\) 变层核。真 \(J=urbb',\ T=rbb',\ (Az,J)=1\)，\(z=b'\kappa\bar L-b\kappa'\bar L'\bmod J\)。绝不由联合 ur 差远推 r 非碰撞；它已由 ellkloo §2 在真实谱上另付。所有五远（含 realaverage 的 \(A^{-.7080}\)）、六个 \(W=A^{.020}\) 真外斜率长、本原，八个内素全异、r 非碰撞和两原顶帽均保留。证明 (2) 中
\[
                    n=0\quad\hbox{或}\quad(n,J)>1                  \tag{1}
\]
的整个原有号输出（\(n=0\) 已在后者）相对 \(D X_1 S^4\) 有 \(\lesssim A^{-.0060}\) 省量。相对于原母量的整归约误差还包括前稿各自较小的已审余量，并非原母有同一整体指数。此后仍待证 \(n\ne0,(n,J)=(Az,J)=1\) 的一般四素变层主项。

### 1. 每个真实外素子集上的精确逆 Poisson

固定真 \(u,r,b,b'\) 的任一非空因子子集，令 \(\delta\) 为其乘积，\(J_0=J/\delta\)。用整列 \(n=\delta m\)，包括 0，不在做反变换之前硬截真 \(\widehat W_{u,g}\) 尾。由 CRT、平方自由及 \((Az,\delta)=1\)，逐 m 精确有
\[
 S(-\delta m,Az;J)
   =\mu(\delta)S(-m,Az\bar\delta;J_0).
\]
每个被删局部确为 \(S(0,\hbox{单位};p)=-1\)；留在另一侧的是 **\(Az\bar\delta\)** 而非 \(Az\)。\(e_T(\delta m\bar g)=e_{J_0}(m u\bar g_{(T)})\)。对每个 \(u,g\) 的真实 \(\widehat W_{u,g}(\delta mP/J)=\widehat W_{u,g}(mP/J_0)\) 逆普通 Poisson 及有限 Fourier，故 (2) 的这整条真实子列准确等于
\[
 \frac{\mu(\delta)}{\delta}\sum_{\ell,g}G(g)W_{u,g}(\ell/P)
      {\bf1}_{(d,J_0)=1}\,e_{J_0}(Az\,\bar\delta\,g\,\bar d),
                \qquad d=u-g\ell.                                   \tag{2}
\]
此处 \(g(u\bar g_T-\ell)\equiv d(J_0)\)，真 g 单位；所以原整 J 上 y 非单位补零在新核仅要求幸存 \(J_0\) 单位。**不继续强设** \((d,\delta)=1\)，也不对被删素求 d 的逆。\(J_0=1\) 取自然常数，(2) 仍成立。

对每个幸存素 \(e\mid J_0\)，(2) 在 CRT 的倒数因子是 \(\bar\delta\,\overline{J_0/e}=\overline{J/e}\bmod e\)。若 e 在第一端 \(c=urb\)，\(b'/(J/e)=1/(c/e)\bmod e\)；e 为 b′ 时第一端分子系数本来就是 0。另一端同理并带共轭。因此 (2) 正是原两张表在各自**幸存素坐标给 \(Ag/d\)**、被删坐标给 0 的乘积，绝非随意换模或把非单位行的原函数当单位。所有谱门仍在，\(\mu(\delta)/\delta\) 在两张真表之外，真实 Fejér 权仍 \(\le1\)。选择不同 \(\delta\) 并非逐子项正扩；最后用
\({\bf1}_{(n,J)>1}=-\sum_{1<\delta\mid J,\,\delta\mid n}\mu(\delta)\)
在**原** (2) 的 n 列精确容斥，15 个真子集足够。

### 2. 固定旧共同模式后，各真实零条件的统一行数

用 ellkloo (1) 的共实及有限/圆周移 \(s_u,s_r,s_b\)（两端相同 \(s_b\)，r 碰撞/补的共同 \(h_r\) 已在 \(s_r\)）。每个幸存素的实际空间点成为 \(Ag/d+s_e\)；已删素的点成为 \(s_e\) 而不读 \(Ag/d\)。所有模式有已证可和包络。先在 \((d,J_0)=1\) 且凡要检测的**幸存**整数 \(Ag+s_e d\ne0\) 的行上计。\(d\nmid A\) 自动满足；\(d\mid A\) 有某幸存载体整数恰零时按 ellkloo §3：\(|n_0|=|Ag/d|\gg A/N\)，共同 \(k_c\) 的一个大值或 \(k_b+k_c=-n_0\) 的调和卷积只花 \(\lesssim1/|n_0|\)，原真 d 除数行相对 \(1/N\)。两表即使全用谱绝对质量，所有此例外相对仍 \(\lesssim H^4/A\)，与 \(\delta\) 无关。不把已删坐标 \(s_e=0\) 这样的常见事件误算成 \(Ag+s_e d=0\)。

记 \({\cal P}=\{u,r,b,b'\}\)，其真尺度依次 \(N,R,B,B\)。固定任何需在**幸存未进一步标记**的坐标为零的真素集合 \(Z\subseteq{\cal P}\)，即 \(e\mid Ag+s_e d\) 对各 \(e\in Z\)。写 \({\Pr}(Z)\) 为这些行对数除 \(D X_1=D N^2 S\) 的上界。定 \(Y_u=1\) 若 \(u\in Z\)，否则 \(Y_u=P\)；定 \(Y_r=1\) 若 \(r\in Z\)，否则 \(Y_r=R\)。有
\[
 {\Pr}(Z)\lesssim
 \begin{cases}
 Y_uY_r/(N^2R),& b,b'\in Z,\\[1mm]
 F Y_uY_r B^{\,1-k}/(N S),&
       k=|Z\cap\{b,b'\}|\in\{0,1\}.
 \end{cases}                                                        \tag{3}
\]
第一行：先定至多 \(O(BD)\) 对真 \(b,b'=b+a\)，两者互异且同整数 \(s_b\)；既都在 Z，则两处 d 必单位，\(g/d=-s_b/A\bmod bb'\)。\(FN<bb'\) 使两真表示交叉相乘为整数等号，\((g,d)=1\) 唯定 \(g,d\)。若 u 受约束，按非零真整数选其除数、再得 \(\ell\)；若不受约束，仍只选 \(O(P)\) 个 \(\ell\)、由 \(u=d+g\ell\) 定 u。r 缺时最多 R，否则仅除数多种。第二行：先选 d,g 最多 \(O(NF)\)；u、r 分别如上；若指定 b 或 b′，它仅为非零整数除数、另一相邻素最多 D 种，若都不指定只用 \(O(BD)\)。这实际也适用丢了 u 或 r 或原某端不再要求 d 在某小素处可逆的情形。

以 \({\rm sc}(e)\) 表相应尺度，(3) 特别给**同时容许任意缺素组合**的两式：
\[
 \Psi(Z):= \frac{H^4{\Pr}(Z)}
                 {\prod_{e\in{\cal P}\setminus Z}{\rm sc}(e)}
 \ \lesssim\
 \begin{cases}
 H^4/(N^2R), & b,b'\in Z,\\
 F H^4/(N S B), &|\{b,b'\}\cap Z|\le1 .
 \end{cases}                                                        \tag{4}
\]
缺 r 的 \(Y_r\) 恰被同一缺素的 R 抵去；缺 u 仅多 \(P/N\le1\)。不得按两张表拥有同一 u/r 时再乘一次行稀性。

### 3. 六个真长外斜率保在每个 δ 内

在 (2) 的**同一实际带谱门**里，仍按 outerprimitive 将六个长门展开为六个位置各选或不选短区间的有限容斥，现在也含两端都不选的情形。各端选定的位置记 \(I_1,I_2\)，每个真实短区间均是 \(|[\kappa/L]_e|\le W\)，\(W=A^{.020}\)；实际全部旧差窗、r 非碰撞及顶实滤仍在。即使某个 e 已被 (2) 丢掉，其**谱门**依然是原 \(\kappa/L\bmod e\)，不能连门一起丢。有限模式在本端只加 \((c/e)j_e\bmod e\)，且每个系数至多 \(O(W/{\rm sc}(e))\)、总绝对和仅对数。于是如 outerprimitive (6)：
对每端的正常部分，用 \(S^2\)；若该端整零，最多唯一一组被选有限模式可命中，付
\[
       S^2\,H^2\,\prod_{e\in I_i}\frac W{{\rm sc}(e)}
\]
并要求该端每个 **幸存且未在 \(I_i\) 选择** 的素坐标都为零。被 (2) 丢掉且未选但旧移 \(s_e\ne0\bmod e\) 时整零本来不可能；计上界可不使用这一额外门。若 \(I_i\) 为空，仍是同一正常 \(S^2\) 加整零时才有的 \(S^2H^2\)。这些物理界只对真实两钟顶表与共实移使用，八色检测使每份恰是两真钟之积，不对任意系数硬筛宣称点态。真点只要不全零，就有 \(x+cw\ne0\) 于全 w，故每钟绝对列和 \(\lesssim HV=S\)；全零用谱绝对质量。两端若同时选同一真素的短窗，只用各自的 Fourier 权，不假定其空间事件相互独立。

**双端整零。** 令 Z 是两个端点中所有幸存未被各自标记的素的并。记
\(E_\mathrm{eff}\asymp\delta\prod_{i=1}^2\prod_{e\in I_i}{\rm sc}(e)\)。
所有不在 Z 的外素至少在此积出现一次：若原被 \(\delta\) 删掉直接已付；若未删而是移动 b 或 b′，须被它自己的一端标记；若未删而是共享 u/r，必须两端都标记。故双零相对费用至多 (4) 乘
\[
      W^{|I_1|+|I_2|}
       \frac{\prod_{{\cal P}\setminus Z}{\rm sc}(e)}{E_\mathrm{eff}} .
                                                                         \tag{5}
\]
若任一标记在原已删因子上，或标记了共同 u/r 的任一**出现位置**，分母相比缺素乘积均至少多一个真素尺度：共同素两端均标记时付 \(e^2\) 但只缺 e，一端标记时另端幸存仍约束 e。此额外因子至少 \(A^{.166050}\)，压过 \(W^6=A^{.120}\)。若无任何此类多付，所有标记只是原未删的两枚移动 b/b′ 中各自一个，至多两次；\(b,b'\in Z\) 时一个也没有，另一行至多 \(W^2\)。由 \(H^4/(N^2R)\le A^{-.036054}\)、\(F H^4/(N S B)\le A^{-.046255}\)，全部双零最坏相对
\[
                       \lesssim A^{-.046255+.040+o(1)}
                                     =A^{-.006255+o(1)} .             \tag{6}
\]

**只取一端的整零大项。** 现在 Z 只包括该端所有幸存未标记素。\(\delta\prod_{e\in I_i}{\rm sc}(e)\) 相比 \(\prod_{{\cal P}\setminus Z}{\rm sc}(e)\) 最多缺另一端独有的一枚移动素（尺度 B）。相对量至多 (4) 乘 \(B W^3/H^2\)，因这里只有一端的 \(H^2\)，另一端正常取 \(S^2\)。\(\log_A B\le.167492,\ 2h\ge.339154\)，故此明显小于 (6)。两端均用正常项时，只花 \(1/\delta\le A^{-.166050}\)，不能再向原行预算收一份 D。两个整零、单端大项与正常项在 (2) 的同一真权内估，不据一个 signed 投影的付款任删另一个子部。

### 4. 输出和范围

对每个真 \(\delta>1\)，(2)–(6) 均保 \(W_d,W_\ell,G\)、两个真 b 的 Fejér 权、八异及原六个长斜率；合 15 项有限容斥给 (1) 的真实 \(-.0060\) 幂余。单点 \(n=0\) 也可有更直接的核验：\(S(0,Az;J)=\mu(J)\)，g 合 \(O(F)\)，双谱绝对质量 \(O(S^4H^4)\)，相对预算 \(H^4/J\ll1\)。例如 \(n=T m\ne0\) 时幸存 \(J_0=u\) 而已；这确是完整三小模归零的非零短输出，不曾从 \(\delta=J\) 的空模偷取。普通 \((n,J)=1\) 的真有号四外素 Kloosterman 及 g 平均、两张大谱耦合仍开。

---

## 三素：本原 n 的一个真实固定输出段

### 四真外素变层核的普通输出：一个任意固定平移的实整数段

沿 ellkloo (2) 同一真 \(u,r,b,b'=b+a\) 移位、Fejér \(1\le a<D\) 及两张实际双色顶表。记 \(S=RB,\ C=NS,\ X_1=N^2S,\ J=urbb'\asymp J_*=CB,\ T=rbb',\ PF=N,\ V=S/H,\ \Sigma=S^2H^2\)，归一 \(\mathfrak D=DX_1S^4\)。在八内素异、五差远（实差可用 realaverage 的 \(A^{-.7080}\)）、六外长、r 非碰撞的真变换里，令 \(\mathcal I\) 为**一个固定**的整数连续段，中心自由，
\[
        |\mathcal I|\le K=A^{.3710},\qquad n\in\mathcal I,\quad
                        n\ne0,\quad(n,J)=1 .                         \tag{1}
\]
证明这个实际有号部分 \(\lesssim A^{-.0012}\mathfrak D\)。即使整段在 \(|n|\asymp J/P\) 的本原四素一般输出也可用。不称整 \(J/P\asymp FT\) 的带；尤不能遍历所有平移中心再免费合回。下文的 \(\lesssim\) 容许 \(A^{o(1)}\)，另取尾宽 \(A^\tau,\ \tau>0\) 任意小。

### 1. 真短 g 均方与同一真实四素核

写 \(a_g=u\bar g_T\pmod J\)（即模 T 取 g 的任意逆元再乘 u），
\[
 \mathcal G(n)=\sum_{g\le F_1}G(g)\widehat W_{u,g}(nP/J)e_T(n\bar g),
 \qquad W_{u,g}(w)=W_\ell(w)W_d((u-gPw)/N).
\]
\(\widehat W_{u,g}\) 有一致 Schwartz 界但**不是**一个无 g 的公共帽。可先在共同固定倍 \(J_*/P\) 上以 \(A^\tau\) 截 n，误差任意负幂（行、标签总数皆是多项式，取足够阶）。定 \(u,b,b'\) 和任一 \(0<|n|\lesssim(FT)A^\tau\)，有
\[
                \sum_{r\sim R\ {\rm 真}}|\mathcal G(n)|^2
                               \lesssim A^{O(\tau)} RF.                \tag{2}
\]
证明：按 \(g,g'\asymp E\le F_1\) 分 dyadic 块，块间用对数 Cauchy。在**非负平方**上把 r 扩为全整数，内 g 留 \((g,r)=1\)，\((g,bb')=1\) 因 \(b,b'>F_1\) 自动。互反
\(e_T(n\bar g)=e_g(-n\overline{bb'}\,\bar r)e(n/(Tg))\)。
定 \(d_0=(g,g'),\,g=d_0 m,\,g'=d_0m'\)，周期 \(l=d_0 m m'\)。合两项后 r 单位上的全周期均值是归一 Ramanujan 和，模不超 \((mm',n)/(mm')\)：分子因子 \(m'-m\) 与 \(m m'\) 互素，\(bb'\) 是全 l 的共同单位。每个 \(d_0\) 的 \(\sum_{m\asymp E/d_0}(m,n)/m\lesssim\tau(|n|)\)，故绝对均值合对 \(\lesssim E\tau(|n|)^2\)，含 \(g=g'\)。减均值后任意部分和 \(O(l)\)。实互反相位在 r 的固定倍窗总变差 \(\ll1+|n|/(T E)\)；两份实际帽因 \(|y\widehat W'_{u,g}(y)|\ll1\) 各自总变差有界。Abel 后所有周期余尾 \(\ll E^4(1+|n|/(TE))\lesssim A^{O(\tau)} R E\)，因 \(F^3<R,\ |n|\lesssim FTA^\tau\)。这给 (2)。没有按真素 r 中的一般相位作不合法负权扩大。合真 \(u,b,b'\) 及 (1) 内非零 n，\(\sum|\mathcal G(n)|^2\lesssim A^{O(\tau)} C D K F\)。

固定旧实及有限/圆周共同 Fourier 模式，含真实 r 非碰撞的 \(h_r\)。两张表在其各自三素的基准物理移是
\(\mathbf s=(s_u,s_r,s_b)=(h_M+h_u+k_c,\ h_M+h_r+k_c,\ k_b+k_c)\)；
b,b′ 处是**同一整数** \(s_b\)。如 ellkloo_nonunit §3，在各端的六长条件按所选短窗位置 \(I_1,I_2\)（含都不选）容斥，\(T_I\) 为其单端物理表。旧窗系数随真实行的可和值有统一整数包络；八异由原独立辅助色，定色后每端仍是两只实际真钟的表。由 \(z=b'\kappa\bar L-b\kappa'\overline{L'}(J)\)，将真 \(S(-n,Az;J)\) 写出，其在此固定 Fourier/容斥项的整个双谱恰给
\[
 B_J(n)=\sum_{v(J)^*} e_J(-nv)\,
   T_{I_1}(c,A\bar v+\mathbf s)\,
             \overline {T_{I_2}(c',A\bar v+\mathbf s)}.               \tag{3}
\]
记号表示各自 CRT 坐标，不把 \(A/v\) 在不同模上的值当实数相等。\(B_J(n)\mathcal G(n)P/J\) 再乘真外 Fejér/两端零延拓；\(\mathcal G\) 不含双谱。

### 2. 只剥每份空间整零点后的 Parseval

对原未作短外标记的真实 \(\mathcal T(c,x)\)，令 \(\mathcal T^0(c,x)={\bf1}_{x\ne0(c)}\mathcal T(c,x)\)。定义 \(T^0_I\) 为先作这一空间删点、再使用每个外短窗精确有限 Fourier 的物理平移线性组合；不将两步交换。其 \(|T^0_I|\lesssim S^2\) 由每个不全零点的两真钟物理界及标记 Fourier 的对数绝对和。且对每个共同实模式，
\[
    \sum_{u,r,b}\ \sum_{x(c)}|\mathcal T^0(c,x)|^2\lesssim C^2\Sigma.
\]
这是 fullaxis (5),(6) 在乘原行的 \(N/C\) **以前**的原表能量：全单位点为 \((C^2+S^3H)\Sigma\)；每个 proper 非零导子层 \(\Delta=(x,c)\) 的尺度范围 \(A^{.166050}\ll\Delta\ll N\max(R,B)\) 给 \(\Delta((C/\Delta)^2+SH)V\Sigma\lesssim C^2\Sigma\)。即 \(\Delta>V,\ \Delta S^2\ll C^2\)，且 \(S^3H<C^2\)。真外有序标签只除数多次。任意固定行的有限/局部平移不变其全 x 和；行依的系数先用已证统一对数包络配 Minkowski，可用于 \(T_I^0\)。

将 (3) 两端均换成 \(T_I^0\) 得 \(B_J^{00}\)。\(|\mathcal I|<J\)，故每个实际 \(u,r,b,b'\) 的这一正平方可扩大至一完整 n 周期，等于 \(J\sum_{v(J)^*}|T_{I_1}^0|^2|T_{I_2}^0|^2\)。第二端点态平方 \(\lesssim S^4\)；第一端 \(v\mapsto A\bar v(c)\) 每个值至多 \(b'\lesssim B\) 个升举，整 x 范数平移不变，每个 \(c\) 至多 \(O(D)\) 个真 b′ 邻居。因此
\[
 \sum_{u,r,b,b',\,n\in\mathcal I}|B_J^{00}(n)|^2
                           \lesssim J_*D B S^4 C^2\Sigma.
\]
在原 \(P/J\) 和真 Fejér 权内 Cauchy，同 (2) 合得本正估引出的**有号幅度平方**除 \(\mathfrak D^2\) 至多
\[
 A^{O(\tau)}\frac{(P/J_*)^2(C D K F)(J_*D B S^4 C^2\Sigma)}
                              {(DX_1 S^4)^2}
       =A^{O(\tau)}\frac{K H^2}{F S^2}
       =A^{O(\tau)}\frac K{F V^2}.                                 \tag{4}
\]
此步暂对整区间的 \(n\ne0\) 而未加 \((n,J)=1\)。两端删点引出的真正误差和区间内非本原 n 仍须在实际区间另付，不能用前稿整条非本原有号总和作无符号扣除。

### 3. 截区间的逆变换与长人工 ℓ 的真零载体

所有奇点和非本原子列用同一短段估计。先于原所有谱门内选任一 \(\delta\mid J\)，\(J_0=J/\delta\)；\(\delta=1\) 用于 (3) 的删点误差。若 \(\delta>1\)，只在尚有原谱门 \((Az,J)=1\) 时应用 ellkloo_nonunit 的逐项 CRT 恒等式 \(S(-\delta m,Az;J)=\mu(\delta)S(-m,Az\bar\delta;J_0)\)，**然后**才拆共同 Fourier/容斥。归一 \(P/J=(1/\delta)P/J_0\)，两表的幸存本地坐标 \(A\bar v(e)\)、失去的本地坐标 0，最后加原 \(\mathbf s\)；这是 \(\bar\delta\,\overline{J_0/e}=\overline{J/e}\) 的精确结论。\(v(J_0)\) 只取单位。定 \(u,g,r,b,b',v\)，先在 \(\delta m\in\mathcal I,\ m\ne0\) 求和。可分至多两个连续整数段。对真 \(\widehat W_{u,g}(mP/J_0)\) Abel 有
\[
 \left|\sum_m\widehat W_{u,g}(mP/J_0)e_{J_0}(m(a_g-v))\right|
 \lesssim\min\{\,1+K/\delta,\ J_0/(1+|\ell_*|)\,\},\qquad
 \ell_*=[a_g-v]_{J_0},
                                                                         \tag{5}
\]
取最小绝对整代表。帽的总变差由导数可积而一致。若 \(J_0=1\) 或 \(\delta\gg (J_*/P)A^\tau\)，只有 n=0 或在可忽略的整尾内，此处 n=0 已除。其余 \(J_0\gtrsim P A^{-\tau}\)。按 \(\ell_*\) 的中心整段及后续倍长段，\(L\gtrsim\min(J_0,J_*/K)\gtrsim P A^{-\tau},\ |\ell_*|\lesssim L\lesssim J_0\)；(5) 在乘 \(P/J_0\) 后每段均 \(\ll P/L\)，另保整列因子 \(1/\delta\)。各真实淬缩模可在统一倍窗中定 L，损失仅对数或常数。令
\[
          d_*=u-g\ell_*,\qquad d_*\equiv g v\pmod {J_0},\qquad
                             (g,d_*)=1.
\]
\(J_0>1\)、v,g 单位，故 \(d_*\ne0\)，但**不**假定 \(d_*\) 落原 d 窗，允许负值。幸存点 \(A/v+s_e=0(e)\) 正是 \(e\mid Ag+s_e d_*\)。原 d 窗一直在 \(\widehat W_{u,g}\)，不是扩假的长 d 窗来替换原正母量。

先假每个用作除数的整载体 \(Ag+s_e d_*\ne0\)。令 \(Z\subset\{u,r,b,b'\}\) 是要求归零的幸存未标记坐标的并。则 ellkloo_nonunit (3),(4) 对本次 \(|\ell_*|\lesssim L\) 的长人工行亦成立，**左边须先乘 \(P/L\)**，另容 \(A^{O(\tau)}\)。严格计数如下。按 \(g\asymp G\le F_1,\ 0<|d_*|\ll N+G L\) 分块。若 \(b,b'\in Z\)，先定 \(O(BD)\) 真邻素对，\(g/d_*=-s_b/A\pmod {bb'}\)。可能的原始格点 \((g,d_*)\) 在对称矩形 \(O(G)\times O(N+GL)\) 内，落入指标 \(bb'\) 的齐次格 \(A g+s_b d_*\equiv0(bb')\)，且两坐标互素，故个数
\[
                 \ll 1+G(N+GL)/B^2 .
\]
确实在矩形的 Minkowski 范数下，若只有一条直线有点，原始向量至多两点；若有两方向，二维逐次极小值及基本面积给点数 \(\ll{\rm area}/bb'\)（\(\lambda_2\lesssim1\)，标准平行切片也同）。少数斜率整数轴仍含在此分支。标 u 时由非零载体除数选 u 后定 \(\ell_*\)；不标 u 时固定 \(g,d_*\) 后至多 \(\ll\min(L,N/G)\) 个 \(\ell_*\) 给出 \(u=d_*+g\ell_*\asymp N\)。r 未约束时 R 个，否则取非零整数除数。于是 u 受约束时
\((P/L)[1+G(N+GL)/B^2]\lesssim A^{O(\tau)}\)，因 \(FN<B^2,\ P F^2=NF\)；u 不受约束再乘 \(\min(L,N/G)\) 后至多 \(O(P)\)。这恰恢复短行 \(Y_u=1\) 或 P 的同样两数。
若 \(k=|Z\cap\{b,b'\}|\le1\)，仅按 \(O(G(N+GL))\) 计格点。乘 \(P/L\) 后至多 \(A^{O(\tau)} NF\)；u 无约束时再乘 \(\min(L,N/G)\) 则至多 \(O(N F P)\)。余 \(r,b,b'\) 如前：b 或 b′ 中指定者按非零整数除数、另一端限 D；都不指定用 \(O(BD)\)。合上 \(D X_1\) 归一，得到原 (3),(4) 的同一 \({\Pr}(Z),\Psi(Z)\)。
 
若某所需幸存整载体 \(Ag+s_e d_*=0\)，则 \(d_*\mid A\)，\(n_0=Ag/d_*\ne0\)。人工 \(\ell_*\) 远时不能先用 \(|n_0|\gg A/N\)。现固定 A 的非零正负除数 \(d_*\) 和真 \(u\sim N\)，由于 \(u\nmid A\) 有 \(u-d_*\ne0\)；\(g\mid u-d_*\) 仅除数多种，\(\ell_*=(u-d_*)/g\) 随即确定。再合 \(r,b,b'\)，故**在每个 L 仍仅 \(O(A^{o(1)}N S D)\) 行**，相对 \(DX_1\) 为 \(1/N\)。固定此行，由同一所需位置的 \(s_e=-n_0\)，最多三个整数模式（\(h_M,h_u,k_c\) 或 \(h_M,h_r,k_c\) 或 \(k_b,k_c\)）之和被指定。各实际系数的绝对包络均 \(\ll (1+|h|)^{-1}\) 并截在多项式大（其余尾任意小），r 均值 \(1/r\) 支在基本代表亦满足。二/三次这样的调和卷积在和为 \(-n_0\) 处 \(\lesssim A^{o(1)}/(1+|n_0|)\)；可将最大的一项付 \(1/(1+|n_0|)\)，其余两项各付对数。其余共同窗和外标记只用对数绝对和。不需所有端点上独立的真零。由于 \(L\gtrsim P A^{-\tau}\)，\(|d_*|\ll N+FL\ll A^{O(\tau)}FL\)，所以即使两端全用谱绝对上界，所有这些行在本段的相对费用
\[
       \lesssim A^{O(\tau)}(P/L)\,N^{-1}H^4 (F L/A)
                         \lesssim A^{O(\tau)}H^4/A .                 \tag{6}
\]
特别并未把正整数 d 的原真窗强加给一个逆核的伪行。

### 4. 所有奇点与实际普通短输出的合回

对 (3) 的删点差，\(\delta=1\)。固定旧模式与 \(I_i\) 后，\(T_I-T_I^0\) 只可能在**所有未标记素坐标原已为零**时出现；逐标记的有限 Fourier 至多唯一模式能到空间全零，故其幅度 \(\lesssim S^2H^2\prod_{e\in I}W/e\)，\(W=A^{.020}\)。删点正常项 \(T_I^0\) 恒 \(\lesssim S^2\)。\(\delta>1\) 时对缩模表先在幸存坐标用 \(A/v\)、失坐标用 0，加同一 \(\mathbf s\) 再作同样的物理分解；原六个长门不能随外素缩掉而消失。每个分量与 m 无关，故可先作 (5)，再用 §3 正计行。

双端整零时 \(Z\) 是两端幸存、未各自标记坐标之并，\(E_{\rm eff}=\delta\prod_{i,e\in I_i}e\)。全部缺素至少在 \(E_{\rm eff}\) 出现一次；标记任一已删素，或任一共同 u/r，比分母所需至少多一真素（两端同标只算一次空间稀性，但两个真实 Fourier 权都在）。因此费用仍是 ellkloo_nonunit (4) 的 \(\Psi(Z)\) 乘 \(W^{|I_1|+|I_2|}\prod_{e\notin Z}{\rm sc}(e)/E_{\rm eff}\)。有多余真素时压过 \(W^6\)；否则只能标两移动 b/b′，当两者均在 Z 则均未标。故真双零至多
\(\max\{H^4/(N^2R),\, F H^4 W^2/(N S B)\}\lesssim A^{-.006255+O(\tau)}\)。
单端整零时至多 \(\Psi(Z)\,B W^3/H^2\)，更小。在 \(\delta>1\) 的整子列内，两端均正常只按 \(1/\delta\)：\(\ell_*\) 全长 \(O(L)\)；\(P/L\) 权后合 \(O(P)\)，余 u,r,b,b′,g 给原 \(DX_1\) 行数。式 (6) 支另付。于是 \(\delta=1\) 的 (3) 减 \(B_J^{00}\) 及全部十五个 \(\delta>1,\ n\in\mathcal I,\ \delta\mid n,\ n\ne0\) 的**原窗内**子列各 \(\lesssim A^{-.0060}\mathfrak D\)。按真实 \(\delta\mid J\) 有限容斥，普通 \(n\) 短段 (1) 得证。全程没有由已付整条非本原 signed 总量扣其任意子和。\(n=0\) 若需另加，其真实整项为 \(O(H^4/J)\mathfrak D\)。

在三素全部角点 \(f\ge.047041,\ v\ge.163404\)，故 (4) 平方指数 \(.3710-.047041-2(.163404)=-.002849\)，开方 \(-.0014245\)，取 \(\tau\) 及软损足小后安全 \(-.0012\)。本稿只在一个固定实区间内控制本原 n 的真几何部分，其余 \(\asymp FT\) 一般四外素输出依然未估。

---

## 三素：全长普通输出的移动素 Mellin 角色窗

### 普通四外素输出全长的移动 b、b′ 乘法投影：同一真实单位纤维、六短标记的重付

沿 ellkloo (2)、ellkloo_nonunit、ellkloo_shortnout，原八内素异、两真短钟、五差远、六外斜率长、r 非碰撞及实际非零短 Fejér 移位 \(b'=b+a,\ 1\le a<D\) 不动。只论 \((n,J)=(Az,J)=1\) 的四素 Kloosterman 输出，\(J=urbb',\ c=urb,\ c'=urb',\ J_*=CB,\ C=NS,\ S=RB,\ X_1=N^2S,\ PF=N,\ \Sigma=S^2H^2,\ \mathfrak D=DX_1S^4\)。在 CRT 分开的 b 因子、或 b′ 因子，各固定一份当地主生成元 \(g_e\)（只依**该真素数**，不依另三外素）。将其对**输出单位坐标 \(n\bmod e\)**的乘法 Fourier 留在所选的一段连续非主角色 \(E_e\)：
\[
       |E_e|\le M=A^{.1500},\qquad
       \chi_j(g_e)=\exp(2\pi i j/(e-1)).
                                                                    \tag{1}
\]
连续是相对上述循环次序；若区段含主角色，先去该角色后至多两段，主角色另见 §5。区段的**中心、长度可依原外四元组 \(u,r,b,b'\)** 固定，绝不依 \(n,g,\ell\) 或两张内谱。两端可给不同选择。证明真实双局部 Mellin 展开中，**任一**移动端落其指定段的整个并集相对 \(\lesssim A^{-.0010}\)。这是普通 \(n\) **全长**的有号投影，不是对 n 点值的区间或上界；允许排除 shortnout 已选的一个实际固定实段，再得其补部上的同样负幂。两个长普通乘法方向的余项仍开，不能遍历所有 (1) 的平移来免费合回。

### 1. 真局部恒等式及受投影的逆 Poisson

设 \(p\) 为所选移动素，例如 \(p=b\)，\(j_p=\overline{J/p}\bmod p,\ w=b'\kappa\bar L j_p=\kappa\overline{urL}(p)\)。原真局部核为 \(S(-j_p n,A w;p)=\sum_{v(p)^*}e_p(-j_p n v)e_p(Aw\bar v)\)；\(p=b'\) 时 \(w=-\kappa'\overline{ur L'}(p)\)，与完整第二张表的共轭号相符。真 \(w,A\) 都是单位。在单位 n 上这也给标准式
\[
 S(-j_p n,A w;p)
  ={1\over p-1}\sum_{\chi(p)}\tau_p(\chi)^2
                              \bar\chi(-j_p n A w),                 \tag{2}
\]
\(\tau_p(\chi)=\sum_{x(p)^*}\chi(x)e_p(x)\)；把 \(x y=-j_p n A w\) 的比值条件作角色正交即证。本文以**实际 n 坐标的角色**定义 \(E_p\)，故 (2) 保的是 \(\bar\chi\in E_p\)。主及非主不混作一套 Gauss 常数。

令 \({\cal F}_p f(n)=\sum_{v(p)} f(v)e_p(-j_p n v)\)，\(Q_E\) 为单位上的正交乘法投影、n=0 处补零。每个非主角色作零延拓后，\({\cal F}_p\) 将它送到其共轭角色的非零常数倍（n=0 时为零），且 \(p^{-1/2}{\cal F}_p\) 是酉矩阵。因此
\[
 {\cal F}_p^{-1}Q_E{\cal F}_p f(v_*)=
 {\bf1}_{v_*\ne0}\sum_{t(p)^*}K_{E,p}(t) f(t v_*),\qquad
 \sum_t|K_{E,p}(t)|^2={|E|\over p-1},\quad
              |K_{E,p}(g_p^j)|\lesssim (1+|j|_{p-1})^{-1}.           \tag{3}
\]
准确地 \(K_{E,p}(t)=(p-1)^{-1}\sum_{\chi\in E}\chi(t)\)：n 空间 \(\chi\) 对应 v 空间 \(\bar\chi\)，在 \(t v_*\) 的系数为 \(\chi(t)\)。共轭第二端上可相应取共轭的核，所有界不变。(3) 最后一式由真实连续角色的几何和，含位于 j=0 的 \(|E|/(p-1)\)，足以在所有原 p 上取统一对数绝对和。**任意散落的 \(|E|\) 个角色并无此绝对和，本文不作这种声称。**

对选非主角色的移动素集合 \(\mathcal L\subset\{b,b'\}\) 非空（含两者；最后有限容斥）。\(p\in\mathcal L\) 时 (2) 所选子和在 \(p\mid n\) 已补零；对其余真实外素，用 \(\sum_{\delta\mid J/\prod\mathcal L,\ \delta\mid n}\mu(\delta)\) 恰保 n 的其他单位门。固定其中任一 \(\delta\)，置 \(J_0=J/\delta\)。在**原** \((Az,J)=1\) 的谱门内，删除素的局部全核 \(S(0,\text{单位};p)=-1\)，其余完整因子仍是原 CRT 局部。对 \(n=\delta m\)，\(j_p\delta=\overline{J_0/p}(p)\) 于所有幸存素；(3) 对 n 的单位伸缩精确通勤，不变所选角色。用真实 \(\widehat W_{u,g}(mP/J_0)e_{J_0}(m a_g)\) 对无截断 m 作逆 Poisson，得原 \(G(g)W_{u,g}(\ell/P)\) 与整体因子 \(\mu(\delta)/\delta\)（另有前述单位筛的系数）。\(a_g=u\bar g_T\bmod J,\ T=rbb'\)，故 \(v_*=a_g-\ell=d/g\bmod J_0,\ d=u-g\ell\)。在幸存每个素都须 \(v_*\ne0\)：完整局部的单位门，或非主 (3) 在物理零点也为零。对被删素不再取逆，空间端点给 0；此为上稿的 \(\bar\delta\,\overline{J_0/p}=\overline{J/p}\) 原 CRT 还原。每个选中的独有移动素另作 (3) 的平均，空间坐标成 \(t_p^{-1} A g/d\bmod p\)。四种真实位移及旧实差、六标记的共同 Fourier 只在此原式确定后拆；旧空间平移 \(\mathbf s=(h_M+h_u+k_c,h_M+h_r+k_c,k_b+k_c)\) 在 (3) 的 \(t_p^{-1} A g/d\) **之后**相加，不去伸缩 \(s_b\)。例如未删首端 b 的物理坐标是
\[
             t_b^{-1}A g/d+s_b\bmod b,\qquad
     A g/d+s_u,\ A g/d+s_r\quad\text{在幸存的 }u,r .
\]
没有投影的移动素相当于 \(t_p=1\)。这里处理的是实际 \(\sum_g G(g)\widehat W_{u,g}\)，未另取一个理想的无 g 帽。若称其中一个单端选非主，另端是其原完整有限 K，后者自己的 n 单位门就在 \(\delta\) 容斥，不能随第一端补零而省去。

### 2. 两端都取正常空间表时的真实 b 纤维增益

每端按六个外斜率长的原有限容斥，取 \(I_i\) 为该端选的短窗集合，可空。如 shortnout §2，\(\mathcal T^0(c,x)={\bf1}_{x\ne0(c)}\mathcal T(c,x)\)，先在基础物理表删**整个零点**，再作本端各标记精确有限 Fourier 得 \(T_I^0\)，不将两步调换。\(|T_I^0|\lesssim S^2\)，三素全真非零能量 \(\sum_{u,r,b,x(c)}|\mathcal T^0(c,x)|^2\lesssim C^2\Sigma\)；同一实扭原帽下，有限移及其可和包络也使这一范数对 \(T_I^0\) 有效。以下是一个真实投影的中间项；空间删点的补偿在 §3。

先 \(\delta=1\)。定原 \((u,r,b,b',g,\ell)\) 行及旧共同模式，在被选的端按 (3) **先合角色**后 Cauchy，绝非逐角色三角：
\[
 \left|\sum_tK_{E,b}(t)
       T_I^0(c,X_{ur},t^{-1}Ag/d+s_b)\right|^2
      \le {|E_b|\over b-1}\sum_{x_b(b)}|T_I^0(c,X_{ur},x_b)|^2 .
                                                                    \tag{4}
\]
这里 \(X_{ur}=(Ag/d+s_u,Ag/d+s_r)\)，真实 \(b\nmid Agd\) 确保所见 \(x_b\) 单射。给定 \(c\) 的有序外素分解以及 \(X_{ur}\)，先减旧已知平移，模**整个真实 \(ur\)** 读回 \(g/d\)。\(FN<ur,\ (g,d)=1,\ g,d>0\) 确给唯一真分数，随后 \(\ell\) 唯定。故即完成所有 b 点，仍无新增行重数；每端点仅 \(O(D)\) 个真移动邻居。合 (4) 的该端全行正量至多 \(D(M/B) C^2\Sigma\)。若另一端未选，用全点原 \(X\) 至少同样的 ur 射入，不付 \(M/B\) 而仍有 \(D C^2\Sigma\)。若两端均选，两端都可用 (4)，即使两套区段中心依整四元组也成立。原外行有界权保在 Cauchy 的真实非负范数内。以母预算归一得两端均正常的幅度
\[
          \frac{C^2\Sigma}{X_1 S^4}
                  \left({M\over B}\right)^{|\mathcal L|/2}
           = \frac{H^2}{S}\left({M\over B}\right)^{|\mathcal L|/2}.
                                                                     \tag{5}
\]
若 \(\delta>1\)，无须用受损的 ur 射入：将 (3) 作对数绝对和，点态两正常端 \(\lesssim S^4\)，原行数 \(\lesssim D X_1\)，已有 \(1/\delta\) 足付。不能把新有号输出真子列从上一稿未投影的有号 \(\delta\) 总和任减。

### 3. b、b′ 可以在各自不同乘法伸缩；仍保全部空间奇点的实数行

在 (3) 固定整数代表 \(j,j'\) 后，先定真实 \(b,b'\)，于是两伸缩 \(t_b=g_b^j,\ t_{b'}=g_{b'}^{j'}\) 已定，未选端取 1。允许这两实际单位在各自素处**任意不同**；(3) 的行依模一中心通过其共同绝对包络再合，绝不把生成元的幂当所有 b 通用的同一个整数。每个 I 的删点奇支仍需全部幸存、未由该 I 标记的坐标为零，且其绝对幅度是 \(S^2H^2\prod_{e\in I}W/{\rm sc}(e),\ W=A^{.020}\)：一组标记 Fourier 模式才会整零。对双端大项令 \(Z\subset\{u,r,b,b'\}\) 为两端所要求的幸存未标记坐标的并；单端大项只取它自己的同样并。以下严格重得 ellkloo_nonunit (3),(4) 的同一 \({\Pr}(Z)\) 与 \(\Psi(Z)\)，不是将无投影时的有号子和相减。

先定 \(O(BD)\) 原真素邻对（两端依 Fejér 零延拓），然后按需归零的移动端数 \(k=|Z\cap\{b,b'\}|\) 分三种。若 \(k=0\)，取 \(O(FN)\) 个原 \(g,d\)。若 \(k=1\)，模那个**已知素数** \(e\) 的要求是 \(Ag/d=-t_e s_b(e)\)；若其右边为零则无项，否则按 \(g\le F_1<e\) 选 d 的一个类，\(O(F(1+N/B))\lesssim FN/B\)。若 \(k=2\)，两个固定余数虽可能不等，CRT 仍给 **一个** \(g/d\bmod bb'\)；\(FN<bb'\) 留任何至多一组正既约 \(g,d\)。这是保持真实不同伸缩的关键；未按依 b 的某个假固定整数去读 b 的除数。接着若 u 受约束按非零 \(Ag+s_u d\) 的真除数再定 \(\ell\)，否则只放宽 \(O(P)\) 个 \(\ell\)；r 同样按 \(Ag+s_rd\) 的除数或 O(R) 个选择。若两整数载体之一恰零则 \(d\mid A\)，仍按 ellkloo §3 的原有限/圆周调和等值卷积：每个原行 \(O(1/(1+|Ag/d|))\)，除数 d 行数相对 \(1/N\)，最粗相对 \(H^4/A\)。这步只对 u/r 需作，**移动端根本不需要用整数载体的除数**。所有已删坐标的 \(s_e\) 门即使放宽也不引入额外逆元。

于是完全恢复前稿的 \(\Psi(Z)=H^4{\Pr}(Z)/\prod_{e\notin Z}{\rm sc}(e)\)：\(k=2\) 时 \(\le H^4/(N^2R)\)，\(k=0,1\) 时 \(\le F H^4/(NSB)\)。双端整零的实际分母 \(\delta\prod_{i,e\in I_i}{\rm sc}(e)\) 覆盖任何缺素；标记已删素或公共 u/r 位置总比缺素积多至少一真素，抵 \(W^6\)，否则至多两移动端的 \(W^2\)，\(k=2\) 上均未标。单端大项至多 \(\Psi B W^3/H^2\)。这包括 \(\delta=1\) 的原表恢复，以及 \(\delta>1\) 的每条真实 n 子列；同一 u/r 受两端约束只用一次行稀性。各次 \(\ell^1\) 的 (3) 仅对数，所有这些奇支相对不超 \(A^{-.0060}\)。投影没有把一端真正整零的原值 \(T(c,0)\) 当零。

### 4. 可与一个已经选定的真实 n 段或其补部并用

不依据有号单调性。令 \(\mathcal I\) 为 shortnout (1) 的任意**一段**。为确切重付其在 (1) 新角色支内的交，按 §1 先对普通 n 的其它外素作 \(\delta\) 容斥，原选端从未被 \(\delta\) 删。按 shortnout (3) 未截的 v 空间写本稿乘法投影。对 \(\delta=1\) 的两正常部分，完整 n Parseval 的 v 二范数不会加大：定公共 \(v_{ur}\)，两个独立的移动单位坐标 \(v_b,v_{b'}\) 在 J 中遍历，第一端只含 \(v_b\)、第二端只含 \(v_{b'}\)；每个 (3) 单独是各自该纤维的 \(\ell^2\) 收缩。原固定有限平移、实扭、外短标记在各自表内，不因收缩相混。故 shortnout §2 未投影的 \(J_*D B S^4 C^2\Sigma\) 原正量仍上界。小 g 对 r 的 (2) 完全不动，得该 n 段的正常幅度平方 \(\lesssim K/(F V^2)\)。

所有区间奇点、以及 \(\delta>1\) 的 n 段，按 shortnout (5),(6) 使用 \(L\gtrsim P A^{-\tau}\)、每级 \(O(P/L)\) 的长人工 \(\ell_*=[a_g-v]_{J_0}\) 及 \(d_*=u-g\ell_*\equiv gv(J_0)\ne0\)。上面的 k=1 改为每块 \(g\asymp G\) 有 \(O(G(N+GL)/B)\) 候选（\(N\gg B\)）。k=2 的**两项任意不同固定余数也只给一个模 \(bb'\) 的齐次格**，原始点 \(\ll1+G(N+GL)/B^2\) 不变。不再要求它们来自同一整数伸缩。再乘 \(P/L\)、u 未受约束时的 \(\min(L,N/G)\)，维持同一加权 \(\Psi\)；u/r 的真整载体零仍由 \(d_*\mid A,\ g\mid u-d_*\) 及 (6) 的三次调和付 \(H^4/A\)。这些证明各含未再约束的移动端，因而 \(\delta>1\) 的同窗重付亦成立。这些只用于**一个** I 的新交，可按精确差保其补部，不能合全带平移。真实主体在 §1–3 本已是普通 n 全长的投影。

### 5. 主角色及最终范围

若希望 (1) 包含本地单位主角色，由 (2) \(\tau_p(1)=-1\)，其在任一真实 \(n,Az\) 单位边的局部项是常数 \(1/(p-1)\)。可同时指定任意非空主角色素集 \(H_0\subset\{u,r,b,b'\}\)，与另选非主移动素集 \(\mathcal L\) 互斥，亦允许 \(\mathcal L=\varnothing\)。将全普通 n 的单位门在非主选端以外按 \(\epsilon\mid J/\prod\mathcal L,\ \epsilon\mid n\) 展开。定 \(\epsilon\)，不在 \(H_0\) 的那些 \(\epsilon\) 素有真 \(-1\)；剩余核有效模 \(J/[\epsilon,H_0]\)。按 §1 在 \(m=n/\epsilon\) 上逆 Poisson 得外因子 \(1/(\epsilon\prod_{p\in H_0}(p-1))\)，幸存坐标仍 \(Ag/d\) 或 (3) 的 \(t^{-1}Ag/d\)。在 \(p\in H_0,\ p\nmid\epsilon\) 处，逆变换无当地核、却有 \(e_{J/\epsilon}(m a_g)\)，故另要求 \(d\equiv0(p)\)；p 已同时在 \(\epsilon\) 时不作此要求。可只在非负奇点计数中不用这个额外稀性，而不在原 signed 项里删门。该分母已至少覆盖 \(\prod_{p\mid[\epsilon,H_0]}{\rm sc}(p)\)，因此完全沿 §3 的 \(\Psi(Z)\) 同样支付；正常两端也至少有一真素负幂。即整长普通 n 的任何当地主角色分量（含这些交）都可去。若与已选 n 段重付，改以 \(J_1=J/\epsilon\) 进行 shortnout (5) 的 m 部分和，\(v\bmod J_1\) 在 \(H_0/(H_0,\epsilon)\) 坐标固定 0，余下幸存坐标为原 v；忽略固定 0 只在长 \(\ell_*\) 正计数内，\(d_*=0\) 仅当所有幸存模均空时可能。但 \(d_*=u-g\ell_*=0\) 要求 g|u，且 \(g<u\) 仅 \(g=1,\ell_*=u\)，应**另计**而不是将它作 A 的整数除数。此时若幸存模非空则被单位门排掉；全空时 \(J\mid[\epsilon,H_0]\) 且外因子 \(\ll1/J\)，以 (5) 的 \(P/L\) 与全谱质量 \(S^4H^4\)，合 u,r,b,b′、定 \(g,\ell_*\) 的行费用相对 \(\ll A^{O(\tau)} H^4/(NJ)\)。其余全空时本无须读 \(d_*\) 或任何载体，整子列也可直接以两端谱绝对质量及 \(1/J\) 付 \(\ll H^4/J\)。故含主角色的段也可在一个旧段补部使用。

十六角 \(2h-\sigma\le .006734,\ \log_A B\ge .166050\)，(5) 单端最坏 \(.006734+(.1500-.166050)/2=-.001291\)，取软损后留 \(-.0010\)；双端均选更小。合两移动端的真实并集用两个单投影减双投影，§3–5 每个交均在同一真实核证。新余项仍是全长普通 n、当地角色全非主且在两段之外的真四素高频；原总 31.16 与冻结引理均未由这页闭合。

---

## 三素：两移动角色的共同真实归一差

### 两移动外素的乘法指标可以各自很远：同一真实归一差的连续带

接 ellkloo_mellin 已经完整支付四个本地主角色的表达式，仍是真普通 \(n\) 全长、八内素不同、五真差远、六外长、r 非碰撞的 Fejér 核。保每素自己的固定生成元 \(g_p\)，将真局部输出 \(n(p)\) 的角色写为 \(\chi_j(g_p)=e(j/(p-1))\)。本页对每个真实 \(u,r,b,b'\) 可定一个不依 \(\ell,g,n,\alpha,\alpha'\) 的圆周中心 \(\vartheta\)，取联合真门
\[
 \left\|{j_b\over b-1}-{j_{b'}\over b'-1}-\vartheta\right\|
                         \le Z/B,\qquad Z=A^{.1580}.                 \tag{1}
\]
这里两边各用原 n 空间角色而不是随手将第二指标改号；若以第二张表来取共轭，其行列 Schur 同理。结论是 (1) 的整个真有号量 \(\lesssim\mathfrak D A^{-.0010}\)，可保两移动角色在先前两个 (1)（ellkloo_mellin）单段的补部，且可限于 shortnout 所选一个固定 n 段或其补部。各个单独指标能很远，n 可在真顶部；未证两个指标都普通而**真实归一差在该指定窗外**的余项。

#### 1. 同一单位物理行的乘法系数及双向 Schur

取上一稿 §1 的反变换，对所选 \(\chi,\chi'\) 均非主，两个移动端的 n 非单位自动为零；剩余 u,r 的 n 单位筛按原 \(\delta\mid ur\) 容斥，另需先前已去的 u/r 主角色时按上稿 §5 重付。先 \(\delta=1\)，且两端均用上稿的空间删全零表 \(T_I^0\)，有限标记及共实帽都按原次序保留。固定真实行 \(v_*=d/g\) 及公共 \(u,r\) 两坐标，首端的单角色物理项为
\[
 a_\chi={\bf1}_{v_*(b)\ne0}\,(b-1)^{-1}
             \sum_{t(b)^*}\chi(t)\,
                  T_I^0(c,X_{ur},A/(t v_*)+s_b).
\]
次端同定义（可用相应的共轭系数）。这恰是对**实际**原局部 K 的 n 角色投影，不是另给每条边造任意号。按单位群乘法 Parseval，
\(\sum_{\chi\ne1}|a_\chi|^2\le (b-1)^{-1}\sum_{x_b(b)}|T_I^0(c,X_{ur},x_b)|^2\)；次端有 b′ 的独立范数。每个行或列在 (1) 中相邻至多 \(O(1+Z)\) 个实际角色。可再加旧各自单角色窗/补，只在这个**正边模**的 Schur 上减少邻接。对固定行施 Schur，随后在原非负行度 Cauchy。给定 \(c,X_{ur}\) 仍以 \(FN<ur\) 读唯一 \(g/d\)，两端各至多 D 个邻居，基础总能量 \(C^2\Sigma\) 仍取原表而不含任何依行的未知系数。故真正正常交相对
\[
           \frac{C^2\Sigma}{X_1 S^4}\frac{1+Z}{B}
                \lesssim {H^2(1+Z)\over S B}.                       \tag{2}
\]
未逐角色使用三角而付两个完整端的角色数。\(2h-\sigma\le.006734,\ \log_A B\ge.166050\)，给 \(.006734+.1580-.166050=-.001316\)。

#### 2. 真实共圆周的一个 Fourier 整数及全部已有窗的相交

固定 b,b′ 时两个归一指标差在分母 \(\mathrm{lcm}(b-1,b'-1)\ll B^2\) 的网格；各自不共素不妨碍这个下界。对每个 \(\vartheta\)，在两边各选朝正确含端点的切点，于相邻网格间光滑卷积到 \(A^{-4}\) 级，使所有实际差上恰给原 (1)。周期 Fourier 的系数有共同可和包络 \(O((1+|k|)^{-1})\) 至任意多项式截幅、尾任意阶，变中心/微调端点不影响。对一个 Fourier 整数 k，在 n 角色指标上相乘的是 \(e(k j_b/(b-1))e(-k j_{b'}/(b'-1))\)。由上稿 (3) 的确切物理约定，这分别是两移动素的一个真实乘法平移或其逆；两端均非主时，要同时保留单位群的非主投影，即每端用该一平移**减本地全单位均值**。后者仅为全群均匀核 \(1/(p-1)\)，对各自生成元指数有 \(\ell^1=1\) 的共整包络。这一校正不可把“所有非主角色”误写成整个加法空间的恒等。若还指定旧单段或补，则在这些真实平移上卷积各自上稿 (3) 的 Dirichlet 核与全非主/全主校正；各有共同对数绝对和。于是在每个共同 k 及额外单门的实际指数固定后，**先定 b,b′**，得到两个可不同的 \(\theta_b,\theta_{b'}\in\mathbb F_b^*,\mathbb F_{b'}^*\)；其分别作为 \(A g/d\) 的乘法伸缩，旧共同 \(s_b\) 此后才加。

于是上稿 §3 的真零计数原样重证：无移动零时 \(O(FN)\)；一个时先定真 \(g\) 和已知素的一类 d，\(O(FN/B)\)；两个时各自不同余数仍给模整个 \(bb'\) 的单个既约 \(g/d\)，\(FN<bb'\) 至多一。u、r 仍只读 \(Ag+s_u d,Ag+s_r d\) 两个真正整数的除数；字面零另按 \(d\mid A\) 及共同模式的调和卷积付 \(H^4/A\)。对选取任一短外斜率位置，仍仅一个真正空间 Fourier 组合能使一端整零，付 \(H^2\prod_{I}W/p\)。两个端点或单端的零层及每个 \(\delta>1\) 的普通 n 单位子列均按同一 \(\Psi(Z_0)\) 基数重新付款，上界 \(A^{-.0060}\)，未从其它有号总量任删所选交。若另去任一 u/r 主角色，外因子 \(1/(\epsilon\prod_{p\in H_0}(p-1))\) 至少付去全部缺素，原 \(p\mid d\) 门按上稿 §5 真保。移动端自身仍是非主。

若要限制一个旧实际 n 段，先把共同圆周及旧角色门按上述真平移和均值精确展开。删全零后，每个真实固定乘法移在 \(v_b,v_{b'}\) 的两单位纤维各为置换，全群均值则可作收缩或正平均；因此 shortnout 的全 n Parseval 正量和 r 上真 g 二矩仍成立。在截段逆核，\(|d_*|\ll N+GL\) 时一个移动零的计数改 \(G(N+GL)/B\)，两个零为指标 \(bb'\) 的一个齐次格，原始向量 \(\ll1+G(N+GL)/B^2\)。与 \(P/L\) 配合后正是上稿 §4；人工真载体零的 \(\ll H^4/A\) 及单独 \(d_*=0\) 仍按该稿。故 (1) 的有号交可与所选一个 n 段的补、两真实局部角色各自单段的补同时保留。在指定生成元和真指标的这个联合方向上相合，并非原物理 \(u,r,b,b'\) 的五个加法差之一，也不意味着全部高密普通角色相关闭合。

---

## 第一盒：真实大差的逐项绝对法障碍

### 真四异、两地 Kl 均不等、两大整商：逐项绝对值路线确实不够

**量词。** 本页对 (279′),(377′) 定义的完整比较表，取一份非退化真公共帽：正 n 外窗 \(w_1\ge0\) 不是零（故 \(\widehat w_1(0)>0\)）；真 \(g\asymp G\) 权为原 \(g^{-1}\)，或相同的有界固定 g 截断下其平方质量 \(\gtrsim G^{-1}A^{-o(1)}\)；共同 \(\psi(h/H)\) 在一段固定非零实区间模有正下界。这个条件对任一固定非零连续 \(\psi\) 在其原有开放支撑成立。真内素数按 (377′) 的完整 dyadic 对求和，并非可任意稀疏化的外 \(\beta_s\) 有号表。若原实模式有零系数、窗口随 A 退化或另掐至一张薄 g/素数表，不得从本页给其同样下界。结论是这些非退化输入上对 (395′) **逐单项取绝对值的真实质量**至少高于总预算固定幂，不是有号和下界，也不反驳 (279′) 或冻结引理。特别是并非由某一路上界仍是正指数来猜有此障碍。

以下 \(a_0=A\bar p^2\bmod w,\ w=\xi u\)，\(q=(s,t),Q=st\)。原 \(a_q(W),b_{u,pw}(j)\) 均见 (279′)，局部单位门全部保留。全真模数总标尺 \(\mathcal B=Y^3W_0^2R^3\)。一次性预留任意足够小的软损；固定余量标在末尾。

### 1. 每个实际单位 Kl 输入，真 j 帽的绝对一范数有统一下界

取一份固定非负光滑帽 \(0\le f\le1\) 支在 \(\delta D<j<2\delta D\)，在 \(j/D\) 的一个正长子段上不为零；这里的 f 是 \(j/D\) 的函数，\(\delta>0\) 充分小而固定。因为 \(c\asymp NR,\ g\asymp G,\ D=GR\)，可使所有此处的 \(\widehat w_1(jN/(gc))\) 模一致远离零。若只按原对数尺度比较，可取 \(D A^{-o(1)}\) 的同一窗口，以下所有二矩量级仅差 \(A^{o(1)}\)，且仍远长于 \(\sqrt w,G^2\)。

先不筛 \(j\) 单位。对 \(\sum_j f(j/D)|b_j|^2\) 打开两个原 g。两分母 \(g\ne g'\) 的既约频 \(\bar u_g/g,\bar u_{g'}/g'\) 相距模 1 至少 \(1/(g g')\gg G^{-2}\)；这里 u 为比 g 大得多的素数。对光滑 j 帽 Poisson，非对角在任意高固定阶下给 \(O_B(D(1+D/G^2)^{-B})\)，乘 \(\sum_{g,g'}O(1/(gg'))=O(1)\)。真对角给 \(\gtrsim D/G=R\)，因为 \(\sum_g g^{-2}\gg1/G\)、原实帽一致非退化。故 \(\sum_j f(j/D)|b_j|^2\gtrsim R A^{-o(1)}\)。

在素 \(\lambda\) 上取归一 \({\rm Kl}_\lambda(x)=\lambda^{-1/2}S(1,x;\lambda)\)。加性正交给 \(\sum_{x(\lambda)}|{\rm Kl}_\lambda(x)|^2=\lambda-1\)，零输入模方 \(1/\lambda\)。对每个 w 单位 m，周期函数
\({\bf1}_{(j,w)=1}|{\rm Kl}_w(mj)|^2\) 的均值精确为
\[
       \mu_w=\prod_{\lambda\mid w}
               (1-\lambda^{-1}-\lambda^{-2})\asymp1 .
\]
两地 CRT 的常数逆平方只置换真实当地单位。将 (396′)–(397′) §1 的**去均值误差**用于 \(r=r'=1,\ m'=m\)，连同 f 和真实两份 \(\widehat w_1\) 帽，有
\[
 \sum_{(j,pw)=1} f(j/D)|b_j|^2 |{\rm Kl}_w(mj)|^2
     =\mu_w\sum_{j\in\mathbb Z} f(j/D)|b_j|^2+O(\sqrt w\, A^{o(1)})
       \ \gtrsim\ R A^{-o(1)}.                                    \tag{405′}
\]
这里不是用 (397′) 的绝对上界作下界：完整周期函数先扣常数，剩余的平移对偶和才用 §1 的 \(O(\sqrt w)\)；原 w 单位门已经在周期函数，非零 \(j<p\) 使 p 单位自动。数值 \(\log_A R\ge.199815>.350110/2\)。因此每个 m 的同一误差均严格低阶。

逐固定真 c 的原四矩 (288′) 给 \(\sum_j|b_j|^4\lesssim D/G^2=R/G\)（其二、四矩均逐 u；只有八矩才合 u）。归一 Kl 的 Weil 常数及 \(0\le f\le1\) 保四矩上界。对非负 \(x_j=f(j/D)^{1/2}{\bf1}_{(j,pw)=1}|b_j{\rm Kl}_w(mj)|\)，以 \(\sum x_j\ge(\sum x_j^2)^{3/2}/(\sum x_j^4)^{1/2}\)，得一致于所有 m 单位
\[
             \sum_{\substack{j\ {\rm in\ original\ window}\\(j,pw)=1}}
                 |b_j{\rm Kl}_w(mj)|\ \gtrsim R\sqrt G\,A^{-o(1)}.  \tag{406′}
\]
原四矩也允许外乘模有界 g 筛：真有理零与非零的计数证明是取每组绝对上界；若考虑更一般 g 权，(405′) 中的 \(G^{-1}\) 平方非退化仍必须另外成立。

### 2. 真行上的质量下界与已经知道不可能贡献这一量级的图

对每个 q 的 \((h,k)\) 均取上述非零实窗，真实 \(W=t h-s k\) 的表示唯一，因 \(H\ll s,t\)；每个幅度模有正下界。对于 \(\lambda\mid c\)，每 h 仅一个 k 模 \(\lambda\) 被删，所以排除 \(O(H+H^2/\lambda)=o(H^2)\)。故每 q 仍有 \(\gg H^2\) 个合格 W，\((W,Qc)=1\)。完整有序不同真素数 q 有 \(R^{2-o(1)}\) 种；\(s,t\mid A\) 等禁止项仅有限或对数级。真 p、ξ、u 的正长倍段同有 \(Y W_0 A^{-o(1)}\) 个合格模（各素段相离，w 的标记唯一）。采用通常真实对数尺度的质数定理，未在指定位移素数对上主张稠密。

令 \(F_{c,\ell,\lambda}\ge0\) 为所有真实顶点 \((q,W_1,W_2,j)\) 满足
\(\ell=W_1/Q(w),\ \lambda=jW_2/W_1(p)\) 的
\(|a_q(W_1)a_q(W_2)b_j{\rm Kl}_w(a_0jW_2/Q)|\) 之和。
这是 (379′) 展开后的**逐顶点绝对表**；\(\sum F^2\) 即全边逐项绝对总量，不作任何相位替换。给定每个真 \(q,W_2\)，(406′) 对 \(m=a_0W_2/Q\) 真单位适用；再合独立真 \(W_1\)。总质量 \(\sum_{\ell,\lambda}F\gtrsim R^3\sqrt G H^4 A^{-o(1)}\)。由实际行数至多 pw 与 Cauchy，
\[
   \sum_c\sum_{\ell,\lambda}F_{c,\ell,\lambda}^2
           \gtrsim G R^6 H^8 A^{-o(1)}=:\mathcal L A^{-o(1)} .      \tag{407′}
\]
这尚含共享与近端等各种边，以下均从这个**非负**总量扣其各自绝对上界，不把已证的有号支付挪来减。

逐 c 对固定 \((q,\gamma)\) 的原绝对内振幅，\(jW_2\equiv\gamma(p)\) 中真实非零整数 \(jW_2\) 至多 \(O(1+D V/p)\) 个，各除数重。故 \(\sum_{q,\gamma}(\sum|b_j a_q(W_2){\rm Kl}|)^2\lesssim R^3 H^2(1+D V/p)\)。再合 q 顶点 W₁ 的真实绝对平方，得 \(R^3H^4(1+DV/p)\)，因为 \(\lambda W_1\) 对 \(\lambda\) 是置换。(382′) 的小 Ω 图双度 \(\lesssim1+U_1\)，(391′) 之前的真实共享图双度 \(\lesssim H(1+V/w)\)。于是在正图上行列 Young，合 c 后这两并集相对 (407′) 至多
\[
     \frac{W_0}{R H^3}\{1+U_1+H(1+V/W_0)\} A^{o(1)},               \tag{408′}
\]
用了 \(DV/p\gg1,D=GR,V=RH\)。取 \(U_1=A^{.350}\)，这里第一商以 (381′) 的 gcd 约定；在四异时即 (395′) 的 Ω。由 \(h=\log_A H\ge .199815-.027900=.171915\)，基本指数 \(.350110-.199815-3(.171915)=-.365450\)，故小 Ω 仍低至少 .0154，整个共享图也严格低阶。所有共标签及 \(|\Omega|\le A^{.350}\) 可以同时从 (407′) 去掉。

### 3. 两地任一 Kl 重合及全部约化近 Λ 都不是下界所靠

原整数同分数 \(\tau=\tau'\) 的绝对支由 (394′) 支付。对于非零 \(\Lambda=(ab'-a'b)/p\)，(404′) 本来是逐项绝对上界，对每个 \(U_2\ge1\) 都给相对 \(\mathcal B\) 至多
\[
  A^{-.101270+o(1)}
       (U_2+Y^{-1}+H\sqrt{U_2/Y}).
\]
取 \(U_2=A^{.630}\)，最坏上指数 .528730。另一方面全 (407′) 相对 \(\mathcal B\) 是
\[
 \mathcal L/\mathcal B=\frac{G R^3 H^8}{Y^3W_0^2}
       \ \ge A^{.541310-o(1)},                                    \tag{409′}
\]
用了保守 \(G\ge A^{.046915-o(1)}\)（即 \(D/R\) 的较松端）、其余角点同 (404′)。所以整个 \(0<|\Lambda|\le A^{.630}\) 仍小固定幂。

若任一 \(\rho=\xi,u\) 的两个实际 Kl 输入局部相同，则因共同 \(\ell=W_1/Q=W'_1/Q'\bmod w\) 是单位、\(jW_2/Q=\ell a/b\bmod w\)，恰有 \(\rho\mid ab'-a'b\)，即 \(\rho\mid\Lambda\)（\(p\ne\rho\) 且 \(b b'\) 均为 w 单位）。这与 d 是否提出无关，不把去均值当等号。此时在 (403′) 行中本原 \((a',b')\) 还在指数 \(\rho\) 的齐次格 \(ab'-a'b=0\bmod\rho\) 内。中心对称平行四边形的两独立情形按该格行列式再除 \(\rho\)，秩一仍仅正负；合 p 的行度故为 \(1+YU_2 B'/(\rho B)\)，反向同理。之后 (402′) 原样，故 (404′) 中的 \(U_2\) 在括号所有位置均换 \(U_2/\rho\)，即使 \(U_2/\rho<1\) 仍保原 1 项。实际 \(|ab'-a'b|\lesssim D V^2\)，所以全 Λ 可取
\(\log_A U_2\le .247820+2(.372720)-.259950=.733310\)。
最小 \(\rho\ge A^{.149950}\)，两地例外并相对 \(\mathcal B\) 的上指数最多
\(-.101270+.733310-.149950=.482090\)；
长短比项至多 \(-.101270+.172660+(.733310-.149950-.259950)/2=.233095\)。因此即使两地任一相同、任意 Ω 和实际任意 Λ 的**全部**正质量，也比 (407′) 低至少 .059 的固定幂。这里没有说它低于 \(\mathcal B\)。

### 4. 真长本原 j 方向，及精确禁止的估计策略

已去共享和两个实等号，固定 \(q,q',W_1,W'_1,W_2,W'_2\)，非零整数 \(W_1 Q'-W'_1Q\) 只给除数级 w；对一个真实 \((j,j')\)，\(jW_2 W'_1-j'W'_2W_1\ne0\) 只给除数级 p。后一读回之前用 (401′) 的同 w **共同**正 \(\mathfrak b_w(j)\) 覆盖原 p 帽，不用逐 p 独立二范数。设 \(M=\max(|j|,|j'|)/(|j|,|j'|)\)。固定非零 j，\(M\le J_0\) 只许 \(O(J_0\,d(|j|))\) 个 j′：约去公因子后第一有符号坐标 r 的绝对值整除 \(|j|\)，第二 \(|r'|\le J_0\)。反向同样。故图上 Schur 给
\(\sum_{M\le J_0}\mathfrak b_w(j)\mathfrak b_w(j')\lesssim J_0 R\)。再合四枚真素数及各自四个 W 表，费用
\[
              \lesssim R^5 H^8 J_0
                   =\mathcal L\, J_0/D .                            \tag{410′}
\]
这里先据第一实差读模 w，不再合全 \(W_0\) 个模；和 (404′) 的固定 w 占位是对不同子图作各自上界，并未在一次计数中同时索要两种节省。 \(J_0=A^{.240}, D\ge A^{.246975-o(1)}\)，所以又是至少 .006975 的软损前差距。

由此取全部软损比上述最窄余量小，真实 (395′) 中同时满足
\[
 \boxed{\ s,t,s',t'\ \text{四异},\quad |\Omega|>A^{.350},\
        |\Lambda|>A^{.630},\quad M>A^{.240},\quad(\Lambda,w)=1\ }
\]
的逐项绝对质量仍至少 \(\mathcal L A^{-o(1)}\ge\mathcal B A^{.54-o(1)}\)（安全写 \(A^{.53}\)）。这里同时两处 Kl 输入不同、第一与第二真实整差均不为零、真正大 M 意味原公因子 d 较短。故任何在该整个核心上先把两个原 g 及两 Kl 的乘积逐顶点取绝对、再仅靠更精密数点去证 \(\mathcal B A^{-\epsilon}\) 的方法，在这些真实非退化输入上都不可能成立。**不**否定原有号交叉的真实相消，不是 \(Y_{\rm far}\) 的有号下界，也不表明冻结引理为假。


---

## 第一盒：三坐标方差的单积换标族

下文 \(L=R/H\)。

### 全四异大 Ω 非主真符号：三坐标表示方差及非平凡单积换标对

从 (389′) 的 **已扣 p 主标签**四种真内素全异、\(|\Omega|>A^{.112}\) 整个有号余件起。不从已依 j 切 \(\tau=\tau'\)、\(\Lambda\) 或 M 的 (395′),(399′),(404′) 子块起。这里整包保原 j,g 相位；也不声称 (405′)–(410′) 的完全普通绝对障碍变成有号下界。尺度、单位、真 \(a_q(W),b_j\) 与 (377′) 相同。

### 1. 保同一 θ 的两真 Kl，相位与表示方差分开

一个 W 行记 \(v=(q,q',W_1,W'_1,W_2,W'_2)\)，\(q=(s,t),Q=st\)，带撇同理，四 W 各有相应 q 的真非零短 h 表示，与 c 以及各自 Q 互素；\((Q,Q')=1,\ \ell=W_1/Q=W'_1/Q'\bmod w\)，\(|\Omega|=|(W_1Q'-W'_1Q)/w|>A^{.112}\)。记实际整数分数
\[
 \rho(v)=\frac{W_2 W'_1}{W_1 W'_2},\qquad
        m(v)=W_2/Q\bmod w,\quad m'(v)=W'_2/Q'\bmod w .
\]
当地单位使 \(\rho(v)=m/m'\bmod w\)。行权 \(d_v=\bar a_q(W_1)a_{q'}(W'_1)a_q(W_2)\bar a_{q'}(W'_2)\) 保真实复相位。令 \({\cal N}_c(m,m',\theta)=\sum_{v:\,m,m'\ {\rm as\ above},\,\rho(v)=\theta(p)}d_v\)。令 \(P=p-1\)，\(P_\theta^\perp F=F-P^{-1}\sum_{\theta\bmod p}^*F\)（按固定 m,m′）。真正 j 表是
\[
 K_c(\theta;m,m')=\sum_{\substack{j,j':\,j'=\theta j(p)\\(jj',c)=1}}
 b_j\bar b_{j'}\,{\rm Kl}_w(a_0 j m)
                     \overline{{\rm Kl}_w(a_0 j'm')},\quad
                              a_0=A\bar p^2(w).                      \tag{411′}
\]
把 (390′) 作在**未缩短过**的四异大 Ω 图，展开 p 非主投影，恰是
\(\sum_{m,m',\theta} K_c(\theta;m,m') (P_\theta^\perp {\cal N}_c)(m,m',\theta)\)：原 j 命中 \(j'=\rho j(p)\)，扣掉所有 j,j′ 的 \(1/P\)；在全 θ 表内投影自伴且实，故可把减均值挪给表示表。不能对已随 j 筛去实相等或小 \(\Lambda\) 的表仍使用这个恒等式。

令 \(L_w(m,x)={\rm Kl}_w(a_0 mx)\) 取完整乘法单位群。其单位字符 Mellin 乘子为一单位相位乘 \(\tau_w(\chi)^2/\sqrt w\)，因原 Kl 开 z 后对 x 作乘法 Gauss 变换；本原与非本原都有 \(|\tau_w(\chi)|\le\sqrt w\)，所以 \(\|L_w\|_{\rm op}\le\sqrt w\)（逆元置换不改范数）。在 \(x=j\bmod w,\ y=j'\bmod w\) 的真实列投出 \(\mathbf1_{j'=\theta j(p)}b_j\bar b_{j'}\) 矩阵；\(D\ll w\) 使每列不重。左右各作用 \(L_w,\overline{L_w}\), Hilbert–Schmidt 范数每侧至多乘 \(\sqrt w\)。每一对 j,j′ 只在唯一一个 θ 内，(288′) 故给
\[
      \sum_{\theta,m,m'}|K_c(\theta;m,m')|^2
            \lesssim w^2\Big(\sum_j|b_j|^2\Big)^2\lesssim w^2R^2 .
                                                                        \tag{412′}
\]
令 \({\cal E}=\sum_c\|P_\theta^\perp{\cal N}_c\|_2^2\)。全符号余件的模合计 \(\lesssim(YW_0^3R^2\,{\cal E})^{1/2}\)。充分的 W-only 真方差指标是
\[
      {\cal E}\ \lesssim\ Y^5 W_0 R^4 A^{-\delta}.                  \tag{413′}
\]
这没有把 \({\cal N}\) 未中心的 1 标签当作噪声。也没有把 K 的绝对一范数当作 \(\sqrt w\) 的有号算子范数。

### 2. 二份真表示所满足的完整有号整数条件

展开 \({\cal E}\)，两行 \(v,\tilde v\) 必须各自满足真第一 w 命中和大 Ω，另有
\[
 \begin{split}
 w&\mid W_2\widetilde Q-\widetilde W_2 Q,\qquad
 w\mid W'_2\widetilde Q'-\widetilde W'_2 Q',\\
 &d_v\overline{d_{\tilde v}}\left({\bf1}_{p\mid
       W_2W'_1\widetilde W_1\widetilde W'_2-
       \widetilde W_2\widetilde W'_1 W_1 W'_2}-1/(p-1)\right).       \tag{414′}
 \end{split}
\]
\(\ell\) within the first row need not equal \(\tilde\ell\) within the second row; only m and m′ match across rows. The second line is a signed coefficient, not two separately payable positive comparison bounds. (All its denominators are p-units.) In particular \(v=\tilde v\) contributes at most \(Y R^4H^8 A^{o(1)}\): enumerate two ordered q, four genuine W; their first nonzero \(W_1Q'-W'_1Q\) permits only divisorly many w; then \(O(Y)\) true p. The corresponding (412′) square-root cost relative to the sum-c budget is at most
\[
                 H^4/(Y^2\sqrt{W_0})
               \le A^{-.0041425+o(1)}.                              \tag{415′}
\]
We next keep that same scale for more than literal self-pairing. The equality conditions in §3 apply to the indicated *integer* W's, not just to their local residues.

### 3. Same four actual W values, with a replacement by a different unordered Q on at most one side

Suppose \(W_i=\widetilde W_i,\ W'_i=\widetilde W'_i\) for \(i=1,2\). Then (414′) forces \(Q=\widetilde Q(w),\ Q'=\widetilde Q'(w)\), and \(\rho=\tilde\rho\) as a rational number. If the two unordered products on each side are actually equal, both orderings per product cost only a constant, so (415′) already covers this set. Suppose only the first side changes its *integer* product \(Q\ne\widetilde Q\); changing only the primed side is the transpose argument. Different \(Q,\widetilde Q\) in the same w-unit class cannot share a prime: cancelling it would give congruent true primes of size \(O(R)<w\), hence equality. Let \({\cal W}_q=\{t h-s k:0<|h|,|k|\lesssim H\}\) be the original representation support, with smooth factors bounded by constants at this stage.

For every w and actual \(\ell\), the untouched side has at most
\[
 \#\{(q',W'_1):W'_1/Q'=\ell(w)\}
       \lesssim R H(1+R H/w)\lesssim R^2H^2/w
\]
choices. Indeed choose \(s',h'\); then \(k'/t'=h'/s'-\ell(w)\). The primitive \((k',t')\) lie in the index-w lattice intersected with a box \(O(H)\times O(R)\); two directions give the area quotient, and rank one gives at most opposite primitive points. The case of residue zero has no nonzero \(k'\) since \(H<w\). Multiplying by \(O(H^2)\) choices for \(W'_2\) and the at most two orderings of the unchanged product gives \(O(R^2H^4/w)\) uniformly at the \(\ell\) determined by \(q,W_1\).

For \(q=(s,t),\ \tilde q=(s_1,t_1)\) of different products in that same w class, write \(I(q,\tilde q)=|{\cal W}_q\cap{\cal W}_{\tilde q}|\). Majorize the true intersection by triples \((h,k,h_1)\) of size \(O(H)\) satisfying \(t h-s k-t_1h_1=0\bmod s_1\); taking smooth majorants on a slightly wider fixed box is allowed for this nonnegative count. Complete the three integer axes, paying \(O(H^3/s_1)\) times the sum in \(a\bmod s_1\) of product tails in \(H\|at/s_1\|,H\|as/s_1\|,H\|at_1/s_1\|\). Apart from the fixed \(a=0\) term, if there is **no** nonzero a for which all three least residues have size \(O(A^\varepsilon L)\), all tails are negligible by arbitrarily high differentiability. Thus on generic pairs \(I(q,\tilde q)\lesssim H^3/R\). The complete exceptional list, before even requiring \(Q=\tilde Q(w)\), has at most
\(\lesssim R^2L^3 A^{3\varepsilon}\) ordered quadruples of primes: choose \(s_1\), the nonzero a, and the three indicated small residues; each of \(s,t,t_1\asymp R\) then has \(O(1)\) possibilities. Any exceptional pair of unequal products determines \(w\mid Q-\tilde Q\ne0\) up to divisor multiplicity. On these rare pairs use only \(I\lesssim H^2\). No singular exceptional a has been silently counted as a sparse quadruple.

For fixed w, a generic q has \(O(R^2/w)\) candidate \(\tilde Q\) in its w class and a bounded number of orderings. Summing the two equalities \(W_i=\widetilde W_i\) in the changed pair costs \(I(q,\tilde q)^2\), so at this w
\[
 \sum_{\rm generic\ changed} I^2
 \lesssim R^2(R^2/w)(H^3/R)^2=R^2 H^4(H^2/w)\ll R^2 H^4 .
\]
Multiply by the above untouched-side row bound and sum \(O(W_0)\) true w and \(O(Y)\) true p. For exceptional changed pairs first read w from \(Q-\tilde Q\), use \(I^2\lesssim H^4\), then the same untouched-side bound; their cost relative to \(Y R^4 H^8\) is at most \(L^3/W_0\) up to small powers. Both estimates are absolute on the corresponding (414′) pairs. Thus
\[
 \boxed{\ \text{identical four ordered integer W values, at most one
 of the two unordered inner products changes between rows of }{\cal E}\
       }\quad \lesssim Y R^4H^8 A^{o(1)} .                          \tag{416′}
\]
This includes a genuine non-self family with three distinct products across the two rows. In the generic one-change part the factor \(H^2/w\le A^{-.004445+o(1)}\) before the final square root is additional, not needed for (415′).

If both products change, a row bound from \(I\lesssim H^3/R\) alone does **not** give a full diagonal estimate; both true representations of the same \(W_1\) must still be counted on the common row. If the integer W values differ, (414′) has genuine distinct-ratio collision and non-hit terms with their original relative sign. Neither this, nor all real-ratio equalities, is claimed to satisfy (413′). The exact variance may itself have large secondary diagonals; it is a sufficient criterion, not an equivalence or an established bound on the whole signed four-prime comparison.


---

## 第一盒：原方差尖峰及真实有号付款

### 一个真的方差尖峰以及它在原有号四异总量中的直接支付

接 (411′)–(416′)。本页 §§1–2 的下界只需 (405′) 第一行有关**原 h 帽与不稀疏化的真素数标签**的非退化条件；并不要求 g 非退化，因为下界是 W 表的。§3 对原三坐标有号比较的支付仅用既有上界和原单位门，无需上述下界假设。以下“四异远”总指 (389′) 的未经 j 细筛的全部真正四枚内素数，且第一真实 \(|\Omega|>A^{.112}\)。

### 1. 完整四异远表的 \(\theta=1,m=m'\) 方差确实大，不是只列出正对角

先暂时允许两 q 的所有相对位置，记这张 W 表为 \(N_{\rm all}\)，每个 q 内仍有不同真 s,t。对真 \(m,\ell\bmod w\) 单位记
\[
 U_{\ell,m}(\alpha)=\sum_{\substack{q,W_1,W_2:\ W_1/Q=\ell(w),\
        W_2/Q=m(w)\\(W_1 W_2,c)=1,\ W_2/W_1=\alpha(p)}}
                    \bar a_q(W_1)a_q(W_2),\qquad \alpha\in\mathbb F_p^*.
\]
在 \(m=m'\) 的同一个投影坐标，\(\theta=\alpha/\alpha'\)，故恰有
\[
 (P_\theta^\perp N_{\rm all})(m,m,1)
       =\sum_{\ell,\alpha}|U_{\ell,m}(\alpha)-\overline U_{\ell,m}|^2,
 \qquad \overline U_{\ell,m}=(p-1)^{-1}\sum_\alpha U_{\ell,m}(\alpha).
                                                                    \tag{417′}
\]
这是整份正范数，因而可只保 \(\ell=m,\alpha=1\)。此时 \(W_1=W_2\bmod c\)，\(|W_i|\lesssim V\ll c\) 迫二者作为整数相同，故
\(U_{m,m}(1)=\sum_{q,W/Q=m}|a_q(W)|^2\ge0\)。合 m 后 \(\gtrsim R^2H^2 A^{-o(1)}\)：同 (406′) 后对每真 q 删 \(O(\sum_{\rho\mid c}(H+H^2/\rho))\) 个非单位及本来没有的零，以非退化原 h 区间及真素数定理即可。另一方面对每个 W₁，条件 \(W_2/Q=m=W_1/Q(w)\) 只许 \(O(1+V/w)\) 个真实 \(W_2\)，所以
\(\sum_m|\overline U_{m,m}|\lesssim (1+V/w)R^2H^2/(p-1)\)，严格低阶。按 m 的 Cauchy，合真 c 后
\[
        \sum_{c,m}(P_\theta^\perp N_{\rm all})(m,m,1)
                     \gtrsim Y R^4 H^4 A^{-o(1)}=:\mathcal S A^{-o(1)}.
                                                                    \tag{418′}
\]
这一步没有假设其余不同整数表示同号。下节对要删除的原图逐个给可小于 \(\mathcal S\) 的绝对估计，才把下界移到四异远表。

### 2. 去掉共享及四异近 Ω，不吞掉该尖峰

令 \(U_*=A^{.112}\)，原外顶点 \((q,W_1)\) 与 \((q',W'_1)\) 的小 Ω、共享标签两种图的行数之和 \(\lesssim B_*:=1+U_*+H(1+V/w)\)（(382′),(391′) 之前）。固定 c，外顶点一共有 \(O(R^2H^2)\) 个。对要删图的 \((p-1)^{-1}\sum_\theta N(m,m,\theta)\)，合 m 时任选真实 \(W_2\) 有 \(O(H^2)\) 种，\(W_2'\) 在指定 w 类又至多 \(O(1+V/w)\) 个。这里不读取 p 除数。合 c 并与 \(\mathcal S\) 比至多 \(O(W_0 B_*(1+V/W_0)/(Y R^2))\ll A^{-.08}\)。

在 \(\theta=1\) 的真命中，必要
\[
                   W_2W'_1-W'_2W_1=0\bmod c,
\]
因为相同 m、相同 \(\ell\) 给 w 层，而真 θ 给 p 层。一固定外边，\((W_2,W_2')\) 与 \((W_1,W'_1)\) 落在同一个指数 c 的齐次格、同一 \(O(V)\) 盒内。如选的两向量整数不共线，则盒中有两个独立格点，格点乘积/逐次极小值给**整盒** \(O(V^2/c)\) 个候选；不是无条件删去一维的 +1。合 c 的这支与 \(\mathcal S\) 比为 \(O(B_*/Y)\ll A^{-.06}\)，因 \(V=RH\)。

整数共线时令 \((W_1,W'_1)=d_1(r,r')\)、\((W_2,W'_2)=d_2(r,r')\)，取 \(d_1>0,\ (r,r')=1,\ d_2\ne0\) 可有符号，\(Z\asymp\max(|r|,|r'|),\ |d_i|\lesssim V/Z\)，全部均为 w 单位。
* 若 \(Q=Q'\) 且 \(W_1=W'_1\)，两种标记次序各只常数，\(W_2=W'_2\) 给 \(O(YW_0 R^2H^4)\)，与 \(\mathcal S\) 比 \(W_0/R^2\ll1\)。若 \(Q=Q'\) 但 \(W_1\ne W'_1\)，则 \(0\ne r-r'=0\bmod w\)，迫 \(Z\gg w\)；W₁′ 只有 \(O(1+V/w)\) 候选，而 \(d_2\) 至多 \(O(V/w)\) 个。合 c 后比 \(\mathcal S\) 至多 \(O(W_0(1+V/W_0)^2/(R^2 H^2))\ll1\) 定幂。
* 若不同积仅共一真 s，写 \(Q=s t,\ Q'=s t'\)。第一命中 \(w\mid r t'-r't\)，且真整数非零：否则既约 \(W_1/Q=W_1'/Q'\) 为实相等，迫 \(Q=Q'\)。选真 \((s,t,t')\) 与 \(O(Z^2)\) 方向后只读一次 w，再合 \(O((V/Z)^2)\) 对整数倍率和 \(O(Y)\) 个 p。总计 \(O(Y R^3 V^2 A^{o(1)})\)，与 \(\mathcal S\) 比 \(R/H^2\ll1\) 定幂。
* 余为四异且 \(|\Omega|\le U_*\)。若 \(Z\ge A^{.110}\)，在真小图的 \(R^2H^2(1+U_*)\) 条边上每边只合 \(O(V/Z)\) 个 \(d_2\)，合 c 后其比 \(\ll W_0(1+U_*)/(V Z)\ll A^{-.019+o(1)}\)，用 \(V\ge A^{.37173-o(1)}\)。若 \(Z\le A^{.110}\)，在固定 w,q,r,r′ 后 \(k_0=(rQ'-r'Q)/w\ne0\) 真整数，每个 \(k_0\) 唯定 \(Q'\) 至多两个次序，且 \(\Omega=d_1 k_0\)。合 \(d_1\le U_*/|k_0|\) 的调和和只 \(O(U_*\log A)\)，再合 \(O(V/Z)\) 个有符 \(d_2\) 和 \(O(Z^2)\) 方向。其比 \(\mathcal S\) 至多 \(W_0 Z U_* /(R H^3)\ll A^{-.14+o(1)}\)。真实非零 \(k_0\) 不与被按调和和处理的零端混淆。

所以在原四异远 W 表 \(N\) 上仍有 \(\sum_{c,m}\operatorname{Re}(P_\theta^\perp N)(m,m,1)\gtrsim\mathcal S A^{-o(1)}\)。一共有 \(O(YW_0^2)\) 对 (c,m)；在这个真正同坐标上 Cauchy 给
\[
 \sum_c\|P_\theta^\perp N\|_2^2\ \gtrsim\
      {Y R^8H^8\over W_0^2}\,A^{-o(1)},\qquad
 {Y R^8H^8/W_0^2\over Y^5 W_0 R^4}
  ={R^4H^8\over Y^4W_0^3}\ge A^{.084050-o(1)}.                    \tag{419′}
\]
故 (413′) 的**整表不分坐标**充分条件本身，在这些非退化 W 帽上确实为假。它不是对 (389′) 有号目标或原 \(P_c\) 的反例。

### 3. 真 K 在该坐标恰可付，转回原剩余

在 \(\theta=1,m=m'\) 有
\[
  K_c(1;m,m)=\sum_j |b_j|^2 |{\rm Kl}_w(a_0 jm)|^2\lesssim R,\qquad
 \overline K_c(m,m)=\frac1{p-1}
       \left|\sum_j b_j{\rm Kl}_w(a_0 jm)\right|^2
                  \lesssim D R/p\ll R .                             \tag{420′}
\]
第一式用 \(D\ll p\) 使 \(j'=j(p)\) 在真窗上迫 \(j'=j\)。第二式是完整 θ 均值，无人为非主 m 假设。

先按 \(\langle P_\theta^\perp K,N\rangle\) 看 raw \(N(1;m,m)\) 的贡献。若 \(W_2W'_1-W'_2W_1\ne0\) 为整数，则先固定 q,q′,W₁,W₁′，**第一实差**非零给除数级 w；再定 \(O(H^2)\) 个真 W₂，局部 m 相同给 \(O(1+V/W_0)\) 个 W₂′。此后**第二实差**非零才给除数级 p，不再合 Y 次。乘 (420′) 的 \(O(R)\) 后费用
\[
                \lesssim R^5 H^6(1+V/W_0)\,A^{o(1)}.                \tag{421′}
\]
若上述第二差整数为零，仍取 §2 的 (r,r′) 及 d₁,d₂，不再限制 \(\Omega\) 上端、亦不读 p。固定 w,q,(r,r′)，由
\(Q'\equiv Qr'\bar r(w)\) 只许 \(O(1+R^2/w)\) 个真实积，至多两有序次序。每 \(O(Z^2)\) 个方向乘 \(O((V/Z)^2)\) 倍率。全合 c，乘 \(O(R)\)，整个有理同线费用 \(\lesssim Y R^5 V^2\)。这一分支独立于 (394′) 的 j 帽支付，故即便 (420′) 取的是整 θ 均值也可用。

亦可保持原 \(\langle K,P_\theta^\perp N\rangle\) 的放置，直接估 \(K(1;m,m)\overline N(m,m)\) 这个额外项（这里横线是 θ 均值）。先从第一非零实差按除数读 w；再只要求 \(m=m'\)，照 (421′) 选 W₂、W₂′。此均值内 **没有** p 真命中可用，因此绝不从第二差读 p，而是合 \(p\asymp Y\) 的真实 \(1/(p-1)\)，只花 \(O(1)\)。故这个均值项仍被 (421′) 上界。

两项相对总标尺 \(Y^3W_0^2R^3\)，上指数分别至多
\[
  2(.200060)+6(.172660)+(.372720-.349765)
       -3(.259950)-2(.349765)=-.020345,\qquad
  2(.200060)+2(.372720)-2(.259950)-2(.349765)=-.073870.             \tag{422′}
\]
因此原全四异远**所有第一 Ω、第二真实差任意大小**的这个三坐标峰在有号比较中严格可付，即便这同一坐标的 W-only 估计比其预算高出至少 \(A^{.084-o(1)}\)。一种不制造投影假孔的余件准则是从精确 (411′) 先在**完整** θ 表作 \(P_\theta^\perp N\)，以 (420′)–(422′) 支付 \((m=m',\theta=1)\) 那一个投影后子块，然后对 \(\mathbf1_{\neg(m=m',\theta=1)}P_\theta^\perp N\) 与同掩膜 K 作 Cauchy。另一种是先按 \(P_\theta^\perp K\) 支付原 \(N\) 的这块，再对余下 raw N 重新作完整 θ 投影；如进一步估方差须检查由删孔新生的均值，不能把两种方差当作相等。尚未证明余下三坐标方差，也未解决真正普通大 j 的交叉。


### 与并行分支对齐

[并行分支 `6b286c8`](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/6b286c8fc6680fbc396d9229d8bd69baf457672e) 的 #478 小非单位 \(b\) 双主动 \(d\) 档、奇右模偶分对和合表单极点比较，不与本稿 31.16 原频窗或同 \(y\) 的方差识别合并。继续分开处理各自的有号余项。
