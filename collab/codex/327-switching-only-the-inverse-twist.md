# 换层后只变换逆元列

## 1. 层平均的形式

这里处理第二次补全频率带加性相位的情形。与 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 及 [286](286-averaging-over-one-prime-of-the-level.md) 一样，使用平凡中心特征的谱大筛归一化，$\lesssim$ 允许任意预定 $A^\epsilon$。所有正尺度及倒数都以 $A$ 的固定幂为界。外部谱公式和变换在本文仍是书面输入。

固定平方自由数 $s=P_* v\asymp S$，$P_*$ 为素数。取
$$
  1\lesssim R\le P_*,\qquad 1\lesssim X,\quad S\lesssim Y,\quad
  N=XY,\qquad q_0=s q_b,\quad (s,q_b)=1,\quad
  W\gg1,\quad L_0=N/(q_0 W).
$$
设 $a\ge1$，$(a,s)=1$，$z$ 为任意整数，$(w,s)=1$。取
$$
 \begin{split}
 C_s(m)&=\sum_{\substack{0<|r|\lesssim R\\(r,s)=1}}
             u_r\,{\rm e}_s(wm\bar r),\qquad |u_r|\le1,\\
 c_n&=\frac1{\sqrt{XYR}}\sum_{jm=n}
        F(j/X){\rm e}_a(zj)G(m/Y) C_s(m).
 \end{split}
$$
这里截断只多出可任意减小的小幂。$F,G$ 支于正紧区间，光滑权、导数及截断顺序如 285 第 1 节。所有这些系数对以下的 $t$ 共用。令 $R_g^{(q)}(n)$ 为层 $q$ 的 $\infty$ 处归一化傅里叶系数，$V_0$ 为固定对数幂或足够小的正幂。断言有
$$
\boxed{\displaystyle
 \sum_{t\asymp W}\ \sum_{g\ {\rm Maa\ss\ cusp}}^{V_0}
  \left|\sum_n c_n R_g^{(q_0t)}(n)\right|^2
  \lesssim W+L_0\left[R+\frac W{P_*}
             +\frac{S(X+W)}Y+\frac{W a^2 v}{X}\right].}               \tag{1}
$$
$t$ 可以是整数的任意子集。特别地 $W$ 可小于 $S$，$q_b$ 不必是素数。只有最后一项用了第一列的周期，这一项来自换层后可能有常数项的少数连续谱特征。其余部分的第一列可以带任意模至多 1 的系数。

## 2. 两层及低处连续谱

$\sum_n|c_n|^2\lesssim1$，因为 $n=jm$ 用除数界，$m$ 用完整加性正交及 $Y\gtrsim S\gg R$。$L_0\lesssim1$ 时直接用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239#S3.SS4)。以下 $L_0>1$。用 286 第 3–5 节，在光滑大权下扩大 $t$ 后交换
$$
          c=q_0 t l,\qquad l\asymp L_0/Z,\qquad P=q_0 l,
          \qquad N/P\asymp W Z.                                      \tag{2}
$$
这里 $Z$ 为同号几何测试函数的二进自变量，$P$ 为新层。所用截断和 Mellin 分离同 [005c](moments/005c-a-test-function-for-switching.md)，新层两列只需附加 $n^{i\xi}$，可分到 $j,m$ 的光滑权上。按 286 式 (3)，新层的谱高 $1+|t_g|\asymp V$ 或全纯权 $\asymp V$ 对应的外部权至多
$$
 H_Z(V)\lesssim
 \begin{cases}
   Z^{10}(1+V)^{-D_1},&Z\le1,\\
   Z^{-1}(1+V^2/Z)^{-D_1},&Z\ge1,
 \end{cases}
$$
$D_1$ 可任取大。取 $\Omega=V^2/Z$。对 $V$ 分块后，$H_Z(V)V^2(1+\Omega^{-1})$ 可合计为 $\lesssim\min(1,Z^{10})$。

