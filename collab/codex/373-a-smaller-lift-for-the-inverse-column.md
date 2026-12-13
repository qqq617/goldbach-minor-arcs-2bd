# 逆元列的提升倍数可以小于 $v^2$

## 1. 目标

取 [368 第 1 节](368-averaging-the-inverse-column-over-both-level-factors.md) 的 $s,t',v,c_m,\mathscr A_\pi$。允许 Maaß 和全纯两种尖点谱，平凡中心特征，低谱高。同文以 $\lesssim$ 允许任意预定的小幂，$S$ 至少为 $A$ 的固定正幂。现在限制
$$
      S^{.30}\le R\le S^{.3522},\qquad X=vR\le S,\qquad
             S\le T\le SX,\qquad Q=st'\asymp S^2 .
$$
取
$$
     v_*=\max(1,X/S^{.3525}),\quad
     R_*=\frac X{v_*}=\min(X,S^{.3525}),\quad W=S v_*^2 .
$$
特别是 $R\le R_*$。本篇证明
$$
  \boxed{\displaystyle
   \sum_{s,t'}\langle\mathscr A_\pi(c;T R)^4\rangle_{st'}
              \lesssim S^2\left(v_*^2+\frac{S R}T\right).}           \tag{1}
$$
下一篇将在 $v\le S^{.0001},\ T\ge S^{1.29}$ 时量化。为此还记录第一轮几何和中除双极点外各项的固定幂余量。假设输入光滑范数和原谱高只损任意小幂。尺度条件的固定常数倍不影响下文。

## 2. 原层处理

用 [352 第 4 节](352-the-common-factor-in-inverse-frequencies.md) 的 $C_{\rm orig}\mid Q,\ D\mid Q/C_{\rm orig},\ d=(s,D),\ N_D$。在该处的估计中
$$
              RX/S=v_* R_*R/S\le v_* .
$$
故 $T/D\le S$ 时，$N_D/\sqrt D\lesssim1+\sqrt{SR/T}$ 和 $T N_D/(D S)\lesssim1+T/(D S)+RX/S$ 给每层 $\lesssim v_*^2+SR/T$。$T/D>S$ 时 $N_D\lesssim 1+RD/S\lesssim v_*$。作本原 Hecke 乘法。公因子 $h_0$ 给出 $d_*=D h_0,\ Y=T/d_*$。合并 $Y\le S$ 的短列仍只需 $v_*^2$。若 $Y>S,\ d_*>R_*$，固定 $h_0$ 的范数费用为
$$
       \lesssim h_0^{-1}(1+R d_*/S)(1+X/d_*)\lesssim v_*/h_0,
$$
用 $R_*\le d_*\le X$，先将乘积展开。

余下 $Y>S,\ d_*\le R_*$，$D=D_s b_0,\ D_s\mid s,\ b_0\mid t'$。记
$$
  W'=W/b_0,\qquad L_0=Y^2/(S W)\le R_*^2/d_*^2 .
