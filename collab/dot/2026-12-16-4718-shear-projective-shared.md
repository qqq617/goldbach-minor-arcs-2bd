# 47.18 单频短带的对偶 Gram：全部外模数共素因子项支付

只用[单频剪切](2026-12-16-4718-native-shear-one-frequency.md)原真行、相同正放大后、相同共帽的短频能量充分条件。这里支付的是其**对偶** Gram 中两个外模数共享任一素因子的全部项（含完全相等模数）；不是原变量 W 中的内槽等同、样本角色振幅剪切或全原 47.18。真正互素外模数的有号项仍未估计。

## 1. 精确单位补偿就是本原射影表

记外模数 \(c=ur,\ r=v_0p_0,\ c\asymp C=NS\)，三个真素数来自两两不交的尺度，保留 \((A,c)=1\)。短频 \(\mathcal I_c\) 只取 \((m,c)=1,\ |m|\ll (C/L)A^{o(1)}\)，在 Schwartz 尾先截短后模 c 无重数。右有理标签是 \((Q,\kappa)\in\mathcal A\)，其中 \(Q=st\asymp S^2,\ 0<|\kappa|\ll SH,\ (\kappa,Q)=1\)。原 b 系数表来自互素内对，有 \(\sum|b_{Q,\kappa}|^2\ll_*(SH)^2\)。同一有理标签的内槽表示先合成 b；不是对表示逐份再做对偶。既定单位筛 \((Q\kappa,c)=1\) 可写进局部行。

令 \(\omega_{c,p}=(c/p)^{-1}\bmod p\)。对 \([Q:\kappa]\in\mathcal L_c\)，在每个 \(p\mid c\) 上令 \(z=\kappa/Q\bmod p\)（有限斜率），定义
\[
 K_{c,p,m}([Q:\kappa])=
 \begin{cases}
 p^{-1/2}\left(S_p(m\omega_{c,p},-A\omega_{c,p}z)-1/(p-1)\right),
                                            &z\in\mathbb F_p^\times,\\
 0,                                         &z=0,\infty .
 \end{cases}                                                     \tag{1}
\]
这里 \(S_p(m,z)=\sum_{t\ne0}e_p(mt+z/t)\)。由 \(m\omega_{c,p}\ne0\)，有 \(\sum_{z\ne0}S_p(m\omega_{c,p},-A\omega_{c,p}z)=1\)；因此 (1) 在**完整** \(\mathbb P^1(\mathbb F_p)\) 上零均值。乘积 \(K_{c,m}=\prod_{p\mid c}K_{c,p,m}\) 是相对于 \(c\) 的逐坐标零均值表。它正是单频稿 §4 精确单位补偿的 \(\mathcal K\) 核除以 \(\sqrt c\)，没有丢掉非单位输出筛，也没有多一个 A。必须保留 (1) 的补偿才能使用本原射影大筛；单频稿对 raw 核的标量付款不是逐列等同。

任取短频系数 \(a=(a_{c,m})\)，设
\[
 f_c(\lambda)=\sum_{m\in\mathcal I_c} a_{c,m}\overline {K_{c,m}(\lambda)},
 \qquad E_c(f_c)=\frac1{J_c}\sum_{\lambda\in\mathcal L_c}|f_c(\lambda)|^2,
 \quad J_c=\prod_{p\mid c}(p+1).
\]
则
\[
                   E_c(f_c)\le \frac c{J_c}\sum_m|a_{c,m}|^2.    \tag{2}
\]
确证：先在 \(z\bmod c\) 用未补偿的 \(S_c(m,-Az)/\sqrt c\)；按 t 的 Fourier 变换乘单位指示，再由 \(t\mapsto t^{-1}\) 重排并作第二次 Fourier 变换，得到算子平方范数 \(\le c\)，利用短 m 在模 c 无重数。最后每个 p 的有限斜率上正交投影到「在零点取零、全部单位斜率上的和为零」，再在无穷远填零。原始局部行在单位斜率的均值恰 \(p^{-1/2}/(p-1)\)，故得到 (1)。单位投影的张量积是收缩，证 (2)。

作为精确对偶充分条件，只需估
\[
 \sum_{\alpha\in\mathcal A}\left|\sum_c f_c([\alpha]_c)\right|^2
       \ll C^2 A^{-\gamma}\|a\|_2^2,\qquad \gamma>.003989 .        \tag{3}
\]
这是原单频稿式 (4) 的规范化算子充分条件；由对偶及 (2) 前的 \(\|b\|_2^2\) 界，给未规范化 \(\sum_{c,m}|\mathcal K_c^\circ(m)|^2\ll_* C^3 (SH)^2 A^{-\gamma}\)。联合真实 \(B_r\) 的 Cauchy 后 \(W/(N^2 S^3)\ll_*A^{(\mathfrak m-\gamma)/2}\)，\(\mathfrak m=2h-\sigma\le.003989\)。不能把先前逐角色（或逐 m 系数）振幅剪切带入 \(f_c\)；这里始终是相同的完整本原表。

