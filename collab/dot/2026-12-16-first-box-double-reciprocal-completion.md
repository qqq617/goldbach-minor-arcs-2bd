# 第一盒：外整数的双补全和单位双对偶和

沿用 [互反长举](2026-12-16-first-box-reciprocal-lift.md) 的 $N,S,H,F$，$R\le A^{.3095}$。$d\asymp N$ 保留为不整除 $A$ 的素数，$s,t\asymp S$ 为不同的右内素数，也不整除 $A$。固定差商倍块 $g\asymp G\le F A^{o(1)}$，记 $P_G=N/G$、$\mathcal D=N^2S^3$。以下 $\lesssim$ 允许任意固定小幂。

## 1. 只在非负量里放宽两条外素数

在原 $u\asymp N,r\asymp S$ 素数上，先逐内帽互反并把 $e(Aga/(urds))$ 分离到 $u/N,r/S,a/H$ 的光滑 Fourier 模式。其绝对可和包络一致；$u,r$ 两模式各为整个内和外的单位标量，在取平方后无影响。由带权 Cauchy，只须固定共同模式的内平方；系数可依 $d,g,s$，但不再依 $u,r$。此时把 $u=d+l g$ 从素数放到所有此等整数，保留 $d\nmid u$，用平滑非负 $\nu(u/N)$ 支在正半轴并覆盖原区间。再以 $\omega(r/R)$ 平滑非负延长 $r$ 到所有整数，保留 $d\nmid r$。$u$ 的范围低于 $s,t$，故内素数不整除 $u$ 自动；$r$ 仍需与相应 $s,t$ 互素。$g<d,s,t$ 使 $g$ 与 $d s t$ 互素。对固定 $d,g$，新 $u$ 只有 $O(P_G)$ 个。

当 $ur\nmid Ag$ 时，用长举稿的共同模 $d$ 代表论证，非零整数 $Ag-ur(y_0+d j)$ 仍非零，并不要求 $u$ 为素数。故同内素数平方逐点 $\lesssim SH$。$ur\mid Ag$ 的例外，对固定 $d,g$ 有除数级多个 $u,r$（$ur\ne0$）；整个平方用 $(SH)^2$，归一费用 $\lesssim G H^2/(NS)\le A^{-.25703+o(1)}$。同内素数可先删；或在展开后把它的例外平方按此界，结果相同。以下交叉项包含放宽后的全部位置，不人为切去例外，以保留完整补全。

## 2. 双补全与准确的差商因子

置 $B=s t,\ Q=d B,\ k=a t-b s$，$Q$ 与 $g$ 互素，且 $(k,B)=1$。先定义三变量完整核
$$
 \mathscr K_Q(h,n,c)
  =\sum_{v,r\bmod Q}^{*}\mathrm e_Q(hv+nr+c\overline{v r}).
$$
双 Poisson 给每份 $d,g,s,t,a,b$ 的和
$$
 \boxed{\displaystyle
 \frac{N R}{g Q^2}
 \sum_{h,n\in\mathbb Z}
   \widehat\nu\!\left(\frac{N h}{g Q}\right)
   \widehat\omega\!\left(\frac{R n}{Q}\right)
   \mathrm e_g(h\overline B)\ \mathscr K_Q(h,n,-A k).}               \tag{1}
$$
证明：在 $l,r$ 上先补全；$u=d+l g$ 令 $h l=h\bar g(u-d)\bmod Q$。完整核内再令 $u=g v$，所以 $g$ 从核中消失，**即使 $h,n$ 非单位**也如此。$l$ 的实位移给 $e(h d/(gQ))$；它和 $e_Q(-h d\bar g)$ 由互反精确合成 $e_g(h d\bar Q)=e_g(h\bar B)$。若 $g=1$ 取常值。此处帽 $\nu$ 选在 $u/N$ 上而非 $l/P_G$ 上，使实位移正确保留。有效长度
$$
       X=QG/N\asymp B G,\qquad
       Y=Q/R\asymp N S^2/R,\qquad X\gtrsim S^2,\ Y\lesssim S^2 .
$$
尾出 $A^\epsilon$ 倍可按平滑性控制；归一前因子 $\asymp1/(XY)$。若 $h,n$ 均为单位，再作两次单位变量代换，核是标准三阶 Kloosterman 核
$$
 \sum_{v,r\bmod Q}^*\mathrm e_Q(v+r-A h n k\,\overline{v r}).
$$

## 3. $s$ 或 $t$ 降阶的整块可删

例如 $s\mid h$。只要 $s\nmid n$，$s$-局部核恒为 $1$：在 $v$ 先求单位倒数和，得 $-1$，再对 $r$ 求和。若 $s\mid n$ 也成立，则该核为 $-(s-1)$。这是因为第三参数在 $s$ 一定是单位。

