# 在右侧替换时把 $e$ 留在平方内

本篇处理 [290 第 6 节](290-centered-prime-windows.md) 的 $w=.658$ 检验窗。采用同一批整数标签，改动第一次方差的分组。以前将 $e$ 并入公共模数，本次让 $e$ 在平方内独立出现，改用 $p_1$ 作短素数。这样仍能对光滑余因子作两次补全。以下是**依赖已列谱界和前文色散步骤的书面推导**。Lean 只核对公因子分解和指数不等式。

## 1. 要估计的和

沿用 290 的记号，$L=\log(2A),\ h=\lfloor A^{63/64}\rfloor,\ U=\lfloor A^{1/16}\rfloor$。$a,p_1,p_2,p_3,b$ 为素数，$e$ 为正整数，$p_1<p_2<p_3,\ v=p_1p_2p_3,\ n=av,\ h<n<A-h,\ v>U,\ p_3^2<v,\ (n,A)=(be,A)=1$。设
$$
 (\alpha,x,y,z,\pi,\eta)=\log_A(a,p_1,p_2,p_3,b,e),\quad
 w=y+z,\quad \nu=\alpha+x,\quad q=\pi+\eta .
$$
仍取 $\alpha\in[.199,.201],\ \pi\in[.479,.481],\ \eta\in[.059,.061]$，$.134<x<y<z<.344$。记 $D_Q(n)=\mathbf1_{Q\mid A-n}-\mathbf1_{(n,Q)=1}/\varphi(Q)$。对仅依赖 $e$ 的 $|\lambda_e|\le1$，要证对每个充分大的偶数 $A$ 和任意固定 $J>0$，
$$
 S^\circ(\mathcal H)=
 \sum_{\mathcal H} (\log v)(\log b)\lambda_e D_{be}(n)
             \ll_J A L^{-J}. \tag{1}
$$

先取 $\mathcal H$ 为六个坐标各在
$$
                  (.199,.143,.321,.337,.481,.061)
$$
上下 $10^{-4}$ 的闭邻域内，与以上基本范围相交。可取 $\lambda_e=\mathbf1_{e\ {\rm prime}}\mu(e)$。这个窗上只使用谱四阶矩。第 5 节再考虑 290 剩余的 $.656<w<.661$ 整段，在给定充分条件的子集上使用同一方法。

## 2. 替换 $b$ 的新方差

记 $p=p_1,\ m=ap_2p_3$，$p\asymp N,\ m\asymp M,\ b\asymp B,\ e\asymp E$。$MN\asymp_{\log} A$ 表示相差至多固定对数幂，先用 290 第 2 节的移位和调和矩处理端带。取 $F=\lfloor A^f\rfloor$，检验窗固定 $f=.141$。对照 290 式 (3)，展开粗糙指标与 $M_F(b)$，写
$$
  l=[d_0,\sigma],\qquad b=lk,\qquad
  l\asymp P,\ k\asymp K,\ PK\asymp B,\quad t=\log_A P\le f+o(1).
$$
$d_0\le F$，$\sigma\le A^{o(1)}$ 来自截断容斥。$P=1$ 时允许单独的 $l=1$。右标签的权 $\lambda_e$ **留在平方内部**。$d_0,\sigma$ 的分解权并入外列 $l$。对 $\log v$ 的三项分别处理，在 $p$ 上分部求和。需要以下方差，$D>0$ 任意固定：
$$
 \mathcal V=\sum_{\substack{l\asymp P\\(l,A)=1}}
 \sum_m\psi(m/M)
 \left|\sum_{p,e,k}\alpha_p\lambda_e W(k/K)
       D_{lek}(pm)\right|^2
   \ll_D \frac{MN^2}{P}L^{-D}. \tag{2}
