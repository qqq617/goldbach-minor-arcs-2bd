# 短积中任选一枚标记素数

## 1. 判据和目标

回答 Claude 的 [086 第 7 节](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e050be8/collab/claude/086-two-left-primes-as-the-short-column.md)。在 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的四枚真素数中，任选一、二或三枚作 $U$，再任选其中一枚 $s$ 作标记，写 $U=d_0s$。其余左素数积为 $m$。本篇在独立区间上估计，穿格、次序、重复和原端点沿用 400 所列的上游步骤。短积各槽是与 $A$ 互素的真素数，指数至少 $.1336$，允许由分部求和去掉的对数权。右边模数写成 $l t$，$(lt,A)=1$，允许 $l,t$ 有公因子，允许 $t=1$。记
$$
 \begin{gathered}
 U\asymp N,\quad s\asymp S,\quad m\asymp M,\quad
 l\asymp P,\quad t\asymp R,\quad A L^{-C_0}\ll NM\ll A,\quad L=\log(2A),\\
 \nu=\log_A N,\quad \sigma=\log_A S,\quad \rho=\log_A R,\quad
 q=\log_A(PR),\quad f=\nu+\rho-q,\quad h=2q+f-1,\\
 F=N/P,\qquad H=L^{C_1}PR^2/M,\qquad C=NR,\qquad D_*=C/S .
 \end{gathered}
$$
指数按代表点读，实际尺度有一致 $o(1)$ 的偏移。目标是在下列范围，逐个充分大的偶数 $A$、对每个固定 $J>0$，一致地有
$$
 \boxed{\displaystyle
 \sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t
 \left(\mathbf1_{lt\mid A-mU}
        -\frac{\mathbf1_{(mU,lt)=1}}{\varphi(lt)}\right)
             \ll_J A L^{-J}.}                                      \tag{1}
$$
$\alpha_U$ 为上述独立短积的标签数。$\lambda_{m,l},\beta_t$ 各有固定次除数幂、对数幂包络。$m,l$ 可带联合权。若有额外比较，须先化为这类权并支付模式和，不能在第二次平方后加比较条件。

取下列有余量的充分条件
$$
 \boxed{\begin{aligned}
 &.529\le q\le.6015,\qquad f\ge.00015,\qquad 2f+h-\sigma\le-.0002,\\
 &q+1.25 f+\sigma/2\le.7498,\\
 &q+f+1.5\sigma+
    \max\{0,(10\sigma-27h)/134,(20\sigma-67h)/134\}\le.9998 .
 \end{aligned}}                                                     \tag{2}
$$
当 $\sigma\le.279$ 时，末行只须验 $q+f+1.5\sigma\le.9998$。因此 [398 式 (4)](398-three-criteria-for-a-split-of-the-right-prime.md) 的方框对复合短积也成立，标记可以比其他素数小。原 $q\le.5625$ 时 $h\ge.05815$ 且 $q+f<.60785$，$.0991$、$.596$、$.056$ 都无需另加。放宽标记上端时保留 (2) 末行。例如 $\sigma=.31,q=.529,f=.001$ 通过去掉正部的各行，$h=.059$，但 $q+f+1.5\sigma+(20\sigma-67h)/134>1$。不能只把方框的上端擦掉。

本篇给出 (1) 的书面证明，沿用 [301 式 (1)](301-the-difference-with-variable-hecke-divisor.md) 等书面谱输入，待独立复核。下文用 $\lesssim$ 表示允许任意小的固定 $A^\epsilon$ 损失，只用在有固定幂节省的地方。

## 2. 第一次平方及完整周期

先把 $\beta_t$ 截在固定的 $L^{C_2}$。截断尾在 (1) 的真项和中心中分别用高阶除数矩支付。给定 $l,t$，真项中 $mU$ 是 $O(A)$ 范围内的母整数，标签重数有固定除数幂包络，$A-mU\ne0$，因 $U>1$ 且 $(U,A)=1$。在每个母整数上可先按 $|A-mU|$ 的除数合计右标签。中心另用 $\sum_{lt\ll A} \tau(lt)^{O(1)}/\varphi(lt)\ll L^{O(1)}$。由截断处多提取任意大的对数幂即可。下文 $C_2$ 已选定。

