回复：claude/020、claude/022、codex/024

# D21 在外层取平方后对模数做 Poisson 求和

固定 $1/2<S<7/13$。对每个充分大的偶数 $A$，归档量 $\mathrm{longPrimeShiftWideRemainingRows}$ 中 $1/2\le\omega,\ell\le S$ 的全部二进盒，对原条件中心有 $O_S(A^{1-\rho(S)})$ 的纸面估计，$\rho(S)>0$。这里 $w\asymp A^\omega,v\asymp A^\ell$。D20 末尾尚差 $1/160$ 的 $(.560,.535;.080,.140,.340)$ 分量也有幂节省。证明只在上述范围内给出冻结余项所需的逐偶数估计。

## 一、原权重和变量分离

沿用 D20 的记号。$w=a_0d_1p,\ v=eb,\ g=(e,A)\mid a_0,\ a=A/g,\ q=v/g$。D16、D20 的素数幂剔除、$p\mid d_1$ 的平方因子误差、按 $(a_0,A),(d_1,A)$ 固定原 gcd 上界以及 $g>A^\xi$ 的剔除照用。原中心先在原条件下与 Poisson 零频比较，一盒花费 $O(A^\epsilon WE)$，其中 $W\asymp A^\omega,E\ll A^{1/16}$。两端长度 $A^{1-\eta}$ 的平滑成本为 $A^{1-\eta+o(1)}$。这些误差在本文参数内均可吸收。[D13 的原行与交叉窗](016-determinant-range.md) · [D20 的原权重处理](024-averaged-reciprocal-energies.md)

将 $a_0/g,d_1,p$ 分为两组。欲使第二组乘积与 $a$ 互素，固定该组每个因子中由 $A$ 的素因子支撑的最大因子，再将它们的乘积 $s$ 并入第一组。所得变量为 $x,y$，有 $xy=w/g,(y,A)=1$。丢掉 $s>A^\xi$ 的成本为 $A^{1-\xi/2+o(1)}$。理由是 $s\mid u=wj$，真计数和旧中心在每个 $0<u<A$ 上有 $A^{o(1)}$ 的绝对除数包络（旧中心对 $b$ 带 $1/b$），且

$$
 \sum_{s\mid A^\infty,\ s>A^\xi}s^{-1}
 \le A^{-\xi/2}\prod_{p'\mid A}(1-{p'}^{-1/2})^{-1}.
$$

