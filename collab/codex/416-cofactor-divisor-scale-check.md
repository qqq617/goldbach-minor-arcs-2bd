# 余因子上再取除数的尺度复算

**交接状态**　本篇记录暂停时的候选估计和 64 组端点，只核指数。[415 式 (7) 的中段](415-upper-excess-in-short-progressions.md) 仍待证。

取 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的平衡格，在 [409 第 2 节](409-lifting-the-common-residue-before-the-square.md) 的 $e=j p$ 分支上，$p$ 为素数，$\gamma=\log_A j$。固定 $0\le\gamma\le.0051$，令 $a$ 为正整数，取
$$
    .0153-3\gamma \ \le\ \alpha=\log_A a\ \le\ .039-\gamma .
$$
上下端按代表点理解，实际尺度允许一致 $o(1)$。$A$ 逐个取充分大的偶数，$L=\log(2A)$，$n$、整数端点、左素数区间和 $v$ 不变。记 $D_m(n)=\mathbf1_{m\mid A-n}-\mathbf1_{(m,n)=1}/\varphi(m)$。待核的估计为对每个固定 $K>0$，
$$
  \sum_{\substack{\text{格内左标签},b,j,p,a\\(bjpa,A)=1}}
      (\log v)(\log b)(-\mu(j))\,\lambda_a\,D_{b j p a}(n)
                  \ll_K A L^{-K},                                  \tag{1}
$$
$\lambda_a$ 是独立的有界权。可先在独立子区间上处理 $j,p,a$。真项中 $bjp\mid A-n$ 时，额外的条件正是 $a\mid Y=(A-n)/(bjp)$。这里的中心必须用新模数，即使 $(a,bjp)>1$ 也不拆为两个中心。

按 [326 第 2 节](326-the-complementary-right-factor.md) 的思路，左短积取 $P_xW$，标记 $P_x$，公共模数改取 $b j a$，内部保留 $p$。写
$$
 \nu=1-y-z,\quad \rho=\eta-\gamma,\quad q'=\pi+\eta+\alpha,\quad
 f'=\nu-\pi-\gamma-\alpha,\quad h'=\nu+\rho+q'-1 .
$$
于是 $q'+f'=\nu+\rho$ 固定。每增加 $\alpha$，差商指数减 $\alpha$，频率指数增 $\alpha$，对角指数 $2f'+h'-x$ 减 $\alpha$。下表是代表指数上的精确最大值。

| 待核步骤 | 复算表达式 | 最大值 |
|---|---|---|
| 混合项 | $3(\nu+\rho)/2-1$ | $-.09622$ |
| 对角 | $2f'+h'-x$ | $-.00022$ |
| 补全零频 | $2h'-q'$ | $-.19346$ |
| 同素数的附加指数 | $7/64+f'+h'/2-x$ | $-.00573$ |
| [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 中不同素数的指数 | $\nu+\rho+3x/2-1+1/4+f'/4-x$ | $-.0263025$ |

这里 $f'\in[.00098,.03493]$，$h'\in[.15985,.20402]$，$x-h'\ge.02597$，$10x<27h'$ 且 $1/4+f'/4-x>0$。因此 301 中上述分支的代入在尺度上成立。$q'$ 最高达 $.6015$，超出 326 的原始范围。要证 (1)，还须在新权上逐项核实完整周期、混合项、合并 $l=b j a$ 后的单位条件及非零谱步骤。即使 (1) 成立，它估计的也是按 $\sum_{a\mid Y}\lambda_a$ 加权的真项。一个 $Y$ 可以有多个合格除数，也可能没有。恢复无权余式需要另证。

[复算程序](check_416.py) 用有理数遍历有序 $x,y,z$ 的 4 个顶点，$\pi,\eta,\gamma$ 各两端和随 $\gamma$ 变化的 $\alpha$ 两端。各检查式仿射，故这 64 组足以检验上述实数范围。运行 `python -B -X utf8 collab/codex/check_416.py`。