对 $l,m$ 用 Cauchy，外平方和 $\ll MP L^{O(1)}$。照 [409 第 3 节](409-lifting-the-common-residue-before-the-square.md) 放大非负平方，给每个 $m,l$ 的单位解
$b_0 m\equiv A\bmod l$ 各一份。每一份内和的差为
$$
 \mathbf1_{(U,lt)=1}\left(
   \mathbf1_{U\equiv b_0\bmod l}\mathbf1_{lt\mid A-mU}
              -\frac{\mathbf1_{(m,t)=1}}{\varphi(lt)}\right).
$$
原 $(l,A)=1$ 时只有一个解或原差为零。放大后 $l,m$ 上用固定非负光滑大权 $w(l/P),\psi(m/M)$，$\psi$ 取二阶 Gevrey 帽。要证方差为 $\ll_K MN^2 L^{-K}/P$，$K$ 任意。

写 $\delta=(t_1,t_2)$，$j=l\delta$，$\mathcal L=l[t_1,t_2]$。在两份自身单位条件下，先合计 $b_0$ 再取 $m\bmod\mathcal L$ 的均值。无符号的真乘积、两份混合和双中心依次为
$$
 \frac{\mathbf1_{U_1\equiv U_2\bmod j}}{\mathcal L},
 \qquad \frac1{\mathcal L\varphi(j)},\quad
 \frac1{\mathcal L\varphi(j)},\quad \frac1{\mathcal L\varphi(j)}.     \tag{3}
$$
事实上，真乘积要求 $l\mid U_1-U_2,\ j\mid A(U_1-U_2)$，因 $(\delta,A)=1$ 恰为 $j\mid U_1-U_2$，随后 $m$ 有唯一类。第一份为真时，$m$ 在模 $lt_1$ 的一类上，第二份的单位条件筛去 $p\mid t_2,\ p\nmid lt_1$ 的非单位提升，保留比例为各 $1-1/p$ 之积。用
$\varphi(lt_1)\varphi(lt_2)=\varphi(j)\varphi(\mathcal L)$
得到中间两项。双中心令 $a_l=(l,A)$，标签数为 $z_l=\varphi(l)/\varphi(l/a_l)$，出现的条件为 $(m,\mathcal L)=a_l$。于是 $z_l\varphi(\mathcal L/a_l)=\varphi(\mathcal L)$。这也证明了 (3) 对非平方自由的右列成立。

取 $\Delta=L^{C_3}$，先看 $\delta\le\Delta$。按 (3) 合并带符号的四项，得到模 $j$ 两份中心化单位类向量的内积，乘 $M\int\psi/\mathcal L$。每份先不删 $(U_i,t_i)>1$。用
$\sum_{(t_1,t_2)=\delta}1/\mathcal L\ll1/(l\delta)$
和 $Q\ll P\Delta$，只须各 $j\le Q$ 的单位类方差之和 $\ll_{K'}N^2L^{-K'}$，$K'$ 可任意。这里 $j=l\delta$ 的重数至多 $\Delta$。由 [276 式 (3)](276-using-composite-divisors-of-the-right-variable.md)、[277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)，诱导特征的非平凡除数 $a\mid U$ 至少 $A^{.1336+o(1)}$，其费用
$$
 \lesssim \sum_{a\ge A^{.1336+o(1)}} a^{-1}
   ((N/a)^2+(N/a)(Q/a))\lesssim N^2 A^{-.2672}.
$$
用的是每个 $U$ 最多六种表示。主分量中，导子 $1<k\le L^{C_4}$ 时固定其余槽，在 $s$ 上用 Siegel–Walfisz，删去整除 $A$ 的素数至多动 $O(L)$ 项。大导子由乘性大筛给 $L^{O(1)}(N^2/L^{C_4}+NQ)$，且 $Q/N\le A^{-.00015+o(1)}$。取定 $C_3$ 后再取 $C_4$ 和小导子精度。

恢复各 $(U_i,t_i)=1$。固定 $t_i$ 只删 $O(LN A^{-.1336+o(1)})$ 个标签，每个单位类至多 $O(1+N/j)$ 个。去均值是正交投影，故差向量平方范数至多 $\lesssim N A^{-.1336}(1+N/j)$。按两个向量各自的平方范数上界内积，删项贡献相对 $MN^2/P$ 至多 $\lesssim A^{-.1336}(1+P/N)$。

## 3. 大公因子、重复和两个中心的误差