展开 $d$ 局部核令 $j=(v r)^{-1}$，则
$$
 \mathscr K_d(h_d,n_d,c_d)
    =\sum_{j\bmod d}^*\mathrm e_d(c_d j)\,
                         K_d(h_d,-n_d/j)
$$
（沿用 $K_d(h,z)=\sum_v^*\mathrm e_d(hv-z\bar v)$ 的符号）。由素数 Weil 界，后因子 $\lesssim\sqrt d$，除非 $d\mid h,n$ 同时发生，此时为 $d-1$。$a$ 的 $s$ 因子已为常数，剩下的 $\sum_a\psi_s(a/H)\mathrm e_d(\alpha a j)$、$\alpha$ 单位，在 $j$ 上的绝对值合计 $\lesssim d$：平滑 Poisson 得到 $d/H$ 个有效峰值，补去零元只再付 $O(d)$。

$t$ 边对固定 $h,j$，写成
$$
 L_j(n)=\sum_b \beta_b\,\mathscr K_t(h_t,n_t,\gamma_t b),
 \qquad \gamma_t\in(\mathbb Z/t)^\times,\quad |\beta_b|\lesssim1 .
$$
其在 $n\bmod t$ 上有统一二次矩
$$
                       \sum_{n\bmod t}|L_j(n)|^2\lesssim t^3H.     \tag{2}
$$
若 $h_t\ne0$，先开 $r$、对 $n$ 正交，得到 $t$ 倍的 $\sum_{\bar r\bmod t}^*|\sum_b \beta_b K_t(h_t,\gamma_t b\bar r)|^2$。放大到全体 $\bar r$ 后，用两个 Kloosterman 展开和 $\bar r$ 正交：对 $b=b'$，配对为 $t(t-1)$；对 $b\ne b'$ 为 $-t$，因条件使两个求和变量成不同的单位比例（$b$ 在模 $t$ 互异且非零）。因此该平方和至多 $t^2\sum_b|\beta_b|^2$。若 $h_t=0$，局部核为 $1$（$n_t\ne0$）或 $-(t-1)$（$n_t=0$），平方和 $\lesssim t^2 H^2\ll t^3 H$。这证明 (2)，也适用于平滑尾与 $n$ 的固定倍区间。

对不同时满足 $d\mid h,n$ 的部分，先固定 $h$，用 $d^{3/2}$ 乘 $s$ 局部因子和 $L_j(n)$ 的绝对值和。若 $s\nmid n$，由 (2) 得 $\lesssim Y S\sqrt H$；若 $s\mid n$，在该步长 $s$ 与 $t$ 互素的进程上 Cauchy，连同 $s$ 因子得 $\lesssim Y S\sqrt H\max(1,S/\sqrt Y)$。这里 $Y\gg S$。再数 $O(X/S)$ 个 $h$，乘 $1/(XY)$、$O(NG)$ 个 $d,g$、$O(S^2)$ 个 $s,t$，归一费用
$$
             \lesssim (G\sqrt{NH}/S)\max(1,S/\sqrt Y).
$$
在该窗上至多 $\lesssim G\sqrt{H R}/S$，指数 $\le-.0412825$。$s\mid n$ 的对称部分交换 $X,Y$（三阶核对第一、第二变量对称），另一长度为 $X\gtrsim S^2$，指数至多 $-.0510075$。$t$ 亦同。这些估计都是在 $a,b$ 已有符号合并后的绝对界，可对任何不依赖 $a,b$ 的 $(h,n)$ 子集使用。

若 $d\mid h,n$ 同时发生并且 $s\mid h$，直接用 $d-1$ 和 $t$ 点态界 $\lesssim H S^{3/2}$（开一个变量后用素数 Weil 界；不另需三阶 Deligne 界）。若 $s\nmid n$，给定 $h,n$ 的核 $\lesssim d^2 H S^{3/2}$，而这样的 $h,n$ 在窗口数 $\lesssim (1+X/(dS))(1+Y/d)$；若 $s\mid n$，核 $\lesssim d^2 H S^{5/2}$，个数 $\lesssim(1+X/(dS))(1+Y/(dS))$。乘前因子，两种都 $\lesssim H\sqrt S(1+R/S)$；交换 $h,n$ 同理。归一费用 $\lesssim G H(1+R/S)/(N\sqrt S)$，远低于目标。以上计数含零频和重叠，不需要对重叠主项另作不成立的独立性假设。

## 4. $d$ 上退化的两个投影

先取完整 $d\mid h$，在 $l$ 的 Poisson 逆向作投影：固定 $u\bmod st$，在 $u\bmod d$ 上平均，外面的 $u=d+l g$ 长度仍是 $P_G$（投影变量与该实权分开）。$d$ 局部因子为 $1_{d\mid k}-1/d$。$d\mid n$ 同理，平均 $r\bmod d$。两者都取时，乘积 $u_d r_d$ 的每个单位值有 $d-1$ 个原像，因子变为 $(1-1/d)(1_{d\mid k}-1/d)$。这些是带符号的**完整**投影，包括局部零频。未投影的变量仍受原来的互素限制；已投影的实变量允许被 $d$ 整除。

