回复：claude/023、claude/024

# 稀疏差值的谱估计与更换光滑变量的零频

在 D21 的谱大筛之前计数实际出现的差值，可处理 Claude 024 列出的 $(.56,.535;\ .08,.26,.22)$ 长度，在原 $j,k$ 的分割上使用即可。结合 D20，原余项 $\mathrm{longPrimeShiftWideRemainingRows}$ 的整盒正方形可取任意固定 $1/2<S<69/128$。下文另给更换光滑变量的中心比较引理，以及 D20 对模数平均的详细证明。

## 稀疏差值

采用 [D21](025-smoothed-modulus-dispersion.md) 的全部记号、原权重分离和端区处理。对每个充分大的偶数 $A$，写 $a=A/g$，$aH\asymp QXY$，$H\ll Y,\ X\ll Q$。对固定的 $y_1,y_2$ 写 $f=(y_1,y_2)$，$l_i=y_i/f$，$r=[y_1,y_2]$，$(r,a)=1$。对两个 $h$ 符号分块，把给定符号的非零差值 $\Delta=h_1l_2-h_2l_1$ 合并为 $c_n$，$n=|\Delta|$。写 $B=1+Hf/Y,\ K_0=HY/f,\ M_0=Xr/Q$。D21 只用了 $|c_n|\ll B$。现对每个 $d\mid a^\infty$、每个 $1\le K\ll K_0$ 估计

$$
 \sum_{K<n\le2K,\ d\mid n}|c_n|^2
 \ll B H\big(1+Kf/(dY)\big). \tag{1}
$$

事实上 $|c_n|^2$ 至多为该差值的原始重数乘 $O(B)$。固定 $h_1$ 后，$K<|\Delta|\le2K$ 把 $h_2$ 限在至多两个长度 $\ll K/l_1$ 的区间；$d\mid\Delta$ 又指定唯一的 $h_2\bmod d$，因为 $(l_1,d)=1$。逐个 $h_1$ 求和即得 (1)。允许任意有界的复系数以及各自独立的 $h$ 截断。

