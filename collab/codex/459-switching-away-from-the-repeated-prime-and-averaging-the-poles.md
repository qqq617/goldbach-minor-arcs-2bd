# 换层后另选一枚素数，极点的第一列按均方估计

## 1. 需要补长的另一端

取 [458 第 1 节](458-completing-the-longer-progression-on-the-zero-determinant.md) 相同的两枚素数乘积 $s$，$S=N^2$，固定 $s$ 后 $t$ 至多 $\lesssim S/G$ 个。$q_0/s$ 为 1 或一枚至多固定对数幂的素数，$p=s$ 或 $q_0$，$(p,q_0/p)=1$，层 $Q=q_0t$。设 $R\le N A^{-c_1},\ 1\le G\lesssim R$，$c_1>0$ 固定，
$$
       1/2\le J\lesssim S,\qquad S\lesssim T\lesssim S^2,\qquad
                          T\lesssim S R v .
$$
$v\ge1$，并且 [458](458-completing-the-longer-progression-on-the-zero-determinant.md) 的 $C_p(i)$ 中 $(\lambda v,p)=1$。以下采用 [327](327-switching-only-the-inverse-twist.md) 的书面换层、旧形式及扭转输入。本文证明
$$
  \boxed{\displaystyle
      \frac{\mathfrak E}v\lesssim 1+\frac Gv+\frac{G R^2}S .}        \tag{1}
$$
$\mathfrak E$ 仍是 [453 式 (1)](453-a-sparse-mixed-second-moment-for-inverse-phases.md) 左端。特别是 $v\ge G$ 时没有 $G R/N$。实际用法先按 $v$ 选择 (1) 或 458，在每个上界内的 $t$ 集合必须与所选方法相适应。

## 2. 在全部层上先估乘积指标

暂用 [327 第 1 节](327-switching-only-the-inverse-twist.md) 的 $X,Y$ 记两列长度，逆元模数取 $p$，那里第一列加性相位的分母取 1。假设
$$
     X\lesssim S,\qquad S\lesssim Y\lesssim S^2,\quad
         W\asymp S,\qquad L_0=XY/(q_0W).
$$
取 $c_n$ 如 327 第 1 节，第一列可附加固定限制 $i\mid j$，其中 $i\mid q_0/s$。本节证明
$$
   \sum_{t\asymp W}\sum_f^{V_0}
       \left|\sum_n c_n R_f^{(q_0t)}(n)\right|^2
            \lesssim S+YR/S .                                      \tag{2}
$$
这里 $t$ 可以取全部正整数。对 (2) 用非负性放宽之前，$c_n$ 必须对各层共用。取 $i>1$ 时也沿用没有 $i$ 的归一化。

当 $L_0\lesssim1$ 时直接用普通谱大筛。其余按 327 第 2 节交换几何模数 $q_0t l$ 中的 $t,l$。原对角及截断、两层低位双平凡连续谱之差的合计仍为 $\lesssim W+L_0$。新层 $P=q_0 l$，$\Omega=V^2/Z$，$l\asymp L_0/Z$，$V$ 为换层后谱高，$Z$ 为几何自变量的尺度，$P V^2\asymp XY\Omega/W$。这些步骤尚未选取 327 中的 $P_*$。

写 $s=p_1p_2$。仅当 **$s\mid l$** 时才用 327 该节末的普通大筛。这样的 $l$ 只有 $\lesssim L_0/(Z S)$ 个，按该节的谱权 $H_Z(V)$ 合计代价 $\lesssim L_0(1+W/S)$。在其他位置选 $p_i\nmid l$ 作 $P_*$，两种选择可在新层逐项上界时分开。于是 $R<P_*$ 有固定幂余量。这里未把随 $l$ 变化的筛选放进换层公式。

在剩下的层上沿用 327 第 3、4 节的 $C,D_0,D,b_1,b_2,U,B,Z_0$。其中 $C$ 为本原层，$D_0=P/C$，两列长度分别是
$$
       I=X/(b_1 U),\qquad T'=Y/(b_2 U),\qquad Z_0\le1/D_0 .
$$
用 $b$ 表示约分后的逆元模数中在 $C$ 内出现至少两次的那些素数之积。于是 $b\mid l,\ b\mid p/P_*$。对每个 $b$，327 第 4.2 节中移线以后的所有项仍有归一平方费用
$$
      \lesssim b\left(R+\frac{p X}Y+\frac{p W}{Y\Omega}\right).     \tag{3}
$$
确实 327 的局部导子整除、Gauss 展开以及对偶正交只要求上述 $P_*$ 可用，逆元分子的单位不随 $r$ 变化。短列的倍数限制在本原分解后只为 $i\mid b_1 u j$，可以留在第一列二范数中。$i$ 是固定对数幂以内的数，这里无需提取 $1/i$。下面单独核对 (3) 未含的极点费用。

## 3. 有极点的来源

