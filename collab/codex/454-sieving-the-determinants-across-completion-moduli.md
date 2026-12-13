# 在小除数段也跨补全模数用加法大筛

## 1. 要改进的项

记 $\mathfrak E$ 为 [453 式 (1)](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 的左边。沿用该文全部假设，$S=N^2,\ X=vR\lesssim N$。在相同书面输入下，另有
$$
 \boxed{\displaystyle
       \frac{\mathfrak E}{v}\lesssim
                 1+\frac{R\sqrt X}N+
                       \frac{R^2\sqrt{XG}}{N^2}.}                  \tag{1}
$$
在 $X$ 大于 $G$ 时，(1) 的末项比 453 的 $X^2R/(v S)$ 少一个因子 $\sqrt{X/G}$。这里用 449 的逐模界与 450 的公共 Fourier 权，但改变对 $n$ 的合计次序。

## 2. 小除数的分母也可合计

先用 [450 第 1 节](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 的局部符号，只在本节用 $N_0$ 代该文的 $N$，即 $|n|\lesssim N_0$，支撑数 $\lesssim M$。另设 $(p,\kappa)\lesssim1$。证明
$$
 \boxed{\displaystyle
 |\mathcal P_{\rm small}|\lesssim\frac{\sqrt M}{B T}
 \left[U+XR\sqrt U+\sqrt{N_0}
                    \left(X+R+XR\sqrt{B/p}\right)\right].}          \tag{2}
$$
小除数取 $d\asymp D_1\lesssim X$，$L\asymp V,\ d L=u\asymp U$。在 450 式 (5) 中取 $g=(\sigma,L)$ 固定。略去外面 $1/(B T R)$，在每个实 Fourier 参数上要估计
$$
       \sum_{d,L}\frac1L\sum_{h\bmod L}^*
          F_{d,L}(\bar h) S_0(\sigma h/L),\qquad
 S_0(x)=\sum_n c_n\mathrm e(nx).
$$
$F_{d,L}(\bar h)=\sum_\lambda w_\lambda\mathrm e_L(-\bar h P_\lambda)$ 如 450 式 (6)，权可依赖 $d,L$。$S_0$ 对 $d,L,h$ 完全共用。将该块再按 $p\mid \kappa B L$ 是否成立一分为二，令 $E_*$ 为相应块中 [449](449-multiplicative-energy-of-rounded-inverses.md) 的碰撞数 $E(d L,d)$ 的上确界。用 Cauchy，第一因子平方按 450 式 (6) 中的完整正交，至多
$$
          \lesssim (D_1 V/g) E_* .
$$
第二因子平方在 $d$ 上只付重数。$\sigma h/L$ 约分以后在长度 $\asymp V/g$ 的分母上，重数至多 $g$，用 450 第 4 节证明的加法大筛，至多
$$
           \lesssim \frac{D_1}V g\big((V/g)^2+N_0\big) M .
$$
即使 $g$ 很大也不损失，两个根式相乘至多
$$
              \lesssim \sqrt{E_* M}(U+D_1\sqrt{N_0}).               \tag{3}
$$

由 449 式 (7) 和每列 $\lesssim R$ 个标签，
$$
         \frac{\sqrt{E_*}}R\lesssim 1+\frac{XR}{D_1\sqrt V} .      \tag{4}
$$
故 (3) 中 $U$ 所给的项，除去 $\sqrt M R$ 后至多 $U+XR\sqrt U$。对另一项，若 $p\nmid\kappa B L$，第一列标签数由 449 式 (5) 的证明至多 $\lesssim 1+R/D_1$，第二列无需同样条件。平凡碰撞数至多为两列长度之积的平方，给出
$$
       D_1\sqrt{E_*}/R\lesssim D_1+R .
$$
若 $p\mid\kappa B L$，则 $V\gtrsim p/B$，用 (4) 得 $D_1\sqrt{E_*}/R\lesssim D_1+XR\sqrt{B/p}$。两种情形都在 (2) 内。$g$ 只遍历 $\sigma$ 的除数，再按 450 式 (4) 的共同包络积分即得 (2)。

## 3. 本原条件和层的倍数

回到 [452 第 3–4 节](452-nonzero-determinants-at-sparse-levels.md)。原式的公因子 $D$ 与上节的二进长度 $D_1$ 无关。沿用 $P=S/G,\ Y=T/S$，以及 452 式 (5) 的 $a,B,C,b,r_0,\tau$。取
$$
        M=P_\tau Y^2/a,\qquad N_0=S Y^2/(a\tau).
$$
第二式由 $|n|=|(t/\tau)(\ell/\ell_0)m'|$ 得到。相比 452 式 (4)，现在乘 $D/P$ 后 (2) 给
$$
 \lesssim\frac{Y\sqrt{P_\tau}}{P T b\sqrt a}
 \left(\frac{T+XR\sqrt T}{\sqrt C}
      +\frac{T+XR Y\sqrt B}{\sqrt{a\tau}}\right).                  \tag{5}
$$
第一项用 $U\lesssim T/C$，第二项用 $X+R\lesssim\sqrt S,\ p\asymp S$。而
$$
 \frac1{b\sqrt{a C}}
   =\frac{r_0\tau}{D b d}\frac1{\sqrt{B r_0 \tau}},\qquad
 \frac1{b a\sqrt\tau}
   =\frac{r_0\tau}{D b d}\frac1{B\sqrt\tau}.
$$
所以 $\sqrt B$ 被吸收。因 $Y\lesssim\sqrt T$，按 452 式 (5) 后的调和和及 $\sum_\tau\sqrt{P_\tau/\tau}\lesssim\sqrt P$，(5) 合计
$$
                  \lesssim\frac Y{\sqrt P}\left(1+\frac{XR}{\sqrt T}\right).
                                                                         \tag{6}
$$
大除数和轴仍为 $\lesssim Y/R$，零行列式仍为 $\lesssim Y/R+X\sqrt{Y/S}$。不曾在 (3) 中把依赖 $u$ 的量当成 $n$ 上的共同权。

## 4. 谱平方和

在 453 第 3 节使用 (6)，第 4 节的每个小 Hecke 除数 $h$ 改 $T$ 为 $T/h$，$\kappa=\lambda h$，仍有 $(p,\kappa)\lesssim1$。下式 $T,Y$ 取改过的长度，仍有 $Y\lesssim X$，其余共同的 $X,R,G$ 不动。用
$$
 \frac Y{v R}\lesssim1,\qquad
 \frac Xv\sqrt{\frac YS}\lesssim \frac{R\sqrt X}N,\qquad
 \frac Y{v\sqrt P}\lesssim\frac{R\sqrt G}N,\qquad
 \frac Y{v\sqrt P}\frac{XR}{\sqrt T}
                 =\frac{R^2\sqrt{Y G}}{S},
$$
加上 453 其余的 $\lesssim1$ 费用，$G\lesssim R\le X$ 给出 (1)。

## 5. 复验

[AdditiveSieveOnDeterminants.lean](AdditiveSieveOnDeterminants.lean) 的六条局部定理核对 (3)、(4) 中的费用、例外分母及回代，依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[程序](check_454.py) 核 66,312 个频率的重数与间距，4,790 组普通和 329 组例外分母，及 3,240 个 Cauchy 后的平方系数。解析估计仍为书面推导。
