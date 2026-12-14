# 两个素因子上只在一处为零的剩余类

## 1. 要补齐哪些点

用 [554 第 1 节](554-completing-every-solution-of-the-congruence.md) 和 [558 第 1 节](558-two-local-fourier-variables-at-the-sample.md) 的 $r=u r_0\asymp C=N S$，两枚素数 $u\asymp N,\ r_0\asymp S$，$(r,A)=1$。记 $\mathcal C$ 为这些 $r$ 的任意子集，仍用区间素数表 $s\asymp S$ 与各自的共同光滑帽。定义
$$
     T_r(x)=T(r,A x)=\sum_{s\nmid r}\sum_{j\ne0}
                       \psi_s(j/H)\mathrm e_r(A j x\bar s).
$$
本篇的 $x$ 是剩余类，$z,\sigma,h$ 仍为 $N,S,H$ 的指数。由 [548 第 3 节](548-sparse-sets-in-the-last-additive-frequency.md) 的除数计数，$x\ne0\bmod r$ 时 $|T_r(x)|\lesssim S$。有
$$
 \boxed{\begin{aligned}
  \sum_{r\in\mathcal C}\sum_{1<(x,r)<r}|T_r(x)|^2
                                   &\lesssim C S^2 H,\\
  \sum_{r\in\mathcal C}\sum_{1<(x,r)<r}|T_r(x)|^4
                                   &\lesssim C S^4 H .
 \end{aligned}}                                                      \tag{1}
$$
所有类各计一次。第二行与下一步需要的 $C N S^4$ 相比，已经有 $H/N\lesssim A^{-.137215}$ 的节省。用非零类上的点态界即可从第一行到第二行。整个零类不能包含在这里。

## 2. 单个素模数的群 Fourier 变换

固定 $r=d q$，$d$ 为 $u,r_0$ 之一，$q$ 为另一枚。$x=d y,\ y\in(\mathbb Z/q\mathbb Z)^\times$ 时
$$
        T_r(dy)=\sum_{s\ne d,q}\sum_{j\ne0}\psi_s(j/H)
                                 \mathrm e_q(A j y\bar s).
$$
将帽在共同大区间内按 $j/H$ 作 Fourier 展开，先在区间外用一个共同光滑截断。对每个模式只需考虑 $\psi_s(j/H)=a_s b_j$，其中 $|a_s|,|b_j|\le1$，$b_j$ 支在 $0<|j|\lesssim H$。确实可以把每个模式的系数上界提到二次范数外，合计只损对数幂，$b_j$ 无须导数界。因 $H$ 比 $N,S$ 小固定幂，所有 $j$ 在模 $q$ 下均为单位。

固定 $d$，设 $q\asymp Q$，其中 $Q=N$ 或 $S$。$a_d$ 置零，其他 $a_s$ 不随 $q$ 改变。以下特征在非单位上为零。设 $F_q(y)$ 为上述单模式。有限乘法群的 Parseval 给
$$
       \sum_{y\bmod q}^* |F_q(y)|^2
       =\frac1{q-1}\sum_{\chi\bmod q}|\tau(\chi)|^2
          \left|\sum_s a_s\chi(s)\right|^2
          \left|\sum_j b_j\bar\chi(j)\right|^2 .                   \tag{2}
$$
对 $y$ 用 $\chi(y)$ 作变换，变量改为 $A j y\bar s$，多出的 $\bar\chi(A)$ 模长为 1。主特征的 Gauss 和是 $-1$，其他特征模长为 $\sqrt q$，后者由展开模方并按两单位的比值求和即得。

## 3. 两个长度各用一次大筛

对支在 $0<|n|\lesssim X$、模长至多 1 的共同列 $c_n$，有
$$
    \sum_{q\asymp Q\ {\rm prime}}\sum_{\chi\ne\chi_0}
       \left|\sum_n c_n\chi(n)\right|^4\lesssim (Q^2+X^2)X^2.
$$
把内和平方成 $d_m=\sum_{n_1n_2=m}c_{n_1}c_{n_2}$，其二范数平方 $\lesssim X^2$。对非主特征用
$\tau(\bar\chi)\chi(m)=\sum_{a\bmod q}^*\bar\chi(a)\mathrm e_q(a m)$。
除去 $\sqrt q$ 后补入主特征作群正交，至多得到
$\sum_{a\bmod q}^*|\sum_m d_m\mathrm e_q(a m)|^2$。最后用 [557 第 2 节](557-a-second-moment-on-products-of-frequencies.md) 的间距证明，最小间距 $\gg Q^{-2}$。固定 $d$ 时补入未出现的素模数只会增大这些非负量。

代入 (2)，非主项在 $q$ 上合计至多
$$
      \lesssim\big((Q^2+S^2)S^2(Q^2+H^2)H^2\big)^{1/2}
                  \lesssim Q S^2 H .
$$
主项至多 $\lesssim S^2 H^2$，也在此界内。分别对 $d$ 的 $O(N)$ 或 $O(S)$ 个取值合计，得到 (1)。这里没有要求被删去的 $s=d$ 与 $q$ 一同变化。

## 4. 两个用途

其一，若 $j_r$ 为任意单位，$x$ 和 $x/(1+j_r x)$ 都有定义且 $x$ 只在一处为零，则后者也只在同一处为零。以 $S^2$ 估一个平方，(1) 首行估另一个，这些点上的平方乘积合计 $\lesssim C S^4 H$。其二，若只知道另一列在全部单位上有 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md) 的第四矩，则用一次 Cauchy 的相对费用的平方为
$$
       \lesssim \frac{(C S^4 H) C^2 (S H)^2}{(C N S^4)^2}
               = \frac{H^3}{N S}\lesssim A^{-.131635},
$$
这里要求送到单位上的对应每个 $r$ 至多除数级重数。两处均须另外处理 $x=0$。

[脚本](check_559.py) 比较 410 个约分类，逐个核 410 个特征及 (2) 的两边。[RemovingThePartialZeroClasses.lean](RemovingThePartialZeroClasses.lean) 的 8 个局部定理核变模、两列长度与相对费用。运行 `python -B -X utf8 collab/codex/check_559.py`。大筛和第四矩输入仍为书面推导。
