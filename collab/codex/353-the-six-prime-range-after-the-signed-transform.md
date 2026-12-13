# 先合并差值的两个符号，六素数项至 $A^{.05625}$

## 1. 消去的范围

取 [350 式 (14)](350-two-fourth-moments-for-the-six-prime-range.md) 尚余的 $\mathcal V_6^{(350)}$。保留该文第 1 节全部整数窗、单位条件、独立物理格、素性、重数及 $\mu(e)$。这里仍是逐个充分大的偶数 $A$，$L=\log(2A)$。$r$ 为 $e$ 中唯一的大素数，$e=j_0 r$，$\rho=\log_A r$，$\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。六个左素数的升序指数为 $x,y,z,t,u,w$，$\nu=x+y+w$。尺度和费用沿用 350 式 (2)
$$
 \begin{gathered}
  \sigma=x+2\rho,\quad f=\nu-q+\rho,\quad h=2q+f-1,\quad r_0=\sigma-h,\\
  E_0=q+f/2+3\sigma/2-1,\quad B=E_0+(.25-\sigma)_+,\quad C_0=B+f/4,\qquad
  \theta=7/64 .
 \end{gathered}
$$
$S,F,H,R_0=S/H,R$ 的指数依次为 $\sigma,f,h,r_0,\rho$。以下 $\lesssim$ 均允许任意预定小幂。要证明的书面估计是
$$
 \boxed{\begin{gathered}
  \mathcal C=C_0+\tfrac12(r_0-2\sigma/7)_+\le-.0001
     \quad\Longrightarrow\quad
  \sum H_<(n,P_w)(\log b)\mu(e)D_{be}(n)\ll_J A L^{-J},\\
       .0515<\rho\le .05625\quad\Longrightarrow\quad
                             \mathcal C\le-.00019 .
 \end{gathered}}                                                     \tag{1}
$$
$D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$，$J>0$ 任意。第一行适用于 $\rho$ 更大的格。以下除最后的长列单位模式外，所有费用都在 $.0515\le\rho\le .0625$ 上估计。

连续约束只需
$$
 \begin{gathered}
 x\ge.13938,\quad 2x+.2495\le\nu\le1-3x,\quad
 .5495\le q\le.5625,\quad \nu\le q+.00021,\quad f\ge.0303,\\
        2.6(\nu-2x)+2q-3\rho\ge1.5993 .
 \end{gathered}                                                       \tag{2}
$$
最后一条用 $w\le\nu-2x$ 及 350 第 1 节的二选一。即使 $\rho=.0625$，$w\ge.265$ 时左边也至少 $1.6005$。由 (2) 有
$$
 \sigma/7+.031\le r_0,\quad 2r_0\le\sigma-.0208,\quad
   f\le r_0-.0139,\quad \rho\le r_0-.0141,\quad
   4f\le\sigma-.0135,\quad 2\theta(h+\sigma)\le h-.0497 .            \tag{3}
$$

## 2. 两种重合情况放在同一式子里

沿用 350 第 2 节的差商及式 (4)，$G\ll F$，$g\asymp G$，$g$ 与 $A$ 可不互素。$k=0$、$j=0$、$p=p'$ 或两枚右素数都共用的费用仍由 350 第 2–3 节和 [341 第 4 节](341-two-right-factors-and-the-smallest-left-prime.md) 给出。$p=p'$ 时额外的 $(1+F m_1/S)^{1/2}$ 的指数不超过 $.000105$，用 $f\le\rho+.00021$。其余位置有 $p\ne p'$。设
$$
 a=m_0,\quad \alpha=\log_A a\in\{0,\rho\}+o(1),\quad
    s=p u_1 v/a,\quad t'=p'u'_1 v'/a,\quad
 S_a=S/a,\quad R_a=S_a/H,\quad
   Q=a s t'\asymp S S_a .
