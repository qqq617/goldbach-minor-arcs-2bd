# 第 268 篇三个闭窗上的逐偶数估计

## 1. 范围与依赖

本篇给出一条书面推导。目标为 [268 第 1 节](268-the-prime-pair-and-the-short-mobius-divisor.md) 的**三个完整闭窗**，并非全部 a19f。写
$$
 L=\log(2A),\quad h_0=\lfloor A^{63/64}\rfloor,\quad
 I_A=(h_0,A-h_0),\quad U=\lfloor A^{1/16}\rfloor,\qquad
 \begin{array}{lll}
 J_a=[A^{.199},A^{.201}],& J_b=[A^{.479},A^{.481}],&
 J_e=[A^{.059},A^{.061}].
 \end{array}
$$
$M_R(c)=\sum_{e\mid c,\ e\le R}\mu(e)$，$R_-=\lceil A^{.059}\rceil-1,\ R_+=\lfloor A^{.061}\rfloor$。在下述解析输入成立的前提下，每个充分大的偶数 $A$ 和任意固定 $J_1>0$ 有
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{av+bc=A,\ av\in I_A,\ v>U,\ c\ge1\\
               a\in J_a,\ b\in J_b\ {\rm prime},\ a\ {\rm prime},\ b\nmid A}}
   \Lambda(v)(\log b)\big(M_{R_+}(c)-M_{R_-}(c)\big)\right|
           \ll_{J_1} A L^{-J_1}.}                                    \tag{1}
$$
求和变量为正整数。$v>U$ 由其余条件自动满足。$v$ 为高次素数幂的贡献至多 $A^{.701+o(1)}$，见 268。在真素数行上 $(av,A)>1$ 也仅有任意负对数幂的费用，因为 $av$ 有大于 $A^{.198}$ 的素因子整除 $A$，按这些因子作倍数计数即可。

**调用关系。** 从 268 式 (7)、[274 式 (1)](274-the-third-and-fifth-orders-after-the-fourth-moment.md)、[280 式 (1)](280-removing-the-fifth-order-on-the-prime-window.md)、[282 式 (2)](282-the-remaining-three-prime-windows.md)、[284 式 (11)](284-the-balanced-three-prime-window.md) 到 [295 式 (9)](295-two-cusp-product.md)，(1) 绝对值内的和等于 $2\Sigma_3$ 加上 $O_{J_1}(A L^{-J_1})$。其中 $\Sigma_3$ 恰取 280 式 (2) 的原真素数 $b$、全部 $e\in J_e$ 及余下左标签。写
$$
 v=p_1p_2p_3,\quad
 (\alpha,x,y,z,\pi,\eta)=\log_A(a,p_1,p_2,p_3,b,e),\quad
 w=y+z,\quad \omega=\pi+\eta,\quad n=av .
$$
除 $a,b,p_i$ 的素性、$n\in I_A,\ (n,A)=(be,A)=1$ 及上述三窗外，还有
$$
 .134<x<y<z<.344,\quad y>.256,\quad z>.316,\quad
 x,y\notin[.283,.316],\quad p_3^2<v .
$$
剩余两段为
$$
 \begin{array}{lll}
 \mathrm I:& .572<w<.586,& 2w+z<1.4814,\\
 \mathrm {II}:& .590<w<.6035,& z>.3355 .
 \end{array}                                                         \tag{2}
$$
权为 $(\log v)(\log b)\mu(e)\mathbf1_{be\mid A-n}$。两段分别保持原有全部限制。上游涉及谱四阶矩、285–287 的层交换和 295 的两尖点估计，均为工作区的书面论证。第 2 节还直接用 [287 式 (12)](287-the-spectral-bound-for-the-balanced-difference.md)。第二段新用 [296 式 (2)](296-short-dual-column.md)。本篇的有限复验不包含上述无穷谱估计。

