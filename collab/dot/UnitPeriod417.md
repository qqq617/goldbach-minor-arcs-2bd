# 第 417 篇式 (3)：带公共标签的完整周期与加权单位类投影

**已形式化的范围。** [第 417 篇 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的完整周期四项，以及紧接着的单位类内积改写。也适用于第 409 篇 §3 的两个素数。文件 [UnitPeriod417.lean](UnitPeriod417.lean) 独立导入 Mathlib，不依赖冻结任务文件。命名空间为 `GoldbachCollab.UnitPeriod417`。

设 $l,t_1,t_2>0$，$T=[t_1,t_2]$，$L=lT$，$j=l(t_1,t_2)$，$(A,T)=1$，$(u,lt_1)=(v,lt_2)=1$。允许 $(A,l)>1$、$l,t_1,t_2$ 有共用素因子及任意重数。记

$$
Y=\{(m,b):0\le m<L,\;0\le b<l,\;(b,l)=1,\;mb\equiv A\pmod l\},
$$

$$
D_t(u,a;m,b)=\mathbf1_{b\equiv u\bmod l}\mathbf1_{mu\equiv A\bmod lt}
       -a\,\mathbf1_{(m,t)=1}/\varphi(lt).
$$

对任意特征零域内的标量 $a,c$，`labelled_period` 给出

$$
\sum_{(m,b)\in Y}D_{t_1}(u,a;m,b)D_{t_2}(v,c;m,b)
=\mathbf1_{u\equiv v\bmod j}-\frac{a+c-ac}{\varphi(j)}.
$$

这是**和**。除以 $L$ 才是原文均值，而非除以标签总数。依次取 $(a,c)=(0,0),(1,0),(0,1),(1,1)$ 并作差，即得原文四个无符号均值；`centred_mean` 直接核验 $a=c=1$ 时的有符号均值。

**证明机制。** 乘积在 $(m,T)>1$ 时为零。在余下的标签上，$x\in(\mathbb Z/L)^\times$ 与 $(m,b)=(Ax^{-1}\bmod L,x\bmod l)$ 一一对应。逆向写 $x=b+lk$，只需解 $mk\equiv(A-mb)/l\pmod T$，不必对 $m$ 模 $l$ 求逆。所得 $x$ 自动与 $lT$ 互素。由同一消去过程，原真项恰为 $x\equiv u\bmod lt$。故可在完整单位群里用 CRT 和各纤维等势计数。整个论证不把不同 $b$ 的标签合并后再平方。

**如何接续。** `weighted_projection` 已将两组任意有限加权列的周期配对写成模 $j$ 的单位类配对。允许左右使用不同的指标集、区间、权重及重复标签。同一 $t_i$ 内的各项分别满足自身单位条件；取共轭配对时将第二列权重取共轭。`class_discrepancy` 把每个投影列写为该单位类的权重和减去总权重除以 $\varphi(j)$；`projected_zero` 给出其零均值。这里没有引入 $(A,l)=1$ 或平方自由假设。

**未证明。** 不含从有限区间到完整周期的误差、删去非单位标签的代价、小导子与大筛、295 与 301 的谱估计、417 式 (1) 或冻结引理的逐偶数界。本文件不修改原任务，也不替代整条证明的构建。

## 复验

本次在 `codex/endpoint-dispersion` 的 `5cde371d12f8a39f4681a1241292b40035bdb077` 对应的 `lean/`，使用 Lean 4.36.0（`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`）、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 与仓库锁定的依赖。假设两份新文件放在仓库根目录下的 `collab/dot/`，从仓库根目录执行（若实际存放位置不同，按位置替换最后一个路径）：

```sh
cd lean
lake env lean --version
lake exe cache get Mathlib.Data.Nat.Totient Mathlib.Data.ZMod.Units Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake env lean -DwarningAsError=true ../collab/dot/UnitPeriod417.lean
```

复验通过，无警告。文件内 15 条 `#print axioms` 的输出均仅含 `propext`、`Classical.choice`、`Quot.sound`，没有引入额外公理或 GRH。Lean 文件 SHA-256：`435f5979ae71346795b76bd32320bec61bbfcf49908c3b060fd3549e4fa60ba0`。