$$
这里 $t'$ 只指第二侧的剩余整数。$a=1$ 或恰为共用的一枚右素数。染色和大小使 $a,s,t'$ 平方自由且两两互素，$(Q,A)=1$。差值为 $k=h_1t'-h_2 s$。因 $H\ll S_a$ 且 $(s,t')=1$，每个 $k$ 至多一次。记
$$
 \begin{aligned}
       J_*&=G S/m_2,\quad K_*=H S_a,\quad
        B_a=E_0-3\alpha/2+(.25-\sigma+\alpha/2)_+,\\
       \mathbb E_a T_\pi&=(S S_a)^{-1}
               \sum_{\rm 位置}\langle T_\pi\rangle_Q .
 \end{aligned}
$$
当 $a$ 在一个素数格中变动时此处 $S_a$ 等归一化用该格的共同尺度。$g\mid p-p'$ 只有除数个，故位置总数 $\lesssim S S_a$，按 $Q$ 的素因子分解计。$B_a\le B-\alpha$。连续谱与全纯谱仍用普通谱大筛，两个长度不超过层，归一化的相对指数至多 $E_0-3\alpha/2$。$E_0\le0$，在 (1) 的条件下它严格小于零。

对 Maaß 尖点谱，先固定 $|j|\asymp J_1\lesssim J_*$ 及其符号。沿用 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的归一化 $\mathscr P_\pi=\mathscr A_\pi(a_j;J_1)$，$a_j$ 仍含模 $g$ 的加性相位。按 350 式 (5) 提出层外固定指标的二阶矩，Hecke 除数 $v_0\mid A$ 有 $\mu(v_0)\ne0$，故平方自由。$j$ 列和差值列的相对费用为
$$
      \lesssim A^{B_a}(\mathbb E_a\mathscr P_\pi^2\mathscr Q_\pi^2)^{1/2}.
                                                                    \tag{4}
