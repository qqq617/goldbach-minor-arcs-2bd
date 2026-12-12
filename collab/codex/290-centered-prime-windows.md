# 素数 $e$ 的三个局部检验与更宽的覆盖区间

以下是 [288 第 4 节](288-full-window-roadmap.md) 三个难例的**条件推导**。前两窗改换右侧 $b$，不要求 $e$ 有非平凡除数。第三窗保留真素数 $b$ 并用跨层光滑短列矩。已用 Lean 核验全部分段的实数指数不等式。两次色散、谱估计和下述渐近界仍为书面推导。

## 1. 目标和解析依赖

沿用 $U=\lfloor A^{1/16}\rfloor,\ h=\lfloor A^{63/64}\rfloor,\ L=\log(2A)$。令 $a,p_1,p_2,p_3,b$ 为素数，$p_1<p_2<p_3,\ v=p_1p_2p_3,\ n=av$。保留 $h<n<A-h,\ v>U,\ p_3^2<v,\ (n,A)=(be,A)=1$。令 $e$ 为正整数。记

$$
 (\alpha,x,y,z,\pi,\eta)=\log_A(a,p_1,p_2,p_3,b,e),\quad
 w=y+z,\quad q=\pi+\eta,\quad
 D_m(n)=\mathbf1_{m\mid A-n}-\frac{\mathbf1_{(n,m)=1}}{\varphi(m)} .
$$

向量的对数按坐标取。基本范围为 $\alpha\in[.199,.201],\ \pi\in[.479,.481],\ \eta\in[.059,.061]$，$.134<x<y<z<.344$。在下表每行的六个中心各取上下 $10^{-4}$ 的**闭区间**，所得交集记为 $\mathcal B_i$。$p_3^2<v$ 和 $v>U$ 在三个闭窗自动成立。

| $i$ | $\alpha$ | $x$ | $y$ | $z$ | $\pi$ | $\eta$ | 额外输入 |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | .200 | .218 | .261 | .321 | .480 | .060 | 右侧替换和合数除数分组 |
| 2 | .200 | .202 | .269 | .329 | .480 | .060 | 同上 |
| 3 | .200 | .140 | .324 | .336 | .480 | .060 | 光滑短列的跨层矩 |

对任意仅依赖 $e$ 的 $|\lambda_e|\le1$，目标是在每个充分大的偶数 $A$ 上、对每个固定 $J>0$，证明

$$
 \boxed{\quad S^\circ(\mathcal B_i)=
 \sum_{\mathcal B_i}(\log v)(\log b)\lambda_e D_{be}(n)
 \ll_J AL^{-J}.\quad} \tag{1}
$$

取 $\lambda_e=\mu(e)\mathbf1_{e\ {\rm prime}}$ 即 288 的问题。后文允许在 $b$ 槽上用合数及额外权 $\gamma(b)$，记为 $S^\circ(\mathcal B_i;\gamma)$，此时基本定义中的 $b$ 改为正整数。原式的权是素数指标 $\mathcal P$。

依赖分三项，均未加入 Lean 的公理或假设中。

