# #478 另一个合法正比较：先约 g 的强左同余，剩谱层恰为真 L

在 [真实保留两外右列](2026-12-16-478-live-h5-retained-r-marked-k.md) 相同的原 #478(4) 高左低 D 格、恢复原有号权、相同 \(U=P_aP_bP_c,\ \ell=Ve,\ t=D\) 与 #306 实帽分离、第一次 Poisson 和原两数字单位轴付款下，改的是**第一次物理 Cauchy 以后扩大样本的定义**。新非负主式直接覆盖原真式，消掉另一个扩大中出现的附增 \(\sum_{a\mid(u,g)}\mu(a)\) 需要；不是旧分解的 \(a>1\) 项被估计或等于零，也不是改变原筛权或真样本。新谱式在四右皆新部分的真实层是 \(L=rr'st\)，所以已有的 \(a=1\) 真谱付款可用于此正比较相应频带；没有支付一般高 AP 导子、全纯顶带或整个 #478。

## 1. 先在真样本消 g，再作非负扩大

沿原样本 \(u\asymp N,d\asymp N,d=u-g\ell, g\ll_*F\)，右真素数 \(r,s\asymp S\)，\(\ell=Ve\) 为原真整数；原真 \((u,g)=1\)（u 每个左素因子远比 g 大）、\((g,r)=1\)，且所有真右 r,s 均不除 A。原 Cauchy 第二边正平方中的真相位由单位 \(X_r\bmod ur,\ d X_r\equiv Ag\bmod ur\) 给出，共同 \(x\bmod u\)。在真样本可**等价**写
\[
        (u\bar g_r-\ell)\,X_r\equiv A\pmod {ur},
        \qquad \bar g_r g\equiv1\pmod r.
\tag{1}
\]
因为 \(g u\bar g_r\equiv u\pmod {ur}\)，且真 g 与 ur 互素。乘 u 使 \(\bar g_r\bmod r\) 的任一整数提升在模 ur 上定义相同。模 u 则 (1) 要求 \(\ell x\equiv -A\bmod u\)。

**另定义扩大样本**：任取 \(u>0,\ g>0\) 在原平滑 u 范围和原 \(g\ll_*F\) 倍段，\(\ell\in\mathbb Z,\ d=u-g\ell\)，用 \(w_1(u/N)w_2(d/N)\ge0\) 覆盖原 u,d（任取标准非负紧帽），取每个 \((x,u)=1,\ \ell x\equiv -A\bmod u\)。原已经分离给另一 Cauchy 边的原左标签不再用来限制此正和。真 r 仍要求 \(r\nmid d\)，定义 \(X_r\) 为 (1) 的唯一提 x 到模 ur；许可 \(r\mid u\)。证明：模 u 已成立，写 \(X_r=x+u j_r\)，因为 \(g(u\bar g_r-\ell)\equiv d\bmod r\)，系数在 r 上单位，提升方程在 \(j_r\bmod r\) 唯一。且该提升必为单位（r 上 \((u\bar g_r-\ell)X_r=A\)）。若 \(r\mid u\)，由 \(r\nmid A\) 及 \(\ell x\equiv-A\bmod u\) 得 \(r\nmid\ell\)，所以 \(r\nmid d\) 自动；不调用需要 \((u,r)=1\) 的 CRT。最后仍在每个物理内槽要求 \(s\ne r,\ (s,u)=1\)。由 (1) 乘 g 得 \(d X_r\equiv Ag\bmod {ur}\)，但在人工点上**不反推** (1)；尤其绝不假设 \(d,g\) 与 u 互素。

带原分离实模式 \(b_{s,\xi}\) 和有界 \(\lambda_r\) 的新正量为
\[
 \mathcal W^\sharp=\sum_{u,g,\ell,x}
    w_1(u/N)w_2((u-g\ell)/N)
   \left|\sum_{\substack{r\\r\nmid d}}\lambda_r
       \sum_{\substack{s\ne r\\(s,u)=1}}\sum_{(\xi,rs)=1}
            b_{s,\xi}e_{ur}(\xi X_r\bar s)\right|^2 .
\tag{2}
\]
旧真物理样本在 (2) 各保留原一份，因 \(d=u-g\ell\) 决定 \(\ell\)，(1) 真等价。故原有号 \(|\mathcal R|^2\ll_* N^2\mathcal W^\sharp\) 的原 Cauchy 第一因子、所需 \(\mathcal W^\sharp\ll N^2 S^4 A^{-\delta}\) 不变。旧扩大 \(dx\equiv Ag\bmod u\) 加 \((u,g)=1\) 是不同正量；不能逐项识别两个耦合。

## 2. 非单位人工点、全部物理重合和原样本质量

