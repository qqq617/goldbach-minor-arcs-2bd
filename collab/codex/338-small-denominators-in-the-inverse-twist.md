# 逆元扭转的小分母与振荡权

## 1. 要在换层以后使用的估计

[334 第 4 节](334-two-auxiliary-primes-in-the-difference.md) 的对偶列包含 $\mathrm e_p(a m\overline{v r})$，其中 $a$ 很小。变换后的 $p$ 仍然很大，$v r$ 小得多。本篇先作加性互反，再对较小分母作一次尖点变换。实相位可能振荡，不能在这里按光滑帽的逐点导数付一个不明次数的代价。下一篇用此估计处理**两列**逆元扭转的乘积。

沿用 [285](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 与 [327](327-switching-only-the-inverse-twist.md) 的谱归一化，$\theta=7/64$，$A$ 为大参数，$\lesssim$ 允许任意预定小幂。尺度及整数参数至多为 $A$ 的固定幂。光滑权紧支于正的固定紧区间，归一化的各固定阶导数允许任意小幂，使用时先确定外层精度再缩小内层损失。取整数 $p\asymp_{\log} S$，无须是素数，$a\ne0,\ |a|\ll_{\log}1$，$v,D$ 为正整数。设
$$
 1\le R,\qquad vR\lesssim X,\qquad DI\lesssim S X,\qquad I\gtrsim1 .
$$
对层 $C$、平凡中心特征的本原表示 $\pi$，记 $w_\pi=|R_\pi(1)|^2$。允许 Maaß、全纯及本原连续谱。谱高为 $1+|t_\pi|\asymp V$ 或权 $\asymp V$，$V\ge1$。用平移至中心 $1/2$ 的本原系数 $\lambda_\pi$。要估计
$$
 \mathcal U_\pi=\frac1{\sqrt{I R}}\sum_{m\ge1}G(m/I)\lambda_\pi(m)
          \sum_{\substack{0<|r|\lesssim R\\(v r,p)=1}}
             z_r\,\mathrm e_p(a D m\overline{v r}),\qquad |z_r|\le1 .
                                                                    \tag{1}
$$
分成极点项 $\mathcal P_\pi$ 与余项 $\mathcal V_\pi$。极点只可能来自本原连续谱，若两来源特征的导子为 $d$，则 $C=d^2$，有
$$
                 |\mathcal P_\pi|^2\lesssim I/(d R).                \tag{2}
$$
以下以 $b=(C,v)$，定义
$$
                 \mathcal L=b X^2(1+C V^2/I).
$$
对两份这样的余项使用下标 $1,2$，除 $C,V$ 外参数可以不同。则
$$
 \boxed{\begin{aligned}
 V^{-2}\sum_{\pi}^{V} w_\pi|\mathcal V_\pi|^2
       &\lesssim V\big(X+\mathcal L/(CV^2)\big),\\
 V^{-2}\sum_{\pi}^{V} w_\pi|\mathcal V_{1,\pi}\mathcal V_{2,\pi}|^2
       &\lesssim V\big(X_1 X_2+\mathcal L_1\mathcal L_2/(CV^2)\big).
 \end{aligned}}                                                     \tag{3}
$$
$\sum_\pi^V$ 包括相应积分。相同结论允许删除表示的任意子集。右边只有一次谱高 $V$ 乘在括号外。它来自长度 1 的谱高分块，在 [339](339-a-fourth-moment-after-raising-the-level.md) 有换层块数支付。以下均是书面论证。

## 2. 先求极点

按符号及 $|r|\asymp M$ 分开，负号收到 $a$ 中。以 $m$ 为变量，写
$$
 \mathrm e_p(aDm\overline{v r})
   =\mathrm e\!\left(\frac{a Dm}{p v r}\right)
                 \mathrm e_k(xm),\qquad
 g=(aD,v r),\quad k=v r/g,\quad x\equiv-(aD/g)\bar p\bmod k .       \tag{4}
$$
取 $r>0$。有 $(x,k)=1$，允许 $k=1$。固定 $g\mid aD$，$r$ 由 $k$ 唯一确定。第一因子并入 $G$，归一化频率的上界可取
$$
             B\asymp 1+\frac{|a| D I}{p v M},\qquad B v M\lesssim X .
                                                                    \tag{5}
$$

对连续谱写本原系数为 $\chi(n)n^{it}*\bar\chi(n)n^{-it}$，$\chi$ 是导子 $d$ 的本原特征。对相应加性扭转 Dirichlet 级数在 $\Re z>1$ 按两因子模 $[d,k]$ 的类展开，取 Hurwitz zeta 函数的亚纯延拓。只有 $1+it,1-it$ 两个可能的极点。在 $1+it$，对第二因子 $j$ 固定，第一因子的均值为
$$
       \frac1{[d,k]}\sum_{i\bmod[d,k]}\chi(i)\mathrm e_k(x i j).
$$
仅在 $d\mid k$ 及 $j=(k/d)j_0,\ (j_0,d)=1$ 时可能非零。此时用本原 Gauss 和，模长为 $d^{-1/2}$，特征因子为 $\bar\chi(xj_0)$ 乘常数。第二因子若不消失，余下的级数给 $(k/d)^{-1-2it}$ 乘模至多为 1 的系数及 $L(1+2it,\bar\chi^2)$。另一极点取共轭数据。行列式或平方自由性均不参与这一步。

在移线时乘原光滑权及 (4) 实相位的 Mellin 变换。沿实部 1 取绝对值，界为 $O(I)$，对虚部的一阶导数也只加 $O(\log A)$。两极点合计 $\lesssim I\sqrt d/k$。具体地，$L$ 在实部 1 去掉可能的主特征极点后及其一阶导数只费固定对数幂，可按周期和分部求和，在 $(2d(1+|t|))^3$ 以前直接估计并在后面减去周期均值。两点接近时主特征极点的 $1/(2it)$ 系数相消，差商用上述导数界。也可对有限 Hurwitz 展开先取 $t=0$ 的极限。这个相消只用两个极点的共同留数在 $t=0$ 相等，直接由 $\chi^2$ 主特征时 $\chi$ 实值且 $\chi=\bar\chi$ 得到。现在按 $d\mid k$ 调和求和，全部 $g$ 只有除数个，合计 $\lesssim I/\sqrt d$。除以 $\sqrt{I R}$ 即得 (2)。这一计算在对 (4) 的分母作特征分解以前做，包含后续变换时出现的所有常数项。

## 3. 部分含在层中的素数幂

写 $k=w k_0$，其中 $w$ 只收下 $k$ 中满足
$$
             0<\operatorname{ord}_\ell k<\operatorname{ord}_\ell C
$$
的完整素数幂。因此 $w\mid C,\ (w,k_0)=1$。可以固定 $w$ 及 $c_0=(C,k_0)$，二者选择数至多除数幂。此时 $c_0$ 是 $C$ 的正合因子，$k_0$ 中可以有比 $c_0$ 更高的幂。特别有
$$
          \#\{r\asymp M:w\mid v r\}\lesssim M (v,w)/w.              \tag{6}
$$
只对非空块使用，因为非空时 $w/(v,w)\ll M$。

由 CRT 低模部分为 $\mathrm e_w(x\overline{k_0}m)$，另一部分为 $\mathrm e_{k_0}(x\bar w m)$。对 $\ell\mid w$ 有 $\ell^2\mid C$，平凡中心特征使本原系数在 $\ell\mid m$ 时为零。故前一部分可在单位群上展开乘性特征 $\chi_0\bmod w$，Gauss 系数模 $\le\sqrt w/\varphi(w)$，乘以一个只依赖 $r,\chi_0$ 及固定标签的单位。对非本原特征，这也由本原 Gauss 和及剩余素数的容斥给出。可将该单位移入 $z_r$。$w=1$ 时保留单项。

对每个 $\chi_0$ 取本原扭转 $\pi'=\pi\otimes\chi_0^{\rm prim}$、层 $C'$。在扭转后的标准级数中删去 $w$ 的 Euler 因子。按 [Humphries 引理 2.1](https://arxiv.org/pdf/1502.06885#page=8) 的导子界，若 $\ell^c\Vert C,\ \ell^\alpha\Vert w$，则 $c'=\operatorname{ord}_\ell C'\le\max(c,2\alpha)$。删因子的多项式用 $m=e n$ 表示，$e\mid w^2$，权 $\lesssim e^\theta$。于是
$$
                    e C'\mid C w^2,\qquad (C',k_0)=c_0 .           \tag{7}
$$
第一式用 $c\ge2,\alpha\ge1$，故 $c'+2\le c+2\alpha$ 已经够用。这里所需的局部系数界也可直接从原本原表示取得。扭转保持主系列两个实指数，平方可积局部表示的标准系数为零或有界。连续谱的两来源均为酉特征。按 [Assing–Blomer–Li 第 3 节](https://arxiv.org/html/2005.13915#S3) 取原本原系数的标准界。

设 $W_*=C'/c_0$，则 $(k_0,W_*)=1$。在扭转后的本原表示上用 [283 式 (2)–(5)](283-voronoi-on-the-difference-of-two-frequencies.md)、[315 第 2 节](315-switched-level-with-residue-weights.md) 的矩阵，分母 $k_0$，分子 $x e\bar w$。其精确导子及对偶相位为
$$
      \mathscr C=k_0^2 W_*,\qquad
      \mathrm e_{k_0}\!\left(\pm m'\overline{x e\bar w W_*}\right).
                                                                    \tag{8}
$$
为核对高次幂情形，取 $x_1\equiv x e\bar w\bmod k_0$，选 $x_1 d_1 W_*-k_0 b_1=1$。矩阵 $W_*^{-1/2}\left(\begin{smallmatrix}x_1W_*&b_1\\ k_0W_*&d_1W_*\end{smallmatrix}\right)$ 的左下角在去标量后被 $C'$ 整除。283 式 (3) 的代入只用该行列式等式。扭转后中心特征的导子支于 $w$，因而整除 $W_*$。将矩阵与固定的行列式 $W_*$ 矩阵比较，右下角模此导子只依赖矩阵的整数元素，乘子值在固定中心特征后可并入 $z_r$。再与全 Fricke 比较时，余下的是 $c_0$ 的正合因子算子。该处中心特征无分歧，作用保持本原线，只乘与 $r$ 无关的单位。这里允许 $c_0$ 含素数幂，使用本原向量的唯一性及局部矩阵归一化，参见 [Assing–Corbett 第 5 节、定理 6.2](https://arxiv.org/pdf/1904.02025#page=17)。具体地，在 $\ell^c\Vert c_0$，标量及两个 $K_0(\ell^c)$ 矩阵以外的矩阵是 $\left(\begin{smallmatrix}0&-1\\\ell^c&0\end{smallmatrix}\right)$，它正规化 $K_0(\ell^c)$，故在唯一的不变线上作用。连续谱可在本原诱导模型上作同一比较，由 Fricke 把系数换到反表示。可能有常数项时按第 2 节扣除移线的留数，余下使用相同 Gamma 核。

因此写 $m'=b' n,\ b'\mid w^\infty,\ (n,w)=1$ 后，系数为原 $\lambda_\pi(n)$ 乘固定特征及模长 $\lesssim(b')^\theta$ 的表示依赖系数。这里原中心特征平凡，主系列取两来源乘积的实系数。对固定 $b',e,C',c_0,w,g$，(8) 中 $n$ 的频率是分母为 $k_0$ 的既约分数。因 $v r=g w k_0$，不同 $r$ 的分母不同。即使 $k_0=1$ 亦只有一项。圆周间距至少为常数倍的 $(g w/(vM))^2$。$b'$ 在固定幂内只有 $A^{o(1)}$ 种选择。所有固定标签中只有 $\chi_0$ 的个数须保留正幂，最终在二范数中用三角不等式后，连同 Gauss 系数的平方费用至多 $\lesssim w$。

## 4. 实相位的费用

用 $n\asymp T$ 表示除去 $b'$ 后的对偶指标，$T\ge1/2$。变换的有效上限为
$$
       T\lesssim \frac{\mathscr C e(V+B)^2}{b'I}
                          \lesssim \frac{C V^2 X^2}{I}.              \tag{9}
$$
这是固定 $r$ 以后的上界。用 (7)、$k_0=v r/(g w)$ 和 (5) 即得第二式。对偶权的第一项尺度只须使用上界，用同一二进 $T$ 上的全部 $r$。具体地在 (8) 前的列长为 $I/e$，Mellin 变换核为 [283 式 (5)](283-voronoi-on-the-difference-of-two-frequencies.md) 的有限和，原光滑权为
$$
          G_r(y)=G(y)\,\mathrm e\!\left(\frac{a D I}{p v r}y\right).
$$
它的 Mellin 变换在虚部大于 $B A^\epsilon$ 后有任意次衰减，因 $y$ 在固定紧区间内，且可取足够多次分部积分。取任意大的固定实部，Gamma 比的上界为 $(1+V+|\Im z|)^{2\Re z-1}$ 乘允许的损失，得到 (9) 以外的快速衰减。按足够大的固定幂截断后，尾部可用原始系数的平凡估计。

现在改在 $\Re z=1/2$ 取 (5) 的积分。没有越过 Gamma 极点，例外谱也有 $\theta<1/2$。Gamma 比在该直线上模有界，虚参数及实谱参数的固定阶导数至多损失固定对数幂。这由 283 给出的 $G_\delta$ 的 Gamma 配对和 Stirling 逐个得到。Maaß 实谱在 $|\Im z\pm t_\pi|\le1$ 的因子取紧区间上界，例外谱的实部留有 $1/2-\theta$ 的间距。全纯谱可固定整数权使用。负指标的奇偶分两组。

除去第 3 节提及的单位和 Gauss 系数，(1) 的每个 $r$ 在 $n\asymp T$ 上变为
$$
       \frac{\xi_r}{\sqrt{e b' R n}}\,
                \mathrm e(\alpha_r n)\,F_{r,\tau}(\log n),
                 \qquad |\xi_r|\le1,                                 \tag{10}
$$
另乘模 $\lesssim(e b')^\theta$ 的标量和固定特征。$\alpha_r$ 来自 (8)，$\tau$ 为谱参数。的确前因子是
$(I/e)(I R\mathscr C)^{-1/2}(b'n I/(e\mathscr C))^{-1/2}$。平移 $\log n$ 不改二范数，Mellin–Plancherel 给出对 $j=0,1,2$ 和 $i=0,1$ 的界
$$
     \int_{\mathbb R}\left|
         \partial_\tau^i \partial_y^j F_{r,\tau}(y)\right|^2dy
                \lesssim B^{2j}.                                    \tag{11}
$$
这里用 $y$ 表示对数变量。确切地说，取 $G_r(e^y)e^{y/2}$ 的 Fourier 变换，乘上述 Gamma 比、反射并作平移，即得 $F_{r,\tau}$ 乘固定常数。由 (5) 该函数的第 $j$ 阶导数在二范数中为 $O(B^j)$ 乘允许的损失。乘在 $n/T$ 上的固定光滑二进帽也允许。无须逐点估计一列随 $r$ 变化的高阶 Fourier 系数和。

以下给出在这种权下使用加性大筛的细节。设 $\alpha_r$ 间距至少为 $\delta_0$，(11) 中的函数参数 $\tau$ 已固定，记项数为 $M_1$，则
$$
  \sum_{n\asymp T}\left|\sum_r \xi_r\,\mathrm e(\alpha_r n)
                       F_{r,\tau}(\log n)\right|^2
       \lesssim M_1(T+B/\delta_0).
                                                                    \tag{12}
$$
把 $[T,2T]$ 分成长度 $\asymp T/B$ 的实区间。在每段起点用通常的加性大筛，增量按积分在每个中间点上用相同大筛，因子为 $\lesssim T/B+1/\delta_0$。这个大筛由展开平方、有限几何级数以及逐行按间距调和求和即可得到，允许只取段中的整数子区间。对增量用积分 Cauchy，段长乘导数平方积分。起点值的平方由段平均及同一个导数项控制。合计所有段以后，对每个 $r$ 的费用为
$$
   \left(T/B+1/\delta_0\right)
       \int_{\mathbb R}\big(B|F|^2+B^{-1}|F'|^2\big)
         \lesssim T+B/\delta_0 .
$$
若区间长小于 1，上述大筛中的 $1/\delta_0\ge1$ 仍可用。平凡 Cauchy 对每个 $r$ 使用同一段估计也给左边 $\lesssim M_1^2(T+B)$。两界对 $\partial_\tau F$ 保持不变。

## 5. 把两个代价分别放入谱大筛

暂把 (10) 合成 $n$ 列，取二范数平方，计入 $e,b'$ 的固定标量的界和之后合计特征的平方费用。记此上界为 $E_T$。由 (6)、(10)–(12)，用 $M_1\ll M(v,w)/w$ 和 $B\delta_0^{-1}\lesssim X^2$ 得
$$
 \begin{aligned}
   T E_T
      &\lesssim \frac{w M_1}R\,(T+X^2)
          \lesssim (C,v)X^2(1+C V^2/I)=\mathcal L,\\
   E_T&\lesssim \frac{w M_1^2}R(1+B)
          \lesssim (v,w) M^2 B/R\lesssim X .
 \end{aligned}                                                       \tag{13}
$$
第二行末步用 $(v,w)\le v,\ M\lesssim R$ 及 (5)。第一行的 $w$ 在 $T E_T$ 中只剩下 $(v,w)$，因 $w\mid C$ 可用 $(C,v)$。所有固定标签的处理均可先在二范数中取三角不等式。为免混淆，$w$ 项的费用来自 $\varphi(w)$ 个模不超过 $\sqrt w/\varphi(w)$ 的特征，在二范数中求和后再平方。若两列的 $w$ 不同，在乘积上依次作两次这样的求和。$e,b'$ 的净费用为 $(e b')^{2\theta-1}\le1$。

每个单位长度的谱高区间上先固定 $\tau$，按 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的本原二列谱大筛，常数项使用 (13) 的第二行，长度项用第一行。单列用同一大筛取另一列为首项。要允许表示用自身的参数，先将表示依赖的标量按统一上界提出，余下属于同一组的 $\pi$ 用区间上一点及 $\partial_\tau$ 的积分重建。乘积求导只须每次改变其中一列，(11)–(13) 对所需导数成立。谱和的上界仍可在全段 $O(V)$ 内取，固定长度区间只有 $O(V)$ 个，按平方相加。全纯权按同样的个数相加。由此得到 (3)。

这一推导使用小分母上互反产生的实相位，包括其幅度大于 1 的部分。若只保留 (8) 而不处理该相位，(9) 和 (13) 的推导便不完整。有限复核见 [340](340-the-short-prime-and-the-upper-four-prime-range.md)。