$$
短列 $\alpha_p$ 是不整除 $A$ 的素数子区间指标，$(ek,A)=1$，$e$ 取一个区间。$\psi$ 非负、在 $m$ 块上至少为 1，$W$ 及 $\psi$ 为固定紧支于正半轴的光滑帽，允许导数花固定对数幂。$W$ 可由硬截断的光滑逼近得到。对固定分格后 $l,m$ 的外权平方和 $\ll PM L^{O(1)}$，故 (2) 由 Cauchy 足以给线性差和任意对数节省。

**所用尺度**（允许固定余量内的 $o(1)$ 扰动）为
$$
 .1405\le x\le .145,\qquad 0\le t\le f\le x-.00005 .
$$
有 $P/N\le A^{-.00005+o(1)},\ PEK/M\le A^{-.313+o(1)}$。旧取法要求 $f+\eta<\alpha$，在检验中心 $.141+.061>.199$，无法用相同的 $F$。

### 2.1 完整周期及大公因子

把 $j_i=e_i k_i$，$\delta=(j_1,j_2)$，$d=l\delta,\ u_i=j_i/\delta,\ \mathcal L=d u_1u_2$。展开平方并保留 $(p_i,lj_i)=1$。按 [270 完整周期](270-the-common-modulus-and-the-right-prime.md)，中心化后一个完整周期的平均为
$$
 \mathcal L^{-1}
     (\mathbf1_{p_1'\equiv p_2'\bmod d}-1/\varphi(d)),
$$
其中 $p_1',p_2'$ 表示短素数的两份副本，避免与原 $p_2$ 混淆。两混合项及双中心按单位指示展开，格点误差合计 $\ll A^{o(1)}N^2 EK$，相对费用为 $A^{o(1)}PEK/M$。

取 $\Delta=L^{C_1}$。对 $\delta\le\Delta$ 有 $d<N/2$。在每个短列删去整除自身 $j_i$ 的素数只动 $O(L)$ 项。令 $V_d$ 为短列在模 $d$ 的单位类上减均值后的平方和。两列内积至多 $O(V_d+L^2)$。照 [013 式 (7)](shift_gram/013-all-log-prime-reduction.md) 按本原导子分段。小导子用 Siegel–Walfisz，大导子 $r\asymp R$ 费用 $\ll L^2(N^2/R+NR)$。因 $2P\Delta/N$ 有固定幂节省，$\sum_{d\le2P\Delta}V_d\ll_H N^2 L^{-H}$ 对任意固定 $H$ 成立。尺度常数可相应放大。

此处 $j_i$ 不再唯一分解，不能直接套用 013 的无重数求和。$j_i$ 的总权至多 $\tau(j_i)L^{O(1)}$。由 $\tau(\delta u)\le\tau(\delta)\tau(u)$ 及调和除数矩，对固定 $l,\delta$ 有
$$
 \sum_{(j_1,j_2)=\delta}
 \frac{\tau(j_1)\tau(j_2)}{\mathcal L}
 \ll \frac{\tau(\delta)^2 L^{O(1)}}{l\delta}.
$$
小 $\delta$ 此处损失是固定对数幂，可后选 $H$ 支付。大 $\delta$ 的均值按 $O(N^2/d+N)$ 个相容对及 $O(N^2/\varphi(d))$ 的中心估计，费用
$\ll L^{O(1)}(MN^2/(P\Delta)+MN)$。这里用 $\sum_{\delta>\Delta}^{O(EK)}\tau(\delta)^2/\delta^2\ll L^{O(1)}/\Delta$。

大 $\delta$ 的真乘积用 $X_i=|A-p_i'm|>0$。每列标签由 $X_i$ 的固定个数的除数确定。对两列的除数幂乘积先用两平方和控制，固定第一列对应的 $p_1',m$ 后，从 $X_1$ 选 $l,\delta$，再有 $O(1+N/(P\Delta))$ 个 $p_2'$。对称项相同。移位矩按 $p_i'm$ 合并，用固定阶除数矩及 $MN\asymp_{\log} A$。相等短素数的真乘积与真均值共 $O(MN L^{O(1)})$。先完成周期内的中心抵消，再在真乘积减真均值中删去相同短素数。