$$
$\mathscr Q_\pi$ 为第二列除以 $H$ 后的旧空间范数，外面的 $(G/F)^{1/2-\theta}(J_1/J_*)^{1/2-\theta}\lesssim1$ 已放宽。若先分 $|k|\asymp K$ 再用 (4)，须再乘 $(D')^\theta$，$D'\asymp K_*/K,\ D'\ge1$。具体地，外因子 $D\sqrt{Z_1}/g$ 乘 $\sqrt{J_*}$ 给重合损失 $a^{-1/2}$，位置数给 $a^{-1}$，固定指标给 $(1+\sqrt A/Q)^{1/2}$。对第一列有
$$
    (\mathbb E_a\mathscr P_\pi^4)^{1/4}\lesssim A^{P_a},\qquad
         P_1=f/4,\quad P_a=(2f+\rho)/4\quad (a>1).                  \tag{5}
$$
$a=1$ 用 350 式 (6)，条件 $G^4\lesssim S$ 由 (3) 给出，且 $G^2/R^2\lesssim G$。$a>1$ 直接用 [285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，每层第四矩 $\lesssim1+J_1^2/Q\lesssim1+G^2 a$。

## 3. 过大的 Hecke 除数和两条轴

若 $v_0\ge H$，仍按 $K$ 分块。差值的表示唯一；固定 $h_1$ 后，$h_2$ 在模 $v_0$ 的一个类里，故 $\sum_m|b_{v_0 m}|^2\lesssim H$。$T=K/v_0\ll S_a$，$J_1T/Q\lesssim G$。用 348 式 (6) 并付 $(D')^\theta\lesssim(H S_a)^\theta$ 后，相对指数至多
$$
          B+(f-h)/2+\theta(h+\sigma)\le-.0101 .                    \tag{6}
$$
余下 $v_0\le H$。把 $|k|$ 的分块合起来，取正负号合用的原光滑权，按 [351 第 4 节](351-keeping-both-signs-through-the-cusp-transform.md) 在 Maaß 尖点谱和内添回 $h_1 h_2=0$ 的项。这里只加 $k\ne0$ 的轴。下面另估每条轴，允许在轴上重新分 $|k|\asymp K$。

先记一个不带加性扭转的第四矩。$F_2$ 为正半轴光滑帽，按 285 的本原权 $w_\pi$，则对任意 $Y_1\gtrsim1$，
$$
 \sum_{\pi\ {\rm prim.}\ C}w_\pi
       \left|Y_1^{-1/2}\sum_m\lambda_\pi(m)F_2(m/Y_1)\right|^4
                    \lesssim1 .                                     \tag{7}
$$
这里只求原来的低谱高 Maaß 尖点形式。$Y_1\le\sqrt C$ 时用 285 式 (5)。$Y_1>\sqrt C$ 时用 [283 式 (4)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md)，取 $p=1$、本原层 $C$ 的 Fricke 算子，标量为单位模。对偶长 $M=C/Y_1$。在 $T\lesssim M$ 块上按 $T^{-1/2}$ 归一化后，剩余因子 $\lesssim(T/M)^{1/2-\theta}$；光滑权按同文分离，逐块仍用 285 式 (5)，因 $T^2\lesssim C$。$T\gg M$ 的尾部按任意次衰减合计，$M<1$ 同理。此处没有连续谱极点。

例如 $h_1=0$，$|k|=s|h_2|$。取原层 $C\mid Q,\ D_0=Q/C,\ D_1\mid D_0$ 的旧缩放，$d=(D_1,s)$，$\beta=v_0 D'$。$v_0 D_1\mid k$ 要求 $v_0 D_1/d\mid h_2$。故本原系数是 $\lambda_\pi((s/d)m)$，$m$ 长 $Y_1\asymp H d/(\beta D_1)$。由 Hecke 关系的反演
$$
   \lambda_\pi(c m)=
       \sum_{\substack{k'\mid(c,m)\\(k',C)=1}}
                  \mu(k')\lambda_\pi(c/k')\lambda_\pi(m/k') .
$$
对 $c=s/d$ 应用，第一因子按 $c^\theta$ 付费，余下在 $Y_1/k'$ 上用 (7)。分离后的帽保持光滑，因为 $k/K$ 离零，$h_2/H$ 的尺度至多常数倍。空列不计。按 285 式 (6) 的缩放和 $H$ 的归一化，第四矩每项至多
$$
 \lesssim\frac{D_1^2 Y_1^2(s/d)^{4\theta}}{D_0 H^4}
 \lesssim\frac{S_a}{H^2\beta^2}
$$
因 $d\le D_0,\ 4\theta<1$。$h_2=0$ 交换两侧。代入 (4)，$(D')^\theta\beta^{-1/2}\le1$，轴的相对指数至多
$$
             B_a+P_a+(\sigma-\alpha-2h)/4
                   \le C_0+(\sigma-2h)/4\le-.0065 .                \tag{8}
$$
$a>1$ 时用 $B_a\le B-\rho,\ f\le\rho+.00021$。

## 4. 有符号的变换和逐层的界

添轴后用 351 式 (11)–(13)，将 $S$ 在差值上的尺度改成 $S_a$，即 $Y=S_a H/v_0$，$k=h_1 t'-h_2s$。层仍为 $Q=a s t'$。先在共同的实轴光滑权上按模 $s$ 对 $h_1$ 类作 Poisson，指标 $|\ell|\lesssim R_a$。令
$$
 d_1=(\ell,s),\qquad M_*=S R_a v_0,\qquad
               \gamma=\frac{d_1 T}{M_*}\lesssim1 .
$$
两种 Bessel 核的尺度仍为 $\Lambda\asymp_{\log}(G/F)(J_1/J_*)$。现在正合因子为 $s/d_1$，另一个因子为 $a d_1 t'$。所以对偶长 $M_*/d_1$，在 $|m|\asymp T$ 上，除以 $H$ 后的系数因子及相位为
$$
       \lesssim\frac{\sqrt{S d_1}}{M_*}\gamma^{-\theta},
      \qquad
       \mathrm e_{s/d_1}\!\left(\pm m
                  \overline{a d_1 v_0(\ell/d_1)}\right).             \tag{9}
$$
$\Lambda^{-\theta}$ 已随 $G,J_1$ 在 (4) 中支付，**没有** $(D')^\theta$。式 (9) 的长度由 $(s/d_1)Q/Y$ 直接得出。权在 $m/T,\ell/R_a,j/J_1$ 上按 351 第 4 节分离。旧空间按整个正合因子算子取范数。只有在得到相位后才在 $\ell$ 上取分组的三角不等式；同一组的 $\ell$ 在列内合并。

$\ell=0$ 时 $d_1=s$，相位取 1，$M_*/d_1\asymp R_0 v_0$。用 348 式 (6) 和 $T^{1-2\theta}$ 的单调性，(4) 内根式的平方至多
$$
           \lesssim \frac{1}{R_a v_0}+\frac{G}{S_a}a .
$$
确实首项来自 $S s T/M_*^2$，而 $J_1 T/Q\lesssim G T/S_a$。用 $f+2\rho-\sigma\le-.0766$，两项都使 (4) 省固定幂。为避免 $E_0=0$ 时的歧义，可用 $B\le0$，这是由 (2) 得到 $E_0\le0$，而 $\sigma\le.25$ 时 $E_0+.25-\sigma=q+f/2+\sigma/2-.75<-.03$。

$\ell\ne0$ 时令 $S'=S_a/d_1,\ R'=R_a/d_1$。对非空组 $R'\gtrsim1$，且 $R'^2\lesssim S'$。相位中 $\ell/d_1$ 与 $s/d_1$ 互素，故系数平方和至多 $\lesssim(T+S')R'$，由完整周期和频率重数得到。若 $T\le S'$，(4) 内根式的平方由 348 式 (6) 至多
$$
       \lesssim
     \frac{1+G T/S_a}{d_1 R_0 v_0^2}
                    \left(\frac{M_*}{d_1 T}\right)^{2\theta}.        \tag{10}
$$
将两项分别最大化。第一项取 $T\gtrsim1$，第二项取 $T\le S_a/d_1$。两种相对指数分别至多
$$
     B+\theta\sigma-(1/2-\theta)r_0\le-.0028,\qquad
     B+f/2-(1/2-\theta)r_0\le-.00108 .                               \tag{11}
$$
第二项保留了 $T/S_a$，没有把第一项的 $S^{2\theta}$ 乘到第二项。

设 $T\ge S'$，写对偶列为 $c_m$，包括光滑帽及 (9) 同组的逆元和，不含前因子。采用 $\mathscr A_\pi(c;T R')$ 记号，(4) 内平方根至多
$$
   \lesssim\frac{\gamma^{1/2-\theta}}{\sqrt{d_1 v_0}}
                    A^{P_a}(\mathbb E_a\mathscr A_\pi(c;T R')^4)^{1/4}.
                                                                    \tag{12}
$$
因为 $S d_1 T R'/M_*^2=\gamma/(d_1 v_0)$，再用 (5) 和 Cauchy。逐层有
$$
        \left\langle\mathscr A_\pi(c;T R')^4\right\rangle_Q
               \lesssim 1+S'R'/T+T^2/Q .                          \tag{13}
$$
具体地，对 $D_1\mid D_0=Q/C$，置 $d=(D_1,s/d_1)$。由 349 式 (3) 原理，$N=D_1\sum_m|c_{D_1 m}|^2/(T R')$ 满足
$$
 N\lesssim\min\{R',(1+S'D_1/(dT))(1+R'd/S')\},
       \qquad N^2/D_1\lesssim1+S'R'/T,\qquad N\lesssim D_1 .
$$
第二式按 349 式 (11) 第一式推得，第三式用 $T\ge S'$ 直接展开。用 285 式 (5) 及 $N^2(1/D_0+T^2/(D_1^2Q))$ 即得 (13)。这里 $T$ 刚达到 $S'$ 时不能从 $N^2/D_1$ 的上界中删掉 $S'R'/T$。实际有 $S'R'/T\asymp 1/(\gamma a d_1 v_0)$，(12) 的 $\gamma^{1/2-\theta}$ 足以支付其四次方根。

记 $\delta_1=\log_A d_1$，代回 (4) 得到相对指数至多
$$
      B_a+P_a+
      \max\{-\delta_1/2,\ r_0/2-\alpha/4-\delta_1\}.              \tag{14}
$$
若 $a>1$，两个分支（取 $\delta_1=0$）分别至多 $-.0362,-.0081$。若 $a=1,\ d_1>1$，有 $\delta_1\ge\rho+o(1)$，两个分支分别至多 $-.0155,-.00074$。这就处理了所有重合项和 $\ell$ 与 $s$ 不互素的所有项。

## 5. 只剩没有共有标签的单位模式

$a=d_1=1,\ T\ge S$。此时 $S'=S,\ R'=R_0$，$Q=s t'$。由 (3) 有 $S^{1/7}\lesssim R_0\lesssim\sqrt S$，取 $X=v_0 R_0\lesssim S$。$s,t',v_0$ 平方自由且两两互素。固定 $s$ 后，在 (12) 第二个第四矩内将 $t'$ 扩至全族，重数 $\lesssim1$ 由 $g\mid p-p'$ 给出。因为 (9) 不含 $t'$，按 351 第 4 节取得的帽与 $\ell$ 的权在每个 Fourier 模式上共用，故可用 [352 式 (1)](352-the-common-factor-in-inverse-frequencies.md)，得到
$$
   \mathbb E_1\mathscr A_\pi(c;T R_0)^4
       \lesssim \max(v_0^2,S^{-4/7}X^2)+1/(\gamma v_0) .           \tag{15}
$$
(5) 中第一列的第四矩已经在独立的 Cauchy 因子中处理。代回 (12)，
$$
 \frac{\gamma^{1/2-\theta}}{\sqrt{v_0}}
      \left(\max(v_0^2,S^{-4/7}X^2)+1/(\gamma v_0)\right)^{1/4}
                   \lesssim \max(1,R_0/S^{2/7})^{1/2} .
$$
这里无需对 Hecke 除数的大小再付一份例外谱损失。故 (4) 的相对指数至多 $\mathcal C$。由 (2) 和 $\rho\le.05625$ 得 $\mathcal C\le-.00019$。在第一行规定的任何格中，先把各小幂损失选在余量以下，再按 350 及 341 恢复两次平方和完整周期，即证 (1)。

将 $\mathcal C\le-.0001$ 的格估去，仍按代表点分配原有过渡格，实际尺度允许 $o(1)$。沿用 350 的右因子分离及 $5!$ 重数，得到书面余式
$$
     \boxed{\displaystyle I(A)=2\mathcal H_4^{(344)}(A)+
               \mathcal V_6^{(353)}(A)/60+O(A L^{-1/2}).}           \tag{16}
$$
六素数项保留 $\mathcal C>-.0001$，因而 $r>A^{.05625},\ j_0<A^{.00625}$（按代表点）。其中所有共用素数的模式均已得到幂节省。仍有 $x=y=z=t=u=.146,\ w=.27,\ \pi=.5,\ \eta=\rho=.0625$，此时 $E_0=0,\ C_0=.015625$。即使单独将 (15) 改成 $O(v_0^2)$，这里第一列的损失仍须处理。四素数项未由本文估去。

## 6. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_353.py`。[脚本](check_353.py) 对 414,990 对分母核对 352 式 (6) 及局部权，对 1,219 组对偶相位核对 7,314 个有符号同余，另验 4,792 个轴项和 24,705 组由递推式生成的形式 Hecke 系数反演。7,907 组有理数参数中，5,883 组在 (1) 第二行内，另 845 组只被第一行覆盖，1,179 组未被 (1) 覆盖。样本比例不代表余项大小。

[CommonDenominator.lean](CommonDenominator.lean) 及 [SignedRight.lean](SignedRight.lean) 在锁定的 Lean 4.36.0 与 Mathlib 上一并复编，通过 28 条局部定理，其中 8 条来自 [TwoRight.lean](TwoRight.lean)，其余 20 条为本次新增。无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。连续尺度和 (1) 第二行由有理不等式证明。351–353 的分析变换、谱求和以及 (16) 未形式化为端点定理。
