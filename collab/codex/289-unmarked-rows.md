# 从原积分到有标记行与素数行 · 2026-12-12

任务为 `L-goldbach-cut-2bd15430729e9a2871658f33`，冻结声明为 `Conjectures.Cuts.Task2bd15430729e9a2871658f33`。沿用 [288 第 2 节](288-full-window-roadmap.md) 的 $T,P,\mathcal D_A,E$ 及全部取整。下面把 [shift_gram/013](shift_gram/013-all-log-prime-reduction.md) 的算术部分直接接到原积分。只需要原窗及 $R_1=R_2=U$，不声称已形式化任意变动端点。

## 1. 已接通的定理与待证估计

记 $L_0=\log(2A)$，$\mathcal L=1+\log(A+2)$，$Y=\lfloor A^{127/1000}\rfloor$，$\mathcal I$ 为原复次弧积分。令

$$
 \mathcal P_A=\{p\text{ 素数}:\sqrt{L_0}<\log p,\ p\le Y\},\qquad
 B(A)=\sum_{\substack{\mathcal D_A\\ \exists p\in\mathcal P_A,\ p\mid a}}
 M_U(a)\Lambda(v)(\log b)M_U(c).
$$

每个原标签只计一次。对每个 $J\in\mathbb N$，对全部充分大的整数 $A$，有

$$
 \boxed{\quad |\mathcal I(A)-P(A)-B(A)|\,\mathcal L^J\le 4A.\quad} \tag{1}
$$

[UnmarkedRows.lean](UnmarkedRows.lean) 在 `GoldbachCollab.MajorBridge` 下给出以下结论。定理中 `receiptStatement` 取冻结任务的原类型。

| Lean 定理 | 可直接使用的结论 |
|---|---|
| `integral_prime_marked_all_log` | 式 (1)，左边取复数范数 |
| `two_bd_iff_prime_plus_marked` | $\mathrm{2bd154}\iff E(P+B)$，可保留两项之间的抵消 |
| `prime_difference_iff_marked` | $E(T-P)\iff E(B)$ |
| `two_bd_iff_primeRow_of_marked` | 给出 $E(B)$ 后有 $\mathrm{2bd154}\iff E(P)$ |
| `prefix_at_prime`，`prefix_at_simple_prime` | 第 3 节的精确前缀恒等式 |

因此若走分开估计的路线，第一项待证输入已精确缩为

$$
 \forall\varepsilon>0\ \exists A_0\ \forall A\ge A_0,\quad
  2\mid A\ \Longrightarrow\ |\Re B(A)|\le\varepsilon A . \tag{2}
$$

013 式 (2) 第一行在原端点的书面推导比 (2) 强。该解析输入尚未接入 Lean。即使完成 (2)，仍须证明同样量词下的 $E(P)$。第 [290 篇](290-centered-prime-windows.md) 只涉及对 $P$ 进一步变换后出现的局部和。

## 2. 无标记部分的直接证明

写 $n=av$，$h=\lfloor A^{63/64}\rfloor$。只看 $P^-(a)\le Y$ 且 $a$ 没有标记素因子的行，合计为 $R(A)$。关键在于非零前缀迫使 $\tau(n)$ 很大。

1. 令 $g=(a,Y!)$。因 $P^-(a)\le Y$，有 $g>1$。每个 $d\le U$ 都整除 $Y!$，故 $M_U(a)=M_U(g)$。若它非零，用 $\sum_{d\mid g}\mu(d)=0$ 可知有平方自由 $d\mid g$ 满足 $d>U$。这是 `large_squarefree_witness`。$Y!$ 只在存在性证明中出现，无需计算。
2. 对 $p\mid d$ 有 $p\le Y$，故 $\log p\le\sqrt{L_0}$。令 $k=\omega(d)$，$A\ge2$。有 $L_0\le 2\log A<32\log d\le32k\sqrt{L_0}$，且 $2^k\le\tau(d)\le\tau(n)$。于是
   $$
   \mathcal L\le4L_0\le4096 k^2\le16384(\log\tau(n))^2 .
   $$
   对任一固定 $j$，取 $s=2(j+1)$，用 $(\log t)^s\le s!\,t$（$t\ge1$）得到 $\mathcal L^{j+1}\le16384^{j+1}s!\tau(n)$。当 $\mathcal L$ 超过这个固定常数时，$\tau(n)\ge\mathcal L^j$，对全部非零行一致。
3. 在固定 $n$ 上分别对 $a\mid n$ 和 $b\mid A-n$ 求绝对值，左、右两列至多为 $\tau(n)^2\mathcal L$ 和 $\tau(A-n)^2\mathcal L$。两列乘积若非零，取 $j=J+34$。乘上 $\mathcal L^{J+32}$ 后至多为
   $$
   \tau(n)^3\tau(A-n)^2\le\tau(n)^5+\tau(A-n)^5 .
   $$
   在 $h<n<A-h$ 上，$n$ 和 $A-n$ 各自单射到 $[1,A]$。两次使用已证的 `tau_fifth`，再除去 $\mathcal L^{32}$，即 `unmarked_all_log` 的 $|R(A)|\mathcal L^J\le2A$。
4. [原算术分解](moments/A19ExactSplit.lean) 的 `exceptional_finite` 给出 $P^-(a)>Y$ 时的例外上界。由 `power_log_any` 得到 `exceptional_all_log`，这一项乘 $\mathcal L^J$ 后至多为 $A$。[积分比较](major_bridge/LogRows.lean) 的 `pointwise_comparison_log` 再花 $A$。精确等式为 $T=P+B+R+\mathrm{exceptional}$，合并即得 (1)。