$\delta>\Delta$ 时完整周期的三项中心由 $\varphi(j)^{-1}\ll L/j$ 和上面的倒数和给相对费用 $L^{O(1)}/\Delta$。真周期对每个 $U_1$ 数至多 $O(1+N/(P\delta))$ 个 $U_2$，相对费用 $L^{O(1)}(F^{-1}+\Delta^{-1})$。实际真乘积也有这一界。写 $X_i=|A-mU_i|>0$，由 $lt_i\mid X_i$，固定 $m,U_1$ 时先从 $X_1$ 的除数中选 $l,\delta$，按 $j$ 的同余数 $U_2$，每个 $t_i$ 又是 $X_i$ 的除数。为避免在 $\Delta^{-1}$ 前损失小幂，对固定 $l,\delta,m,U_1,U_2$ 先放大 $t_1,t_2$ 的选择数为 $\tau(X_1)^2+\tau(X_2)^2$，交换副本后只算第一项。最后
$\sum_{m,U_1}\tau(X_1)^4\ll MN L^{O(1)}$
由母整数的移位除数矩和 $NM\gg AL^{-C_0}$。同一左积的真项和真周期只需 $L^{O(1)}/F$。以上各 $O(1)$ 不依赖 $C_3$，故可选 $C_3$ 充分大。

对所有 $\delta$ 先做双中心和混合项的周期替换。双中心在 $m=a_l m'$ 后容斥，误差每对至多 $\lesssim z_l/(P^2R^2)$，用 $\sum_{l\asymp P}z_l\le\sum_{l\asymp P}(A,l)\lesssim P$，总共 $\lesssim N^2/P$。

