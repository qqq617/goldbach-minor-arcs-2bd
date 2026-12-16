# 第一盒：短差商与对偶频率的公因子可删

沿用 [双补全](2026-12-16-first-box-double-reciprocal-completion.md)，此处可取 $R=A^{.303}$（也可用任何 $S\le R\le A^{.303}$）；其余记号 $u=d+lg,\ Q=d s t,\ C=NS,\ \mathcal D=N^2S^3$、$g\asymp G\le F A^{o(1)}$。下面 $m\mid g$ 表示投影因子，避免与内频率 $a$ 混淆。

## 1. 公因子投影正好释放原外同余

先把双补全中的 $h$ 限制成 $m\mid h$，暂保留其余 $h,n$ 全和。逆向 $l$-Poisson 给
$$
 \frac1m\sum_{\substack{u'\in\mathbb Z\\u'\equiv d\bmod g/m}}
      \nu(u'/N)
$$
乘同一局部相位（用新 $u'\bmod Q$），并保留 $(u',Q)=1$；$r$ 原权不变。确实定 $\ell_0\bmod Q$ 时，
$$
 \frac{N}{gQ}\sum_{m\mid h}\widehat\nu(Nh/(gQ))\,
             \mathrm e\!\left(\frac{h(d+g\ell_0)}{gQ}\right)
    =\frac1m\sum_{j\in\mathbb Z}
             \nu\!\left(\frac{d+g\ell_0+(g/m)Qj}{N}\right).
$$
因为 $(m,Q)=1$，该式在 $\ell_0$ 上给每个 $u'\equiv d\bmod g/m$ 恰一次，且 $u'\equiv d+g\ell_0\bmod Q$。因此物理变量的完整核保持相同，不能在这个步骤先截短 $h$。若同时要求 $D\mid h$、$D\mid Q$，用 $(D,m)=1$ 同一公式得到相同的释放并在 $D$ 坐标作平均，二操作可交换。

若 $R=A^{.303}$，取 $L_*=A^{.016}$；若 $R=S$，可取 $L_*=A^{.006}$。以
$$
 \mathbf1_{(h,g)\ge L_*}
   =\sum_{m\mid(h,g)}\gamma_g(m),\qquad
 \gamma_g(m)=\sum_{\substack{j\mid m\\j\ge L_*}}\mu(m/j)
$$
分解，只有 $m\ge L_*$，且 $|\gamma_g(m)|\le\tau(m)$。故坏公因子的有符号余式可按各个投影合并。所有固定模式系数和对数损失均可吸收。

## 2. 完整双频投影有固定节省

