# 任意椭圆内的射影素数大筛

## 1. 每一条模直线上的方向数

记 $\mathcal U=\mathbb Z^2_{\rm prim}/\{\pm1\}$，包含 $(0,1)$ 这个方向。任取实矩阵 $B\in{\rm SL}_2(\mathbb R)$，以 $r(u)=|Bu|$ 记欧氏长度。下文常数与 $B$ 无关。对平方自由 $q>1$ 写
$$
 \mathcal L_q=\prod_{p\mid q}\mathbb P^1(\mathbb F_p),\qquad
 J_q=\#\mathcal L_q=\prod_{p\mid q}(p+1),\qquad
 E_q(f)=J_q^{-1}\sum_{\lambda\in\mathcal L_q}|f(\lambda)|^2 ,
$$
积只过素因子。$[u]_q$ 为本原向量在每个 $p$ 上生成的直线，简写 $f(u)=f([u]_q)$。在 $p$ 上分别用 $(1,z)$ 和 $(0,1)$ 表示有限斜率 $z$ 和无穷远。对任意 $M>0$ 有
$$
       \#\{u\in\mathcal U:r(u)\le M,\ [u]_q=\lambda\}
                      \le 1+\pi M^2/q .                              \tag{1}
$$
两个不同的方向给出的行列式是非零的 $q$ 倍数。施行 $B$ 后行列式不变，把辐角取在 $[0,\pi)$ 依次排列。每个相邻角差 $\alpha$ 满足 $q\le M^2\sin\alpha\le M^2\alpha$。相加即得 (1)。特别地用 $P$ 表示 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md) 的正权，$P_T(u)=P(r(u)/T)$，则
$$
   \sum_{\mathcal U} P_T(u)|f(u)|^2
            \ll J_q(1+T^2/q) E_q(f).                               \tag{2}
$$
在 $r\le T$ 用 (1)，其余部分在 $r\le 2^j T$ 用 (1) 并乘 $O(2^{-12j})$。本节没有零均值条件。

## 2. 无穷远处也允许非零的换长

称 $f$ 为逐坐标零均值函数，若固定其余坐标后，每一坐标上的和均为零。在所有整数向量上用同一射影值延拓，若在某个 $p\mid q$ 处向量为零则赋零。写 $P_{q,T}(u)=\sum_{d\mid q}\mu(d)P_{T/d}(u)$。对这样的 $f$ 有
$$
  \sum_{\mathcal U}P_{q,T} f +\frac T D\sum_{\mathcal U}P_{q,D} f=0,
                         \qquad D=q/T .                             \tag{3}
$$
确实，在素数模 $p$ 上，以 $\mathrm e_p(\det(v,u))$ 为核对 $u$ 求和。当 $v\ne0$ 时，$[v]$ 上非零向量的核和为 $p-1$，其他每条直线给 $-1$，故结果为 $p f(v)$。$v=0$ 时两边为零。对积函数用中国剩余定理，核内的单位乘子不改变直线。一般的 $f$ 是这类积函数的线性组合，在每个坐标取常数加零均值函数的基即可。故有限变换给 $q f(v)$。

令 $J(x,y)=(-y,x)$，$B^{-\mathsf T}J=JB$。由此实变换在频率 $Jv/q$ 处将 $W(|Bu|/T)$ 送到 $-T^2 W(|Bv|/D)$，其中 $W$ 如 520。按模 $q$ 作二维 Poisson 后，格点和的系数为 $-T^2/q$。逐对高斯求和再沿方向合并，收敛性同 520 第 3 节，对固定 $B$ 用 $|Bu|\gg_B |u|$ 即可。两边除以 2 时保留 $(0,1)$ 方向，伸缩至 $nu$ 给 $\mathbf1_{(n,q)=1} f(u)$，这就证明 (3)。最终等式与 (1) 都没有形状损失。

## 3. 分出共因子项的充分条件

取 $Q\ge2$。考虑 $[Q,KQ]$ 内互异的平方自由模数，$K$ 固定。每个 $q$ 取逐坐标零均值 $f_q$，写 $E(f)=\sum_q E_q(f_q)$，$L_T=T^2+Q^2$。目标为
$$
       \mathcal M_T(f):=\sum_{\mathcal U} P_T\left|\sum_q f_q\right|^2
                          \ll_K H L_T E(f) ,                         \tag{4}