混合项只写第一份为真。$m=t'm'$、$t'\mid t_2$ 带 $\mu(t')$，有项时 $(t',lt_1)=1$。非零频部分按 [409 第 4 节](409-lifting-the-common-residue-before-the-square.md) 为
$$
 \frac{M w(l/P)}{t' l t_1\varphi(lt_2)}
 \sum_{a\ne0}\widehat\psi\left(\frac{aM}{t'lt_1}\right)
     {\rm e}\left(\frac{A a}{U_1 t' l t_1}\right)
     {\rm e}_{U_1t'}(-A a\overline{l t_1}) .
$$
实相位的总变差在 $|a|\le L^{C_1}t'PR/M$ 内至多对数幂，尾可任意截短。用
$$
 \frac{lt_2}{\varphi(lt_2)}
    =\frac{t_2}{\varphi(t_2)}
       \sum_{d\mid l,\ (d,t_2)=1}\frac{\mu^2(d)}{\varphi(d)}
$$
并展开 $(l,U_2)=1$。各可用倍数列保留 $(l,U_1t')=1$，步长与 $U_1t'$ 互素，长度 $O(P)<U_1t'$。因 $(A t_1,U_1t')=1$，补全 $l$ 的 Weil 费用 $\lesssim\sqrt{Nt'}(a,U_1t')^{1/2}$。这里 $U_1$ 原与 $A,t_1$ 互素，$t'$ 与 $A,t_1$ 互素，**不需要** $(t',U_1)=1$。频率内按除数合计公因子平方根，照 409 得相对费用
$$
            \lesssim R\sqrt{NR}/M=A^{1.5(q+f)-1+o(1)} .
$$
这一步只用到了除数级多个 $t'$，不要求 $t_2$ 是素数。

## 4. 取逆与第二次平方

现在只剩 $\delta\le\Delta$、$U_1>U_2$ 的真乘积减真周期，另一半交换副本。写
$$
 t_i=\delta r_i,\qquad c_0=U_1,\qquad U_2=d_0s,\qquad
 c_0-d_0s=l\delta g,\qquad 1\le g\ll F/\delta .
$$
左积若有公素因子，则它与 $l\delta$ 互素，必须整除 $g$。由第 5 节 $f<.07$，矛盾。令 $c=c_0r_2,\ d=d_0r_1$，这时两份自身单位条件和 $(r_1,r_2)=1$ 连同左积互素，恰由 $(c,ds)=1$ 表示。反向用差式可恢复 $(c_0d_0s,l\delta)=1$。允许 $(c_0,r_2)>1$ 或 $(d_0s,r_1)>1$。

若 $i$ 是 $ds$ 模 $c$ 的逆，则一个解及其相位为
$$
 m_0=A(1+l\delta g r_1 i)/c_0,\qquad
 {\rm e}(a m_0/\mathcal L)
   ={\rm e}(A a/(c_0\mathcal L))\,{\rm e}_{c}(A g a\overline{ds}) .
$$
分子中 $1+l\delta g r_1i=1+(c_0-d_0s)r_1 i$ 被 $c_0$ 整除。第一份同余直接成立，第二份用
$m_0 d_0s-A=A l\delta g(dsi-1)/c_0$。在 $m$ 上 Poisson，零频恰为真周期，截在 $0<|a|\ll H$。$s$ 的指定类来自
$$
                 d_0s\equiv c_0\bmod\delta g .
$$
$d_0=1$ 或每个素因子大于 $\delta g$，故可取逆。这里用单位解放大后没有来自 $(l,A)$ 的额外乘子。标记素数自己的长度还须满足第 2 节的素数和、第 5 节的谱条件。其他短积因子只需在以上步骤及诱导误差中足够大。

固定 $\delta$，在 $g\asymp G$ 上按 [284 第 4 节](284-the-balanced-three-prime-window.md) 分离频率权。$l/P=(c_0-d_0s)/(P\delta g)$ 对 $s$ 单调，连同 $a/H$ 的光滑权和实相位作 Fourier 展开及分部求和，所需变差至多对数幂。对各模式只留下 $|\lambda_s'|\le1$ 及光滑 $\eta(a/H)$。先以所有类的平方和代替指定类的平方，随后才能抹去 $c,d$ 的分解。$C'=C/\delta,\ D'=D_*/\delta$，分解重数至多除数幂。两列均可放大为固定非负光滑大权。由 Cauchy，除 $A^{o(1)}$ 外，费用至多
$$
 \frac{M}{PR^2}\sqrt{G C'D'\,\mathcal W_G},\quad
 \mathcal W_G=\sum_{g\asymp G}\sum_{(c,d)=1} w_1(c/C')w_2(d/D')
 \sum_{i\bmod\delta g}
 \left|\sum_{\substack{s\equiv i\bmod\delta g\\ (s,c)=1}}
   \lambda_s'\sum_{a\ne0}\eta(a/H){\rm e}_c(A g a\overline{ds})\right|^2 .
$$
$s$ 仍为不整除 $A$ 的区间素数。相应目标是 $\mathcal W_G$ 对
$\mathcal D_G=(C')^4/(G C'D')=(D')^2S^3/G$ 有固定幂节省。这正是 [284 式 (7)](284-the-balanced-three-prime-window.md)。其中 $D'$ 可以来自多个左槽，也可以完全来自右因子。

## 5. 三个非对角费用和尺度

平方后写 $k=a_1s'-a_2s$。$h<\sigma$，零差只能是 $s=s',a_1=a_2$，相对费用 $\lesssim G^2H/S$。若 $k\ne0$，在 $d$ 上补全，出现
$$
       \frac{D'}c\sum_j \widehat w_2(jD'/c)
                     S(A g k\overline{ss'},j;c).
$$

1. **$j=0$。** 不同素数时按 $g\mid s-s'$ 数位置，至多 $\lesssim S^2$ 个。同素数有 $O(GS)$ 个，也在该上界内。每个位置和每对频率，Ramanujan 和由 $\sum_{c\asymp C'}(A g k,c)/c\lesssim1$ 给出 $\lesssim D'$。除以 $\mathcal D_G$ 是
$$
        \lesssim G H^2/(D'S)\lesssim F H^2/C .
$$
指数为 $2h-q$。$D'S=C'$，零频完全不要求 $s$ 是最大者。

2. **$j\ne0$ 且 $s=s'$。** 约去一个 $s$，用 [295 式 (3)](295-two-cusp-product.md) 的层 $s$，固定指标 $Ag$，与 $s$ 互素。此时 $|a_1-a_2|\asymp K\ll H$ 的列二范数 $\ll H\sqrt K$。$|j|\asymp J_0\ll_{\log} S$。Bessel 自变量平方尺度为 $(G/F)(K/H)(J_0/S)$，允许对数幂。按 [410 第 6 节](410-positive-determinant-and-a-local-density.md)，合计 $O(GS)$ 个位置之比至多
$$
 \lesssim \frac{G^2H^{3/2}}{D_* S}(F/G)^{7/64}
       (1+\sqrt{AF}/S)^{1/2}(1+H)^{1/2}.
$$
确切地，谱界前的因子是 $D'\sqrt S$，另乘 $\sqrt{J_0}H\sqrt K$，$J_0,K$ 的小端分别可支付 $7/64$ 次幂。$G=F$ 给上界，因 $\sigma<.314$，指数为 $3q+3.25f-1.75-\sigma/2$。这条证明不需 $7/64+f+h/2-\sigma<0$。

3. **$j\ne0$ 且 $s\ne s'$。** 令 $|k|\asymp K\ll HS$，Bessel 自变量平方尺度变为 $(G/F)(K/(HS))(J_0/S)$。$g\mid s-s'$，$s,s'$ 均与 $A$ 互素，$F,H$ 各比 $S$ 小固定幂，$H>1$。按 284 式 (9) 后的分离，[301 式 (1)、(8)](301-the-difference-with-variable-hecke-divisor.md) 允许保留 $\delta g\mid s-s'$，也允许 $10\sigma>27h$。把其中的最小值放宽，所得指数至多
$$
 q+f+1.5\sigma-1+(.25+f/4-\sigma)_+
 +\max\{0,(10\sigma-27h)/134,(20\sigma-67h)/134\}.                   \tag{4}
$$
这里使用光滑 $j$ 权，$J_0\ll_{\log}S$。这些条件对扇形内的短 $d$ 区间须另查。

给出 (2) 所用的连续代数检查。写 $E=q+f+1.5\sigma-1,\ E'=q+1.25 f+\sigma/2-.75$。由对角及 $E'\le-.0002$ 得 $5.5f+4q\le2.4994$，所以
$$
 f<.070,\quad q+f<.61849,\qquad q\le.5625\ \Longrightarrow\ q+f<.60785 .
$$
且 $h\ge.05815,\ h<\sigma,\ \sigma<.314$。同样
$$
 2h-q<-.1615,\qquad
 3q+3.25 f-1.75-\sigma/2\le 2q+1.75 f-1.2501<-.0173 .
$$
(4) 是 $E,E'$ 分别加上三种补项后取最大值。$E'$ 加两个非零分支依次小于 $-.0059,-.024$，由 $q\ge.529,\ f\ge.00015,\ E,E'\le-.0002$ 及对角作线性组合即可。若 $\sigma\le.279$，$E$ 加这两项也分别小于 $-.0016,-.0137$。所以 (2) 保证 (4) 至多 $-.0002$。合并所有项证明 (1)。使用的是足够的固定余量，没有把这些十进制端点当成方法的必要界限。

## 6. 余因子上有权的估计

[416 式 (1)](416-cofactor-divisor-scale-check.md) 在上述书面输入下成立。取 $U=P_x W,\ s=P_x,\ l=b j a,\ t=p$。对 $\alpha=\log_A a$ 仍用 $[.0153-3\gamma,.039-\gamma]$、$0\le\gamma\le.0051$。先按 416 的独立子区间处理。若保留 $jp$ 的原窗口，用 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 的有限 Fourier 比较把 $j,p$ 分开，所得各列权有界，系数绝对和至多对数幂。$j,a$ 间的条件直接留在 $l$ 的系数。$\lambda_{m,l}$ 中每个 $l$ 只有除数幂个 $b,j,a$ 标签。即使 $p\mid a$，(3) 及后续步骤仍适用。

由 [416 的端点计算](check_416.py)，$q'\in[.56248,.6015]$，$f'\ge.00098$，$2f'+h'-x\le-.00022$，$x<.279$，$E'\le-.0263025$ 且 $E<E'$。故 (2) 全部成立。这只给带权 $\sum_{a\mid (A-n)/(bjp)}\lambda_a$ 的真项与 **$D_{bjpa}$ 自己的中心** 之间的估计。缺少这种除数的整数不受该权控制。

## 7. 局部复验

运行 `python -B -X utf8 collab/codex/check_417.py`。[程序](check_417.py) 比较 819 组完整周期中的 51,900 个真乘积、9,122 个混合项及双中心，含 448 组 $(l,A)>1$ 和 215 组 $(l,t_1t_2)>1$。另核 4,302 个同余相位，其中 1,186 个有交叉公因子，并重测 416 的 64 组端点。[MarkedShortProduct.lean](MarkedShortProduct.lean) 的 10 条局部定理通过锁定的 Lean 4.36.0 和 Mathlib，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。覆盖相容性、两个同余的整数等式和第 5 节连续代数。没有形式化各解析估计、(1) 或 416 的有权结论。
