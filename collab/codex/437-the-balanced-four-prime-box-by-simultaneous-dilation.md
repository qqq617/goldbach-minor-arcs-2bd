# 平衡点及其整盒的合并估计

## 1. 书面结论及范围

取 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的独立整格，逐个充分大的偶数 $A$，$L=\log(2A)$。保留四枚左真素数，指数按 $\log n$ 归一并排序，
$$
 \begin{gathered}
   .22999\le x\le y\le z\le.23001,\qquad w=1-x-y-z,\\
   .49999\le\pi\le.5,\qquad .06249\le\eta\le.0625 .
 \end{gathered}                                                     \tag{1}
$$
$b$ 为尺度 $A^{\pi+o(1)}$ 的真素数，$e$ 为尺度 $A^{\eta+o(1)}$、原上界 $\lfloor A^{1/16}\rfloor$ 内的整数。原开闭端点、左积 $n$、指定的三枚素数积 $v$、$(n,A)=(be,A)=1$、次序、重复及穿界均按 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 和 401 的上游步骤处理。只对处理后的整格取独立子区间。**在 [434](434-dilating-the-target-and-the-outer-variable-together.md)–[436](436-the-difference-of-two-independently-dilated-frequencies.md) 所列解析输入和原分格、删选输入下**，下面给出对任意固定 $J>0$ 的书面估计
$$
 \boxed{\displaystyle
   \sum_{\text{格内原标签}}(\log v)(\log b)\mu(e)
       \left(\mathbf1_{be\mid A-n}
              -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                                 \ll_J A L^{-J}.}                    \tag{2}
$$
这里没有增加 $e$ 或 $(A-n)/(be)$ 必有某个指定尺度除数的条件。此前在平衡中心 $x=y=z=.23,\ \pi=.5,\ \eta=.0625$，[417](417-a-marked-prime-in-any-short-product.md) 取 $s=P_x,\ U=P_x W,\ l=b$ 的对角为 $A^{.015}$。本篇用 [434](434-dilating-the-target-and-the-outer-variable-together.md) 同时放大目标和外变量，论证不使用 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 或 [432 式 (3)](432-the-dispersion-after-translating-the-left-factor.md) 的待证估计，也不要求 GRH。新推导及所引谱估计仍须独立复核。本结论只涉及 (1)，没有覆盖 [418](418-direct-choices-and-divisor-windows-for-four-primes.md) 的全部余式。

## 2. 放大后的平方

依 [418 第 4 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 先在真 Möbius 权上处理有可用除数的部分，剩下 $e=j_0 p$，$p$ 为真素数，$\gamma=\log_A j_0\in[0,.0051]$ 至一致 $o(1)$。将 $j_0,p$ 原窗口按 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 分离，保留 $\mu(e)=-\mu(j_0)$，对数按槽分部求和。故由 [434](434-dilating-the-target-and-the-outer-variable-together.md) 只须其式 (4)。采用该文全部尺度。这里 $q=\pi+\eta$，再写 $f=\log_A F,\ h=\log_A H,\ f_1=\log_A F_1,\ h_1=\log_A H_1$，以下代表指数省略一致 $o(1)$。有
$$
 \begin{gathered}
       f=1-y-z-\pi-\gamma,\qquad h=2q+f-1,\quad
       f_1=f-.016,\qquad h_1=h+.016,\\
       \log_A C=q+f,\qquad
       f_1+h_1-\log_A C=q+f-1,\qquad
       C=D_*S .
 \end{gathered}                                                      \tag{3}
$$
固定 $g$，先按 $a\mid g$ 和 $a\nmid g$ 将 [434 式 (3)](434-dilating-the-target-and-the-outer-variable-together.md) 分开，分别估计非负平方，外付常数 2。因 $g\ll F_1<P^2$，前一部分至多一枚 $a$。两部分均有 $b_n\lesssim1$，$0<|n|\ll_{\log} H_1$。**后一部分保留整个和再平方**。以下除以
$\mathcal D_G=C D_* S^2/G$，并以 $\lesssim$ 容许任意小的固定幂损失。

在每个平方中用 $s,t$ 表示两枚素数，$n,n'$ 表示非零频率，$g\mid s-t$。$H_1$ 小于 $S$ 一个固定幂。故零差 $n t-n's=0$ 等价于 $s=t,\ n=n'$。即使一个 $n$ 有多种表示，这部分相对费用也至多
$$
       \lesssim G^2 H_1/S \le A^{-.00090+o(1)} .                    \tag{4}
$$
对其余项在 $d$ 上补全。写 $(Q,k)=(s,n-n')$ 或 $(st,n t-n's)$，分别对应 $s=t$ 或 $s\ne t$。所得核为
$$
       \frac{D_*}{c}\sum_{j\in\mathbb Z}
          \widehat w_2(jD_*/c)\,S(A g k\overline Q,j;c),
                     \qquad (c,Q)=1.                               \tag{5}
$$
光滑大权可取二阶 Gevrey，故 $|j|\ll_{\log} S$，尾可任意截短。$j=0$ 逐个 $g,k$ 按
$\sum_{c\asymp C}(A g k,c)/c\lesssim1$ 估计。相异 $s,t$ 时 $g$ 由差的除数计，相等时 $O(G S)$，合计 $\lesssim S^2$。相对费用至多
$$
         \lesssim F_1 H_1^2/C\le A^{-.21+o(1)} .                    \tag{6}
$$

## 3. 同一枚 $s$ 或同一枚放大素数

设 $j\ne0$。先取 $s=t$，$k=n-n'\ne0$。对 $|k|\asymp K$，差值系数二范数至多 $\lesssim H_1\sqrt K$，允许依赖 $g$。由 [295 式 (3)](295-two-cusp-product.md)，固定指标 $A g$，层 $s$，几何参数平方尺度为 $(G/F_1)(K/H_1)(|j|/S)$。小块的损失 $\theta=7/64$ 由两个长度的平方根支付，光滑权分离同 [417 第 5 节](417-a-marked-prime-in-any-short-product.md)。对 $O(G S)$ 个位置，(5) 的 $1/c$ 给出谱公式外因子 $D_*\sqrt s$。故相对费用
$$
 \lesssim \frac{G^2 H_1^{3/2}}C
      (F_1/G)^\theta
      (1+\sqrt{A F_1}/S)^{1/2}(1+H_1)^{1/2} .                       \tag{7}
$$
取 $G=F_1$ 的上界，指数为
$2 f_1+2 h_1-(q+f)+1/4+f_1/4-x/2\le-.0513$。

取 $s\ne t$。**现在才**展开 $b_n\overline{b_{n'}}$ 中的两枚放大素数 $a,b'$，此处 $b'$ 与原真素数 $b$ 无关。先取 $a=b'$，包括 $a\mid g$ 那一部分。写 $n=a h_0,\ n'=a h'_0$，在 (5) 中把固定指标换成 $(a A)g$，差值变为 $h_0 t-h'_0 s$。对每个 $a$ 用 [436 式 (13)](436-the-difference-of-two-independently-dilated-frequencies.md)。$g\mid s-t$，$(a A,s t)=1$，并且 $a A F_1 H\asymp_{\log} C^2$。固定 $a$ 后 $g$ 可只取所需的子集。也可用 [301 式 (1)](301-the-difference-with-variable-hecke-divisor.md)，取 $A_{\rm old}=a A,\ F_{\rm old}=F_1,\ H_{\rm old}=H,\ S_{\rm old}=S$。该文的 $\mathcal B_*$ 在此 $\lesssim1$，因为 $H\gg S^{1/4}$ 且 $10x<27h$。两种方法均可作尺度分离，光滑 $c$ 权在两尖点公式的变量上支于所需尺度，按 [284 式 (9) 后](284-the-balanced-three-prime-window.md) 将与 $j,c$ 的耦合分开。故 (5) 中相异 $s,t$ 而放大素数相同的相对费用至多
$$
 \lesssim\frac{D_* S\cdot P S^2\sqrt S H}{\mathcal D_G}
      (F_1/G)^\theta (1+\sqrt{A P F_1}/S^2)^{1/2}
       \lesssim\frac{F_1 S^{3/2}H_1}C
                                 (1+\sqrt{A F}/S^2)^{1/2}.          \tag{8}
$$
其指数为 $q+f+3x/2-1+1/4+f/4-x\le-.0224$。式 (8) 只在非零差值上使用，不损失 (4)。

## 4. 不同放大素数

此时 $a,b'$ 都不整除 $g$。用 [436 式 (2)](436-the-difference-of-two-independently-dilated-frequencies.md)，在每个 $a,b'$ 对上已经合计 $g,s,t$。外面只有 $D_*\sqrt Q\asymp D_* S$，并按绝对值计 $O(P^2)$ 对。因此 (5) 的相对费用
$$
 \begin{aligned}
 &\lesssim
    \frac{D_* S\cdot P^2 S^2\sqrt S H\sqrt P}{\mathcal D_G}
                (F_1/G)^\theta (1+\sqrt{A F_1}/S^2)^{1/2}\\
 &\lesssim
    \frac{F_1 S^{3/2} H_1}C\,
                  P^{3/2} (1+\sqrt{A F_1}/S^2)^{1/2}.               \tag{9}
 \end{aligned}
$$
该式的指数在整个盒上为
$$
 \begin{aligned}
     q+f+1.5 x-1+\tfrac14+ f_1/4-x+1.5(.016)
        &= q+1.25 f+x/2-.75+1.25(.016)\\
        &\le -.0024 .
 \end{aligned}                                                      \tag{10}
$$
因 $\tfrac14+f_1/4-x>0$，上式没有省略应取的正部。中心 $\gamma=0$ 时为 $-.0025$。$\sqrt P$ 来自 436 式 (5) 的平方和，$P^2 H=P H_1$ 来自两枚放大素数的有序对。若在第二次平方之前拆开两枚放大因子，不能同时得到 (4) 与 (9)。

取各次小幂损失的总和小于 $.0003$，由 (4)、(6)–(10) 得 [434 式 (4)](434-dilating-the-target-and-the-outer-variable-together.md)，例如可取 $\epsilon=.0005$。[434](434-dilating-the-target-and-the-outer-variable-together.md) 第 2–6 节给出其式 (2) 的任意对数精度。按本篇第 2 节回到原标签即得 (2)。

## 5. 放回原来的余式

令 $\mathcal H_4^{(437)}$ 为 [418 的余式](418-direct-choices-and-divisor-windows-for-four-primes.md) 中删去 (1) 所对应的实际整格后的原和。删选仍按格代表点，所有判据都有固定余量，余下 $\min(n,A-n)$ 的边界、整格数量和原端点仍用上游的精度。在 [400](400-analytic-inputs-for-the-four-prime-remainder.md) 所列书面输入和本篇新输入下，
$$
          I(A)=2\mathcal H_4^{(437)}(A)+O(A L^{-1/2}).               \tag{11}
$$
该式不意味着 $\mathcal H_4^{(437)}=o(A)$。这里 $A$ 不作平均。放大到 $a A$ 只用在非负平方内，同时把第一轮外变量放大到 $a m$。原始和的端点和量词没有改变。

## 6. 复验与证明状态

[BalancedDilation.lean](BalancedDilation.lean) 核五条局部定理，包括排除异素数的非零短频率零差、整盒线性不等式、外因子与交叉项指数。[check_437.py](check_437.py) 在 32 个有理顶点逐项核对。依 (4)、(6)、(7)、(8)、(9) 的顺序，五个指数的最大值为
$$
       -.00092,\quad -.21646,\quad -.0514275,\quad
                       -.0224775,\quad -.0024775 .
$$
同一脚本在短整数例中计 736 个零差位置，其中 32 个有不止一种表示。另用离散 Fourier 变换比较 (5) 对应的有限补全式 779 例，最大绝对偏差小于 $10^{-13}$。这些检查不包括上游规约、Kuznetsov、谱大筛、换层和有符号变换等解析输入，分项状态见 [400](400-analytic-inputs-for-the-four-prime-remainder.md)。