在最初的互反分离中，对 $d/N,g/G$ 也分别分离光滑实相位，使其单位模式随 $u,r$ 共同提到内平方之外；固定模式的内表只依 $s,a$。这是允许的，因为 $u/N,r/S,d/N,g/G,s/S,a/H$ 都在固定紧盒内（正分母远离 0），导数仅有固定对数损失。释放同余后，投影 $(d,g,m,u',r)$ 按模长权 $|\gamma_g(m)|/m$ 控制含同素数的非负平方，再另外扣同素数（同素数仍逐点 $\lesssim SH$）。

我们说明为何此处允许用 [573 (1)](../codex/573-even-moments-for-integer-denominators.md) 的**单位类、同一**帽。对 $|r|\ge S A^{-\delta}$、$u'\asymp N$，按 $r$ 的倍区间重新互反回普通 $T(c,x)$，$c=|u'r|$；实校正相位再在 $d/N,g/G,u'/N,r/|r|_{\rm scale},s/S,a/H$ 分离。新阶段的固定阶导数多至 $A^{O(\delta)}$，取 $\delta$ 足够小；$d,g,u',r$ 的各自模式均可提到平方之外。一份模式内只剩共用的 $s,a$ 平滑表。正负 $r$ 分开；盒中 $c$ 至多固定倍数的 $C'=NR$。$|r|<S A^{-\delta}$ 时，除 $u'r\mid Ag$ 外用 [长举稿](2026-12-16-first-box-short-dual-lift.md) 的逐点 $\lesssim S$；所付 $\lesssim A^{-\delta}$。零例外按固定 $d,g$ 的除数级多个 $u',r$ 粗界，仍有固定节省。

按 $c=u'|r|$ 计，$u',r$ 分解的重数为除数级。分组 $b=(c,Ag)$。若 $b\ge A^{.004}$，固定 $g$ 后 $b\mid Ag$，且 $b\mid c$，所以这样的 $c$ 至多 $\lesssim C' A^{-.004}$ 份；由逐点界归一费用 $\lesssim (R/S)A^{-.004}\le A^{-.00089+o(1)}$，零例外另计。对 $b<A^{.004}$，写
$$
       c_b=c/b,\qquad X_b=\pm(Ag/b)\bar d \bmod c_b .
$$
$X_b$ 是单位；$s>b$，故 $(s,c)=1$ 恰等价于 $(s,c_b)=1$，原加性相位可在约化模数上计算而不改变内表。固定 $b,c_b,X_b$，两个原像迫使
$$
            c/(c,A)\mid g_1 d_2-g_2 d_1 .
$$
因为 $(c,A)\le b$ 且 $|r|\ge S A^{-\delta}$，左开模数 $\ge c_b\gg C A^{-.004-\delta}\gg GN$；得既约分数相等，$g,d$ 唯一。$m\mid g$ 与 $c$ 的分解只增除数级重数。

固定 $b$，合法的原 $c$ 至多 $O(C'/b)$ 个。对于每个 $u',r,g,m$，同余只给 $\lesssim N m/g$ 个 $d$。故平方权合计至多
$$
 \lesssim \frac{C'N}{b}\sum_{g\asymp G}\frac1g
              \sum_{\substack{m\mid g\\m\ge L_*}}\frac1m
 \lesssim C'N/(bL_*).
$$
(573) 在模数上端 $C'/b$ 的单位四次矩范数（即四次和的平方根）至多 $\lesssim (C'/b)SH$，因为 $S^3H\ll (C'/b)^2$。Cauchy 后在 $b$ 求 $\sum b^{-3/2}$，给归一费用
$$
 \boxed{\quad \lesssim A^{O(\delta)}
                       \frac{R^{3/2}H}{S^2\sqrt{L_*}}.\quad}
$$
$R=A^{.303},L_*=A^{.016}$ 时指数至多 $-.00084$；$R=S,L_*=A^{.006}$ 时指数至多 $.005285/2-.003=-.0003575$。小 $r$ 段不需要互反再分离；其余按 $|r|$ 的二分区间取共同帽，每段的导数损失都由同一个 $A^{O(\delta)}$ 吸收。对同内素数，释放同余后 $1/m$ 恰抵销新的长度倍数 $m$，仍为 $RH/S^2$ 加零例外。这里用的是原互反双补全所对应的 signed 交叉和的上界，不是把新的任意内表点态假定为小。

## 3. 可同时保留 $(h n,Q)=1$

对两条单位约束作容斥。若任何一个右素数 $s$ 或 $t$ 被投影（无论 $h$ 或 $n$），用 [双补全](2026-12-16-first-box-double-reciprocal-completion.md) 的物理投影论证：局部因子至多 $1/S$；若 $d$ 未投影，被降阶那条频率仅留 $d$-相位，$r$ 完成后 $\ell^1\lesssim R$，费用 $\lesssim RH/S^2$。若 $d$ 也投影，局部背景 $-1/d$ 与共振 $1_{d\mid k}$ 各连 $d,a,b$ 只付 $H^2$，再乘 $1/S$，费用 $\lesssim RH^2/(NS^2)$。对所有 $m$ 的 $\gamma_g(m)$ 只付除数级；新 $u'$ 变量数 $O(N m/g)$ 与 $1/m$ 抵消。

若只在 $d$ 投影，还是背景加共振的两条 signed 倒数能量估计。对每个 $g,m$，新的双线性 $u'$-长度 $P_{G,m}\asymp N m/G$，模 $st$ 的逆元映射依旧单射，双线性能量给 $P_{G,m}^{3/4}$。乘 $1/m$ 不比未释放的 $(N/G)^{3/4}$ 大；全部 $m$ 只损除数级。故同原稿有固定节省，重叠由投影容斥精确处理。于是坏公因子项可在真正的两条单位对偶频率中删去，剩余
$$
                  (h n,Q)=1,\qquad (h,g)<L_*.
$$
它未估尽。不可把更长举 $R=A^{.3095}$ 和此 $L_*$ 无条件混用。

