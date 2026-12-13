# 周期列第四矩中与加性分母互素的全部几何模数

## 1. 本篇证明的范围

取 [354](354-a-determinant-after-two-fourier-transforms.md) 的 $Q,g,X,\lambda,W$ 和 $\mathcal G_c$，$g\ge2$，$\theta=7/64$。沿用该文任意小幂约定。取光滑倍区间 $c=Qv,\ v\asymp Y\gtrsim1$，记 $Z=X^2/(QY)$。在 $Z\gtrsim1$、$X\lesssim g\sqrt Q$ 下，本篇证明书面界
$$
 \boxed{\displaystyle
     \left|\sum_{\substack{v\asymp Y\\(v,g)=1}}\beta_v\mathcal G_{Qv}\right|
               \lesssim \frac{g^3 Q^\theta}{\sqrt Q},
                       \qquad |\beta_v|\le1 .}                     \tag{1}
$$
$W$ 在每个物理块上共用，也允许光滑依赖 $v/Y$。若 $g\lesssim Q^{1/8}$，右端 $\lesssim Q^{-1/64}$。此处 $(Q,g)=1$，故限制等同于 $(c,g)=1$。$Z$ 可小至任意充分小的负幂，损失是相应的小幂；更小的几何自变量按 [005c 第 2 节](moments/005c-a-test-function-for-switching.md) 在选谱帽时指定足够高的零点阶数。式 (1) **没有**包含 $(v,g)>1$ 的部分，不能据此直接推出 354 的 (T)。

## 2. 在 $g^4$ 层上分配指标