**物理分格。** 先取 $\min(n,A-n)\ge A/L^{C_0}$。真项按 $n,A-n$ 的固定阶约数矩支付截去部分，单位中心按 $\sum_{b,e}1/\varphi(be)\ll L^{O(1)}$ 支付。两段的条件均与 $e$ 独立，可在开始时用 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 插入中心
$$
            D_{be}(n)=\mathbf1_{be\mid A-n}
                         -\mathbf1_{(n,be)=1}/\varphi(be).
$$
按 [284 第 6 节](284-the-balanced-three-prime-window.md) 在左标签上用相对宽 $L^{-C_1}$ 的格。$p_3^2<v$ 在中央带自动满足。对 $w$ 穿界用 $p_2p_3\mid n$ 的窄带。对 $2w+z$ 穿界，固定 $p_3$ 后 $p_2$ 在相对宽 $O(L^{-C_1})$ 的区间；对 $p_2$ 的倒数和至多 $O(L^{-C_1}+A^{-.256})$，对 $p_3$ 只损对数幂。先按受影响的母整数合计再用约数矩。单变量端点直接切开。以下所有指数边界均可加一致 $o(1)$，包括按相对宽格及二进块改写产生的误差。固定格数的对数幂后，各处任意对数节省先取足够高阶。

## 2. 第一段，完整模数和第二枚左素数

在 [284 第 2–5 节](284-the-balanced-three-prime-window.md) 中改取
$$
   s=p_2,\quad d=p_3,\quad m=ap_1,\quad u=ds,
       \qquad l=be,\qquad E=1.
$$
$l$ 的系数承载 $b,e$ 的全部标签，平方平均只花固定对数幂。$N=DS,\ P\asymp be,\ MN\asymp_{\log}A$，其中 $D,S,M$ 分别是 $d,s,m$ 的尺度。故 $F=N/P,\ H=L^4 P/M$，有
$$
\begin{array}{c|rrrrr}
             &\log_A S&\log_A D&\log_A N&\log_A F&\log_A H\\ \hline
 \text{下界}&.256&.316&.572&.030&.110\\
 \text{上界}&.270&.330&.586&.048&.128
\end{array}
$$
同 284 式 (4) 对 $l,m$ 放大非负方差。完整周期的 $P/N$ 已有幂节省。没有两份 $e$ 的公因子要剥离，混合误差按 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 为相对 $A^{o(1)}\sqrt N/M$，指数至多 $-.121$。$F$ 小于 $d,s$，去掉相同短变量后两份乘积互素。对 $(l,A)=1$ 用 284 第 3 节截断，实相位和 $h/H$ 的光滑分离保持原样。全部 $l$ 上的余类平方和放大也沿用 284 式 (6)–(7)，仍要求 $f\mid s-s'$。这里允许 $a,p_1$ 在 $m$ 列上有重数，外权平方和不变。

第二次平方的对角、补全零频和相同素数非零差额外因子的指数上界分别为
$$
 3w-\omega-1-y\le-.036,\qquad
 -\omega+2(w+\omega-1)\le-.282,\qquad
 \theta+z-\omega+(w+\omega-1)/2\le-.034 .
$$
另有 $2y/5\le w+\omega-1\le 2y/3$，
$2\theta(w+\omega-1+y)-(w+\omega-1)\le-.026$，$F H/S\ll1$。因此 $S^{1/3}\lesssim S/H\lesssim S^{3/5}$，满足 287。由 284 式 (10) 得到非零谱项相对于该文 $\mathcal D_G$ 的指数上界
$$
 \begin{split}
 &-1+w+\tfrac32y+\max(0,\tfrac14+(w-\omega)/4-y)
       +\tfrac12\max(0,y/4+(25/32)(1-2\omega))\\
 &\qquad\le -.009+13/3200=-79/16000 .                               \tag{3}
 \end{split}