两层均扣去来源为平凡特征对且 $|t_g|\le A^\delta$ 的连续谱。$\delta$ 先取足够小，附加光滑频率截得远小于 $A^\delta$。按 [005a](moments/005a-principal-eisenstein-mean.md) 和 286 式 (6)–(7)，带固定因子 $q_0$ 时整除条件为 $d/(d,q_0)\mid t$，新层同理。两边的积分主值相同，系数合计用
$\sum|c_m c_n|(m,n)\lesssim N$。每块的差至多
$$
      \lesssim \min(Z^{10},Z^{-1}) (L_0+W Z).
$$
这一计算对 $L_0/Z<1$ 仍成立，也未要求 $W\asymp s$。原对角和截断误差 $\lesssim W$。新层对角若分开估，在同一外部权下每层至多 $\lesssim\min(1,Z^{10})$。以上合计均在 (1) 内。

若 $P_*\mid l$，对新层直接用一般谱大筛，费用 $\lesssim V^2+W Z$。这样的 $l$ 只有 $O(L_0/(Z P_*))$ 个。合计 $H_Z(V)$ 后至多 $\lesssim L_0(1+W/P_*)$。下文只考虑 $P_*\nmid l$。

## 3. 先在本原层展开

取新层 $P$ 中本原来源 $C\mid P$，$D_0=P/C$，记 $w_\pi=|R_\pi^{(C)}(1)|^2$，$\lambda_\pi$ 是本原层的系数。按 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3)、[Young 第 8、10 节](https://arxiv.org/pdf/1710.03624#page=19) 及 285 式 (6)–(9)，先以
$$
 w_\pi\sum_{D\mid D_0}\frac{D}{D_0}
        \left|\sum_{D\mid n}c_n\lambda_\pi(n/D)\right|^2
$$
控制旧形式，再按两列的局部生成函数展开。对固定 $D$，有
$$
 b_1,b_2\mid D,\qquad B=b_1b_2=D k k_2^2,\qquad
        k\mid(b_1,b_2),\qquad |\lambda_\pi(k)|\lesssim k^\theta,\quad
        \theta=7/64 .
$$
所有选择合计只费任意小幂。另有公除数 $u\asymp U,\ (u,CD)=1$，系数 $\mu(u)$。原列指标变为 $b_1u j,b_2u m$，两个本原系数为 $\lambda_\pi(j)\lambda_\pi(m)$。逐 $u$ 处理后在范数中用三角不等式，共至多 $O(U)$ 项。写
$$
 I=X/(b_1 U),\qquad T=Y/(b_2 U),\qquad
 Z_0=\frac{D k^{2\theta}}{D_0 B}\le1/D_0 .
$$
只有 $I,T\gg1$ 有贡献。若两列线性式的本原谱平方和以 $V^2 I T R$ 归一，乘 $Z_0$ 后正好覆盖原式除以 $V^2$ 的费用，因为 $U^2 IT=N/B$。记这种费用为 $E$。此处不需要对不同 $u$ 作加性正交。

令
$$
 g=(s,b_2 u),\quad s_1=s/g,\quad
 b=\prod_{\substack{p\mid s_1\\p^2\mid C}}p,\quad s_2=s_1/b,\quad
 \kappa=s_2/(s_2,C).
$$
则 $b\mid(l,v)$，$\kappa b_2\mid D_0$。确实 $P_*\nmid l$ 且 $(s,q_b)=1$，故 $s_1$ 中在 $C$ 内出现两次的素数必属于 $v$ 并整除 $l$。又 $\kappa\mid D_0,\ (\kappa,b_2)=1$，后者用 $s$ 平方自由。目标是逐 $b$ 得到
$$
       E\lesssim b\left[R+\frac{S X}Y+
              \frac{S W}{Y\Omega}+\frac{W a^2 b}{X\Omega}\right].    \tag{3}
$$
因 $b\mid l$，合计层时最外的 $b$ 可由个数支付。

## 4. 分离在层中至少出现两次的素数

第二列的加性相位约分后为 $\mathrm e_{s_1}(w' m\bar r)$，$(w',s_1)=1$。用中国剩余定理分成模 $b,s_2$ 的加性相位。因 $p^2\mid C$ 且中心特征平凡时 $\lambda_\pi(pn)=0$，可限 $(m,b)=1$。对模 $b$ 的部分用乘性特征展开，每个特征的系数模至多 $\lesssim b^{-1/2}$，这是平方自由模数上的 Gauss 和及主特征和。$b=1$ 取一项。展开后 $u_r$ 可另乘一个模至多 1 的系数。通常按至多 $b$ 个特征在二范数中逐个合计，故平方后允许损 $b$。

固定一个特征 $\chi\bmod b$，令 $\pi'$ 为由其本原特征扭转 $\pi$ 的本原表示，层 $C'$。要变换的列中有 $\lambda_\pi(m)\chi(m)$。它由 $\lambda_{\pi'}$ 删去 $b$ 处 Euler 因子得到。具体地，删去多项式中每项以 $e$ 记原指标的缩放，即 $m=e n$，权至多 $\lesssim e^\theta$，有
$$
      e\mid b^2,\qquad e C'\mid C,\qquad
               (C',s_2)=(C,s_2).                                     \tag{4}
$$
说明第二个整除性。由 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=8)，局部导子指数 $c'$ 至多为原指数 $c$、两中心与扭转中所需的 $c(\chi)+c(\omega_\pi)$、$2c(\chi)$ 三者的最大值，故在 $p\mid b$ 处 $c'\le c$。扭转后的中心特征导子指数至多 1。若 $c'\ge2$，则此处 Euler 因子为 1。若 $c'=1$，多项式次数至多 1；若 $c'=0$，次数至多 2。因 $c\ge2$ 均有 (4)。这些局部规则也可由本原 Euler 因子的三种类型核实，主系列有一个非分歧特征时另一特征的导子就是中心特征导子，非分歧特殊表示的导子指数是 1，分歧特殊表示或超尖点的标准因子为 1。连续谱的两来源直接分别扭转并取本原特征，同样成立。变换后仍在原测度 $w_\pi$ 求和。

### 4.1 有极点的少数项

本小节只在低处连续谱 $|t_\pi|\le A^\delta$ 处理。若扭转后有一个来源平凡，则扭转前两来源的导子均为 $\operatorname{cond}(\chi)$，故 $C=b^2$。$b=1$ 的原平凡来源已经扣掉。给定原表示，至多有两个 $\chi\bmod b$ 可能出现。**先在原列上整项估计它们**，保留 Gauss 系数的平方 $1/b$。因为候选随 $\pi$ 变动，以下只用逐点上界再对 $w_\pi$ 积分。

第一列是两条导子为 $b>1$ 的本原特征乘复幂的卷积，带相位 $\mathrm e_a(z b_1 u j)$。按较小因子至多 $O(\sqrt I)$ 分开，较大因子上的任一区间和 $\lesssim a\sqrt b$。确实分模 $a$ 的类，因 $(a,b)=1$，每类可化成一段本原特征和，用 Gauss 和补全即得 $\ll\sqrt b\log(2b)$。复幂及光滑权用分部求和，$A^{O(\delta)}$ 计入小幂。故整列 $\lesssim a\sqrt{b I}$。

第二列剩下模 $s_2$ 的相位，其本原系数和特征均逐点 $\lesssim1$。用完整正交及 Cauchy，整列的平方除以 $T^2R$ 至多
$$
       \lesssim M=\min\{R,(1+s_2/T)(1+R/s_2)\}\lesssim b_2 U .
$$
若 $P_*\nmid g$，有 $s_2\ge P_*\ge R,\ Y\gtrsim S$。若 $P_*\mid g$，则 $b_2u\ge P_*\ge R$。由单指标谱大筛，低处 $w_\pi$ 的总积分 $\lesssim1$。故这部分
$$
 E\lesssim \frac1{D_0 V^2 b}\,a^2 b\,T M
      \lesssim\frac{b^2 a^2 Y}{P V^2}
      \asymp \frac{b^2 a^2 W}{X\Omega}.                              \tag{5}
$$
$D_0=P/b^2$。这里是先对每个表示的至多两项求和，再对所有表示用同一个界。高处有极点时，按 [283 第 3 节](283-voronoi-on-the-difference-of-two-frequencies.md) 作 Mellin 移线。特征导子、尺度和谱高都在固定幂内，与常数项相乘的 Mellin 权在 $|t_\pi|>A^\delta$ 上有任意负幂衰减，先将其余频率截得足够小即可。两来源中只有一条平凡时也可将两条 Dirichlet 级数按模 $s_2$ 的类分开，因两来源导子都与 $s_2$ 互素，出现的留数只有固定幂大小。

### 4.2 第二列的变换

第一列保持原样。第二列对每个 $e$ 用 283 式 (2)–(6) 及 [315 第 2 节](315-switched-level-with-residue-weights.md) 的矩阵计算。分母 $s_2$ 的各素数在 $C'$ 中至多出现一次，$W_*=C'/(s_2,C')$ 为正合因子，扭转的中心特征导子与 $s_2$ 互素且整除 $W_*$。矩阵与全 Fricke 比较后，余下的正合因子支于 $C'/W_*$，该处中心特征无分歧，只乘与加性分子无关的单位常数。也可直接比较两个矩阵，乘积右下角模中心特征导子为 1。由 (4)，变换的长度和归一化前因子为
$$
       T_*=\frac{s_2\kappa C' V^2 e}{T}
                 \le\frac{s_2\kappa C V^2}{T},
             \qquad \sqrt{\frac{T}{e T_*}} .                          \tag{6}
$$
对偶的相位为 $\mathrm e_{s_2}(\pm w'' r m')$，其中 $w''$ 是与 $r$ 无关的单位，模 1 时相位取 1。负指标只需另计反射。取 $m'\asymp T_1=\lambda T_*$，只需 $\lambda\lesssim1$，每个归一化导数损失至多 $\lesssim\lambda^{-\theta}$。分离归一化光滑权如 285 第 5 节。层、删去多项式的指标、无穷位奇偶等先分成 $A^{o(1)}$ 种，单位根及其他有界的形式依赖系数提至两列之外。这里对每个 $\chi$ 分开作上述分组。

写 $m'=b' m_1$，$b'\mid b^\infty,\ (m_1,b)=1$。反表示系数在 $b'$ 处的费用 $\lesssim (b')^\theta$，余下是 $\lambda_\pi(m_1)$ 乘一条固定模至多 1 的特征。原表示中心平凡且自对偶，层内素数也由本原系数处理。由 285 式 (5)，两列乘积平方的谱大筛代价为 $V^2+I T_1/(b'C)$，无需假设两列与 $C$ 互素。模 $s_2$ 的加性和在 $m_1\asymp T_1/b'$ 上的二范数平方至多
$$
   \lesssim \min\{T_1 R^2/b',\ (T_1/b'+s_2) R(1+R/s_2)\}.
$$
因为 $(b',s_2)=1$。第一列的二范数平方 $\ll I$。

现在暂不计最外的 $b$。将 (6)、$e^{2\theta}(b')^{2\theta}\lambda^{-2\theta}$ 和两范数乘回。大筛第一项用平凡的 $R^2$ 上界，得
$$
       E_1\lesssim Z_0 (e b')^{2\theta-1}\lambda^{1-2\theta} R
                         \lesssim R .
$$
大筛第二项用正交，得
$$
 \begin{split}
 E_2&\lesssim Z_0\,(e b')^{2\theta-1}\lambda^{1-2\theta}
       \frac{I}{C V^2}\,(T_1/b'+s_2)(1+R/s_2)\\
    &\lesssim Z_0(s_2+R)
             \left(\frac{\kappa I}T+\frac I{C V^2}\right)
       \lesssim \frac{S X}Y+\frac{S W}{Y\Omega}.
 \end{split}
$$
最后用 $\kappa b_2\mid D_0$、$D_0 C=P$ 和 $s_2+R\ll S$。恢复 Gauss 展开损失 $b$，合计 (5) 得到 (3)。这也说明较短的对偶块不会使 $S/T_1$ 额外带来一个 $T_*^{2\theta}$，因为只在大筛的长度项使用正交。

## 5. 合计

对每个 $b\mid v$，满足 $b\mid l$ 的位置至多 $O(L_0/(Z b))$ 个，空块不计。乘 (3) 的 $V^2$、外部 $H_Z(V)$ 并合计 $V,Z$，(5) 余下一个 $b\le v$，其余三项不再带 $b$。连同第 2 节的项和 $v$ 的除数界即得 (1)。上界允许第一列的相位分母 $a$ 为合数，同时仍要求它与 $s$ 互素。

## 6. 局部复算

运行 `python -B -X utf8 collab/codex/check_327.py`。[程序](check_327.py) 核了 3,000 个加性相位的特征展开、16,000 组约分、局部缩放、矩阵导子及逆元公式。其中 $b>1$ 有 5,306 组，$b$ 含 3 及另一素数的有 350 组，$e>1$ 有 2,069 组。[OneColumnTransform.lean](OneColumnTransform.lean) 的 10 条局部引理以锁定版本无警告编译通过，所用公理均为标准三项的子集。这里的 Lean 引理只覆盖局部整除性和尺度计算，未形式化 (1)。

## 7. 补充。第一列限于倍数

若在 $c_n$ 的原 $j$ 上另限 $i\mid j$，$i$ 是固定的平方自由数，仍以原来的 $XYR$ 归一化，则 (1) 右边可用
$$
 \boxed{\displaystyle
    \frac1i\left(W+L_0\left[R+\frac W{P_*}+
                      \frac{S(X+W)}Y\right]\right)
       + L_0\frac{W a^2 v}{X}.}                                     \tag{7}
$$
**保留 $n=jm$ 的原指标，不将 $n$ 改成 $n/i$。** 特别允许 $i$ 与 $q_0$ 有公因子。

* 原系数平方范数 $\lesssim1/i$，因为有解时 $j\asymp X$ 中 $i$ 倍数的个数 $\ll X/i$。第 2 节的全部估计取得同一因子，含两层的离散积分误差和 $P_*\mid l$ 的新层。
* 进入本原展开后条件为 $i\mid b_1u j$。固定 $i_1=(i,b_1)$，按 $i_2=(i/i_1,u)$ 分组，令 $i_3=i/(i_1 i_2)$。只有 $O(U/i_2)$ 个 $u$，第一列平方范数至多 $O(I/i_3)$。故第 4.2 节 $E_1,E_2$ 都多出 $1/(i_2^2 i_3)$。在 $E_1$ 保留 $1/D_0\le1/i_1$；在 $E_2$ 保留 $I=X/(b_1 U)$ 中的 $1/b_1\le1/i_1$，因为 $\kappa b_2\le D_0$ 和 $D_0 C=P$ 的使用均不需要这个 $b_1$。合计各组便得到 $1/i$。
* 第 4.1 节只需保持 (5)。在原 $j$ 的两个卷积因子 $j=d_1 d_2$ 中选较小的 $d_1$，则只须 $d_2$ 是 $i_3/(i_3,d_1)$ 的倍数。该倍数与 $b$ 有公因子时特征系数为零，否则提取倍数后仍是模 $a$ 的加性相位和相同本原特征。因此对大因子的区间和仍有 $\lesssim a\sqrt b$，给出 (7) 最后一项。
