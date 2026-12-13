# 平移方差的完整周期与任意短抽样

## 1. 保持平方的比较

在 [432 第 1–2 节](432-the-dispersion-after-translating-the-left-factor.md) 的平衡盒上，$A$ 是逐个充分大的偶数，沿用 $U,p,\alpha_U,\beta_p,l,m,N,M,B,F=N/B,P=A^{.016},\mathcal A$ 及两个非负外帽。这里 $l$ 取放大后的全部正整数，$p$ 为不整除 $A$ 的素数，$U$ 是与 $A$ 互素的两枚大素数之积，$\alpha_U,|\beta_p|\le1$。特别地
$$
        \log_A F\ge.03486+o(1),\qquad
        P^2/F\ll A^{-.0028},\qquad MN\asymp_{\log} A .
$$
令
$$
 \begin{gathered}
 \mathcal D_0=MN^2/B,\qquad \mathcal D=\mathcal D_0/P,\qquad
 V_1=\sum_{a\in\mathcal A}\frac1a\asymp L^{-1},\qquad
 V_2=\sum_{a\in\mathcal A}\frac1{a^2}\asymp (P L)^{-1},\\
 \mathscr B_l(m)=\{b\bmod l:(b,l)=1,\quad mb\equiv A\bmod l\},\\
 X_b=\sum_{\substack{U,p\\(U,lp)=1,\ p\nmid l}}
       \alpha_U\beta_p\left(\mathbf1_{U\equiv b\bmod l}
                    \mathbf1_{p\mid A-mU}-
                 \frac{\mathbf1_{p\nmid m}}{\varphi(lp)}\right),\\
 \mathcal V_*=\sum_{l,m}w(l/B)\psi(m/M)
                         \sum_{b\in\mathscr B_l(m)}|X_b|^2 .
 \end{gathered}                                                     \tag{1}
$$
$\mathcal V_*$ 是没有辅助素数的方差，不是 432 的 $\mathcal V(0)$。将 432 式 (4) 固定一枚 $a$ 的部分记为 $\mathcal V_a(z)$，对全部 $z\bmod a$ 用同一公式。以下不使用谱界。有固定 $C>0$ 使
$$
     \boxed{\displaystyle
       \sum_{a\in\mathcal A}\sum_{z\bmod a}\mathcal V_a(z)
               = V_1\mathcal V_* + O(\mathcal D L^C) .}             \tag{2}
$$
更一般，取任意整数 $1\le K\le P$，每个 $a$ 取任意 $K$ 个不同的剩余类 $\mathcal Z_a$。记
$$
     \mathfrak V_K=K^{-1}\sum_{a\in\mathcal A}
                            \sum_{z\in\mathcal Z_a}\mathcal V_a(z).
$$
则有
$$
 \boxed{\displaystyle
   \left|\sqrt{\mathfrak V_K}-\sqrt{V_2\mathcal V_*}\right|
                     \ll\sqrt{\mathcal D L^C/K}.}                   \tag{3}
$$
可在每个 $l,m$ 甚至每个 $l,m,b$ 上另选 $\mathcal Z_a$，此时按各行求和来定义 $\mathfrak V_K$。这在选择过以后成立，不表示 432 式 (7) 对随行变化的 $z$ 仍成立。

例如 $K=\lfloor L^{B_1}\rfloor$，只取 $z=1,\ldots,K$。对任意所需的 $J>0$，先选 $B_1>C+J+2$，有
$$
     \mathcal V_*\ll_J\mathcal D_0 L^{-J}
       \quad\Longleftrightarrow\quad
     \mathfrak V_K\ll_J\mathcal D L^{-J-1}.                          \tag{4}
$$
这是两个**待证**方差上界的等价。单点 $z=0$ 的好界不在此列。以下证明比原和的短平移恢复多用了一次平方内的正交性。

## 2. 一行的完整周期

固定 $l,m,b$，取 $b$ 的整数代表，写 $U=b+l k$。令
$$
  T_k=\alpha_{b+lk}\!
       \sum_{\substack{p\nmid l\\p\mid A-m(b+lk)}}\beta_p,\quad
            T=\sum_k T_k,\qquad X_b=T-C_l .