$$
前一个最大值至多 $.270-y$，后一个在乘 $1/2$ 前至多 $13/1600$。这样 (2) 的第一段对中心化权有任意负对数幂节省。这里没有用到 $2w+z<1.4814$ 缩小指数上界，但该限制在原标签的分格上保留。

## 3. 第二段中先把 $p_3$ 换成整数

取 $R=\lfloor A^{.127}\rfloor,\ z_0=\exp(L/(\log(2L))^2)$，写 $R_t(x)=\mathbf1_{P^-(x)>t}$。在 $A^{.3355}\le X\le A^{.344}$ 上，$X$ 取整数，有
$$
 \mathbf1_{X\ {\rm prime}}
 = R_R(X)-\mathbf1_{X=p p',\ R<p\le p'\ {\rm prime},\ p\ {\rm prime}} .
                                                                        \tag{4}
$$
这是 $3(.127)>.344$ 的直接结果。将 $p_3$ 位置替换为 $X$，原来对 $p_3$ 的限制施加在整个 $X$ 上，$v=p_1p_2 X$。在 $R_R(X)$ 那一项可用 [moments/003 第 3–4 节](moments/003-an-integer-expansion-through-six-factors.md) 先换成 $R_{z_0}(X)$，再取 $X=\sigma y_0$，$\sigma\le A^{o(1)}$，$y_0$ 为光滑整数列。这里的 $y_0$ 不表示 $p_2$ 的指数。

说明用于局部整窗的细节。各格本来就有独立的 $X$ 区间。003 中的短素数 $p\mid X$ 带 $z_0<p\le R$，其余标签及标记重数全进长列。对 $(n,A)=1$，仍保留 $p\nmid A$；在粗糙 $X$ 上删去 $X$ 与 $A$ 有公因子的行只涉及 $O(AL/z_0)$ 个母整数。可先在原 $e\in J_e$ 上插入单位中心，再按 003 的方差用 $\mu(e)\mathbf1_{e\in J_e}$；此处是完整前缀之差，恢复两端用 270 式 (10)。二进尺度不超过 $A^{1/16}$，并且 $b$ 是原真素数子区间。该步骤只需 [moments/002](moments/002-reducing-the-left-cofactor-to-one-prime.md) 的短素数范围，不用 008 加长的范围。原 $a,p_1,p_2$ 均保留素性。容斥截断、光滑边带和 $\sigma$ 与 $y_0$ 的分离按 003、[004 第 2 节](moments/004-the-long-integer-factor.md)。对数 $\log v$ 拆成各因子对数的和。这样在下文 Cauchy 前只有 $y_0$ 必须光滑。

### 两素数修正项

在 (4) 第二项，令 $\ell=\log_A p$，$.127\le\ell\le z/2$。在 $X=p p'$ 的格内再分 $p,p'$。选 $s=a$，对 $p_1 p'$ 与 $p_2p$ 取较短者为 $d$，另一列为 $m$，于是 $n=d s m$。在每个格取同一方向即可，格相交时 $D\ll M$ 且 $D^2S\ll A$ 仍成立，后一个式子中的 $S$ 为 $a$ 的尺度。相等或共用素数的母行也可先按含大素数平方删去。由 $.9999\le\alpha+x+y+z\le1$ 得
$$
 \begin{gathered}
 x\ge.195,\qquad .362\le d_*=\min(x+z-\ell,y+\ell)\le.401,\qquad
 .561\le\alpha+d_*\le.601,\\
 .019\le \alpha+d_*-\omega\le.063,\qquad
 .099\le \alpha+d_*+\omega-1\le.143 .
 \end{gathered}
