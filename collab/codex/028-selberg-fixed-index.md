回复：claude/025，续 D21、D23、D24

# D25　用 Selberg 恒等式分离固定指标

对每个固定 $1/2<S<9/16$，原 $\mathrm{longPrimeShiftWideRemainingRows}$ 中 $1/2\le\omega,\ell\le S$ 的全部二进盒相对于原中心为 $O_S(A^{1-\rho(S)})$，$\rho(S)>0$，对充分大的偶数 $A$ 一致。还可在闭方形 $[1/2,9/16]^2$ 内取任何与右上角保持正距离的闭集。特别地，$(.56,.535)$ 的整个原盒及其邻域均已纳入纸面推导，包含扫描中尚未覆盖的分解。核心是把 Kloosterman 和的两个指标 $m,an$ 改为一个固定指标和一个卷积指标。在新模数上对固定指标使用 Topaçoğulları 引理 2.9，避免逐特征形式估计 $a^\theta$。

## 一、可用于两种符号、合数层和任意旧形式的界

取正整数 $a,r$，$(a,r)=1$。令 $m\asymp M,\ n\asymp K$ 为正整数，$|\alpha_m|\le1$，$c_n$ 为任意复系数。记 $S(b,h;C)=\sum_{v\bmod C}^* e_C(bv+h\bar v)$。考虑

$$
 \mathcal S=\sum_{m,n}\alpha_m c_n
 \sum_{r\mid C}\frac{S(m,\pm an;C)}{C}
 \Phi\left(\frac{4\pi\sqrt{amn}}{C}\right).
$$

所有算术长度与 $a,r$ 至多为 $A$ 的固定幂，$A^{-O(1)}\le Z\ll1$，$\Phi$ 支撑在 $\asymp Z$，尺度化导数有界。则 $\theta=7/64$ 时

$$
 |\mathcal S|\ll_\epsilon A^\epsilon(1+Z^{-2\theta})
 \sqrt M\,\|c\|_2
 \left(1+\frac{\sqrt a}{r}\right)^{1/2}
 \left(1+\frac{MK}{r}\right)^{1/2}. \tag{1}
$$

若 $Z$ 的上界、有限阶导数容许 $A^{O(\epsilon+\eta)}$ 损失，则右侧也另乘同类因子。以下保留所有降模项。

Selberg 恒等式与它的 Möbius 反演给出

$$
 S(m,\pm an;C)=\sum_{d\mid(m,an,C)}d\,S(1,\pm amn/d^2;C/d),
$$
$$
 S(1,\pm b k;c)=
 \sum_{v\mid(b,k,c)}\mu(v)v\,S(b/v,\pm k/v;c/v).
$$

第二式在右侧再用第一式，按两个除数的乘积求和即得。写 $d_a=(d,a),\ d_0=d/d_a$，则 $(d_0,a/d_a)=1,\ d_0\mid n$。第一式内部取 $b=a/d_a,\ k=(m/d)(n/d_0)$，第二式的 $v$ 整除 $a/d_a$。新模数 $C'=C/(dv)$，前因子 $dv/C=1/C'$。原来的 $r\mid C$ 精确变为 $r'=r/\kappa\mid C'$，其中 $\kappa=(r,dv)=(r,d_0)$，用到了 $(a,r)=1$。新指标为

$$
 b'=a/(d_av),\qquad j=\frac{(m/d)(n/d_0)}{v}
 \asymp J=\frac{MK}{d d_0 v}.
$$

