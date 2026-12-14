# 两个剩余频率的乘积

## 1. 保留 $r\mid c$

取 [550 式 (1)](550-the-residue-of-the-second-right-prime.md) 与 [551 式 (1)](551-counting-before-the-residue-average.md) 的 $U=XY$ 方案，$S$ 为编号 5 素数 $D$ 的尺度。差商 $g\asymp G\ll F$。每段分开用 Cauchy，给定 $g,u,r,l$ 已决定 $d$，所以实际位置数
$\lesssim G N S P=N^2 S G/F$。把非负平方放大至所有 $c\asymp C$ 和 $r\mid c$，$r$ 过外面的区间素数且 $r\nmid A$。这一步未对 $r$ 加任何频率条件。仍用 $\bar r\bmod g$ 作平移，$r>g$。由 [550 式 (3)](550-the-residue-of-the-second-right-prime.md)，只需
$$
     \boxed{\displaystyle
        \frac{G}{F}\frac1{N^2 S^3}
        \sum_{g\asymp G}\sum_c\sum_{r\mid c} W_{g,c}(\bar r)
                        \lesssim A^{-\epsilon_0} }                  \tag{1}
$$
有固定 $\epsilon_0>0$。可以另给 $g$ 加共同的区间限制。允许 $c$ 还有别的重因子。此处从原非负平方重新出发，不在有符号和中放宽 $r\mid c$。

先看 $G\le A^{.037}$。直接用 551 式 (2) 取所有类，比例至多 $\lesssim\sqrt{G H/S}$，若只用这一步则不够。实际把 (1) 内的类放为全部 $g$ 个类，由 550 式 (2) 得 (1) 左边
$$
                  \lesssim G^2 H/(F S)\lesssim A^{-.000370}.
$$
这里用了实际 $l$ 的区间长度。后面 $G>A^{.037}$。

还可在 (1) 里面先去掉 $s=t$ 的全部项，$s,t$ 是 $T$ 中的两个内素数。固定 $(c,y)=1$ 且 $r\mid c$，则 $A\bar y$ 模 $c$ 非零。[548 第 3 节](548-sparse-sets-in-the-last-additive-frequency.md) 的除数计数给
$$
      \sum_s\left|\lambda_s\sum_{a\ne0}\psi(a/H)
                        \mathrm e_c(Aa\overline{ys})\right|^2
                        \lesssim SH .
$$
确实单项 $\lesssim H$，绝对值和 $\lesssim S$。$c$ 的 $r$ 标签数至多除数级，每个 $g,c,r$ 上只有 $O(N/g)$ 个 $y$，故 (1) 中该部分 $\lesssim H/S$。记去掉这部分后的行作 $W_{g,c}^{\ne}(b)$。对这些 $c$，由 $|W_{g,c}^{\ne}|\le W_{g,c}+\text{同素数部分}$，551 式 (3) 的论证仍可用，$g/(g,j)\le A^{.027}$ 的投影合计 $\lesssim A^{-.000155}$。这样 $j=0$ 也已去掉。

## 2. 剩下的具体和

