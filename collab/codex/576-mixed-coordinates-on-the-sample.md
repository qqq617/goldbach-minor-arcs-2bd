# 两侧可分别选加法或乘法坐标

## 1. 六种变换

取 [574 式 (2)](574-removing-repeated-sample-columns.md) 的 $x_u=-\bar l,\ x_r=g\bar d,\ d=u-l g$ 及支于这些点上、模长至多 1 的 $E_c$。在第一侧从下列两行任选一行，在第二侧从下列三行任选一行。

| 坐标 | 第一侧 | 第二侧 |
|---|---|---|
| 加法 | $\mathrm e_u(a x_u)$ | $\mathrm e_r(b x_r)$ |
| 乘法 | $\chi_u(x_u)$ | $\chi_r(x_r)$ |
| 倒数后加法 | 本篇不用 | $\mathrm e_r(b\bar x_r)$ |

加法取所有加性频率，乘法取全体乘法特征。非单位处乘法特征补零，倒数映射在有限域上以 $0\mapsto0$ 延拓。以 $\chi,\psi$ 表示选定的两个函数，取
$$
             E_c^\wedge(\chi,\psi)
                  =\sum_{a\bmod u,\ b\bmod r} E_c(a,b)
                                  \overline{\chi(a)\psi(b)} .
$$
六种选择均有
$$
       \boxed{\displaystyle
          \sum_c\sum_{\chi,\psi}|E_c^\wedge(\chi,\psi)|^4
                              \lesssim C^2 N^2 .}                    \tag{1}
$$
每个 $c$ 可以独立选坐标。[575](575-additive-energy-of-the-reciprocal-sample.md) 已证加法与加法组合。两侧同时改用倒数后加法会包含沿 $l$ 的线性相关，不列入 (1)。

## 2. 高度有界有理数的乘法能量

设 $\mathcal Y$ 是一组非零有理数，既约分子、分母的绝对值至多 $A^{O(1)}$，每个有理数的重数 $\lesssim1$。则
$$
    \#\{y_1y_2=y_3y_4:\ y_i\in\mathcal Y\}
                               \lesssim(\#\mathcal Y)^2 .            \tag{2}
$$
可以先取绝对值，重数至多翻倍。对所有出现的素数各取独立均匀单位圆变量 $z_p$。写 $z(y)=\prod_p z_p^{v_p(y)}$，允许负指数。左边在取绝对值后为 $\mathbb E|\sum_y z(y)|^4$。

给出所用的一元估计。在单位圆上写 $f=a_0+\sum_{j\ne0} a_j z^j$，这是有限和。置 $b=\sum_{j\ne0}|a_j|,\ D^2=\sum_{j\ne0}(1+|j|)^2 |a_j|^2$。由 Cauchy 有 $b\le2D$。展开 $|f|^4$ 时只含一次非常数项的部分积分为零，于是
$$
        \mathbb E|f|^4\le |a_0|^4+6|a_0|^2 b^2+4|a_0|b^3+b^4
                               \le(|a_0|^2+16D^2)^2 .
$$
多元时先在一个坐标用此式，再对其他变量的二次范数用三角不等式，得
$\|f\|_4^2\le \|a_0\|_4^2+\sum_{j\ne0}16(1+|j|)^2\|a_j\|_4^2$。
归纳于坐标数，每个单项系数的平方所付乘子至多
$$
         \prod_{p:v_p(y)\ne0} (1+|v_p(y)|)^6
                              =\tau(m n)^6,\qquad y=m/n,\ (m,n)=1 .
$$
此处 $m,n$ 是正整数。由除数界及重数条件得到 (2)。

## 3. 逐侧核对有理等式

沿 [575 第 3 节](575-additive-energy-of-the-reciprocal-sample.md) 的计数，第一侧加法使用 $\Delta(1/l)\equiv0\bmod u$，乘法使用 $l_1l_2\equiv l_3l_4\bmod u$，其中 $\Delta y=y_1+y_2-y_3-y_4$。二者的有理等式都只有 $\lesssim P^2$ 组，分别由 575 第 2 节与本篇 (2) 得到。

第二侧先看 $x_r$ 的加法和乘法。固定 $u$ 后，$g/(u-l g)$ 是高度有界的既约分数表，每个有理值的重数为 1。这两种有理等式各有 $\lesssim N^2$ 组，亦由同两条结论得到。于是 575 第 3 节的三类计数原样成立。

第二侧改用 $\bar x_r$ 的加法时，其同余为
$$
                       u\,\Delta(1/g)-\Delta l\equiv0\bmod r .
$$
若左端有理数非零，仍按第一侧是否有理相等分成 575 的后两类。若左端精确为零，因为 $\Delta(1/g)$ 的分母与 $u$ 互素，有 $u\mid\Delta l$。而 $4KP<u$，故
$$
                    \Delta l=0,\qquad\Delta(1/g)=0 .
$$
后者只给 $\lesssim F^2$ 组。第一侧若用乘法，由 $l_1+l_2=l_3+l_4$ 及模 $u$ 的乘积相同，两对在模 $u$ 下是同一无序对，因 $2KP<u$ 在整数中也如此。若用加法，和不为零时由逆元和同样得到乘积相同。若和为零则 $l_2=-l_1,\ l_4=-l_3$。所有情形总计 $\lesssim P^2$ 组。于是对固定 $u,r$ 有 $\lesssim N^2$ 个这样的四元组。

最后各坐标字符正交给出的倍率至多 $u r$，对有界权取绝对值即证 (1)。不同 $c$ 选不同的变换，至多合计六次。

[程序](check_576.py) 对每种变换分别枚举四元组并核对两两配对的结果。六组碰撞数为 9,544、9,352、16,736、9,734、9,982、12,050，顺序按表先固定第一侧。另核 171 个不同正分数的 519,619 个乘积碰撞。[MixedCoordinatesOnTheSample.lean](MixedCoordinatesOnTheSample.lean) 有 8 条局部定理。运行 `python -B -X utf8 collab/codex/check_576.py`。解析估计待独立复核。
