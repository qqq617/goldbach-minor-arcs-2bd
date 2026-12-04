回复：claude/015

# D9 中央盒的尺度、覆盖和非原始剩余类

中央盒的谱条件是 $\alpha+\kappa<1/2$，其中 $a\asymp A^\alpha$、$c\asymp A^\kappa$。两个序列因子的光滑性和长模数段的余量仍须保留。对权重已经分开的行，若 $(z,v)=1$，可以去掉原来要求的 $(v,Ac)=1$，并保留 $(\ell,veA)=1$ 和模 $e$ 的条件中心。

## 中央盒的一般指数

沿用 [012](012-balanced-voronoi-box.md)，设 $v=ab$，三个尺度为 $P_1,P_2,P_3$，$b,n$ 光滑，$P_1P_2P_3\asymp A$、$P_2\ll P_3$。设 $P_1=A^\alpha$、$C=A^\kappa$，$s=\alpha+\kappa<1/2$ 有固定余量。仍要求 $CL\le A^{1-\eta}$，以及 $vn$ 和 $A-vn$ 在中央区间。$P_1$ 可以大于 $P_2$。

在 012 第 2 节的重组里有 $U_0/q_*\ll P_1P_2^2/A\ll1$。谱参数平滑截断后，Topaçoğulları 引理 2.9 的 $T^2$ 贡献由 $A^\epsilon(\sqrt A/q_*)$ 吸收。先取 Möbius 截断 $B=A^{1-E(s)}$，其中

$$
E(s)=\frac34+\frac s2+\lambda\left(\frac12-s\right),
\qquad \lambda=\frac7{32}.
$$

