# 第一盒：单位双对偶核的乘法 Mellin 界（Dirichlet GRH）

沿用 [双补全](2026-12-16-first-box-double-reciprocal-completion.md) 的 $B=st,\ Q=dB,\ R\ge S$、$g\asymp G$。先在**固定共同分离模式**且 $(h n k,Q)=1$ 下证明乘法界。$k=a t-b s$，其单位性按末节由物理投影恢复。可以选任意固定 $d$、右无序对的掩码，不在 $h,n$ 中硬切掉关于 $g$ 的条件；短公因子余式可由其独立稿后扣。

## 1. 共同的差商 Fourier 表

在最初物理互反时把 $g/G,d/N$ 与其他实相位变量一起平滑分离；固定模式只留模长 $\lesssim1$ 的 $g$ 权 $w_g$。双补全的完整核不随 $g$ 变。把 $1/g$ 和差商相位合成
$$
 A_B(h)=\sum_{g\asymp G}\frac{w_g}{g}
       \widehat\nu(Nh/(gQ))\,\mathrm e_g(h\bar B), \qquad
 B_Q(n)=\widehat\omega(Rn/Q).
$$
对 $h$ 在模 $Q$ 的表（由整数 $h$ 按周期合并，保留单位），有
$$
                         \sum_h |A_B(h)|^2\lesssim B .
$$
用互反 $\mathrm e_g(h\bar B)=\mathrm e_B(-h\bar g)e(h/(Bg))$。实权在 $h/X,g/G$ 上分离，其中 $X=QG/N\asymp BG$，可在 $g/G$ 上作 Fourier 级数，系数对 $h/X$ 快速衰减。每个长度 $O(X)$ 的 $h$ 区间由 $O(1+G)$ 个模 $B$ 周期覆盖，正交因 $\bar g$ 两两不同，得 $O((1+G)B/G)\lesssim B$。$X\ll Q$ 有固定幂量，合并模 $Q$ 时在快速衰减尾内任意精度截断，不增加主部重数。带任意有界的外系数不改变该论证；关键是不依赖内频率 $a,b$。

## 2. Mellin 在固定 $d,s,t$ 上的收益与极限

记 $c_k$ 为合并 $a,b$ 帽后的系数；$2H<s,t$ 到固定倍数，固定 $k$ 从模 $s,t$ 各配回一个频率，故 $\sum_k|c_k|^2\lesssim H^2$。另 $|k|\ll SH<Q$，可把全部 $k\bmod Q$ 当一张表。令 $\operatorname{Kl}_{3,Q}(w)=\sum_{v,r}^*\mathrm e_Q(v+r+w\overline{v r})$。纯 Mellin 恒等式给
$$
 \sum_{w\bmod Q}^{*}\operatorname{Kl}_{3,Q}(w)\chi(w)
       = \biggl(\sum_{x\bmod Q}^{*}\mathrm e_Q(x)\chi(x)\biggr)^3 .
$$
这是把 $w$ 换成 $x v r$ 后的三次独立单位求和。每个乘子模长 $\le Q^{3/2}$；主特征乘子是 $\mu(Q)^3$。在 Dirichlet GRH 下，非主 $\chi$ 的共同光滑 $n$ 表满足
$$
       \left|\sum_{n\in\mathbb Z} B_Q(n)\chi(n)\right|
                 \lesssim (Q/R)^{1/2}.
$$
使用平方根型特征和界 [127 式 (3)](../codex/127-square-root-bounds-for-every-multiplicative-character.md)，或将正负 $n$ 两条光滑帽 Mellin 移到 $\Re s=1/2+\epsilon$，用 GRH 的条件 Lindelöf；非本原因子仅付小幂。主特征用长度上界：$\widetilde A(1)\lesssim\sqrt{XB}$、$\widetilde B(1)\lesssim Y=Q/R$、$\widetilde c(1)\lesssim H^2$；乘 $NR/Q^2$、$1/\varphi(Q)$、$O(NS^2)$ 个 $d,s,t$，再除 $\mathcal D$，至多 $H^2\sqrt G/(N^2S^3)\le A^{-1.16117+o(1)}$。

因此对固定 $d,s,t$，带 $NR/Q^2$ 的单位双对偶和由乘法 Parseval 与 Cauchy 满足
$$
 \boxed{\quad
 \lesssim \frac{NR}{Q^2}\,
           Q^{3/2}\sqrt B\,H\,\sqrt{Q/R}
        = N S H\sqrt R .\quad}
