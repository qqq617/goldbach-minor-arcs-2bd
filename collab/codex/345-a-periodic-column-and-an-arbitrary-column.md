# 一列带加性相位，另一列给任意系数

## 1. 要估计的层平均

以下用 [285 第 1–3 节](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的归一化及 [286 第 3–5 节](286-averaging-over-one-prime-of-the-level.md) 的同号换层。$A$ 充分大，$\lesssim$ 允许每个预定的 $A^\epsilon$，尺度及倒数至多为固定幂。令 $q_0,g$ 为正整数，$(q_0,g)=1$，$\lambda$ 是整数。固定 $X,Y\ge1/2,\ U\ge1$，记
$$
 Q=q_0 U,\qquad N=XY,\qquad L_0=N/Q,\qquad
 B^2=\sum_m|b_m|^2,\quad B_1^2=\sup_{d\ge1}d\left(\sum_{d\mid m}|b_m|\right)^2 .
$$
$b_m$ 支于正整数 $m\asymp Y$，$\sum_{d\mid m}$ 在此表示对 $d$ 的所有倍数求和。$B_1^2\ll YB^2$。设 $F$ 是正半轴上紧支光滑帽，归一化导数的损失同 286，令
$$
      c_n=\frac1{\sqrt X}\sum_{jm=n}F(j/X)\mathrm e_g(\lambda j)b_m .
$$
两列均对 $u$ 共用。$R_f^{(q_0u)}$ 为无穷远处的归一化 Fourier 系数，在层 $q_0u$ 的平凡中心特征 Maaß 尖点谱上求和，谱高 $\le A^{o(1)}$，可取任意层子集。要证以下书面估计
$$
 \boxed{\displaystyle
 \sum_{u\asymp U}\sum_f\left|\sum_n c_n R_f^{(q_0u)}(n)\right|^2
 \lesssim B^2\left(U+L_0+\frac{g^2Y^2}{Q}\right)
                         +U L_0\frac{B_1^2}{Y}.}                    \tag{1}
$$
一层上的普通谱大筛将给 $U(1+L_0)B^2$。当 $L_0>1$ 时，(1) 可以依靠第二列在倍数上的绝对和而节省。例如若 $L_0\lesssim U,\ gY\lesssim\sqrt{UQ},\ XB_1^2\lesssim Q B^2$，就只付 $U B^2$。这里对 $b_m$ 没有光滑假设。$F$ 和加性相位均可以在固定其他标签后再选。

## 2. 换层后只变换一列

取 $P=q_0l$，$l$ 为正整数。记 $V\ge1$ 为谱高块，星号如 285，包括全纯、Maaß 及连续谱，但扣去两来源均平凡且 $|t|\le A^\delta$ 的连续谱。先选充分小的 $\delta$，再取足够小的原谱高、光滑性损失和 Mellin 频率。以下证明
$$
 \begin{split}
 \sum_f^{V,*}\left|\sum_n c_n R_f^{(P)}(n)\right|^2
 &\lesssim
  V^2 B^2 (g,l)\left(1+g^2Y/X\right)
     +\frac{X B_1^2}{P}\sum_{\substack{d\mid g\\d^2\mid l}}d .     \tag{2}
 \end{split}
$$
允许 $c_n$ 乘上 $n^{i\xi}$，因实幂在 $j,m$ 上分开即可。$\xi$ 的截断远小于 $A^\delta$。

取本原层 $C\mid P,\ D_0=P/C,\ D\mid D_0$。按 285 式 (6)–(9)，对每个固定的局部选择有
$$
    b_1,b_2\mid D,\quad b_1b_2=D k k_2^2,\quad
      k\mid(b_1,b_2),\quad
    Z_0=\frac{D k^{2\theta}}{D_0 b_1 b_2}\le1/D_0,\qquad\theta=7/64 .
$$
$b_1,b_2$ 只在本节作旧形式除数，序列元素用 $b_{m'}$ 表示。原系数的两个指标成为 $b_1 a j,b_2 a m$，$(a,CD)=1$，$a$ 的系数为 $\mu(a)$。本原谱的权为 $w_\pi=|R_\pi(1)|^2$。固定 $a$ 后令
$$
    I=X/(b_1a),\qquad T=Y/(b_2a),\qquad
    \mathcal J_\pi=I^{-1/2}\sum_j F(j/I)\mathrm e_g(\lambda b_1 a j)\lambda_\pi(j),
 \quad
    \mathcal M_\pi=\sum_m b_{b_2a m}\lambda_\pi(m).
$$
只计非空支撑。对 $\mathcal J_\pi\mathcal M_\pi$ 的本原谱二范数，外部需乘
$$
       \sqrt{\frac{D k^{2\theta}}{D_0 b_1 a}}
                =\sqrt{Z_0 b_2/a}.                                  \tag{3}
$$
这里 $|\lambda_\pi(k)|\lesssim k^\theta$，不同本原层及局部除数的选择数 $\lesssim1$。只在 $a$ 的求和中要保留实质性的费用。

把 $\mathcal J_\pi$ 的相位约为既约分母 $g_1\mid g$。用 [338 第 2–4 节](338-small-denominators-in-the-inverse-twist.md) **从该文式 (4) 的小分母相位开始**，没有额外的实相位。分成极点及对偶余项 $\mathcal P_\pi,\mathcal V_\pi$。记 $B_a^2=\sum_m|b_{b_2 a m}|^2$。有
$$
     \sum_\pi^{V,*} w_\pi|\mathcal V_\pi\mathcal M_\pi|^2
                \lesssim V^2(g,l)\left(1+g^2T/I\right)B_a^2 .       \tag{4}
$$
下面说明为何此处不需要知道变换前第二列的结构。

写 $g_1=w k_0$，$w$ 收集满足 $0<\operatorname{ord}_p g_1<\operatorname{ord}_p C$ 的全部 $p$ 幂。于是 $w\mid(g,l)$。按 338 式 (7)–(10)，在 $w$ 处按乘性特征展开，平方费用 $\lesssim w$。一个特征的本原扭转层 $C'$ 及删去的局部 Euler 因子指标 $e'$ 满足 $e'C'\mid Cw^2$。其余分母用正合因子矩阵，导子为 $\mathscr C=k_0^2 C'/(k_0,C')$。此处用到的导子界及一般尖点变换分别见 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=8)、[Assing–Corbett 第 5–6 节](https://arxiv.org/pdf/1904.02025#page=17)。这里的分解按本原层进行，故未把一般尖点系数直接当作乘性函数。

在对偶列分出 $b'\mid w^\infty$，其余指标 $n$ 素于 $w$。有效长度为
$$
       n\lesssim \mathscr C e' V^2/(I b')\le C g^2 V^2/I .
