# 在两个素因子上分别删去一组加性频率

## 1. 局部投影

沿用 [560](560-short-translations-of-the-centered-square.md) 的 $r=u r_0$、区间并 $I_r$ 和非负平移权 $\lambda_{r,j}$。先取
$$
        U_r(x)=\mathbf1_{x\not\equiv0\bmod r}|T_r(x)|^2,
 \qquad \nu_r(w)=\frac1r\sum_{x\bmod r} U_r(x)\mathrm e_r(-w x).
$$
此处 $U_r$ 是一个函数。对 $d=u,r_0$，任选关于变号对称、包含零类的集合 $\mathcal A_{r,d}\subset\mathbb Z/d$，允许两处各有
$$
                  \#\mathcal A_{r,d}\le L_*=A^{.108}
$$
个类。用 $\Pi_d$ 表示保留 $w\bmod d\in\mathcal A_{r,d}$ 的正交投影。写
$$
   V_r=(1-\Pi_u)(1-\Pi_{r_0})U_r,\qquad
   \mathcal W_r=\{w\bmod r:w\bmod d\notin\mathcal A_{r,d}
                                           \ (d=u,r_0)\}.
$$
$V_r$ 为实函数且只含单位加性频率，允许 $V_r(0)\ne0$。则 [560 式 (3)](560-short-translations-of-the-centered-square.md) 的充分性在将该式 $K_r(v)$ 换成
$$
 \boxed{\displaystyle
     K_r^{\mathcal W}(v)=\sum_{(1+v x,r)=1}
                     V_r(x)\,V_r(x/(1+v x))}                        \tag{1}
$$
后仍成立。这里不要求对所有集合证明同一估计，给定帽后选好一对即可。

## 2. 扣除投影的费用

记 $e=r/d$，对每个 $x$ 有
$$
    \Pi_d U_r(x)=\frac1d\sum_{j\bmod d}U_r(x-e j)
                         \sum_{a\in\mathcal A_{r,d}}\mathrm e_d(a j).
$$
因此其绝对值至多 $L_*/d$ 乘以 $U_r$ 在 $x\bmod e$ 上的和。这一步使用 $U_r$ 的非负性。由 [560 式 (1)](560-short-translations-of-the-centered-square.md) 得 $\sum_x U_r(x)\lesssim r S H$。

在 560 第 2 节先把原来的非负平方放到平移后的区间并，再扣投影。每个 $I_r+j$ 至多含 $O(F)$ 段，每段长 $O(P)<e$，对模 $r$ 的单位 $z$，$\bar z\bmod e$ 在每段内无重数。因此不论 $j$ 怎样选择，
$$
       \sum_{z\in I_r+j}^*|\Pi_d U_r(\bar z)|
                          \lesssim F L_* e S H .
$$
对两种 $d$ 和全部 $r$ 合计，除以 $N^2 S^3$ 至多 $\lesssim L_* F H/N\lesssim A^{-.00138}$。这里 $e\ll S$，也允许相同的模 $e$ 类在不同区间中出现。

交集投影只有 $L_*^2$ 个频率。用 Fourier 反演、Cauchy 和 Parseval，
$$
       \max_x|\Pi_u\Pi_{r_0}U_r(x)|\le
                 L_* r^{-1/2}\|U_r\|_2,\qquad
       \sum_r\|U_r\|_2^2\lesssim C^2(S H)^2.                       \tag{2}
$$
二范数用计数测度，末式由 [559 式 (1)](559-removing-the-partial-zero-classes.md) 和 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md)。每个 $I_r$ 的长度 $\ll N$，故交集投影总费用除以 $N^2 S^3$ 至多
$\lesssim L_* H/S\lesssim A^{-.039155}$。对各自的平移取平均不改变这些上界。

## 3. 由单位类补回 (1)

$\sum_r\|V_r\|_2^2$ 不超过 (2) 的末式。因此 560 的相同平移估计和 (2) 的 Cauchy 步骤不变，已扣的三项用本篇第 2 节代替原来的均值。还需证明
$$
             \sum_r\sum_{(x,r)>1}|V_r(x)|^2
                            \lesssim C N S^4 A^{-.1372}.            \tag{3}
$$
特别地现在包括 $x=0$。在 $d\mid x$ 上，$1-\Pi_e$ 只沿着这条轴作正交投影，故是收缩。固定 $x\bmod e$ 时，$\Pi_d$ 投影到至多 $L_*$ 个互异的模 $d$ 字符，取 $x\bmod d=0$ 这一点的平方至多是该纤维上二范数平方的 $L_*/d$ 倍。于是
$$
    \sum_{d\mid x}|V_r(x)|^2
       \le 2\sum_{d\mid x}|U_r(x)|^2+\frac{2L_*}d\|U_r\|_2^2 .
$$
左、右两处求和都是在模 $r$ 上取 $d\mid x$ 的点。$U_r(0)=0$，首项由 559 合计为 $\lesssim C S^4 H$。次项合计除以 $C N S^4$ 至多 $\lesssim L_* H^2/(N S)\lesssim A^{-.17637}$。由此得 (3)。

对 (1) 的补入点，$x\mapsto x/(1+v x)$ 在定义域上单射，逆映射的参数为 $-v$，且保持与 $r$ 的最大公因子。故用 Cauchy 与 (3) 即可。以上处理在每行内都允许先选频率集合、再选平移权。

## 4. 复验

[程序](check_561.py) 核 1,620 个点的两种投影实现、交集与轴上界。[DeletingAdditiveClassesAtBothPrimes.lean](DeletingAdditiveClassesAtBothPrimes.lean) 的 8 条局部定理核投影代数和三类费用。运行 `python -B -X utf8 collab/codex/check_561.py`。尚未估出选好投影后的 (1) 在不同平移间的平均。