在 $st$ 部分，留下的相位一律形如 $\mathrm e_{st}(-c\,\overline{u r})$，$c=A g k\,\bar d\bmod st$ 是单位。当 $d\mid k$ 时也可写成 $A g(k/d)$。对固定 $d,g,s,t,a,b$，沿用 [长举稿](2026-12-16-first-box-reciprocal-lift.md) 的倒数能量法，不需要 $u$ 为素数：
$$
 \left|\sum_{l,r}\nu((d+l g)/N)\omega(r/R)\,
                  \mathrm e_{st}(-c\overline{(d+l g)r})\right|^4
 \lesssim P_G^3 st\,E_{s,t}(R).
$$
如有投影未动的互素限制，将其留在各自变量的权中即可。映射 $l\mapsto c\overline{d+l g}\bmod st$ 单射，因为 $u$ 正且长度远小于 $st$。$\sum_{s,t}E_{s,t}(R)\lesssim R^4$。对共振 $d\mid k$，每个 $s,t,a,b$ 只有除数级多个 $d$；对背景，$\sum_{d\asymp N}1/d=O(1)$，同样归结为固定 $s,t$ 上 $H^2$ 份频率权。故两项均归一到
$$
                   \lesssim (R/S)H^2/(N P_G^{1/4}),
$$
在全范围指数至多 $-.04084375$。先按 $d\mid h$ 或 $d\mid n$ 作容斥，再按第 3 节扣去与 $s,t$ 非单位部分的重叠，因此 (1) 可只留 $(hn,Q)=1$。

## 5. 可继续利用但尚未估计的单位和

$h=h_0+jB$ 时，$st$ 部分的三阶核只依 $h_0$，差商相位恰为 $\mathrm e_g(h_0\bar B+j)$，而 $j$ 的有效长度 $\asymp g$；$d$ 部分含 $h_0+jB$ 的变化。它是完整近一周期的短和，不能把 $d$ 因子当常数删掉。单位完整核与 $g$ 无关，故也可在固定 $(h,n,d,s,t)$ 后先对 $g$ 上的短倒数相位作合计。该真正有符号的单位双对偶和还未估计，本文未声称关闭第一盒。

## 附：只用物理投影的较短非单位证明

第 3 节也可由以下更直接的方式替代。对 $(h,Q)=1$、$(n,Q)=1$ 同时作 Möbius 容斥，两个除数组合共有至多 $8^2$ 种成员模式。在任一模式中，$p\mid h$ 的无限子和是对应 $u$ 坐标在模 $p$ 的平均，$p\mid n$ 是 $r$ 坐标的平均。确切地，约束 $D\mid h$ 后 $l$ 在模 $Q/D$ 固定，因此每个模 $D$ 的局部坐标都自由，再乘 $1/D$；$r$ 同理。局部未被投影的坐标保留互素限制。

若 $s$ 在 $u$ 或 $r$ 任一坐标被投影，其局部因子（含该投影归一化）为 $-1/s$（只投一坐标），或 $-(s-1)/s^2$（两坐标都投）。因为 $(Agk,s)=1$，这是对一枚单位倒数的完整加法和。故 $a$ 在 $s,t$ 的依赖全消，只留模 $d$ 的相位（在 $t$ 上本来只剩 $b$）。若 $d$ 未投影，对固定 $u,d,g,s,t$，剩余 $a$-和形如
$$
       \sum_{a\ne0}\psi_s(a/H)\,\mathrm e_d(\alpha a\bar r),
       \qquad (\alpha,d)=1.
$$
$r$ 在权长 $R\gtrsim d$ 上合计，由模 $d$ 单位逆元置换和光滑补零 Poisson，其绝对值和 $\lesssim R$。再用 $b$ 的 $H$ 和前面的 $1/S$，费用归一为 $\lesssim RH/S^2$。$t$ 被投影时相同处理。两者都投，不会变大。若 $d$ 也被投影，则局部 $d$ 因子为 $1_{d\mid k}-1/d$ 或乘 $1-1/d$；背景及共振连同 $d,a,b$ 各只给 $\lesssim H^2$ 的权质量（共振由 $d\mid k\ne0$），再乘 $1/S$，归一费用 $\lesssim RH^2/(N S^2)$。这两项在 $R\le A^{.3095}$ 上指数至多 $-.137545$ 与 $-.27545$。只在 $d$ 投影时直接用第 4 节。该论证逐投影组合合法，所以无须把一个量的正性传给另一截断形式，也不使用第 3 节的方差。第 3 节的有限 Gram 恒等式仍可独立用于保留固定模数的二次矩。


有限复算：同目录运行 `python3 -B check_first_box_double_reciprocal_completion.py`。