$$
若上端小到固定负幂则整项可忽略。由 338 式 (10) 取单相位，在 $\Re z=1/2$ 上的每个 Mellin 模式中，乘 $\lambda_\pi(n)$ 的系数除有界外部标量外至多
$(e'b')^{\theta-1/2}n^{-1/2}$。在固定 $C',e',b'$、特征和符号后，系数不依赖 $\pi$。这一步可直接在谱二范数内用积分三角不等式，因为本次没有 338 式 (4) 的实振荡相位，原帽的 Mellin 变换有任意次衰减。Gamma 比在此线上一致有界。故该对偶列二范数 $\lesssim1$，再用 285 式 (5) 乘原来的 $\mathcal M_\pi$，长度费用除以 $V^2$ 后至多 $g^2T/I$。恢复 $w$ 处的平方费用得 (4)。

将 (3) 的平方乘到 (4)，有
$$
     Z_0 b_2\le1,\qquad Z_0 b_2 T/I= Z_0 b_1 Y/X\le Y/X,\qquad
     \sum_a B_a/\sqrt a
        \le \left(\sum_{a\ll X}a^{-1}\right)^{1/2}
              \left(\sum_a B_a^2\right)^{1/2}\lesssim B .
$$
末步只数 $m'$ 的除数。因此对偶余项满足 (2) 的第一项。