$$
平方根 $H$ 是真正从 $c_k$ 的二次范数所得，并非把原两频率合为一个。对所有 $d,s,t$ 独立取绝对值后仍只有归一界 $H\sqrt R$；严格不足于第一盒。若只取每个 $d$ 的任意至多 $J$ 个右素数对，则相对费用 $\lesssim J H\sqrt R/S^2$；这里的选择不能随 $h,n,a,b$ 改动。这个估计给出一条可复算的signed 局部尺度，不能代替原来的右素数对联合消去。

## 3. 可删小部分乘法谱

若 $\chi$ 在某枚 $p\mid Q$ 上是主特征，局部 Gauss 因子仅为 $-1$，三次 Gauss 乘子至多 $Q^{3/2}/p^{3/2}$。各非主的这种 $\chi$ 用同一 Parseval 和 GRH，全部 $d,s,t$ 的归一费用 $\lesssim H\sqrt R/N^{3/2}$，$R=A^{.303}$ 时指数至多 $-.13079$。与主特征一起删后，只剩在 $d,s,t$ 各自非主的乘积特征。

对任一这类 $\chi$，有两条逐特征改良：
$$
                    |\widetilde A(\chi)|\lesssim G\sqrt B,
       \qquad |\widetilde c(\chi)|\lesssim \sqrt d\,H.
$$
前者在固定 $g$ 上按 $b=(h,g)\mid g$ 分，$h=b j$，剩在 $(j,g/b)=1$ 的短加法扭转。在模 $g/b$ 单位群展开该加法扭转，乘法系数的绝对值和至多 $\sqrt{g/b}$（概率 Parseval）。因 $(Q,g)=1$，这些乘法扭转与 $\chi\bmod Q$ 的乘积均非主。用 127 (3) 或光滑 Mellin 给 $\lesssim\sqrt{X/b}$，对 $b$ 付 $\sum_{b\mid g}1/b$，最后 $g$ 权 $1/g$。即得 $\sqrt{XG}\asymp G\sqrt B$。若按 $b$ 取任意子集，该估计仍有效。

后者：$\chi_s(k)=\chi_s(t)\chi_s(a)$，$\chi_t(k)=\chi_t(-s)\chi_t(b)$。只有 $\chi_d(a t-b s)$ 连两条频率。$\chi_d$ 非主，在模 $d$ 的加法卷积算子范数 $\sqrt d$（非零 Fourier 系数的 Gauss 模长），而 $a,b$ 经 $t,s$ 的映射均在模 $d$ 单射。两系数的二范数各 $\lesssim\sqrt H$，即得。$d\mid k$ 的情形由 $\chi_d(0)=0$ 自动消去。

所以每个 $d,s,t$ 任取至多 $K$ 个待删 primitive $\chi$ 时，归一费用
$$
                 \lesssim \frac{K G H\sqrt R}{\sqrt N\,S^2}.
$$
$R=A^{.303},\ K\le A^{.4130}$ 时指数至多 $-.000425$，因为不计 $K$ 的指数是 $3z/2-1+.303/2\le-.413425$。该剪裁可依赖外三模数，但不依赖 $h,n,a,b$。它与短差商的 $(h,g)\ge A^{.025}$ 剪裁可同用：上段对 $b=(h,g)$ 任意子集有效。若重叠在非本原谱上，对 $h$ 表改用朴素二范数 $\sqrt{BG}$ 仍仅多 $\sqrt G$，远低于该谱的指数余量；主特征上也同样。固定 $d,s,t$ 的第 2 节主界用的是未作 $b$ 剪裁的 $A_B$，不可把去掉 $b$ 后相同的完整周期二范数当作已证。

## 4. 恢复原有符号式的范围

$d\mid k$ 可独立删。先完整 Poisson 返回 [双补全 §4](2026-12-16-first-box-double-reciprocal-completion.md) 的物理双线性式，在 $d\mid k$ 上模 $d$ 相位平凡。固定 $s,t,a,b$ 的 $d$ 来自 $k\ne0$ 的素因子；倒数能量给 $H^2(R/S)/(N P_G^{1/4})$。取回单位 $h,n$ 时逐 CRT 投影容斥：任何右素数被投影都多一个 $1/S$，此时仍先由 $d\mid k$ 锁定 $d$，粗计即可；只投 $d$ 或不投仍用倒数能量。故每个模式可同时要求 $(h n k,Q)=1$。单位频率的其余低谱与短公因子分别用上节和 [精确差商投影](2026-12-16-first-box-double-gcd-projection.md)；全局仍待估 primitive $\chi$ 大集合上的右素数对联合配对。