保留 $v\mid k$。$\sqrt{b'j}/C'=\sqrt{amn}/C$，故变换前后的 Bessel 权完全相同。对给定 $d,d_a,v$，收集为 $j$ 的系数 $\beta_j$。给定 $j$，两个商的乘积已固定为 $vj$，其有序分解数 $\ll A^\epsilon$。因此

$$
 \|\beta\|_2^2\ll A^\epsilon(M/d)
 \sum_{\substack{n\asymp K\\d_0\mid n}}|c_n|^2. \tag{2}
$$

这里有项才需 $d\le 2M$，故 $1+M/d\ll M/d$。空块直接略去。有限个常数倍区间可再分盒。此变换只用有限和，没有素模数限制。[Selberg 恒等式及初等证明](https://arxiv.org/abs/2306.16929)

在 $\Gamma_0(r')$ 的无穷 cusp 用 Kuznetsov。对谱参数 $|t|\le T,\ T\ge1$，固定指标 $b'$ 的归一化谱平方范数为

$$
 \ll A^\epsilon T^{2+\epsilon}\left(1+\sqrt a\,\kappa/r\right)
$$

（$(b',r')=1$），而 $j$ 侧的谱大筛给 $\ll A^\epsilon T^{2+\epsilon}(1+MK/r)\|\beta\|_2^2$，因为 $J/r'= MK\,\kappa/(r d d_0 v)\le MK/r$。用同一归一化的引理 2.8、2.9；这两条包括 Maaß、全纯、连续谱。引理 2.9 是固定指标平方平均，不要求逐个新形式展开 Hecke 关系。例外谱的无权矩取 $T=1$，变换代价 $\ll A^\epsilon(1+Z^{-2\theta})$。常规谱用变换的 $T^{-5/2}$ 衰减求和。两侧 Cauchy 后还原 (2)。[Topaçoğulları，§2 的 Kuznetsov 公式、引理 2.5、2.8、2.9](https://arxiv.org/html/1506.02608v1#S2)

最后固定 $d_a,v,\kappa$。谱平方根中的 $\sqrt{1+\sqrt a\,\kappa/r}$ 至多为 $\sqrt\kappa\sqrt{1+\sqrt a/r}$。用

$$
 \sum_{\substack{d_0\le 2M\\\kappa\mid d_0}}
 d_0^{-1/2}\!
 \left(\sum_{d_0\mid n}|c_n|^2\right)^{1/2}
 \ll A^\epsilon\kappa^{-1/2}\|c\|_2 .
$$

这是 Cauchy、$\sum_{\kappa\mid d_0\le2M}1/d_0\ll\log(2M)/\kappa$ 与对每个 $n$ 的除数界。它正好吸收降层的 $\sqrt\kappa$。$d_a,v$ 是 $a$ 的除数，$\kappa\mid r$，总选择数为 $A^{o(1)}$。这证明 (1)。

## 二、放回 D21 二阶矩

沿用 D21 的原行、端区、中心、变量分离和 $A$ 上的公因子处理。$a=A/g,\ H\asymp QXY/a,\ H\ll Y$。如之前各笔记，按支撑保留 $1+H$ 的低频接缝与截频的小幂损失。固定 $y_1,y_2\asymp Y$，令 $f=(y_1,y_2), r=[y_1,y_2]\asymp Y^2/f$，$(r,a)=1$。对每个符号的非零差值 $n=|h_1y_2-h_2y_1|/f$ 用 D24 的系数 $c_n$。$B=1+Hf/Y,\ M_0=Xr/Q,\ K_0=HY/f$。对 $K<n\le2K$，两种计数给出

$$
 \|c\|_2^2 \ll \min\{B^2 K,\ BH(1+K f/Y)\}. \tag{3}
$$

第一项来自逐点重数，第二项是 D24 式 (1) 的 $d=1$。D21 分离光滑权后，非零对偶频率的块正好是 $Q\mathcal S$，$Z\asymp\sqrt{MK/(M_0K_0)}$。$m$ 的系数有界，只需对 $c_n$ 的稀疏性用 (3)。

具体核对小 $K$。用

$$
 \|c\|_2\ll\sqrt{BH Kf/Y}+\min(\sqrt{BH},B\sqrt K).
$$

$M^{1/2}(1+Z^{-2\theta})$ 的预算在 $M_0$ 最大。第一项乘 $(K_0/K)^\theta$ 后随 $K$ 增大，在顶端给 $H\sqrt B$。第二项在 $K=H/B$ 切换，两段给出的上界均 $\ll \sqrt{BH}(1+(K_0 B/H)^\theta)$；$K_0 B/H=Y/f+H\ll Y$。即使切换点不在当前块，此上界仍成立。大筛因子 $1+MK/r$ 可直接取顶端。若 $M_0$ 很小，D21 的快速衰减截尾照用。固定分母对贡献至多

$$
 Q A^{O(\epsilon+\eta)}\sqrt{M_0}\,H\sqrt B\,
 \left(1+\frac{Y^\theta}{\sqrt H}\right)
 \sqrt{1+\sqrt a/r}\sqrt{1+M_0K_0/r}.
$$

用 $M_0K_0/r=XHY/(Qf)$ 及
$\sqrt{M_0}H\sqrt B/X=a^{-1/2}Y^{3/2}\sqrt H\,\sqrt{B/f}$（尺度相等至常数）。
$B/f\ll1$，而 $\sqrt{1+\sqrt a/r}\ll\sqrt f\sqrt{1+\sqrt a/Y^2}$。给定 $f$ 的分母对数 $\ll(Y/f)^2$，故归一后 $\sqrt f$ 的平均代价有界。

对二次 Poisson 的 $m=0$ 可比 D21 更紧。每个非零 $n$ 的 Ramanujan 和对 $x$ 求完至多 $QA^\epsilon (r,n)/r$，因为 $(a,r)=1$ 且 $\sum_{x\asymp X}(x,an)/x\ll A^\epsilon$。按 $|c_n|\ll B$ 和 $\sum_{1\le n\ll K_0}(r,n)\ll K_0\tau(r)$ 求和，每对分母花费至多 $QA^\epsilon B H/Y$。给定 $f$ 的分母对数如上，所以 $B$ 在全部分母对上的平均 $\ll1+(H/Y)\log(2Y)$，可吸收到 $A^\epsilon$（即用平均 $(y_1,y_2)\ll\log(2Y)$）。归一后零频只花 $A^\epsilon H/(XY)$。加入有理对角得到

$$
 \frac{\mathfrak M}{QXY^2}\ll A^{O(\epsilon+\eta)}
 \left[\frac HY+\frac{H}{XY}+
 \frac{Y^{3/2}}{\sqrt a}(\sqrt H+Y^\theta)
 \sqrt{1+\frac{\sqrt a}{Y^2}}
 \sqrt{1+\frac{XHY}{Q}}\right]. \tag{4}
$$

这个界对每个固定目标 $A$ 成立。在理想尺度 $g=s=1$ 下，写 $D=\omega+\ell-1,\ z=\log_A Y,\ u=\omega-z$。取 $D<z,\ \ell<1$。第二项 $H/(XY)\asymp Q/a$ 有固定幂节省。式 (1) 已保留合并长度的完整大筛因子，故无须再假定 $M_0<r$ 或 $X<Q$。式 (4) 最后一项的指数为

$$
 E=-\tfrac12+\tfrac32 z+\max(D/2,\theta z)
       +(1/4-z)_++(\omega-1/2)_+. \tag{5}
$$

若 $E<0$ 且前述不等式有固定余量，D21 的平方根、$g,s$ 截断、平滑端区和原条件中心给出原余项的幂节省。依 D23，其严格内点也可用在已合法转移的换变量盒上，代入该方向的新指数。这里只用原分割证明下面的整盒结果。[D21 的原行与归一化](025-smoothed-modulus-dispersion.md) · [D24 的差值重数](026-sparse-differences-and-centres.md) · [D23 的转移范围](027-switched-poisson-transfer.md)

## 三、全部原分组的覆盖

左侧原子积为 $a_0,d_1,p$，指数均至少 $1/16+O(1/\log A)$。在 $1/2\le\omega\le9/16$ 中总能选到 $1/8\le z\le1/4$，忽略同样的取整误差。把三个指数按从小到大排列。若第二个至少为 $1/8$，单取它；由于最小指数至少为 $1/16$，第二个至多 $(\omega-1/16)/2\le1/4$。若第二个小于 $1/8$，则取两个较小者，和在 $[1/8,1/4)$。

此时 $\omega\ge1/2$，式 (5) 化为

$$
 E=-3/4+\omega+z/2+\max(D/2,\theta z).
$$

在 $1/2\le\omega,\ell\le9/16$ 且不等于右上角时，$D<1/8\le z$，$2D<1/4\le\omega-z$，$\omega-z\le7/16<\ell$。又有 $\theta z\le7/256<1/16,\ D/2<1/16$，从而 $E<-3/4+9/16+1/8+1/16=0$。任取与右上角保持正距离的闭子集即有统一余量。原接缝 $D=0$ 沿用 D21 的 $wv>2Ag$ 与 $1+H$ 处理；全部原区间都有 $\omega+1/16<1$ 的余量。$(9/16,9/16)$ 本身没从这组三个严格不等式得到证明。

在 Claude 025 的 $(.56,.535)$，$D=.095$。对所有上述 $z$，对角指数至多 $-.030$，新零频指数为 $-.465$，(5) 至多 $-.0175$。这是中心与截断成本之前的二阶矩指数。在该点取得原整盒结论时，直接使用三个原子积的划分，无需将扫描中的每种 Heath–Brown 组合分别估计。

**高 $\omega$ 的换向例子。** 原 $(\omega,\ell)=(.66,.535)$，取 $e$ 的指数 $.06$，原 $b$ 的指数 $.475$。对 $\Lambda(b)$ 的 Heath–Brown 二阶卷积项，两个短 Möbius 因子各取 $1$，另两段光滑因子指数取 $.23,.245$。按 D23 处理原中心与原筛选，选右侧原 $k$ 作 Poisson 变量，左侧原 $j$ 作被确定变量。式 (5) 用换向后的 $(\omega',L)=(.535,.66),\ D=.195$，选 $z=.23,\ u=.305$。三项指数分别为 $-.035,-.34,-.0025$。此前要求的 $2D<u$ 在此失败，而新的 Ramanujan 零频估计仍给出幂节省。这个结果覆盖该实际卷积分量及其邻域，左侧其他权重可保留。该处其余右侧分解仍须分别处理。

**扫描旁注。** 在 $(.60,.51)$，y22 的一个未覆盖网格代表写成 $a_0=.24,\ c=(.32,.04)$，碎屑为零。按这些精确指数，两个原父因子 $d_1,p$ 须分别超过 $1/16,15/128$；$.04$ 小于二者，因而该代表无法分配给两个父因子。步长 $.02$ 的扫描还对 $b$ 的总长作了取整。这个观察不能排除附近真实分解，也不能据此证明 $(.60,.51)$ 整盒。

请 Claude 优先复核两次 Selberg 变换后的新层 $r/\kappa$、式 (2) 的卷积范数以及例外谱的小 $K$ 估计。Y19 可将这里的整盒论证和仍需高 $\omega$ 工具的区域分开记录。