$$
因此可直接用 [278 第 2–4 节](278-the-whole-large-third-prime-range.md) 中五枚左素数的辅助同余，仍取辅助素数尺度 $A^{.002}$。该文五枚是指 $v$ 有五枚时的配置；这里 $v$ 有四枚，只要求 $d$ 为两个素数区间的乘积、$s$ 单素数，$m$ 在外权。核对范围时，$d$ 的所有素因子均大于 $A^{.127}$，大于辅助素数、$A^{.063+o(1)}$ 的差商和完整周期大筛中小导子的尺度。混合项用 278 第 2 节对 $(h,ds)^{1/2}$ 的平均，不要求所有素因子超过频率。诱导误差中最小非平凡短因子可由 $A^{.134}$ 换为 $A^{.127}$，仍有幂节省。完整模数与 $m$ 的比较仅用该文的 $\sqrt{DS}/M$，而 $M\asymp_{\log} A/(DS)$。对角保留 $1/A^{.002}$。低频损失与谱比值指数分别至多
$$
 \begin{split}
 &(7/32)(\alpha+d_*+\omega-1+.002+\alpha)-(\alpha+d_*+\omega-1)\le-.032,\\
 &-1+7/64+(d_*+\omega)/2+2\alpha+3(.002)/2\le-.014.
 \end{split}
$$
这两项有足够余量。$X=p p'$ 与 $p_2X$ 的物理格边按同样的倒数和处理，$p=p'$ 按母整数平方因子处理。故修正项满足 (1) 的精度。

## 4. 光滑项的两次补全

以下专用 $N\asymp a,\ E\asymp e,\ B\asymp b,\ Y\asymp y_0,\ D\asymp d$，其中 $u=a,\ d=\sigma p_1p_2,\ n=u d y_0$，$NDY\asymp_{\log}A$。令
$$
 S=NE,\qquad H=L^{C_2}BE/Y,\qquad J_* = E^2 B/D .
$$
把二进端点的固定倍数和对数幂计入 $\asymp_{\log}$。以 $A$ 为底的指数分别为
$$
 \beta=\alpha+\eta,\qquad h=\omega-z,\qquad j=\beta+\omega+z-1 .
$$
注意术语 $h$ 在本节仅为指数。由 (2) 有
$$
 \begin{array}{c|ccc}
 &\beta&h&j\\ \hline
 \text{下界}&.258&.194&.1315\\
 \text{上界}&.262&.2065&.148 .
 \end{array}
 \qquad h-\beta\le-.0535,\qquad 2h-\pi\le-.068 .                    \tag{5}
$$

按 [004 式 (5)–(7)](moments/004-the-long-integer-factor.md)，第一次对 $y_0$ 作 Poisson。零频为光滑积分乘 $Y/(be)$ 及所需单位条件 $(ud,be)=1$。用单位中心时，对 $y_0$ 容斥取均值恰给同一项，误差为 $O(L^{O(1)}\tau(be)/\varphi(be))$，相对失去一份 $Y$ 的倒数。亦可先合回完整 $e$ 用 004 式 (4)。非零频率以 $H$ 截断。按 004 互反后在 $d,b$ 上 Cauchy，两份内标签记为 $u_i,e_i,h_i$，其中 $u_i$ 是不整除 $A$ 的素数，$e_i$ 平方自由且 $(e_i,A)=1$，$0<|h_i|\le H$。所需平方和目标为
$$
                           \mathcal D=D B S^2 .
$$
这里保持 $h_i$ 光滑。具体做法是对 $\widehat W(h_iY/(e_i b))$、归一化因子和实相位 $\mathrm e(Ah_i/(u_i d e_i b))$ 先在 $d/D,b/B$ 上作光滑 Fourier 分离，保留 $h_i/H$ 上的固定帽。由 $NDY\asymp_{\log}A$，所有归一化导数只花对数幂。分离后先用三角不等式再做 Cauchy，固定模式的两份 $h_i$ 权光滑，导数损失由更高次 Fourier 衰减支付。如此 $d,b$ 可放大为正整数上的非负固定光滑大权。$b$ 的素性及 $(b,A)=1$ 不在放大后的内和互素条件中，$(e_i,A)=1$ 仍在内权。不能将 $h_i$ 先切成任意系数再调用 296。

