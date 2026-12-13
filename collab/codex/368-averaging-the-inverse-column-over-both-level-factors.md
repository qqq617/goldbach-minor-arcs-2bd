# 逆元列同时平均层的两个因子

## 1. 目标和第一轮的分解

本篇给出 [360 式 (7)](360-a-single-scale-for-the-six-prime-remainder.md) 的书面证明。用 [352](352-the-common-factor-in-inverse-frequencies.md) 的 Fourier 系数、低谱高、光滑性与 $\lesssim$，特别只在左侧取所需的低谱高 Maaß 尖点谱。$s,t'\asymp S$ 均平方自由，$(s,t')=1$，$v$ 平方自由且 $(v,s t')=1$。取
$$
 \begin{gathered}
 S^{2/7}\lesssim R\lesssim\sqrt S,\qquad X=v R\lesssim S,\qquad
                         S\lesssim T\lesssim S X,\\
 c_m=H(m/T)\sum_{\substack{0<|r|\lesssim R\\ (r,s)=1}}
                  z_r\,\mathrm e_s(\pm m\overline{v r}),
                       \qquad |z_r|\le1 .
 \end{gathered}
$$
帽和 $z_r$ 对所有 $s,t'$ 共用。对上述位置的任意子集，有
$$
 \boxed{\displaystyle
  \sum_{s,t'}\left\langle\mathscr A_\pi(c;T R)^4\right\rangle_{s t'}
    \lesssim S\left(W+\frac{S^2 R}{T}\right),\qquad
                    W=\max(Sv^2,S^{5/17}X^2).}                       \tag{1}
$$
包含 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的全部旧空间。记 $v_*=\sqrt{W/S}$，$R_*=X/v_*=\min(R,S^{6/17})$。

先沿 352 第 4 节处理原层缩放。原本原层、缩放、Hecke 公因子依次记为 $C_{\rm orig},D,h_0$。$T/D\le S$、$Y=T/(D h_0)\le S$ 及 $d_*=D h_0>R$ 这些部分的估计只需 $W\ge S v^2$ 和 $R^2\lesssim S$。故它们对每个 $s$ 合计 $\lesssim S v^2+S^2 R/T$。余下固定
$$
 D=D_s b_0,\quad D_s\mid s,\quad b_0\mid t',\quad
 d_*=D_s b_0 h_0\lesssim R,\quad Y=T/d_*> S,\quad W'=W/b_0 .
$$
$D_s,b_0$ 平方自由。按 [361](361-two-original-frequencies-at-a-large-common-divisor.md) 取两个长 $Y$ 的原列的归一化卷积 $B_n$。对固定 $D_s,b_0,h_0$ 证明
$$
  \sum_{s:D_s\mid s}\sum_{t':b_0\mid t'}\sum_f
          \left|\sum_n B_n R_f^{(s t')}(n)\right|^2
                         \lesssim \frac S{D_s} W'                    \tag{2}
$$
即够。因为 $h_0$ 在二范数中有 $1/h_0$，每一原层分开 $D$ 只费除数幂，而 (2) 允许对 $D_s,b_0$ 在平方和中按调和和计数。

对每个 $s$ 用 352 第 1 节的第一次提升和换层。沿用
$$
  L_0=Y^2/(S W)\lesssim R_*^2/d_*^2,\quad
  l\asymp_{\log} L_0/Z,\quad P=s b_0 l,\quad \Omega=V^2/Z .
$$
$L_0\lesssim1$ 或两次低位主值之差、截断及对角等项按该文直接满足 (2)，因为 $L_0\lesssim W'$。现有 $L_0\gtrsim1$。第一次交换后的本原层为 $C\mid P$，$D_0=P/C$，$b_i\mid D_1\mid D_0,\ Z_0\le 1/D_0$。对应的谱高为 $V$，共同公因子 $u\asymp U$。用 361 式 (1)、[362 式 (1)](362-counting-pairs-of-dual-frequencies.md) 及 [363 式 (1)](363-poles-with-a-required-denominator.md) 已可逐 $s$ 处理，余下只有
$$
       U\le S^{4/17},\qquad T_1,T_2\gtrsim XR,\qquad
                    \mathcal V_1\mathcal V_2 .                      \tag{3}
$$
以下所有 $s$ 必须一起估计。为与第二轮区分，沿用 361 的 $\mathcal E$，它已除以 $V^2$ 且含 $Z_0$。

## 2. 让第一轮对偶相位与 $s$ 无关

固定 $l$，写
$$
  d_s=D_0/(D_0,b_0 l)\mid s,\qquad E=[D_s,d_s]\mid s,\qquad
  L=\frac{b_0 l E}{D_0},\quad C=L\,\frac{s}{E}.                      \tag{4}
$$
$L$ 为整数。**先固定 $E$ 再固定 $D_0\mid b_0 l E$**，后者只费除数幂。其他旧形式除数也固定。先对 $u$ 用范数三角不等式，带着 $1/U$。于是每个 $u$ 单独处理，$(u,C D_1)=1$ 只限制 $s$ 的子集。下文写出一列的数据，暂省 $i$。如 [338 第 2–4 节](338-small-denominators-in-the-inverse-twist.md)，在 $|r|\asymp M$ 固定符号后令
$$
 D_i=d_* b_i u,\quad g=(D_i,v|r|),\quad
 k=v|r|/g=w k_0,\quad x\equiv\pm(D_i/g)\bar s\bmod k .
$$
$g\mid D_i$ 此时可固定。$w$ 是 $k$ 中部分含于 $C$ 的素数幂的乘积，$c_0=(C,k_0)$。由于 $(v r,s)=1$，$w,c_0$ 都只涉及 $L$，可以按 $L$ 固定。扭转层 $C'$ 在 $w$ 外等于 $C$ 的相应部分，固定有理数 $f=C'/C$，其分子分母支于 $w$，只有除数幂个可能。$c_0$ 与 $w$ 互素，故
$$
       W_*=C'/c_0=(s/E)\,L',\qquad L'=L f/c_0\in\mathbb N_{>0}.
$$
删 Euler 指标 $e$ 和对偶取出指标 $b'$ 均按 338 固定。则
$$
    x e\bar w W_*\equiv
            \pm(D_i/g)e\bar w\,\overline E\,L'\pmod {k_0}.           \tag{5}
$$
取逆再乘 $\pm b'$ 仍与 $s$ 无关。这里 $\overline E$ 存在，因为 $E\mid s$ 且 $(k_0,s)=1$。允许 $k_0=1$。

还需核对变换中的单位标量。模 $w$ 的 Gauss 展开含扭转特征在 $x\overline{k_0}$ 的值或其共轭，因 $x$ 在模 $w$ 也有上述表示，可分出只依赖 $s$ 的特征值。对 338 式 (8) 的正合因子矩阵，取参考矩阵
$$
   W_*^{-1/2}\begin{pmatrix}a_0 W_*&b_*\\ c_0 W_*&d_0 W_*\end{pmatrix},
                  \qquad a_0 d_0 W_*-b_* c_0=1 .
$$
把实际矩阵右乘参考矩阵的逆，左下角为 $W_*(k_0 d_0-d' c_0)$，被 $C'$ 整除，$d'W_*$ 为实际矩阵去标量后的右下角。商的右下角为
$$
              -k_0 b_*+d'a_0 W_*\equiv k_0/c_0
                 \pmod{\operatorname{cond}(\omega_{\pi'})}.
$$
最后一步用扭转中心特征导子整除 $W_*$，$c_0$ 是单位。故矩阵比较留下的 $r$ 权只依赖 $k_0/c_0$ 和固定特征。其余 Fricke、局部标量和谱奇偶值在固定表示及标签后与 $r$ 无关。这样既未把 $s$ 的逆元留进长列，也未要求 $k_0$ 为素数。

## 3. 共用光滑权和离散支撑

取 $I_i=Y/(b_i U)$，实际 Mellin 变换采用实尺度
$$
                      I_{i,s}=I_i s/S .
$$
将原列中的帽写成 $F_i((u/U)(s/S)y)$，$y=m/I_{i,s}$。在 $s/S$ 的固定紧区间上先作光滑 Fourier 分离，所得每一模式的 $y$ 帽与 $s$ 无关，系数有任意次衰减。第一次换层中的层帽按 [286 第 5 节](286-averaging-over-one-prime-of-the-level.md) 在取各 $s$ 的上确界以前就用同一 Mellin 积分分离。对每个频率都是共同的 $n^{i\xi}$，层和核的标量在平方和外按 339 式 (5) 估计。故可先对 $s$ 求和再对频率积分。两种分离都不需要在 $s/S$ 上对以下实相位求导。

互反后的实相位系数和变换导子除以列长分别为
$$
 \frac{D_i I_{i,s}}{s v |r|}
       =\frac{d_*Y u}{S U v |r|},\qquad
     \frac{k_0^2 W_*}{I_{i,s}}=\frac{k_0^2 L' S}{E I_i}.
$$
因此 338 式 (10) 的对数变换、平移都与 $s$ 无关。$I_{i,s}$ 与 $I_i$ 的平方根比是有界标量。取
$$
  B\asymp1+\frac{d_*Y}{S v M},\qquad B M\lesssim R .
$$
由 338 式 (11) 及同一 Plancherel 证明，对数变量任意预定的有限阶 $j$ 的导数二范数至多 $\lesssim B^j$，再加一次实谱参数导数亦然。表示相关的权只剩所述共同标量和谱参数。

对 $(r,s)=1$ 这一限制，在两列上**各自**独立地将范围内所有素数随机均匀分成红蓝两色。对一个正整数 $n$ 记 $\omega(n)$ 为不同素因子的个数。则
$$
 \mathbf1_{(r,s)=1}
  =\mathbb E\left[
     2^{\omega(|r|)}\mathbf1_{\text{$|r|$ 的素因子均蓝}}\,
     2^{\omega(s)}\mathbf1_{\text{$s$ 的素因子均红}}\right].          \tag{6}
$$
因 $2^{\omega(n)}\le\tau(n)$，在谱二范数中对此期望用三角不等式只损小幂。固定两次着色后，$s$ 在一个子集内，两列 $r$ 各自有固定支撑。应先按 (5) 消去单位分子中的 $s$，再扩大非负谱和。这样即使扩大的层含 $r$ 的素因子也无需回到原相位。

固定 $w$ 上的特征并使用第 2 节的分离。原 Gauss 系数的模至多 $\sqrt w/\varphi(w)$，故可在每一特征的列中计入 $\sqrt w$，余下在特征上取平均，模小于 1 的标量按界提出。由 338 式 (10) 得到 [365 式 (1)](365-additive-frequencies-with-a-character.md) 的一列，其中
$$
      \zeta_i=(e b')^{2\theta-1},\qquad \beta_i=(v,w),
                         \qquad \theta=7/64.
$$
$\psi$ 为扭转特征或其共轭在模 $w$ 上的延拓。$\beta_1\beta_2\le\mathfrak c(l)$ 如 352 第 2 节，因 $p\mid(v,w)$ 强迫 $p^2\mid l$。以上处理对每个特征与可能的局部层分别一致，不按一层的特征数再付平方费用。

## 4. 第二次换层的尺度

按 $i$ 分别使用 338 式 (9) 和 362 第 3 节的 $e^{2\theta} C'/C\le w$，得到
$$
 T_i,\ \zeta_i w_i T_i
      \lesssim \frac{X^2 C V^2}{I_i}
       \lesssim \frac{b_i}{D_0} T_*,
   \qquad T_*=\frac{X^2 Y b_0 U}{W}\,\Omega
          \lesssim v_* R_*^3 U\frac{b_0}{d_*}\Omega .              \tag{7}
$$
第一项用 $e C'\le C w_i^2$，第二项用 $e^{2\theta} C'\le C w_i$，不要对两项都乘 $w_i$。由 (3)、(7)，[367 式 (1)](367-choosing-how-many-columns-to-transform.md) 成立。

对固定 $V$ 谱带在单位区间内冻结第一次谱参数，处理方式同 367 第 2 节，平方费用多至多一个 $V$。在冻结后对本原乘积用 Hecke 关系，
$$
 \left(\sum_m a_{1,m}\lambda_\pi(m)\right)
 \left(\sum_n a_{2,n}\lambda_\pi(n)\right)
    =\sum_{(h,C)=1}\sum_n c_{h,n}\lambda_\pi(n),
 \quad c_{h,n}=\sum_{ij=n}a_{1,h i}a_{2,h j}.
$$
对 $h$ 在谱二范数中取和，故可在每个 $h$ 去掉 $(h,C)=1$。这一点用到了 367 式 (2) 的范数和形式。若需取谱参数导数，乘积法则给两个分别适用的输入。局部标量应在此步以前按模提出，无须对它求导。对每个 $h$ 已有与 $s$ 无关的 $c_h$。

取
$$
 Z_+=\max(1,Z),\quad V_-=\min(V,\sqrt{Z_+}),\qquad
          Y_2=\frac{S W'D_0}{L_0 E}\frac{Z_+}{V_-}.               \tag{8}
$$
$Y_2\gtrsim S/E$，可按需要放大允许的小幂使 $Y_2\ge S/E$。把层 $C=L(s/E)$ 上的未缩放本原向量提升到 $Ly$，$y=(s/E)j$，$j\asymp Y_2 E/S$。范数平方的倍率为群指数 $\lesssim j$，连续谱采用 [285 第 3 节](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的入射项内积，亦为同一倍率。按 Bessel 不等式，合计 $1/j$ 得下界常数，同一 $y$ 的重复仅除数级。于是每个 $h$ 的本原谱平方和除以 $V^2$ 并对 $s$ 合计后，以 $V^{-2}\sum_{y\asymp Y_2}\mathcal S_V(Ly,c_h)$ 控制。谱带可只增大固定倍数。这里使用了全谱正性，包括第二次换层前重新放进的低位平凡来源。

## 5. 合计两轮的费用

由 (4)、(8) 及 $E\le D_s D_0$，
$$
   V L Y_2\gtrsim S W = S^2 v_*^2,\qquad
   Y_2\gtrsim \frac{S W'}{L_0 D_s}
            \gtrsim \frac{S^2 v_*^2 d_*^2}{b_0 D_s R_*^2}.
$$
因此 367 式 (2) 中的长度项除去 $Y_2$ 后分别满足
$$
 \begin{aligned}
  \frac{X^2 T_*^2}{V L Y_2^2}
      &\lesssim\frac{R_*^{10} U^2}{S^4}
                   \frac{b_0^3 D_s}{d_*^4}\,\Omega^2\lesssim\Omega^2,\\
  \frac{(X R)^2}{V L Y_2}
      &\lesssim R_*^2 R^2/S^2\lesssim1,\\
  \frac{X T_*}{V L Y_2}
      &\lesssim R_*^4 U\,\Omega/S^2\lesssim\Omega,\\
  \frac{T_*^2}{R^2 V L Y_2}
      &\lesssim R_*^4 U^2\,\Omega^2/S^2\lesssim\Omega^2 .
 \end{aligned}                                                       \tag{9}
$$
第一行正用 $R_*^5 U\le S^2$，由 $5\cdot6+4=2\cdot17$。最后一行用 $R_*\le R$ 及 $4\cdot6+2\cdot4<2\cdot17$。其余条件来自 $D_s b_0\le d_*$ 及 $R\lesssim\sqrt S$。

在固定 $l,E,D_0$ 上计回第一次的 $Z_0\le1/D_0$ 和固定第一次谱参数的费用，(3) 对所有 $s$ 的贡献至多
$$
      \lesssim\frac{V}{D_0}\mathfrak c(l) Y_2(1+\Omega)^2
        =\frac{S W'}{E L_0}\,\mathfrak c(l)
                         \frac{V Z_+}{V_-}(1+\Omega)^2 .             \tag{10}
$$
对 $E$ 用 $D_s\mid E$ 和 $\sum_E 1/E\lesssim1/D_s$，再以 352 式 (3) 的 $\sum_l\mathfrak c(l)\lesssim L_0/Z$ 合计。于是 (10) 合计至多
$$
             \lesssim \frac{S W'}{D_s}
                          \frac V{V_-}\frac{Z_+}Z(1+\Omega)^2 .
$$
恢复第一次的 $V^2$，乘 [339 式 (5)](339-a-fourth-moment-after-raising-the-level.md) 的核。$Z\ge1$ 时余下 $\Omega\max(1,\sqrt\Omega)(1+\Omega)^{2-D'}$。$Z<1$ 时余下 $V^3 Z^9(1+V^2/Z)^2(1+V)^{-D'}$。两式对固定幂范围内的二进变量合计只费允许损失，取 $D'$ 足够大。由此证明 (2)，进而得到 (1)。

若在应用中 $H$ 和 $z_r$ 是其他归一化变量及位置的光滑函数，须先作共同模式分离再用本篇。允许模式的外部标量依赖位置和表示，按模长估计。不能把 (1) 直接用于随 $s$ 任意变化的 $z_r$。

## 6. 复验

在仓库根目录运行 `python -B -X utf8 collab/codex/check_368.py`。[程序](check_368.py) 检查 324 组有限正交及 3,564 个单位类的重构，2,660 组局部均值及 494 组极点来源计数。另验 440,532 组 (5) 的相位、矩阵商和尺度，其中 47,646 组同时出现部分素数幂及非平凡正合因子，27,198 组在变化层与固定层有公因子。27,555 组指数检查含 (9) 第一行取等的 69 组。

[DoubleSwitch.lean](DoubleSwitch.lean) 和 [DualFrequencies.lean](DualFrequencies.lean) 在锁定的 Lean 4.36.0 与 Mathlib 下共通过 28 条局部定理，其中前者新增 15 条，无警告。公理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括频率分母、变换长短的分界、单位同余、矩阵比较及 (9) 的实数指数估计。上面的谱大筛应用、解析变换和 (1) 的总和仍为书面推导。
