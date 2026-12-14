# 倒数坐标上的区间中心及其二十阶矩

## 1. 用差商标记中心

取 [534](534-the-unique-short-direction-in-the-first-box.md) 的第一盒与 [548](548-sparse-sets-in-the-last-additive-frequency.md) 的 $T(c,x)$，仍有 $u,d\asymp N,\ r\asymp S$ 为不整除 $A$ 的素数，$c=u r,\ C=NS,\ l\asymp P,\ F=N/P$。记 $K=C/P=S F$，用 $\lesssim$ 吸收任意小幂。只在模 $c$ 的单位类上作变量代换
$$
          z=A\bar x\bmod c,\qquad
 B_c(z)=\mathbf1_{(z,c)=1}|T(c,A\bar z)|^2,
 \qquad \widetilde B_c(k)=\sum_{z\bmod c} B_c(z)\mathrm e_c(k z).
$$
非单位上的函数定义为零。实际位置 $x=A g\bar d,\ d=u-l g,\ 1\le g\le D\ll F$ 满足
$$
              z\equiv d\bar g\equiv u(\bar g\bmod r)-l\bmod c.    \tag{1}
$$
$D$ 取全盒统一上界。各中心 $u\bar g$ 在圆上至少相距 $u$，$P\ll u/F$。每个 $g,l$ 只给一个 $d$。这组区间只描述了放宽 $d$ 为整数后的外包，实际点上仍先用 $d$ 的素性。

取实偶非负 Schwartz 函数 $\Phi$，其 Fourier 变换支于 $[-1,1]$，使实际 $\Phi(l/P)\ge1$。令
$$
  G_r(k)=\sum_{1\le g\le D}\mathrm e_r(-k\bar g),\qquad
  W(\mathcal J)=
    \sum_{c=ur}\frac P c\sum_{k\in\mathcal J_c}
          \widehat\Phi(k P/c)G_r(k)\widetilde B_c(k).
$$
$u<r$ 且为素数，故 $c$ 无重数。取 $\mathcal J_c^{\rm all}=[-c/P,c/P]\cap\mathbb Z$。在 (1) 放大至全部 $g,l$，其中 $l\in\mathbb Z$ 带上述权。在每条剩余类 $l\equiv u\bar g-z\bmod c$ 作 Poisson，换 $k$ 的符号。仿照 [548 式 (2)](548-sparse-sets-in-the-last-additive-frequency.md) 使用 Cauchy，
$$
  \boxed{\displaystyle
   \left(\frac{\mathcal R}{N^2 S^2}\right)^2
                  \lesssim \frac{W(\mathcal J^{\rm all})}{N^2 S^3}.}      \tag{2}
$$
这里先在原位置按树层处理可变区间，内帽对所有 $c,z$ 共用。允许 $g$ 与 $A$ 有公因子。

## 2. 对各个 $r$ 一起计数

对整数 $1\le m\le10$，有
$$
 \boxed{\displaystyle
   \sum_{c=ur}\sum_{|k|\ll K}|G_r(k)|^{2m}\lesssim C K F^m .}         \tag{3}
$$
事实上，先算一个模 $r$ 的完整周期，除以 $r$ 得
$$
           \sum_{j=1}^m\frac1{g_j}
                   \equiv\sum_{j=m+1}^{2m}\frac1{g_j}\pmod r,
            \qquad 1\le g_j\le D
$$
的解数。对有理数中已经相等的解，每个在 $g_1\cdots g_{2m}$ 中出现的素数，其在各 $g_j$ 中的最大阶至少取到两次。否则约去其余分母后，模这枚素数只有一项不消失。因而乘积为强幂数，即每个出现的素数至少出现两次。写成 $a^2 b^3$，$b$ 无平方因子。至多 $D^m\sum_{b\ge1} b^{-3/2}$ 个这样的数。每个的有序分解数为除数级，这部分每个 $r$ 至多 $\lesssim F^m$ 组。

其余每组清分母得绝对值至多 $2mD^{2m-1}$ 的非零整数。至多 $O_m(1)$ 枚所用的 $r$ 能整除它。故对 $r$ 求和后解数 $\lesssim S F^m+F^{2m}$。有 $10 f-\sigma\le-.02154$，第二项不超过第一项。每个完整周期的倍率 $r$ 与至多 $O(K/S)$ 个周期合计为 $O(K)$，再乘 $O(N)$ 个 $u$，即得 (3)。这里只对 $r$ 使用了大素数限制，没有要求 $u$ 的分布。

## 3. 可以删去的三部分

若 $\mathcal J_c\subset\mathcal J_c^{\rm all}$，置
$$
        \mathscr M(\mathcal J)=
      \frac{1}{C K F}\sum_c\sum_{k\in\mathcal J_c}|G_r(k)|^2 .
$$
则
$$
       \frac{|W(\mathcal J)|}{N^2 S^3}
        \lesssim\frac H{\sqrt S}\sqrt{\mathscr M(\mathcal J)} .       \tag{4}
$$
由 Parseval 和 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md)，
$$
       \sum_{c=ur}\sum_{k\bmod c}|\widetilde B_c(k)|^2
                  \lesssim C^3(S H)^2,
$$
其中 $S^3H/C^2$ 已有固定幂节省。频率窗长度小于 $c$，故 Cauchy 后 (4) 使用的恒等式是
$(C K F)C^3(SH)^2/K^2=(N^2 S^3)^2 H^2/S$。

* 若 $\sum_c\#\mathcal J_c\le CK A^{-.006}$，由 (3) 取 $m=10$ 及 Hölder，有 $\mathscr M\lesssim A^{-.0054}$。频率可按 $c$ 任意选择，条件只在总数上。
* 若 $|G_r(k)|\ge F^{1/2}A^{.00031}$，直接以该门槛的负十八次幂乘 (3)，得 $\mathscr M\lesssim A^{-18\cdot.00031}$。
* 若 $|G_r(k)|\le F^{1/2}A^{-.0028}$，逐项得 $\mathscr M\ll A^{-.0056}$。

因 $h-\sigma/2\le.0026425$，三部分都在 (4) 有固定幂节省，第一部分的余量至少 $.0000575$，可先留出一半给各次小幂。特别可同时保留
$$
 \boxed{\quad K A^{-.006}<|k|\le c/P,\quad
      A^{-.0028}<|G_r(k)|/\sqrt F<A^{.00031},\quad (k,c)=1 .\quad} \tag{5}
$$
非单位频率总数 $O(C(1+K/N+K/S))$。各删除集合有重叠时只计尚未删去的元素。用 $\mathcal J^*$ 记 (5)，它对正负号对称。由 (2)，只需证 $W(\mathcal J^*)\lesssim N^2 S^3 A^{-\epsilon}$ 的单侧上界。中心处的下端和上端指数为 $.3215,.3275$。与 548 的 $j$ 相比，这里的 $k$ 在不同的坐标上，不能将两种节省相乘。

[脚本](check_549.py) 查 684 个位置，27 组有限 Fourier 展开和 11 个素模数的二十阶矩，包括有理数中不相等的解，另核 8 个原参数端点。[TwentiethMomentOfTheReciprocalCenters.lean](TwentiethMomentOfTheReciprocalCenters.lean) 复核 8 条局部代数。运行 `python -B -X utf8 collab/codex/check_549.py`。书面计数和解析放大未形式化，(5) 上的和仍待估。