取 $s\ne t,\ Q=st,\ k=a t-a's$。两个频率 $a,a'$ 非零且绝对值 $\ll H L^{O(1)}$，故 $k\ne0$。定义
$$
  B_{s,t}(k)=\lambda_s\bar\lambda_t
      \sum_{\substack{a t-a's=k\\aa'\ne0}}
                   \psi(a/H)\overline{\psi(a'/H)} .
$$
按 $|j|\asymp J,\ |k|\asymp K$ 分块，可以使用光滑划分，符号各自固定。除去 $O(A^{-100})$ 的尾，需要估计的各块为
$$
 \begin{aligned}
 \mathcal K(G,J,K)={}&
  \sum_{\substack{r,s,t\\\text{两两不同}}}
     \sum_{\substack{r\mid c\\(c,Q)=1}}\frac{N w_1(c/C)}c
      \sum_{j,k}B_{s,t}(k)\,S(Ak\bar Q,j;c)\\
 &\hspace{8mm}\cdot\sum_{\substack{g\asymp G\\g/(g,j)> A^{.027}}}
                 \frac1g\widehat w_2(jN/(gc))\,\mathrm e_g(j\bar r).
 \end{aligned}                                                       \tag{2}
$$
这由 550 式 (4) 的实周期展开在整数平移处取值而得。模 $g$ 归并后再取有限 Fourier 投影，留下的正好是 (2) 的条件。$s,t$ 不能是 $r$，因为 $(c,Q)=1$。

记
$$
      J_*=G S,\quad K_*=HS,\qquad
            T_0=\frac{J_*K_*}{JK},\qquad \theta=7/64 .
$$
可以取 $J,K\ge1/2,\ J\lesssim J_*,\ K\lesssim K_*$。下面证明
$$
 \boxed{\displaystyle
  \frac G F\frac{|\mathcal K(G,J,K)|}{N^2 S^3}
       \lesssim \frac{H S^{3/2}}N
         (G/F)^{1-\theta}T_0^{-1/2+\theta}
                   \left(1+\frac{G H}{S T_0}\right)^{1/2}.}          \tag{3}
$$

## 3. 先合计差值重数

对固定的 $s,t$，$k$ 唯一决定 $a,a'$。模 $s$ 先定 $a$，因其支持宽小于 $s$。另外有
$$
            \boxed{\displaystyle
            \sum_{s\ne t}\sum_{|k|\asymp K}|B_{s,t}(k)|^2
                             \lesssim S H K .}                      \tag{4}
$$
这是 [307 式 (2)](307-triples-through-17-over-32.md) 的一个特例。直接证明如下。给定非零 $k$ 及 $a,a'$，记 $\delta=(a,a')$，$M_a=\max(|a|,|a'|)$，有 $\delta\mid k$。即使放宽 $s,t$ 为整数，线性方程至多 $O(1+S\delta/M_a)$ 个解，因为步进的两坐标至少一个步长为 $M_a/\delta$。在 $M_a\asymp D$ 上只有 $O((D/\delta)^2)$ 个频率对。$D\lesssim H<S$，故每个 $\delta$ 合计至多 $\lesssim SH/\delta$，按 $k$ 的除数合回即可。这在 $K<S$ 时仍按比例减少。

## 4. 每个 $r$ 是谱层上的一枚素数

照 [487 第 3 节](487-averaging-the-quotient-at-the-right-level.md) 在 $g/G,j/J,k/K,c/C,s/S,t/S$ 分离平滑参数，保留
$$
        \frac{4\pi\sqrt{A|jk|}}{\sqrt Q\,c}\asymp_{\log} Z,
           \qquad Z^2=\frac{G}{F T_0}
$$
上的共同测试函数。$\widehat w_2$ 中 $g/G$ 依赖的分离在固定正紧区间完成，所有归一化导数可损任意小幂。无需把 $g/(g,j)$ 的限制分离。对每个所得模式，第一列正是 [552](552-averaging-the-inverse-over-the-outer-prime.md) 的 $U_j(r)$，第二列是 $B_{s,t}(k)$ 带分离权。模式系数可以随 $s,t$ 改变，第一列中除了显式的逆元，系数不依赖 $r$。因 $r$ 在光滑量内至多有尺度帽，这一性质在分离后仍保持。高阶截断及各次任意小幂按 (3) 的使用余量选定。

用 [487 式 (3)](487-averaging-the-quotient-at-the-right-level.md)，层为 $Qr$，固定指标为 $A$，提出 $N\sqrt Q\asymp NS$。有
$$
   1+\sqrt A/(Qr)\ll1,\qquad
   1+JK/(Qr)\ll1+GH/(S T_0),
$$
因 $3\sigma>1/2$。用 552 式 (5) 取 $\ell=(s,t)$，$\#\mathcal L\ll S^2$，及 (4)，保留 $\kappa\mid r$ 的两份整除后，两列总费用至多
$$
            \lesssim S\sqrt{J/G}\,\sqrt{S^2\cdot SH K}.
$$
$(r,s t)=1$ 只在使用谱式时要求。放大范数和可以增加被排除的三元组。(3) 中光滑参数的代价至多 $\lesssim(F T_0/G)^\theta$。其余部分除以 $N^2 S^3$ 后即
$$
          \frac{NS\cdot S\sqrt{J/G}\sqrt{S^2\cdot SH K}}{N^2 S^3}
                        =\frac{HS^{3/2}}{N\sqrt{T_0}}.
$$
这证明 (3)。若将短 $j$ 列用固定 $r$ 的完整大筛估计，会多出 $1+G^2/J$ 的平方根。

## 5. 还需的频率范围

在 (3) 令 $x_0=\log_A(F/G),\ y_0=\log_A T_0$，两数都至少为 $-o(1)$。若
$$
                   \frac{57}{25}x_0+y_0\ge.162 ,
$$
则 $x_0+y_0\ge.071-o(1)$，而 $f+h-\sigma\le.020605$，末因子有界。另有
$$
   (1-\theta)x_0+(1/2-\theta)y_0\ge.06328125,\qquad
                     h+3\sigma/2-\nu\le.06285 .
$$
因此 (1) 只需在下列块上再给出幂节省，
$$
     \boxed{\qquad G>A^{.037},\qquad
       JK>G H S^2 (F/G)^{57/25} A^{-.162}.\qquad}                   \tag{5}
$$
可以对 (2) 先合回四种符号，用单侧界。中心处 $G\asymp F$ 时，$J,K$ 的上端指数为 $.2475,.3725$，乘积下端指数为 $.458$。在两个上端一起取到时 (3) 的指数仍为 $+.0725$。这个上界处理短频率有用，在长频率处比 551 式 (3) 对全部投影的 $+.020$ 还大。

[复验程序](check_553.py) 比较含筛频的 30 个有限和、5,760 个非零差位置，核 32,256 次表示和 528 个参数测试。[ProductOfTheTwoRemainingFrequencies.lean](ProductOfTheTwoRemainingFrequencies.lean) 查 8 条局部代数。运行 `python -B -X utf8 collab/codex/check_553.py`。解析分离、谱界及 (3) 是书面推导，(5) 的长频率问题未解决。
