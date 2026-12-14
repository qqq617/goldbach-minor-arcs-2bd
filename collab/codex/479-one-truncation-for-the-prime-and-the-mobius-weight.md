# 右素数和 Möbius 权共用一次截断

## 1. 一个区间够用的换权

沿用 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的独立物理格，$A$ 逐个为充分大的偶数，$L=\log(2A)$。允许左边是 [478 式 (4)](478-the-long-left-factor-in-a-single-interval.md) 的五素数修正。记 $n$ 为左积，$v$ 为原指定的三槽积，保留整数区间、单位条件及
$$
      D_{be}(n)=\mathbf1_{be\mid A-n}
                      -\frac{\mathbf1_{(be,n)=1}}{\varphi(be)} .
$$
用 $\mathcal T(W)$ 表示把右边取作正整数 $b,e$，权为 $(\log v)(\log b)W(b,e)$ 的上述中心差和。$b,e$ 的原区间及 $(be,A)=1$ 均保留，特别是 $b\le\sqrt A,\ e\le A^{1/16}$。取
$$
 G=\lfloor A^{1/48}\rfloor,\qquad D=\lfloor A^\kappa\rfloor,\qquad
    0<\kappa<2/48,\qquad \min(b,e)>\max(D,G).
$$
最后几条指数分离有固定正余量。可令 $R(b)\equiv1$，也可令 $R(b)=\mathbf1_{P^-(b)>z_0}$，其中 $z_0=\exp(L/\log^2(2L))$，两者都完全乘性。使用如下**整格输入**。

若已分离为 $be=lt$，其中
$$
                             D<t\le D G,                            \tag{1}
$$
对原左权和有限分离后的固定次除数幂、对数幂包络的两列权，均有 $O_J(AL^{-J})$，$J>0$ 任意。格内可切出所需的独立区间。允许 $(l,t)>1$。本文只要求这一整个短区间，下一篇在余式上核对其尺度和所用的书面输入。

写 $*$ 为 Dirichlet 卷积，$\epsilon$ 为其单位，$\mathbf1$ 为全 1 函数。令
$$
       H=\mathbf1_{[1,G]},\quad J_G=\mathbf1_{(G,\infty)},\quad
       C=H^{-1},\qquad C_i=C^{*i}.
$$
逆指卷积逆。对整数 $r\ge1,\ t_0\ge1$，定义
$$
 \begin{split}
 \mathcal B_{r,t_0}(b,e)
      =R(b)\!\!\!\sum_{\substack{
          b=d B_1\cdots B_r,\quad e=c E_1\cdots E_{t_0}\\
          cd\le D,\quad B_i>G,\ E_i>G}}
                  C_r(d)\,C_{t_0+1}(c).
 \end{split}
$$
这里 $B_i,E_i$ 都是有位置的正整数，无次序和互异要求。则
$$
 \boxed{\displaystyle
   \mathcal T(\mathbf1_{\mathbb P}(b)\mu(e))
     =\sum_{r=1}^{23}\sum_{t_0=1}^{2}
        \frac{(-1)^{r-1+t_0}}{r}\,\mathcal T(\mathcal B_{r,t_0})
                  +O_J(AL^{-J}) .}                                  \tag{2}
$$
全部 $B_i,E_i$ 之积至少为 $be/A^\kappa$。不必要求 $e$ 只有一枚大素因子，也不必先确定右素数换成合数时可能出现的形状。$R$ 取第二种时可分到 $d,B_i$，方便下一步在左边消去素数指标。

## 2. 两个有限卷积展开

对算术函数 $f$ 置 $\partial f(m)=(\log m)f(m)$，由 $\log(ab)=\log a+\log b$ 得卷积的乘积法则。写
$$
          U=C*J_G,\qquad
       \mathbf1=H*(\epsilon+U),\quad
       V=(\epsilon+U)^{-1}=\sum_{i\ge0}(-1)^i U^{*i}.
$$
这些恒等式可逐整数读，也可在只取正整数 $\le X$ 的截断卷积环上读。因为每个 $U$ 的指标都大于 $G$，$U^{*i}$ 在 $m\le(G+1)^i-1$ 为零，所有求和在给定上界上都是有限的。由此有
$$
 \begin{aligned}
   \mu&=C*V=\sum_{i\ge0}(-1)^i C_{i+1}*J_G^{*i},\\
   \Lambda=\mu*\partial\mathbf1
      &= C*\partial H+V*\partial U\\
      &= C*\partial H+\sum_{r\ge1}
             \frac{(-1)^{r-1}}r\,\partial(C_r*J_G^{*r}).
 \end{aligned}                                                       \tag{3}
$$
第二式中 $r$ 来自 $\partial(U^{*r})=rU^{*(r-1)}*\partial U$。$\Lambda$ 在 $p^j$ 处为 $\log p$，其余处为零，由 $\sum_{d\mid m}\Lambda(d)=\log m$ 即得。上界 $b\le A^{1/2}$、$e\le A^{1/16}$ 和每个自由整数严格大于 $A^{1/48}$ 分别给 $r\le23,\ i\le2$，包括 $A^{1/48}$ 取整数时。

令
$$
                  s_G(m)=\prod_{p\le G}p^{v_p(m)} .
$$
由 $H(1)=1$ 和逆的递推式，$C$、$C_i$、$C*\partial H$ 都只支于 $s_G(m)=m$。先限制到
$$
                            s_G(be)\le D .                          \tag{4}