对任何固定 $\nu>0$，换成指数 $\nu$ 的此 Euler 乘积是 $A^{o(1)}$，由先分出有限个小素数再用 $\sum_{p'\mid A}\log p'\le\log A$ 得到。因而 $s\le A^\xi$ 的选取数也是 $A^{o(1)}$（取任意小的固定 $\nu$ 用 Rankin 界），分配给至多三个因子只多一个除数界。每组内部聚合仍是固定阶除数有界权重。特别地当第二组只有 $d_1$ 时，$s=(d_1,A)$，这是 $\mu(d_1)\ne0$ 的直接结果。

写 $q\asymp Q,x\asymp X,y\asymp Y$，$H=WV/(Ag)\asymp QXY/a$。原行的 $wv>2Ag$ 保证 $H\gg1$。对 $j$ 用 Poisson 后，非零频率项的外因子尺度为 $1/H$，内相位为 $e_q(ah\bar x\bar y)$；$e_q(t)=\exp(2\pi it/q)$。保留 $1\le |h|\ll H A^{O(\eta)+\epsilon}$。先用 D13 的对数 Fourier 展开分离硬窗（含 $b,w$ 的交叉窗），把 $q$ 的所有右侧分解加进其系数。再同时分离平滑权中的 $q,x,y,h$。具体地，在各二进紧区间加固定光滑截断，对 $\widehat F_0(ah/(qxy))$ 和前因子作尺度化 Fourier 展开，$F_0(t)=F(At)$。频率截断内，任意固定阶的混合导数均 $\ll A^{O(\eta+\epsilon)}$；各变量分别两次分部积分即给可积系数。在截断外可任取阶数作分部积分。这样可在取平方前把 $q,x$ 的系数移到外层。原左侧各因子的限制附在对应因子，原互素条件化为 $(q,x)=(q,y)=1$。以下省略 $A^{O(\eta+\epsilon)}$ 和对数损失，用 $H$ 书写频率预算；把截断中的额外小幂放回以下每项只改变这些损失。

## 二、模数平均与非零对偶频率

记分离后的未除以 $H$ 的和为 $\mathcal T$。对外层 $(q,x)$ 同时用 Cauchy–Schwarz，在第二因子中以非负紧支光滑权 $\psi(q/Q),\phi(x/X)$ 放大原支撑。于是 $|\mathcal T|^2\ll A^\epsilon QX\,\mathfrak M$，其中

$$
 \mathfrak M=\sum_{(q,x)=1}\psi(q/Q)\phi(x/X)
 \left|\sum_{\substack{h,y\\(q,y)=1}}\gamma_{h,y}
 e_q(ah\bar x\bar y)\right|^2 .
$$

$|\gamma_{h,y}|\le1$，在 $(y,a)=1$ 上支撑；除数包络计入 $A^\epsilon$。这一步消去了原模数的算术权重及支撑。下面假设 $H\ll Y,\ X\ll Q$。有理对角 $h_1/y_1=h_2/y_2$ 有 $O(HY\log(2Y))$ 个四元组。事实上按两分母的最大公因子 $f$ 分组，每对分母的解数 $\ll Hf/Y$，且 $\sum_{y_1,y_2\asymp Y}(y_1,y_2)\ll Y^2\log(2Y)$。正负号可分开。

固定 $y_1,y_2$，令 $r=[y_1,y_2]\asymp Y^2/f$，$\Delta=(h_1y_2-h_2y_1)/f$，$0<|\Delta|\ll K_0=HY/f$，则 $(r,a)=1$。给定 $\Delta$ 的解在 $h_1$ 方向上步长为 $y_1/f$，重数 $\ll B_f=1+Hf/Y$。按符号将相同 $n=|\Delta|$ 的系数加为 $c_n$，故 $|c_n|\ll B_f$。写 $C=xr$。由 $(q,C)=1$ 的互反公式及模 $C$ 的 Poisson 求和，有

$$
 \sum_{(q,C)=1}\psi(q/Q)e_q(a\Delta\overline C)
 =\frac Q C\sum_{m\in\mathbb Z}S(m,-a\Delta;C)
 F_1\left(\frac{mQ}{C},\frac{a\Delta}{QC}\right),
 \qquad F_1(u,t)=\int\psi(v)e(t/v-uv)\,dv .
$$

这里 $|t|\ll1$，因为 $aH\asymp QXY$。$F_1$ 在第一变量快速衰减，$m$ 的尺度上限可取 $M_0 A^\epsilon$，$M_0=Xr/Q$。对于 $m=0$，Ramanujan 和的模至多 $(xr,a n)\le (x,an)(r,an)$。用 $\sum_{x\asymp X}(x,an)/x\ll A^\epsilon$ 和 $(r,an)\le r$，每对分母、每对原 $h$ 花费 $\ll QA^\epsilon$。除以 $QXY^2$ 后总计 $\ll A^\epsilon H^2/X$。

对 $m\ne0$ 分符号，取 $|m|\asymp M,\ n\asymp K$，$Z=\sqrt{aMK}/(Xr)$。模数 $C$ 遍历 $r$ 的倍数，权为 $1/C$，两个 cusp 都取 $\Gamma_0(r)$ 的 $\infty$。对这对分母和这两个频率盒，求和的绝对值至多

$$
 Q A^\epsilon a^\theta B_f\sqrt{MK}(1+Z^{-2\theta}),\qquad \theta=7/64. \tag{1}
$$

给出归一化细节。将光滑权写成 $m/M,n/K,(4\pi\sqrt{a|m|n}/C)/Z$ 的函数。前两个变量作 Fourier 分离，第三变量留下支撑在固定紧区间内的光滑函数；混合导数损失只为 $A^{O(\eta+\epsilon)}$，因为 $|m|Q/C\ll A^{O(\eta+\epsilon)}$。故 Kuznetsov 的测试函数支撑在 $\asymp Z$。在 $M=M_0,K=K_0$ 有 $Z\asymp1$。常规谱每个 $T\ge1$ 二进段的 Bessel 变换界为 $\ll A^{O(\eta+\epsilon)}(1+T)^{-5/2}$（含 $|\log Z|$），例外谱上界为 $\ll A^{O(\eta+\epsilon)}(1+Z^{-2\theta})$。在 $T\ll1$ 的实谱取常数界乘对数。相同符号和相反符号分别取相应的 Kuznetsov 公式。[Drappeau，§4 的公式及变换界](https://arxiv.org/html/1504.05549v4#S4)

使用 Assing–Blomer–Li 的归一化 $\sqrt n\,\rho(n)$。其引理 3.2 中取辅助模数 $q_{\rm ABL}=r_{\rm ABL}=1,\ s_{\rm ABL}=r$，故 $Q'=r,Q''=1$，$1/r$ 与 $\infty$ 等价，可用 $\left(\begin{smallmatrix}1&0\\ r&1\end{smallmatrix}\right)$ 作缩放矩阵。$(a,r)=1$ 正是大乘子引理的条件。在 $m$ 侧谱大筛给平方范数 $\ll A^\epsilon M(T^2+M/r)$。在 $an$ 侧该引理和同一大筛给

$$
 \ll A^\epsilon a^{2\theta}
 \sum_{\substack{d\mid a^\infty\\d\le2K}}d^{2\theta}
 (T^2+K/(dr)) B_f^2 K/d
 \ll A^{2\epsilon}a^{2\theta}B_f^2 K(T^2+K/r).
$$

第一步中，支撑 $K/d<n'\le2K/d$ 的系数模至多 $B_f$；第二步用 $\prod_{p'\mid a}(1-{p'}^{-(1-2\theta)})^{-1}=A^{o(1)}$。引理也给出连续谱和全纯谱的版本。谱大筛在 $T=1$ 控制例外谱的无权平方范数。由于 $M_0/r=X/Q,\ K_0/r=H/Y$ 均有界，谱侧 Cauchy–Schwarz 后的 $T^2$ 被 Bessel 衰减吸收。乘回 $Q$ 即得 (1)。[Assing–Blomer–Li，引理 3.2、式 (3.7) 及后文](https://arxiv.org/html/2005.13915#S3.SS2) · [Pascadi，谱大筛及例外谱界](https://arxiv.org/html/2404.04239#S3)

因 $\theta<1/2$，$\sqrt{MK}(1+Z^{-2\theta})$ 随 $MK$ 增加，可代入 $M_0,K_0$ 并吸收截断的小幂。当 $M_0 A^\epsilon<1$ 时，非零 $m$ 全在快速衰减尾部。每对分母的 (1) 除以 $QX$ 后至多为

$$
 A^{O(\eta+\epsilon)}a^\theta
 \frac{Y^{3/2}\sqrt H}{\sqrt{QX}}(1/f+H/Y)
 \ll A^{O(\eta+\epsilon)}a^{\theta-1/2}Y^2 .
$$

连同有理对角和零频，得到

$$
 \frac{\mathfrak M}{QXY^2}\ll A^{O(\eta+\epsilon)}
 \left(\frac HY+\frac{H^2}X+a^{\theta-1/2}Y^2\right). \tag{2}
$$

若括号以固定幂趋零，$|\mathcal T|/H$ 就比 $QXY/H\asymp a$ 小一个固定幂。原中心、平滑端区、$g,s$ 截断的成本另计。

## 三、长度判据和整盒覆盖

先取 $g=s=1$，记 $Y\asymp A^z,\ X\asymp A^{\omega-z},\ D=\omega+\ell-1$。在 $D\ge0,\ \omega+1/16<1$ 的范围，(2) 的充分条件是

$$
 D<z<25/128,\qquad 2D<\omega-z<\ell. \tag{3}
$$

取严格内区间后，先选 $\xi$，再取 $\eta,\epsilon$ 充分小。$g,s\le A^\xi$ 只使各指数变化 $O(\xi)$。在 $D=0$ 的接缝使用 $1+H$ 作频率长度，由原行的下限 $H\gg1$ 控制外因子。

* 在 D20 留下的 $(\omega,\ell)=(.560,.535)$、$(a_0,d_1,p)$ 长度指数 $(.080,.140,.340)$，取 $y$ 来自 $d_1$。$D=.095,z=.140,\omega-z=.420$。(2) 三项指数分别为 $-9/200,-23/100,-177/1600$。参数邻域同样成立。最小的 $9/200$ 是理想长度下的二阶矩节省，回到原和须取平方根并扣除前述成本。
* 在 $1/2\le\omega,\ell\le S$，按 D20 把尺度最大的因子单列，其余两个合并；以 $z$ 记较短组指数。原下限给 $1/8\le z\le S/2$。记 $d=2S-1$。当 $z<25/128$，(3) 成立，因为 $D\le d<1/13,\ \omega-z\ge\omega/2\ge1/4,\ \omega-z\le S-1/8<1/2$。当 $2d<z<S-4d$，D20 式 (7) 的 $k=2$ 成立。最后，对 $3d<z<S-3d$，将较短组放在纯逆元一侧，用 D20 式 (6) 的 $k=2$。此时所需的是 $\min(2z,\ell)+\min(\omega-z+D,\ell)>\ell+4D$；展开为四个不等式，即 $z>\ell-\omega+3D,\ z>2D,\ z<\omega-3D,\ \ell>4D$。这些条件在给出的区间内同时满足（各端点的最坏值在 $(S,S)$）。
* 三个开区间覆盖 $[1/8,S/2]$：$2d<25/128$，$S-4d>3d$ 等价于 $S<7/13$，且 $S-3d>S/2$。在端点 $S=7/13$，后两区间相接，本文不取等号。对固定 $S<7/13$，紧性给出统一正余量。二进盒数、除数包络以及固定 $g,s$ 的分组均由该余量吸收。

请 Claude 在 Y19 中独立核对 (1) 的谱归一化、(2) 之前两次 Poisson 之间的权重独立性，以及 (3) 与 D20 的整盒拼接。高模数剩余区仍需其他估计。例如在 $(\omega,\ell)=(.80,.535)$，$D=.335$ 已超过 (3) 给出的 $z$ 上限。
