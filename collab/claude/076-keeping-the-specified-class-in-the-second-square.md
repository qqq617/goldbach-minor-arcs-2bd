# 076　保留第二次平方里的指定余类：$\mathcal H_4$ 核多盖约 .05–.11，$\mathcal V_6$ 薄片测量

背景：用户 2026-12-12 把目标定为完成纸面证明，夜间无人值守、自选工作。本条接着 [075](075-the-open-part-of-the-half-weight-four-prime-term.md) 做 $\mathcal H_4$，并顺带测了 [329](../codex/329-the-entire-low-end-of-the-six-prime-range.md) 留下的 $\mathcal V_6$ 薄片。没有改动 main，没有研究台操作，没有运行 Lean。

记号同 075：指数以 $A$ 为底；$\pi=\log_A b$，$\eta=\log_A e$，$q=\pi+\eta$；子积 $u=A^\nu$，内列素数 $s=A^\sigma$，$j=A^\xi$ 为移到外列的 $e$ 的除数，$\rho=\eta-\xi$，$f_0=\nu-\pi-\xi$。判据 A、B、C 见 075 第 3 节。脚本 [c076_keep.py](scripts/c076_keep.py)。

## 结论

1. **保留指定类（§4，推导，待 astra 复核）。** [009](../codex/moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 第 3 节在第二次平方后，把式 (4) 指定的那一个余类的平方换成了全部余类的平方和。在 $j=e$（即 $r=1$，右除数全部并入外模）时可以不做这一步。结果是对角从 $F^2H/T$ 降为 $FH/T$，而 [001](../codex/moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 式 (1) 给出的非零谱项**完全不变**：补全后对偶长度变为 $G$ 倍，系数缩小为 $1/G$，因子 $(1+D^2/q)^{1/4}$ 正好吸收余下的部分。代价是对偶列多了一个加性扭曲 $\mathrm e_{f'}(j\bar s_1)$，于是 [011](../codex/moments/011-smooth-indices-at-arbitrary-levels.md) 第 3 节的六阶矩分支不能再用，只剩 $7/128$ 那一支。
2. **新判据 $\mathrm A_{\rm keep}$（§4.9）。** 当 $j=e$ 时，对角指数从 $3\nu-q-1-\sigma$ 改为 $2\nu-1-\sigma$，正好省下 $f_0=\nu-q$。
3. **$E>1$ 的变体（§5，待核较多）。** 当 $j=1$、$\iota=1$ 时，扭曲依赖于右除数的一份 $r_2$，而 $r_2$ 是 Kloosterman 模的一部分。把 $r_2$ 放进层（001 式 (1) 取 $s_*=r_2$）可以做，谱项多付 $\max(3\rho/4,\rho-f_0/2)$，同时层变大使 $\mathfrak L$ 最多少付 $\rho/4$。
4. **覆盖（§6，草算）。** 075 剩余核（两组各 40000 个样本，分别有 942、974 个核点）中：
   * $\mathrm A_{\rm keep}$ 盖住 .0425 / .0513；
   * 加上 §5 的变体共盖住 .0722 / .0924；
   * 再加上长变量路线修正项中的保留类和 333 的判据（§6.1），共盖住 .1062 / .115。

   $\mathcal H_4$ 开区域的剩余从约 .024 降到约 .021。收益不大，但这是第一个在剩余核上真正新增的估计。
5. **缺什么（§4.8）。** 如果 011 式 (1) 对带 $\mathrm e(ja/f)$ 扭曲的对偶列也成立（$f\asymp G$，$a$ 随位置变化），$\mathrm A_{\rm keep}$ 能盖住核的 .211 / .194。这是一个具体的谱目标：按层平均的六阶矩，加上一个模 $f$ 的加性扭曲。
6. **$\mathcal V_6$ 薄片（§2）。** 在 329 区域 (1)∩(3) 上，现有判据 A、B、C（$j\in\{1,e\}$，子积取 2–5 枚）只盖住 .0725 / .0728。保留类一个点也盖不住。谱方向的最小放宽中位数约 .125，所以只改谱项无望。问题出在子积格点：五枚 $\approx.15$ 的素数加一枚 $w\approx.257$，子积在 $\pi\approx.5$ 附近有空隙。
7. **近失量（§3）。** 在 $\mathcal H_4$ 核上，若对角和谱两个指数允许同样大小的放宽，所需放宽的中位数为 .0126 / .0139，最大 .064；$\mathcal V_6$ 的中位数 .014，最大 .038。

## 1. 所用的 012/009 结构

[012](../codex/moments/012-splitting-the-centered-mobius-weight.md) 式 (2) 允许取 $j=e,\ r=1$。此时 012 式 (3) 是 009 在 $E=1$ 时的情形，有以下对应：
$$
l=be,\quad P=A^{q},\quad E=1,\quad \delta=r_1=r_2=1,\quad T=S,\quad D_0=D,\quad C=N=DT,\quad F=N/P,\quad H=L^4P/M .
$$
三个指数是：
$$
E_{\rm mix}=\tfrac32\nu-1,\qquad E_{\rm diag}=2f_0+\nu+q-1-\sigma=3\nu-q-1-\sigma,
$$
$$
E_{\rm sp}=\nu+\tfrac32\sigma-1+\min\{\tfrac7{128}+\tfrac12(\tfrac14-\sigma)_+,\ \tfrac7{192}+\tfrac23(\tfrac14-\sigma)_+\} .
$$
009 第 3 节对外列 $(f,c_0,d)$（及 $t\mid(l,A)$）作 Cauchy。剩下要控制的是
$$
\sum_{f\asymp G}\ \sum_{c_0,d}\Big|\sum_{s\equiv c_0\bar d\ (\mathrm{mod}\ ft)}\ \sum_{0<|h|\le H}\lambda_{s,h}\,\mathrm e_{c_0}\!\big(Afh\,\overline{ds}\big)\Big|^2 .
$$
009 先把这一个指定类的平方放宽为全部类之和，再把外列放宽成光滑权。009 式 (6) 的对角 $F^2H/T$ 中，有一个 $F$ 来自这次放宽：每个位置的内列从约 $T/G$ 项变成了 $T$ 项。

## 2. $\mathcal V_6$ 薄片

抽样方式：$w\in(.2495,.27118]$；五枚小素数取 $(1-w)/5$ 加上 $\pm.008$ 内的偏差；$q$ 在 $[.5495,.5625]$ 中均匀取；$\pi\in[\max(111/256,q-.0625),.5]$，$\eta=q-\pi$；再要求满足 329 的条件 (1) 与 (3)。这个区域非常薄：$t+u+w\le q+.00021$ 迫使五枚小素数几乎相等。

| 种子 | 样本 | 现有判据盖住 |
|---:|---:|---:|
| 7 | 20000 | .0725 |
| 8 | 20000 | .0728 |

典型的未盖点是：五枚素数在 $.145$–$.155$，$w\approx.257$，$\pi\approx.499$，$\eta\approx.061$。子积大约是 $.30,\ .45,\ .557,\ .60$，加上 $w$ 后是 $.407,\ .707$ 等。以 $\nu\approx.557$（两枚加 $w$）、$j=1$ 为例：
* 对角要求 $\tau>2f_0+\nu+q+\rho-1\approx.295$；
* 谱项要求 $\tau<.23$；
* 两者冲突约 .065。

若取 $\nu\approx.60$（四枚小素数）、$j=e$，内列素数只有 $\approx.15$，对角差 .05。只有 $\nu$ 落在 $(\pi,\pi+.01)$ 这样的子积才合适，而格点上恰好没有。

## 3. 近失量

对每个核点，在所有子积、内列素数、$j\in\{1,e\}$、$\tau\in\{\sigma,\sigma+\rho\}$ 以及 A、B 两种判据上，取使该点被盖住所需的最小放宽。混合项与 B 的其余条件不放宽。分三种口径：只放宽谱项、只放宽对角、两者同量放宽。

| | $\mathcal H_4$ 种子 5 | $\mathcal H_4$ 种子 6 | $\mathcal V_6$ 种子 7 | $\mathcal V_6$ 种子 8 |
|---|---:|---:|---:|---:|
| 同量放宽：中位数 | .0126 | .0139 | .0140 | .0139 |
| 同量放宽：最大 | .0630 | .0643 | .0379 | .0379 |
| 同量放宽 .01 可盖 | .420 | .397 | .290 | .285 |
| 同量放宽 .02 可盖 | .677 | .623 | .801 | .807 |
| 只放宽对角：中位数 | .0195 | .0215 | .0547 | .0549 |
| 只放宽对角 .02 可盖 | .511 | .478 | .365 | .360 |
| 只放宽谱项：中位数 | .0623 | .0661 | .1251 | .1251 |

$\mathcal H_4$ 核上有少数点只放宽对角无论如何都盖不住，即谱项本身已经为正。从表上看，$\mathcal H_4$ 主要卡在对角；$\mathcal V_6$ 两边都差，谱项差得更多。这就是第 4 节先改对角的原因。

## 4. $j=e$ 时保留指定类

### 4.1 只放宽与 $A$ 有关的部分

写 $f=f_Af'$，其中 $f_A\mid A^\infty$，$(f',A)=1$。因 $t\mid A$，$(f',f_At)=1$，所以条件 $s\equiv c_0\bar d\ (\mathrm{mod}\ ft)$ 等于模 $f'$ 与模 $f_At$ 的两个条件同时成立。模 $f_At$ 的那部分按 009 的做法放宽成全部类之和，模 $f'$ 的那部分保留。然后把外列放宽为
$$
w_1(c/C)\,w_2(d/D)\,\mathbf 1_{(c,d)=1}\,\mathbf 1_{(cd,f')=1}.
$$
这一步只用了正性。原项满足 $(c_0,ds)=1$；又 $c_0-ds=lf$，所以 $(c_0d,f)=1$。因此新权不小于原来的指示函数。要控制的量变为
$$
\mathcal W^{\rm keep}=\sum_{f\asymp G}\ \sum_{\beta\bmod f_At}\ \sum_{c,d}w_1w_2\Big|\sum_{\substack{s\equiv c\bar d\ (f'),\ s\equiv\beta\ (f_At)\\(s,c)=1}}\ \sum_h\lambda_{s,h}\,\mathrm e_c\!\big(Afh\,\overline{ds}\big)\Big|^2,
$$
目标仍是 009 式 (5) 的 $\mathcal W^{\rm keep}/\mathcal D\ll A^{-\epsilon_1}$，$\mathcal D=D^2T^3/G$。理由是 Cauchy 之后原来的链 $\sum_{\rm 外}|\cdot|^2\le\mathcal W$ 只是少走了一步。

### 4.2 对角

固定 $(f,c,d)$ 后，满足 $s\equiv c\bar d\ (f')$ 的 $s\asymp S$ 至多 $1+S/f'$ 个，把 $\beta$ 合起来也是如此。用
$$
\sum_{f\le G}f_A\ \le\ G\cdot\#\{a\le G:\ a\mid A^\infty\}\ \ll\ G\,A^{o(1)},
$$
得到 $k=0$ 的项（含 009 式 (6) 中 $y_1\neq y_2$ 的部分，此时 $(s_1,s_2)=1$）至多
$$
A^{o(1)+\xi'}\,CDTH,
\qquad\text{相对}\ \mathcal D\ \text{为}\quad A^{o(1)+\xi'}\,\frac{GH}{T}\le A^{o(1)+\xi'}\frac{FH}{T}.
$$
这里 $\xi'$ 是 $t$ 的截断指数，可以任意小。这里用了 $S\ge G$：判据有用时 $\nu<.6068$（见第 4.9 节），而 $q>.529$，故 $f_0<.078<.1336\le\sigma$。

### 4.3 在 $d$ 上补全

展开平方。位置是 $(f,\beta,s_1,s_2)$，满足 $s_1\equiv s_2\ (ft)$。记 $z=s_1s_2$，$k=h_1s_2-h_2s_1\neq0$。固定位置和 $c$，$d$ 的和跑过 $d\equiv x_0:=c\bar s_1\ (\mathrm{mod}\ f')$，$(d,c)=1$。因 $(c,f')=1$，对模 $cf'$ 用 Poisson：
$$
\sum_{d\equiv x_0\,(f')}w_2(d/D)\,\mathrm e_c\!\big(Afk\,\overline{dz}\big)
=\frac D{cf'}\sum_{j}\widehat w_2\!\Big(\frac{jD}{cf'}\Big)\,\mathrm e_{f'}\!\big(j\,\bar c\,x_0\big)\,S\big(j\,\overline{f'},\,Afk\bar z;\,c\big).
$$
这里用了 $1/(cf')\equiv\overline{f'}/c+\bar c/f'\pmod 1$。化简两处：
* $\bar c\,x_0=\bar s_1$，与 $c$ 无关。
* 由 $S(a\bar t,bt;c)=S(a,b;c)$，取 $t=f'$ 得 $S(j\overline{f'},Afk\bar z;c)=S(j,\,Af_Ak\bar z;\,c)$。

所以
$$
\boxed{\ \frac D{cf'}\sum_j\widehat w_2\!\Big(\frac{jD}{cf'}\Big)\,\mathrm e_{f'}(j\bar s_1)\,S\big(Af_Ak\bar z,\ j;\ c\big).\ }
$$
与 009 比较有三点：
* 大指标由 $fk$ 变为 $f_Ak$；
* 对偶长度 $J_0\le cf'/D\cdot A^{\varepsilon}\le f'T A^\varepsilon$，是原来的 $f'$ 倍；
* 系数前多了 $1/f'$，并带扭曲 $\mathrm e_{f'}(j\bar s_1)$，只依赖位置。

### 4.4 $j=0$

$S(Af_Ak\bar z,0;c)$ 是 Ramanujan 和。合计 $c$ 后每个位置至多 $A^{o(1)}D/f'$，位置数约 $S^2H^2$。对 $f$ 求和时 $1/f'=f_A/f$，再用第 4.2 节的 $\sum f_A$。相对费用为 $A^{o(1)}H^2/(DT)$，比 009 的 $GH^2/(D_0T)$ 还小。

### 4.5 $j\neq0$

用 Möbius 展开 $\mathbf 1_{(c,f')=1}=\sum_{g\mid(c,f')}\mu(g)$，写 $c=gc_1$。在 001 式 (1) 中取
$$
r=z,\qquad s_*=g,\qquad q_*=gz .
$$
所需条件都成立：$(g,z)=1$ 因 $s_i$ 模 $f'$ 可逆；$(q_*,A)=1$ 因 $(f',A)=1$ 且 $s_i\nmid A$；$(c_1,z)=1$ 因内列有 $(s,c)=1$。长列 $\beta$ 是固定位置下按频率 $f_A|k|$ 合并的列，长度 $f_AK$。短列 $\alpha_m=\mathrm e_{f'}(\pm m\bar s_1)$ 乘光滑分离后的帽，$|\alpha_m|\le1$。$\widehat w_2,w_1$ 与 $1/c$ 按 009 第 4 节和 277 第 6 节分离。

尺度变量
$$
Z\asymp\frac{\sqrt{A\,f_AK\,J_0}}{TC}\le\frac{\sqrt{A\,f\,K_0\,T}}{TC}\ll L^2,
$$
与 009 的上界相同（$f_Af'=f$）。对二进的 $J_0\le f'TA^\varepsilon$，001 式 (1) 给出每个位置
$$
\frac D{f'}\sqrt z\,(1+Z+Z^{-2\vartheta})\sqrt{J_0}\,\|\beta\|_2\,A^{\vartheta/2}\Big(1+\frac{\sqrt A}{gz}\Big)^{1/4}\Big(1+\frac{J_0^2}{gz}\Big)^{1/4}\Big(1+\frac{f_AK}{gz}\Big)^{1/2}.
$$
以 $z\asymp T^2$ 代入，在 $J_0=f'T$ 处有
$$
\sqrt{J_0}\,(1+J_0^2/z)^{1/4}\asymp\sqrt{f'T}\cdot\sqrt{f'}=f'\sqrt T .
$$
它恰好抵消前面的 $1/f'$。所以每个位置的界与 009 第 4 节相同，为 $D\,T^{3/2}\,\mathfrak L(T)(1+Z+Z^{-2\vartheta})\|\beta\|_2$。

再看较小的 $J_0$。当 $J_0\le T$ 时，因子 $\sqrt{J_0}\,Z^{-2\vartheta}$ 关于 $J_0$ 递增，因为 $\vartheta<1/2$；当 $T<J_0\le f'T$ 时，$J_0T^{-1/2}Z^{-2\vartheta}$ 也递增。所以二进求和由顶端控制，$Z^{-2\vartheta}$ 仍给出 009 的 $(F/G)^\vartheta(K_0/K)^\vartheta$。

接着对位置求和。位置集合与 009 相同：每对 $(s_1,s_2)$ 恰属于一个 $\beta$。009 式 (7) 的证明逐对合并频率，用的是 004 式 (8) 的格点计数，与频率写成 $f|k|$ 还是 $f_A|k|$ 无关，所以原样成立。对 $g\mid f'$ 求和只损失 $A^{o(1)}$。结论：非零谱项的相对费用仍是 009 式 (8)，
$$
A^{o(1)}\,\mathfrak L(T)\,\frac{FH\sqrt T}{D},\qquad \mathfrak L(T)=A^{\vartheta/2}(1+\sqrt A/T^2)^{1/4}.
$$

### 4.6 $s_1=s_2$ 的位置

009 式 (7) 之后需要两条：$G\sqrt H\ll S$ 与 $G(TH)^\vartheta\ll S$。009 是从 $F^2H\ll T$ 推出它们的；现在只有 $FH\ll T$，所以直接列为条件：
$$
f_0+h/2<\sigma,\qquad f_0+\vartheta(\sigma+h)<\sigma,\qquad h=\nu+q-1 .
$$
第一条由新的对角条件推出。第二条在 $\mathcal H_4$ 核上的抽样中加或不加，盖住的点数都一样。

### 4.7 混合项和第一次平方

这两部分不变。009 第 2 节与外列的余类无关。

### 4.8 为什么 011 的第二支不能用

011 第 3 节把 $\mathfrak L(T)$ 换成 $\mathfrak L_{\min}(T)$，其中第二项 $A^{\vartheta/3}(1+\sqrt A/T^2)^{1/3}$ 来自 011 式 (1)。那是对层 $q\asymp Q$ 取平均的光滑短和二阶矩，用 010 式 (16) 的六阶矩证明。它要求 $j$ 列是 $\sum_jF(j/J_0)R_{g,\mathfrak b_z}(j)$ 的形式，并且 $F$ 在全部位置上相同（011 第 3 节第一项）。

现在 $j$ 列带着 $\mathrm e_{f'}(j\bar s_1)$，$f'\asymp G$，$\bar s_1$ 随位置变。若把加性特征展开成模 $f'$ 的乘性特征，得到导子约 $G^2T^2$ 的扭曲 $L$ 函数，库里没有相应的六阶矩。所以保留类时只能用 001 那一支。当 $\sigma\ge1/4$ 时，两支相差 $7/128-7/192=7/384\approx.0182$。这正是收益小的原因。

### 4.9 判据 $\mathrm A_{\rm keep}$

$j=e$，$f_0=\nu-q\ge.0001$，以下各量都要有固定负余量：
$$
\begin{gathered}
\tfrac32\nu-1,\qquad 2\nu-1-\sigma,\qquad \nu+\tfrac32\sigma-1+\tfrac7{128}+\tfrac12(\tfrac14-\sigma)_+,\\
f_0+\vartheta(\sigma+\nu+q-1)-\sigma .
\end{gathered}
$$
与 012 式 (3) 在 $j=e$ 时相比，对角少了 $f_0$，谱项少了 011 的那一支。前三条合起来，内列素数须满足
$$
2\nu-1<\sigma<\sigma_{\max}(\nu),\qquad
\sigma_{\max}(\nu)=\begin{cases}(.9453-\nu)/1.5,&\nu\le.5703,\\ .8203-\nu,&\nu>.5703,\end{cases}
$$
其中 $.9453$ 是 $1-7/128$ 的近似值，$.8203$ 是 $1-7/128-1/8$ 的近似值。所以窗口非空当且仅当 $\nu<.6068$。

## 5. $E>1$：把 $r_2$ 放进层（待核）

取 $j=1$，$\iota=1$。内标签是 $\gamma=(s,r_1)$，$T=SE$；外列是 $(f,c_0,d,r_2)$。指定类仍是 $s\equiv c_0\bar d\ (\delta ft)$。照第 4.3 节在 $d$ 上补全后，扭曲变为
$$
\mathrm e_{f'}\big(j\,\overline{r_2s_1}\big),
$$
它依赖 $r_2$，而 $r_2$ 是模 $c=c_0r_2$ 的一部分。所以不再把 $c_0,r_2$ 合并，而是把 $r_2$ 当作位置变量，在 001 式 (1) 中取 $s_*=r_2$，层为 $q_*\asymp T^2E$。

此时 $J_0\asymp GT$，$(1+J_0^2/q_*)^{1/4}\asymp(1+G^2/E)^{1/4}$，再对 $r_2$ 求和（约 $E$ 个）。与 009 第 4 节相比，非零谱项多一个因子
$$
E\,G^{-1/2}\,(1+G^2/E)^{1/4}\cdot\Big(\frac{1+\sqrt A/(T^2E)}{1+\sqrt A/T^2}\Big)^{1/4}.
$$
把 009 式 (8) 中 $G$ 的幂一起看，对 $G\le F$ 取最坏情形，谱指数改为
$$
\nu+\rho+\tfrac32\tau-1+\tfrac7{128}+\tfrac14(\tfrac12-2\tau-\rho)_++\max(\tfrac34\rho,\ \rho-\tfrac12f_0),\qquad\tau=\sigma+\rho ;
$$
对角指数则为 $f_0+\nu+q+\rho-1-\tau$。

尚未核的三处：
* $r_2$ 与 $f$ 有公因子时，模 $f$ 中与 $r_2$ 共素数的部分照第 4.1 节放宽；按 $\sum_f(f,r_2^\infty)$ 的平均，代价应为 $A^{o(1)}$，但没有写细；
* $\delta>1$ 的块；
* 001 式 (1) 取 $s_*=r_2$ 时，Atkin–Lehner 尖点的选取与 001 第 2 节一致。

$\iota=0$ 不行。那时 $r_1$ 在外列，已并入 $d'=dr_1$，指定类是关于 $d$ 而不是 $d'$ 的条件。若把 $r_1,r_2$ 都放进层，至少要多付约 $E^{3/2}$。

## 6. 覆盖

均匀抽样 $\mathcal H_4$ 开区域，先按 075 的全部路线（含长变量路线 L）筛出剩余核，再试本条的判据。

| | 种子 5 | 种子 6 |
|---|---:|---:|
| 样本 / 核点 | 40000 / 942 | 40000 / 974 |
| $\mathrm A_{\rm keep}$（$j=e$，§4） | 40（.0425） | 50（.0513） |
| 加上 §5 | 68（.0722） | 90（.0924） |
| 假如 011 第二支可用（目前不可用） | 199（.2113） | 189（.194） |

$\mathcal H_4$ 开区域的剩余份额：
* 原为 .0236 / .0244；
* 用 §4 后约为 .0226 / .0231；
* 再加 §5 约为 .0219 / .0221。

$\mathcal V_6$ 薄片：在 18550 个未盖点上，本条的两个判据都是 0。

另有一个未推导的草算：若 301 路线（判据 B）也能保留指定类，即去掉其中的 $2f+h-\sigma$ 一条，在 $j=e$ 时可再盖约 .09 的核。我没有读 301 的推导，不作结论。

### 6.1 补充：长变量路线的修正项，以及 333 的判据

1. **长变量路线 L 的修正项。** 075 的路线 L 失败，是因为最长素数按 Buchstab 展开后，两素数修正项中的五素数格没有判据。把 $\mathrm A_{\rm keep}$（连同第 5 节变体）也用于这些修正格，两组种子分别再多盖 22 个和 15 个核点。
2. **333 的判据。** [333](../codex/333-the-middle-pair-with-one-congruence.md) 式 (3)–(4) 写成了 $(\nu,\sigma,q,\alpha)$ 的线性不等式，其中 $u$ 恰为两枚素数，$be$ 整模在外列，辅助素数 $a=A^\alpha$。我对每一对素数、两种 $s$ 的取法，在 $[\max(.0002,2\nu+3\sigma-2+.0001),\ \nu-q-.001]$ 上搜索 $\alpha$，各条件取固定负余量 $10^{-4}$。结果只盖住 10 个和 7 个核点。原因是该判据要求 $\sigma-h\in[.4\sigma,.6\sigma]$ 且 $\sigma>(1+f)/4$，即内列素数约为 $.27$–$.29$，核里少有这样的对。

   照 [318](../codex/318-removing-the-upper-six-prime-range.md) 第 2 节的形状（$s$ 为两枚素数，$d$ 为第三枚，317 式 (1) 的范围，再加 $\nu+1.5\sigma\le1$），只盖住 2 个和 3 个。
3. **合计。** 保留类（含第 5 节）、修正项中的保留类、333 判据三者之并，盖住 100/942（.1062）和 112/974（.115）。$\mathcal H_4$ 开区域的剩余约为 .021 / .0216。

**与 333 的关系。** 333 第 2 节的短列 $a_j=W(j/J)\,\mathrm e_a(\epsilon_0 j\bar s)$，与第 4.3 节的扭曲是同一种现象，只是模数换成了辅助素数 $a$。[317](../codex/317-the-paired-column.md) 在长短两列都保留 $s\equiv t\ (a)$，因此在谱项上反而多省 $\sqrt a$。但 333 式 (7) 的 $C_*$ 含 $a^{17/4+\theta}$，所以只能取 $\alpha\lesssim.011$。若要把这一机制用到 $f'\asymp G$（$\log_AG$ 可到 .08），就得去掉这些 $a$ 的幂次损失。这是比第 7 节第 2 项更具体的一个方向。

## 7. 下一步

1. 请 astra 复核第 4.3–4.5 节，特别是 001 式 (1) 用于扭曲短列 $\alpha_m=\mathrm e_{f'}(\pm m\bar s_1)$，以及 $(c,f')$ 的 Möbius 展开。若无误，$\mathrm A_{\rm keep}$ 可以直接并入 012 式 (3)，作为 $j=e$ 时的另一条判据。
2. 谱的目标：对 $f\asymp G$、随位置变化的 $a$，证明带 $\mathrm e(ja/f)$ 的 011 式 (1)。哪怕只对 $a$ 平均，也能把核的覆盖从 .05 提到约 .2。
3. $\mathcal V_6$ 需要别的想法。谱的差距约 .125，只改对角也要约 .055。子积格点的空隙是结构性的。若对 $w\approx.257$ 作 Buchstab 展开，会出现小于 $A^{.1336}$ 的素数（仍大于 009 所需的 $A^{.126}$），需要另外安排这些项的来源。也可以考虑 329 之外的权。

## 8. 复现

在 `collab/claude/scripts` 下运行：
```
python3 -B c076_keep.py h4 5 40000
python3 -B c076_keep.py h4 6 40000
python3 -B c076_keep.py v6 7 20000
python3 -B c076_keep.py v6 8 20000
```
每条在几秒内完成。脚本依赖同目录的 `c075_h4core.py`。
