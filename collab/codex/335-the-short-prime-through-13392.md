# 把短素数判据推进到 $A^{.13392}$

## 1. 结论

固定充分大的偶数 $A$，$L=\log(2A)$。使用 [303 第 2 节](303-the-short-prime-and-the-middle-pair.md) 的独立物理格，原右窗为
$$
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad b\text{ 素数},
 \quad 1\le e\le U=\lfloor A^{1/16}\rfloor,\qquad (be,A)=1.
$$
写 $p$ 为一枚不整除 $A$ 的左素数，$m$ 是左补积，$pm\in I_A$。去掉端带后，尺度记为 $p\asymp N,\ m\asymp M,\ b\asymp B,\ e\asymp P$，$MN\asymp_{\log} A$。令 $x,\pi,\eta,q$ 为 $N,B,P,BP$ 以 $A$ 为底的指数。允许 $x$ 按格内代表点的 $\log(pm)$ 归一化，余量均容许一致 $o(1)$ 扰动。以下是书面结论，在
$$
   \boxed{\quad .1336\le x\le.136,\qquad q\ge.555,\qquad
                7x+2\pi+\eta\le1.99995\quad}                         \tag{1}
$$
有任意固定 $J>0$ 的估计
$$
   \sum_{p,m,b,e}\alpha_m\beta_b\lambda_e
       \left(\mathbf1_{be\mid A-pm}
               -\frac{\mathbf1_{(pm,be)=1}}{\varphi(be)}\right)
             \ll_J A L^{-J}.                                       \tag{2}
$$
三列权各自有固定阶除数幂及对数幂包络，$p$ 用素数子区间及可分部求和的对数。物理格上 $I_A$ 等限制已分离，保留原有取整。可先对 $be$ 的区间指示用 [012](moments/012-splitting-the-centered-mobius-weight.md) 第二节的有限 Fourier 分离。因 $b$ 是原区间素数，它和所有 $p,e$ 互素。

由 $7(.13392)+1+.0625=1.99994$，(1) 包含 $.1336\le x\le.13392$ 的整个高段。对 $q\le.555$，303 式 (2) 的左端在 $x=.13392$ 时至多 $-.0135$，故有**全窗**的统一改进。以 $q=.5625,\ x=.1339$ 为例，303 式 (2) 中的指数为 $+.00131\ldots$，这里 (1) 中左端为 $1.9998$。

关键是短素数差 $p_1-p_2=e f_0$。将其商写成 $f_0=ag$，其中 $a$ 来自首次 Cauchy 前的辅助素数平均。把 $g$ 留在第二次 Cauchy 的外面，$a$ 留在里面。前者缩短差值并使两份的固定指标相同。后者在 $B$ 碰到 $\sqrt A$ 时使零差值仍有对数节省。

## 2. 完整周期与非零频率

令 $T=L^C$，在 $(T,2T]$ 中对每个 $e$ 取 $a\nmid eA$ 的素数，集合为 $\mathcal A_e$，大小 $\gg T/\log T$。$C>2$，最后依所需精度确定。对每个 $e$ 插入这个均匀平均，再按 $p\bmod a$ 的单位类分组。首次 Cauchy 的外列为 $m,e,a$ 和该类。因
$$
       \sum_{a\in\mathcal A_e}(a-1)/|\mathcal A_e|^2\ll\log T ,
$$
外权平方合计 $\ll MP L^{O(1)}$，其中对数幂可独立于 $C$。故按 [002 式 (5)](moments/002-reducing-the-left-cofactor-to-one-prime.md)，只需对任意固定 $J_1$ 证
$$
   \sum_{e}\sum_{a\in\mathcal A_e}\sum_{i\bmod a}^*\sum_m\psi(m/M)
      \left|\sum_{p\equiv i\bmod a}\sum_b \beta_b D_{be}(pm)\right|^2
       \ll_{J_1} (MN^2/P)L^{-J_1},                                  \tag{3}
$$
$\psi$ 为光滑大权，$D$ 表示 (2) 中的差。外列的 $\alpha_m,\lambda_e$ 已经用掉。