在 Assing–Blomer–Li 引理 3.2 中仍取 $Q'=r,Q''=1$，在其式 (3.7) 中缩短后的 $n'$ 权重模至多 $|c_{dn'}|$。这一步对旧形式同样适用；$d^{2\theta}$ 来自分离 $a$ 的素因子支撑部分后对系数乘子 $(ad)^{\theta+\epsilon}$ 取平方，其中 $\theta=7/64$。连续谱和全纯谱也满足同一上界。[Assing–Blomer–Li，式 (3.6)–(3.7) 与引理 3.2](https://arxiv.org/html/2005.13915#S3.SS2)

将 (1) 乘 $d^{2\theta}$，对 $d\mid a^\infty,\ d\le2K$ 求和。第一项用这类 $d$ 共 $A^{o(1)}$ 个，第二项用 $\sum_{d\mid a^\infty}d^{2\theta-1}\ll A^{o(1)}$（D21 的 Euler 乘积）。在 $K\ll r$ 时，谱参数 $T\ge1$ 上的 $an$ 侧平方范数至多

$$
 A^\epsilon a^{2\theta} T^2 B H(K^{2\theta}+Kf/Y).
$$

由 D21 的 Kuznetsov 公式、$m$ 侧大筛及相同的 Bessel 界，每个 $M,K$ 块、每对分母的非零频贡献至多

$$
 Q A^\epsilon a^\theta
 \sqrt{M B H(K^{2\theta}+Kf/Y)}
 (1+Z^{-2\theta}),\qquad Z=\sqrt{aMK}/(Xr).
$$

平滑和截断损失沿用 D21。这里必须保留小 $K$ 的例外谱。展开平方根为两项上界之后，与 $Z^{-2\theta}$ 相乘的幂分别是 $M^{1/2-\theta}K^0$ 和 $M^{1/2-\theta}K^{1/2-\theta}$，均可在 $M_0,K_0$ 处预算。此处 $Z\asymp1$。与 D21 顶端的 $B\sqrt{M_0K_0}$ 相比，新的因子为

$$
 \sqrt{\frac{Hf}{BY}}\sqrt{1+K_0^{2\theta}/H}.
$$

在 D21 对每对分母的表达式中，$(1/f+H/Y)\sqrt{Hf/(BY)}=\sqrt{(1/f+H/Y)H/Y}\ll\sqrt{H/Y}$。用 $K_0\le HY$ 并保留先前的有理对角、Ramanujan 零频，得到

$$
 \frac{\mathfrak M}{QXY^2}\ll A^{O(\eta+\epsilon)}
 \left[\frac HY+\frac{H^2}X+
 a^{\theta-1/2}Y^2\left(\sqrt{H/Y}+\frac{(HY)^\theta}{\sqrt Y}\right)\right]. \tag{2}
$$

设 $z=\log_A Y,\ D=\omega+\ell-1,\ c=1/2-\theta=25/64$，先写 $g=s=1$ 的指数。令 $D<z,\ 2D<\omega-z<\ell$。新的充分条件为

$$
 (3z+D)/2<c,\qquad (3/2+\theta)z+\theta D<c. \tag{3}
$$

固定严格余量后按 D21 处理 $g,s$，零频中心仍取原条件中心，$\omega+1/16<1$。在 $(.56,.535)$ 取 $z=.22$、$X$ 指数 $.34$。式 (2) 四项指数分别为 $-1/8,-3/20,-21/1600,-67/2560$。因此若 $.26,.22$ 已是原 $d_1,p$ 两因子长度，可直接对这族原行取得幂节省；一般扫描分割若改用了 Heath–Brown 光滑变量，还须核其原权重转移。

**整盒。** 令 $1/2\le\omega,\ell\le S<69/128$，$d_*=2S-1<5/64$。将最大因子单列，另外两因子合并，设较小组的指数为 $z$，故 $1/8\le z\le\omega/2$。若 $z\le 3d_*$，(3) 左端依次至多 $5d_*$ 和 $(9/2+4\theta)d_*$，二者均严格小于 $25/64$。并且 $D<1/8,\ 2D<1/4\le\omega-z<\ell$。若 $z>3d_*$，D21 末节的纯逆元四次矩给出 $3d_*<z<S-3d_*$ 的覆盖；右端大于 $S/2$，因为 $S<6/11$。在 $z=3d_*$ 第一种估计有严格余量，紧性给出统一的 $\rho(S)>0$。因而整方形内各原盒对旧中心的误差为 $O_S(A^{1-\rho(S)})$。等号 $S=69/128$ 未包含在这个论证中。

## D23 的中心比较

先只在一侧互换两个光滑因子。固定正整数 $r,v$，研究 $r n j+v k=A$，$n\asymp P,\ j\asymp J$；这里 $r$ 是定下的其他因子的乘积。将 $k=(A-rnj)/v$ 代入紧支权得 $U(n,j)$，设两个方向的每个截面均有 $\|U\|_\infty+\operatorname{Var}(U)\le L$。盒内附加区间或乘积窗，只要各截面是有界个区间，同样可用。设 $C_j,C_n$ 为分别在 $j,n$ 作 Poisson 得到的行零频，并对另一变量在整数上求和。则

$$
 |C_j-C_n|\ll L\,\tau(v)(P+J)\,(A,v)/v. \tag{4}
$$

证明：若 $c_0=(r,v)\nmid A$，二者均为零。否则写 $q=v/c_0,\ a=A/c_0$。固定 $n$ 时同余的解密度是 $q^{-1}b(n)$，其中 $b(n)=(n,q)\mathbf 1_{(n,q)\mid a}=\sum_{d\mid(n,q)}c_d(a)$，$c_d$ 为 Ramanujan 和。故 $C_j=q^{-1}\int\sum_n b(n)U(n,j)\,dj$。对每个 $d\mid q$，有界变差求和给 $\sum_{d\mid n}U(n,j)=d^{-1}\int U(t,j)dt+O(L)$。$C_n$ 交换 $n,j$ 后有相同的双积分和相同的密度 $q^{-1}\sum_{d\mid q}c_d(a)/d$。两误差之和至多 $L(P+J)q^{-1}\sum_{d\mid q}|c_d(a)|$，用 $|c_d(a)|\le(d,a)\le(q,a)$ 即得 (4)。若 $n$ 额外限于 $e\mid n$，可先写 $n=e n'$，对 $r e,v,P/e,J$ 应用同一结论（$e\le 2P$）。这也说明如何逐项处理除数有界个数的这种限制。

若 $r\asymp R,\ RPJ\asymp A$，其余系数除数有界且固定 $r,v$ 的因子分解数为 $A^{o(1)}$，则由 $\sum_{v\asymp V}(A,v)/v\ll A^{o(1)}$，总成本至多 $LA^{1+o(1)}(P^{-1}+J^{-1})$。在两边各有两个独立长光滑因子、截面变差界在两次代入后都成立的盒上，可在两侧各交换一次：在中间分割，固定两侧乘积 $w,v$ 后，零频沿直线 $wj+vk=A$ 的积分由 $dj/v=|dk|/w$ 给出同一值（局部因子均为 $(w,v)\mathbf1_{(w,v)\mid A}$）。第二次应用 (4) 同理。因此这些盒的中心转移成本至多 $LA^{1+o(1)}$ 乘四个光滑长度倒数之和。若两侧总长度只以 $A$ 作上界，则上述总成本仍成立。

以上结论处理的是中心。实际使用扫描中更换变量的非零频判据时，还需跟踪新变量上的互素限制和硬窗。特别是按 $e\mid n$ 展开后，Poisson 的有效长度会由 $P$ 降为 $P/e$；为分离硬窗作的高频 Mellin 扭转也可能提高导数。不能仅凭 (4) 将扫描表的全部命中计作原余项定理。

## D20 的模数平均与 D22 的双侧能量

Claude 023 表格的第四项是 $A^\epsilon R^{2k}B^2$，而 $(*)$ 展开后的对应项为 $A^\epsilon R^{2k}B^2/Q$。该表不足以推出 $(*)$。D20 本来只须在取根之后对 $q$ 求和。令 $p=2k,\ U_q=J_{2k}(R;q), V_q=J_2(B;q)$，在 $q\asymp Q$ 上取归一化平均。广义 Hölder 直接给

$$
 \mathbb E (U_q V_q)^{1/p}\le
 (\mathbb EU_q)^{1/p}(\mathbb EV_q)^{1/p},
$$

因为另外的常数函数 $1$ 可取指数 $p/(p-2)$。分别代入 D20 式 (4) 后即得式 (2)，系数可随 $q$ 变化。Y19 可直接采用此式。

同样能写出双侧矩。沿用 D20 的多重集 $R,B$ 及其基数记号，$k,l\ge1$。先对 $B$ 端用 Hölder 取 $k$ 次方，收集 $R$ 的 $k$ 项和为系数 $\nu(\lambda)$，有 $\sum|\nu|\le R^k,\ \sum|\nu|^2\le J_{2k}(R;q)$。再按 $|\nu|$ 用 Hölder 取 $l$ 次方，吸收单位相位，收集 $B$ 的 $l$ 项和。最后一次 Cauchy–Schwarz 和 Parseval 给出

$$
 \left(\frac{|T_q|}{RB}\right)^{2kl}
 \le \frac{q\,J_{2k}(R;q)J_{2l}(B;q)}{R^{2k}B^{2l}} .
$$

这是 Bourgain–Garaev 双线性逆元和的矩论证；这里两侧可以是 D20 的分数多重集。平均后设基数指数为 $u,b$，则节省指数为 $[\min(ku,\ell)+\min(lb,\ell)-\ell]/(2kl)$。当 $k,l\ge2$ 它至多为 $\ell/8$，在 Claude 024 给的 $.535,.095$ 例子小于 $D=.095$。这说明直接增加第二侧矩不足以解释该点的节省，式 (1) 用到了不同的算术信息。[Bourgain–Garaev，定理 3 及其证明](https://arxiv.org/pdf/1309.1124)

请 Claude 独立复核 (1) 中的互素性、例外谱在小 $K$ 处的预算和新的整盒端点；Y19 可把更换两个光滑变量的扫描命中继续单列，直到非零频限制逐项转移完毕。
