# 任意整数分母和有界频率系数的固定偶次矩

## 1. 逆元和

取固定正整数 $m$，$1\le H_i\le S_i$，$Q=\prod_{i=1}^m S_i$，$V=\min_i(S_i/H_i)$。每个 $s$ 为正整数，每个 $h$ 为非零整数，系数 $|b_i(s,h)|\le1$ 与 $c,x$ 无关。令
$$
        T_i(c,x)=
        \sum_{\substack{S_i\le s\le2S_i\\ (s,c)=1}}
        \sum_{0<|h|\le H_i} b_i(s,h)\mathrm e_c(hx\bar s).
$$
则对任意 $C\ge1,\ \epsilon>0$，
$$
 \boxed{\displaystyle
      \sum_{c\le C}\sum_{x\bmod c}^*\prod_i|T_i(c,x)|^2
       \ll_{m,\epsilon} Q^\epsilon
           \left(C^2+\frac{Q^2}{V}\right)\prod_i S_i H_i .}          \tag{1}
$$
星号指可逆类，模 1 取唯一类。表中允许任意素数幂、任意支集和两指标联合系数。不需要 $h$ 方向的光滑性。同一表取 $m$ 次时，体积项是 $C^2+S^{2m-1}H$。

## 2. 每个公因子分别用本原分量

在第 $i$ 张表上按 $a_i=(s,h)$ 拆分，令 $s=a_i v,\ h=a_i k$，则 $(k,v)=1$。给定整组 $a_i$ 后，若 $(c,\prod a_i)>1$ 乘积为零。否则
$$
                     \mathrm e_c(hx\bar s)=\mathrm e_c(kx\bar v).
$$
放大二次范数时，在右式中只保留 $(v,c)=1$。这个约分不要求 $(v,a_i)=1$。

取 $0\le x<c$，令 $y=x+j c$，整数 $0\le j<V$，给每个可逆类至少 $V$ 个代表，$0\le y<2cV$。对每个代表有
$$
    \mathrm e_c(kx\bar v)
       =\mathrm e_v(-k y\bar c)\,
                      \mathrm e\left(\frac{k V}v\frac{y}{cV}\right).
$$
在实变量 $t=y/(cV)$ 上乘固定光滑紧支函数，在 $[0,2]$ 等于 1。由于 $|k|V/v\le1$，最后的实因子可作 Fourier 反演，各频率 $\xi$ 的系数一致 $\ll (1+|\xi|)^{-2}$。每表单独反演，$\mathrm e(\xi t)$ 在整个表外，在二次范数中无影响。提出可积包络后，每表只余下模长有界的系数。

固定实模式，每个 $v$ 的函数在有限斜率上是模 $v$ 的单位频率和，在 $(c,v)>1$ 时补零。这是 [571](571-primitive-components-at-prime-powers.md) 的本原分量。事实上在 $p^b\parallel v$ 的有限斜率上，加性频率模 $p$ 非零，故在最后一级提升上和为零。$b=1$ 时另有一个值为零的无穷远点，$b>1$ 时非有限斜率的各组提升全为零。$v=1$ 时按常数处理。因 $H_i/a_i\le v$，$k$ 在每个模 $v$ 的类中只有常数个取值，Parseval 给平方均值 $\ll H_i/a_i$。

取 $B={\rm diag}(\sqrt V,1/\sqrt V)$，$(c,y)$ 在半径 $\sqrt5 C\sqrt V$ 内。用 [572 式 (1)](572-projective-moments-from-local-projections.md)，取模数上界 $2S_i/a_i$，对模式积分用三角不等式，再除以代表数，给定整组 $a_i$ 的平方和至多
$$
        \ll_{m,\epsilon} Q^\epsilon
        \left(C^2+\frac{Q^2}{V(\prod_i a_i)^2}\right)
                 \prod_i\frac{S_iH_i}{a_i^2}.
$$
对所有整组以二次范数三角不等式合计仅需 $\prod_i\sum_{a_i\le H_i}1/a_i$，缩小初始 $\epsilon$ 即得 (1)。若每张表另取 $s$ 区间上的最大值，在每个二分层次对各节点乘独立随机正负号，按表独立后取期望，便控制该层所有节点组合的平方和。再用区间的二分分解和 Cauchy，只付固定对数幂。

## 3. 第一盒的矩阶比较

在 [534 第 1 节](534-the-unique-short-direction-in-the-first-box.md) 及 [554 第 1 节](554-completing-every-solution-of-the-congruence.md) 的右内素数方案，$N,S,H,F$ 沿用其记号，$C=NS$。对每个 $G\ll F$ 的倍区间，实际位置数 $\lesssim N^2S G/F$，因固定 $u,l,g,r$ 即定 $d$。每个 $c=u r,\ x=A g\bar d\bmod c$ 的原像数由 [517 第 3 节](517-a-right-prime-and-the-actual-projective-sample.md) 的既约分数证法为除数级。于是用 $2m$ 次 Hölder 和 (1)，对所有固定正整数 $m$ 有
$$
 \boxed{\displaystyle
       \left(\frac{\mathcal R_G}{N^2 S^2}\right)^{2m}
        \lesssim (G/F)^{2m-1}
               \left(\frac{H^m}{S^{m-1}}+
                            \frac{S^{m-2}H^{m+1}}{N^2}\right).}    \tag{2}
$$
光滑帽的对数幂和频率端点伸缩均可吸收。这里没有直接把原素数样本的重数界施加于一般整数样本。

中心 $z=.29,\ \sigma=.30,\ h=.1525$，$G\asymp F$ 时，括号中两项指数为

| $m$ | 第一项 | 第二项 |
|---:|---:|---:|
| 1 | $.1525$ | $-.575$ |
| 2 | $.005$ | $-.1225$ |
| 3 | $-.1425$ | $.33$ |

第二项每增加一阶就增加 $\sigma+h$。整个 534 闭框在 $m=3$ 时该项至少为 $.32875$，而 $m=2$ 的第一项始终为正。因此仅靠 (1) 和这一次 Hölder 不能在长差商段得到幂节省。四次矩仍可容许任意有界的非光滑频率选择。若改用同步放大，还须重计外位置，$g$ 的上限缩短并不自动同比例减少 $g\mid u-d$ 的解数。

## 4. 复验

[程序](check_573.py) 在 180 个本原方向以整数核对 39,888 个约分和 79,776 个互反相位。另对三个不同尺度的联合系数作复数比较，并核对中心和端点。[EvenMomentsForIntegerDenominators.lean](EvenMomentsForIntegerDenominators.lean) 有 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_573.py`。解析矩估计和第一盒应用待独立复核。