记 \(b_0=(u,A)\)。单位 x 的 (1) 模 u 强制 \((\ell,u)=b_0\)，每个 \(\ell\) 至多 \(b_0\) 个 x。固定 u,g 时 \(\ell\) 在长 \(O(N/g)\) 的区间，故总质量 \(O(N/g+b_0)\)。\(\sum_{u\asymp N}(u,A)\ll_*N\)，合计 \(O_*(N^2)\)。若 \(d\mid Ag\)，固定 u,g 的可能 d 只有除数级，每个 d 至多 \(b_0\) 个 x，故坏样本 \(O_*(NF)\)。这些都不需要 d 或 g 在模 u 可逆，\(\ell=0\) 若存在只能在此坏类。

这里给与旧绝对重合付款兼容的直接验证。设整数代表 \(x\) 固定，\(D=(dx-Ag)/u\)，它为整数，因为 (1) 已乘 g。对每个 r、s 真槽，记 \(z_{r,s}=\sum_{(\xi,rs)=1}b_{s,\xi}e_{ur}(\xi X_r\bar s)\)。在一个分离 smooth 数字模式 \(b_{s,\xi}=\beta_s\psi(\xi/H)\) 内，精确按 \(\xi,r\mid\xi,s\mid\xi,rs\mid\xi\) 四支作加法 Poisson：
\[
 z_{r,s}=\beta_s H\sum_{j\in\mathbb Z}
       (1_{r\mid D+d j}-1/r)(1_{s\mid x+u j}-1/s)
       \widehat\psi\left(-\frac{H(j+x/u)}{rs}\right).
\tag{3}
\]
例如全 \(\xi\) 支：\(X_r\bmod ur\) 代表所有 \(x+u j\) 且 j 在 \(j_r\bmod r\)，与 s 同乘补整数后只有 \(s\mid x+u j\)；完全和的 Poisson 给 H。四个支分别是这两个同余、第一同余乘 \(1/s\)、第二同余乘 \(1/r\)、全部 j 乘 \(1/(rs)\)。因为 \(d\) 在 r 上单位，\(r\mid D+d j\) 恰是 \(j\equiv j_r\bmod r\)：\(d(x+uj)-Ag=u(D+dj)\)，即便 \(r\mid u\) 可直接除整数 u，唯一性已证。若原有有限 Fourier 模式，按归一光滑导数后的 Schwartz 大罩合计；不把离散 s 权假作光滑。原 \(\xi=0\) 在四支严格互消。

右 Schwartz 宽 \(R\asymp S^2/H<S\) 有严格固定幂余量。固定 r 时 \(\sum_s|z_{r,s}|\ll_*H\)：\(x+uj\ne0\)（x 真单位），每 j 的 s 整除项只有除数级，背景 \(\sum_s1/s\ll1\)；固定 r 的 j 同余稀于宽 R；背景 \(1/r\) 同样可付。固定 s 且 \(d\nmid Ag\) 时 \(\sum_r|z_{r,s}|\ll_*H\)：此时每个 \(D+d j\ne0\)，r 用相同除数计，j 的真 s 同余唯一（因 \((u,s)=1\)），背景 \(1/s\) 截同样宽。Schwartz 尾用原任意小幂截到 \(R A^\epsilon<S\) 或直接 dyadic 加权，所有整数大小在固定幂内。在 \(d\mid Ag\) 只需前一个行界，整行 \(\sum_{r,s}|z_{r,s}|\ll_* S H\)。于是原有 \(r=r',s=t,r=t,s=r'\) 任一物理重合**包括其交集并集**绝对付
\[
        O_*(N^2 S H^2+NF S^2H^2).
\tag{4}
\]
例如前两式平方按同 r 的行和或同 s 的列和；后两式各固定共享 p，乘 p 的相应行/列和，允许所有其余标签；任意交集就是该绝对和子集。预算比 \(H^2/S^3\) 与 \(F H^2/(N S^2)\) 逐原角严格负。\(r\mid u\) 即便额外标记也可按这前两个方向付款（固定 u 只有除数级 r）。不调用原截去的谱窗之符号来付款 (4)。

## 3. ℓ-Poisson 恰回原 \(k,g,n\) 三列而无附加 a

只留四枚真右两两不同。写 \(P_o=rr',\,Q=st,\,L=P_o Q,\,c=uP_o\)。两个真 X 提升在共同 x 上等价于唯一 \(X\in(\mathbb Z/c)^\times\)，因为 \(\mathrm{lcm}(ur,ur')=urr'\)，甚至 u 含 r 或 r′；相应两个 (1) 恰等价于
\[
            \ell\equiv u\bar g_{P_o}-A\bar X\bmod c .
\tag{5}
\]
反之 (5) 给原模 u 的 x 条件及两个强提升，并自动给 r,r′ 上 d 单位（乘回 g 看 (1)）；既无缺失也不多计 X。由于 \((Q,c)=1\)，两内列数字 \(\xi,\zeta\) 相消的确切右相位 \(e_c(n\bar Q X)\)，\(n=\xi r't-\zeta r s\)：第一 \(\xi r'\bar s\) 减第二 \(\zeta r\bar t\)，乘 Q 即 n。原两数字本地单位保证 \((n,L)=1\)；\(n\ne0\)。

