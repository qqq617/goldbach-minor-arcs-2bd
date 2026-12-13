# 两份内除数共有因子时的差值第四矩

## 1. 记号和要证的估计

沿用 [387 第 2–4 节](387-moving-the-quotient-before-completing-the-square.md) 中的层和旧空间权。取
$$
 \begin{gathered}
     \sqrt S\lesssim H\lesssim S,\qquad R_0=S/H,\qquad
     m\asymp M_0,\quad s,t\asymp S/m,\quad Q=m s t\asymp Q_*=S^2/M_0,
     \\
       (Q,v)=1,\qquad m,s,t,v\text{ 平方自由},\qquad
                       (s,t)=(m,st)=1 .
 \end{gathered}
$$
$v$ 固定。所有尺度与其倒数是大参数 $A$ 的有界幂。$\lesssim$ 及光滑性同 387。取 $\mathbb E=Q_*^{-1}\sum_{m,s,t}\langle\ \rangle_Q$，可限于任意位置子集。每个 $Q$ 的位置数为除数级。

记 $k=h_1t-h_2s$，两频率非零，权为 $\psi_1(h_1/H)\psi_2(h_2/H)$，整条实轴上光滑。只取 $k=v n,\ n\ne0$。在 Maaß 尖点谱上取 [351 式 (1)](351-keeping-both-signs-through-the-cusp-transform.md) 的有符号 Bessel 核，实自变量是
$\pm\Lambda k m/(H S)$，$0<\Lambda\lesssim1$。允许把 $\Lambda$ 乘正紧区间参数再光滑积分。断言在提出 $\Lambda^{-\theta}$、按 351 式 (3) 对其余紧区间参数作光滑分离后，差值列除以 $H$ 的旧空间范数 $\mathscr Q_\pi$ 满足
$$
 \boxed{\displaystyle
         (\mathbb E\,\mathscr Q_\pi^4)^{1/4}
              \lesssim M_0^{3/4}
                \max\left(1,\sqrt{R_0/S^{6/17}}\right).}              \tag{1}
$$
这里的范数按 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md)，在 $n$ 的两种符号上取同一谱空间，按奇偶性分开即可。估计允许任意有界的谱外标量。逆元列需要共用的光滑帽和系数在第 3 节说明。

## 2. 大 $v$ 与两轴