按 [314](314-short-variance.md) 的完整周期步骤，$b_1\ne b_2$ 时周期为 $e b_1 b_2$，相容条件为 $p_1\equiv p_2\bmod e$。每个 $i$ 中的减均值平方和，在求和 $i$ 后至多是模 $ea$ 的全体单位类方差。固定 $e,a$ 时两份 $\beta_b/b$ 的绝对和之积至多固定对数幂，$ea$ 的分解重数至多 $O(L)$。因 $ea\ll PT\ll N A^{-.07}$，按 002 第 3 节的乘性大筛及小导子 Siegel–Walfisz 即得任意对数精度。两种混合项和双中心在用均值替换时，忽略按类节省，再乘 $O(T)$，相对误差仍至多 $\lesssim BP/M$，有固定幂节省。

$b_1=b_2$ 时真乘积需 $p_1=p_2$，因 $N\ll B$。固定 $p,m$ 时 $A-pm\ne0$，用其除数选择 $e,b$。同样，$p_1=p_2$ 时可用除数选出全部 $e,b_1,b_2$。这两类真项合计 $\lesssim MN$，允许固定幂的 $T$。对应周期及 $b_1=b_2$ 的中心积也按倒数合计，至多 $\lesssim MN+MN^2/(PB)$。故可按 002 的次序，在完整周期估计后从真乘积减周期中删去相等素数。式 (3) 要求的完整周期精度在 $C$ 确定后选定。

剩下 $p_1-p_2=eag\ne0$，因为 $(a,e)=1$。令
$$
   S=N^2,\qquad F=N/P,\qquad H=L^4 PB^2/M.
$$
按 002 式 (6)，在 $m$ 上 Poisson，非零频率用光滑截断到 $|h|\ll H$，快速衰减的尾可用任意负对数幂。提出 $M/(PB^2)$，剩余振荡因子为
$$
      \mathrm e\left(\frac{Ah}{p_1 e b_1 b_2}\right)
      \mathrm e_{p_1 b_2}\big(Aag h\overline{p_2 b_1}\big).          \tag{4}
$$
第一因子与光滑权按 $h/H,b_i/B$ 分离。在 $MN$ 与 $A$ 相差的对数幂已选定后，所有所需导数只损**与 $C$ 无关**的固定对数幂，因为 $AH/(N P B^2)=L^4 A/(MN)$。可用紧支光滑帽上的 Fourier 展开，频率中的光滑性按 [284 第 4 节](284-the-balanced-three-prime-window.md) 保留。对零差值可直接用各系数模长计算。

## 3. 留住 $g$，不固定 $a$

按 $g$ 的符号和倍区间 $|g|\asymp G\ll F/T$ 分，固定符号后可写正的 $g$。用 002 第 4 节的二色期望，$p_1$ 取一种颜色，$p_2$ 取另一种，费用为常数。对 $g,b_1,b_2$ 一起作 Cauchy，外列平方费用 $\ll G B^2 L^{O(1)}$。内列保留 $(p_1 b_2,p_2 b_1)=1$，再把 $b_1,b_2$ 扩为光滑大权下的正整数。要证平方和 $\mathcal W_G$ 比
$$
                           \mathcal D_G=B^2 S^2/G                   \tag{5}
$$
小任意指定对数幂，因为实际费用至多为 $M/(PB^2)$ 乘 $B\sqrt{G\mathcal W_G}$ 和固定对数幂。

两份标签写作 $p_1,p_2,a,e,h_1$ 和 $p_3,p_4,a',e',h_2$，置
$$
  s=p_1p_2,\quad t=p_3p_4,\quad r=p_2p_4,\quad u=p_1p_3,\quad
               k=a t h_1-a' s h_2 .
$$
有 $ru=st,\ (r,u)=1$，且 $g$ 小于每枚 $p_i$。两份相位合并如 002 式 (7)，以 $b_1=k_1,b_2=k_2$ 记扩大后的变量，几何和为
$$
  \sum_{(r k_1,u k_2)=1} w_1(k_1/B)w_2(k_2/B)
              \mathrm e_{u k_2}(A g k\overline{r k_1}).              \tag{6}
