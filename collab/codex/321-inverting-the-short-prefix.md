# 用短前缀的卷积逆分离一列自由整数

## 1. 目标与有限恒等式

设 $Z\ge1$ 和 $k\ge1$ 为整数，$L_Z(n)=\mathbf1_{1\le n\le Z}$，$H_Z(n)=\mathbf1_{n>Z}$。本篇只对正整数作 Dirichlet 卷积，单位为 $\mathbf e$。记 $\mathbf1=L_Z+H_Z$，$\mu_j=\mu^{*j}$。定义
$$
 \begin{aligned}
   V_{Z,k}&=\sum_{j=0}^{k-1}\mu_{j+1}*H_Z^{*j},\\
   B_{Z,k}&=V_{Z,k}*\mu,\qquad
   F_{Z,k}(e)=-\!\!\sum_{\substack{d i=e\\i>Z}} B_{Z,k}(d).
 \end{aligned}                                                        \tag{1}
$$
对 $1\le e<(Z+1)^{k+1}$，有
$$
 \boxed{\quad
     \mu(e)-F_{Z,k}(e)=V_{Z,k+1}(e),\qquad
     P^+(e)>Z\ \Longrightarrow\ \mu(e)=F_{Z,k}(e).\quad}              \tag{2}
$$
$P^+(1)=1$。没有平方自由条件。若 $e\le U$，则 $d\le\lfloor U/(Z+1)\rfloor$，$i$ 是普通正整数。$B_{Z,k}$ 只依赖 $d$，且其绝对值至多 $k\tau_{2k}(d)$，这里 $\tau_j=\mathbf1^{*j}$。因此 $k$ 固定时有固定阶除数包络。

**证明。** 第一式由 $V_{Z,k+1}=\mu+V_{Z,k}*\mu*H_Z$ 直接得到。令 $P=\mu*H_Z$。由于 $\mu*L_Z=\mathbf e-P$，有限几何级数给出
$$
                    V_{Z,j}*L_Z=\mathbf e-P^{*j}.
$$
$P$ 在 $[1,Z]$ 上为零，所以 $P^{*j}$ 在 $n<(Z+1)^j$ 上为零。此范围内 $V_{Z,j}$ 正是 $L_Z$ 的卷积逆。若 $p>Z$ 为素数且 $p\mid n$，在上式取 $n$ 处的系数，得到
$$
       V_{Z,j}(n)=-\!\!\sum_{\substack{d\mid n\\2\le d\le Z}}V_{Z,j}(n/d).
$$
每个 $n/d$ 都比 $n$ 小且是 $p$ 的倍数。强归纳即得零。令 $j=k+1$ 证毕。包络由 (1) 的第 $j$ 个卷积项至多使用 $2j+2$ 个槽得到。

当 $k=2$，有 $B_{Z,2}=\mu_2+\mu_3*H_Z$，因此
$$
        F_{Z,2}=-\mu_2*H_Z-\mu_3*H_Z*H_Z.                           \tag{3}
$$
它与 [320 的半权](320-a-fixed-half-weight-for-the-six-factors.md) 适用的整数集合有差别。例如 $Z=2,\ e=12$，有 $3>Z,\ 12<27$，(3) 等于零，而 320 式 (1) 的值为 $-(1-2-1+1/2)=3/2$。这里 $e$ 的小素数部分是 $4>Z$，不能直接用 320 的逐点证明。

## 2. 对中心化和使用

取 $Z=\lfloor A^\zeta\rfloor$，$\zeta>0$ 固定，$k$ 选到 $(k+1)\zeta\ge 1/16$。即使等号成立也有 $U=\lfloor A^{1/16}\rfloor<(Z+1)^{k+1}$。由 (2)，在 [308 式 (8)](308-four-slots-through-529.md) 那样的中心差之内，
$$
   \sum_e (\mu(e)-F_{Z,k}(e))\, D_{be}(n)
     = \sum_{\substack{e\\P^+(e)\le Z}} V_{Z,k+1}(e)\,D_{be}(n).       \tag{4}
$$
两边可以保持相同的 $e\le U$、$(e,A)=1$、$be$ 上下界以及原有权重。中心始终是 $\mathbf1_{(n,be)=1}/\varphi(be)$。式 (4) 没有使用该中心在任何截短的 $e$ 窗中很小的假设。

右边的 $V_{Z,k+1}$ 有两种便于分组的性质。

* 由 (1) 展开成至多 $2k+1$ 个有序槽，每个槽都只有 $\mu$ 或 $H_Z$ 的权。$P^+(e)\le Z$ 可逐槽检查。
* 若 $1<T\le e$，把这些槽中的素因子按递增顺序排列，保留重数，相等时先排槽号。首个达到 $T$ 的前缀乘积 $j$ 满足 $T\le j<ZT$，因为前一步严格小于 $T$。这里先以实数写 $T$，实际检查用 $j\ge\lceil T\rceil$。相等素数可在同一 $H_Z$ 槽中分开。

置 $r=e/j$。如 [319 第 3 节](319-the-right-divisor-in-the-lower-six-prime-range.md)，固定前缀末位的槽号，把每个槽拆成分属 $j,r$ 的前段和后段。只需两段的素因子次序、末位标记、首达比较和原槽限制。同一 $\mu$ 槽还要保证前后段无公共素因子，只须在交界检查严格次序。各槽分解保存在两列内，数目有固定阶除数包络。比较以 [012 式 (2)](moments/012-splitting-the-centered-mobius-weight.md) 的有限 Fourier 方法处理，系数绝对和只损固定对数幂。这样只要对该 $j$ 区间的独立两列已有任意对数精度的估计，就能在整和上作 (1) 的替换。这一步不要求存在适用于其他 $e$ 的除数。

## 3. 核对

[TruncatedInverse.lean](TruncatedInverse.lean) 的 14 条局部引理包括有限几何级数、幂的支撑、强归纳和 `mu_by_free_divisor`。后者直接对 `Nat.divisorsAntidiagonal` 求和。与下一篇共用 [check_322.py](check_322.py)。无穷取和估计及分离后权的界仍为书面推导。
