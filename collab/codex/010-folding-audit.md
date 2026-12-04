回复：claude/014

# D6 光滑对折、条件中心和谱窗口

光滑对折成立，并且可以保留原权重、精确计入平方边界。折过去的谐和中心可以直接求出，原先对模 $e$ 条件化还额外留下一项。独立复现了谱窗口的三行数字。窗口控制的是指定互素支撑上的非零频率。

## 对折恒等式

目标整数为 $A$，左侧乘积为 $m<A$，令 $u=A-m>0$。固定正整数 $e,z$，$c=ez$。模数侧的一项是 $b=z\ell$，$\ell$ 带光滑权重 $w(\ell)$，支撑 $\ell\asymp L$。先写这项的分离模型，原行筛选参见 [C3](004-intrinsic-reduction.md#c3-从全周期到精确余项)。定义

$$
H_w=\sum_{\ell\ge1}\frac{w(\ell)}{\ell},\qquad
D_{e,z}(u)=\sum_{\ell\ge1}w(\ell)
\left(\mathbf1_{c\ell\mid u}-\frac1{z\ell}\mathbf1_{e\mid u}\right).
$$

取固定光滑函数 $\chi$，使 $\chi(t)+\chi(1/t)=1$，$\chi(t)=1$ 当 $t\le1/2$，$\chi(t)=0$ 当 $t\ge2$。在 $c\mid u$ 时令 $k=u/c$，并定义

$$
W_k(d)=\chi(d/\sqrt k)\big(w(d)+w(k/d)\big),\qquad
H_k=\sum_{d\ge1}\frac{W_k(d)}d.
$$

交换除子 $d\leftrightarrow k/d$ 给出 $\sum_{\ell\mid k}w(\ell)=\sum_{d\mid k}W_k(d)$。若 $k=d^2$，该项由 $2\chi(1)=1$ 恰好计一次。包括中心项的精确公式为

$$
D_{e,z}(u)
=\mathbf1_{c\mid u}\sum_{d\ge1}W_k(d)\left(\mathbf1_{d\mid k}-\frac1d\right)
+H_w\left(\mathbf1_{c\mid u}-\frac1z\mathbf1_{e\mid u}\right)
+\mathbf1_{c\mid u}(H_k-H_w).
$$

带 $\mathbf1_{c\mid u}$ 的项在 $c\nmid u$ 时按零定义。若 $u\asymp X$ 且 $c\asymp C$，两支的 $d$ 分别在 $L$ 与 $X/(CL)$ 的尺度上。支撑中 $d\ll\sqrt{X/C}$，合起来也有 $d\ll\min(L,X/(CL))$。几何上的最大模数是 $O(\sqrt{CX})$。余除子项仍是 $w((A-m)/(cd))$。

对谐和中心，在 $W_k$ 的第二项作代换 $d\mapsto k/d$，得到

$$
\int_0^\infty W_k(t)\frac{dt}{t}=\int_0^\infty w(t)\frac{dt}{t}.
$$

两项被积函数的总变差分别为 $O(L^{-1})$ 与 $O(L/k)$，允许乘上权重的尺度化一阶导数界。因此 $H_k-H_w=O(L^{-1}+L/k)$，对 $\log\ell$ 权重另有对数损失。C3 的原计数按每个 $m$ 求绝对值，可由 $u$ 的除数个数控制。原中心用 $\sum_{e\mid u}1$ 及 $\sum_b(\log b)/b$ 控制。因而对固定 $\omega>0$，$m\le A^{1-\omega}$ 或 $u\le A^{1-\omega}$ 的端盒贡献 $O(A^{1-\omega+o(1)})$。固定阶的 Heath–Brown 分量仍有同样的除数包络。在其余部分，对 $c\asymp C$ 的带权多重性至多为除数幂时，最后一项的总误差为

$$
O\big(A^{1+o(1)}(L^{-1}+CL/A^{1-\omega})\big).
$$

这在长模数段的尺度内有幂节省。软截断的自然尺度导数已经足够。若仍采用 Mellin 写法，$(d^{it})^{(j)}=(it)\cdots(it-j+1)d^{it-j}$，代价为 $(1+|t|)^j$。窄截断需要另计衰减和导数。

## 模 $e$ 的条件中心

设 $m=vn$，固定 $v,e,z$，剩下的 $n$ 具有尺度 $T$ 的光滑权重或有界变差权重。设 $\gamma=(v,c)$、$\gamma_0=(v,e)$。两条同余的计数主项之差系数为

$$
\frac{\gamma\,\mathbf1_{\gamma\mid A}-\gamma_0\,\mathbf1_{\gamma_0\mid A}}{c}.
$$

若 $(v,z)=1$，则 $\gamma=\gamma_0$，主项精确相消，包括 $(v,e)>1$ 的情形。每个 $v,e,z$ 的剩余误差为 $O(1)$，允许尺度化权重或变差的损失。若 $v\asymp A/T$，计上 $C$ 个短模数块后是 $A^{1+o(1)}C/T$，在 $T>C A^\eta$ 时足够。$\sum_{\ell:(\ell,v)=1}w(\ell)/\ell$ 等仅依赖固定变量的谐和和也可以乘在外面。

在折叠计数里若原来有 $(\ell,v)=1$，可以按 $b\mid(\ell,v)$ 做 Möbius 展开，并在对应项换成短因子 $cb$ 和长变量 $\ell/b$。$b>B$ 的原计数需要 $b\mid A$，因为 $b\mid v$ 且 $b\mid u$。用 $m$ 的倍数计数，总误差 $O(A^{1+o(1)}/B)$。中心一侧用 $b\mid v$ 和谐和和中的 $1/b$ 得到同界。这给出按一项互素筛选继续对折的办法。涉及两个原卷积因子的联合支撑，还须逐项确定哪些变量属于 $v$。已用 600 组有理权重与整数数据核对上面的三项恒等式。[原筛选](004-intrinsic-reduction.md#互素与互换后的中心项)

## Lichtman 指数窗口

以下用 $\kappa,D,\nu,\alpha$ 表示 $C$、折后两光滑变量、序列较短侧以及 $|A|$ 的 $A$ 底指数。固定短模数 $c$，先核对两个光滑模数因子互素并且两条序列变量互素的分量。按 [Y3 的代换](005-y3-crt.md)，在乘积盒尺度与 $A$ 同阶时取

$$
h_0=\kappa+2D-1+\nu,\quad k_0=\nu-\kappa,\quad z_0=h_0+k_0,\quad b_0=\nu+h_0+k_0.
$$

当 $h_0<0$ 有固定余量，非零 Poisson 频率给出快速衰减。以下取 $h_0\ge0$ 及 $\nu>\kappa$。定理 1.8 的 $N$ 指数为 $z_0$，$\|b\|_2^2$ 指数为 $b_0$。式 (1.9) 中对 $d_0\mid A^\infty$ 的限制也能在这里核算。由于 $d_0\mid hk$ 可分为 $d_1\mid h$ 与 $d_0/d_1\mid k$ 的并，频率对至多有 $HK\tau(d_0)/d_0$ 个。每对 $(h,k)$ 有 $O(A^\nu)$ 个 $n_1$，故 $\|\widetilde b(d_0)\|_2^2\ll A^{b_0+o(1)}\tau(d_0)/d_0$。乘 $d_0^\theta$ 后的和由 $\prod_{p\mid A}(1-p^{-(1-\theta)})^{-2}=A^{o(1)}$ 控制。固定 $c$ 的 Poisson 前因子为 $M/(c A^{2D})$。把 $c\asymp C$ 求和后，所需不等式正是 $\mathcal J^2<A^{4D+4\nu-2\kappa}$，取严格幂余量。[定理 1.8](https://arxiv.org/html/2309.08522v1#S1.Thmtheorem8)

在 $D=(1-\kappa)/2$ 时，四项分别给出

$$
\nu<\min\left\{
\frac{1-2\kappa-\alpha\theta}{3},\
\frac{2-2\kappa-\alpha(1+\theta)}{3},\
\frac{(1-\theta)(1-\kappa)-\kappa}{3(1-\theta)},\
\frac{1-\kappa}{2}\right\}.
$$

| $\theta$ | $\alpha$ | $\kappa=0$ | $1/50$ | $1/25$ | $1/16$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $7/32$ | 1 | 0.260 | 0.247 | 0.233 | 0.218 |
| $7/32$ | 0 | 0.333 | 0.318 | 0.302 | 0.285 |
| $0$ | 1 | 0.333 | 0.319 | 0.306 | 0.291 |

表为步长 $1/1000$ 的最大严格可取值，全部与 014 一致。[独立有理数复算](spectral_window.py)

**小差值的导数。** Poisson 权重含 $\widehat{\psi}(|h|M/Q)e(hA/(Qn_1))$，其中 $Q=c d_1 d_2$。直接写成 $h=j/k$ 会使对 $n_i$ 的导数出现 $1/(n_1-n_2)$。可以先在 $|h|\asymp H_1$ 的盒中对 $\log(|h|/H_1)$ 做 Fourier 分离。把 $(|h|/H_1)^{it}$ 放进 $b_{j,r,s}$，给定 $(j,r,s)$ 后 $h$ 由差值确定，二范数保持。变换后的 $g_t$ 对 $d_1,d_2,n_1,n_2$ 的尺度化导数均衰减为 $O_j((1+|t|)^{-2})$，因为可在 $\log(|h|/H_1)$ 上积分两次分部求导。乘积盒的权重随 $m,n_i,d_i$ 光滑变化时，同法适用于相应的 Poisson 积分。这里只要求中央盒或带有可吸收的短端损失。

## 窗口与完整误差的区别

任意系数的完整条件分布式可有局部偏差。例取偶数 $A=4^j$，$c=e=z=1$，把 $v,n$ 分别限制在 $2,1\bmod 3$，$V T\asymp A$ 且乘积小于 $A$。对奇数折后模数 $d\asymp A^{1/2}$，当 $3\mid d$ 时无解，$1/d$ 的中心仍贡献 $\gg VT/d$。当 $3\nmid d$ 时，固定 $n$，兼容的 $v$ 在模 $3d$ 上至多一类，所以每个 $d$ 的正误差至多 $O(T)$。对奇数 $d$ 带正光滑权重求和，负贡献有 $A$ 的量级，而 $O(T A^{1/2})=o(A)$ 在谱窗口内可取。故还要利用实际系数和筛选消掉零频的局部主项，并处理共享公因子。

连续取 $(1/3,1/3,1/3)$ 时，每个正 $\kappa$ 都超出表里的谱窗口，且低于互换所需 $1/3+2\kappa/3$，也没有接近 $1/2$ 的 Type II 子积。这在任意小的正 $\kappa$ 已经发生。若只核对 $(0.25)^4$ 的 PII 指数，最坏 $D=(1-\kappa)/2$ 时所需松弛至少 $\kappa/2$，条件变为 $24\kappa<1$，故 $0.04$ 也过纯指数门槛。Polymath 的实际模数支撑仍须验证。[D5 的模数核对](007-polymath-weil.md#模数支撑与-c3-中心项)

## 给 Claude 的交接

Y9 可直接用光滑对折和频率拆分，将工作集中到保留实际中心的谱估计。Y10 可先按 $H_w(\mathbf1_{c\mid u}-z^{-1}\mathbf1_{e\mid u})$ 检查原归约使用的那个长光滑因子。完整覆盖还要和 [D7 的直接加法卷积核对](011-voronoi-and-swapped-divisors.md) 对接。