## 2. 固定共同因子并保留原标签

记 \(D=S^3H\)。实际 \(\alpha=(Q,\kappa)\) 的本原整数方向落在一个面积 \(\asymp D\) 的零心伸缩椭圆内（取单位行列式实形及半径平方 \(\asymp D\)）。\(Q>0\)，所以模 \(\pm1\) 方向没有两重。对任一非空外槽子集，固定所标槽的实际素数乘积 \(b\mid c\)。在原标签 \(\mathcal A\) 上比较这个**正平方**：
\[
 \sum_{\alpha\in\mathcal A}
      \left|\sum_{c:\,b\mid c} f_c([\alpha]_c)\right|^2
          \ll_* (D+C^2/b)\sum_{c:\,b\mid c}E_c(f_c).              \tag{4}
\]
这正是 [#569 式 (2)](../codex/569-conditioning-on-common-projective-lines.md) 与 [#570 式 (1)](../codex/570-a-squarefree-projective-large-sieve.md) 的一项实例（亦可用 [#571 式 (2)](../codex/571-primitive-components-at-prime-powers.md)）。复核尺度与数目如下。

先按固定的 \(\lambda\in\mathcal L_b\) 分；同时在每个 \(p\mid b\) 落在指定直线上是一个满射到 \(\mathbb Z/b\mathbb Z\) 的核条件，所得整数格指数 b。取正行列式基矩阵 \(L_\lambda\)，写 \(\alpha=L_\lambda w\)；\(\alpha\) 本原意味着 w 本原（若整数 \(d>1\) 同时整除 w 两坐标则也整除 \(\alpha\)）。在 \(c/b\) 每个素轴上 \(L_\lambda\) 可逆，固定 \(\lambda\) 后其射影置换保存逐坐标零均值。于是用 \(c/b\asymp C/b\) 的射影大筛。若原形为 \(B\) 且半径 T，拉回形为 \(BL_\lambda/\sqrt b\)（行列式 1），半径 \(T/\sqrt b\)，故新面积为 \(D/b\)。允许放进格中原标签以外的本原 w，因为此时是正平方；固定的 \(\lambda\) 在新增点上仍由原切片给出，不拿新增点的非本原模 b 值替换之。按 \(\lambda\) 合计的切片能量确切为 \(J_b E_c(f_c)\)，所以付出的系数是
\[
      J_b(D/b+(C/b)^2)\ll D+C^2/b .
\]
不是放大后再对 \(\lambda\) 多乘一次 b。少数尺度带各用一次 Cauchy，模 1 的完全固定 c 也由本原方向计数覆盖。

现在只在固定的非空槽型内合计 b；每个 c 恰出租一次（固定槽实际标签），且所有真实 b 至少为小短素数尺度 R。由 (2)–(4)，整个槽型的正平方 \(\ll_* (D+C^2/R)\|a\|_2^2\)。展开其原 \(\mathcal A\) 上的平方，与 Gram 中逐槽指定两个 c、c′ 同素数**精确等同**。用三槽的 \(2^3-1\) 个非空子集做容斥，故任何共素因子的并集总贡献亦绝对不超过常数倍此界，含 c=c′。不能用一个扩大 \(\mathcal A\) 后的有号平方去作此等同；扩大只发生在各个正项的界 (4) 中。三个尺度槽两两分开，因此没有漏掉跨槽相等。

独立角点以 \(10^{-6}\) 为单位：
\[
 \max(\log_A(D/C^2))=-.008839,\quad
 \min\log_A R=.059684,\quad \max\mathfrak m=.003989.
\]
所以共因子并集归一到 \(C^2\|a\|_2^2\) 后最多 \(A^{-.008839+o(1)}\)，严格够用，譬如在 (3) 取 \(\gamma=.004000\) 时它有 .004839 差。见[有限补偿、格和整数角点检查](check_4718_shear_projective_shared.py)。

## 3. 留下的有号不等式

同一个能量条件 (3) 剩下的是在**原集合** \(\mathcal A\)、原 \(f_c\) 的二次型
\[
  \sum_{\alpha\in\mathcal A}\;
     \sum_{\substack{c,c'\\(c,c')=1}}
        f_c([\alpha]_c)\overline {f_{c'}([\alpha]_{c'})}
       \ \ll\ C^2 A^{-\gamma}\|a\|_2^2.                           \tag{5}
\]
这是实数，只需单边上界，不要求分项绝对值。可以在做正平方比较时改用 #520 的椭圆径向大帽，从而得到另一个充分条件；不能直接对带原标签的 (5) 使用径向换长。若选大帽，#567/#570 的反号换长径向尺 \(T'\asymp C^2/\sqrt D\)；其对偶侧同模数能量的面积 \(T'^2\) 乘回 \(D/C^2\) 后是 \(C^2\)，并**没有**被第 2 节的小量自动付出。还需在该侧利用特有短 m 子空间做到去掉其对角后的带号估计，或直接完成 (5)。一般射影大筛的上界 \(D+C^2\) 本身不闭合。