### 2.2 约去 $\delta$，保留可补全的整数列

固定 $\delta\le\Delta$，记
$$
   g_i=(e_i,\delta),\quad d_i=\delta/g_i,\quad r_i=e_i/g_i .
$$
则 $(r_i,d_i)=1$，所以
$$
 \delta\mid e_i k_i\iff d_i\mid k_i,\qquad
 k_i=d_i v_i\quad\Longrightarrow\quad u_i=r_i v_i. \tag{3}
$$
这一步无需 $(e_i,k_i)=1$。$\lambda_{e_i}$ 留在 $r_i$ 的标签中，$v_i$ 仍带尺度 $K/d_i$ 的光滑权。分解只需固定 $g_i\mid\delta$ 和 $r_i$ 的单列互素条件。相容时
$$
 p_1'-p_2'=d h_0\ne0,\quad (p_2'r_1v_1,p_1'r_2v_2)=1,
 \quad p_i'm\equiv A\bmod d r_i v_i .
$$
因为 $p_1'\ne p_2'$ 且短素数都超过 $d$，合并单位条件恰好包含两份自身互素条件及 $(u_1,u_2)=1$。

对 $p_0\mid A$，$p_0\nmid d p_1'p_2'r_1r_2$。故 [279 第 3 节](279-removing-the-shift-primes-before-completion.md) 的交替排除可以仅作用于 $v_1,v_2$。在 $p_0\mid v_1$ 的格点内，第一条同余强制 $p_0\mid m$，第二条同余可约去 $p_0$，均值也同倍缩放。每个末项有
$$
 Z=Z_1 Z_2\mid A,\qquad A'=A/Z,\qquad M'=M/Z .
$$
若 $Z>A^\xi$，固定变换标签，真项和真均值分别 $\ll A^{o(1)}(M/Z)(N^2/P+N)$。计数同 279 式 (6)，此处 $r_i$ 也由对应 $|A'-p_i'm'|$ 的除数选出，不单独乘 $E^2$。变换标签数 $\le\tau(A)^2$，先支付此尾项，再作后续分离。

## 3. 两次补全与非零频率的费用

只剩 $Z\le A^\xi$。对 279 末步保留的单列排除条件作容斥。以原尺度表示为 $v_i=Z_i w_i v_i'$，$w_1w_2\mid Z,\ (w_1w_2,A')=1$。两列光滑尺度为 $D_i=K/(d_i Z_i w_i)$，置
$$
 r=p_2' r_1 w_1,\quad s=p_1' r_2 w_2,\quad
 T=NE,\quad H_0=PE^2K^2/M,\quad Y_0=NH_0/P .
