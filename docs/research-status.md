# 已有规约与待证明的余项

## 规约的输入

[原始综合草稿](../handoff/verified/Task2BDMidIntegratedReceipt.lean) 近 2.6 万行，按声明名查阅即可。`GoldbachB13Mid.receipt_of_wide_remaining_large_prime_shift_bound` 把冻结命题归约到 `Goldbach.GRH` 和以下逐偶数估计。

```lean
GoldbachB13Mid.eventually_small_real_part_on_even
  GoldbachB13Mid.longPrimeShiftWideRemainingRows
```

`eventually_small_real_part_on_even f` 表示对每个实数 $\varepsilon>0$，存在自然数阈值 $N$，使每个偶数 $n\ge N$ 都满足 $|\Re f(n)|\le\varepsilon n$。

这里的 `Goldbach.GRH` 要求对每个 $q\ge1$、模 $q$ 的 Dirichlet 特征 $\chi$ 和复数 $s$，若 $0<\Re s<1$ 且 $L(s,\chi)=0$，则 $\Re s=1/2$。原始草稿用额外的 `Main` 模块实例化这项假设，协作复验将它保留为显式参数。归档时尚未向 Jenkins 提交完整命题。[GRH 定义](../lean/Conjectures/Goldbach/FrontierGrhMediumZones.lean#L2759) · [归档公理记录](../handoff/verified/receipt-audit.log) · [复验说明](reproduce.md)

## 余项的具体形状

令 $(b,d)$ 为 `longPrimeShiftWideItems n` 中的项，$v=db$，$w=ac$，$x=n-wj$。中心化的同余核 `primeDivisorReciprocalKernel b d x` 等于

$$
K_{b,d}(x)=\mathbf 1_{d\mid x}\left(\mathbf 1_{b\mid x}-\frac1b\right).
$$

`longPrimeShiftWideRemainingRows n` 是 `longPrimeShiftReciprocalWindowRows n … 0 (n - 1)`。它依次对 $(b,d)$、$a$、$c$ 以及 $1\le j\le\lfloor(n-1)/(ac)\rfloor$ 求和。前三层权重依次为 `itemCoefficient (b,d)`、`leftDivisorWeight n a`、`typeIIFixedConvolutionCoefficient n c`。$a$ 在 `leftDivisors n` 中并满足 $\gcd(d,n)\mid a$。$c$ 在 `longPrimeShiftCompatibleCofactors n (b,d) a` 中，还须通过 `longPrimeShiftWideRemainingKeep`，其中包括 $\gcd(b,ac)=1$。`longPrimeShiftRemainingLargeProduct` 的过滤还去掉了已有幂次节省的远端块。完整的窗口、系数和取整以综合草稿里同名定义为准。

在原分析的典型块 $WJ\asymp n$ 上，已有加性大筛估计的上界含 $\sqrt{n}\,v$。当 $v$ 达到 $n^{9/16}$，这一项为 $n^{17/16}$，还需要额外抵消才能得到 $o(n)$。在 $v\le n^{511/1024}$ 时，该项的幂次为 $1023/1024$。低模数草稿还须完成权重和窗口转移。高模数块需要覆盖剩余模数的逐偶数估计。

## 从哪里续做

| 内容 | 状态与定位 |
| --- | --- |
| 从积分到算术余项，以及边界、远端和素数幂的修正 | 归档中已核验。找 `longPrimeShiftRemoteRows_saving` 和 `longPrimeShiftWideRemainingRows_close`。 |
| 固定求和窗口的误差 | 归档中已核验。找 `longPrimeShift_rounded_prefix_saving`。 |
| 按素数分组后的同余傅里叶展开与大筛 | 片段已独立检查。合入综合草稿后仍需复验。找 `norm_longPrimeShiftPrefixDispersion_sq_le`。[证明片段](../handoff/verified/prime-product-frequencies.lean.inc) · [加性大筛源码](../lean/Conjectures/Goldbach/AnalyticLargeSieve.lean) |
| 低模数区间 | 草稿针对 $P_{145/256}(n)<w\le P_{1023/1024}(n)$ 以及 $v\le P_{511/1024}(n)$。上次检查卡在正因子乘法消去和筛选后的有限求和变换。[草稿](../handoff/drafts/low-sieve-slice.lean.txt) · [检查日志](../handoff/drafts/low-sieve-last-check.log) |
| 按窗口合并的大筛 | 推导片段待整合检查。它使用已核验的大筛界和窗口内求和长度总和的控制。[草稿](../handoff/drafts/rounded-prefix-dispersion.lean.inc) |

可先把高模数的精确带权和按 $d,b,a,c$ 分块，记录窗口、模数上界和剩余类怎样依赖固定的偶数 $n$。如果采用文献中的分布定理，交接时给出适用所需的权重分解、互素条件、均匀性和误差预算。原命题的最终证明还要处理规约中的 GRH 依赖。

## 已有的窗口均方结论

两份上游证明使用各自声明中的 `residual`。令 $E(m)=(\|\mathrm{residual}(m)\|/m)^2$，$M(n,H)=(H+1)^{-1}\sum_{j=0}^H E(n+2j)$。对每个 $\varepsilon>0$ 和所有充分大的偶数 $n$，大窗口定理给 $M(n,n)\le\varepsilon$，短窗口定理给 $M(n,\lfloor\sqrt n\rfloor)\le M(n,n)+\varepsilon$。

若要用于本任务，需要比较两边的余项，再解决从窗口均方到逐点估计的转移。以下是从上游独立取得并核对过 Git blob 的源码，供云端直接查阅。

| 结论 | 仓库内快照 | 上游 blob |
| --- | --- | --- |
| 大窗口均方 | [B13ResidualDyadicMeanSquare](../references/peer-lean/B13ResidualDyadicMeanSquare.lean) | `84ee2a07e3605f4c6c0601cddcd158cde8b7ab80` |
| 短窗口与大窗口的比较 | [B13ResidualShortWindowConcentration](../references/peer-lean/B13ResidualShortWindowConcentration.lean) | `f1bde2710eeef5fffde2bddda6fb44fc861b3121` |

两份快照供研究参考，复编以各自的上游依赖环境为准。[上游大窗口证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualDyadicMeanSquare.lean) · [上游短窗口证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/Goldbach/B13ResidualShortWindowConcentration.lean) · [上游许可证](../lean/UPSTREAM-LICENSE.txt)

## 文献线索

- Maynard 的三重可分解权估计处理固定剩余类中、模数按权重求和的素数分布，模数范围可达 $x^{3/5-\varepsilon}$。试用时需要核对本题的带符号权重可否分解，以及剩余类随 $n,w,j$ 变化时能否取得所需一致性。[Maynard，定理 1.1 与命题 5.1](https://arxiv.org/abs/2006.07088)
- Helfgott 的 Type I、Type II 指数和与大筛用于三元 Goldbach 的次弧。可借其估计方式比较本题的不同权重、硬截断与双权重积分。本题所缺的是上面明确写出的逐点余项界。[Helfgott，第 3–4 节](https://arxiv.org/abs/1205.5252)
