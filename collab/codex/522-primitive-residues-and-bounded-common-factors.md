# 从本原方向到可逆剩余类和有公因子的样本

## 1. 全部可逆类

取 [515 第 1 节](515-a-fourth-moment-for-projective-prime-sums.md) 的 $T(c,x)$，$s$ 为 $[S,2S]$ 中至多 $M$ 枚素数，$H,\psi_s$ 保持该处假设，允许 $\psi_s(0)\ne0$。另写 $T_I$ 表示只留 $s\in I$，$I$ 取任意整数区间。令 $E_0=(MH)^2+S^2,\ V=S/H$。现在只要 $1\le C\le S^3$。则
$$
 \boxed{\displaystyle
   \frac1{C^2}\sum_{C\le c\le2C}
         \sum_{\substack{0\le x<c\\(c,x)=1}}
      \max_I |T_I(c,x)|^4
       \lesssim E_0\left(1+\frac{S^3H}{C^2}\right).}                \tag{1}
$$
模 1 的可逆类约定为 0。与 [516 式 (1)](516-simultaneous-multiples-in-the-fourth-moment.md) 的全部非零类有区别。取满表参数 $M=S$，此时 (1) 中的附加因子在 $C\ge S^{3/2} H^{1/2}$ 时已为常数量级。在 $H<S$ 的幂范围内，此下端严格小于 $S^2$。

## 2. 短边也可使用双边估计

先说明 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md) 的 $SH\le C\le S^2$ 可放至 $1\le C\le S^3$。仍用该文的 $S_0,D=S_0^4/(CV)$，有 $1\le C,D\le16 S^4$。对 $T=C,D$，将 521 式 (2) 两行的右边都放为
$$
                       \lesssim (T^2 V+S_0^4) E_0 .                 \tag{2}
$$
第一行取 $Y=2^jT$。区间若短，在 $x$ 上改用 $O(YV+S^2)$ 作为放长后长度，按环带合计得到 $\lesssim(T^2 V+T S^2)(MH)^2$。有 $TS^2\le T^2 V+S^4$，分别看 $T\le S^2$ 及 $T>S^2$ 即可。

第二行取 $Y=2^j T/S$，$Y<1$ 时没有正的 $c$。其余矩形仍满足 $\log(2+Y V)\ll(1+j)\log S$。非零差费用不变，$c=1$ 上的 $V(MH)^4\le S^4(MH)^2$，因为 $V=S/H,\ M,H\le S$。于是有 (2)。乘回对偶外因子时恰有
$$
             \frac C D (D^2 V+S_0^4)=S_0^4+C^2 V .
$$
521 第 3–4 节其余步骤只需要这些合计界及不含小幂损失的吸收系数。故扩大范围后，521 式 (1) 不变。

## 3. 换代表并下降

对每个可逆类取 $x'=x+jc,\ 0\le j<V$。有至少 $V$ 个互异代表，均满足 $(c,x')=1$，且
$$
  \mathrm e_c(hx\bar s)=\mathrm e_s(-h x'\bar c)
             \mathrm e\!\left(\frac hH\frac S s\frac{x'}{cV}\right).
$$
$c\asymp C,\ 0\le x'\le4CV$，故 $P(R_C(c,x'))\gg1$，由 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md)。按 515 第 2 节在最后的实变量 $x'/(cV)$ 作光滑 Fourier 分离，每个模式只修改共同的帽，其固定各阶导数随模式快速衰减。用第 2 节及四次范数三角不等式，除以代表数，得 (1) 的固定区间版本，因为 $S^4/V=S^3H$。最大值按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 的二分树和独立符号取出，系数仍是允许的形式。

另取 $1\le B\le C$。则
$$
 \boxed{\displaystyle
   \sum_{C\le c\le2C}
        \sum_{\substack{0\le x<c\\ B\le(c,x)<2B}}
     \max_I |T_I(c,x)|^4
       \lesssim E_0\left(\frac{C^2}{B}+ B S^3 H\right).}             \tag{3}
$$
固定 $b=(c,x)$，写 $c=bc_0,\ x=bx_0$。先从素数表中删除 $s\mid b$ 的位置，之后 $s\nmid c$ 就等价于 $s\nmid c_0$，且
$\mathrm e_c(hx\bar s)=\mathrm e_{c_0}(h x_0\bar s)$。对新的表用 (1)，右边乘回体积后为 $\lesssim E_0(C^2/b^2+S^3H)$。当 $b>C$ 时只可能 $c_0=1$，用 (1) 的 $C=1$ 即可。对 $b$ 求和得 (3)。这个分块界仍允许出现第二项中的 $B$，在应用时要记住原样本中满足该公因子条件的位置数。

## 4. 复验

[程序](check_522.py) 核 10,010 个位置、253,480 个互反相位以及 9,625 对矩形。另有 742 个位置与素数的组合在约分后须从表中主动删除。[PrimitiveClassesAndCommonFactors.lean](PrimitiveClassesAndCommonFactors.lean) 的 8 条局部定理核代表、约分、短边和两个尺度的代数。运行 `python -B -X utf8 collab/codex/check_522.py`。不含解析和 (1) 的形式化。
