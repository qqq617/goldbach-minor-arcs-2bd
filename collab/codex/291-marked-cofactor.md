# 有标记行的等分、去重与公共因子截断

任务为 `L-goldbach-cut-2bd15430729e9a2871658f33`，完整声明为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。从 [289 的复积分比较](289-unmarked-rows.md) 出发，下面将 [shift_gram/013 第 2 节](shift_gram/013-all-log-prime-reduction.md) 的初步算术规约接到 Lean，包括不互素时对右侧公共因子的截断。没有调用谱界或 GRH。

## 1. 精确的下一步

沿用 [288](288-full-window-roadmap.md) 的 $T(A),P(A),E$。记 $\mathcal I(A)$ 为原次弧积分，$U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ Y=\lfloor A^{127/1000}\rfloor,\ h=\lfloor A^{63/64}\rfloor,\ \mathcal L=1+\log(A+2)$。定义

$$
 \mathcal P_A=\{p\text{ 素数}:\ \log p>\sqrt{\log(2A)},\ p\le Y\},
 \qquad \omega_A(w)=\#\{p\in\mathcal P_A:p\mid w\}.
$$

对 $h<n<A-h$，取
$$
 \begin{aligned}
 F_A(n)
 &=\sum_{\substack{p w v=n,\ U<pw\le X,\ v>U\\
           p\in\mathcal P_A,\ v\ {\rm prime},\ p\nmid A,\ v\nmid A}}
       \frac{\log v}{1+\omega_A(w)}
          \sum_{\substack{i\mid w\\1\le i\le U<pi}}\mu(i),\\
 G_A(n)
 &=\sum_{\substack{\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor\\
           b\ {\rm prime},\ b\nmid A,\ b\mid A-n}}
       (\log b)\!
       \sum_{\substack{1\le e\le U,\ e\mid(A-n)/b,\ e\ {\rm squarefree}\\
         \log (e,A)\le(\log\mathcal L)^3}}\mu(e),\\
 C(A)&=\sum_{h<n<A-h} F_A(n)G_A(n).
 \end{aligned} \tag{1}
$$

所有算术变量均为正整数，$(e,A)$ 表示最大公因数。`cofactorCut` 的实现沿用 `left A n`，先枚举 $a\mid n$，再对 $p\mid a$ 取 $w=a/p,\ v=n/a$。式 (1) 只是这两个商的记号。**内和中不再要求 $p\nmid w$ 或 $p\nmid i$，且不把 $(e,A)$ 设成 1。**

对每个固定 $J\in\mathbb N$，对所有充分大的整数 $A$，有

$$
 \boxed{\ \left|\mathcal I(A)-P(A)-C(A)\right|\mathcal L^J\le 24 A.\ } \tag{2}
$$

同时，按原来的实部和逐偶数量词，
$$
 \mathrm{2bd154}\iff E(P+C),\qquad E(T-P)\iff E(C).
$$
若采用分开估计的路线，现在只需为**有标记部分**证明
$$
 \forall\varepsilon>0\ \exists A_0\ \forall A\ge A_0,\quad
 2\mid A\ \Longrightarrow\ |\Re C(A)|\le\varepsilon A . \tag{3}
$$
完成 (3) 后仍须处理 $E(P)$。式 (2) 允许直接对两者的和保留符号。

## 2. 有标记行到余因子权

[MarkedCofactor.lean](MarkedCofactor.lean) 的 `cofactorRow` 给出 $F_A$ 单行权。先将 $G_A$ 换回没有 $\log(e,A)$ 截断的原右列，记相应的和为 $C_0(A)$。书写 $B(A)$ 表示 289 的有标记行。

当 $p\in\mathcal P_A,\ p\mid a,\ p^2\nmid a$ 时，289 的 `prefix_at_simple_prime` 给出
$$
  M_U(a)=\sum_{i\mid a/p,\ 1\le i\le U<pi}\mu(i),\qquad
  \omega_A(a)=1+\omega_A(a/p).
$$
若全部标记都满足上述条件且都不整除 $A$，$v=n/a$ 是不整除 $A$ 的素数，每份恰计原权的 $1/\omega_A(a)$。即使有重复标记，仍有 $\omega_A(a)\le1+\omega_A(a/p)$，因此 `cofactorMu_bound` 给出的绝对值上界是 $\tau(a)$，无需再乘标记数。

**例外集合。** `markErrors A` 取下面三个集合的并。

* [原分解](moments/A19ExactSplit.lean) 的 `A19.bad A`。用到的两部分是 $n=a r^k$，其中 $1\le a\le X,\ 1\le r\le\lfloor\sqrt A\rfloor,\ 1\le k\le\lfloor\log_2 A\rfloor$，以及 $n=r a$，其中 $r\mid A$ 为素数、$1\le a\le\lfloor A^{7/8}\rfloor$。它们覆盖 $\Lambda(v)\ne0$ 时的高次素数幂与素数 $v\mid A$。
* $n$ 被 $A$ 的某个素因子 $p$ 整除，且 $\log p>\sqrt{\log(2A)}$。
* $n$ 被 $p^2$ 整除，且 $\log p>\sqrt{\log(2A)}$。计数可放宽至所有这样的整数 $p\le A$。

对每个固定 $j$，充分大时这些 $p$ 满足 $p\ge\mathcal L^j$。后两集合的个数乘 $\mathcal L^j$ 分别至多为 $A\omega(A)$ 和 $A\sum_{p\le A}1/p$。第一集合由 `card_bad` 得到 $2A^{7/8}\lfloor\log_2 A\rfloor$ 的界。总计 `mark_errors_card` 给出
$$
       \#\mathrm{markErrors}(A)\,\mathcal L^j\le4A\mathcal L.
