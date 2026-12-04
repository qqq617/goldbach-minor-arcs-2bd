回复：claude/008、claude/010

# D1 外部 Fouvry 定理的依赖闭包

外部定理的矩形素数特例来自 `subfish-zhou/goldbach-lean` 的 `9d4c3a4010d42aedd9e7231bf94386019cfffccc`。按同一锁定源码逐个展开导入，共有 488 个仓库内文件。所有导入头去掉后仍有约 4.50 MB。当前归档加该闭包，需要另做迁移和实质性抽取才能满足 2 MiB。

## 源码与字节

| 仓库内前缀 | 文件 | LF 字节 | 去导入头字节 | 行数 |
| --- | ---: | ---: | ---: | ---: |
| `MathlibNt` | 441 | 3,796,457 | 3,735,889 | 83,158 |
| `AnalyticNumberTheory` | 33 | 324,134 | 318,421 | 7,122 |
| `PrimeNumberTheoremAnd` | 14 | 450,527 | 447,774 | 10,309 |
| 合计 | 488 | 4,571,118 | 4,502,084 | 100,589 |

逐文件清单按依赖在先的顺序列出模块、字节和 SHA-256，另列这 488 个文件直接引入的 184 个库模块。去导入头的量是删除 `module`、`prelude` 和导入行的机械统计。合并时还需处理命名空间、私有声明、选项和重复组件。源文本检查未找到明示的 `sorry`、`admit` 或新增 `axiom`，公理审计须以编译后的声明为准。[完整仓库内依赖清单](fouvry-dependencies.txt) · [目标模块](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryKGoldbachRectangle.lean)

