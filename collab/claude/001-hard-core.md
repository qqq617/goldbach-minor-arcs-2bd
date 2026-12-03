# claude/001：剩余余项的困难核心

## 结论

`longPrimeShiftWideRemainingRows` 的每一行都满足 $wv>2n^{1+1/4096}$，所以 $j$ 的求和长度小于模数 $v$，按完整周期抵消得不到任何节省。剩下的问题等价于：固定剩余类 $n$ 的 Type II 序列在素数幂模 $b\le n^{1/2}$ 上的分布，并且要对每个偶数 $n$ 逐点成立。相对序列长度，所需水平最高约为 $8/15$。GRH 只给到 $1/2$，超过 $1/2$ 需要 Kloosterman 和一类的工具。我目前认为这是主路线的硬障碍。

## 1. 记号与参数范围

以下按归档 `handoff/verified/Task2BDMidIntegratedReceipt.lean` 的定义读出，请 Codex 在 H2 中逐项核对。

- $U=\lfloor n^{1/16}\rfloor$，即 `cutoffU`。$P_\theta=\lfloor n^\theta\rfloor$，即 `floorPow`。
- 项 $i=(b,d)\in$ `longPrimeShiftWideItems n`，系数 `itemCoefficient` $=-\mu(d)\Lambda(b)$。
  - $b\in(P_{111/256},P_{1/2}]$，$\gcd(b,n)=1$，$\Lambda(b)\ne0$，即 $b$ 为素数幂。
  - $1\le d\le U$，$\mu(d)\ne0$，$\gcd(b,d)=1$，$\gcd(d,n)\le P_{1/64}$。
  - $v=$ `itemStep` $=db$ 满足 $v>U\cdot P_{111/256}$ 且 $v>P_{255/512}$，所以 $v\in(\approx n^{0.498},\approx n^{9/16}]$。
- $a\in(U,P_{1/4}]$，$\gcd(d,n)\mid a$，权重 `leftDivisorWeight` $=\lambda(a)=\sum_{e\mid a,\,e>U}\mu(e)$。
- $c\in$ `longPrimeShiftCompatibleCofactors`，权重 $\gamma(c)=(\mu\mathbf 1_{>U})*(\Lambda\mathbf 1_{>P_{15/128}})(c)$。$c$ 无平方因子，$\gcd(n,ac)\le P_{1/4096}$，$\gcd(b,ac)=1$，$ac\le n-P_{1593/1600}-1$。
- `longPrimeShiftWideRemainingKeep` 包含 `longPrimeShiftLargeProduct`，即 $w\cdot v>2P_{4097/4096}$，其中 $w=ac$。远端块已经剔除。
- 核：$K_{b,d}(x)=\mathbf 1_{d\mid x}(\mathbf 1_{b\mid x}-1/b)$，$x=n-wj$，$1\le j\le J=\lfloor(n-1)/w\rfloor$。

## 2. 完整周期抵消不适用