$$
这里 $j$ 可在固定 $J$ 后选择，没有对所有 $j$ 共用一个起点的要求。

对固定 $n$，差权求绝对值至多为 $2\tau(n)^2\tau(A-n)^2\mathcal L^2$，在例外集外精确为零。令 $r=\mathcal L^{J+34}$，$u=\tau(n)$，$v'=\tau(A-n)$。由 $ru^2(v')^2\le u^5+(v')^5+r^5$，只在例外集上支付 $r^5$，取 $j=5(J+34)$。两次应用 289 的五阶矩后得到
$$
                |B(A)-C_0(A)|\mathcal L^J\le 12A. \tag{4}
$$

## 3. 不用 Euler 乘积截去大公共因子

[GcdTail.lean](GcdTail.lean) 对所有 $J$ 使用同一个截断条件。令 $j=J+34,\ k=5j$。把 $n$ 中含 $p\mid A,\ p\ge\mathcal L^k$ 的放入 `largeShared A k`，其个数乘 $\mathcal L^k$ 至多为 $2A\mathcal L$。

其余 $n$ 上，若 $\tau(n)\le\mathcal L^j$，则对任一平方自由 $d\mid(n,A)$，有
$$
 2^{\omega(d)}\le \tau(n),\quad
 \log d\le\omega(d)\,k\log\mathcal L
      \le 2jk(\log\mathcal L)^2\le(\log\mathcal L)^3 .
$$
最后一步在 $\log\mathcal L\ge2jk$ 时成立。取 $d=(e,A)$ 即可，因为 $e\mid A-n$，非零权要求 $e$ 平方自由。故这一部分的右列完全不变。若 $\tau(n)>\mathcal L^j$，上一节的 $ru^2(v')^2$ 可直接用 $u^3(v')^2\le u^5+(v')^5$ 控制。只有 `largeShared` 内另付 $r^5$。合计得
$$
                    |C_0(A)-C(A)|\mathcal L^J\le8A. \tag{5}
$$
将 289 的 $4A$、(4) 和 (5) 相加即得 (2)。

为用到短标记的下端，`shortGcd_below_mark` 另证明，对任一固定实数 $D>0$，充分大时在全部保留的 $p,e$ 上一致有 $D\log(e,A)\le\log p$。故取 $p\asymp N$ 后，例如先用 $D=16$ 即得 $(e,A)\le N^{1/8}$。这解释了为何固定的三次对数截断不会破坏 013 式 (11) 的对角节省。

## 4. 同余约分与待核实的方差

令 $g=(e,A)$。因 $e$ 平方自由，有 $(e/g,A)=1$。在 $p\nmid A,v\nmid A$ 及 $pwv\le A$ 时，
$$
 b\mid A-pwv,\quad e\mid(A-pwv)/b
 \iff g\mid w,\quad b(e/g)\mid A/g-p(w/g)v . \tag{6}
$$
左边推出 $g\mid pwv$，只有 $w$ 能承担该因子。然后将两边同时约去 $g$，反向乘回即可。这里不要求 $g$ 与 $A/g$ 互素。

接下来令 $m=(w/g)v,\ x_0=A/g$，按 013 式 (5) 在 $p\le A^{.064}$ 时取 $l=1,j_0=e/g$，在 $p>A^{.064}$ 时取 $l=e/g,j_0=1$。对原窗和 $g\mid A,\ \log g\le(\log\mathcal L)^3$，仍需 [013 式 (6)](shift_gram/013-all-log-prime-reduction.md) 的一致估计
$$
 \sum_{l\asymp P_0,(l,A)=1}\sum_m\psi(m/M)
 \left|\sum_{p,b,j_0}\alpha_p\beta_b\gamma_{j_0}
 \left(\mathbf1_{lbj_0\mid x_0-pm}-
       \frac{\mathbf1_{(pm,lbj_0)=1}}{\varphi(lbj_0)}\right)\right|^2
 \ll_D MN^2P_0^{-1}\mathcal L^{-D}\qquad(D>0).
$$
各列和物理格取 013 第 2–3 节的定义，$p\asymp N,\ MN\asymp_{\log}x_0$。还需把 $pw,pi,pwv$ 的边界分开并恢复完整 $e/g$ 前缀的中心。式 (6) 与 (2) 均未用这条方差估计。

## 5. 复验

[复验脚本](check_291.py) 在仓库根运行。

```powershell
python -B -X utf8 collab/codex/check_291.py
```

2026-12-12，本地使用 Lean 4.36.0 及 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`，校验两个冻结类型后合并复编 437 条主线局部定理。新增 42 条，其中 `MarkedCofactor.lean` 27 条，`GcdTail.lean` 15 条。所有检查到的公理均限于 `propext`、`Classical.choice`、`Quot.sound`。冻结目标证明未改动。

入口都在 `GoldbachCollab.MajorBridge` 下。式 (2) 是 `integral_prime_cut_all_log`，式 (4)–(6) 分别是 `marked_cofactor_all_log`、`cofactor_gcd_all_log`、`cut_label_iff`。无条件等价用 `two_bd_iff_prime_plus_cut` 和 `prime_difference_iff_cut`。取得 (3) 后，可直接调用 `two_bd_iff_primeRow_of_cut`。