$$
因为 $b,e>D$，二者都含 $>G$ 的素因子。故 (3) 中 $C(e)$ 和 $(C*\partial H)(b)$ 为零，且所有有贡献的 $d,c$ 自动满足 $cd\mid s_G(be)$。将两式相乘，除以 $\log b$ 再乘 $R(b)$，即得 (2) 右边的权，左边是 $R(b)\Lambda(b)\mu(e)/\log b$。素数 $b$ 上 $R(b)=1$。

当 $b=p^j,\ j\ge2$，只在 (4) 内支付这一误差。若 $b>A^\delta$，其中 $\delta>0$ 固定，则
$\sum_{p^j>A^\delta,\ j\ge2,\ p^j\le\sqrt A} p^{-j}\ll L A^{-\delta/2}$，按 $j$ 及整数 $p>A^{\delta/j}$ 的尾和即得。真项中 $0<A-n\le A$，对 $p^j\mid A-n$ 先数母整数，再按除数计 $e$ 及左标签。中心直接对 $1/\varphi(be)$ 求和。任意小幂的除数损失仍有固定幂节省。

## 3. 短系数和未满足 (4) 的部分

在任意 $m\le D$ 上，$J_G^{*2}$ 为零，因为 $(G+1)^2>A^{2/48}>D$。故由 $H=\mathbf1-J_G$ 得
$$
  \boxed{\displaystyle
    C_i(m)=\mu^{*i}(m)+i(\mu^{*(i+1)}*J_G)(m),\qquad m\le D .}       \tag{5}
$$
确实 $C=\mu*(\epsilon-\mu*J_G)^{-1}$，只取零次和一次项即可。因此 $C_i$ 在实际使用处有固定次除数包络。若 $D\le G$，(5) 第二项为空。本文不需要任意长指标上的 $C_i$ 估计。

现在分开处理 (2) 的两边，限制 $s_G(be)>D$。左边 $b$ 是素数且 $b>G$，故 $s_G(e)>D$。在 $e$ 的升序素因子中取首次超过 $D$ 的前缀 $t$，它满足 (1)。$\mu(e)\ne0$ 时要求平方自由，前后两段各带自己的 Möbius 权，并检验前段最大素因子严格小于后段最小素因子。无后段时省去比较。

对右边，先限 $s_G(d)=d,\ s_G(c)=c$，这是系数本身的支集。把 $cd$ 整个放在所取前缀的起点。它至多是 $D$。再按 $B_1,\ldots,B_r,E_1,\ldots,E_{t_0}$ 的顺序，逐槽把所有不超过 $G$ 的素因子按升序添入，含重数，至积首次超过 $D$。所得 $t$ 满足 (1)。有这样的首次超过，等价于 $s_G(be)>D$，故不再检验 (4) 的反面。各整槽只需分成小素因子部分和其余部分。对正在切开的槽，记已取部分为 $u$，余部为 $v'$，要求
$$
    u>1,\quad P^+(u)\le G,\qquad P^+(u)\le P^-(v'),
                      \qquad t/P^+(u)\le D<t ,
$$
约定 $P^-(1)=+\infty$。相等素因子的副本没有选择重数。后面的槽全留在补列。这一选择没有把 $C_i$ 拆给两个因子。

在 $t$ 与 $l=be/t$ 两列上，$cd\le D$ 已是单列限制，$R$ 按完全乘性逐因子放置。$B_i,E_i>G$、原乘积区间、整数端点、首次越界及各素因子的比较按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 和 [moments/012 式 (2)](moments/012-splitting-the-centered-mobius-weight.md) 在第一次平方以前分离。每项至多需固定次秩比较，模式系数绝对和为对数幂。分解重数至多固定次除数幂，$(be,A)=1$ 在每列各自检查。$\log b$ 按两列的对应部分相加，原中心保留。用 (1) 的整格输入即可删去两边 $s_G(be)>D$ 的项，完成 (2)。未把 (3) 中可能很大的长 $C$ 系数拿来估计这一部分。

## 4. 符号与复算

取 $D\le G$，在 (4) 内若 $e=s P Q$，$s=s_G(e)$，$P,Q>G$ 为素数。$t_0=1$ 的贡献是 $-\mu(s)$。$t_0=2$ 时，若 $P\ne Q$，有两个有序位置选择，给 $2\mu(s)$。若 $P=Q$，只有一个选择，给 $\mu(s)$。这里的小部分用 $\mu^{*2}*\mathbf1=\mu$、$\mu^{*3}*\mathbf1^{*2}=\mu$。合计正好是 $\mu(e)$，不可对二列无条件乘 2。

[check_479.py](check_479.py) 对 $G=3,4,6,9$、不同 $D<G^2$ 用逆递推直接算 $C$，另算 (5)。在 $b\le1000,\ e\le\min(150,G^3)$ 中比较 549,389 组满足 (4) 的系数，右素数一侧在素数幂处用 $1/j$。其中有 10,176 组非一次素数幂、26,900 组 $e$ 的两枚大素数相等，27,617 组不同。另核对 1,497,603 次前缀越界，其中 140,527 次两列各自均未越界。[JointRightInverse.lean](JointRightInverse.lean) 的十条局部定理已用锁定的 Lean 和 Mathlib 检验。前六条是交换环中的卷积代数，后四条核对前缀、列数和符号。未形式化解析输入、分离及 (2) 的求和。