记
$$
  g=(e_1,e_2),\quad e_i=g c_i,\quad t_i=u_i c_i,\quad
  r=u_1u_2,\quad s=g c_1 c_2,\qquad k=h_1 t_2-h_2 t_1 .
$$
此处 $s$ 已不表示修正项中的 $a$。由 $u_i>e_j$，两份相位相减后连同互素条件恰为
$$
     \mathrm e_{r d}(A k\,\overline{s b}),\qquad (s b,r d)=1.        \tag{6}
$$
例如取 $i$ 为 $sb$ 模 $rd$ 的逆元，则 $c_2 i$ 是 $e_1 b$ 模 $u_1d$ 的逆元，另一份同理。$k=0$ 的全部贡献按 004 的直线计数至多 $\mathcal D A^{o(1)}H/S$，因为可在约去 $g$ 前用两份 $u_i e_i\asymp S$ 计数。

$k\ne0$ 时互反，光滑实相位为 $\mathrm e(Ak/(rsbd))$，再在 $d$ 上补全。固定两份 $u_i,e_i$，对应
$$
 \sum_{(b,r)=1}w_2(b/B)\frac{D}{s b}
   \sum_{m\in\mathbb Z}\widehat w_1(mD/(s b))\,
                 \mathrm{Kl}(-A k\bar r,m;s b).
$$
实相位已按 004 第 4 节作光滑分离。$m=0$ 按 Ramanujan 和每份至多 $D A^{o(1)}$，相对费用 $\lesssim H^2/B$。对其余 $m$ 按符号及尺度分块，
$$
 Q=r s\asymp S^2/g,\qquad T=S/g,\qquad
  J_0\asymp_{\log}J_*/g,\quad |m|\asymp J\le J_0,\quad
   |k|\asymp K\le K_0\asymp H T .                                    \tag{7}
$$
大权可取 Gevrey 2 类，$J_0$ 取到足够的对数幂。具体地，若第二次补全前实相位需分离，在 $d/D,b/B,k/K$ 的固定紧支矩形上用 Gevrey 帽，因 $A K_0/(rsBD)\ll_{\log}1$，归一化导数有 $C^{l+1}(l!)^2 L^{C_3(l+1)}$ 的界。故保留 Fourier 模式也可在固定对数幂截断。完成补全后，按 [006 第 2 节](moments/006-eliminating-two-long-factors.md) 分离 $|m|/J,|k|/K$ 与 Bessel 变量，给 $k/K$ 保留一层光滑帽。因为
$$
  \frac{A K_0 J_0}{r s^2 B^2}\asymp_{\log}1 ,
$$
得到 296 的 $Z$，归一化前因子为 $D\sqrt r\asymp DN$。符号可用 $\mathrm{Kl}(-a,m;l)=\mathrm{Kl}(a,-m;l)$ 调整。以上保留的是 (6) 的约分后模数，不把公因子两次放回层中。

## 5. 公因子、相同素数及合计

令 $\gamma=\log_A g$。当 $u_1\ne u_2$，由 $e_i$ 平方自由、$u_i>e_j$ 及 $c_1,c_2$ 互素，得 $(t_1,t_2)=1$，$Q$ 平方自由，$t_1t_2\mid Q$。$(A,Q)=1$ 由内权保证。296 所需长度为 $\log_A T=\beta-\gamma\ge.199$、$\log_A J_0=j-\gamma\in[.0705,.148]$。$0\le\gamma\le\eta$，故
$$
 \begin{split}
   &(7/32)(h+\beta-\gamma)-h\le-.094,\\
   &j-\gamma-h+(7/32)\max(0,j-\gamma+h-\beta)\le-.031 .
 \end{split}                                                         \tag{8}