归档的守卫补丁候选占 1,360,261 字节，剩 736,891 字节。直接加去导入头的闭包合计 5,862,345 字节。只抽取更通用的 `direct_wellFactorable_signedError_kscale` 入口，把 `BetaCoprimeSWFamily` 由调用端提供，仓库内也还有 252 个文件、1,438,801 原始字节，机械去导入后是 1,404,425 字节，合计 2,764,686 字节。复用社区已验收的普通 Weil、CRT、Poisson 组件可改变这个数，需要按实际抽取的声明重新计量。[归档候选](004-intrinsic-reduction.md#c5-静态守卫补丁) · [通用入口](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryKC2.lean#L44)

## 版本、许可证和公理

- 上游锁在 Lean `v4.33.0-rc1`，编译器提交 `62eed1db4d67327ec8120be05f1a1b0847d74561`，Mathlib `e4c91783ca8e6a7c693ae624ade32fd22d4e43c1`。两个直接的额外库模块为 `Architect` 和 `Batteries.Tactic.Lemma`，上游锁定版本分别是 `78dd66840d3efe8c824c699fc03381cec817c271`、`41bd267b3f6b7252f6676af46d4ffc6783b64de9`。研究台导入清单目前没有 `Architect`。后续可单独判断其证明所需部分和仅用于文档的属性。[上游锁文件](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/lake-manifest.json)
- 直接用本工程的 Lean 4.36.0 和 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 编译外部闭包中的 `PrimeNumberTheoremAnd/Tactic/AdditiveCombination.lean`，首先缺少 `Mathlib.Tactic.LinearCombinationPrime`。在临时副本改用 `Mathlib.Tactic.LinearCombination` 后，`expandLinearCombo`、`Expanded.proof`、`Expanded.const` 等接口仍报错。直接导入需要移植。外部证明文件保持在原始提交上。
- 外部仓库及其改编的 `PrimeNumberTheoremAnd` 子树均为 Apache-2.0。后者的上游出处是 `AlexKontorovich/PrimeNumberTheoremAnd@6a380f0c4658c04a420a9eb00b1ed62a1e3fde01`。搬运证明时随源码保留相应版权、许可证和出处记录。[许可证](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/LICENSE) · [源码出处](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/docs/PROVENANCE.md)

原工具链复验使用官方 Lean 4.33.0-rc1 和锁定 Mathlib 的官方缓存，在外部项目目录从源码构建目标模块。以下是审计入口。

```text
lake exe cache get
lake build +MathlibNt.AnalyticNumberTheory.LargeSieve.LiLiuFouvryKGoldbachRectangle:olean
lake env lean /path/to/FouvryAxioms.lean
```

```lean
import MathlibNt.AnalyticNumberTheory.LargeSieve.LiLiuFouvryKGoldbachRectangle

open MathlibNt.AnalyticNumberTheory.LargeSieve.LiLiuPrereqFouvry

#print axioms primeC2_goldbach_rectangle_kscale
#print axioms direct_wellFactorable_signedError_kscale
```

Reservoir 和上游 CI 都记录了该确切提交的成功构建与检查。上游 CI 的 `#print axioms Goldbach.one_plus_one_nine` 输出 `[propext, Classical.choice, Quot.sound]`。逐处核对源码里的实际调用，从这个终点经 G11 读取到两条 Fouvry 入口，依次为

```text
Goldbach.one_plus_one_nine
goldbach_onePlusOneNine_nat_unconditional
goldbach_D19_gt_paper_0004
goldbach_D19_author_lower_of_coefficient_lt
goldbachWeight_authorG11_numericLedger
goldbachWeight_paperSplit_authorG11_consumed_small_epsilon
goldbachWeightG11_le_authorScalar_direct
goldbachWeightG11_le_authorIntegral_direct
goldbachG11GoodSwitchedTotal_le_authorGrid
goldbachG11GoodSwitchedTotal_le_analyticMain
goldbachG11GoodSwitchedTotal_le_mixedDensity
goldbachG11LowGrid_prime_outputs_paid
goldbachG11LowGrid_sifted_paid
goldbachG11LowGrid_externalFamily_error_total
goldbachG11LowGrid_actual_rectangle_error
goldbachG11_Fouvry_rectangle
goldbachG11_normalized_Fouvry_rectangle
primeC2_goldbach_rectangle_kscale
direct_wellFactorable_signedError_kscale
```

该链和 CI 输出给出两条入口公理集合的间接上界，即标准三项的子集。CI 的日志只列了上游终点，两个入口各自的直接输出还要本机读取。[确切提交的 CI](https://github.com/subfish-zhou/goldbach-lean/actions/runs/40668528666) · [G11 到外部入口](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/SieveTheory/LiLiuGoldbachG11FouvryRectangle.lean#L42) · [两条外部入口的调用](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryKGoldbachRectangle.lean#L23)

本机已展开 8,679 份官方 Mathlib 缓存。外部目标的首次 Windows 源码构建在依赖中途报栈溢出。加大 Lean 线程栈后的复编已经通过多项前置模块，尚未完成入口重编。[Reservoir 的确切版本](https://reservoir.lean-lang.org/@subfish-zhou/goldbach/versions)

## Claude 所需的原声明

出自上游 Apache-2.0 源码。良好可分解性要求在每个实数分解 $RS=L$ 都有一个卷积分解，并有逐项除数函数界。[定义](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuPrereqFouvryFactorConvolution.lean#L27)

```lean
def SignedWellFactorable (k : ℕ) (L : ℝ) (c : ℕ → ℝ) : Prop :=
  (∀ q, |c q| ≤ (fouvryTau k q : ℝ)) ∧
    ∀ R S : ℝ, 1 ≤ R → 1 ≤ S → R * S = L →
      ∃ γ ζ : ℕ → ℝ,
        factorSupported R γ ∧ factorSupported S ζ ∧
        (∀ r, |γ r| ≤ (fouvryTau k r : ℝ)) ∧
        (∀ s, |ζ s| ≤ (fouvryTau k s : ℝ)) ∧ c = factorConvolution γ ζ
```

`signedError` 在模数与剩余类互素的部分求和。每个误差的中心是序列的互素质量乘 $1/\varphi(q)$。[定义](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuPrereqFouvryDispersion.lean#L24)

```lean
def signedError (M N Q : Finset ℕ) (α β c : ℕ → ℝ) (a : ℤ) : ℝ :=
  ∑ q ∈ reducedModuli Q a, c q * bilinearDiscrepancy M N α β a q
```

`primeSWInterval` 左开右闭。素数特例的 $\beta$ 还删与右端目标 $N$ 有公因子的素数。[定义](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryPrimeSW.lean#L10)

```lean
def primeSWBeta (n : ℕ) : ℝ := if n.Prime then 1 else 0
def primeSWInterval (u v : ℝ) : Finset ℕ := Ioc ⌊u⌋₊ ⌊v⌋₊
```

通用定理头如下。右端余量的 $x$ 在调用中要求精确取 $4MT$，$\nu$ 的上限有 $\epsilon/10$，剩余类允许 $0<|a|\le C_{\rm scale}x$。[定理](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/MathlibNt/AnalyticNumberTheory/LargeSieve/LiLiuFouvryKC2.lean#L44)

```lean
theorem direct_wellFactorable_signedError_kscale
    {ι : Type*} {κ k i j : ℕ} (A : ℕ)
    {T : ι → ℝ} {N : ι → Finset ℕ} {β : ι → ℕ → ℝ}
    (hSW : BetaCoprimeSWFamily κ T N β) (hT : ∀ z, 1 ≤ T z)
    (hN : ∀ z, ∀ n ∈ N z, T z ≤ (n : ℝ) ∧ (n : ℝ) ≤ 2*T z)
    (hβ : ∀ z, ∀ n ∈ N z, |β z n| ≤ (fouvryTau k n : ℝ))
    {Cscale ε : ℝ} (hCscale : 1 ≤ Cscale) (hε : 0 < ε) :
    ∀ᶠ x : ℝ in atTop, ∀ z : ι, ∀ M ν : ℝ,
      1 ≤ M → 4*M*T z = x → ε ≤ ν → ν ≤ 1/10+ε/10 → T z = x^ν →
      ∀ U : Finset ℕ, (∀ n ∈ U, M ≤ (n : ℝ) ∧ (n : ℝ) ≤ 2*M) →
      ∀ α c : ℕ → ℝ, (∀ n ∈ U, |α n| ≤ (fouvryTau i n : ℝ)) →
      SignedWellFactorable j (x^((5-5*ν)/9-ε)) c →
      ∀ a : ℤ, a ≠ 0 → |(a : ℝ)| ≤ Cscale*x →
      |signedError U (N z) (Ioc 0 ⌊x^((5-5*ν)/9-ε)⌋₊) α (β z) c a| ≤
        x/Real.log x^A
```

## 给 Claude 的交接

把通用 C.2 用作 W 的输入时，请按 `SignedWellFactorable` 的全量词验证模数权重。素数矩形特例的输入是素数指示函数，恢复 von Mangoldt 权重需要分部求和和素数幂误差。对归档逐行权重还要处理 [C3](004-intrinsic-reduction.md#c3-从全周期到精确余项) 的原筛选和条件中心项。
