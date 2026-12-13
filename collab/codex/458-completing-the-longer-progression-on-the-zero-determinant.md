# 零行列式中按除掉步长后的长度选择补全方向

## 1. 较长的对偶列

沿用 [453 式 (1)](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 的 $\mathfrak E$，即层 $Q=q_0t$ 上的低位 Maaß 尖点谱平方和，以 $JTR$ 归一，对至多 $\lesssim S/G$ 个 $t$ 求和再乘 $G/S$。第一列为层外本征值的光滑和，长度 $J\lesssim S$。第二列为长度 $T$ 的谱系数和，带共同光滑权和
$$
  C_p(i)=\sum_{\substack{0<|r|\lesssim R\\(vr,p)=1}}
            z_r\,\mathrm e_p(\lambda i\overline{vr}),\qquad
       |z_r|\lesssim1,\quad 0<|\lambda|\lesssim1 .
$$
保持 $S=N^2,\ s,t$ 各是两枚 $\asymp N$ 的素数的积，$p/s,q_0/s$ 为至多固定对数幂的整数，$(p,v)=1$，固定 $s$ 后 $p,\lambda,v$ 和这列的权对全部 $t$ 共用。光滑导数和谱高的约定同 453，$\lesssim$ 允许任意预定小幂。改取
$$
      1\le G\lesssim R\lesssim N,\qquad X=vR,\qquad
             S\lesssim T\lesssim SX,\qquad X\le S A^{-c_1},          \tag{1}
$$
其中 $c_1>0$ 固定。以下在 [449](449-multiplicative-energy-of-rounded-inverses.md)–[454](454-sieving-the-determinants-across-completion-moduli.md) 的书面输入下证明
$$
 \boxed{\displaystyle
        \frac{\mathfrak E}v\lesssim
             1+\frac{R\sqrt G}N+
                     \frac{R^2\sqrt{X G}}S+
                     \frac{R X\sqrt G}S .}                         \tag{2}
$$
与 454 相比，$X$ 可以越过 $N$。原来零行列式的 $R\sqrt X/N$ 已吸收到 1，末项来自非零行列式。所有估计仍固定原平移 $A$。

## 2. 在秩一分解里比较两个实际长度

对 [451 式 (1)](451-zero-determinants-with-inverse-twists.md) 的 $\mathcal Z_c$，本节不要求 (1)，只用 451 的条件。另有逐模界
$$
     \boxed{\displaystyle
       |\mathcal Z_c|\lesssim \frac1R+\frac{X^2}{RT}
                                          +\frac{|\kappa|}p.}       \tag{3}
$$
写 $i=a x,\ u=b x,\ k=b y,\ w=a y,\ (a,b)=1$。两组长度记作 $K,H$，有 $KH\asymp T$，允许小幂伸缩。经该文第 2 节的单位反演，第一列两因子的步长为 $m_1=[h,e_1]$、$m_2=g d$，第二列用 $[h,e_2]$、$g d$。两列已经用共同实 Fourier 基分离，可以**各自在除去步长后**选择较长的那一列作 Poisson。按选择后的次序，写原尺度为 $L,J_*$，步长为 $m,l$，故
$$
    \frac Lm\ge\frac{J_*}l,\qquad
          (L l)^2\ge L J_* m l,\qquad ml\ge hg .
$$

对固定 $l\mid j,\ j\asymp J_*$，用 451 第 3 节，非零分解式
$$
     v r a_0=\kappa m j+p z,\qquad |a_0|\lesssim p m/L
$$
给 $\lesssim1+Xm/L$ 种 $z$，每种只有除数个 $r$。若右边为零，仍按 $p\mid\kappa m j$ 计 $j$。因而单列除以 $T$ 的上界为
$$
   \lesssim
   \min\left(\frac{R}{m l},\
          \frac1{m l}+\frac X{L l}+\frac{R|\kappa|}p\right)
   \lesssim
   \frac1{g h}\min\left(R,\
        1+X\sqrt{\frac{g h}T}+\frac{R|\kappa|}p\,g h\right).         \tag{4}
$$
第二步先用 $1/(Ll)\lesssim1/\sqrt{Tml}$，再用 $m l\ge gh$。若总按原始 $K,H$ 大小选择，不能得到这一步。

乘两列和提升数 $g$，再除以 $R$。在 [451 式 (3)](451-zero-determinants-with-inverse-twists.md) 的位置，常数项和末项的合计仍为 $\lesssim 1/R+|\kappa|/p$。中间项可直接平方，得到
$$
       \sum_{g\mid c}\sum_{h\lesssim T}
              \frac{X^2 g h}{T}\frac1{g R h^2}
               \lesssim \frac{X^2}{RT}.
$$
这里 $h$ 原来同时整除 $a,b$，只取到尺度上限，故是调和和。这证明 (3)。

## 3. 非零行列式的另一项长度

先估 [453 式 (2)](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 的乘积指标形式。允许 $\kappa$ 代 $\lambda$，$|\kappa|T\lesssim pX,\ (p,\kappa)\lesssim1$。以 $Y=T/S,\ P=S/G$ 记，$1\lesssim Y\lesssim X$。原层两个 Poisson 后，几何模数 $c\gtrsim S^2$，而 $T\lesssim SX$ 仍比 $c$ 小固定幂。因此 [452](452-nonzero-determinants-at-sparse-levels.md) 在本原反演之前排除两轴的步骤有效。零行列式的 $\ell$ 选择数至多 $\lesssim Y$，乘 (3) 并除以 $v$ 后至多
$$
    \lesssim \frac{Y}{vR}\left(1+\frac{X^2}T\right)
                         +\frac{YX}{vT}
       =\frac YX+\frac XS+\frac RS\lesssim1 .                       \tag{5}
$$
非零行列式中，反演后两轴的费用仍为 $\lesssim Y/R$，用的是 $R^2\lesssim S$。大除数的费用由 [450 式 (2)](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 第二行及 [452 第 4 节](452-nonzero-determinants-at-sparse-levels.md) 给同一上界，不用 $X^2\le S$。

小除数仍可用 [454 式 (2)](454-sieving-the-determinants-across-completion-moduli.md)。该式只用到 [449 式 (4)–(7)](449-multiplicative-energy-of-rounded-inverses.md) 的碰撞数与 $\sqrt{E_*}/R$ 及 $D_1\sqrt{E_*}/R$ 两个上界，未用 $X\le N$。在 454 式 (5) 第二项，原来用 $X+R\lesssim\sqrt S$ 将 $\sqrt S\,Y(X+R)$ 换成 $T$。保留 $X$，则该式应写为
$$
 \lesssim\frac{Y\sqrt{P_\tau}}{P T b\sqrt a}
 \left(\frac{T+XR\sqrt T}{\sqrt C}
      +\frac{T(1+X/\sqrt S)+XR Y\sqrt B}{\sqrt{a\tau}}\right).
$$
这里 $a,b,B,C$ 及 $P_\tau$ 是 452 第 2–4 节的反演尺度和倍数计数，$Y\lesssim\sqrt T$ 由 $Y\lesssim S$ 得。两项的分母拆分及调和求和不变，除 $v$ 后得
$$
 \lesssim\frac Y{v\sqrt P}
         \left(1+\frac{XR}{\sqrt T}+\frac X{\sqrt S}\right)
 \lesssim \frac{R\sqrt G}N+\frac{R^2\sqrt{XG}}S+\frac{RX\sqrt G}S .
$$
中间项等于 $R^2\sqrt{YG}/S$。由 (5) 和 453 第 2–3 节的正谱截断、二范数及光滑变换，乘积指标已有 (2)。

## 4. 层外乘法

照 453 第 4 节把两谱列先作 Hecke 乘法，公因子 $h\ge\sqrt{JT}/S$ 的合并列用普通谱大筛。余下改 $T,J$ 为 $T/h,J/h$，前者仍 $\gtrsim S$，$\kappa=\lambda h$ 满足第 3 节要求，因 $(h,Q)=1$ 且 $p/s$ 至多固定对数幂。对 $h$ 在二范数中只付调和和。非单位短指标须重新计费。先在形式系数中补上被 $st$ 的大素因子整除的项，数量 $\lesssim (J/h)/N$。用长列整周期正交及原层大筛后，除以 $v$ 的费用至多
$$
           \lesssim (1+X)/(vN)\lesssim1,
$$
正是 $R\lesssim N$。小因子 $q_0/s$ 仍按 453 作整除反演。于是 (2) 成立，未将任何层内指标当作层外本征值。

## 5. 复验

[复算](check_458.py) 枚举 16,878 对步长选择，其中 4,648 对改变方向，检查 5,744 次取整命中，18,810 组秩一归一权及 18,316 组长度，其中 17,516 组有 $X>N$。[LongProgression.lean](LongProgression.lean) 核对选择方向、(4) 的平方代价、(5)、非单位和跨模数的尺度。解析估计与谱变换仍是书面证明。