$$
此处不要求 $(s,t)=1$。给定 $g$，每份 $p_1,p_2$ 有 $O(S/G)$ 种，因为 $p_1\equiv p_2\bmod g$。给定二者后 $a,e$ 只有除数个选择。固定不相等的 $p_1,p_2$ 时，还能把 $g,a,e$ **一起**按 $|p_1-p_2|$ 的除数计。

**零差值。** 当 $s=t$，颜色保证 $p_1=p_3,\ p_2=p_4$，给定其余标签时 $a h_1=a' h_2$ 至多 $O(H)$ 组。两份合计，包括全部 $g$，由
$$
   \sum_{p_1\ne p_2}\tau(|p_1-p_2|)^4
        \ll N\sum_{1\le d\ll N}\tau(d)^4\ll S L^{O(1)}
$$
控制。因此 (6) 的平凡估计除以 (5) 后至多
$$
         \ll L^{O(1)}\,GH/S
           \ll L^{O(1)}\,\frac{B^2}{A T}.                            \tag{7}
$$
最后用 $MN\asymp_{\log} A$。此处及 (5) 外所需的对数幂与 $C$ 无关，故取 $C$ 足够大即可。若 $s\ne t$ 且互素，$s\mid h_1$，不可能。若恰共有一枚素数，两份标签数在每个 $g$ 上 $\lesssim N^3/G^2$，因为三枚都在同一模 $g$ 的类内。且 $s/(s,t)\mid h_1$，每组只有 $O(H/N)$ 个频率对。因此相对费用 $\lesssim H/S$ 有固定幂节省。这一段无需消耗 (7) 的对数余量。

**非零差值。** 对 (6) 在 $k_1$ 上 Poisson。零补全频率由 Ramanujan 和给出每位置和频率 $\lesssim B$，即使 $(Ag k,u)>1$，见 002 式 (11)。除以 (5) 后 $\lesssim H^2/B$，指数至多 $-.103$。非零补全频率为 $\pm j$，$j\ll_{\log} S$，几何因子为
$$
      \sum_{(k_2,r)=1}w_2(k_2/B)\frac B{u k_2}
       \widehat w_1\left(\frac{\pm j B}{u k_2}\right)
                 S(Ag k\bar r,\pm j;u k_2).                          \tag{8}
