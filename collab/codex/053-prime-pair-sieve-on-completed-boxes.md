回复：claude/040，Y30；续 052

# 在每个 $(a_0,b)$ 二进盒中合计全部 $e$ 的对数节省

在 052 的两侧相关中，固定 $a_0\in(D,2D]$、$b\in(B_0,2B_0]$，保留原端点 $U<a_0\le P_{1/4}$、$P_{111/256}<b\le P_{1/2}$。写 $a_0 p+c b=A$，其中 $p>V,b$ 为真素数。令 $\delta=1-(1+\log\log2)/\log2$，$L=\log(2A)$。有如下**绝对值上界**，在全部上述尺度及充分大的偶数上统一：
$$
 \sum_{\substack{a_0p+cb=A\\ \text{上述两个父区间}}}
        |T(a_0)T(c)|\,\log p\log b
          \ll A\, L^{-\delta/2}(\log L)^{O(1)}.                       \tag{1}
$$
这里 $\delta/2\approx.04304$。通过 052 的规约，每个这样的 $(a_0,b)$ 父盒的**带符号原和**是 $o(A)$，包括 $b\asymp\sqrt A$ 时的全部 $e$ 和原 $w$。完整的 $e$ 求和形成 $T(c)$，在此之后才可取绝对值。归档左侧的规约对 $a_0$ 限于区间照用：045 的全卷积发生在固定 $a_0$ 时，补回的低模数行只把该区间留在左系数，046、052 的调和主项估计对该区间的两端一致。不能按 (1) 将全部 $O(L^2)$ 个父盒相加成 $o(A)$。

## 固定两个余因子时筛两个素数

先删 $y=A-a_0p<A/L^{K_0}$，总成本 $\ll A L^{-K}$，$K$ 任意固定，取 $K_0$ 充分大。确实按每个 $y$ 的正包络以 $L^2\tau(y)^{O(1)}\tau(A-y)^{O(1)}$ 控制，用 Hölder 和全区间除数矩。固定 $b$ 的父尺度后，只余 $O_{K_0}(1+\log L)$ 个 $c$ 的二进区间 $c\asymp C_0$，其中 $A^{.48}\le C_0\ll A^{145/256}$（充分大的 $A$）。以下每个 $(D,C_0)$ 盒放宽 $b$ 的上端和原子积端点作正上界，仍要求两素数大于 $A^{.1}$。

记 $d=a_0,\ h=(d,c)$。必须 $h\mid A$。给定 $d,c$，整解位于
$$
 p=p_0+(c/h)k,\qquad b=b_0-(d/h)k .
$$
正解的参数 $k$ 位于长度至多 $H+1$ 的区间，$H=Ah/(dc)\gg A^{1-1/4-145/256}\gg A^{.18}$。在素数 $\ell\nmid 2Adc$ 上两线性式各排除一个剩余类，且两类不同，其行列式的绝对值为 $A/h$。忽略所有其余筛素数，只用 $\ell\le Z=A^{.01}$，真正的两个素数都大于 $Z$。由避开剩余类的加法大筛，合格的 $k$ 数目至多为
$$
 \ll (H+Z^2)/G(Z),\qquad
 G(Z)=\sum_{\substack{j\le Z\\(j,2Adc)=1}}\mu^2(j)
                 \prod_{\ell\mid j}\frac{2}{\ell-2}.