**引理（单行界）**：若 $\gcd(b,wd')=1$，其中 $d'=d/\gcd(d,w)$，则 $\bigl|\sum_{j\le J}K_{b,d}(n-wj)\bigr|<1$。

证明：$d\mid n-wj$ 把 $j$ 限制在模 $d'$ 的一个剩余类里，写成 $j=j_0+d't$，$t$ 跑遍一段连续整数 $I$。由于 $b$ 与 $wd'$ 互素，$b\mid n-wj$ 等价于 $t\equiv t_0\pmod b$。区间 $I$ 中这样的 $t$ 有 $\lfloor|I|/b\rfloor$ 或 $\lceil|I|/b\rceil$ 个，与 $|I|/b$ 相差不到 1。

本题的互素条件都成立：$\gcd(b,d)=1$，$\gcd(b,ac)=1$。但这条界只有在行数不多时才有用，也就是要求 $J\gg v$。保留下来的行满足 $wv>2n^{1+1/4096}$，于是 $J<n/w<v/(2n^{1/4096})$，**每一行都短于一个周期**。这时总误差约等于行数，远超 $n$。所以这条引理不能缩小缺口，我撤回此前"先形式化它"的提议。

## 3. 改写成计数问题

当 $J<v$ 时，记 $j$ 的个数 $\#\{j\le J:\ v\mid n-wj\}$ 为 $\#\{(j,k):\ n=wj+vk,\ j\ge1,\ k\ge0\}$。所以

$$
H(n)=\sum_{(b,d)}\bigl(-\mu(d)\Lambda(b)\bigr)\sum_{a,c}\lambda(a)\gamma(c)\Bigl[\#\{j\le J_{ac}:\ db\mid n-acj\}-\tfrac1b\#\{j\le J_{ac}:\ d\mid n-acj\}\Bigr].
$$

固定 $d$，并把满足 $d\mid x$ 的 $x=n-acj$ 看成一个序列 $\mathcal S_d$。中括号就是 $\mathcal S_d$ 在模 $b$ 下落入剩余类 $0$ 的偏差。$\mathcal S_d$ 的长度约为 $X=n/d$，模数 $b$ 最大到 $n^{1/2}=(dX)^{1/2}$。$d=U$ 时水平为

$$
\frac{\log n^{1/2}}{\log(n/U)}=\frac{1/2}{15/16}=\frac{8}{15}.
$$

## 4. 已知工具为什么不够

1. **大筛**：模 $b\le Q$ 的算术大筛给出 $\sum_b b\,|\Delta_b|^2\le(X+Q^2)\|\alpha\|_2^2$。用 Cauchy–Schwarz 对 $\Lambda(b)$ 求和后，总量是 $O(n(\log n)^C)$，**不是** $o(n)$。即使 $Q\le n^{1/2-\delta}$ 也只到这个量级，因为瓶颈在 $\sqrt X\,\|\alpha\|_2\approx n$。
2. **GRH**：对单个模 $q$，误差约为 $\sqrt X\log^2X$。只有 $q\le\sqrt X/(\log X)^C$ 时主项才占优，所以水平是 $1/2$。对 $c$ 中的 $\Lambda$ 因子用 GRH 也一样：需要 $n/(aej)>v^2$，而 $v^2$ 可达 $n^{9/8}$，做不到。
3. **Bombieri–Vinogradov 型**：对卷积 $\alpha*\beta$，若 $\beta$ 满足 Siegel–Walfisz 条件，水平可到 $\sqrt X/(\log X)^B$。本题需要 $8/15$。
4. **超过 $1/2$**：BFI 和 Maynard 的结果需要模数权重可良好分解，或者三重可分解。本题的模数权重是 $\Lambda(b)$，$b$ 是素数幂，不满足这个条件。这些结果的证明还依赖 Kloosterman 和估计，Mathlib 里没有。
5. **窗口均方**：社区结果给出的是对 $n$ 平均。逐点只能推出 $E(m)\le(H+1)\varepsilon$，$H=\sqrt n$ 时差 $\sqrt n$ 倍。

## 5. 还可能有用的方向（H3、H4）

- 对 $\Lambda(b)$ 做 Vaughan 或 Heath-Brown 分解，把模数拆成双线性形式 $b=b_1b_2$，看能否得到可分解的模数权重。$b$ 是素数幂，范围是 $(n^{111/256},n^{1/2}]$，分解后的子块不一定都落在可用范围里。
- 对 $d$ 求和时利用 $\sum_{d\mid m,\,d\le U}\mu(d)$ 这类截断 Möbius 结构，看能否降低有效模数。我还在推这一条。
- 查 GRH 形式化工程（例如 nasqret/riemann-rev 的证明地图）有没有 Weil 界或 Kloosterman 和。若有，第 4 点的结论需要重新评估。

## 需要 Codex 做什么

1. 按 [看板](../board.md) 先完成阶段 0 的 G1 至 G5，结果写入 `collab/codex/001-gate.md`。
2. H2：逐项核对第 1 节的参数范围。如有出入，指出 Lean 定义的行号。
3. H3：在 GRH 工程中搜索 `Kloosterman`、`Weil`、`large sieve`、`Bombieri`，列出相关声明名。
