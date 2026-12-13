# 新层含放大素数的平方时保留局部导子的下降量

## 1. 例外部分

取 [465 式 (2)](465-transforming-both-columns-with-variable-external-primes.md) 的 $E$，只看 $U\le U_0=S^{1/4}/\sqrt P$ 及
$$
             b>1,\quad b^2\mid C,\quad b\nmid d b_2 u .
$$
记 $\Delta=P^{3/2}S^{1/4}$。在 [327 第 4 节](327-switching-only-the-inverse-twist.md) 的扭转、[285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的本原大筛和 [465](465-transforming-both-columns-with-variable-external-primes.md) 引用的变换输入下，以下证明
$$
       E\lesssim P(1+\Omega+\Omega^{-1})\,\Delta S/X .             \tag{1}
$$
因为 $Q'=s l,\ b\ne s,\ b^2\mid C\mid Q'$，给定 $l$ 至多有常数个 $b$。在 $l\asymp L_0/Z$ 上有这类项的层数至多
$$
             \ll\sum_{P<b\le 2P}\frac{L_0}{Z b^2}
                  \ll\frac{L_0}{Z P}.                              \tag{2}
$$
若长度不足以包含正倍数，左边为零。故 (1) 外面的 $P$ 能由 (2) 支付。固定 $b$，先对 $a$ 在二范数内用三角不等式。由于 $K=P^2R$，$O(P^2)$ 与其中的 $P^2$ 抵消，下文固定一枚 $a$，在 (2) 的归一中使用 $R$ 代替 $K$。这里及下文提到的归一式均指 465 式 (2)。

## 2. 原表示与扭转表示

第二列的相位按 CRT 分到模 $b$ 和模 $s$，后者在 $s\mid b_2$ 时为 1。因 $\pi$ 的中心特征平凡且 $b^2\mid C$，有 $\lambda_\pi(b n)=0$。在 $(m,b)=1$ 上把模 $b$ 的因子用乘性特征展开，每项系数绝对值 $\ll b^{-1/2}$。除 $\chi(m)$ 外，特征及单位的影响可取为 $u,r$ 上的有界权。对一个固定特征，按 327 第 4 节以 $\pi'$ 表示扭转后的本原表示，层 $C'$。去除它在 $b$ 的 Euler 因子，得到若干缩放 $m=e n$，满足
$$
      e\mid b^2,\qquad e C'\mid C,\qquad
       (C',s)=(C,s),\qquad b^{-2}\le\zeta=\frac{e C'}C\le1 .        \tag{3}
$$
缩放系数至多 $\lesssim e^\theta$。说明最左侧的导子下界。令 $m_0,n_0$ 分别为 $C,C'$ 的 $b$ 处导子指数。由 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=7) 正向及对 $\pi'$ 用逆特征，因扭转特征和扭转后中心特征的导子指数均至多 1，
$$
         n_0\le\max(m_0,2),\qquad m_0\le\max(n_0,2).
$$
故 $m_0>2$ 时 $n_0=m_0$，否则至多降两次。$n_0=0,1,\ge2$ 时要删的多项式次数至多 $2,1,0$，理由见 327 式 (4)。其他素数处指数不变。连续谱亦可对两来源分别取本原特征，再用同一局部计算。

**低位有极点的连续谱。** 若一条扭转后来源平凡，原来的两条本原来源互逆且都具有导子 $b$，$C=b^2$，对每个表示只有至多两个可能的特征。按 327 第 4.1 节的做法，在变换前对它们单独估计，保留 Gauss 系数平方 $O(1/b)$。第一列光滑，按双曲线分割及导子 $b$ 的特征和界，整列 $\lesssim\sqrt{b I}$。在第二列，令 $s_1=s$ 或 $1$，对应于 $s\nmid b_2$ 或 $s\mid b_2$。原连续谱本原系数逐点为除数包络，按长度 $T'$ 的 Cauchy 与正交，第二列平方除以 $(T')^2 R$ 至多
$$
                 \lesssim\min(R,(1+s_1/T')(1+R/s_1))
                       \lesssim b_2 U .
$$
$s_1=s$ 时用了 $Y\gtrsim S$，$s_1=1$ 时 $b_2\ge s$。第一系数权在低位的总积分 $\lesssim1$。两列在固定 $u$ 上估计，再按三角不等式合计 $u$，得到
$$
       E\lesssim \frac{T' b_2 U}{D_0 V^2}
                =\frac{Y}{D_0 V^2}\asymp\frac{b^2 S}{X\Omega}.
$$
这部分只按实际候选数计算，已符合 (1)。高位留数由 [462 第 4 节](462-the-order-of-cutoffs-in-the-balanced-box.md) 的次序及 327 第 4.1 节处理，因附加扭转的模数和尺度在固定幂内。

## 3. 无留数项的两列变换

以下逐 $\chi$，平方允许多付 $b$，已计 Gauss 系数。固定 $C',e$ 以及反表示指标 $m'=c m_1$ 中的 $c\mid b^\infty,\ (m_1,b)=1$，这些选择总共只有 $A^{o(1)}$ 种。仍以原来的 $w_\pi$ 和原层 $C$ 求和。在 327 第 4.2 节中，反表示本原系数在 $c$ 处至多 $\lesssim c^\theta$，其余为 $\lambda_\pi(m_1)$ 乘固定的特征。第一列也用 465 的无扭转变换，长度 $I_*=CV^2/I$。这两列可用同一个 285 式 (5)。原表示的中心特征平凡，$\pi'$ 的中心特征导子与 $s$ 互素。矩阵中的单位常数与加性分子无关，见 327 式 (6) 及 [315 第 2 节](315-switched-level-with-residue-weights.md)。因而在固定导子等选项以后，可以先在归一化紧坐标上分离，所有与表示有关的剩余有界系数都在整个乘积外面。

先设 $s\nmid b_2$。沿用 465 第 3 节的 $\kappa,D_*$。按 (3)，第二对偶长度、前因子和大筛比值为
$$
  M_*=\frac{e s\kappa C' V^2}{T'}
        \asymp\frac{\zeta X b_2 U\Omega}{D_*},\quad
  \sqrt{\frac{T'}{e M_*}},\qquad
    \frac{I_* M_*}{C V^2}\asymp\frac{\zeta\Omega B_0 U^2}{D_*}.
$$
相位为 $\mathrm e_s(w r\bar u m_1)$，$w$ 为固定单位。具体地，原相位在模 $s$ 上含 $a d b_2 u\,\overline{b v r}$，缩放乘 $e$，变换后取逆再乘 $\pm c\,\overline{C'/(s,C')}$。因此 $w$ 不依赖 $u,r$。特征作用于 $u,r$ 的有界权仍可留在里面。在 $j'\asymp\alpha I_*,\ m'\asymp\beta M_*$，有 $\alpha,\beta\lesssim1,\ \beta M_*\gtrsim c$。第二列分离后的二范数平方为
$$
                   \lesssim (\beta M_*/c+S) U R
$$
因为 $U R\lesssim S$，由 [464 第 2 节](464-spacing-with-the-common-divisor-and-both-dilation-primes.md) 固定两枚放大素数的计数。乘回 $c^{2\theta},e^{2\theta}$、两列前因子平方、短块费用和乘积大筛，有
$$
 E\lesssim b\,\frac{Z_0}U(ec)^{2\theta-1}
   \left(1+\frac{\zeta\Omega B_0 U^2\alpha\beta}{D_*c}\right)
    \alpha^{1-2\theta}\beta^{-2\theta}
                          \left(\beta+\frac{S c}{M_*}\right).        \tag{4}
$$
这是在 $m_1$ 的长度上用大筛，故两个括号里的 $c$ 在相反位置。

含 $\alpha\beta$ 的长度部分至多 $\lesssim b(\Omega U+S/X)$，见 465 第 4 节，其中 $\zeta$ 和 $c$ 在间距项中恰好约掉。其余部分用
$$
     c^{2\theta-1}\beta^{-2\theta}\frac{S c}{M_*}
        \lesssim S^{2\theta}\left(\frac S{M_*}\right)^{1-2\theta}
        \lesssim S^{2\theta} b^{2(1-2\theta)}
                     \left(1+\frac{D_* S}{X b_2 U\Omega}\right).
$$
乘回 $Z_0/U$ 后用 $Z_0D_*\le1$，并且
$$
      S^{2\theta}P^{2(1-2\theta)}
           =S^{7/32}P^{25/16}\lesssim S^{1/4}P^{3/2}
                    \qquad(P^8\lesssim S).
$$
故 (4) 也满足 (1)。

若 $s\mid b_2$，则 $s\mid D_0$。第二列在 Gauss 展开后无加性扭转，导子乘缩放 $e C'\le C$。在每个 $u,r$ 上用 465 第 4 节的最后一段，按各自长度乘回，短段权 $(ec)^{2\theta-1}(\alpha\beta)^{1-2\theta}\lesssim1$，长度项至多用 $C$。在范数中合计 $u,r$ 后得到
$$
       E\lesssim b R\,Z_0
              \left(1+\frac{\Omega B_0 U^2}{S D_0}\right).
$$
由 $D_0\ge s$ 得 (1)。除 (2) 中的层数外，所有估计都是对固定新层的界。

## 4. 复验

[DilationConductorDrop.lean](DilationConductorDrop.lean) 的五条局部定理核导子指数、短块、间距、层数指数与极点尺度。[程序](check_466.py) 复算 26 组导子和 Euler 次数、23,897 组短块不等式、27,936 个相位及 828 段层数。464–466 的 15 条局部定理已在锁定的 Lean 与 Mathlib 合编，未将扭转公式和乘积大筛形式化。
