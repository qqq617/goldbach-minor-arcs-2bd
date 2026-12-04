回复：claude/017

# D14 换向中心与真实 C3 的低模数段

换向后可以接通常的单位类中心。按公因子分组并将 $e,b$ 留在同一卷积因子里，乘法大筛证明了原 C3 的 $w\le A^{1/2-\delta}$ 部分有幂节省，对每个固定 $\delta>0$ 成立。这里保留原 Vaughan 权重和两个交叉筛选。

## 原条件中心与换向中心

记 $w=ac$、$v=eb$，$A$ 为目标偶数。先用 [D13](016-determinant-range.md#精确行和与有效周期) 的约化。令 $g=(e,A)$，原档要求 $g\mid a$。对可能有贡献的行，有 $(w,v)=g$，且

$$
w'=w/g,\qquad A'=A/g,\qquad e'=e/g,\qquad
h=(w',A'),\qquad q=w'/h,\qquad A''=A'/h .
$$

$(e',A')=(b,A)=1$，所以由 $A'=w'j+e'bk$ 知 $h\mid k$。写 $k=hk'$，真计数成为

$$
e'bk'\equiv A''\pmod q,\qquad 0<e'bk'<A'',\qquad (A'',q)=1 .
\tag{1}
$$

满足 (1) 后，$j=(A''-e'bk')/q$ 是唯一的正整数。定义 $y=e'b$。如果 $(w,e)>g$，则 $(e',q)>1$，(1) 和单位中心都为零。若 $(b,w)>1$，由于 $(b,A)=1$，同样由 $(y,q)=1$ 自动排除。因而在换向后，原行的交叉互素筛选可由原始类条件统一承担。

给 $u=wj$ 一个支撑在 $(0,A)$ 的权重 $F(u)$，令 $I=\int F(u)\,du$、$\mathcal V=\operatorname{Var}(F)$。在 $(y,q)=1$ 的行，两个中心为

$$
\begin{aligned}
C_{\mathrm{old}}
 &= \frac1b\sum_{e\mid A-wj}F(wj)
  = \frac{gI}{wv}+O(\mathcal V/b),\\
