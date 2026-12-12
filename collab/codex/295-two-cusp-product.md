# 两个尖点上的 Selberg 恒等式与右侧截断

## 目标

保留 [290 第 1 节](290-centered-prime-windows.md) 的 $A,h,U,a,p_1,p_2,p_3,b,e,v,n$，$\alpha,x,y,z,\pi,\eta,w$ 和 $S^\circ$。具体为 $a,p_1,p_2,p_3,b$ 素数，$p_1<p_2<p_3$，$v=p_1p_2p_3>U=\lfloor A^{1/16}\rfloor$，$p_3^2<v$，$n=av$，$h=\lfloor A^{63/64}\rfloor<n<A-h$，$(n,A)=(be,A)=1$，$e$ 为正整数。取
$$
 (\alpha,x,y,z,\pi,\eta)=\log_A(a,p_1,p_2,p_3,b,e),\qquad w=y+z.
$$
本篇的基本范围为
$$
 .199\le\alpha\le.201,\quad .479\le\pi\le.481,\quad .059\le\eta\le.061,
 \qquad .134<x<y<z<.344.
$$
对每个充分大的偶数 $A$、任意仅依赖 $e$ 且 $|\lambda_e|\le1$ 的权和任意固定 $J>0$，目标为
$$
 S^\circ(\mathcal H)
 =\sum_{\mathcal H}(\log v)(\log b)\lambda_e
 \left(\mathbf1_{be\mid A-n}-\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
 \ll_J A(\log(2A))^{-J},                                              \tag{1}
$$
其中 $\mathcal H$ 分别取基本范围与以下条件的交
$$
 \begin{array}{ll}
 {\rm I}. & .647\le w\le.667,\\
 {\rm II}. & .583\le w\le.606,\quad .316\le z\le.3355 .
 \end{array}                                                         \tag{2}
$$
允许再将六个坐标分别限于任意子区间。特别地，I 包含 [292 第 6 节](292-inner-divisor.md) 的整个闭检验窗和该文式 (8) 的右侧支撑。以下给出依赖前文色散步骤的书面证明。独立核验的范围列于篇末。

## 1. 两个尖点，合并两个频率

将 [028 第 1 节](028-selberg-fixed-index.md) 从同一尖点推到 [moments/001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 中的一对尖点。记 $\vartheta=7/64$，这里用 $X\ge2$ 作规模参数，$a,r,s$ 暂为任意正整数，$q=rs,\ (r,s)=(a,q)=1$。令 $m\asymp M,n\asymp K$ 取正整数，$|\alpha_m|\le1$，$\beta_n$ 为任意复数。算术尺度与 $Z,Z^{-1}$ 均至多为 $X$ 的固定幂，$M,K\ge1/2$。令 $\Phi$ 光滑支于 $x\asymp Z$，尺度化导数有界。定义 $S(u,v;C)=\sum_{t\bmod C}^*{\rm e}((ut+v\bar t)/C)$。下式对两个符号均成立
$$
 \begin{aligned}
 &\left|\sum_{m,n}\alpha_m\beta_n\sum_{\substack{s\mid C\\(C,r)=1}}
 \frac{S(a n\bar r,\pm m; C)}{\sqrt r\,C}
 \Phi\!\left(\frac{4\pi\sqrt{amn}}{\sqrt r\,C}\right)\right|\\
 &\quad\ll_\epsilon X^\epsilon(1+Z+Z^{-2\vartheta})
    \sqrt M\,\|\beta\|_2
    (1+\sqrt a/q)^{1/2}(1+MK/q)^{1/2}.                             \tag{3}
 \end{aligned}
$$
$\bar r$ 在每一项中都是相应模数的逆元。实际应用中 $Z$ 的上端和所需有限阶导数可带任意小幂的损失。式 (3) 在两个频率长度之积较短时很有用。

**降模。** 由 [Selberg 恒等式，Xi 的初等证明](https://arxiv.org/abs/2306.16929) 及其 Möbius 反演，
$$
 S(u,v;C)=\sum_{d\mid(u,v,C)}d\,S(1,uv/d^2;C/d),\qquad
 S(1,xy;c)=\sum_{v\mid(x,y,c)}\mu(v)v\,S(x/v,y/v;c/v).
$$
第二式代回第一式按除数乘积合并即可。第一式取 $u=a n\bar r$ 与 $\pm m$，得 $d\mid(an,m,C)$。写
$$
 d_a=(d,a),\quad d_0=d/d_a,\quad k=(m/d)(n/d_0).
$$
有 $(d_0,a/d_a)=1,\ d_0\mid n$。第二式取 $x=(a/d_a)\bar r,\ y=\pm k$，其中 $v\mid(a/d_a,k,C/d)$。设
$$
 C'=C/(dv),\qquad b'=a/(d_a v),\quad j=k/v,\qquad
 \kappa=(s,dv)=(s,d_0),\quad s'=s/\kappa .
$$
保留 $(dv,r)=1$。原模数要求恰是 $s'\mid C',\ (C',r)=1$，$\bar r$ 约到模 $C'$ 仍是逆元。相应和为 $S(b'\bar r,\pm j;C')$，总前因子为 $\mu(v)/(\sqrt r\, C')$，且
$$
 amn=(dv)^2 b'j.
$$
因此测试函数无需改变。$C'$ 可取所有符合上述条件的整数。这里使用的层是 $q'=rs'=q/\kappa$，仍有 $(q',b')=1$，也允许 $s'=1$。

**固定指标与大筛。** 对固定的 $d,d_a,v$，合并 $j$ 的系数记为 $c_j$，长度 $J_0\asymp MK/(d d_0 v)$。一旦 $j$ 固定，用 $vj=(m/d)(n/d_0)$ 及除数界得
$$
 \|c\|_2^2\ll_\epsilon X^\epsilon\frac M d
      \sum_{\substack{n\asymp K\\ d_0\mid n}}|\beta_n|^2 .             \tag{4}
$$
有项时 $d\ll M$。按 [Pascadi 的引理 B 式 (3.12)](https://arxiv.org/html/2404.04239#S3.E12) 取层 $q'$、尖点 $\infty$ 和 $1/s'$，广义模数为 $\sqrt r\,C'$，两处的 $\mu(\mathfrak a)$ 均为 $1/q'$。固定指标 $b'$ 在 $\infty$。按同文[命题 E 和引理 G、H](https://arxiv.org/html/2404.04239#S3.SS4)，对谱高或全纯权上限 $V\ge1$，两列的归一化平方和分别至多
$$
 (XV)^\epsilon V^2(1+\kappa\sqrt a/q),\qquad
 (XV)^\epsilon V^2(1+MK/q)\|c\|_2^2
$$
乘固定常数。第二列用了 $J_0/q'\ll MK/q$。这些界同样包括旧形式和连续谱。异号时所需的两边范数相同。Cauchy 后，按 [moments/001 第 4 节](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的 Bessel 变换界合计 $V$，费用 $\ll X^\epsilon(1+Z+Z^{-2\vartheta})$。这里 $\vartheta$ 只用于小变换参数。

**累加降模项。** 固定 $d_a,v,\kappa$。第一列平方根最多多付 $\sqrt\kappa$。由 (4)，剩余求和满足
$$
 \sum_{\substack{d_0\ll M\\\kappa\mid d_0}}\frac1{\sqrt{d_0}}
  \left(\sum_{d_0\mid n}|\beta_n|^2\right)^{1/2}
 \ll_\epsilon \frac{X^\epsilon}{\sqrt\kappa}\|\beta\|_2.
$$
这是 Cauchy、$\sum_{\kappa\mid d_0\ll M}1/d_0\ll\log(2X)/\kappa$ 和逐 $n$ 的除数界。两因子抵消。$d_a,v$ 是 $a$ 的除数，$\kappa$ 是 $s$ 的除数，至此得到 (3)。不需要 $(m,q)=1$ 或 $(n,a)=1$。

## 2. 将 $F$ 提到 $\lfloor A^{.149}\rfloor$

回到开头记号。先用 [290 第 2 节](290-centered-prime-windows.md) 的移位矩及调和矩去掉 $\min(n,A-n)<A/L^{C_0}$，再以相对宽度 $L^{-C_1}$ 做物理分格，$L=\log(2A)$。沿 290 式 (3) 展开 $M_F$ 及 $P^->z_0=\exp(L/(\log(2L))^2)$ 的截断容斥，写 $l_0=[d_0,\sigma_0],\ b=l_0 k$，有
$$
 t=\log_A l_0\in[0,.149+o(1)],\qquad
 \log_A K=\pi-t+o(1),\quad k\asymp K.
$$
两段一律取 $a$ 作短素数，$a\asymp N$，$m=p_1p_2p_3\asymp M$，$NM\asymp_{\log}A$。在第一轮 Cauchy 前，按下表选择公共模数 $l\asymp P$ 及留在内和中的整数 $r_0\asymp R$。令 $T=NR$。

| $t$ | $l$ | $r_0$ | $\log_A P$ | $\log_A T$ |
|---|---|---|---|---|
| $[0,.120]$ | $e l_0$ | $1$ | $t+\eta$ | $\alpha$ |
| $(.120,.149+o(1)]$ | $l_0$ | $e$ | $t$ | $\alpha+\eta$ |

对每段，所需的方差是
$$
 \sum_{l\asymp P,\,(l,A)=1}\sum_m\psi(m/M)
 \left|\sum_{a,r_0,k}\alpha_a\lambda'_{r_0}W(k/K)D_{lr_0 k}(am)\right|^2
 \ll_D (MN^2/P)L^{-D}.                                               \tag{5}
$$
$\alpha_a$ 是素数子区间且 $a\nmid A$，$(r_0 k,A)=1$。第一段 $\lambda_e$ 在外列，$\lambda'_1=1$。第二段 $\lambda'_e=\lambda_e$。光滑权及外侧各标签的合并见 [279](279-removing-the-shift-primes-before-completion.md)、[292 第 2 节](292-inner-divisor.md)。这里 $m$ 只在使用 (5) 前需由三枚素数组成，平方和内已扩大到光滑大权。$l_0$ 的分段是固定整数界，在 $k$ 的补全中不附加其他限制。

**前段检查。** 置 $H_0=PR^2 K^2/M$，$\delta=(r_{0,1} k_1,r_{0,2} k_2)$。忽略对数因子及一致的 $o(1)$，各上界或下界为

| 项 | 第一段 | 第二段 |
|---|---:|---:|
| $\log_A(P/N)$ 上界 | $-.018$ | $-.050$ |
| $\log_A(PRK/M)$ 上界 | $-.257$ | $-.257$ |
| $\log_A H_0$ 下界 | $.096$ | $.126$ |
| $\log_A K$ 下界 | $.359$ | $.330$ |
| $\log_A(H_0/K)$ 上界 | $-.257$ | $-.196$ |

因此按 292 第 2 节，先对完整周期取中心，对 $\delta\le L^{C_2}$ 使用本原导子大筛与小导子 Siegel–Walfisz，混合项按 $PRK/M$ 支付。大 $\delta$、相同短素数在真项减真周期中删除，费用至多 $L^{O(1)}(L^{-C_2}+P/N)$ 的相对量。小 $\delta$ 段内记 $g_i=(r_{0,i},\delta),\ d_i=\delta/g_i$，解 $\delta\mid r_{0,i}k_i$ 为 $k_i=d_i v_i$。约去 $\delta$ 的模数因子成为 $(r_{0,i}/g_i)v_i$，仍保留 $v_i$ 的光滑权。这一步允许 $(e,k)>1$。

取 $a_1-a_2=l\delta f_0\ne0$。按 279 第 3 节对 $v_i$ 交替排除平移素因子，缩放乘积 $Z_1 Z_2\mid A$。对 $Z_1 Z_2>A^\xi$ 的项先用 279 式 (6) 与 292 第 2.2 节的除数计数处理。余下平移 $A'=A/(Z_1Z_2)$，末端排除标签 $w_1w_2\mid Z_1Z_2,\ (w_1w_2,A')=1$。两次 Poisson 后取
$$
  r=a_2(r_{0,1}/g_1)w_1,\quad s=a_1(r_{0,2}/g_2)w_2,
 \qquad q_*=rs,\quad Y_0=NH_0/P .
$$
合并的单位条件保证 $(r,s)=(A',rs)=1$。后文 $\lesssim$ 允许 $A^{O(\xi)+\epsilon}$ 及固定对数幂。$r,s$ 均在 $T$ 的小幂邻域，两个可补全的尺度在 $K$ 的小幂邻域。第一轮 Poisson 的 $h=0$ 是真周期。第二轮的 $j=0$ 由 Ramanujan 和按 $H_0/K$ 支付。

**非零频率。** 这一步换用 (3)。在 $Y\asymp |f_0 h|\lesssim Y_0,\ J_0\asymp |j|\lesssim T$ 上，按 292 式 (4) 的两个方向计数，有
$$
 \sum_{r,s}\sum_{y'\asymp Y}|c_{y',r,s}|^2
 \lesssim N P R^2 Y = T^2 H_0\,Y/Y_0.
$$
确实固定 $r,s,y'$ 后可由除数拆回 $a_i,r_{0,i},f_0,h$，再由差式恢复 $l$。第一段 $r_0=1$，计数中不再出现额外的 $e$ 标签。反过来给定 $a_1,l,r_{0,1},r_{0,2},y'$，分解 $y'$ 后 $a_2$ 已定。

用 279 式 (8) 的变换及 Fourier 分离，$c$ 是第二列补全后所留的整数，模数是 $sc$，Kloosterman 和为 $S(A'y'\bar r,\pm j;sc)$。在 (3) 中 $a=A',\ M=J_0,\ K=Y$。抽出的尺度 $\lesssim K\sqrt T$，此处 $K$ 已换回 $k$ 的长度。$Z^2$ 在 $(Y/Y_0)(J_0/T)$ 的小幂邻域，$Y/Y_0$ 和 $J_0$ 足以吸收平方中 $Z^{-4\vartheta}$ 的费用。合计 $O(A^{O(\xi)+o(1)}T^2)$ 个 $r,s$ 位置用 Cauchy，非零部分平方除以 $(MN^2/P)^2$ 的上界为
$$
 \begin{aligned}
 &\lesssim \frac{ (K^2T)\,T\,T^2\,(T^2 H_0)}{(K^2 T^2)^2}
       \left(1+\frac{\sqrt A}{T^2}\right)\left(1+\frac{Y_0}{T}\right)\\
 &\lesssim \frac{N^3 R^4 P}{A}
       \left(1+\frac{\sqrt A}{T^2}\right)\left(1+\frac{T K^2}A\right).
                                                                        \tag{6}
 \end{aligned}
$$
这里 $Y_0\asymp_{\log} T^2 K^2/A$，归一化分母来自第一轮系数 $M/(PR^2K^2)$。两段分别给出指数
$$
 \begin{aligned}
 -1+3\alpha+\eta+t+(.5-2\alpha)_+
                +(\alpha+2(\pi-t)-1)_+ &\le-.075,\\
 -1+3\alpha+4\eta+t+(.5-2(\alpha+\eta))_+
                +(\alpha+\eta+2(\pi-t)-1)_+ &\le-.004+o(1).
 \end{aligned}
$$
第二行两个正部中的量均至多 $-.016+o(1)$。第一行可直接在 $t=0,.120$ 比较。取充分小的 $\xi,\epsilon$，即得 (5)。其中两次方差之前的主项抵消只按对数精度估计，未乘 $A^{O(\xi)}$。

因此按 290 第 2 节恢复粗糙指标，除去有平方因子的粗糙 $b$，并用 $P^+(b)\ge b/F$ 时合数上的 $M_F(b)=0$，得
$$
 S^\circ(\mathcal H;\mathcal P)+S^\circ(\mathcal H;C_F)\ll_J A L^{-J},
 \qquad F=\lfloor A^{.149}\rfloor.                                   \tag{7}
$$
$\mathcal P$ 为素数指标，$C_F(b)=M_F(b)\mathbf1_{b\text{ 合成且平方自由},\,P^-(b)>z_0,\,P^+(b)<b/F}$。所有边界在真项及单位中心上分别处理。$.149<\pi/2$ 给出大素因子删除处所需的严格分离。

## 3. 在合数列选择除数

在 (7) 的合数列存在 $d\mid b$ 使 $.149\le s_d=\log_A d\le.241$。若最大素因子的指数超过 $.241$，取其补因子即可，因为 $b/P^+(b)>F$ 是整数。若有素因子本身合格即可取之。若全部指数小于 $.149$，依次乘到首达 $.149$，所得指数小于 $.298$，超过 $.241$ 时取补因子，其指数介于 $.181$ 与 $.240$。按 [276 的前缀法](276-using-composite-divisors-of-the-right-variable.md) 选取唯一标签，并按该文分离 $M_F(b)$ 及素因子的顺序条件。

写 $b=dV$，$be=l' r_0 s_0$，记 $q=\pi+\eta,\ \nu=\alpha+x,\ \beta=\log_A(ur_0),\ \sigma=\log_A s_0$。在中央带 $.9999\le\nu+w\le1$。使用 [275 的两次平方](275-the-full-e-window-with-two-right-primes.md) 与 276 的合数版本，沿用 290 式 (6) 的实际 $q$。这一步仍用 [moments/001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱四阶矩。

**I 段。** 有 $.3329\le\nu\le.353$，$.303\le y\le.3335$，按下表取内列。

| $s_d$ | $u$ | $(l',r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $[.149,.179]$ | $ap_1$ | $(V,1,de)$ | $(\nu,s_d+\eta)$ |
| $(.179,.210]$ | $p_2$ | $(V,e,d)$ | $(y+\eta,s_d)$ |
| $(.210,.241]$ | $ap_1$ | $(Ve,1,d)$ | $(\nu,s_d)$ |

第一行 $\nu+s_d-\pi\ge.0009$，中间一行 $y+s_d-\pi\ge.001$，末行 $\nu+s_d-q\ge.0009$。第一行允许 $(d,e)>1$。此处照 [280 第 3 节](280-removing-the-fifth-order-on-the-prime-window.md)，小公因子只来自两份 $e$，内列用合并后的 $de$ 除去该公因子。对非零差值使用 276 式 (4) 的重数界，不要求 $de$ 平方自由。

**II 段。** 有 $.3939\le\nu\le.417$，取 $c_1=\pi-z+.0002,\ c_2=q-z+.0002$。

| $s_d$ | $u$ | $(l',r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $s_d\le c_1$ | $ap_1$ | $(Ve,1,d)$ | $(\nu,s_d)$ |
| $c_1<s_d\le c_2$ | $p_3$ | $(V,e,d)$ | $(z+\eta,s_d)$ |
| $c_2<s_d$ | $p_3$ | $(Ve,1,d)$ | $(z,s_d)$ |

有 $\nu+s_d-q\ge.0009,\ 2\nu+\pi-z\le.999,\ z+\pi+3\eta\le.9995$。如果 $a,p_1$ 的两个区间相交，$u=ap_1$ 每个整数仍至多有两种有序分解。可先删 $a=p_i$，由 $a^2\mid n$ 及移位矩支付；乘积短列做方差时可恢复全乘积区间，只要按同一计数支付原和上的误差。大筛的小导子在一枚素数上用 Siegel–Walfisz 即可，共用因子按 275 第 2 节处理。无需在平方内加 $a<p_1$ 条件。

**统一核对。** 两表逐行均满足
$$
 \begin{gathered}
 .13\le\sigma\le.241,\quad \beta\le.44,\quad
 \beta+\sigma-q\ge.0002,\qquad 2\beta+\sigma\le.9998,\\
 7/64+\beta+q+4\sigma+(.25-\sigma)_+\le1.986,\\
 (7/32)(2\beta+3\sigma-1)-(\beta+\sigma+q-1)\le-.006,\qquad
 2\beta+q+2\sigma-2\le-.217 .
 \end{gathered}                                                       \tag{8}
$$
$\log_A u+q\le.959$。中间表的 $c_1,c_2$ 只决定每个分离格采用哪项估计，取格中一个代表值，同格参数扰动为 $o(1)$。合数除数和素数排序的格边按 276 处理，$w$ 的格边按 $p_2p_3\mid n$ 的窄区间倒数和估计。再限 292 式 (8) 的两条跨列门槛时，于 (7) 前按 292 第 5 节支付穿界误差。这样在 (5) 与第二次方差中都保留单位类差，最后也不对筛出的 $e$ 子集单独估计均值。由 (7)、(8) 得 (1)。

## 4. 在原局部问题中代回

[290 式 (8)](290-centered-prime-windows.md) 中的第三段已全部落在 I。第二段可再去掉 $z\le.3355$ 的部分。取 290 的完整 $e$ 窗及 $\lambda_e=\mu(e)$，两项限制均独立于 $e$，故能在原真素数 $b$ 上先合回全窗中心。按原有推导，右端的 $2\Sigma_3$ 只需保留以下两段及原有的其余限制
$$
 \begin{array}{ll}
 .572<w<.586, & 2w+z<1.4814,\\
 .590<w<.6035, & z>.3355.
 \end{array}                                                         \tag{9}
$$
这仅是 284 的局部算术问题。全窗的 $P^\circ(A)$ 仍未得到逐偶数估计。新的 (1) 和 (7) 本身均不依赖跨层六阶矩。

## 5. 复验

```powershell
python -B -X utf8 collab/codex/check_295.py
```

2026-12-12 [复验程序](check_295.py) 以整数多项式模分圆多项式比较 90,790 组 Kloosterman 和恒等式，未用浮点容差。另计入层约束的标签中有 272 组同时满足 $r,s,\kappa,v>1$。有理数复算两段 (6) 最坏指数为 $-3/40$ 与 $-1/250$。在 292 第 6 节中心，新的 $\alpha+x+.149-\pi=39/5000$。

[TwoCuspProduct.lean](TwoCuspProduct.lean) 新增 8 条引理，与 290、292 合计 26 条，用锁定的 Lean 4.36.0 及 Mathlib 重编通过。`selberg_level_iff` 核对两列模数条件，`selberg_products` 核对 Bessel 参数的整数乘积，`selberg_outer`、`selberg_inner` 核对 (6)，`selberg_third`、`selberg_middle` 分别覆盖两张表的所有实数坐标。公理只含标准三项的子集。解析估计 (1)、(3)、(5) 仍为书面证明，未形式化。