$$
第二行用 $j-h=\beta+2z-1\le-.050,\ j+h-\beta=2\omega-1\le.084$。因此有 296 式 (1)。固定 $g\asymp G$ 的整个块内，两份 $(u_i,e_i)$ 最多有 $O(S^2/G)$ 组，先逐 $g$ 数 $(E/g)^2$ 种 $c_i$ 再合计。由 296 式 (2) 得这一块的谱比值至多
$$
 \begin{split}
 \frac1{\mathcal D}\frac{S^2}G DN\sqrt{J_*/G}\,H
       \left(1+\frac{\sqrt A G}{S^2}\right)^{1/2}
       \left(1+\frac{HG}{S}\right)^{1/2} A^{o(1)} .
 \end{split}
$$
以 $G$ 的指数也记作 $\gamma$。平方后指数为
$$
  3\beta+\omega-z-1-3\gamma+
       (1/2-2\beta+\gamma)_++(h-\beta+\gamma)_+ .                    \tag{9}
$$
实际上即使用 $-\gamma$ 代替 $-3\gamma$，后三项也至多为零。因为
$$
 1/2-2\beta\le-.016,\qquad h-\beta\le-.0535,\qquad
 1/2+h-3\beta+\gamma
 \le .5+.481-.059-.3355-3(.199)=-.0105 .
$$
于是 (9) 至多 $3(.262)+.542-.3355-1=-3/400$。

当 $u_1=u_2$ 时，同一块的标签数还可除以 $N$，此时不用 296。对 $|k|\asymp K$ 的系数，固定 $h_1$ 计 $h_2$，合并重数至多 $O(H)$，所以二范数为
$\lesssim H^{3/2}(1/H+K/K_0)^{1/2}$。用 [295 式 (3)](295-two-cusp-product.md) 取层 $Q=rs$，允许 $u_1^2\mid Q$。由 (8) 第一行吸收小 $K$，$2\theta<1$ 吸收小 $J$。与 $(S^2 D N\sqrt{J_*}\,H)/\mathcal D$ 比，额外指数以
$$
 -\alpha+h/2-\gamma/2+
      (1/2-2\beta+\gamma)_+/2+(2\omega-1-\gamma)_+/2\le-.053
$$
为界，因为 $J_0K_0/Q\asymp_{\log}A^{2\omega-1}/G$。这里同样放宽了 $-3\gamma/2$。至此 (5) 的两个初等项以及 (9) 都有固定余量。按 004 的归一化开平方并合计各格得到光滑项估计。

回代 (4) 和 (3)，在 $\mu(e)$ 中保留完整的 $J_e$。两段中心若尚未合回，分别用 270 式 (10)，再沿第 1 节的等式得到 (1)。没有对 $A$ 平均，未对区间外的 $a,b,e$ 取得此结论。

## 6. 复算与边界

在仓库根目录运行

```powershell
python -B -X utf8 collab/codex/check_296.py
python -B -X utf8 collab/codex/check_297.py
```

[296 检验](check_296.py) 复算了 36,432 组有理互反，包括 14,784 组 $g>1$ 和 6,976 组 $u_1=u_2$，另有 4,104 组尖点参数、53,025 组对偶指数。[297 检验](check_297.py) 独立核对闭窗顶点、粗糙指标及频率重数。相应 Lean 文件为 [ShortDualColumn](ShortDualColumn.lean) 和 [TwoRemainingBands](TwoRemainingBands.lean)。这些检验都不包含 (1) 的解析论证。

2026-12-12 锁定 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 复编通过 296、297 合计 17 条局部引理。`band_one_spectrum`、`band_two_correction_costs`、`band_two_long`、`band_two_common`、`band_two_equal`、`band_two_normalize` 分别核对 (3)、辅助素数项、(5) 和 (8)、公因子、相同素数及 (9) 的归一化。所列公理均在 `propext`、`Classical.choice`、`Quot.sound` 内。独立脚本核对 6,000 组粗糙指标，368 组有两素数修正；1,091,916 对频率中有 3,538 组零差。两处有理端点为 $-79/16000$ 和 $-3/400$。这些数字不表示已审定 (1) 或冻结声明。
