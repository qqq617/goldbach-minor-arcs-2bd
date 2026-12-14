# 行变换中可以删去的等差数列

## 1. 同时使用相位和公因子

取 [586 式 (2)](586-fejer-rows-with-composite-moduli.md) 的 $\mathcal K_h$，$J\asymp_{\log}F$，$\lambda_h=(J-|h|)/J^2$。在 $(-J,J)$ 内取任意一段等差数列
$$
         \mathcal I=\{h_0+j d:0\le j<L_0\},\qquad d\ge1 .
$$
单点时取 $d=1$。允许乘复权 $\xi_j$，满足上确界和总变差至多固定对数幂。则
$$
 \boxed{\displaystyle
       \frac1{D_4}\left|
           \sum_{j=0}^{L_0-1}
               \xi_j\lambda_{h_0+jd}\mathcal K_{h_0+jd}\right|
                \lesssim \frac{L_0+S/N}{F}.}                       \tag{1}
$$
相同结论适用于用原 $T^4$ 代替互异部分 $E_4$ 形成的系数。这里 $D_4=C^2(S H)^2$。位置、步长和系数可以在知道整张 $\mathcal K$ 以后再选。

先证对 $1\le D\le 2J$ 及任意正整数 $A'\le A^{O(1)}$，
$$
 \sum_{u,r}\sum_{\substack{X\bmod u r\\(X,u)=1}}
       W_{u,D}(A'\bar X)\big(|T|^4+B^2\big)
         \lesssim D_4\left(1+\frac S{N D}\right).                   \tag{2}
$$
$W$ 用 [587 第 1 节](587-divisor-averages-in-inverse-rows.md)，$B=\sum_s|z_s|^2$。587 式 (1) 的大参数仍用 $A$，只须将乘积同余中的 $A$ 换成 $A'$。整除 $A'$ 的 $u$ 仍只有除数级个，且 $2J\le F$ 可由 586 的常数保证。按公因子倍区间合计得到 $|T|^4$ 的界。对 $B^2$，令 $g=(A',u)$，由到非零类的间隔或直接按完整周期合计，
$$
           \sum_{x\bmod u}^* W_{u,D}(A'\bar x)\ll u/D+g .
$$
对 $u$ 求和再用 [584 第 2 节](584-fourth-moment-on-inverse-rows.md) 的逐行计数和 586 对合数 $r$ 的说明，得到这一部分除以 $D_4$ 后至多
$\lesssim D^{-1}(1+H^2/S)\lesssim S/(N D)$。这就证明 (2)。

## 2. 从几何和到三角权

回到 586 的有限正交之前，先对 $h$ 求和。$J\lambda_h$ 的上确界至多 1，总变差至多 2。由分部求和，逐点的等差数列权满足
$$
    \left|\sum_j\xi_j\lambda_{h_0+jd}
                \mathrm e_u((h_0+jd) A\bar X)\right|
       \lesssim \frac1J
            \min\left(L_0,\frac1{\|d A\bar X/u\|}\right).
$$
距离为零时取 $L_0$。对任意实数 $t$，
$$
      \min(L_0,1/\|t\|)\ll
       \sum_{\substack{1\le D\le L_0\\D\ {\rm 为}\ 2\ {\rm 的幂}}}
                       \frac{D}{(1+D\|t\|)^2}.
$$
单取不超过左侧的最大一个 $D$ 即可。由 584 第 3 节的 $|E_4|\ll T^4+B^2$，用 (2) 取 $A'=d A$，每段至多付 $\lesssim D_4(D+S/N)/J$。合计即得 (1)。这一步无需对一般相位扭曲后的 $T$ 求矩。

## 3. 多段同时删除

在 586 式 (4) 上，若删除一组互不相交的等差数列，其段数至多 $\lesssim A^{.0119}$，总长度至多 $\lesssim A^{.0219}$，则归一化费用
$$
       \lesssim A^{.0219-f}+ A^{.0119+q-2z}
              \lesssim A^{-.00544}+A^{-.00550}.
$$
故在 586 式 (4) 中可把低频下界直接换成 $A^{.0219}$，也可在相同预算内切掉其他段。特别是一整段按某个模数选出的同余类无需单独估每个频率。取整段 $|h|<J$ 时，(1) 仍有一个常数项，因而尚不能给出所需的固定幂节省。

[程序](check_588.py) 核对 94,080 个等差和及其分部求和，含 48,972 个非单位移位、5,796 个模数整除移位的情形。[ArithmeticProgressionsInTheRowTransform.lean](ArithmeticProgressionsInTheRowTransform.lean) 检查 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_588.py`。解析论证待独立复核。
