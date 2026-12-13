# 六素数下段两种层平均与右素因子至 $A^{.0515}$

## 1. 要消去的格

采用 [344 式 (8)](344-the-short-prime-through-13938.md) 中的 $\mathcal V_6^{(344)}$。逐个充分大的偶数 $A$，令 $L=\log(2A)$。保留 [341 第 1 节](341-two-right-factors-and-the-smallest-left-prime.md) 及 [329 式 (1)–(3)](329-the-entire-low-end-of-the-six-prime-range.md) 的整数窗、单位条件、独立物理格和真素数限制。$n=P_xP_yP_zP_tP_uP_w$，各指数为左素数对 $\log n$ 的升序指数。右侧为素数 $b$、平方自由数 $e=j_0 r$，$r$ 是 $e$ 中唯一大于 $A^{.0305}$ 的素因子。记 $\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta,\ \rho=\log_A r,\ \nu=x+y+w$。下文 $\lesssim$ 允许任意预定小幂。物理格的代表点有
$$
 \begin{gathered}
 x\ge .13938,\quad .2495\le w\le.27118,\quad
       w\ge.265\ \text{或}\ 2.6w+2\pi-\eta\ge1.5993,\\
 .5495\le q\le .5625,\quad \pi\le.5,\quad\eta\le.0625,\qquad
       .52\le \nu\le q+.00021 .
 \end{gathered}
$$
沿用 341 的右因子分离及 $D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$。本篇要证的书面界为
$$
 \boxed{\displaystyle
 .037<\rho\le .0515\quad\Longrightarrow\quad
 \sum H_<(n,P_w)(\log b)\,\mu(e)\,D_{be}(n)\ll_J A L^{-J}
                         \quad (J>0).}                               \tag{1}
$$
指数误差允许一致 $o(1)$，不移动原整数端点。取 $p=P_x,\ d=P_yP_w,\ m=n/(dp),\ l=b j_0$，尺度为 $B_1,D,M,P$，$R$ 为 $r$ 的尺度。照 341 式 (4) 取
$$
 \begin{gathered}
 N=B_1 D,\quad S=B_1 R^2,\quad F=N/P,\quad H=L^{C_1}P R^2/M,\quad R_0=S/H,\\
 \sigma=x+2\rho,\quad f=\nu-q+\rho,\quad h=f+2q-1,\quad r_0=\sigma-h,\\
 E_0=q+f/2+3\sigma/2-1,\qquad B=E_0+(.25-\sigma)_+,\quad C_0=B+f/4 .
 \end{gathered}                                                       \tag{2}
$$
$\sigma,f,h,r_0$ 分别对应 $S,F,H,R_0$。由 341 式 (5) 及以上范围
$$
    .0303\le f\le\rho+.00021,\quad 4f-\sigma\le-.0355,\quad
     \sigma-2h\le-.0183,\quad f+h-\sigma\le-.02034 .
$$
这些不等式的最后一条由 341 式 (8) 得。后面会用两个不同的平均。对加性相位固定 $p$ 和两份右列中的一对素数。对逆元相位固定同一侧的三个素数。每次只需对一列要求其系数在所取的层族上共用。

## 2. 放宽之前消去 $g$

照 341 第 2 节完成第一个 Cauchy 及周期估计。保留不同的两份右素数 $u_1,v$ 并染不同颜色。仍有 $(c,dp)=1$。这次直接写
$$
                  c-dp=\pm l g,\qquad g>0,\quad g\asymp G\ll F .
$$
允许 $(A,g)>1$。将 341 中的 $\delta g$ 整体当作 $g$，不用删 $\delta$，只删 $(g,u_1v)>1$，同文的除数计数给相对费用 $\lesssim R^{-1}+F^{-1}$。对 $(l,A)=1$ 展开 $t'\mid(l,A)$。在 $m$ 上 Poisson 后保留 $h_1\ne0$，实相位分离和 $p,u_1,v$ 上的分部求和仍按 341，提出 $M/(PR^2)$。取一符号，有理相位为
$$
              \mathrm e_{cv}(A g h_1 \overline{dp u_1}).