先取 $v\ge\sqrt H$。按 $|k|\asymp K=C_2 H S/(mD')$ 分块，$D'\ge1$，可多付 $(D')^\theta$。记 $b_k$ 为该块上两频率权合计，含共同光滑截断。令 $C\mid Q,\ D_0=Q/C,\ D\mid D_0$ 为本原层及旧缩放，
$$
 N_D=\frac D{H^2}\sum_{n\ne0}|b_{v D n}|^2,\qquad
                 U_0=1+mH/S .
$$
由 [285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，该项第四矩（含 $1/D_0$）至多
$$
      \lesssim \frac{N_D^2}D+
                 \left(\frac{K N_D}{D v\sqrt Q}\right)^2.           \tag{2}
$$
每个差值有 $O(U_0)$ 组表示。固定 $h_1$ 后只在 $(s,vD)$ 整除 $h_1$ 时有解，此时 $h_2$ 在模 $vD/(s,D)$ 的一个类中，区间长 $O(H/D')$。因 $h_1\ne0$，原始表示对数
$\ll H/(s,D)+H^2/(v D D')$。另一方面 $(D,t)\mid h_2$，两个非零条件给对数 $\ll H^2/((D,s)(D,t))$。所以
$$
        N_D\lesssim U_0\min\{D/H+1/(vD'),m\}.
$$
第二个上界用 $D\mid mst$。式 (2) 的长度项乘 $(D')^{4\theta}$ 后由
$$
   \frac{U_0^2 H^2}{m v^2}
                 (1/H+1/v)^2\lesssim U_0^2/m
$$
控制。第一项的 $1/(vD')$ 部分直接给 $\lesssim U_0^2$。贡献非空时 $D'\ll HS/(m vD)$。其余部分除去 $U_0^2$ 后至多
$$
    \left(\frac{HS}{m vD}\right)^{4\theta}
               \frac{\min(D/H,m)^2}D
       \le \left(\frac{S}{m^2 v}\right)^{4\theta}\frac mH
       \lesssim m .
$$
中间在 $D=mH$ 取最大值，末步用 $S\lesssim H^2,\ 8\theta<1$。因 $U_0\lesssim m$，逐层已给 $m^3$。

现在设 $v<\sqrt H$。按 351 第 4 节添回两条轴，不添 $k=0$。例如 $k=-h_2 s$ 的轴，$vD/(D,s)\mid h_2$，有
$$
   N_D\lesssim (D,s)/(H v D'),\qquad
   N_D^2/D\lesssim S/(m H^2 v^2 (D')^2).
$$
式 (2) 的长度项 $\lesssim 1/(m v^4(D')^4)$。乘 $(D')^{4\theta}$ 仍足够。另一轴交换 $s,t$。轴的估计可分 $K$，添轴后的列须先把所有 $K$ 合在一起。

## 3. 在层 $m s t$ 上变换

设 $Y=SH/(m v)$。添轴后对 $h_1$ 作 Poisson，约束为 $h_1\equiv v\bar t n\bmod s$。按 351 式 (12)，相位为 $\mathrm e_s(\ell v\bar t n)$，$|\ell|\lesssim R_0/m$。取
$$
       d=(\ell,s),\quad p=s/d,\qquad W_*=m d t .
$$
$p$ 是 $Q$ 的正合因子。按 351 式 (2) 变换，导子 $pQ$，$M_*:=S R_0 v/m$，对偶长度 $\asymp M_*/d$。对 $|n'|\asymp T$ 令 $\gamma=d T/M_*\lesssim1$，超过上端有任意次衰减。相位和提出 $\Lambda^{-\theta}$ 后每个 $\ell$ 的系数分别为
$$
    \mathrm e_p\left(\pm n'\overline{m d v(\ell/d)}\right),\qquad
        \lesssim \frac{\sqrt{S d}}{M_*}\gamma^{-\theta}.              \tag{3}
$$
实因子为 $Y/(s\sqrt{pQ})$，与 (3) 一致。$\ell=0$ 时 $d=s$，相位为 1。这里尖点换为 $W_{W_*}$ 作用后的尖点，不改变旧空间范数。对 $s/(S/m),t/(S/m),m/M_0,\ell m/R_0,n'/T$ 和 (1) 中核的其余参数按 351 的实轴积分及双符号变换作光滑分离。特别是固定 $m,d,v$ 后，相位以外可保留一条对所有 $p,t$ 共用的光滑帽及共用的 $\ell$ 权，整数条件 $(\ell/d,p)=1$ 单列。分离前的 $\gamma$ 可在倍区间上用共同尺度替代。整个过程不对逆元相位作微分。

$\ell=0$ 时 $T\asymp \gamma R_0 v$。光滑列按长度 $T$ 归一化，逐层第四矩 $\lesssim1+T^2/Q$，由 (2) 同一乘积大筛得到。故这一列的第四范数乘 (3) 和 $\sqrt T$ 后至多
$$
       \lesssim \gamma^{1/2-\theta}
             \sqrt{\frac{m}{R_0 v}}
                 \left(1+\sqrt{\frac{R_0 v\sqrt m}{S}}\right)
         \lesssim m^{3/4}.
$$

$\ell\ne0$ 时写
$$
  S'=\frac S{m d},\quad R'=\frac{R_0}{m d},\quad V=m d v,\quad
       X_*=V R'=v R_0,\qquad
       \gamma=\frac{T}{S' X_*}.
$$
非空时 $1\lesssim R'$，$(R')^2\lesssim S'$。单列取
$$
 c_n=G(n/T)\sum_{0<|r|\lesssim R',\ (r,p)=1}
                z_r\,\mathrm e_p(\pm n\overline{V r}),\qquad |z_r|\le1 .
$$
$G$ 支在正紧区间，$r=\ell/d$，$n'$ 的两个符号可分开。该列除以 $\sqrt{T R'}$ 后再乘的总系数至多
$$
         \boxed{\displaystyle \frac{\gamma^{1/2-\theta}}{\sqrt{d v}}.} \tag{4}
$$
直接计算 $S d T R'/M_*^2=\gamma/(d v)$。各位置有除数个 $d$，可以先在每个位置按四次方分开，再一起估计。

当 $T\lesssim S'$ 时，用 [383 式 (3)](383-the-repeated-prime-and-short-dual-blocks.md) 的逐层证明，此处 $Q\gtrsim(S')^2$ 即够。第四矩
$\lesssim S'R'/T=1/(\gamma V)$，与 (4) 配合后至多常数，因 $1/4-\theta>0$。以下 $T\gtrsim S'$。用 [353 式 (13)](353-the-six-prime-range-after-the-signed-transform.md) 的逐层证明得到
$$
    \langle\mathscr A_\pi(c;T R')^4\rangle_Q
           \lesssim 1+S'R'/T+T^2/Q.
$$
前两项已够。长度项的四次方根乘 (4) 至多
$$
             \lesssim \frac{\sqrt{R_0}}{m^{1/4} d}
                    =m^{3/4}\frac{\sqrt{R_0}}{m d}.                  \tag{5}
$$
所以 $m d\gtrsim\sqrt{R_0}$ 时也已够。余下
$$
        m d\lesssim\sqrt{R_0},\qquad
            \frac{X_*}{S'}=\frac{m d v}{H}\lesssim1               \tag{6}
$$
由 $R_0\lesssim H,\ v\le\sqrt H$ 得到。

## 4. 在较小逆元模数上同时处理所有层

固定 $m,d,v$，故 $p\asymp S',\ t\asymp d S',\ Q=p\,m d\,t$。记
$$
               W=\max\big(S' V^2,(S')^{5/17} X_*^2\big).
$$
在 (6) 下有
$$
 \boxed{\displaystyle
      \sum_{p,t}\langle\mathscr A_\pi(c;T R')^4\rangle_{p m d t}
           \lesssim d S'\big(W+(S')^2 R'/T\big).}                   \tag{7}
$$
这里 $p,t$ 均平方自由且 $(p,t)=(p t,V)=1$。说明两点扩展。与 [380 式 (2)](380-two-fourth-moments-at-multiples-of-the-original-level.md) 相比，$m$ 在变动层的固定倍数中，且 $R'$ 可小于 $(S')^{1/7}$。

先令 $R'\gtrsim (S')^{1/7}$。按 380 第 2 节的原层证明，$Q\gtrsim(S')^2$，短列与大缩放逐层只付 $\lesssim V^2+S'R'/T$。这些项按 $O(d(S')^2)$ 个位置相加即得所需部分。余下的旧缩放唯一写成 $D=D_p b_0 b_1$，$D_p\mid p,\ b_0\mid t,\ b_1\mid m d$。本原卷积的公因子为 $h_0$，$d_*=D_p b_0 b_1 h_0\lesssim R'$。

把未缩放的本原向量提升回 $Q$ 后，固定 $p b_0$，余下的层因子为 $m d t/b_0\asymp m d^2 S'/b_0$。由 $W\ge S'(m d v)^2\ge m d^2 S'$，可再乘尺度 $W/(m d^2 S')$ 的因子，按 [349 第 2 节](349-inverse-twists-with-a-squarefree-modulus.md) 的 Bessel 不等式合计，得到 380 式 (3) 的 $u\asymp W/b_0$。整数分解重数只费除数界。此后目标、卷积及求和层与 380 的提升后完全相同，用 [352 式 (2)](352-the-common-factor-in-inverse-frequencies.md) 或 [368 式 (2)](368-averaging-the-inverse-column-over-both-level-factors.md) 的提升后估计，极点按 [363](363-poles-with-a-required-denominator.md)。先固定 $D_p,b_0,b_1,h_0$ 后得 $\lesssim S' W/(D_p b_0)$。恢复二范数中的 $1/h_0$ 和各 $D_p,b_0$ 的平方和，再对 $b_1\mid m d$ 计除数，得到 $\lesssim S'W$。这一做法保留了 $t$ 的实际长度，无需给它附加 $m$ 后再假设与 $V$ 互素。

若 $R'\lesssim(S')^{1/7}$，由 $m d\lesssim\sqrt{R_0}$ 还得 $m d\lesssim R'$。因 $H=S'/R'$，
$$
           V\lesssim\sqrt{S'R'},\qquad V(R')^3\lesssim S'.
$$
故 $X_*R'\lesssim S'$ 且
$$
       \max\{S',S' V^2,\sqrt{S'}\,X_*^2,X_*^3\}\lesssim S' V^2 .
$$
这正好允许使用 349，其第 4 节的短列证明仍用 $Q\gtrsim(S')^2$。对 $Y=T/(D h_0)>S'$ 的项只须 $d_*\lesssim X_*$；同样分解 $D$ 并提升到 $u\asymp W/b_0$，逐个 $p$ 用 349 式 (2) 的提升后证明给 $\lesssim W/b_0$。平方和中按 $D_p\mid p,\ b_1\mid m d$ 计数，$b_0$ 用调和和，二范数中的 $h_0$ 仍有 $1/h_0$。这证得 (7) 的其余范围。

最后令 $d\asymp D_*$。固定 $m,d$，(7) 的右边除以 $Q_*$ 为
$$
   \lesssim \frac1{m d}
       \left[V^2\max\left(1,\frac{(R')^2}{(S')^{12/17}}\right)
                                         +\frac1{\gamma V}\right].
$$
这里 $d(S')^2/Q_*\asymp1/(m d)$。先乘 (4) 的四次方，再按 $m,d$ 合计，两份调和和均可支付。首项开四次方只剩
$\lesssim M_0^{1/2}\max(1,\sqrt{R_0/S^{6/17}})$，末项由 $1-4\theta>0$ 给出常数界。合并 (5)、零模式、两轴和大 $v$，即得 (1)。
