# 右侧补因子与六枚下段中间的一整片

## 1. 结论

沿用 [319 第 1 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的整数端点及真素数条件。设 $A$ 为充分大的偶数，$L=\log(2A)$，$n\in I_A$ 为六枚素数的乘积，$(n,A)=1$。左边素数依次记为 $P_x,\ldots,P_w$，以下指数按 $\log n$ 归一化，先去掉 $\min(n,A-n)<A/L^{C_1}$。右边有
$$
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad
 b\ \text{素数},\quad 1\le e\le U=\lfloor A^{1/16}\rfloor,\quad
 (be,A)=1,\quad be>A^{.5495}.
$$
记 $\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta,\ D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$。左边的 $w$ 表示最大素数的指数，$W=P_w$。在 [310 第 5 节](310-seven-primes-and-the-two-six-prime-ranges.md) 原下段上，保留格满足
$$
\begin{gathered}
 .1336\le x\le y\le z\le t\le u\le w,\quad x+y+z+t+u+w=1,\quad
 u\le.189,\qquad t+u+w\le q+.00021,\\
 x+y+w\ge.52,\qquad 3(x+y+w)\ge q+1.0079,\qquad
 .5495\le q\le.5625 .
\end{gathered}                                                       \tag{1}
$$
归一化引起的一致 $o(1)$ 已由上端增量及下端减量覆盖。只在 310 已做完薄段处理后使用这些格。本文所消去的区域为
$$
 \boxed{\quad .2365\le w\le.265,\qquad 2.6w+2\pi-\eta\le1.5993 .\quad}   \tag{2}
$$
具体地，在所列书面输入下，对满足 (1)–(2) 的独立物理格，六个素数列及 $b,e$ 各在本格区间取值，
$$
        \sum H_<(n,W)(\log b)\lambda_e D_{be}(n)\ll_J A L^{-J}
                                                                      \tag{3}
$$
对任意固定 $J$ 成立。这里 $H_<$ 如 [318 第 1 节](318-removing-the-upper-six-prime-range.md)，可用任意分列的固定次对数权，$|\lambda_e|\le\tau(e)^C L^C$。格的选择只需一行满足指数条件。各整格内保留原整数区间，不在第二次平方后再插入跨列截点。按 310、[306 第 2 节](306-three-right-groups-in-the-high-range.md) 处理重复、原端点和穿格。

因为 $\eta\ge.0495,\ \pi\le.5$，(2) 覆盖整个 $[.2365,.2495]$。例如 $\pi=.5,\eta=.0625$ 时上端达到 $.6618/2.6=.25453846\ldots$。本篇用于 (1) 中的全部分拆，未要求五枚小素数等长。

## 2. 用一枚或两枚左素数时允许右侧余因子较长

记 $be=l r$，$b$ 在本节可以已换为合数。设左积 $U_1$ 为 $P_w$ 或 $P_xP_w$ 或 $P_xP_yP_w$，指数 $\nu$。其余左素数积为 $m$。记 $U_1,m,l,r,P_w$ 的尺度为 $N,M,P,R,S$，$NM\asymp_{\log} A,\ PR=A^{q+o(1)}$。各右列可取有固定阶除数及固定对数幂包络的单列权，$l,r$ 各与 $A$ 互素。设
$$
      F=N/P,\quad H=L^4 P R^2/M,\quad
      f=\nu-\log_A P,\quad h=2q+f-1 .
$$
用 $f$ 的代表值，实际误差 $o(1)$。仅在本节的 $\nu$ 和 (1)–(2) 下定义充分条件
$$
 \mathcal L(f):\qquad
 f\ge.0001,\qquad 3f+2q-w\le.9999,\qquad
 q+f+1.5w\le.9999,\qquad q+1.25f+w/2\le.7499 .                      \tag{4}
$$
断言在 (4) 下有 (3) 的任意对数精度。特别是 $U_1=P_w$ 时，$r$ 可以超过 $P_w$。这是将 [319 第 2 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的论证用到右侧补因子的关键。以下核查改动。

先把单列权截在某一固定对数幂。来自乘积标签的截断误差可按 306 的移位矩和调和矩用任意高的固定阶支付，因格边、模式数的费用可预先计入所需精度。在第一次平方前分离 $l,r$，Cauchy 后 $l,m$ 用光滑大权。此时需要的界正是 [281 式 (3)](281-a-left-prime-in-a-single-residue-class.md)，其中 $e_i$ 换成 $r_i^0\asymp R$。不能以 $r_i^0$ 比左素数小为理由删单位条件。

* 完整周期取 $\delta=(r_1^0,r_2^0)$、$j=l\delta$。小 $\delta\le L^{C_2}$ 时，在 $j$ 的单位类上两副本各排除 $(U_i,r_i^0)>1$ 的项。每份至多 $O(LN A^{-.1336+o(1)})$ 个，但只用这个总数的平方未必够。用任一单位类中总标签数 $\lesssim1+N/j$，故删项向量平方范数 $\lesssim N A^{-.1336}(1+N/j)$。减均值是正交投影。将两个中心化类向量的内积按各自平方和上界，拆出未删项时也用平方和。乘 $M/[l r_1^0,l r_2^0]$，用固定 $l,\delta$ 下倒数和 $\ll 1/(l\delta)$，合计误差相对 $MN^2/P$ 有固定幂节省。未删项的方差按 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 以 $PL^{C_2}\ll N A^{-.00009}$ 用乘性大筛及 $P_w$ 上的 Siegel–Walfisz。
* 大 $\delta$、相同左积及两份共有一枚左素数由 [009 第 2 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的真项与真周期计数。这里所需的是 $U_1\equiv U_2\bmod j$、共同左素数与 $j$ 互素和 $l r_i^0\mid A-U_i m$，均保持。混合项按 281 式 (4)，第一份是真项时先保留 $(U_1,r_1^0)=1$，单位展开中的 $v\mid r_2^0$ 满足 $(v,l r_1^0)=1$，从而 $(U_1v,r_1^0)=1$。补全短于 $U_1v$，相对界 $R\sqrt{NR}/M$ 的指数为 $1.5(q+f)-1\le-.085$。双中心同 281。
* 写 $U_1=c_0,\ U_2=d_0 s,\ s=P_w,\ r_i^0=\delta r_i$，此处 $c_0,d_0s$ 表示两份标签，允许 $d_0=1$。设 $c_0-d_0s=l\delta g\ne0$，$(c_0,d_0s)=1$。条件 $(c_0r_2,d_0s r_1)=1$ 恰好包含 $(r_1,r_2)=1$ 及两份自身的单位限制。因 $(c_0d_0s,l\delta)=1$ 已由差式及互素推出，交叉的 $(c_0,r_2)$ 和 $(d_0s,r_1)$ 可以大于 1。若 $i$ 是 $d_0 s r_1$ 模 $c_0r_2$ 的逆，则
$$
 m_0=A(1+l\delta g r_1 i)/c_0,\qquad
  \mathrm e\!\left(\frac{h_1m_0}{l\delta r_1r_2}\right)
   =\mathrm e\!\left(\frac{A h_1}{c_0l\delta r_1r_2}\right)
               \mathrm e_{c_0r_2}\!\left(A g h_1\overline{d_0s r_1}\right).
$$
直接代入可验两式同余，$m_0$ 是整数。先照 009 截断 $(l,A)$ 的容斥，余下在 $m$ 上 Poisson，按 [284 第 4 节](284-the-balanced-three-prime-window.md) 保持频率的光滑权。$s$ 的指定类来自 $c_0\equiv d_0s\bmod\delta |g|v'$，其中 $v'\mid A$ 为小容斥标签。$d_0=1$ 或其每枚素数大于 $A^{.1336}$，$f\le.056$，故取逆无碍。先放宽成所有类的平方和，再合并为 $c=c_0r_2,\ d=d_0r_1$，每份重数至多除数幂。合并后的尺度满足 $c\asymp_{\log}NR,\ d\asymp_{\log}NR/S$，即便 $d_0=1$ 也可对 $d$ 补全。
* 此时是 284 式 (7)，有 $.0991\le h\le.172,\ 2f+h-w\le-.0001,\ 2h-q\le-.21,\ 10w\le27h,\ w/4\le h$。前两种零模式用这组界。不同 $s,s'$ 在 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 只余 $q+f+1.5w-1+(.25+f/4-w)_+$，由 (4) 至多 $-.0001$。相同素数的额外费用 $7/64+f+h/2-w\le-.0089$。各判据都留有固定余量。

这里及以下 $\lesssim$ 允许任意预定小幂。以上给出 (4) 的书面证明，未把 $U_1=P_w$ 的余因子错按 $\le U$ 使用。

## 3. 先估原模数，再换掉右素数

若 $\mathcal L(x+y+w-\pi)$ 成立，直接用 $l=b,\ r=e$ 即可。这一步在所有分拆之前做。以下假设此判据失败。

令 $z_0=\exp(L/\log^2(2L)),\ F_0=\lfloor A^{.1615}\rfloor$。按 306 第 2 节把 $b$ 换成 $-C_{F_0}(b)$，即平方自由、$P^-(b)>z_0,\ P^+(b)<b/F_0$ 的合数上取 $-\sum_{d\mid b,d\le F_0}\mu(d)$。核查所用完整权的估计。粗糙条件截断后有 $b=l_0 k$，$d_*= \log_A l_0\le.1615+o(1)$，$k$ 的尺度 $K$ 具有指数 $\pi-d_*+o(1)$。由 (1) 得
$$
  .1457\le z\le.16,\quad .487\le\pi,\quad .0495\le\eta,\quad
  x+w\le.412,\quad .274\le x+y\le.3054 .
$$

* $0\le d_*\le.14$。取 $P_z$ 单素数作 [292 第 2 节](292-inner-divisor.md) 的短列，公共模数 $l_0$，$e$ 在内和中。$d_*-z\le-.0057$，$K$ 的指数至少 $.347$。初次 Poisson 长度的指数为 $h_0=z+2q-d_*-1\ge.1047$，其与 $K$ 之比的指数至多 $z+q+\eta-1\le-.215$。$d_*\le.05$ 时由 [279 式 (9)](279-removing-the-shift-primes-before-completion.md)，平方比值指数至多
$$
       -1+3z+4\eta+d_*+7/64+1/4-(z+\eta)\le-.02 .
$$
若 $.05\le d_*\le.14$，用 [295 式 (6)](295-two-cusp-product.md)，相应上界
$$
    -1+3z+4\eta+d_*+.5-2(z+\eta)+(z+\eta+2\pi-2d_*-1)_+
        \le-.042 .
$$
此处允许 $l_0,e,k$ 有公因子，消平移素因子与小公因子约分用 292。
* $.14\le d_*\le.162,\ 3w+d_*+\eta\le.9999$。取 $P_w$ 作短列，公共模数 $l_0 e$。$d_*+\eta-w\le-.012$，$K$ 的指数至少 $.325$。$h_0=w+q+\pi-d_*-1\ge.111$，$h_0-\pi+d_*\le-.1725$。295 式 (6) 的平方比值指数为
$$
          -1+3w+d_*+\eta+(.5-2w)_+ +(w+2\pi-2d_*-1)_+\le-.0001 .
$$
* $.14\le d_*\le.162,\ 3w+d_*+\eta\ge.9999$。改用第 2 节，$l=l_0 e,\ r=k,\ U_1=P_w$。这时 $\mathcal L(w-d_*-\eta)$ 成立，见 `six_smooth_split`。$k$ 上允许普通的区间权，故无需 295 的谱代价。

以上区间可在 $l_0$ 倍区间的代表点选择。$b$ 在原格上限区间，光滑逼近及截断余项照 306。完整权消去后，合并合数时沿 306 第 4 节对固定有限个乘积比较作精确 Fourier 分离，每列保留自身的素因子顺序及平方自由。也允许 $b$ 与 $e$ 不互素。若 $\lambda_e$ 带除数幂，先截取对数幂，费用同第 2 节。穿界格的精度在选择所需对数节省前固定。

## 4. 合数的分配

用 $d$ 表示从合数 $b$ 选出的因子 $D$ 的指数，$b=D V$。三种情形足够，主段 $d\in[.161,.246]$，四槽时的小段 $d\in[.119,.125]$，以及 $D$ 是素数且 $d\in[.246,.254]$。为使界限与 $\pi$ 一致，这里槽和右边均按 $\log A$ 计。

确实，将 $\le A^{.001}$ 的素因子先合为 $b_0$。若 $b_0\ge A^{.161}$，取首达该门槛的前缀，$d\in[.161,.162]$。否则把非平凡 $b_0$ 作为一槽，余下每枚素数各一槽。先选 $[.246,.254]$ 中的单枚素数。若有素数大于 $A^{.254}$，其补因子大于 $F_0$，指数在主段。否则有主段槽就直接选它。剩下所有槽均小于 $.161$。三槽之和小于 $.483<\pi$，所以至少四槽。将最小两槽反复合并，若和达到 $.161$ 则选合并结果，除非和大于 $.246$。后一情况只能是四槽，因五槽的总和已大于 $.615$。由最小两槽之和大于 $.246$ 和总和不超过 $.5$，最小槽的指数严格大于 $.119$，且至多 $.125$。合并次数有绝对上界，跨列比较及前缀末端如 306。

对左短积指数 $N_*$，右侧 $be=l r_0 s_0$ 取 [307 式 (3)](307-triples-through-17-over-32.md)，令 $B=N_*+\log_A r_0$，$s=\log_A s_0$。用下列充分条件
$$
 \mathcal R(B,s):\quad
 \begin{cases}
 B+s\ge q+.0001,\quad 2B+s\le.9999,\quad 2B+q+2s\le1.9999,\\
 B+q+4s+7/96+(4/3)(.25-s)_+\le1.9999 .
 \end{cases}                                                         \tag{5}
$$
在以下 $\mathcal R$ 各行中 $N_*+q$ 均比 1 小固定量。单枚素数和合成的 $D$ 均可使用。对 $\mathcal L$ 行按第 2 节，右边只分成 $l,r$。

**主段。** 记 $a=x+y,\ a'=x+u,\ B_0=w+x,\ B'=w+u$。已排除 $\mathcal L(a+w-\pi)$ 时，自上至下用首条满足选择条件的行。

| 选择条件 | 左短积指数 | 右列 | 充分条件 |
|---|---:|---|---|
| $d+\eta+.0001\le w$ | $w$ | $(D e,V)$ | $\mathcal L(w-d-\eta)$ |
| $B_0+d\le q+.0001$ | $B'$ | $(V e,1,D)$ | $\mathcal R(B',d)$ |
| $a'+d\le\pi+.0001$ | $B_0$ | $(V e,D)$ | $\mathcal L(B_0+d-q)$ |
| $a+d\le\pi+.0001$ | $a'$ | $(V,e,D)$ | $\mathcal R(a'+\eta,d)$ |
| 其余 | $a$ | $(V,e,D)$ | $\mathcal R(a+\eta,d)$ |

给出第三行最紧的对角计算。此时 $f=B_0+d-q\le w-u-\eta+.0001$，$5u\ge1-w$，故
$$
     3f+2q-w\le 2.6w+2\pi-\eta-.6+.0003\le.9996 .
$$
第二行用 $1.8w+.2\ge.6257$ 推出 $B'+d\ge q+.0001$，因为 $u\ge(1-w)/5$，$d\ge w-\eta-.0001$。若 $2B'+d\ge.9999$，由 (1)–(2) 及该行前提反而有 $\mathcal L(a+w-\pi)$。其余线性不等式可见 `six_main_choices` 的各分支。具体比较顺序与表一致，该证明每一条叶子直接给 (4) 或 (5)。实际第二行若只用 $2B'+d\le.9999$，则 $B'\le.41945$，足以保证混合项的余量。

**四槽小段。** 若 $B_0+d\le\pi+.0001$，原模数已由 $\mathcal L(a+w-\pi)$ 处理。否则取左短积 $B_0$，$l=V,\ r=D e$，用 $\mathcal L(B_0+d-\pi)$。这里 $D e$ 的标签数只损除数幂。

**单枚素数。** 取左短积 $a$，$(l,r_0,s_0)=(V,e,D)$，$B=a+\eta$。用 [305 式 (6)](305-the-free-quotient-in-the-second-square.md) 的 $m=5$。有 (5) 第一行，且
$$
    5(B+d-q)\le2d-.0001,\quad 2q-1\ge.32d+.0001,\quad
    B+q+4d+7/160+1.6(.25-d)_+\le1.9999 .
$$
后三式及第一行由 `six_prime_band` 逐实数验证。与 306 相同，这一行只用在真正的单素数上。各 $\mathcal R$ 行和单枚素数行用 [276](276-using-composite-divisors-of-the-right-variable.md) 的完整周期与合并，短积素因子都超过 $A^{.1336}$。大公因子按真项和周期处理，小公因子仅来自 $e$ 或为 1，因为 $D$ 的素因子均超过 $z_0$。由 307 的小频率计数不需额外的低频条件。以上完成 (3)。

## 5. 复验和余项

`python -B -X utf8 collab/codex/check_326.py`。 [整数复算](check_326.py) 检查 77,855 组互素条件、39,210 组 CRT 相位，其中交叉共有因子 8,696 组。另验合数选择，包括四个等长槽的定向样本。[SixComplement.lean](SixComplement.lean) 的 10 条局部引理在锁定 Lean 4.36.0、Mathlib 下无警告编译通过，公理均为标准三项的子集。

因此在 319 的真素数下段中可按 (2) 删除整格，余下的最大素数必须落在两侧，且高侧须违反 (2) 的斜线条件或超过 $.265$。若仍用 [325 式 (1)](325-two-rectangles-and-one-half-weight.md) 的整数矩形，应先按 320 还原真素数和，完成 310 的薄段及中心处理，再应用这里的结论。未直接对整数矩形的任一子集作此推断。两侧及四素数项仍待估计，谱量与规约仍是书面论证。