## 3. 极点为何只看倍数上的和

若本原连续谱两来源的导子为 $d$，则 $C=d^2$。由 338 第 2 节在单一分母上的留数计算，
$$
     \mathcal P_\pi=0\quad(d\nmid g_1),\qquad
        |\mathcal P_\pi|\lesssim\sqrt{I d}/g_1\quad(d\mid g_1).
$$
这里包括在 $t=0$ 取两个留数相加的极限。第二列用 $|\lambda_\pi(m)|\le\tau(m)$，得 $|\mathcal M_\pi|\lesssim B_1/\sqrt{b_2 a}$。极点只在 $|t|\le A^\delta$ 的范围需要计入，因为原帽 Mellin 权衰减，低处平凡来源已扣掉；将它加入这一上界亦无害。按 [Pascadi 引理 G](https://arxiv.org/html/2404.04239#S3.SS4) 在指标 1 的界，该范围的本原谱总权 $\lesssim1$，取 $\delta$ 足够小。故 (3) 乘回后，在每个 $a$ 的平方费用至多为
$$
      \lesssim \frac{Z_0 X B_1^2}{a^3}\frac{d}{g_1^2}
       \le \frac{X B_1^2}{P a^3}\, d ,
$$
已用 $Z_0\le1/D_0=d^2/P,\ d\mid g_1$。二范数上的 $a^{-3/2}$ 可和。因 $(g,q_0)=1$，$d\mid g,\ d^2\mid P$ 还给 $d^2\mid l$。这就证明了 (2)。

## 4. 换层并计数

$\|c\|_2^2\lesssim B^2$ 由乘积表示数即得。$L_0\le1$ 直接用逐层大筛。否则照 286 式 (3)–(7)，把固定因子 $s$ 换为 $q_0$，变化因子尺度换为 $U$。这几式只用 $h\mid q_0 u\Longleftrightarrow h/(h,q_0)\mid u$、$c_n$ 的二范数以及测试函数的截断；不要求 $q_0$ 为素数。第二次谱展开的层是 $P=q_0l,\ l\asymp L_0/Z$，$Z$ 为几何变量尺度。第一层对角付 $U B^2$，两次低连续谱的主积分相消。保留 286 式 (7) 最后一步以前的界，其差按块至多
$$
       \lesssim B^2\min(Z^{10},Z^{-1})(L_0+UZ).
$$
这里 $L_0$ 不必小于 $U$。换层后的 Mellin 分离在两份系数上可以给同号实频，分别取 Cauchy 即可使用 (2)。固定 $Z$ 时
$$
   \sum_l(g,l)\lesssim L_0/Z,\qquad
   \sum_l\sum_{\substack{d\mid g\\d^2\mid l}}d
                     \lesssim L_0/Z .
$$
两式均按 $g$ 的除数计数。由 $P\asymp XY/(UZ)$，(2) 合计给
$$
     \lesssim V^2 B^2\frac{L_0}Z (1+g^2Y/X)
                    + U L_0 B_1^2/Y .
$$
乘 286 式 (3) 的核上界，按谱高 $V$ 及 $Z$ 的倍块求和。$Z\ge1$ 时用 $Z^{-1}(1+V^2/Z)^{-D'}$，$Z<1$ 时用 $Z^{10}(1+V)^{-D'}$。$D'$ 可任意大，得 (1)。特别地，(1) 最后一项来自可能有极点的连续谱；单靠 $\ell^2$ 界时不能从以上证明中删除这一项。

本篇给出书面估计。下一篇在不改变 $b_m$ 的稀疏支撑的条件下，用它控制两份右因子都在平方外的谱和。