先给出使用 [355](355-averaging-the-translated-cusps.md) 的具体估计。令 $j_*,w,B$ 为模 $g$ 的单位，$B$ 是正整数。指标 $l,m,n,v'$ 各在一个给定的模 $g$ 单位类，绝对值长度分别记为 $J,M,N,V$，可以分开固定符号，取 $v'>0$。$I$ 为正整数，长度 $\mathcal I$。考虑
$$
  \sum_{l,m,n,v'} a_l b_m c_n d_{v'}
    \sum_I\frac{\mathrm e_g(w I)}{g^3 I}
       \mathcal S_{j_*}(l,B m n v';g^3 I)\,
       W_1\!\left(\frac{I}{\mathcal I},
          \frac lJ,\frac mM,\frac nN,\frac{v'}V\right) .            \tag{2}
$$
$\mathcal S_{j_*}$ 取 354 式 (9) 之前的次序，$W_1$ 是共用光滑帽。假设
$$
 \Xi^2=\frac{B J M N V}{g^6\mathcal I^2}\lesssim1 .
$$
则 (2) 的绝对值至多
$$
 \boxed{\displaystyle
 \lesssim g B^\theta(1+\Xi^{-2\theta})
        (1+MN/g^4)^{1/2}(1+JV/g^4)^{1/2}
                     \|a\|_2\|b\|_2\|c\|_2\|d\|_2 .}              \tag{3}
$$

**谱展开。** 先用 355 式 (7) 取 $B_0=g^3$，第一个尖点指标为 $B m n v'$，第二个为 $l$。必要时两个指标同时变号并改 $j_*$ 的符号。以 $4\pi\sqrt{B|l m n|v'}/(g^3 I)$ 为几何变量，把其余参数在归一化紧区间上 Fourier 分离，变量帽分开保留，模式及所需导数的绝对和只费小幂。用 [Drappeau 引理 4.4、4.5](https://arxiv.org/html/1504.05549v3#S4.SS1) 及 355 的归一化。$x\bmod g$ 的和给 $g R_{P_{w j_*} f}(l)$，可能有共同符号改变。模 $g$ 的特征取平均。每个谱变换的费用至多
$$
     \lesssim_D (1+\Xi^{-2\theta})(1+|t|)^{-D}
$$
对任意固定 $D$，全纯以权代谱高。这里对例外谱用 [Humphries 文中列出的 Kim–Sarnak 界](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=3)，在实谱高处把该引理的衰减次数增加可用 Bessel 微分方程反复分部积分。因 $\Xi\lesssim1$，产生的几何幂至多是允许的损失。故下文容许固定多项式的谱高损失。

**两列合并。** 在每个 $\chi$ 的层外 Hecke 本征基上，第一尖点正指标只含 $\overline{R_f(1)\lambda_f(Bm n v')}$。第二尖点按 355 式 (2) 等于 $\lambda_f(|l|)R_{P_{w' } f}(\pm1)$，其中 $w'$ 是固定的单位类，因为 $l$ 的模 $g$ 类固定。所有指标都与谱层 $g^4$ 互素。可用 $\lambda_f(k)=\chi(k)\overline{\lambda_f(k)}$ 把 $l$ 的本征值与第一侧放在同一方向，纯特征并入系数。将 $m,n$ 合为 $u=|m n|$，得系数 $b'_u$，$\|b'\|_2\lesssim\|b\|_2\|c\|_2$。

记 $\lambda_f$ 为 $\lambda_0$。先分离 $B$，用
$$
 \lambda_0(B u v')=
    \sum_{e\mid(B,u v')}\mu(e)\chi(e)
         \lambda_0(B/e)\lambda_0(u v'/e).
$$
$e\mid B$ 的个数只费小幂。$\lambda_0(B/e)$ 至多 $\lesssim B^\theta$，由同一 Kim–Sarnak 界及全纯、连续谱的层外界。固定 $e_1=(e,u),\ e_2=e/e_1$，要求 $u=e_1 u_1,\ (u_1,e_2)=1$ 及 $v'=e_2 v_1$，分列保留。再对 $\lambda_0(u_1 v_1)$ 同样反演，记公因子为 $h$。取 $u_1=h u_2,\ v_1=h v_2$，得到两部分
$$
        \lambda_0(u_2),\qquad \lambda_0(|l|)\lambda_0(v_2).
$$
第二部分用 Hecke 乘法合并，所得指标不超过常数倍 $JV$，二范数至多
$\lesssim\|a\|_2(\sum_{e_2 h\mid v'}|d_{v'}|^2)^{1/2}$，按 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的除数界，额外特征模长至多 1。此列乘无穷远的 $R_f(1)$，用 355 式 (4)。第一部分乘 $R_{P_{w'} f}(\pm1)$，因 $u_2$ 在固定的单位类，取 $s=w'/u_2\bmod g$ 后由 355 式 (2) 及 (1) 用长度 $MN$ 的大筛。两部分在谱上用 Cauchy，故可各自选择共轭方向。$h$ 的合计只需
$$
 \sum_h\left(\sum_{e_1 h\mid u}|b'_u|^2\right)^{1/2}
        \left(\sum_{e_2 h\mid v'}|d_{v'}|^2\right)^{1/2}
                       \lesssim \|b'\|_2\|d\|_2
$$
由 Cauchy 和除数界成立。较短指标按倍区间先分块。全程只用了层外 Hecke 关系，不需要把各尖点坐标当作同一个本原向量。这证明 (3)。

## 3. 除数标签与短余类

应用 354 式 (9)，保留 $D,C,b,d,L_*,C_*,\Delta,a_0,a_1$。令
$$
 U=D L_* a_0,\quad T=(U,Q),\quad H=U/T,\quad Q'=Q/T,\quad
        v=H v',\qquad c_0=Q' v'.
$$
这里 $U\mid Qv$，故 $H\mid v$。$T$ 只有除数个选择，$H$ 还须计数。固定 $H,T$ 后，$D,L_*,b,d,a_0$ 都整除 $U$，只有除数级的选择。另取 $a_1\asymp K$，于是 $a=a_0 a_1$。给 $I_0$ 取尺度 $\mathcal I=X/(D b a_0 K)$。在 (2) 中取 $B=Q'$，$m=m_1$，并分正负号及倍区间。有效尺度为
$$
     M\lesssim\frac{g^2}{\Delta K},\quad
     N\lesssim\frac{g^2}{a_0 K},\quad J\lesssim\frac{g^2 d}{b},
                 \qquad V=Y/H .                                    \tag{4}
$$
每个非空区间的尺度 $\gtrsim1$。因 (3) 中的 $MN\lesssim g^4$，第一个大筛括号只费小幂。记
$$
 \mathcal R=\frac{g^2}{\Delta K M}\frac{g^2}{a_0 K N}
                         \frac{g^2 d}{b J}.
$$
则 $\Xi^{-2}=Z\mathcal R$，因为 $U\Delta=D^2 b d a_0$。各归一化帽以及从 (9) 取出的 $I_0/\mathcal I$ 的倒数均可并入 $W_1$，满足 (2) 的导数条件，关键是 [354 式 (5)](354-a-determinant-after-two-fourier-transforms.md) 已对固定行列式给出快速衰减。比 (2) 多的系数因子至多
$$
     \frac{\varphi(c)/\varphi(C)}{D^2 b d a \mathcal I}
                       \lesssim \frac1{d X} .                       \tag{5}
$$
未固定的 $v'$ 上的公因子条件、$\varphi$ 比值和 $\beta_v$ 均可留在 $v'$ 列中。

固定 $H,T,D,L_*,b,d,a_0$ 及 $v'\equiv z\bmod g$。此时 $l$ 的类已定，$m,n$ 的类在再固定 $a_1$ 后都确定。$j_*,w$ 可依赖这些已固定标签，在每次 (3) 中为单位。写 $J_z,V_z$ 为 $\ell$ 列（即 (2) 的 $l$）和 $v'$ 列相应类的候选数。$M_{z,a_1},N_{z,a_1}$ 为另两列的候选数。**先合计 $a_1$，不逐个用区间上界。** 由 354 式 (8)–(9)，$a_1 m,a_1 n$ 各在一个固定类中，数其乘积再用除数界得
$$
    \sum_{a_1\asymp K}\sqrt{M_{z,a_1}N_{z,a_1}}
        \lesssim \sqrt{(1+K M/g)(1+K N/g)} .                      \tag{6}
$$
且 $a_1 m,a_1 n,l$ 三个类各是 $z$ 乘一个固定单位，故有效的 $z$ 个数至多
$$
               W_0\lesssim\min(g,J,V,K M,K N).
$$
由 $J_z\lesssim1+J/g,\ V_z\lesssim1+V/g$，在 (6) 以外再付 $W_0\sqrt{(1+J/g)(1+V/g)}$ 即足。即使 $K M$ 或 $K N$ 小于 $g$，这个限制仍在。

将 $H$ 也取一个倍区间，其长度记号仍写为 $H$。这一块有 $O(H)$ 个 $H$ 值，其余各标签如上合计。由 (3)–(6)，得到总费用
$$
 \boxed{\displaystyle
  \lesssim\frac{g Q^\theta H}{d X}\,(Z\mathcal R)^\theta
       \sqrt{(1+K M/g)(1+K N/g)}\ W_0
          \sqrt{(1+J/g)(1+V/g)(1+JV/g^4)} .}                       \tag{7}
$$
已放宽 $(Q')^\theta\le Q^\theta$。这里的 $H$ 是除数标签的一段长度，与 353 的第一个 Poisson 长度没有关系。

## 4. 连续尺度不等式

说明 (7) 为何不超过 (1)。以下只在本节改用以 $g$ 为底的对数，计小幂前先将固定倍数略去。对于 $g$ 有界或次幂损失已覆盖 $g$ 的情况，亦可直接由 (7) 得到结论。记
$$
 \begin{array}{c|cccccccccccc}
 \text{尺度}&b&d&H&V&Z&K M& K N&J&g^2/\Delta&g^2/a_0&g^2d/b&W_0\\
 \hline
 \text{指数}&b_*&d_*&h&v&z&m&n&j&M_*&N_*&J_*&w
 \end{array}
$$
各指数非负，且
$$
 \begin{gathered}
 h+v+z\le2,\quad 0\le w\le\min(1,v,m,n,j),\\
 m\le M_*\le2,\qquad n\le N_*\le2,\qquad j\le J_*=2+d_*-b_*,\\
                   M_*+N_*+J_*\le6+2d_*-h .
 \end{gathered}                                                       \tag{8}
$$
末行是 $H\le U=D L_* a_0\le b d\Delta a_0$，用 $L_*\le b d$。取 $u=2\theta<1/2$，写 $p(t)=(t-1)_+$。计算 (7) 与 (1) 之比的平方的对数，得到
$$
 \begin{aligned}
  \mathcal L={}&-4-2d_*+h-v-(1-u)z+2w+p(v)+(j+v-4)_+\\
              &+\sum_{(t,T_*)=(m,M_*),(n,N_*),(j,J_*)}
                                 (p(t)+u(T_*-t)).
 \end{aligned}                                                       \tag{9}
$$

若 $j+v\le4$，取 $\alpha=1/(2-w)\in[1/2,1]$。在 $w\le t\le T_*\le2$ 有
$$
       p(t)+u(T_*-t)\le\alpha(T_*-w).
$$
这是直接用连接 $(w,0),(2,1)$ 的弦，再用 $u\le\alpha$。对 $(j,J_*)$ 可用同一式另加 $(1-\alpha)d_*$，因为伸出 2 的长度至多 $d_*$。对 $v$ 取 $T_*=v$。由 (8)，
$$
  \mathcal L\le -4-2d_*+h-v+2w+
        \alpha(6+2d_*-h+v-4w)+(1-\alpha)d_*
         =(1-\alpha)(h-v-d_*-2+2w)\le0 .
$$
若 $j+v>4$，则 $j>2$。最后的和至多 $3+d_*-b_*$，前两项各至多 1，第三项至多 $J_*-1$。用 $j+v-4\le d_*-b_*+v-2$，
$$
       \mathcal L\le-3+h-2b_*+p(v)+2w
                         \le -1-\min(1,v)+2w\le0 .
$$
二者都给 (1)。小幂许可可先用于把三个有效长度截在 (4) 各上界的小幂倍内，尾部按 354 的任意次衰减合计。固定的尺度扰动对 (9) 的影响至多是误差的固定倍，可先选得任意小。至此未在 $c$ 的完整范围取绝对值，(1) 只对含 $(v,g)=1$ 的和成立。

## 5. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_356.py`。[脚本](check_356.py) 对 742,182 个上三角代表检验 355 的行 Hermite 分解，以及 20,772 次置换、127,755 个尖点相位，其中 44,655 个模数变量不是模 $g$ 的单位。另以 $\chi(k)\lambda(n)$ 为形式基逐项核对 30,000 组 Hecke 合并，共 603,886 项。100,000 组有理尺度中有 139 组满足 $j+v>4$。

[DeterminantSwap.lean](DeterminantSwap.lean) 在锁定 Lean 4.36.0 与 Mathlib 上通过 10 条局部定理，无警告，所用公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括 (8) 推出 (9) 非正的连续不等式以及 $g\le Q^{1/8}$ 下的最终指数，未形式化谱恒等式和解析估计。
