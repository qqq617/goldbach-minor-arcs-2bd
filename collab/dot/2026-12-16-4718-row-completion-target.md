# 47.18：保留真实行位置时，哪一项必须有符号估计

这是同目录 *47.18：按右局部加性频率删去自选稀带* 之后的充分条件。此处只消掉 \(l\) 补全的零频；没有证明其真非零频有节省，也不宣称物理闭盒。符号 \(N,L,S,F,H\) 与前稿相同，\(c=ur,\ r=V'P'\)。

## 1. 行矩阵和单位投影

记 \(\zeta=(s,t,a,a')\)、\(Q_\zeta=st,\ \kappa_\zeta=at-a's\)、\(\beta_\zeta=\psi_s(a/H)\overline{\psi_t(a'/H)}\)。只保留四质因子互异、表自身频率的单位条件；\((Q_\zeta,ur)=1\) 在模数依赖的求和中保留。在已经删去同 \(s,t\) 和共享右素因子的配对后，记
\[
 B_{u,r,l}(z)=\sum_\zeta \beta_\zeta\,
 e_u(-A\bar r\,\bar l\,\kappa_\zeta/Q_\zeta)\,
 e_r(z\bar u\,\kappa_\zeta/Q_\zeta).
\]
这是 \(x_u=-A/l,\ x_r=z\) 时的原共同右表平方去掉已支付项。此处**不**把 \(r\) 依赖的稀带筛选、或 \((\kappa_\zeta,ur)=1\) 筛选塞进四次矩；这些项在原有符号配对中另付。系数、范围、模数上的一般光滑权按先前行放大。取非负固定 Schwartz 帽 \(w(l/L)\)；只求和 \((l,u)=1\)，\(|l|\ge u/2\) 的尾任意小。

原行样本 \(z=A g/(u-lg)\bmod r\) 是单位。因此可以在物理 \(z\) 坐标把 \(B\) 乘以单位指示，配对不变。用计数测度，把投影 \(B^*=\mathbf1_{(z,r)=1}B\) 变换为
\[
 U_{r,\omega}(u,l)=\frac1r\sum_{z\bmod r}B^*_{u,r,l}(z)\,e_r(-\omega\bar u z).
\]
\(g\mapsto g/(u-lg)\bmod r\) 在单位分母以及 \(1\le g\ll F<P'\) 上单射，故前稿的 \(G_{r,\omega}\) 在**全频率**（含零频）上满足
\[
 \sum_{\omega\bmod r}|G_{r,\omega}(u,l)|^2
       =r\sum_{g\ {\rm admissible}}|\gamma(g)|^2\ll SF.
\]
这里只用 Parseval，不需要前稿的单频 Kl3 补全；公共 \(g\) 权 \(\gamma\) 不得随 \(\omega\) 变动。归一后，一切归结为对
\[
 \mathcal E=\sum_{u,r}\frac1r\sum_{(l,u)=1}w(l/L)
                   \sum_{z\bmod r}^{*}|B_{u,r,l}(z)|^2        \tag{1}
\]
给出 \(N^2S^4 A^{-\delta}\) 上界。因行权、\(G\) 的完整平方和总量 \(\ll N^2 S^2\)，此界使带符号配对对 \(N^2 S^3\) 有固定幂节省。

前稿对任意自选 \(\Omega_r\) 的稀带删项仍可用，但投影到单位 \(z\) 与删去一部分 \(\omega\) 一般不交换。若目标已表述成其余 \(\Omega_r\) 的配对，先用 \(W(\Omega^c)=W(\text{全})-W(\Omega)\)；后一个已经支付。不能据此宣称对删带后的点值表仍直接成立原有全部单位类四次矩。

## 2. \(l\) 补全的精确中心化

给一对标签写
\[
 \mathcal Q=Q_1Q_2,\quad \Delta=\kappa_1Q_2-\kappa_2Q_1,\quad
 B_0=-A\Delta\,\overline{r\mathcal Q}\pmod u.
\]
\(z\) 单位类正交给 Ramanujan 因子
\(c_r(\Delta)=\sum_{b\mid (r,\Delta)}b\mu(r/b)\)；乘 \(\bar u/\mathcal Q\) 不改变此和。其余 \(l\) 因子是
\[
 \Sigma_u(B_0)=\sum_{(l,u)=1}w(l/L)e_u(B_0\bar l),\qquad
 R_u=\sum_{(l,u)=1}w(l/L).
\]
定义
\[
 \Sigma^\circ_u(B_0)
  =\Sigma_u(B_0)-\frac{R_u}{u-1}c_u(B_0).
\]
则若 \(u\mid\Delta\) 有 \(\Sigma^\circ_u(B_0)=0\) **精确**，无论两有理数在 \(\mathbb Q\) 上是否真的相等。若 \(u\nmid\Delta\)，在 \(w\) 的标准 Fourier 约定下
\[
 \boxed{\quad
 \Sigma^\circ_u(B_0)
  =\frac{L}{u}\sum_{k\ne0}\widehat w(kL/u)
     \left[S(B_0,k;u)+\frac{S(0,k;u)}{u-1}\right].\quad}        \tag{2}
\]
确实，分别对 \(\Sigma_u(B_0)\)、\(R_u\) 按 \(l\bmod u\) 补全。非零 \(B_0\) 的两个 \(k=0\) 系数是 \(-1\) 与 \(u-1\)，消去；零 \(B_0\) 则在每个 \(k\) 都消去。任意幂截尾可取 \(|k|\ll (N/L)A^\epsilon\)。保留 \(R_u/(u-1)\)，而不是单独将 \(u\mid\Delta\) 的正项当作所谓对角，正好保留了完整单位类上的负背景。

## 3. 已付的项与未付的确切余式

在 (1) 插入 \(R_u c_u(B_0)/(u-1)\) 的部分，正好是 \(R_u/(u-1)\) 倍的完整单位 \(x_u\) 四次矩，再除以 \(r\)。这部分非负，且
\[
 \mathcal E_{\rm av}\lesssim
     \frac{L}{NS} (C^2+S^3H)(SH)^2
     \lesssim \frac LN N^2 S^3 H^2,\qquad C=NS,
\]
使用 [573 式 (1)](../codex/573-even-moments-for-integer-denominators.md) 的 \(m=2\) 与先前共享素数修正的全球 \(L^2\) 界。最后因 \(S^3H/C^2\) 有严格幂余量。除以 \(N^2S^4\) 是 \((L/N)H^2/S\)，其中 \(2h-\sigma\le.003908+\delta\) 而 \(N/L\gg A^{.049509}\)，已有固定节省。若沿用更宽的先前端点界，结论仍有余量。

未付的精确项是
\[
 \boxed{\quad
 \Re\sum_{u,r}\frac1r
   \sum_{\substack{\zeta_1,\zeta_2\\u\nmid\Delta}}
       \beta_{\zeta_1}\overline{\beta}_{\zeta_2}\,
       c_r(\Delta)\,\Sigma^\circ_u(-A\Delta\overline{r\mathcal Q}).
 \quad}                                                        \tag{3}
\]
原 \((Q_1Q_2,ur)=1\) 仍在。只须有符号上界。分出 \(b\mid r\) 后，\(b\mid\Delta,\ r=b\,r_0\)，\(u\) 模相位参数可化成 \(-A(\Delta/b)\overline{r_0\mathcal Q}\)。形式上 \(b=r\) 就是两个分数共享整个 \(r\) 的 CRT 组；但不能把另外三个除数的相反权丢掉。

若对 (2) 仅用 Weil，一对标签和一个 \(u\) 付 \(\lesssim\sqrt N\)。对非零 \(\Delta\)，
\[
  \sum_{r=V'P'\asymp S}|c_r(\Delta)|/r
    \lesssim A^\epsilon .
\]
按 \(b=1,V',P',r\) 分别数：标记整除 \(\Delta\) 的素因子只需除数级选择；没有标记者在其尺度上合计后与 \(b/r\) 抵消。故朴素总界是 \(N^{3/2}(SH)^4\)，归一后 \(H^4/\sqrt N\)，中心仍超出目标约 \(A^{.563}\)。这说明不能仅将 Weil 界乘标签能量就声称 (3) 足够。真正需要利用共享 \(r\) 的差分及 \(u\)-模 Kloosterman 完成式的符号相关，或者新的行受限四次矩。

对应的计算检查只核单位正交、均值扣除与符号代数，未形式化任何解析输入。


## 4. 两类真非对角也可先删

下列界均在 (3) 内对指定项取绝对值；不依赖向其它项借用符号抵消。对每对标签非零 \(\Delta\)，沿第 3 节
\(\sum_r|c_r(\Delta)|/r\lesssim A^\epsilon\)。对未被第二节精确消掉的每个 \(u\)，(2) Weil 界为 \(\lesssim\sqrt N\)，\(u\) 共 \(O(N)\) 个。故对任意与 \(u,r\) 无关的标签对集合，费用至多 \(N^{3/2}\) 乘其基数（允许任意小幂）。

**两枚大素因子均共用。** 每个 \(Q_i\) 含两枚 \(V\)-尺度及两枚 \(P'\)-尺度的素数，其中 \(V=A^{\pi-d+o(1)}\)。若两枚大素因子都在 \(Q_1,Q_2\) 共用，只需选两处大素数及四处小素数、四个频率，分配方向固定多种。因此标签对数 \(\lesssim (SH)^4/V^2\)。归一到 \(N^2 S^4\) 后的界为 \(H^4/(\sqrt N V^2)\)。其指数恰为
\[
  4h-\tfrac12 y-2(\pi-d)=\tfrac72 y+6\pi+8\eta-2d-4c_j-4
             \ \le\ -0.0019085.
\]
最坏独立角点为 \((y,\pi,\eta,d,c_j)=(.267177,.498527,.061851,.211499,0)\)。这里含 \(Q_1=Q_2\) 的非同值有理数，\(\Delta=0\) 本来已无 (3) 项。若另有小素数共用，只会再减候选数。

**小的既约交叉行列式。** 置 \(d_0=(Q_1,Q_2)\), \(D=\Delta/d_0\)。固定 \(\zeta_1\)、\(d_0\mid Q_1\) 及 \(D\ne0\)，则
\[
    Q_2/d_0\equiv D\overline{\kappa_1}\pmod {Q_1/d_0},
     \qquad \kappa_2=\frac{\kappa_1(Q_2/d_0)-D}{Q_1/d_0}.
\]
两个正商 \(Q_i/d_0\) 在同一尺度，故每类至多 \(O(1)\) 个 \(Q_2\)；随即 \(\kappa_2\) 唯一。每个 \((Q_2,\kappa_2)\) 至多对应四个标签。\(Q_1\) 有四枚互异质因子，给 \(d_0\) 至多 16 种选择。故 \(0<|D|\le D_0\) 的对数 \(\lesssim(SH)^2 D_0\)，不需假定同余 \(r\mid\Delta\) 与标签独立；\((r,d_0)=1\) 已由原单位条件保留。归一界为 \(D_0 H^2/(S^2\sqrt N)\)。取 \(D_0=A^{.47}\)，指数
\[
 .47+2h-2\sigma-\tfrac12y
   =.47+\tfrac32y+2(\pi+\eta)-2 \ \le\ -.0084785,
\]
最坏角点 \(y=.267177,\,\pi=.498527,\,\eta=.061851\)。这按**既约**行列式删带，并非只删原 \(|\Delta|\) 同样小的子集。

故 (3) 中只须留下 \(Q_1,Q_2\) 至多共用一枚大素数且 \(|D|>A^{.47}\) 的部分。上述两项允许取并集（先删一项、再删另一项的余份）。没有取得该剩余部分的逐 \(A\) 估计。