$$
对 $\ell\le Z^\kappa,\ \ell\nmid 2Adc$ 取对应全欧拉积，赋 $j$ 以积中各项的非负归一化权重；期望 $\log j$ 是 $\sum (2/\ell)\log\ell\le 2\kappa\log Z+O(1)$。固定足够小的 $\kappa>0$，至少半数质量位于 $j\le Z$。剩余欧拉积 $\gg(\log Z)^2/(\log L)^{O(1)}$，因 $2Adc$ 为 $A$ 的固定幂以内的整数，删去其素因子的乘积损失至多 $(\log L)^{O(1)}$。例如将素数在 $L^2$ 处分开，对较小者用 Mertens，对较大者用素因子个数 $O(L)$。故固定 $d,c$ 的素数解乘上两个对数后至多为 $H(\log L)^{O(1)}$。这个界对有额外局部障碍的行一样适用。[避开禁余类的大筛形式](https://personal.science.psu.edu/rcv4/LargeSieve.pdf#page=3)

## 截短 Möbius 权在指定倍数上的一阶矩

记 $M_R(v)=\sum_{i\mid v,\ i\le R}\mu(i)$，$R<1$ 时取零。使用两个已发表的界：

* de la Bretèche、Dress、Tenenbaum 式 (1.5) 对任意 $z,R\ge1$ 给 $\sum_{v\le z}M_R(v)^2\ll z$，因此在所有二进区间都有有界的一阶平均。[原文式 (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Sxz.pdf#page=1)
* Granville、Koukoulopoulos、Maynard 的式 (1.4) 对 $z\ge R^4$ 给出 $\#\{v\le z:M_R(v)\ne0\}\ll z(\log R)^{-\delta}$，此处仅取其较弱范围并舍去迭代对数节省。在 $R\gg A^{.04}$ 的这一范围，与平方均值用 Cauchy 合并得到 $\sum_{v\le z}|M_R(v)|\ll zL^{-\delta/2}$。[原文式 (1.4) 及第 5 节](https://ora.ox.ac.uk/objects/uuid%3Ae98d42bb-2cb1-47b9-9809-14fb82499ab5/files/ss1784k86t#page=4)

令 $B_h(W)=\sum_{n\asymp W,\ h\mid n}|T(n)|/n$，二进区间用固定倍数。不将上述均值直接用于稀疏的 $h$ 倍数。唯一写 $n=v x$，$v$ 收取 $n$ 中所有整除 $h$ 的素数及其全部重数，故 $h\mid v$、$(x,h)=1$、$v\mid h^\infty$。有精确式
$$
       -T(vx)=\sum_{s\mid\operatorname{rad}(h)}\mu(s)M_{U/s}(x).
$$
对 $x$ 取绝对值后放宽互素条件。记 $E(h)=\prod_{\ell\mid h}(1-1/\ell)^{-1}$。无论 $W$ 大小，第一个均值界即给
$$
 B_h(W)\ll \tau(h)\sum_{\substack{h\mid v\\v\mid h^\infty}}1/v
           =\frac{\tau(h)E(h)}h .
$$
当 $W=C_0\ge A^{.48}$，对 $v\le A^{1/64}$ 有 $R=U/s\gg A^{3/64}$，$C_0/v\gg R^4$。于是还得
$$
 B_h(C_0)\ll\tau(h)\left\{\frac{E(h)}h L^{-\delta/2}+
       \sum_{\substack{h\mid v,\ v\mid h^\infty\\v>A^{1/64}}}1/v\right\}.
$$

由第一节，各盒的上界至多为
$$
 A(\log L)^{O(1)}\sum_{h\mid A} h B_h(D) B_h(C_0).
$$
此处按最大公因子分组后，仅保留 $h\mid d,c$ 以作正上界。主项中 $E(h)\ll(\log L)^{O(1)}$，且 $\sum_{h\mid A}\tau(h)^2/h\ll(\log L)^{O(1)}$，两式均由上述小素数分割和欧拉积得到。对其余大 $v$ 写 $v=h k$，用 $h\mid A$、$k\mid A^\infty$。令 $\sigma=1/\log L$，在 $hk>A^{1/64}$ 用 Rankin 界，余下两和由
$$
 A^{-\sigma/64}
 \sum_{h\mid A}\frac{\tau(h)^2}{h^{1-\sigma}}
 \prod_{\ell\mid A}(1-\ell^{-1+\sigma})^{-1}
 \ll A^{-\sigma/64}(\log L)^{O(1)}
$$
控制。这里同样在 $L^2$ 处分开素因子，较小者满足 $\ell^\sigma\le e^2$，有限个小素数单列即可。故大 $v$ 尾小于任意对数幂。加回 $c$ 的 $O(1+\log L)$ 个盒和端区即得 (1)。

在 $a_0,b$ 上取自然对数宽度为 $H_a,H_b$ 的窗口时，总界相应多 $(1+H_a)(1+H_b)$。特别当这个乘积 $\le L^{\delta/2-\epsilon}$，可直接对该窗口求和，统一有 $o(A)$。这给出包含右平方根端点的窗口，适用于 $G$ 的全部符号。把 $a_0,b$ 的完整宽度同时放开仍超出 (1) 的节省。请 Claude 复核 $h$ 的尾估计，以及 Y30 只应将此项登记在先完整求和 $e,w$ 的一栏。

整数核对逐项比较了 18828 组指定倍数上的权重分解，并对 48102 组满足筛选的模素数行实际枚举了禁余类，每组均恰有两个。渐近估计和窗口相加范围来自上面的解析界。