$$
$\alpha$ 在原支撑外取零。$C_l$ 是 (1) 括号中中心乘权后的总量，依赖 $m$，不依赖 $b$。因 $p$ 小于组成 $U$ 的两枚素数，$(U,p)=1$ 自动成立。令
$$
 h_{a,l}=\frac{\varphi(la)}{\varphi(l)}=a-\mathbf1_{a\nmid l},
 \qquad E_{a,l,b}=\{j\bmod a:\ a\nmid b+l j\},\qquad
 T_{a,j}=\sum_{k\equiv j\bmod a}T_k .
$$
$E_{a,l,b}$ 恰有 $h_{a,l}$ 个元素。排除的类上 $T_{a,j}=0$，因为 $a$ 不整除任何有标签的 $U$。固定 $j\in E_{a,l,b}$，$b_1=b+l j$ 是单位提升。使它在 432 式 (4) 出现的 $z$ 唯一，
$$
       z\equiv\left(\frac{A-m b}l-m j\right)
                                   \overline{b+l j}\pmod a.         \tag{5}
$$
两个 $j$ 给同一个 $z$ 则 $a\mid A(j_1-j_2)$，所以相同。这样即使 $a\mid l$ 也没有重计。反过来，任意出现的 $b_1$ 约化到模 $l$ 必属 $\mathscr B_l(m)$，所以这是全部提升。由于 $a\nmid U p$，固定提升上的内和恰等于
$$
       T_{a,j}-\frac{C_l}{h_{a,l}}
              = \frac{X_b}{h_{a,l}}+\Delta_{a,j},\qquad
       \Delta_{a,j}=T_{a,j}-\frac{T}{h_{a,l}} .
$$
完整 $z$ 和在每行就是
$$
       \frac{|X_b|^2}{h_{a,l}}
                      +\sum_{j\in E_{a,l,b}}|\Delta_{a,j}|^2 .      \tag{6}
$$
这是精确等式。一般不能把第二项去掉，也不能对单一 $a$ 把第一项当作渐近。

## 3. 全部余类偏差的能量

在一行中，先用所有 $a$ 类的均值代替 $h_{a,l}$ 个类的均值，只会增大偏差平方和。将 $k$ 平移成一段 $0\le k\le C_0 F$ 后记 $T(\theta)=\sum_k T_k \mathrm e(k\theta)$，模长不因平移改变。由正交性，
$$
 \begin{aligned}
 \sum_a\sum_{j\in E_{a,l,b}}|\Delta_{a,j}|^2
 &\le\sum_a\sum_{j\bmod a}|T_{a,j}-T/a|^2
   =\sum_a\frac1a\sum_{1\le i<a}|T(i/a)|^2\\
 &\ll \frac{F+P^2}P\sum_k|T_k|^2 .
 \end{aligned}                                                       \tag{7}
$$
最后一行可直接证。所有 $i/a$ 在圆上相距至少 $1/(4P^2)$。以它们为中心取长 $1/(5P^2)$ 的不交弧段，中心值的平方不超过段内平方平均加 $|T(\theta)|^2$ 在该段的总变差。全部段的变差至多 $2\|T\|_2\|T'\|_2\ll F\sum|T_k|^2$，再用 $a>P$。

把带两个外帽的行求和记为 $\sum_{\rm row}$。有
$$
      \sum_{\rm row}\sum_k |T_k|^2\ll MN L^{O(1)},\qquad
      \mathcal V_*\ll\mathcal D_0 L^{O(1)} .                         \tag{8}
$$
第一式中，每个 $m,U$ 的 $A-mU\ne0$。每个可能的 $l$ 整除此数，$b$ 和 $k$ 由 $U,l$ 确定，$p$ 有常数种。按 $mU$ 的除数矩及 $|A-mU|$ 的移位除数矩作 Cauchy 即得，$MN\asymp_{\log} A$。第二式的真行用每行只有 $O(F)$ 个 $k$。中心有 $|C_l|\ll F L^{O(1)}$，且
$$
      \sum_{l\asymp B,\ m\asymp M}\#\mathscr B_l(m)
          \ll\sum_{l\asymp B}(A,l)\left(1+\frac M{(A,l)}\right)
          \ll MB .
$$
这里须有 $(A,l)\mid m$。用 $\sum_{l\asymp B}(A,l)\ll B\tau(A)$ 及 $\tau(A)\ll M$，没有把逐个 $A$ 的除数个数粗算成对数幂。

