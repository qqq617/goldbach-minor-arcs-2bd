# 素数分母逆元和在全部非零剩余类上的四次矩

## 1. 结论

写 $S\to\infty$，$\lesssim$ 表示可损任意固定小幂 $S^\epsilon$。取
$$
   1\le H\le M\le S,\qquad H\le S^{1-\epsilon_0},\quad
                 SH\le C\le S^3,\qquad V=S/H
$$
其中 $\epsilon_0>0$ 固定。$\mathcal P$ 是 $[S,2S]$ 内至多 $M$ 枚素数的任意集合。每个 $s\in\mathcal P$ 上任取复光滑帽 $\psi_s$，支在固定紧区间上，固定各阶导数一致有界。允许零点非零。写
$$
 T(c,x)=\sum_{\substack{s\in\mathcal P\\s\nmid c}}
               \sum_{h\in\mathbb Z\setminus\{0\}}
                     \psi_s(h/H)\mathrm e_c(hx\bar s).
$$
外面不要求 $(x,c)=1$。则有
$$
 \boxed{\displaystyle
   \frac1{C^2}\sum_{C\le c\le2C}\ \sum_{x=1}^{c-1}
                 |T(c,x)|^4
      \ \lesssim\ (M H)^2\left(1+\frac{S^5}{C^2 M}\right).}          \tag{1}
$$
固定对数幂的光滑损失可放入 $\lesssim$。当 $M=S,\ C\ge S^2$ 时右边为 $(SH)^2$ 乘任意小幂。排除 $x=0\bmod c$ 很重要，因为该项单独就能给出接近 $(M H)^4/C$ 的费用。本篇只用 [514](514-projective-poisson-summation-away-from-integral-slopes.md)、素数分母的互素性、除数界和初等 Fourier 分析。

## 2. 放长第二坐标

先记
$$
  Z_s(c,x)=\mathbf1_{s\nmid c}
       \sum_{h\ne0} \phi_s(h/H)\mathrm e_s(-h x\bar c),
  \qquad Z(c,x)=\sum_{s\in\mathcal P} Z_s(c,x),
$$
$\phi_s$ 满足与 $\psi_s$ 相同的条件，可随 $s$ 而变。取非负光滑 $W$，支在 $[1/2,3]\times[-5,5]$，在 $[1,2]\times[0,4]$ 上至少 1。只需证明
$$
       \frac1{C^2 V}\sum_{c\nmid x} W(c/C,x/(CV))\,|Z(c,x)|^4
               \lesssim (MH)^2\left(1+\frac{S^5}{C^2 M}\right).     \tag{2}
$$
这里及下文未指定的 $c,x$ 取整数。确实，在 (1) 中给每个 $x$ 换上 $x+jc,\ 0\le j<V$ 的全部代表，在每份上用 [514 第 1 节](514-projective-poisson-summation-away-from-integral-slopes.md) 的互反。实相位为
$$
   \mathrm e\!\left(\frac{h}{H}\frac{S}{s}
                     \frac{x+jc}{c V}\right).
$$
最后的实数坐标在 $[0,2]$。乘固定光滑帽，在该坐标作 Fourier 展开，系数是 $(h/H,S/s)$ 的共同光滑函数，其任意固定阶导数在模式上快速递减。按四次范数的三角不等式，逐模式将此函数并入 $\phi_s$ 即可。导数界可先按足够高的固定模式负幂归一。本篇 (2) 只需有限阶导数，故模式和收敛。每个 $c$ 下所有代表互异，且都在 $W\ge1$ 处，除以代表数 $\ge V$，得到 (1)。

## 3. 重合素数

对 (2) 可分别取 $Z$ 的实部和虚部，因对偶频率 $-h$ 仍存在，故先假设各 $z_s=Z_s(c,x)$ 为实数。对任意复数列 $z_s$ 写 $P_i=\sum_s z_s^i,\ B=\sum_s|z_s|^2$。恒等式
$$
    \mathcal E_4:=\sum_{s_1,s_2,s_3,s_4\ {\rm 互异}}
                 z_{s_1}z_{s_2}z_{s_3}z_{s_4}
       = P_1^4-6P_1^2 P_2+3 P_2^2+8 P_1 P_3-6 P_4                 \tag{3}
$$
按有序四元组计，逐项容斥或用 Newton 恒等式即得。因此
$$
   |\mathcal E_4|\le5|P_1|^4+21B^2,\qquad
      P_1^4\le 2\mathcal E_4+86 B^2\quad(z_s\in\mathbb R).
$$
用 $|P_i|\le B^{i/2}$ 对 $i\ge2$，以及 $8|P_1|B^{3/2}\le2|P_1|^2B+8B^2$ 即可。

在 (2) 中 $B^2$ 的费用 $\ll(MH)^2$。固定 $c$，对每枚 $s\nmid c$ 有 $\sup_x|Z_s|\ll H$，且按 $x\bmod s$ 的平方平均 $\ll H$，因为固定倍数的 $H$ 小于 $s/2$。$CV\ge S^2$，故不同 $s,t$ 的积 $|Z_s Z_t|^2$ 可把 $x$ 放到常数倍总长度内的完整 $st$ 周期，每对平均 $\ll H^2$。相同素数的四次平均 $\ll H^3$，合计 $M H^3\le M^2 H^2$。这一步可先补入 $c\mid x$，下面对 $\mathcal E_4$ 必须把指定的直线扣掉。

## 4. 换长后的点态界和平均界