$$
对 $g,c,d$ 作 Cauchy，位置数 $O(GND)$。原位置 $d$ 在模 $g t'$ 下可逆，$p$ 在指定的单位类 $i\bmod g t'$。同 341 式 (6) 用全部单位类的平方和覆盖，保留 $dp\equiv c\bmod g$。取 $\lambda=\bar i\bmod g$ 的一个整数代表。写
$$
     d=c\lambda+g z,\qquad g a_v\equiv\lambda\bmod v .
$$
则 $d\equiv g(z+c a_v)\bmod cv$，而原位置 $(c,g)=1$。故在平方内可将每个相位改为
$$
                \mathrm e_{cv}\!\left(A h_1
                           \overline{(z+c a_v)p u_1}\right).        \tag{3}
$$
接着用非负光滑大权 $w_1(c/N)w_2((c\lambda+g z)/D)$ 放宽至所有 $c,z$，保留 $(p u_1,c)=1,\ (z+c a_v,cv)=1$，**不再要求 $(c,g)=1$**。新位置直接使用 (3)。这是在绝对值平方外加项，各 $v$ 的整数 $a_v$ 可以不同，$z$ 对整个平方共用。要估计新平方和相对于
$$
       \mathcal D_G=N^4 R^4/(G N D)=D^2 B_1 S^2/G
$$
的比值。

