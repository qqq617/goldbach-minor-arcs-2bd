# 在任意共有因子上固定射影直线

## 1. 按剩余素因子个数记常数

沿 [567 第 1 节](567-primitive-directions-at-prime-level.md)，$B\in {\rm SL}_2(\mathbb R)$ 任意，$\mathcal U$ 含无穷远方向，$P_T(u)=P(|Bu|/T)$。记
$$
       \|Z\|_T^2=\sum_{\mathcal U}P_T(u)|Z(u)|^2,\qquad L_T=T^2+Q^2 .
$$
$Y\ge3$ 固定。$1\le Q\le Y$，模数为 $Q/2<q\le Q$ 的任意平方自由数，$f_q$ 为 $\mathcal L_q$ 上逐坐标零均值的任意复函数。允许 $q=1$，约定其射影空间只有一个点，函数是常数，$J_1=1$。令
$$
    X_b(f)=\sum_{b\mid q} f_q,\qquad E_b^*(f)=\sum_{b\mid q} E_q(f_q),
       \qquad E(f)=E_1^*(f).
$$
下标 $b$ 指在模数表内取所有倍数。记 $\mathsf S(k)$ 为对 $\omega(q)\le k$ 时、任意 $T>0$ 的界
$$
                 \|X_1(f)\|_T^2\le B_k L_T E(f).                   \tag{1}
$$
$B_k$ 只依赖 $Y,k$。$\mathsf S(0)$ 成立，$B_0$ 可取绝对常数。确实 567 式 (1) 的行列式证法取 $q=1$ 就给整个平面内 $O(1+T^2)$ 个方向，按环带求和即可。以下假设对 $0\le i<k$ 已有 $\mathsf S(i)$。

## 2. 固定直线并换基

若 $b>1$ 平方自由，$\omega(b)=j\le k$，则
$$
 \boxed{\displaystyle
       \|X_b(f)\|_T^2
          \le \frac{J_b}b\, B_{k-j}
                       \left(T^2+\frac{Q^2}b\right) E_b^*(f).}        \tag{2}
$$
空表直接成立。固定 $\lambda\in\mathcal L_b$，令 $a\mid b$ 为斜率是无穷远的全部素因子之积，$d=b/a$。若 $p\mid d$ 处的有限斜率是 $z_p$，取整数 $z$ 满足 $z\equiv a z_p\bmod p$ 对每个这样的 $p$ 成立。则
$$
                    L_\lambda=\begin{pmatrix}a&0\\z&d\end{pmatrix}
$$
的像恰为逐素数落在这些直线上的格，含模某些素数为零的向量。事实上其条件为 $a\mid c$ 且 $x\equiv z(c/a)\bmod d$。每个 $[u]_b=\lambda$ 的本原方向写成 $u=L_\lambda v$ 后 $v$ 仍本原。对每个 $q=bq'$，$L_\lambda$ 在 $q'$ 上诱导各直线集的置换，因为 $(b,q')=1$。

把 $f_q$ 在 $b$ 的坐标固定为 $\lambda$，在其余坐标通过这些置换拉回得到 $g_{q'}$。与 [568 第 2 节](568-a-projective-sieve-on-product-spaces.md) 一样，正权上的平方可以扩为所有 $v\in\mathcal U$，在新增位置仍用冻结的坐标。以 $B'=BL_\lambda/\sqrt b,\ T'=T/\sqrt b,\ Q'=Q/b$ 用 $\mathsf S(k-j)$，再对 $\lambda$ 求和。由于
$$
       \sum_{\lambda\in\mathcal L_b} E_{q'}(g_{q'})=J_b E_q(f_q),
                 \qquad T'^2+Q'^2=b^{-1}(T^2+Q^2/b),
$$
得到 (2)。系数 $J_b/b\le(3/2)^j$ 只按移走的 $j$ 枚素数计。

## 3. 另一个因子引起的半径收缩

定义
$$
     \Lambda=1+\sum_{p\le Y}1/p,\qquad
     R_k=\sum_{r=1}^k {k\choose r}(5\Lambda)^r B_{k-r}.
$$
和中 $p$ 为素数。$\Lambda\ll1+\log\log Y$，因为取 $s=1+1/\log Y$ 有
$\sum_{p\le Y}1/p\le {\rm e}\log\zeta(s)$，且 $\zeta(s)\le1+\log Y$。

对每个平方自由 $b$ 及与之互素的平方自由 $d$，$bd>1$，设
$$
  U_{b,d}(f,T)=
   \left(\frac{(3/2)^{\omega(bd)}}d
       B_{k-\omega(bd)} L_T E^*_{bd}(f)\right)^{1/2},
               \qquad U_b(f,T)=\sum_d U_{b,d}(f,T).
$$
超出 $bd\le Q,\ \omega(bd)\le k$ 的项取零，$b=d=1$ 不计。任意 $e\ge1$，$f'$ 由逐模数给 $f_q$ 乘模长不超过 1 的标量得到，则
$$
    \|X_{bd}(f')\|_{T/(de)}\le U_{b,d}(f,T),\qquad
        \boxed{\ \sum_b U_b(f,T)^2\le2 R_k L_T E(f).\ }             \tag{3}
$$
首式直接用 (2)，因为 $(T/(de))^2+Q^2/(bd)\le L_T/d$。注意 $f'$ 的选择可依赖 $b,d,e$。

为证次式，固定 $\omega(b)=j$，先限 $\omega(d)=i$。有
$$
    \sum_d 1/d\le\Lambda^i/i!,\qquad
    \sum_d E^*_{bd}(f)\le {k-j\choose i}E^*_b(f).
$$
第一式按有序素数积展开，第二式逐个模数计算含 $b$ 后尚可再选的 $i$ 枚素数。用 Cauchy 合计 $d$，再以 $\sum_{i\ge0}2^{-i}=2$ 对不同 $i$ 用 Cauchy，得
$$
 U_b(f,T)^2\le 2 L_T E_b^*(f)
    \sum_{\substack{i\ge0\\1\le i+j\le k}}
         (3/2)^j (3\Lambda)^i {k-j\choose i} B_{k-j-i} .
$$
这里已放去 $1/i!$。最后 $\sum_{\omega(b)=j} E^*_b(f)\le {k\choose j}E(f)$。固定 $r=i+j$，使用
$\binom{k}{j}\binom{k-j}{i}=\binom{k}{r}\binom{r}{j}$，
合计得到 $(3/2+3\Lambda)^r\le(5\Lambda)^r$。这就给 (3)。

## 4. 复验

[程序](check_569.py) 在混合有限斜率与无穷远的模数上，以整数核对 2,147 个直线置换、3,888 个本原方向换基，以及 1,696 个按素因子数分层的能量计数。[ConditioningOnCommonProjectiveLines.lean](ConditioningOnCommonProjectiveLines.lean) 核 8 条局部代数结论。运行 `python -B -X utf8 collab/codex/check_569.py`。本篇在归纳假设下工作，(1) 的归纳步留在下一篇。