约定 \(\widehat w(y)=\int w(x)e(-xy)\,dx\)。令 \(\ell_0\) 为 (5) 的类，直接 Poisson
\[
 \sum_{\ell\equiv\ell_0(c)} w_2((u-g\ell)/N)
 =\frac{N}{gc}\sum_{k\in\mathbb Z}\widehat w_2(kN/(gc))
              e_c(-k\ell_0)e(ku/(gc)).
\]
\(\ell\mapsto (u-g\ell)/N\) 即给 \(N/g\) 与这个实相位，未置真 d 或 g 在 u 中可逆。代 (5) 之后
\[
 e_c(-k\ell_0)e(ku/(gc))
 =e_c(Ak\bar X)e_{P_o}(-k\bar g_{P_o})e(k/(gP_o))
 =e_c(Ak\bar X)e_g(k\overline{P_o}).
\tag{6}
\]
最后是 \((g,P_o)=1\) 的精确加法倒数互反（g=1 同样）。因此四异几何核就是旧 [marked-k 式 (1)](2026-12-16-478-live-h5-retained-r-marked-k.md) 的
\[
  \frac{N}{c}\sum_{g\ll F}\frac1g
       \sum_k\widehat w_2(kN/(gc))e_g(k\overline{P_o})
       \sum_{\xi,\zeta} b_{s,\xi}\bar b_{t,\zeta}
                    \operatorname{Kl}_c(Ak,n\bar Q),
\tag{7}
\]
**但完全没有 \((g,u)=1\) 的条件**。理由不是删旧有号筛，而是新正比较先选强 (1)。原真 \(\alpha_k\) 的 \(e_g(k\overline{P_o})/g\) 及两个原数字/β 实帽没有变，无额外与 u 相关的离散细分。\(k\lesssim_*G S^2\) 的真尾仍由 \(c\asymp N S^2\) 的同一 \(\widehat w_2\)；原几何 \(\sqrt Q\,c\) 尖点给外因子 \(N\sqrt Q\asymp NS\)，同一个 \(\mathsf Z^2\asymp K z/(F S^2)\)，\(z=|n|/(H S^2)\)。四标签数与 \(N^2 S^4\) 目标未变化。

## 4. 真 k/n 支撑、p 共享素数幂和用到的范围

零 k 按旧 Ramanujan 界；此时 n 真单位于 \(P_o\)，即使 u 含外 r，也有 \(|c_c(n\bar Q)|\le (u,n)\)（重次外素的相应局部因子甚至零）。先删非零 k 的标记 \(B\mid P_o,D_1\mid Q,\ B D_1>1,\ B D_1\mid k\)。若标到外 \(r\mid u\)，在 \(r^{v_r(u)+1}\) 上一指标非单位、另一指标单位，\(x\mapsto x+r^{v_r(u)}\) 的平移平均严格零；若不标共享外素，则逐旧 CRT 从外标记降为 n 单位 \(-1\) 因子，固定尖点基层仍 \(L/D_1\)。无 a 分解需要。只留原 \((u,Q)=1\) 的实际尖点门及必要的内标记单位条件；外未标记 r 允许在 u 中，谱模 \(c=uP_o\) 原就允许任意倍幂。含外共享在新正和中从开始就允许，所以不用在已经签名/删 k 后再误用非负性补入。真实 k 标记的余量沿旧 marked-k，无额外付费。

接着保持真 k 单位，使用 [恢复数字轴和真零扭转](2026-12-16-478-live-h5-retained-r-beta-voronoi-zero.md) §§2–3。对真非零 n 标记，若标到共享外 r，交换两指标仍同一真素数幂平移为零；否则旧复缩放和精确 IE 原样。真 \(n=0\) 未补，只恢复所有数字 \(n\ne0\)，故 β 的 h-Poisson 是原全 smooth。真短 raw、双局部均值、真右非单位对偶及连续/旧谱付款按原 \(a=1\) 的相同 \((k,n)\) 和相同几何使用，不能叠另一分组的掩码。新无标记基准尖点层**从一开始就是 \(q_*=L\)**，无需另处理同一几何式里面不存在的 a>1 源。原 \(\alpha\beta\) 的实际长单位余项依旧存在，尤其一般高 AP 导子及未列真正全纯顶带；故这是对原 #478 的一个严格更便于谱比较的替代正归约，不是结论。

[Exact artificial lifts (incl. r|u), reciprocity, two-center conditions, and endpoint check](check_478_retained_r_strong_left_poisson.py).