展开后写
$$
 \begin{gathered}
    s=p u_1 v,\qquad s'=p'u'_1v',\qquad m_1=(p u_1,p'u'_1),
     \quad m_2=(v,v'),\quad m_0=m_1m_2,\\
     Z_1=[p u_1,p'u'_1],\qquad W=[v,v'],\qquad
      k=(h_1s'-h_2s)/m_0 .
 \end{gathered}
$$
染色和大小给 $(Z_1,W)=1$，且 $(g,Z_1W)=1,\ gt'\mid p-p'$。取 $g a\equiv\lambda\bmod W$，它同时提升 $a_v,a_{v'}$。置
$$
     b_0=z+c a,\quad \beta_0=(\lambda-g a)/W,\qquad
     d=g b_0+cW\beta_0,\qquad \beta_0\equiv\overline{pW}\bmod g .
$$
两份 (3) 合成 $\mathrm e_{cW}(A k\overline{b_0 Z_1})$，条件恰为 $(Z_1,c)=(b_0,cW)=1$。这里即使 $v\mid c$，$c(a-a_v)$ 仍被 $cv$ 整除。固定 $c$ 在 $b_0$ 上作 Poisson，逐项得到
$$
      \frac D{gcW}\sum_{j\in\mathbb Z}
        \widehat w_2\!\left(\frac{jD}{gcW}\right)
        \mathrm e_g(j\overline{pW})\,S(A k\overline{Z_1},j;cW).
                                                                    \tag{4}
$$
记 $S(a,b;c)=\sum_{\alpha\bmod c}^*\mathrm e_c(a\bar\alpha+b\alpha)$。模 1 的相位视为 1。(4) 不带任何 $a_0\mid g$ 的容斥。$k=0$ 在补全前用 341 式 (8)，因为每个 $c$ 有 $O(D/G)$ 个 $z$。$k\ne0,j=0$ 用 341 第 3 节的 Ramanujan 和界，相对费用 $\lesssim H^2/D$。

## 3. 模式与归一化

$k j\ne0$。设 $|j|\asymp J_1,\ |k|\asymp K$。统一用 (4) 的方向，故层、自然长度及外因子为
$$
 Q=Z_1W\asymp S^2/m_0,\quad J_*=GS/m_2,\quad K_*=HS/m_0,\quad
        \frac{D\sqrt{Z_1}}g\asymp\frac{NR}{G\sqrt{m_1}} .
$$
$J_1\lesssim J_*,\ K\ll K_*$，相应 Bessel 参数平方 $\asymp_{\log}(G/F)(J_1/J_*)(K/K_*)$。以下 $\theta=7/64$。取足够多次分部积分，先按 341 第 4 节分离归一化的各权。只需固定每个光滑模式，允许原谱高及分离频率为足够小的幂。$j$ 的权为共用的光滑帽乘 (4) 中的加性相位，其余位置标量可随位置和谱参量变动且一致有界。选择损失及截断的次序如 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md)。

重合模式的外因子乘 $\sqrt{J_*}$ 与 341 式 (13) 中相同。$K_*/Q\ll H/S$，但 $J_*/Q\ll G m_1/S$。对应的三项如下。

* $p=p'$ 时，341 式 (13) 第一种谱界多付 $(1+F m_1/S)^{1/2}$，因 $m_1\ll B_1 R$ 指数至多 $.000105$，该文第 4 节第一行仍省固定幂。
* 仅两枚右素数共有时，$J_*/Q\ll F R/S$，仍用该表第二行。
* 仅一枚右素数共有时，用 [001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md)，$J_*^2/Q\ll F^2 R$，相对指数至多
$$
          E_0-3\rho/2+\theta/2+(.5-2\sigma+\rho)_+/4
                         +(2f+\rho)/4\le-.0088 .
$$
所有重合模式用原来的位置数及 341 式 (12) 支付小 $K$。

以下 $m_0=1$。这时 $Q=ss'$ 平方自由且 $(Q,A)=1$。每个 $s,s'$ 只有除数级的表示。每个 $p\ne p'$ 又只有除数个 $g\mid p-p'$，故总位置数 $\lesssim S^2$。记
$$
       a_j=F_1(j/J_1)\mathrm e_g(\pm j\overline{pvv'}),\qquad
       b_k=\chi(k/K)\sum_{\substack{h_1,h_2\ne0\\
                           h_1s'-h_2s=\pm k}}
                   \psi_1(h_1/H)\psi_2(h_2/H),\qquad j,k>0 .
$$
各符号分别处理。$H\ll S$ 且 $(s,s')=1$ 使每个 $k$ 最多有一组表示。设 $D'=C_2 SH/K\ge1$，常数 $C_2$ 充分大。按 287 式 (4) 展开大指标 $A k$，写 $v_0\mid A$，第二列成为 $b_{v_0 m}$，另带 $\mu(v_0)\lambda_\pi(A/v_0)$。定义
$$
         \beta=D'v_0,\qquad \zeta=\log_A\beta,\qquad
                        Y=K/v_0\asymp SH/\beta .
$$
$\zeta$ 不同于左素数指数 $z$。

## 4. 一个固定指标与两个不同的第四矩

连续谱、全纯谱用 287 第 2 节的层外展开和两列普通谱大筛。$J_*,K_*\lesssim Q$，$\lambda_\pi(A/v_0)$ 仅费除数级，按 341 式 (12) 求和，相对费用 $\lesssim A^{E_0}$。以下仅考虑 Maaß 尖点谱。用 [348 式 (4)–(6)](348-fourth-moment-of-the-periodic-column.md) 的归一化，写
$$
 \mathscr P_\pi=\mathscr A_\pi(a;J_1),\quad
 \mathscr Q_\pi=\mathscr A_\pi((b_{v_0 m})_m;H^2),\qquad
 \mathbb E T_\pi=S^{-2}\sum_{\rm 位置}\langle T_\pi\rangle_Q .
$$
这是加权求和，不假定总权恰为 1。每个本原来源的旧空间内先用 Cauchy，得 $\sqrt{J_1}H$ 乘
$\langle|\lambda_\pi(A/v_0)|\mathscr P_\pi\mathscr Q_\pi\rangle_Q$。两尖点分别在相同本原来源的空间上取范数。对固定指标有
$$
        \left\langle|\lambda_\pi(A/v_0)|^2\right\rangle_Q
                           \lesssim 1+\sqrt A/Q .
$$
因为对每个 $C\mid Q$ 的未缩放向量可先提升至 $Q$，群指数 $\lesssim Q/C$，再用 [Pascadi 引理 G](https://arxiv.org/html/2404.04239#S3.SS4)，且 $(Q,A)=1$。按 $C$ 合计仅费除数界。由 Cauchy、位置数及外因子，除以 $\mathcal D_G$ 的最终费用至多
$$
 \boxed{\displaystyle
       \lesssim A^B(G/F)^{1/2-\theta}(D')^\theta
                         (\mathbb E\mathscr P_\pi^2\mathscr Q_\pi^2)^{1/2}.}
                                                                    \tag{5}
$$
这里 $R H\sqrt{F S}/D$ 给 $E_0$，固定指标给 $(.25-\sigma)_+$。$J_1$ 的缩短抵消 Bessel 界中的 $(J_*/J_1)^\theta$。

短列第四矩满足
$$
                     \mathbb E\mathscr P_\pi^4\lesssim G .           \tag{6}
$$
固定 $g,p,v,v'$，以 $q_0=pvv'\asymp S$ 为不动部分，$p'u_1u'_1\asymp S$ 为变动部分。表示数为除数级，$(q_0,g)=1$，$g^4\lesssim S$，$J_1\lesssim gS$。对这一族用 348 式 (5)，其右端首项在 $O(G S)$ 个固定标签上合计至多 $\lesssim G S^2$。末项只计实际位置，$G^2/R^2\lesssim G$，亦够。该估计不需 $j$ 对 $Q$ 互素。

若 $Y\le S$，固定 $h_1$ 后 $h_2$ 只在模 $v_0$ 的一个类中，区间长 $\ll K/S$，故 $\sum_m|b_{v_0m}|^2\lesssim H$。由 348 式 (6)，(5) 最后的根式至多 $\lesssim\sqrt{G/H}$。用 $D'\ll HS,\ 2\theta(h+\sigma)<h$ 即可。以下 $Y>S$，故 $0\le\zeta\le h+o(1)$。

**不作变换。** 先求原列的第四矩。按 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 取旧形式缩放 $D_1\mid D_0=Q/C$。令
$$
           N_1=\frac{D_1}{H^2}\sum_m |b_{v_0 D_1 m}|^2
               \lesssim \min\{\beta^{-1}+D_1/H,\ S/(H\beta)\}.      \tag{7}
$$
第一界因为 $d_1=(D_1,s)$ 必整除 $h_1$，其非零选择数 $O(H/d_1)$。之后 $h_2$ 属模 $v_0D_1/d_1$ 的一类，区间长 $\ll K/S$。第二界由每个差值最多一次和 $m\ll Y/D_1$ 即得。用 285 式 (5) 及 $D_1\le D_0$，带权 $1/D_0$ 的每份第四矩至多
$$
     \lesssim N_1^2\left(\frac1{D_0}+\frac{Y^2}{D_1^2 Q}\right)
        \lesssim\frac1{\beta^2}+\frac S{H^2\beta}+\frac{H^2}{\beta^4}.
$$
第一项中的 $D_1/H$ 还可用 $S/(H\beta)$ 截断，两者取几何平均。对 (5) 中的根式用第四矩 Cauchy 和 (6)，取 $G\le F,\ D'\le\beta$。得到相对指数上界
$$
     C_0+\theta\zeta+\mathcal R(\zeta),\qquad
     \mathcal R(\zeta)=\max\{-\zeta/2,\ (\sigma-2h-\zeta)/4,\ h/2-\zeta\}.
                                                                    \tag{8}
$$

## 5. 在 $\beta R_0^2\le S$ 时的第二个估计

只在此条件下作下列变换，即 $\zeta\le 2h-\sigma$，允许统一 $o(1)$ 误差。先将 $h_1=0$ 或 $h_2=0$ 补进 $b_k$。每条轴只有 $O(H/\beta)$ 项，因为 $(v_0,ss')=1$。由 348 式 (6) 对 $\mathbb E\mathscr P_\pi^2\mathscr Q_\pi^2$ 贡献至多
$$
                    \lesssim 1/(H\beta)+G/\beta^2.
$$
在补轴后的列上按 [317 第 4 节](317-the-paired-column.md)、[283 式 (1)–(7)](283-voronoi-on-the-difference-of-two-frequencies.md) 对模 $s$ 的 $h_1$ 类做 Poisson，再在层 $ss'$ 上作尖点变换。这里只用 $s,s'$ 互素且 $s$ 平方自由，故 $s$ 的每个因子都是层的正合因子。设 Poisson 指标为 $\ell$，$|\ell|\lesssim R_0$，置
$$
           M_*=S R_0\beta,\qquad d_1=(\ell,s).
$$
对非零指标，相位分母 $s/d_1$，导子 $(s/d_1)Q$。取 $m\asymp T\lesssim M_*/d_1$，对偶权在除去 $H$ 后前因子
$$
          \lesssim \frac{\sqrt{S d_1}}{M_*}
                     \left(\frac{M_*}{d_1 T}\right)^\theta ,
 \qquad\text{相位为}\quad
          \mathrm e_{s/d_1}
                   \left(\pm m\overline{d_1 v_0(\ell/d_1)}\right).
                                                                    \tag{9}
$$
事实上分子是 $\pm\ell v_0\overline{s'}$，另一正合因子是 $d_1s'$，相位中的 $s'$ 抵消。$R_0\ll S$，故 $\ell=0$ 是唯一分母为 1 的模式，长度尺度为 $R_0\beta$，前因子换为 $(S/M_*)(R_0\beta/T)^\theta$。尖点变化作用于整个本原提升空间。共同的 Fourier 模式按 287 第 4 节取得，在固定 $s,v_0$ 后 $m$ 的帽和 $\ell$ 的权与 $s'$ 无关。固定 $s$ 的位置若有同一 $s'$，重数 $\lesssim1$ 仍由表示数和 $g\mid p-p'$ 给出。

**先处理零模式、短列及非单位模式。** 下面各界对应 (5) 内根式的平方。零模式由 348 式 (6) 至多 $\lesssim1/(R_0\beta)$，因为 $G R_0\beta\lesssim GH\ll S$。对 $\ell\ne0$，固定 $d_1$，加性正交在长 $T$ 上给系数平方和 $\lesssim (T+S/d_1)R_0/d_1$，模 $s/d_1$ 中逆元的重数有界。因而用 (9) 和 348 式 (6) 得
$$
 \begin{array}{ll}
 T\le S/d_1: &
 \displaystyle \lesssim \frac{(1+G/d_1) S^{2\theta}}
                   {d_1 R_0^{1-2\theta}\beta^{2-2\theta}},\\[4pt]
 T\ge S/d_1,\ d_1>1: &
 \displaystyle \lesssim\frac1{d_1\beta}+\frac{G R_0}{d_1^2}.
 \end{array}                                                         \tag{10}
$$
第一行中用 $T\gtrsim1$，第二行用 $T^{1-2\theta}$ 单调及 $d_1\gg R$。在 (5) 中 $\sqrt G$ 与 $(G/F)^{1/2-\theta}$ 的乘积至多 $\sqrt F$，$D'\le\beta$。上述各项连同轴项和第 4 节 $Y\le S$ 的项，所需的相对指数分别由以下三者控制
$$
 \begin{aligned}
 B+f/2&\le-.0114,\\
 B+f/2+\theta\sigma-(1/2-\theta)r_0&\le-.0123,\\
 B+\theta(2h-\sigma)+(f+r_0-2\rho)/2&\le-.0143 .
 \end{aligned}                                                       \tag{11}
$$

**单位模式长列。** 取 $d_1=1,\ T\ge S$。写 $X=R_0\beta,\ \gamma=T/(SX)\lesssim1$。对偶列变成 $c_m=H_1(m/T)C_s(m)$，$C_s$ 如 [349 第 1 节](349-inverse-twists-with-a-squarefree-modulus.md)，$v=v_0$。相应根式的平方至多
$$
         \lesssim\frac{\gamma^{1-2\theta}}\beta\,
                \mathbb E\mathscr P_\pi^2\mathscr A_\pi(c;T R_0)^2 .
$$
因为 $S T R_0/M_*^2=\gamma/\beta$。现在改按 $s$ 固定，将 $s'$ 扩到全族，应用 349 式 (1)。由 $X R_0\le S$ 及 $v_0R_0\le X$，得
$$
    \mathbb E\mathscr A_\pi(c;T R_0)^4
          \lesssim\max(1,\beta^2,X^2/\sqrt S,X^3/S)+1/(\gamma\beta).
$$
再由 (6) 和 Cauchy 付 $G^{1/4}$，$\gamma^{(1-2\theta)/2}$ 足以支付 $\gamma^{-1/4}$。代入 (5) 后的相对指数至多
$$
         C_0+\theta\zeta+\mathcal L(\zeta),\qquad
     \mathcal L(\zeta)=
       \max\{0,(3\sigma-4h)/8,(2\sigma-3h+\zeta)/4\}.               \tag{12}
$$
这一步只对 $c_m$ 使用全体 $s'$，(6) 中按 $pvv'$ 求和的第四矩已在另一个 Cauchy 因子内完成。

## 6. 连续参数的封口与余式

取 (8) 和第 5 节全部费用上界的较小者。由 (11)，只需在 $\zeta\le2h-\sigma$ 时控制 $\min(\mathcal R,\mathcal L)$，较大 $\zeta$ 则控制 $\mathcal R$。在 (8) 的三个分支中，前两个加上 $\theta\zeta$ 后都非正。第三个为 $h/2-(1-\theta)\zeta$。它在 $\zeta\ge2h-\sigma$ 取左端，在较小区间则分别与 (12) 的三条直线相交，允许交点移出原区间来做上界。所得四个数满足
$$
 \begin{aligned}
        C_0+\theta h/2 &\le-.0146,\\
        C_0+\theta h/2+(1-\theta)(3\sigma-4h)/8 &\le-.0067,\\
        C_0+h/2-(1-\theta)(h-2\sigma/5)&\le-.00116,\\
        C_0+h/2-(1-\theta)(2h-\sigma)&\le-.002 .
 \end{aligned}                                                       \tag{13}
$$
这里 (11)、(13) 只用 (2) 与以下线性约束，均按实数成立
$$
 \begin{gathered}
 x\ge .13938,\quad 2x+.2495\le\nu\le1-3x,\quad
 .5495\le q\le.5625,\quad \nu\le q+.00021,\quad f\ge.0303,\\
 .037\le\rho\le.0515,\qquad 2.6(\nu-2x)+2q-3\rho\ge1.5993 .
 \end{gathered}
$$
最后一条用 $\nu-2x\ge w$。若 $w\ge.265$，以 $q\ge.5495,\rho\le.0515$ 即够；否则用 $2q-3\rho\ge2\pi-\eta$。逐条的有理数线性证明见 [InnerRight.lean](InnerRight.lean)。小幂损失先选在以上余量之下，再按 341 的两个平方还原。于是得到 (1)。

把 $\mathcal V_6^{(344)}$ 中 $\rho\le .0515$ 的整格估去，余下仍用原 $\mu(e)$、原 $5!$ 重数，得
$$
    \boxed{\displaystyle
      I(A)=2\mathcal H_4^{(344)}(A)+
             \mathcal V_6^{(350)}(A)/60+O(A L^{-1/2}).}             \tag{14}
$$
新的六素数项只含 $r>A^{.0515}$ 的代表点，$j_0=e/r<A^{.011}$，且 $r$ 唯一。过渡格按代表点分配，实际尺度允许原有的 $o(1)$。例如 $x=y=z=t=u=.146,\ w=.27,\ \pi=.5,\ \eta=\rho=.0625$ 仍有 $E_0=0$，这里的上界未给出节省。四素数项也尚未解决。

## 7. 复验

从根目录运行 `python -B -X utf8 collab/codex/check_350.py`。[脚本](check_350.py) 在 264,496 组提升后的相位上检查了 793,488 组补全同余，其中 172,432 组可直接与原相位比较，另有 92,064 组 $(c,g)>1$。还核对 88,672 组双极点分母、1,168 组非空差值倍数块和 4,921 组参数的 29,526 个费用值。倍数块中有 188 组缩放同时含两侧素因子。

锁定的 Lean 4.36.0 及 Mathlib 复编通过，共 20 条局部定理，含 [TwoRight.lean](TwoRight.lean) 原有 8 条和本次新增 12 条。无警告，所用公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。连续参数由 Lean 证明，有限同余复验不替代谱平均、尖点变换和 (14) 的书面论证。