取 [327 第 4.1 节](327-switching-only-the-inverse-twist.md) 中的低位连续谱例外扭转。它们满足 $C=b^2,\ b>1$，每个本原表示至多两种扭转。仍在移线以前估计整项，保留每个 Gauss 系数的平方 $O(A^\epsilon/b)$。若 $b$ 不含大素数，直接用该节式 (5)，包括 $i\mid j$ 时的第 7 节。因 $b$ 至多固定对数幂，所得费用 $\lesssim b W/(X\Omega)$。

若 $b$ 含一枚大素数，则 $b^2\gtrsim S$。固定旧形式展开的指标和 $u\asymp U$。Cauchy 后先在每个表示上按 327 该节的第二列估计，平方至多
$$
       \lesssim (T')^2 R M,\qquad M\lesssim b_2 U .
$$
此估计允许在每个表示单独选例外扭转。具体地，剩余相位分母若仍含 $P_*$，其长度 $\ge R$，用整周期正交及 $Y\gtrsim S$。若已约掉 $P_*$，则 $b_2 u\ge P_*$，用平凡界也够。特征和未扭转的连续谱系数逐点只付除数幂。

第一列是原表示的本原系数和，与例外特征无关。固定 $u$ 时，$i\mid b_1u j$ 也不随表示变化。用 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的单列大筛，或在层 $C$ 的无穷远对未缩放本原连续谱向量用 [Pascadi 引理 H](https://arxiv.org/html/2404.04239v2#S3.SS4)，有
$$
  \sum_{\pi}^{\rm low} w_\pi
       \left|\sum_{i\mid b_1 u j}\!
            F(b_1 u j/X)\lambda_\pi(j)\right|^2
        \lesssim I(1+I/C)\lesssim I .                              \tag{4}
$$
$w_\pi$ 为该本原层上首系数平方的谱测度，求和含谱积分。低位截止及外部 Mellin 权带来的小幂取到所需精度，$I\lesssim S\lesssim C$。第一列中没有扭转后的系数。先在每个表示上对至多两项用平方和上界，第二列放大以后才补至 (4) 的非负和。各 $u$ 的合计在二范数中用三角不等式，恢复 $Z_0$ 时已按 $U^2 I T'=XY/(b_1 b_2)$ 支付。

由 (4)，以 $V^2 I T' R$ 归一并乘 $Z_0$，本层极点部分至多
$$
       \lesssim\frac{T'M}{D_0 V^2 b}
            \lesssim\frac{Y}{D_0 V^2 b}
            \asymp\frac{b W}{X\Omega},                             \tag{5}
$$
因 $D_0=P/b^2$。与 327 式 (5) 相比少了一个 $b$。它来自长为 $\lesssim b^2$ 的第一列均方，未要求两个例外扭转对全部表示相同。

合计 (3)、(5)。固定 $b\mid p$，$b\mid l$ 的个数至多 $\lesssim L_0/(Z b)$，空段也满足，故外面的一份 $b$ 正好抵消。用 327 第 2 节的 $H_Z(V)V^2(1+\Omega^{-1})$ 估计及 $l\gtrsim1$，合计为
$$
    \lesssim S+L_0\left(R+\frac{S(X+W)}Y+\frac W X\right)
                    \lesssim S+YR/S .
$$
最后用了 $X\lesssim S,\ W\asymp S,\ R\ge1$。这就给出 (2)。

## 4. 分清两次扩大

回到原来的 $\mathfrak E$。照 [334 第 4 节](334-two-auxiliary-primes-in-the-difference.md) 在原层作 Hecke 乘法，对大公因子部分合并再用普通谱大筛，费用 $\lesssim1$。其余每个公因子 $h$ 给 $X=J/h,\ Y=T/h\gtrsim S$ 及二范数外的 $1/h$。此时 $(h,Q)=1$，逆元相位乘 $h$ 后仍是固定单位。先在形式指标中去掉第一列的 $(j,st)=1$。相应的误差在每个**实际的层**上由系数二范数及原层大筛给出
$$
          \lesssim \frac{1+JT/S^2}N .
$$
因为删去的 $j$ 至多 $\lesssim X/N$ 个，逆元列的平方和 $\lesssim YR$。以 $G/S$ 求和并除以 $v$ 后至多 $\lesssim 1/(vN)+R/N$，这里没有多付 $G$。

其余小因子 $q_0/s$ 的限制以两个倍数列相减处理。这时每列系数对 $t$ 共用，可在非负平方和内放宽 $t$ 到全部整数，用 (2)，再乘 $G/(S v)$。所得至多
$$
           \lesssim \frac Gv\left(1+\frac{TR}{S^2}\right)
               \lesssim \frac Gv+\frac{G R^2}S .
$$
按 $h$ 在二范数中调和合计即得 (1)。本节对换层中的极点作平均，未对原平移 $A$ 作平均。

## 5. 复验

[脚本](check_459.py) 检查 45,478 份本原层选择，162 次改选第二枚素数，18 次两枚均不可选，另有 576 组极点尺度和 5,098 组非单位费用。[PoleFirstColumn.lean](PoleFirstColumn.lean) 核对选素数、极点长度、归一化、倍数层计数及 (1) 的尺度。谱大筛和扭转部分仍为书面推导。