* **第一次方差。** 使用 [279 式 (2)–(9)](279-removing-the-shift-primes-before-completion.md) 的推导，下节重新核对扩大的尺度。需要的是对全部短素数子区间的一致方差界，不能直接用 279 式 (1) 的未减中心结论。
* **第二次方差。** 使用 [275](275-the-full-e-window-with-two-right-primes.md) 和 [276 式 (2)–(4)](276-using-composite-divisors-of-the-right-variable.md) 中先减单位中心、尚未恢复 $e$ 窗时的估计。两次方差共用 [moments/001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱四阶矩推导。
* **第三窗单独处理。** 使用 [shift_gram/013 式 (6)–(12)](shift_gram/013-all-log-prime-reduction.md) 的两次平方与 [moments/011 式 (1)](moments/011-smooth-indices-at-arbitrary-levels.md) 的跨层混合矩。后者在该文依赖 [010 式 (16)](moments/010-a-second-level-switch-without-subconvexity.md)。这里只作条件引用。

## 2. 先换 $b$，保留两个中心

取 $f\in[.1375,.139]$，$F=\lfloor A^f\rfloor$，$z_0=\exp(L/(\log(2L))^2)$。在整个所选窗上要求

$$
                 \eta+f+.0004\le\alpha. \tag{2}
$$

前两窗取 $f=.139$。令
$$
 C_F(b)=M_F(b)\mathbf1_{\{b\ {\rm composite,\ squarefree},\
          P^-(b)>z_0,\ P^+(b)<b/F\}}.
$$
从 [270 的右侧替换](270-the-common-modulus-and-the-right-prime.md) 保留到减中心那一步，可导出

$$
    S^\circ(\mathcal B_i;\mathcal P)+S^\circ(\mathcal B_i;C_F)
            \ll_J A L^{-J}. \tag{3}
$$

具体先处理权 $\mathbf1_{P^-(b)>z_0}M_F(b)$。将粗糙条件按 $\omega(\sigma)<k_0=\lceil C\log(2L)\rceil$ 截断容斥，其中 $\sigma\mid b$ 只含 $\le z_0$ 的素因子，故 $\sigma\le A^{o(1)}$。再展开 $d_0\mid b,\ d_0\le F$。记 $s_0=[d_0,\sigma]$，$t=\log_A s_0\le f+o(1)$。写
$$
 n=am,\quad b=s_0 k,\quad l=e s_0,\qquad
 a\asymp N,\ m\asymp M,\ l\asymp P,\ k\asymp K .
$$
在 $\min(n,A-n)\ge A/L^{C_0}$ 的中央部分有 $MN\asymp_{\log}A$。这里及以下 $\asymp_{\log}$ 允许上下相差固定对数幂。$l$ 列收下 $\lambda_e$ 和 $d_0,\sigma$ 的全部分解权，固定 $l$ 至多有 $\tau(l)^{O(1)}$ 个分解。按相对宽 $L^{-C_1}$ 分格后，$k$ 列只留光滑权，短列是 $a\nmid A$ 的素数子区间。需要对每个固定 $D>0$ 有

$$
 \sum_{l\sim P,(l,A)=1}\sum_m\psi(m/M)
  \left|\sum_{a,k:(k,A)=1}\alpha_a W(k/K) D_{lk}(am)\right|^2
       \ll_D MN^2 P^{-1}L^{-D}. \tag{4}
$$

$\psi$ 为非负光滑大权，$\alpha_a$ 为短列指标。对固定分格及光滑端带，$W$ 的有限阶导数至多花固定对数幂。乘外列平方和 $MP L^{O(1)}$ 开方，合计固定对数幂个格，得到 (3) 所需精度。

**扩大 (4) 的尺度。** 此处 $\log_A P=\eta+t+o(1)$，$\log_A K=\pi-t+o(1)$。按 279 的次序，忽略一致的 $o(1)$：

| 量 | 指数界 | 用途 |
|---|---:|---|
| $P/N$ | $\le-.0004$ | 小公因子周期及相同短素数 |
| $PK/M$ | $\le-.257$ | 混合项和补全零频 |
| $H_0=PK^2/M$ | $\ge .077$ | 第一轮 Poisson 的频率长度 |
| $K$ | $\ge .340$ | 约去平移素因子后保留长列 |
| 279 式 (9) 的平方比值 | $-1+7/64+1/4+2\alpha+\eta+t\le-.038625$ | 非零谱项 |

因 $\alpha<1/4$，最后一行已包含 $(1+\sqrt A/N^2)^{1/2}$。取公因子截断 $A^\xi$，先使 $\xi<.0001$，再按所有固定导数损失缩小。大公因子与平移约分长尾在光滑分离前估计。小公因子上 $P A^\xi<N/2$，且 $Y_0/q_*\ll A^{O(\xi)}K^2/A$ 仍有余量，$q_*$ 为 279 的谱层。279 用 $H_0\ge A^{.079-o(1)}$ 保证截断长度为正幂，这里 $.077$ 同样足够。其余约去平移素因子的条件只用 $(lk,A)=1,\ a\nmid A$ 和小公因子限制。故按该证明推至 (4)，无需假设 $l$ 与 $k$ 互素。

**真项与中心的误差分别支付。** 真项上 $b\mid A-n$，所有分解权可用 $\tau(n)^C\tau(A-n)^C L^C$ 控制。中心上直接用 $1/\varphi(be)\le\tau(b)\tau(e)/(be)$。具体有以下几种费用。

* 容斥改变要求 $\omega(b)\ge k_0$。真项上用 $2^{\omega(A-n)}\le\tau(A-n)$，中心用 $\mathbf1_{\omega(b)\ge k_0}\le2^{-k_0}\tau(b)$。取 $C$ 充分大，由固定阶除数矩及其调和版本得任意对数节省。
* 粗糙 $b$ 非平方自由时，真项涉及的 $A-n$ 至多 $O(A/z_0)$ 个。中心在 $b$ 的每个倍区间上用 $b=p^2r$，对 $p>z_0$ 的 $p^{-2}$ 求和，费用同样有任意对数节省。
* 端带中 $n$ 或 $A-n$ 太小时，真项用移位除数矩，中心先对 $b,e$ 作调和求和。分格时 $b$ 的除数落在尺度 $Z$、相对宽 $\delta$ 的边界带，真项至多涉及 $O(A(\delta+1/Z))$ 个母整数。中心的调和质量按该除数和补因子分开后也至多为固定对数幂乘 $\delta+1/Z$（无权时）。有权时用 Cauchy 和调和矩。跨列素因子次序的近邻费用同理，对 $p\ge z_0$ 先求 $\sum_{p'\asymp p,\,|p-p'|\ll\delta p}1/p'\ll\delta+1/p$。取分格指数充分大，按端带并集计数。单变量端点可精确保留。

真素数 $b$ 上 $M_F(b)=1$。其余粗糙平方自由 $b$ 若 $P^+(b)\ge b/F$，有 $1<b/P^+(b)\le F<P^+(b)$，故前缀恰为零。这样得到 (3)。**此处从头到尾都保留 $D$。** 对素数 $e$ 限制的中心不使用完整 Möbius 前缀消去。

## 3. 用同一规则覆盖前两窗

若 $C_F(b)\ne0$，必有 $d\mid b$ 满足 $f\le s=\log_A d\le .241$。若最大素因子指数 $>.241$，取其补因子，指数在 $(f,.240)$。若有素因子落入指定窗，直接取之。余下所有素因子指数 $<f$，乘到首次达到 $f$，所得指数 $<2f\le.278$。若超过 $.241$，其补因子的指数在 $(.201,.240)$。实际选取按 [276 的前缀规则](276-using-composite-divisors-of-the-right-variable.md) 对整个 $[f,.241]$ 唯一选一次，将 $b=dV$。只用这一步证明有可用的除数，后面不再改变 $d$。

令 $\nu=\alpha+x$。除 (2) 外，使用下列充分条件

$$
\begin{gathered}
 .316\le z\le.344,\quad \nu\le .429,\qquad
 \nu+f\ge q+.0004,\\
 2\nu+\pi-z\le .9996,\qquad z+\pi+3\eta\le .9996. \tag{5}
\end{gathered}
$$

短列 $u$ 取 $ap_1$ 或 $p_3$，模数写成 $be=l r_0 d$，$\beta=\log_A(ur_0)$。给定 $d$ 后按下表选择。两道分界依次为 $c_1=\pi-z+.0002$ 和 $c_2=q-z+.0002$。

| $s$ | $u$ | $(l,r_0,d)$ | $\beta$ | $s$ 的上界 |
|---|---|---|---|---:|
| $s\le c_1$ | $ap_1$ | $(Ve,1,d)$ | $\nu$ | .1652 |
| $c_1<s\le c_2$ | $p_3$ | $(V,e,d)$ | $z+\eta$ | .2262 |
| $s>c_2$ | $p_3$ | $(Ve,1,d)$ | $z$ | .241 |

核对 [276 的三项条件](276-using-composite-divisors-of-the-right-variable.md)，将其中粗上界 $.542$ 换回实际的 $q$。第一项比较 $l/u$，其指数正是 $q-\beta-s$。第一行由 $\nu+f$ 控制，后两行由各自左边界控制。第二项的上界在前两行依次是 $2\nu+\pi-z+.0002$ 和 $z+\pi+3\eta+.0002$，最后一行至多 $.929$。第三项用 $s<1/4$ 和 $\beta+3s\le1.0836$。合计

$$
 \beta+s-q\ge.0002,\quad 2\beta+s\le .9998,\quad
 7/64+\beta+q+4s+\max(0,.25-s)\le1.986 . \tag{6}
$$

另有 $\log_A u+q\le.971$。低频损失及补全零频分别由

$$
 \tfrac7{32}(2\beta+3s-1)-(\beta+s+q-1)\le-.006,\qquad
 2\beta+q+2s-2\le-.217
$$

控制。第一式的 $H$ 指数为 $\beta+s+q-1$，第二式用了 276 的 $\log_A(PR)=q-s$。这解释了缩小右窗时可以保留 $q$ 而不用全窗上界。

在物理格中选一组代表值应用表格，整格使用同一分组。跨过 $c_1,c_2$ 的格只产生 $o(1)$ 的指数扰动，仍有固定正余量，无需额外引入跨列筛选。$M_F(dV)$ 按 $d_1\mid d,d_2\mid V,d_1d_2\le F$ 分离，选取 $d$ 的顺序条件和穿格费用用 276 的做法及第 2 节的中心估计。$ap_1$ 的两素数区间在下述应用中分离，因而短列是单素数或两素数区间乘积。$r_0=e$ 时保留 $\lambda_e$ 在内列，$l=Ve$ 时把它并入外列。固定乘积的分解重数用除数函数控制。按 276 在减中心后的两次平方估计，即可在 (3) 右侧替换后得到 $S^\circ(\mathcal B_i;C_F)\ll_J AL^{-J}$。

前两闭窗甚至可共同放宽到
$$
 .1999\le\alpha\le.2001,\quad .2019\le x\le.2181,\quad
 .3209\le z\le.3291,\quad
 \pi\in[.4799,.4801],\quad\eta\in[.0599,.0601].
$$
用 $f=.139$，有 $\alpha-\eta-f\ge.0008$，$\nu+f-q\ge.0006$，$2\nu+\pi-z\le.9956$，$z+\pi+3\eta\le.9895$。故前两窗在上述方差输入下均得到 (1)。这绕开了 288 的 $+.003$ 对角费用，未更改 [moments/012](moments/012-splitting-the-centered-mobius-weight.md) 本身的判据。

## 4. 第三窗单独用跨层短列矩

可用的范围是 $.134<x\le.1401$ 和完整 $a,b,e$ 闭窗。取 $p=p_1\asymp N,\ m=ap_2p_3\asymp M,\ e\asymp P,\ b\asymp B$。先删 $n<A/L^{C_0}$ 并分格。$MN\asymp_{\log}A$，$\log v$ 的 $p$ 部分可按短素数子区间分部求和。取 013 中 $g=1,\ l=e,\ j_0=1$。此处 $(be,A)=1$ 已在求和域内。第一次 Cauchy 在 $m,e$ 上，余下方差与 013 式 (6) 同形，短素数上限现在超过该文的 $.127$，需重算其范围。

完整周期有 $P/N\le A^{-.073+o(1)}$ 及 $PB/M\le A^{-.317+o(1)}$。小公因子段的两个 $b$ 为素数，故 $\delta=1$。按 013 式 (8)–(12) 及 [moments/008 第 1 节](moments/008-a-longer-short-prime-range.md)，取
$$
 H=L^4PB^2/M,\quad Z=N^2,\quad K_0\asymp_{\log}N^4 B^2/A,\qquad
 \mathcal D_0=B^2N^4 .
$$
对角比例至多 $A^{o(1)}P/N$。补全零频比例至多 $A^{o(1)}H^2/B$，指数用 $B^2/A\ll1$ 放宽为 $2(x+\eta)-\pi\le-.0768$。有 $\log_A H\ge.151-o(1)$，$\log_A(K_0^{7/32}/H)\le-.037+o(1)$，故沿用 013 式 (12) 足以吸收小频率损失。

**改变的是 [274 式 (7)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 的第一列平方和。** 谱层 $q_*=rs\asymp N^4$ 与 $A$ 互素，$r,s$ 各由两枚短素数组成，允许同色重复。每层只有有界种分配。对偶指标 $|j|\asymp D\ll_{\log}N^2$（可取 013 的快速衰减光滑帽，若用一般光滑帽则容许 $A^\xi$ 损失），非零差值 $|y'|\asymp K\ll K_0$。固定平滑分段，在 $j/D,|y'|/K,r/N^2,s/N^2$ 和归一化 Bessel 变量上作光滑分离。第二轮 Poisson 的 $\widehat W(j B/(sc))$ 也要在其中分离。按 008 第 1 节控制导数和 Fourier 尾，每个模式上短列成为**跨层共用**的 $F_0(j/D)$。若只逐层任取一组短列权，下面的混合矩不适用。

对 $a_0\mid A$，在 Maaß 谱上使用 [011 式 (1)](moments/011-smooth-indices-at-arbitrary-levels.md) 的输入
$$
 \sum_{q_*\asymp N^4,\,(q_*,a_0)=1}\sum_f
     |\lambda_f(a_0)|^2
     \left|\sum_j F_0(j/D)R^{(q_*)}_{f,\mathfrak b_{q_*}}(j)\right|^2
 \ll_\varepsilon A^\varepsilon D N^4
       a_0^{2\vartheta/3}(1+\sqrt{a_0}/N^4)^{2/3}.
$$
谱高和导数的截断依 011 的约定取足够小幂。层的有界重数先分开，按每层一种分配扩大非负平方和。因 $4x\ge.536$，最后括号有界。另一列仍用大筛及 013 式 (12)，按层与谱同时 Cauchy。全纯、连续谱按 008 使用层外本征值的除数界。这样用 $A^{2\vartheta/3}$ 替代 274 式 (7) 的 $A^\vartheta$，不改变差值列平方和。将 $D$ 的费用吸收到 $N^2$，再除以 $\mathcal D_0^2$，余下

$$
 \frac{|\mathcal W_*|^2}{\mathcal D_0^2}
  \ll_\varepsilon A^{2\vartheta/3+\varepsilon}
          \frac{N^4H^2}{B^2}
  \ll_\varepsilon A^{-2+7/96+\varepsilon}B^2 P^2 N^6 . \tag{7}
$$

故不计任意小损失时，指数至多 $-2+7/96+2(.542)+6(.1401)<-.0024$。第三闭窗按实际 $q\le.5402$ 可取 $-73/12000$。若只用 274 原四阶矩，第三窗的最坏上界为 $+.030375$，这一步需要额外输入。按 013 的次序回代两次平方，得到条件式 (1)。这里没有用到对 $A$ 的平均。

## 5. 回到 284 的整个局部窗

现在专取 [284 式 (11)](284-the-balanced-three-prime-window.md) 的剩余集合 $\mathcal R$ 并要求 $z>.316$。此处恢复**全部** $A^{.059}\le e\le A^{.061}$，权为 $\lambda_e=\mu(e)$。仍只涉及 [280 式 (2)](280-removing-the-fifth-order-on-the-prime-window.md) 的局部问题。第 2 节改用 $f=.1375$，对全部 $\alpha,\eta$ 有 $\alpha-\eta-f\ge.0005$。中央部分取 $n\ge A/L^{C_0}$，故最终
$$
                  .9999\le \nu+w=\log_A n\le1 .
$$
以下四块按原行的 $w,z$ 选择，互不相交。

**甲，$w\le.595,\ z\le.3355,\ 2w+z\ge1.4814$。** 有 $\nu\ge.4049,\ 2\nu+\pi-z\le2+.481-1.4814=.9996$，且 $z+\pi+3\eta\le.9995$，满足 (5)。$x\ge.2039$，所以 $a,p_1$ 分离。用第 3 节即可。这包括整个 $[.583,.586)$ 和 $(.590,.5915]$，后者用 $y>.256$。

**乙，$.6035\le w<.606$。** 此时 $.3939\le\nu\le.3965$，$x\le.1975<.199$。对同一选定的 $d$ 改用下表。将 276 的 $\sigma$ 写成 $\log_A s_0$，在 $be=l r_0 s_0$ 中也允许 $s_0=de$。

| 按顺序取首个成立的条件 | $u$ | $(l,r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $2\nu+s\le.93875$ | $ap_1$ | $(V,1,de)$ | $(\nu,s+\eta)$ |
| $s\le.2066$ | $ap_1$ | $(Ve,1,d)$ | $(\nu,s)$ |
| $s\le q-z+.0002$ | $p_3$ | $(V,e,d)$ | $(z+\eta,s)$ |
| 余下 | $p_3$ | $(Ve,1,d)$ | $(z,s)$ |

第一行 $2\beta+\sigma\le.99975$。第二行 $\nu+s>.93875-\nu\ge.54225$ 且 $2\nu+s\le.9996$。第三行 $2\beta+\sigma\le2(.542+.061+.0002)-s<.9998$。末行同第 3 节。四行都满足 (6) 和两条低频检查，式中将 $s$ 换为 $\sigma$。

**丙，$.652<w\le.656$。** 此时 $.3439\le\nu\le.348$。由 $z<.344$ 和 $y\notin[.283,.316]$ 得 $.316<y\le.328$，故中间一段可以改用 $p_2$。另有 $.134<x\le.149$，与 $a$ 分离。

| $s$ | $u$ | $(l,r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $[.1375,.166]$ | $ap_1$ | $(V,1,de)$ | $(\nu,s+\eta)$ |
| $(.166,.200]$ | $p_2$ | $(V,e,d)$ | $(y+\eta,s)$ |
| $(.200,.241]$ | $ap_1$ | $(Ve,1,d)$ | $(\nu,s)$ |

三行的 $\beta+\sigma-q$ 分别至少为 $.0004,.001,.0019$，$2\beta+\sigma$ 分别至多为 $.923,.978,.937$。其余条件由与乙相同的检查给出。$p_2,p_3$ 次序穿格时单独按近邻计数支付。

乙、丙首行按 [280 第 3 节](280-removing-the-fifth-order-on-the-prime-window.md) 合并 $de$。这是额外需要的方差步骤。小公因子 $\delta\le L^{C_2}$ 与两份 $d$ 互素，故各自整除两份 $e$，可用 $s_i=d_i(e_i/\delta)$。$s_i$ 不要求平方自由，只用 $(s_i,A)=1$ 和 276 式 (4) 保留公因子的重数界。$\delta$ 的对数次幂损失在严格指数余量内支付。

**丁，$.661\le w<.667$。** 直接由 $x\le1-\alpha-w\le.140$，用第 4 节。只有丁需要跨层光滑短列矩。若不采用该输入，保留丁即可。

**分格与恢复中心。** $w$ 的穿界对应 $p_2p_3\mid n$ 在固定门槛附近，$2w+z$ 的穿界对应 $p_2^2p_3^3$ 在固定门槛附近。后一数不必整除 $n$。固定 $p_2$ 后，符合条件的 $p_3$ 落在相对宽 $O(L^{-C_1})$ 的区间内。按 $p_2p_3\mid n$ 计数，先求 $p_3$ 的倒数和再求 $p_2$，费用至多 $O(AL(L^{-C_1}+A^{-.316}))$ 个母整数。再用移位矩及中心的调和矩。这一处理不把跨列约束留到 Cauchy 之后。

甲乙丙丁的原行条件都不切 $e$，故可在真素数 $b$ 上对完整 $e$ 恢复 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 的中心抵消。这一步仅用于本节。结合上述解析输入和 284 的原推导，条件性地得到
$$
 T(R_+)-T(R_-)=2\Sigma_3(\mathcal R,\ z>.316,\ \mathcal R')
                 +O_J(AL^{-J}), \tag{8}
$$
其中 $R_-=\lceil A^{.059}\rceil-1,\ R_+=\lfloor A^{.061}\rfloor$，$T(R)$ 沿用 280 的局部定义。$\mathcal R'$ 为下表三行的并，其他条件与 [280 式 (2)](280-removing-the-fifth-order-on-the-prime-window.md)、[282 式 (1)](282-the-remaining-three-prime-windows.md) 一致，$\Sigma_3$ 只计递增的三素数。

| 原 $w$ 段 | 还需要逐偶数估计的范围 |
|---|---|
| $(.572,.586)$ | $2w+z<1.4814$，因此 $w<.5827$ |
| $(.590,.606)$ | $w<.6035$ 且 $(w>.595\ \text{或}\ z>.3355)$，因此 $w>.5915$ |
| $(.652,.667)$ | $.656<w<.661$ |

这里第一行用了 $z<w-.256<.330$，第二行用了 $2w+z>1.496$。式 (8) 不能直接缩小全窗 $P(A)$，也不能由 (1) 推出任意更小的标签子集都满足相同界。

## 6. 下一处检验与复验方式

建议先查第三段中间的极限尺度
$$
 (\alpha,x,y,z,\pi,\eta)=(.199,.143,.321,.337,.481,.061).
$$
此处 $w=.658$，若只靠乙、丙的第一行，需 $s>\pi-\nu=.139$，而 (2) 限制 $f\le.1376$。第 4 节的指数为 $-2+7/96+2(.542)+6(.143)=179/12000>0$。在同一中心取 $e$ 为素数，用 288 的方法枚举 [moments/012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md)，最优的三项最大值仍为 $1/500$，取 $u=ap_2$、短列为 $a$、$j=1,\iota=0$。这些数只检验充分条件，不保证该处存在整数解。下一个明确目标是对这些坐标各取 $10^{-4}$ 的闭邻域并与本篇基本范围相交，证明 (1) 对每个充分大的偶数成立。先在含 $e$ 的公共模数上研究能否放宽 (4) 的 $P<N$ 限制，或让 $d$ 的选择避开这段间隔。

复验 [CenteredWindows.lean](CenteredWindows.lean) 用 [check_290.py](check_290.py)。

```powershell
python -B -X utf8 collab/codex/check_290.py
```

2026-12-12 以锁定的 Lean 4.36.0 和 Mathlib 复编了 11 条实数不等式及集合包含关系。公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。其中 `window_switch` 检查了每个允许的除数尺度，`window_residual` 检查了表中未覆盖区域的开闭端点。脚本另用有理数复算本节新例。式 (1)、(3)、(4)、(7)、(8) 的解析结论未由 Lean 证明。
