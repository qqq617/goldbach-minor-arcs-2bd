# 第一盒的所有整格共用一个例外集

## 1. 目标整数在一段中变动

记 $B$ 为与左槽 $X$ 无关的大参数。对固定 $J>0$ 及 $\epsilon>0$，在 [531](531-only-one-right-pair-in-the-first-box.md) 与 [580](580-large-values-on-dilated-samples.md) 所列书面输入下，存在
$$
      \boxed{\quad \mathcal E_B\subset[B,2B]\cap2\mathbb N,\qquad
                       \#\mathcal E_B\ll_{J,\epsilon} B^{.005285+\epsilon} .\quad} \tag{1}
$$
对每个 $A\in[B,2B]\cap2\mathbb N$ 不在 $\mathcal E_B$ 内，[446 第 1 节](446-six-remaining-right-factorizations-in-two-boxes.md) 的 I 型原和在该文和 531 的独立整格上满足
$$
                         \mathcal T\ll_{J,\epsilon} A L^{-J},
                        \qquad L=\log(2A).                          \tag{2}
$$
保持原区间、原中心和对数权，$T$ 槽仍允许该处的两枚素数情形。这里只估计整格。若按既定分割合计对数幂个整格，先提高 $J$。没有将原命题的量词改成几乎处处。

由 531 式 (2)，只须估计 $\mathcal T_{56}^{\circ}$。记短积 $U=Z$ 为一枚素数，$m=XYT$，$l=D e$，右内列为编号 6 的素数 $s$。依 [534 第 1 节](534-the-unique-short-direction-in-the-first-box.md) 记尺度 $N,M,P,S$，$C=NS,F=N/P,H=L^{C_1}P S^2/M$。$P$ 在这里表示 $l$ 的尺度。先将各尺度取为二的幂，原区间可截在倍区间内。以下用到
$$
        f\ge .02734,\quad z+\sigma\le.590235,\qquad
                 2h-\sigma\le.005285,\quad h-\sigma\le-.147155      \tag{3}
$$
以及 534 的其余严格余量。指数一律允许一致的 $o(1)$。因 $\log A=\log B+O(1)$，这些估计换用 $B$ 读数不变。

## 2. 在第一轮平方前处理右边窗口

考虑 [517 式 (2)](517-a-right-prime-and-the-actual-projective-sample.md)，要求 $s\nmid A$，内权取素数指示，另允许 $s$ 在随 $m,l$ 任意选的子区间内。$U$ 的区间仍共用，$U\nmid A$。这样足以覆盖本项。事实上给定 $l$，$D$ 是大于 $\sqrt l$ 的素因子，故唯一，$e$ 随即确定。$e$ 上的短因子条件和符号留在外权，$D s$ 的窗口成为 $s$ 的区间，大小次序也只增加端点。$\log(Ds)$ 可由部分求和恢复。原来的左槽权按 531 的整格约定分部求和或留在外权。$m,l$ 的联合权允许固定除数幂和对数幂包络。

按 [417 第 2 节](417-a-marked-prime-in-any-short-product.md) 对 $m,l$ 作 Cauchy，外平方和 $\ll M P L^{O(1)}$。需要方差 $\ll_{J'} M N^2 L^{-J'}/P$，$J'$ 任意。把各自选的 $s$ 区间拆成同一棵二分树的节点，按所选节点 Cauchy，再对每层扩成全部节点的非负平方和。固定一层时，展开后恰多出
$$
              \mathbf1_{s,r\ \text{在该层同一节点}}
$$
这个与 $m,l$ 无关的条件，每对仅一次。层数及 Cauchy 费用都是对数幂。若一开始让窗口依赖 $l$ 而不作此处理，混合项中的 $l$ 补全便缺少所需光滑性。

对该层用 517 第 2 节和 417 第 2–4 节。说明各处的统一性。

* 单位解放大后，完整周期对各 $s,r$ 分别计算，$s\ne r$ 时共同模数为 $l$。同节点的条件不改变单位类向量，估计其内积后按绝对值合计。大导子和删单位标签用 $P/N\lesssim B^{-.02734}$，小导子在 $U$ 上用区间一致的 Siegel–Walfisz。
* 大公因子即 $s=r$，真实重复和同一 $U$ 按移位除数矩计。双中心照旧，混合项的补全费用相对 $\lesssim S\sqrt{NS}/M$，指数 $\le-.1146475+o(1)$。在这些估计中可放去同节点条件，混合项先完成对 $l$ 的估计再放去。

## 3. 在共同表上同时控制全部整数

余下不同的 $s,r$ 和 $u,d$，交换副本后有 $u>d$，
$$
         u-d=l g,\qquad (ur,ds)=1,\qquad 1\le g\ll F .
$$
写 $i=\overline{ds}\bmod ur$，$dsi=1+urj$。取 $m_0=A(si-rj)$，则 $m_0u-A=A l g s i$，$m_0 d-A=A l g rj$。故真乘积扣去真周期后，Poisson 的非零频相位为
$$
       \mathrm e\left(\frac{A k}{u l s r}\right)
                 \mathrm e_{ur}(A g k\overline{ds}),\qquad 0<|k|\ll H .
$$
尾按 517 第 2 节处理。固定 $u,d,g,r$ 时 $l$ 以及 $s$ 所属的节点都已定。实相位、$S/s$ 和 Fourier 帽在 $s/S,k/H$ 上的有界阶导数只付固定对数幂，因为 $A H/(N P S^2)\asymp_{\log}1$。因此提出 $M/(P S^2)$ 之后，以二元分部求和直接取 [580 第 1 节](580-large-values-on-dilated-samples.md) 的矩形最大值的平方根。所用 $\beta_{s,k}=\mathbf1_{s\text{ 为素数}}$ 共用。$s\mid A$ 的例外只有 $O(1)$ 个，各付 $\lesssim H$，在至多 $\lesssim C N$ 个位置上的一次绝对和除以 $N^2 S^2$ 为 $\lesssim H/S$。$s\mid ur$ 已在矩形和内排除。

对每组倍区间，取足够大的共同 $H$ 上端和标签常数，包含 $[B,2B]$ 中的所有所需截断。取 $0<\eta=\min(.01,\epsilon/8)$，将 580 式 (3) 中超标的 $(a,b)=(A,A)$ 并入 $\mathcal E_B$。其中 580 的大参数用 $B$，$u,r$ 取整个倍区间上的素数，对每个 $A$ 由单位约定自动排除 $ur$ 与 $A$ 的公因子。每组至多有
$$
                   \lesssim B^{.005285+2\eta+o(1)}
$$
个整数入选。倍区间的组数是对数幂，选小幂损失及 $o(1)$ 总量小于 $\epsilon-2\eta$，即得 (1)。若某组的上端含不同固定对数幂，用最大一份即可。

对余下 $A$，$x=A g\bar d\bmod ur$ 正是伸缩后的样本点。每个 $u,r,l,g$ 只给一个 $d$，故 580 第 3 节的一次绝对和给出这一层的费用
$$
             \lesssim\frac M{P S^2}N^2 S^2 B^{-\eta/2}
                          =\frac{M N^2}P B^{-\eta/2}.
$$
取实际小幂损失小于 $\eta/2$，恢复第一轮 Cauchy 和各对数预算便得 (2)。所用共同表不含依赖 $A$ 的 Mellin 频率，也不需要对外层权的所有取值取并集。

[程序](check_581.py) 核对 561 个区间、各层 2,016 个有序对、3,696 组同余及八组指数端点。[FirstBoxWithExceptionalTargets.lean](FirstBoxWithExceptionalTargets.lean) 核 10 条局部定理。运行 `python -B -X utf8 collab/codex/check_581.py`。书面解析输入待独立复核。特别地 (1) 不能推出每一个 $A$ 都满足 (2)。