## 3. 标记素数可以重复出现

对素数 $p$ 及 $w\in\mathbb N$，精确地有

$$
 M_U(pw)=\sum_{\substack{i\mid w,\ 1\le i\le U<pi\\p\nmid i}}\mu(i). \tag{3}
$$

将 $pw$ 的除数按是否被 $p$ 整除分开，$p^2$ 的倍数对 Möbius 和贡献为零。余下的 $pi$ 与 $i$ 配对，$\mu(pi)=-\mu(i)$，只留下 $pi>U$ 的项。$p\nmid w$ 时自动可删 $p\nmid i$。例如 $p=w=2,\ U=2$ 时，原前缀为零，若直接删掉 $p\nmid i$ 则右边错成 $-1$。

还需区分等分权与前缀。若按所有不同的标记素数均分一行，分母总是 $\omega_{\mathcal P_A}(pw)$。它等于 $\omega_{\mathcal P_A}(w)+\mathbf1_{p\nmid w}$，其中 $p\in\mathcal P_A$。013 先删 $p^2\mid n$ 再用 $1+\omega_{\mathcal P_A}(w)$ 的顺序正确。式 (3) 本身不要求这次删行。

## 4. 对 013 的书面复核与后续接口

以下计算没有计入 Lean 定理数量。按 [Pascadi 第 3 节](https://arxiv.org/html/2404.04239#S3) 对照，跨尖点公式是引理 B 式 (3.12)，固定指标和大筛分别见引理 G、H。在 [v1](https://arxiv.org/html/2404.04239v1#S3) 中对应编号为 (3.11)、H、I。实际模数为 $s\sqrt r\,c$，经典和为 $S(An\bar r,\pm m;sc)$。故固定指标在 $\infty$ 侧。对 $q=rs,(r,s)=1$，两尖点的 $\mu(\mathfrak a)=1/q$。引理 G 中的 $(j,q)^{1/2}$ 不能略去。

* **坏素因子。** [moments/001 式 (5)–(6)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 写短指标为 $ht$，其中 $h\mid q^\infty,(t,q)=1$。只对 $(a_0,q)=1$ 使用 Hecke 关系。于是 $(ha_0,q)^{1/2}\sqrt{ha_0}\le h\sqrt{a_0}$。另一列平方后实际指标至多 $D^2/h$，补偿因子为 $(D/h)\sqrt h\le D$。核对这一点只能说明所用二阶界与损失相容。完整的两尖点变换、连续谱和谱高截断仍依赖该篇证明。
* **短标记。** 013 式 (5) 的 $p\le A^{.064}$ 分支取 $P_0=1,T=NF$，$T\ll A^{.1265}$。因 $N\gg\exp(\sqrt{L_0})$，截断后的 $g\le\exp(C(\log L_0)^2)$ 最终小于 $N^{1/8}$。式 (11) 的 $N^{.001}gP_0/N$ 可省每个固定对数幂。另一分支取 $P_0=F,T=N$，$gP_0\le A^{1/16}$，指数最多 $-.064(1-.001)+1/16=-.001436$。这里 $P_0$ 指 013 的模数因子尺度，与素数行 $P(A)$ 无关。
* **非零频率。** 用 $E=B_0^2/A\ll1$（$B_0$ 为 $b$ 尺度），$8\vartheta-1=-1/8$。在 013 式 (13) 中令 $t=\log_A T$。忽略可任选小的幂损失后，上界指数为 $-1+7/64+6t+1/8+\max(0,1/4-2t)$。两段斜率为 4 和 6，在 $1/8,.127$ 处分别为 $-1/64,-29/8000$。这项有余量，前面的对角估计仍须单独使用 $N$ 的尺度。
* **中心。** $g=(e,A)$ 不能预设为 1。删去 $p\mid A,v\mid A$ 的相关行后，$g\mid av$ 推出 $g\mid w$，可置 $m=(w/g)v$。恢复 $u=e/g$ 的完整前缀后，$b>U$，式 (14) 的中心含 $\mu(g)/(b-1)$ 和 $(u,Apm)=1$。逐素数核对卷积 $(\mu(j)/j)*w_0$ 时，$w_0(\ell^k)=\ell^{-k}$ 若 $\ell\mid Apm$，否则为 $-\ell^{-k}/(\ell-1)$。在原窗 $U/g\ge A^{1/32}$ 对充分大的 $A$ 成立。这里要求长列切分不再限制 $u$，故同一消去不能搬到只留素数 $e$ 的子窗。

**下一条解析输入**取 013 式 (6) 的完整方差界，按原端点、上述两种 $(P_0,T)$、$g\le\exp(C(\log L_0)^2)$，对每个固定 $D_*>0$ 一致要求 $V\ll_{D_*}MN^2P_0^{-1}L_0^{-D_*}$。须连同移位除数矩、分格边界、中心的恢复才能得 (2)。本轮复核了公式和局部损失，尚未独立证明这条方差界。

## 5. 本地复验

在仓库根运行 [复验程序](check_289.py)。

```powershell
python -B -X utf8 collab/codex/check_289.py
```

2026-12-12 用 Lean 4.36.0 和 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 对照两个冻结类型，合并重编通过。主线计 395 条局部定理，含本篇新增 23 条。逐条检查的公理只涉及 `propext`、`Classical.choice`、`Quot.sound`，无 GRH。程序另用有理数核了 013 式 (11)、(13) 的指数。冻结目标文件和归档保持原样。