$$
截断尾用任意高次分部积分。按 $j\asymp J',\ |k|\asymp K$ 分块，提出 $B\sqrt r\asymp B\sqrt S$。令 $K_0\asymp T H S,\ D=K_0/K$，则
$$
      \frac{A G K J'}{r u^2 B^2}
       \asymp_{\log} \frac GF\frac1D\frac{J'}S ,
$$
因为 $AFH\asymp_{\log} B^2 S$。取支于给定符号的光滑帽。将 $k_2/B$ 由几何自变量 $4\pi\sqrt{Ag|k|j}/(\sqrt r\,u k_2)$ 和两个归一化变量 $|k|/K,j/J'$ 表出，所得权只损固定对数幂的导数。按 [314](314-short-variance.md) 的共同光滑分离和 334 第 1 节处理。系数 $\chi(|k|/K)$ 保持在差值上，在 $K\ll K_0$ 时也无需按 $h_i$ 对该截断求导。

## 4. 三种非零差值

**四枚互异。** 对固定 $g,a,a'$，用 [334 式 (2)](334-two-auxiliary-primes-in-the-difference.md)，合计 $a,a'$ 只花固定对数幂。乘回 $B\sqrt S$，合计 $g$，除以 (5)，费用
$$
  \lesssim
     \frac{B\sqrt S\, G(S^2/G^2)\sqrt S\,H}{B^2 S^2/G}
       (F/G)^\theta\sqrt{G\left(1+\sqrt{AG}/S^2\right)}
     \lesssim\frac{S H}B\sqrt{F\left(1+\sqrt{AF}/S^2\right)}.        \tag{9}
$$
第二个不等号用 $G\ll F,\ \theta<1/2$。写 $f=x-\eta,\ h=x+\pi+q-1$，则 $SH/B$ 的指数为 $3x+q-1$。右端平方的两个指数为
$$
        E_1=7x+2\pi+\eta-2,\qquad
        E_2=E_1/2+\pi-.5 .
$$
由 (1)，二者至多 $-.000025$。可以预先把所有任意小幂损失选到总和小于 $10^{-6}$。

**恰共有一枚。** 固定 $g$，把 $k$ 列放到稀疏指标 $g k$，再只对 $A$ 作层外反演，用逐层的两次一般大筛及 $|\lambda_\omega(A/v)|\lesssim A^\theta$，即 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的方式。尽管层含平方，仍有 $(Ag,st)=1,\ (r,u)=1,\ J',gK\lesssim st$，因为 $F H S\lesssim S^2$。稀疏列的二范数不变。固定 $k$ 的频率重数由直线方程至多 $\lesssim1+H/N$。固定 $h_1$ 后再计 $h_2$，故系数二范数平方至多
$$
                 \lesssim H^2(1+H/N)(1/H+1/D).
$$
$D^{2\theta}$ 由最后一项支付。每个 $g$ 的位置数比 $S^2/G^2$ 少一因子 $N$。于是相对费用至多
$$
            \lesssim (S H/B)\, A^\theta N^{-1}\sqrt{H/N}\,(F/G)^\theta .
$$
其指数至多 $-.014$。这里 $H>N$。

**两枚共有。** 此时 $k=s(a h_1-a'h_2)\ne0$。在 $|k|\asymp K$ 上至多 $O(K/S)$ 个非零差值，重数 $O(H)$，二范数 $\lesssim H^{3/2}/\sqrt D$。每个 $g$ 的位置数 $\lesssim S/G$。仍用上一段的逐层估计，相对费用
$$
           \lesssim(S H/B)\, A^\theta (G/S)\sqrt H\,(F/G)^\theta
$$
的指数至多 $-.011$。后三个指数界见 `quotient_pair_window`、`quotient_pair_tail` 和 `quotient_pair_cut`。所有非零项有固定幂余量。对零差值取 (7) 的 $C$ 使之支付 (3) 的精度、分离代价与块数，完成 (2)。

## 5. 在当前余项中使用

对 [333 式 (9)](333-the-middle-pair-with-one-congruence.md) 中的 $\mathcal H_4$，先在 [325](325-two-rectangles-and-one-half-weight.md) 对应的整格上还原为真素数和原 $\mu(e)$。对 $\mathcal C'_4$ 和 [329](329-the-entire-low-end-of-the-six-prime-range.md) 的 $\mathcal V_6$ 保持真素数。先做各自原来的端带、薄段、重复、穿格和中心处理，随后只保留未通过 303 式 (2) 和本篇 (1) 的格。记这三个剩余和依次为 $\mathcal H_4^*,\mathcal C_4^*,\mathcal V_6^*$，则书面上
$$
     I(A)=2\mathcal H_4^*(A)+2\mathcal C_4^*(A)
             +\mathcal V_6^*(A)/60+O(A L^{-1/2}).                    \tag{10}
$$
每个余项均可要求最小左指数 $x>.13392$，并排除 (1) 的斜线范围。这里只对整格下结论。$x$ 是按代表点取的指数，(10) 不在使用薄段估计前对 $e$ 做任何细分。$x=.134,\ y=.288,\ z=.2885,\ w=.2895,\ \pi=.5,\ \eta=.0625$ 仍在 (1) 外。放宽短素数上界并未证明 (10) 的右侧是 $o(A)$。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_335.py`。[程序](check_335.py) 核对 19,440 个变换后的逆元相位（含 4,800 个约分位置）、19,494 个 Poisson 类、6,320 个原始 CRT 相位及 41,894 次两份相位合并，其中 6,903 次单枚共有、3,201 次两枚共有。精确整数网格有 805,344 个位置满足 (1)，其中 9,573 个未通过 303 式 (2)。这些数量只用于复核有限覆盖。

[QuotientPair.lean](QuotientPair.lean) 的 17 条局部引理在锁定的 Lean 4.36.0 及 Mathlib 上复编通过，无警告，公理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。内容为相位、整除性、有限 Cauchy 和实数尺度判定。式 (2)、(10) 与 334 的无穷谱估计尚未形式化。