$$
仍用 368 式 (2) 的 $B_n$。因 $d_* R\le S^{.7047}$，由完整周期 $\|B\|_2^2\lesssim1$。按 368 提升到长 $W'$ 的层变量，$L_0\le1$ 用 [371 式 (1)](371-a-quantitative-trace-bound-at-the-original-level.md)。其余用 371 式 (2)，光滑层和在同一测试的三角不等式之内。对角项至多 $\lesssim W'$ 每 $s$。按 [364 第 4 节](364-a-level-switch-between-two-spectral-bands.md) 交换几何模数中的层变量和 $l$。**第一次保留所有连续谱**，含两来源都平凡的情形。由 371 可直接在几何侧分块。$Z$ 足够小的尾部由所选零点阶数及平凡界省任意幂，$Z$ 上端自动受限。其余分块有
$$
   l\asymp L_0/Z,\qquad P=s b_0 l,\qquad \Omega=V^2/Z,\qquad
   H_Z(V)\lesssim
   \begin{cases}
      Z^{10}(1+V)^{-D'},&Z<1,\\
      Z^{-1}(1+\Omega)^{-D'},&Z\ge1 .
   \end{cases}                                                       \tag{2}
$$
由 371 所给的有限阶导数和两支振幅界，逐块用 005c 第 2 节即可。$V$ 为新层谱高，任取足够大 $D'$，$b$ 在 371 中相应取大。以下用 361 的 $\mathcal E$，含 $Z_0$、除以 $V^2$。加回 $V^2$，乘 (2)，再合计 $Z,V$。每个 $s$ 所需的费用为 $W'$，允许在最后的长列上对 $D_s\mid s$ 一起估计为 $(S/D_s) W'$。

## 3. 大公因子、短对偶列和极点

逐项检查 $\mathcal E$。以下列出的是**除去**核合计所允许的因子以后、相对 $W'$ 的界。放宽到 $\lesssim$ 前，各处只花有限次除数估计及所引文中的任意小幂。

**大 $U$。** 对 $U\ge S^{4/17}$ 用 [361 式 (2)–(4)](361-two-original-frequencies-at-a-large-common-divisor.md)。常数项乘 $L_0/W'$ 后
$$
        \lesssim\frac{R_*^2}S+
             \frac{R_* R}S+\frac{R_*^2R^2}{S^2}\ll S^{-.295}.
$$
确实 $L_0 R S/Y=Y R/W$，且 $b_0\le d_*$。长度项另允许 $\Omega^{-1}$。当 $U\ge S^{.0002}\sqrt{L_0}$，直接界给 $L_0/U^2\le S^{-.0004}$。其余有 $d_* U R\le S^{.0002}R_*R<S$，故可用两坐标计数 (4)。该文第 4 节给
$$
             \lesssim\frac{R_*^2}{U^3}+\frac1U
                                  \ll S^{-.0008}.
$$
这里需要稍微移动 $\sqrt{L_0}$ 的分界，以免等号处没有余量。

**$U\le S^{4/17}$ 且两列均为余项，至少一列短。** 采用 [362 式 (1)](362-counting-pairs-of-dual-frequencies.md) 及该文第 5 节。其允许的因子为 $\mathcal B(l)V(1+\Omega+V/\Omega)$，这里 $\mathcal B$ 用 352 式 (3)。长度项的比值至多
$$
     \lesssim R_*^2 R^2/S^2+R_*^4 R/S^2\ll S^{-.23}.
$$
常数项在 $v\ge S^{7/34}$ 时至多
$R_*^4/(S v^2)\le S^{-.0017}$。其余情况使用
$$
     \frac{L_0 (l,v)^2}{W'}
            \le \frac{R_*^4}{R^2 S}\le S^{-.19},\qquad
     \frac{X^3}{W R}=\frac{v R_*^2}S\le S^{-.089}.
$$
首式用 $v/v_*=R_*/R$。362 所用的 $U\lesssim R$ 和 $D_i I_i\lesssim S X$ 仍成立。

**一列是极点。** 用 [363 修正后的式 (4)–(8)](363-poles-with-a-required-denominator.md)。由 $L_0\lesssim R_*^2/d_*^2$，中项和首项在核合计后相对费用至多 $\lesssim R_*^2/S\le S^{-.295}$。第三项必须保留单位谱区间的 $V$，并与 $b_2\mid D_0$ 给出的第二界取小，合计后为
$$
       \lesssim (X^2/W)\sqrt{L_0 b_0/R}
                    \lesssim R_*^3/(S\sqrt R)\le S^{-.0925}.
$$
该处不要求 $R_*\le R$，余量足以用于式 (3)。参见 [442](442-the-spectral-height-in-the-single-residue-bound.md)。

**两列都是极点。** 这里直接用 [372 式 (1)](372-the-cost-of-two-residues-with-a-squarefree-divisor.md)，$S/b_0\le W'$。在 $Z\ge1$ 时恢复 $V^2$ 后核至多为 $\Omega(1+\Omega)^{-D'}$，在 $Z<1$ 用 (2) 的第一行。此项只给目标尺度。

## 4. 长对偶列

沿用 368 第 2–5 节的 $E,L,D_0,V_-,Z_+,T_*,Y_2$。此处 $L$ 是第二次换层的固定层因子。两列均长，故 $T_i\gtrsim XR$。该文式 (5) 的单位相位消去、式 (6) 的着色和 (7) 的尺度计算未用 $R_*\le R$。令
$$
                       Y_2'=S^{-.0002}Y_2 .
$$
仍有 $Y_2'\ge S/E$，因为 $W'D_0/L_0\ge S d_*^2/(b_0 R_*^2)\ge S^{.295}$。用 $Y_2'$ 提升并代入 [367 式 (2)](367-choosing-how-many-columns-to-transform.md)，将长度项与 $Y_2'$ 比较，相应于 368 式 (9) 的四个比值在除去 $\Omega$ 的各相应幂后依次至多
$$
  \lesssim
   S^{.0004}\frac{R_*^{10} U^2}{S^4},\qquad
   S^{.0002}\frac{R_*^2 R^2}{S^2},\qquad
   S^{.0002}\frac{R_*^4 U}{S^2},\qquad
   S^{.0002}\frac{R_*^6 U^2}{R^2 S^2}.
$$
末项在本篇保留真正的 $R^2$ 分母。第一、末项的指数分别至多
$10(.3525)+8/17-4+.0004<0$ 和
$6(.3525)+8/17-2(.30)-2+.0002<0$，中间两项也都小于零。故 368 式 (10) 的右端可以乘 $S^{-.0002}$，其后按该文原样合计。

综上，固定 $D_s,b_0,h_0$ 时，已提升的原层对角及双极点除外，第一次换层的几何部分给 368 式 (2) 的右端乘
$$
                            \lesssim S^{-.0002}.                     \tag{3}
$$
这里已合计第一次的几何块及换层后的全部谱高。非长对偶列的部分可先逐 $s$ 得此界。两次换层对频率的 Mellin 分离、截断均按 364 及 368 中的次序，在保留任意小幂的估计中可把误差取到任意负幂。较大的 $V$ 先按 (2) 截断，所有层和归一化输入都在固定幂以内。

将 $D_s,b_0,h_0$ 按 368 第 1 节恢复即证 (1)。特别在 $v\ge S^{.0001}$ 时
$$
        \frac{v_*}v=\max(1/v,R/S^{.3525})\le S^{-.0001}.
$$
这就把大 $v$ 的项从最后需要显式对数常数的范围中分离出来。