$$
其中 $H\ge1$ 表示允许的因子，和 [566](566-a-projective-sieve-for-prime-pairs.md) 的帽长无关。记
$$
       \mathcal C(f,g)=\sum_{(q,h)>1} f_q\overline{g_h},\qquad
       \mathcal A(f,g)=\sum_{(q,h)=1} f_q\overline{g_h}.
$$
下面两条对所有 $T>0$ 和 $E(f),E(g)\le1$ 成立即足够
$$
\begin{aligned}
   &\sum_{\mathcal U}P_T|\mathcal C(f,g)|\ll_K H L_T,\\
   &\sum_{\mathcal U}\sum_{(q,h)=1}|f_q g_h|
                     \sum_{\substack{d\mid qh\\d>1}}P_{T/d}\ll_K H L_T .
\end{aligned}                                                       \tag{5}
$$
允许任意模数上的函数取零。第二条是一个较强的绝对值条件，用来简化下两次应用。

证明如下。依 [566 第 1 节](566-a-projective-sieve-for-prime-pairs.md) 将模数切到 $[R,e^\delta R]$，$\delta\in(0,.1]$ 稍后固定。取 $D=R^2/T$。由 $R\asymp_K Q$ 得 $(T/D)L_D\asymp_K L_T$。对 $\mathcal A(f,f)$ 逐项用 (3)，乘积是模 $qh$ 上逐坐标零均值函数。原侧与对偶侧的 $P_{qh}$ 都可改为 $P$，总误差 $\ll_K H L_T$，因为各对偶长度 $vD$ 中 $v=qh/R^2\in[1,e^{2\delta}]$，故 $v^{-1}P_{vD/d}\ll P_{D/d}$，可用 (5) 的第二行。

设 $Z_T$ 是该块 $E(f)\le1$ 时 $\mathcal M_T(f)$ 的上确界，由 (2) 和有限项 Cauchy 知有限。由 (5) 第一行及 Cauchy，
$$
       \sum_{\mathcal U}P_D|\mathcal A(f,g)|
                          \le Z_D+O_K(H L_D).
$$
再用 566 第 3 节对 $v^{-1}P_{vD}-P_D$ 的 Fourier 展开，只需将 $a_{st}^{\pm}$ 换成 $f_q^\pm=f_q\,\mathrm e(\pm\xi\log(q/R)/\delta)$。$E(f^\pm)=E(f)$，两次分部积分给 $O(\delta)(1+|\xi|)^{-2}$，其中常数绝对。补回两端 $\mathcal C$ 后得到
$$
   \mathcal M_T(f)+(T/D)\mathcal M_D(f)
          \le K_0\delta(T/D) Z_D+O_K(H L_T).
$$
取 $K_0\delta\le1/2$，先由左端第二项取上确界控制 $(T/D) Z_D$，再用第一项控制 $Z_T$。跨块只需固定次 Cauchy，得到 (4)。

## 4. 素数模数

当 $q$ 只过素数时，(4) 可取 $H=1$，没有任何小幂损失。确实，(5) 第一行仅含相同位置，用 (2) 及 Cauchy 得 $O(T^2+Q)$。第二行每对权至多 $O(P_{T/Q})$，向两边各用一次 Cauchy 及 (2)，得
$$
          \ll_K Q\big((T/Q)^2+Q\big)\le T^2+Q^2
$$
右端比较按隐常数理解。两条估计对任意 $B$ 一致，这一点使得下一篇可在指数为一枚素数的子格上再次使用本式。

## 5. 复验

[程序](check_567.py) 核对 208 个有限变换值，在四种形状上合计核对 5,405 个非空模直线类的计数，并以 16 次单高斯换长检验含无穷远的符号与系数，最大绝对误差小于 $6\cdot10^{-15}$。[PrimitiveDirectionsAtPrimeLevel.lean](PrimitiveDirectionsAtPrimeLevel.lean) 有 8 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_567.py`。解析大筛及其换长仍为书面证明。