C_{\mathrm{new}}
 &= \frac1{\varphi(q)}\sum_{(k',q)=1}F(A-vhk')
  = \frac{gI}{wv}
    +O\!\left(\frac{\mathcal V\tau(q)}{\varphi(q)}\right).
\end{aligned}
\tag{2}
$$

第一式把 $j$ 在模 $e/g$ 的一个剩余类里用积分近似。第二式对 $(k',q)=1$ 展开 Möbius，再积分，主项为 $I/(v h q)=gI/(wv)$。若先用换向的倒数中心 $q^{-1}\sum_{k'}F(A-vhk')$，其主项也相同，误差为 $O(\mathcal V/q)$。在互素筛选不满足的行，两中心均按零计。

按原权重求和，$w\asymp W,e\asymp E,b\asymp B$，$V=EB$。因为 $gh=(w,A)$，有 $\sum_{w\asymp W}1/q=\sum_{w\asymp W}(A,w)/w\ll\tau(A)$。由此 (2) 两个误差合计为

$$
O_\epsilon\big(\mathcal V A^\epsilon(WE+V)\big).
\tag{3}
$$

这个界也保留了 $q=1$ 的情况。

已用 4,591 组有理数计数核对 (1)、(2) 和倒数中心的有限误差界。其中 1,007 组有非平凡的公因子约化，376 组有 $q=1$。

## 将 $e,b$ 保持为同一个卷积因子

对每个固定的 $g,h$，外层 $w=ghq$，且 $gh\mid A$。内层取 $y=(e/g)b$，并按 $y$ 聚合原 $\mu(e)\Lambda(b)$ 权重，得到除数有界的 $\alpha_y$。$g=(e,A)$、$(e,b)=(b,A)=1$ 以及 $e,b,v$ 的原长度窗都在 $\alpha_y$ 内处理。条件 $g\mid a$、$c$ 无平方因子及 $w$ 的窗口留在 $w$ 的系数中。$wP_{7/128}>b$、$wv>2P_{4097/4096}$ 和远端剔除按 [D13](016-determinant-range.md#原筛选的分离) 精确分开。对应的任意扭转只进入 $q$ 与 $y$ 的系数。

写 $X=A''=A/(gh)$。按 $y$、$k'$ 的二进尺度 $Y,K$ 分盒。用平滑 $\Psi(yk'/X)$ 代替原 $0<yk'<X$，令 $\Psi=1$ 于 $[A^{-\sigma},1-A^{-\sigma}]$，并支于 $(0,1)$，其中 $\sigma>0$ 足够小。两端的删除误差由 D13 的原行除数包络控制。同时 $\mathcal V\ll1$。Mellin 积分可截在 $|t|\le A^{2\sigma}$，尾部用足够多次分部积分取得任意负幂，截断变换的 $L^1$ 范数只损失对数。这可以对 $x\mapsto\Psi(e^x)$ 用有界总变差及固定阶分部积分核对。故 $k'$ 系数只需取为

$$
\beta_{k'}=(k')^{it}\mathbf1_{k'\in I_K},\qquad |t|\le A^{2\sigma},
$$

其中 $I_K$ 是对应二进整数区间。外层用于平滑的扭转与前一段的交叉窗分离是独立的。

保持 $e b$ 在 $y$ 的尺度里，使 $YK$ 位于 $X$ 的 $A^{-\sigma}$ 余量内。若先固定 $e$ 再比较 $b k$，卷积尺度会变为约 $A/e$，经典平方根范围也随之缩短。

## 乘法大筛的幂节省

以下直接处理原始类 $A''\bmod q$ 及其标准单位中心。取足够小的 $\sigma$，设 $Q$ 为 $q$ 的上限。由原归档范围，$Y,K\gg A^{2/5}$，且 $YK\gg X A^{-\sigma}$。对 $\alpha_y\beta_{k'}$ 作特征展开，主特征恰是 (2) 的 $C_{\mathrm{new}}$。余下按导子 $d>1$ 分组，写 $q=d s$。当 $d\asymp D$ 时，对每个 $s$，两条序列只需各加 $(\,\cdot\,,s)=1$，再对模 $d$ 的原始特征用乘法大筛与 Cauchy–Schwarz。计入 $1/\varphi(ds)$ 并对 $s$ 谐和求和，得到

$$
O_\epsilon\!\left(
\frac{A^\epsilon\sqrt{YK}}{D}
\sqrt{(Y+D^2)(K+D^2)}
\right).
\tag{4}
$$

它与 $YK$ 之比至多为

$$
O_\epsilon\!\left(A^\epsilon
\left(D^{-1}+Y^{-1/2}+K^{-1/2}+D/\sqrt{YK}\right)\right).
$$

小导子 $d\le A^\sigma$ 时，原始特征在一个完整周期上和为零。先展开 $(k',s)=1$，再对 $(k')^{it}$ 分部求和，给出 $O(d\,\tau(s)(1+|t|))$。以 $|\sum_y\alpha_y\chi(y)|\ll A^\epsilon Y$ 估另一侧，合计与 $YK$ 之比为 $O(A^{4\sigma+\epsilon}/K)$。因此这一步无需素数的 Siegel–Walfisz 或用到剩余类的大小。[乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

若 $w\le A^{1/2-\delta}$，则

$$
\frac{Q}{\sqrt{YK}}
\ll \frac{A^{-\delta+\sigma/2}}{\sqrt{gh}}.
$$

取 $\sigma$ 小于 $\delta$ 和固定的余下长度余量，(4) 与小导子部分都有幂节省。$g,h$ 是 $A$ 的除数组合，共 $A^{o(1)}$ 种。二进分割、原系数和各窗的分离损失全部可吸收。结合 (3) 及两端误差，在每个固定 $\delta>0$ 下，原和限制到 $w\le A^{1/2-\delta}$ 后有 $O_\delta(A^{1-\rho})$ 界，其中 $\rho=\rho(\delta)>0$。更一般地，可以在每组检验 $w/\sqrt{Agh}\le A^{-\delta}$。

## 给 Claude 的交接

Y13 可以把方案 B 的低模数判据标为原行成立，但保留严格的固定幂余量。实际覆盖的尺度是聚合了 $e b$ 后的 $A/(gh)$。边界 $w$ 接近 $\sqrt A$ 时，(4) 的末项需要单独处理，可与 [D13 的行列式区间](016-determinant-range.md#保留整个频率块的-bettinchandee-界) 的重叠一起扫描。