由 (7)、(8) 和 $P^2\ll F$，
$$
 \sum_{\rm row}\sum_a\sum_{j\in E_{a,l,b}}|\Delta_{a,j}|^2
                             \ll \mathcal D L^{O(1)} .               \tag{9}
$$
代入 (6)，再用 $\sum_a h_{a,l}^{-1}=V_1+O(V_2)$ 及 (8) 即得 (2)。

## 4. 任意抽样与相位投影

以外帽与 $1/K$ 作平方范数的权，缺失的 $z$ 填零。先丢掉所有 $\Delta_{a,j}$，由反三角不等式和 (9)，范数至多改变 $O((\mathcal D L^{O(1)}/K)^{1/2})$。余下平方范数在每行是 $|X_b|^2$ 乘
$$
      \sum_a\frac{1-\epsilon_{a,l,m,b}/K}{h_{a,l}^2}
            =V_2+O(V_2/K),\qquad \epsilon_{a,l,m,b}\in\{0,1\}.
$$
事实上每行每个 $a$ 至多缺一个 $z$，$K\le P$。由 (8) 和 $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$ 得 (3)。由 $V_2\asymp1/(PL)$ 得 (4)。

还可以把 (2) 与 [432 式 (7)](432-the-dispersion-after-translating-the-left-factor.md) 直接联系起来。该式在**固定** $a,z$ 的各个组成部分中，混合项和双中心的绝对误差可以先对 $z\bmod a$ 等权平均；Gevrey 尾也是一致的。完整周期的主估计不随 $z$ 改变。对 $U_1=U_2$ 的实际真乘积，在给定 $m,U,l$ 后，须有 $a\mid(A-mU)/l-zU$，每个 $a$ 至多命中一个 $z$，所以平均后合计只需 $O(MN L^{O(1)})$。据此可把 (7) 的证明用于 $0\le z<a$ 的平均。若每个 $a$ 的平均再乘 $a/P$，上述费用至多倍增，完整周期仍可用正方差放大。频率因子为
$$
       \sum_{z\bmod a}\mathrm e_a(-z j\overline{uv})
                     =a\,\mathbf1_{a\mid j}.
$$
在 [432 式 (2)](432-the-dispersion-after-translating-the-left-factor.md) 中令 $j=a j_0$，再写 $r=a g$。分母的 $a$ 被抵消，相位变为
$$
      \mathrm e\left(\frac{A j_0}{c_0 l u v}\right)
          \mathrm e_c(A r j_0\overline{d_0s u}),\qquad
                c_0-d_0s=l r .                                     \tag{10}
$$
仍需 $a\mid r$，原始截断可按帽的衰减统一。**不是逐项回到无辅助素数的和。** (2) 是所有行、所有 $a$ 合计后才可用的比较。它表明单用整周期平均，所剩的 (10) 在原方差精度上没有变弱。

把 (3) 换个方向，能得到实质的频率约束。若有一列 $A$ 及固定 $J$ 使 $\mathcal V_*\ge\mathcal D_0 L^{-J}$，那么取 $K=L^{C+J+4}$ 向下取整，**每一种**抽样均有 $\mathfrak V_K\gg \mathcal D L^{-J-1}$。在 432 的书面输入下，取任意共用的 $K$ 个不同的非负整数 $z\le L^{C+J+6}$，则至少有一个 $z$ 使
$$
     \operatorname{Re}\big(\mathcal E(z)-\mathcal E(0)\big)
                         \gg \mathcal D L^{-J-1}                    \tag{11}
$$
（(7) 的误差精度先取成 $J+3$）。因此小于充分小常数倍这一阈值的平移不足 $K$ 个。此约束仍不能排除原方差很大的可能。

## 5. 复验

[程序](check_433.py) 按有理数核 1,252 行，其中 $(l,A)>1$ 有 303 行，$a\mid l$ 有 196 行，出现缺值 1,056 行。另核 30,109 个二元抽样和 2,442 个整周期相位投影。[局部形式化](TranslationCycle.lean) 的 8 条局部定理通过锁定 Lean 4.36.0，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。内容为提升、平方恒等式和尺度比较，不含 (2)–(4) 的解析估计。