按 (3)，取四枚不同素数，$m=s_1s_2s_3s_4\asymp S^4$。使用 [514 式 (4)](514-projective-poisson-summation-away-from-integral-slopes.md)，取 $Z=V$（此处指 514 的纵横比）以及 $(1,j),\ |j|\le V S^\delta$ 这些方向，$\delta>0$ 按最终的小幂充分小地选取。在原矩形中已删去全部 $c\mid x$，因为 $W$ 上 $|x/c|\le10 V$。该式的误差在四元组上合计至多
$$
       \lesssim (MH)^4\left(\frac1{C^2}+\frac V{S^4}\right)
                        \lesssim (MH)^2                            \tag{4}
$$
由 $C\ge SH,\ M\le S,\ V=S/H$。令
$$
          D=\frac{S^4}{CV},\qquad X=DV=\frac{S^4}C,
     \qquad H\le D\le S^2,\quad X\ge S .
$$
剩余对偶和的外因子可提出 $S^4/(C^2 V)$，内部取 $1/(DX)$ 为归一化。须处理 $m$ 的变化。置 $u=m/S^4$，准确地说所剩的权为
$$
          u^{-1}W^\perp(c/(D u),x/(X u)).
$$
乘一个在 $[1,16]$ 上为 1 的固定正轴光滑紧支帽，对 $\log u$ 作 Fourier 反演。模式 $\xi$ 给各列乘 $(s/S)^{i\xi}$，其余权在 $\xi,c/D,x/X$ 上快速递减，所有衰减常数一致。于是可先取共同的 $D,X$，且各 $Z_s$ 只多模长为 1 的常数。对偶面上用 (3) 的复数不等式。以下可截在 $|c|\le D S^\delta,\ |x|\le X S^\delta$，尾取足够多阶即可。

在保留的点上，任意这样的乘子均满足
$$
     \sum_s|Z_s(c,x)|\lesssim S .                                   \tag{5}
$$
$c=0$ 时所有项为零。否则先添上 $h=0$ 的一项，再对 $h$ 作 Poisson。由 $\phi_s$ 的统一光滑性，
$$
  |Z_s(c,x)|\ll 1+
      H\sum_{\substack{|j|\le V S^\delta\\s\mid x-jc}}1
                       +O(S^{-10}).
$$
尾在数轴上按间距 $s$ 及尺度 $s/H$ 合计即可。所列每个 $x-jc$ 均非零，绝对值是 $S$ 的固定幂以内。故每个 $j$ 只付除数级素数个数，且 $HV=S$，得到 (5)。只删掉原矩形内可见的斜率，未必足够支撑对偶面上的这个步骤。

对偶面上另有
$$
 \frac1{DX}\sum_{\substack{|c|\le D S^\delta\\|x|\le X S^\delta}}
                 (|Z(c,x)|^2+B)
          \lesssim MH\left(1+\frac{MH S^2}{DX}\right).             \tag{6}
$$
这里可恢复全部直线。$B$ 和同素数项由 $X\ge S$ 及完整周期正交给出。对 $|Z|^2$ 先在 $x$ 上用非负光滑大权放至尺度 $X S^\delta$。固定 $s\ne t,\ h k\ne0,\ |h|,|k|\ll H$，必须 $(c,st)=1$。对 $x$ 作 Poisson，除去任意负幂的尾，仅需
$$
       0<|b|\lesssim S^2/X,\qquad
                     b c\equiv h t-k s\bmod st .                   \tag{7}
$$
符号可整体翻转。因为 $0<|h|<s,\ 0<|k|<t$，右边是单位，所以 $b$ 是单位，且零频不可能。每个 $b$ 唯一确定 $c\bmod st$，$D\le S^2$ 给出至多 $\lesssim1$ 份。每份原 $x$ 和至多 $\lesssim X$，共 $O(M^2 H^2)$ 组素数和频率，得到 (6)。这里 $\lesssim$ 带的微小伸缩在 $S^2/X<1$ 时也可使用，因为 $b\ne0$。

## 5. 合计与边界

由 (5)，(3) 在新矩形中有 $|\mathcal E_4|\lesssim S^2(|Z|^2+B)$。先用 (6) 再合计 $\xi$，乘回外因子，得到
$$
 \frac{S^4}{C^2 V}\ S^2 M H
             \left(1+\frac{MH S^2}{DX}\right)
         =(MH)^2\left(1+\frac{S^5}{C^2 M}\right).
$$
连同 (4) 和第 3 节即得 (2)。各处的 $\delta$ 可按所需余量先取，之后再取固定衰减阶数。原和只须对有限多个固定阶导数有界。若光滑帽来自固定对数幂的分离，先将相应半范数归一即可。

这个证明中，$S^5/(C^2 M)$ 来自 (6) 的同素数项乘 (5) 的平方。它可能大于 1，特别是当 $M$ 只计一条稀疏余类时。式 (1) 不是原先 $d$ 取值的四次矩，也不自动给出 [473 式 (2)](473-the-signed-transform-in-one-residue-class.md)。

## 6. 复验

[程序](check_515.py) 核 900 行幂和及 604,800 个互异单项式、1,344 对频率下的 167,232 个非零对偶类与 1,539 组换长。[FourthMomentOnProjectiveRows.lean](FourthMomentOnProjectiveRows.lean) 中 8 条局部定理核矩形尺度、直线误差、零频排除与合计。执行 `python -B -X utf8 collab/codex/check_515.py`。解析估计和 (1) 未形式化。