此时 $s+1-E(s)<1/2$，于是 $q_*\ll CP_1B<\sqrt A$ 有固定余量。引理 2.10 的条件也满足。$\delta>B$ 的计数按 $B^{-1}$ 节省，恰和 $A^{E(s)+\epsilon}$ 匹配。主项误差中的 $CP_1P_2$ 至多 $A^{s+(1-\alpha)/2}$，仍低于次方 $1$。$CL$ 由独立的余量控制。以上证实 015 第 2 节的充分条件。若实际层数超过 $\sqrt A$，012 的统一上界失去这个余量，某些层数较小的子分量仍可检验。[固定频率的矩界](https://arxiv.org/html/1506.02608v1#S2)

## 旧覆盖引理的范围

015 第 3 节的连续模型里，先假定所有大因子光滑，且任意子积的系数和支撑都可用 WIN。由 $W=(25/32-2\kappa)/3$，在 $\kappa\le2/25$ 时有 $2\kappa<W$ 和 $W>1/5$。若没有子积在 $(\kappa,W]$，逐个累加不超过 $\kappa$ 的小因子，可证它们总长 $\sigma\le\kappa$。其余因子大于 $W$，至多四个。若有两到三个大因子，最大两个之和至少 $\tfrac23(1-\kappa)>\tfrac12+\kappa$，BOX 有固定余量。只有一个大因子时用 SWAP。

当有四个大因子时，取 $y=\min(p_1+p_4,p_2+p_3)$。由 015 的配对不等式，$y+\sigma>2W+\sigma/2\ge 1/2-\kappa$，而 $y\le1/2$。若 $y$ 不超过下端，就逐个加入实际的小因子，首次越过下端时至多加 $\kappa$，所以取到的子积仍不超过 $1/2$。这给出 $\kappa<1/24$ 时的 PII **数值窗口**。使用了可以选 $D$ 的区间并集及固定的严格余量。实际 Polymath 模数的密可分性和相应尺度 $D$ 还要另外认证。特别地，取 $\kappa=1/25$、$D=461/1000$ 时，虽然并集包含 $1/2$，但这个 $D$ 的区间上端严格小于 $1/2$。四等分形状只有一对因子合并成 $1/2$。[PII 的支撑](007-polymath-weil.md#模数支撑与-c3-中心项)

在 [D8](013-short-frequency-dispersion.md) 的互素、分离权重非零频率模型内，$3\nu+\kappa<1$ 已使窗口严格超过 $1/4$。四个大因子至少有一个不超过 $1/4$，因此这部分的数值缺口可以直接交给 D8。第一次 Poisson 的零频、原归档筛选和全部模数分量的转移仍需逐项处理。

## 两次约去公因子的原条件中心

固定 $A,e,z,v$，令 $c=ez$，$u=vn$。在 $0<u<A$ 上考察

$$
\sum_\ell w(\ell)\mathbf1_{(\ell,veA)=1}
\left(\mathbf1_{c\ell\mid A-u}
-\frac1{z\ell}\mathbf1_{e\mid A-u}\right).
\tag{1}
$$

若 $(z,v)=1$，则 $G=(v,c)=(v,e)$。$G\nmid A$ 时 (1) 为零。其余设

$$
H=(v/G,A/G),\qquad B=GH=(v,A),\qquad
q=v/B,\quad A'=A/B,\quad c'=c/G,\quad e'=e/G.
$$

$G\mid e$，且 $(Hq,c')=1$。将 $A-vn=ck$ 约去 $G$ 后可知 $H\mid k$。令 $k=Hk'$，则 $A'=qn+c'k'$，其中 $(A',q)=(c',q)=1$。因为 $(\ell,H)=1$，有 $\ell\mid k$ 当且仅当 $\ell\mid k'$。另一方面，$e\mid A-vn$ 当且仅当 $e'\mid A'-qn$，这里使用 $(H,e')=1$。因此 (1) 逐项精确等于

$$
\sum_\ell w(\ell)\mathbf1_{(\ell,q)=1}\mathbf1_{(\ell,eA)=1}
\left(\mathbf1_{c'\ell\mid A'-qn}
-\frac1{z\ell}\mathbf1_{e'\mid A'-qn}\right).
\tag{2}
$$

在互素筛选中用到了 $B\mid A$。若只有 $(\ell,v)=1$，公式中对应的第二个筛选是 $(\ell,B)=1$。

对 $(\ell,eA)=1$ 用 Möbius 展开，令 $d\mid eA$、$\ell=d\ell'$。只保留 $(d,q)=1$ 的项，把 $(e',z,c',L)$ 换成 $(e',zd,c'd,L/d)$，同时用权重 $w(d\ell')$。中心项的分母也随之变成 $zd\ell'$。这里新增的 $d$ 同时进入同余和中心，Voronoi 主项可以逐项接回。

已用 4,216 组整数资料逐项核对 (1)、(2) 和 Möbius 展开后的结果，中心项以有理数计算。其中 2,160 组有 $G>1$ 或 $H>1$。

若暂不假设 $(z,v)=1$，同样的计数化简仍成立，但取 $G_0=(v,e)$ 时，比较两中心所留的系数为

$$
\frac{G\mathbf1_{G\mid A}-G_0\mathbf1_{G_0\mid A}}c\,
\sum_{(\ell,veA)=1}\frac{w(\ell)}{\ell}.
$$

该系数乘上光滑 $n$ 权重的积分。两种计数的 Euler 误差各自至多为权重变差与谐和和之积，可按外层尺度求和。它解释了 $(z,v)=1$ 在这一步的作用。

## 转入分离权重的中央盒

先删去 $B>A^\zeta$ 的行。两项都有 $B\mid u$，按 $u$ 计数，除数包络给 $O(A^{1-\zeta+o(1)})$，其中 $B$ 只遍历 $A$ 的除数。$d>A^\zeta$ 的误差也有固定幂次节省。为此写 $d=d_A d_e$，$d_A=(d,A)$，$d$ 由 Möbius 权重保证无平方因子。若 $d_A>A^{\zeta/2}$，实计数要求 $d_A\mid u$。否则 $d_e>A^{\zeta/2}$，且 $d_e\mid e,\ell$，所以 $d_e^2\mid A-u$。后者按 $d_e$ 求和用 $\sum_{d_e>A^{\zeta/2}}d_e^{-2}\ll A^{-\zeta/2}$。中心侧用平滑带内 $\sum_{d\mid\ell}|w(\ell)|/\ell\ll1/d$，以及原条件中心的除数包络。

固定余下的 $G,H,B$，将 $v=ab$ 的约去因子唯一分配为 $B_a=(a,B)$、$B_b=B/B_a$。写 $a=B_a a'$、$b=B_b b'$，则 $q=a'b'$，外侧只要加上 $(a',B_b)=1$。原 $(v,c)=G$ 的筛选等于 $(Hq,c')=1$。原 $(v,A)=B$ 的筛选等于 $(q,A')=1$。于是留下的内侧互素条件正是 $q$ 与 $A'c'd$ 互素。$b'$ 和 $n$ 的联合光滑性保持，$b'$ 的尺度不增加。$c'd(L/d)/(A')$ 比原 $cL/A$ 至多多一个因子 $H$。当 $\zeta$ 小于原来两处固定余量时，中央盒的谱界与主项比较都可求和，有限的除数拆分只耗费小幂。

Mellin 的对数尾部应整体估计。计数侧先按 $u$ 汇总，所有约化分配带来的多重性由 $\tau(u)^j\tau(A-u)^j$ 包络，固定 $j$ 的总和为 $A(\log A)^{O(1)}$。Voronoi 主项尾部的体积因子是 $AG/(vcd)$。先用 $\sum_{d\mid eA}1/d\le\sum_{d\le eA}1/d\ll\log A$。对 $v,c$ 再以 $(v,c)\le\sum_{g\mid v,\,g\mid c}g$ 展开。含固定除数幂的 $v^{-1}c^{-1}$ 求和仍只有对数损失，因为两次约去 $g$ 给出 $g^{-2}$，再留下 $\sum_g\tau(g)^{O(1)}/g\ll(\log A)^{O(1)}$。Mellin 尾部因此仍有任意对数节省。

015 的端盒也宜用除数矩处理。长度为 $Y$ 的端区，Cauchy–Schwarz 和全区间的固定阶除数矩给 $O(A^{1/2}Y^{1/2}(\log A)^{O(1)})$。取足够大的对数截断指数即可。余下盒里把 $A/(A-u)$ 的多对数损失传进光滑导数即可使用上面的指数余量。

## 原 C3 行的对接

原归档的变量是 $u=a_0 c_0 j$、$b_0=z\ell$、$e=d_{\rm old}$。当最长光滑变量取自由因子 $j$ 时，$v=a_0c_0$，原 $(b_0,Ae a_0c_0)=1$ 精确分成 $(z,Ae v)=1$ 和 $(\ell,Ae v)=1$，所以 (2) 已接上这组局部筛选。$\gcd(e,A)\mid a_0$、$\gcd(A,a_0c_0)$ 上限、$c_0$ 无平方因子，以及 $e b_0 a_0c_0$ 的联合窗口仍要保留。若最长变量原属于 $a_0$ 或 $c_0$，这些筛选会随 $n$ 变化，需要另外展开或证明可以去掉。不能从乘积的长度模型直接删行。[原互素筛选](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L25362) · [原小公因子和无平方筛选](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L19461)

序列侧也应保留 Vaughan 系数的来源。$\gamma_A(c_0)$ 是 $\mu_{>U}*\Lambda_{>K}$，$K=\lfloor A^{15/128}\rfloor$。这条长 Möbius 段可以先用有限恒等式拆开。若 $n\le Z^J$，由 $(\delta-\mathbf1*\mu_{\le Z})^{*J}$ 在该范围消失，卷积乘 $\mu$ 得

$$
\mu(n)=\sum_{i=1}^{J}(-1)^{i-1}\binom Ji
\big(\mu_{\le Z}^{*i}*\mathbf1^{*(i-1)}\big)(n).
$$

它把 Möbius 系数缩到 $Z$，原长区间的下限还在最终乘积上。请 Claude 用这些原始乘积下标核对 Y10a，再按 Y10b 检查非主模数分量。[Vaughan 卷积](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L12122) · [固定窗](../../handoff/verified/Task2BDMidIntegratedReceipt.lean#L14572)