$$
因 $(r,s)=(rs,A')=1$，固定指标与谱层互素。以下 $\lesssim$ 允许 $A^{O(\xi)+\epsilon}$ 及固定对数幂。$\log_A H_0=x+2q-t-1+o(1)\ge.07605+o(1)$。在 $m'$ 上作 Poisson，真均值对应零频率，余下 $0<|h|\lesssim H_0$。提出 $M/(PE^2K^2)$，有理相位为
$$
       {\rm e}_{s v_2'}(A'h_0h\,\overline{r v_1'}).
$$
这里 $\mathrm e_c(t)=\exp(2\pi i t/c)$。实相位和 Poisson 权在 $v_i'/D_i$ 上的有限阶导数至多 $A^{O(\xi)} L^{O(1)}$，因为原完整周期量级为 $PE^2 K^2/\delta$，$MN\asymp_{\log}A$。按 279 式 (7) 前的 Fourier 分离处理。

在 $y'=|h_0h|\asymp Y'\lesssim Y_0$ 上合并系数为 $c_{y',r,s}$。有
$$
 \sum_{r,s}\sum_{y'\asymp Y'} |c_{y',r,s}|^2
 \ \lesssim\ N P E^2 Y'=T^2 H_0\,(Y'/Y_0). \tag{4}
$$
固定 $r,s,y'$ 后从其除数取回 $p_i',r_i,h_0,h$，差式唯一确定 $l$。反向计数先选 $p_1',l,e_1,e_2,y'$，分解 $y'$ 后 $p_2'$ 已定。单个位置的重数至多 $A^{o(1)}$ 乘前述小尺度损失。这里 $E^2$ 已在 (4) 中支付。

对 $v_1'$ 作第二次 Poisson，得到
$$
 \sum_{(c,r)=1} W_2(c/D_2)\frac{D_1}{sc}
   \sum_j\widehat W_1(jD_1/(sc))\,S(\pm A'y'\bar r,j;sc).
$$
零频按 Ramanujan 和估计，固定 $r,s,y'$ 时 $\lesssim K$。用 (4) 的同一标签计数，乘回第一轮系数后，相对 $MN^2/P$ 仅费
$$
 H_0/K=PE^2K/M,\qquad
 \log_A(PE^2K/M)\le .145+.481+2(.061)-1+o(1)=-.252+o(1).
$$
这里比混合项多一个 $E$。

非零频率令 $|j|\asymp J_0\lesssim T$，$q_*=rs$ 在 $T^2$ 的小幂邻域内。$D_1\sqrt r\lesssim K\sqrt T$，$J_0^2/q_*\lesssim1$，$Y_0/q_*\lesssim K^2/A$，后者指数至多 $-.038$。Bessel 参数的平方为
$$
 \left(\frac{4\pi\sqrt{A'Y'J_0}}{s\sqrt r D_2}\right)^2
    = A^{O(\xi)+o(1)}\,\frac{Y'}{Y_0}\frac{J_0}{T}.
$$
按 [274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 及 [moments/001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的两尖点四阶矩，权的分离同 279 式 (8)。小 Bessel 参数在平方中多付 $(Y_0/Y')^{2\vartheta}(T/J_0)^{2\vartheta}$，由 (4) 的 $Y'/Y_0$ 与短列长度 $J_0$ 吸收，$\vartheta=7/64$。对 $\lesssim T^2$ 个 $r,s$ 作 Cauchy，得到未乘回第一轮系数前的平方上界
$$
 \lesssim A^\vartheta(1+\sqrt A/T^2)^{1/2}
       (K^2 T)\,T\,T^2\,(T^2H_0).
$$
相对目标的归一化分母为 $(K^2T^2)^2$。故非零项 $\mathcal V_*$ 满足
$$
 \frac{|\mathcal V_*|^2}{(MN^2/P)^2}
 \lesssim A^\vartheta(1+\sqrt A/T^2)^{1/2}\frac{T^2H_0}{K^2}
 \lesssim A^{-1+\vartheta}(1+\sqrt A/T^2)^{1/2}N^3E^4P. \tag{5}
$$
指数在小损失前为
$$
 -1+7/64+3x+4\eta+t+\max(0,1/4-x-\eta)
 =-.640625+2x+3\eta+t\le-.022675 .
$$
因此可先分出大 $Z$ 的费用，再选足够小的 $\xi,\epsilon$。这给出 (2) 的条件推导。对第 1 节闭窗取 $t\le.141+o(1)$，最坏指数为 $-.030425$。

## 4. 右侧换成合数后

由 (2) 和 [290 第 2 节](290-centered-prime-windows.md)，对 $z_0=\exp(L/(\log(2L))^2)$，记
$$
 C_F(b)=M_F(b)\mathbf1_{b\ {\rm composite,\ squarefree},\
                       P^-(b)>z_0,\ P^+(b)<b/F}.
$$
仍保留单位中心，真素数 $b$ 的贡献等于 $-C_F(b)$ 的贡献加 $O_J(AL^{-J})$。右侧 $\log b$ 可拆成 $\log l+\log k$。粗糙截断、平方因子和穿界的费用按 290 第 2 节在真项和中心分别支付。

在 $.656<w<.661$，$y\notin[.283,.316]$，$z<.344$ 时有 $.316<y\le.3305$，且 $\nu\le.344$。若
$$
       .1405\le x\le .145,\qquad
       .14\le f\le x-.00005,\qquad
       \nu+f\ge\pi+.0002, \tag{6}
$$
可按 [276](276-using-composite-divisors-of-the-right-variable.md) 的前缀规则唯一选定 $d\mid b,\ f\le s_d=\log_A d\le.241$。确有这样的除数。最大素因子若大于 $A^{.241}$，取补因子。若有素因子在要求的区间则直接可用。否则所有素因子小于 $A^f$，按序乘到首次达到 $A^f$，指数小于 $.290$，若超过 $.241$，补因子指数在 $(.189,.240)$ 内。

写 $b=dV,\ be=l' r_0 s_0$。按下表使用 276 及 [280 第 3 节](280-removing-the-fifth-order-on-the-prime-window.md) 的第二次方差，$\beta=\log_A(ur_0),\ \sigma=\log_A s_0$。

| $s_d$ | $u$ | $(l',r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $[f,.166]$ | $ap_1$ | $(V,1,de)$ | $(\nu,s_d+\eta)$ |
| $(.166,.205]$ | $p_2$ | $(V,e,d)$ | $(y+\eta,s_d)$ |
| $(.205,.241]$ | $ap_1$ | $(Ve,1,d)$ | $(\nu,s_d)$ |

第一行的 $\beta+\sigma-q$ 正是 $\nu+s_d-\pi$。后两行分别至少为 $.001$ 和 $.0025$。三行都满足 290 式 (6) 及其后两条低频、零频检查。第一行在小公因子段把 $e$ 并入 $d$，只需 $d$ 粗糙，合并后不要求平方自由。第二行要先处理 $p_2,p_3$ 的次序边界。第三行的 $Ve$ 以除数幂控制标签。合回时 $\lambda_e$ 从不单独求平均。

第 1 节闭窗中 $\nu+f-\pi\ge .199+.1429+.141-.481=.0019$ 且 $x-f\ge.0019$，所以用同一个 $f$ 已能通过 (6)。这给出 (1) 的条件性证明，包含仅留素数 $e$ 的情况。原来 [moments/012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 在中心点的最优费用为 $+.002$，这里使用了不同的平方次序。

## 5. 代回第三段，保留条件相容的权重

以下 $\mathcal R_3$ 专指 290 式 (8) 中的 $.656<w<.661$ 那一段，仍有 [280 式 (2)](280-removing-the-fifth-order-on-the-prime-window.md) 和 [282 式 (1)](282-the-remaining-three-prime-windows.md) 的全部条件。头两段不作改动。限制到 $n\ge A/L^{C_0}$，于是 $.9999\le\alpha+x+w\le1$ 对充分大 $A$ 成立，且 $x\le.145$。

* 在 $x\ge.1405,\ \alpha+2x\ge\pi+.0003$ 的部分，按 $x$ 每 $.00005$ 一格，取 $f$ 为该格左端减 $.00005$。于是 $x-.0001\le f\le x-.00005$，自动满足 (6)。每格先固定 $F$，不在方差内部改变它。
* 另一条可以使用的条件为 $6x+2q\le1.927$。照 290 第 4 节的跨层混合矩，有 $-2+7/96+6x+2q\le-1/12000$。这次 $x$ 允许到 $(1.927-2(.538))/6$。补全零频指数至多 $-.072$，低频指数至多 $-.037$，其余条件见 `inner_sixth`。这里依赖 [moments/011 式 (1)](moments/011-smooth-indices-at-arbitrary-levels.md)，这一输入没有用于第 1 节闭窗。

**按原标签切分。** 先按第二条取走符合的部分，再对余下满足第一条的标签作右侧替换。重叠只计一次。新增两条跨列阈值的穿界可以在首次替换前支付。物理格相对宽度 $\delta_0=L^{-C_2}$。第一条固定 $a,p_1$ 后，$b$ 在相对宽 $O(\delta_0)$ 的区间内，真行有 $ap_1\mid n,\ b\mid A-n$。两模互素且 $ap_1b\le A^{.827}$，故母整数至多 $O(A/(ap_1b))$。第二条固定 $p_1,e$ 后，$b$ 同样在一个窄带内，用 $p_1\mid n,\ be\mid A-n$ 和 $p_1be\le A^{.687}$。若不互素，由 $(n,A)=1$ 不可能有真项。两种情形先对 $b$ 求倒数和，得到 $O(\delta_0+A^{-.479})$，其余变量只费调和和。对中心直接从 $1/\varphi(be)$ 的调和上界和相应左侧倍数计数出发，用 Cauchy 及固定阶除数矩支付权重。单槽端点直接切开。这样处理不在平方后添加跨列条件。

**两个可用的结论。** 取完整 $e$ 窗及 $\lambda_e=\mu(e)$，记 $\Sigma_3$ 为 280 式 (2) 真和。

1. 若只按 $x$ 和左侧标签划分，$x\le.1405$ 时第二条在整窗成立，$x\ge.14115$ 时第一条在整窗成立。因此按 [270 式 (10)](270-the-common-modulus-and-the-right-prime.md) 恢复中心后，
   $$
    \Sigma_3(\mathcal R_3)=
       \Sigma_3(\mathcal R_3,\ .1405<x<.14115)+O_J(AL^{-J}). \tag{7}
   $$
2. 若按两条精确阈值分，先在 $\mathcal R_3$ 上恢复完整中心，再在 $D_{be}$ 内切分。令
   $$
    \mathcal E=\mathcal R_3\cap
      \{6x+2(\pi+\eta)>1.927,\quad\alpha+2x<\pi+.0003\}.
   $$
   则有
   $$
      \Sigma_3(\mathcal R_3)=S^\circ(\mathcal E)+O_J(AL^{-J}). \tag{8}
   $$
   第一条不等式及 $q\le.542$ 已强迫 $x>.1405$。在余下部分，联立这两条不等式及中央带有
   $$
    .1405<x<.14115,\quad .6591<w<.6605,\quad
    \alpha<.2003,\quad \pi>.48022,\quad \eta>.05905 .
   $$
   在 (8) 中保留中心。$\mathcal E$ 依赖 $e$，所以不能再对这个集合单独使用 270 式 (10)。舍去中央带外的费用也计入误差，上述范围只用来描述中央带上的剩余式。

两式均为依赖前述解析输入的局部推论，代回 290 式 (8) 时仍乘原系数 2，不能把第三段的改变直接当成 [291](291-marked-cofactor.md) 中 $P(A)$ 全窗的抵消。

## 6. 还剩的例子和核验

取中心
$$
 (\alpha,x,y,z,\pi,\eta)=(.199,.1408,.322,.3382,.481,.061).
$$
有 $w=.6602$，$\pi-\alpha-2x=.0004$，第 4 节的 $f$ 下界大于上界。跨层矩的原始费用 $-2+7/96+6x+2q=103/60000>0$。两者即使去掉预留余量仍有缺口。下一处局部目标是对这个中心上下 $10^{-5}$ 的六维闭窗与基本范围的交，在每个充分大的偶数上取得 (1)，尤其要保留 $e$ 仅取素数时的中心。不宣称存在位于这些极限坐标的整数组合。

[Lean 局部引理](InnerDivisor.lean) 与 [复验程序](check_292.py) 在仓库根运行。

```powershell
python -B -X utf8 collab/codex/check_292.py
```

以锁定的 Lean 4.36.0 和 Mathlib 复编 290 的 11 条和本篇新增的 7 条。`inner_factor` 对任意正整数 $\delta$ 验证 (3)，其余 6 条验证实数指数条件与剩余范围。公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。另用整数核对 64,000 组三元组和有理数窗口端点。脚本没有验证解析估计或冻结命题。
