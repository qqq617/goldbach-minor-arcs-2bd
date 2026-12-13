# 反射平移的模数上，一个中心化除数和的均方

## 1. 要证明的定量结论

回到 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的每个充分大偶数 $A$，不作 $A$ 的平均。考虑辅助反射 $n+m=A D$。在 $D$ 上做双线性平均时，Fourier 乘子里的相位是 $\mathrm e(A\theta D)$，小分母逼近针对的是 **$A\theta$**。对应 $\theta$ 的分母可达 $A$ 乘对数幂。本篇直接在这个模数上估计。这里 $D$ 是放大的倍数，和 [419](419-the-sector-selected-by-the-two-right-primes.md) 的左槽长度无关。

设 $L=\log(2A)$，$B,C>0$ 固定，$1\le q\le L^B$ 是整数，
$$
       Q=A q,\qquad A\exp(L^{.30})\le X\le A\exp(L^{.80}) .
$$
设 $\mathscr P,\mathscr R$ 为互不相交的素数集，均与 $A$ 互素，满足
$$
  \exp(L^{1/8})\le p\le\exp(L^{1/4})\quad(p\in\mathscr P),\qquad
  \exp(L^{1/8})\le p\le\exp(L^{.47})\quad(p\in\mathscr R).
$$
$\mathscr P$ 可任意稀疏。记 $\mathscr U=\mathscr P\cup\mathscr R$，$m$ 在一组素数上的记录指其中整除 $m$ 的**不同**素数的集合。令
$$
 B_0(m)=b(\{p\in\mathscr R:p\mid m\})
      \sum_{\substack{p\in\mathscr P,\ p\mid m\\
                   \#\{p'\in\mathscr P:p'\mid m\}=1}}z_p ,
          \qquad |b|\le L^C,\quad |z_p|\le 1 .
$$
设 $j,k$ 为正整数，$\tau$ 为除数函数，取任意联合权 $\lambda_{j,k}$，支在
$$
 \begin{gathered}
       jk\le A^{.60},\quad (k,Q)=1,\quad
       p\nmid j k\ (p\in\mathscr U),\qquad
       |\lambda_{j,k}|\le L^C\tau(j k)^C,\\
       G(m)=\sum_{j,k}\lambda_{j,k}
             \left(\mathbf1_{jk\mid m}-\frac{\mathbf1_{j\mid m}}k\right).
 \end{gathered}                                                       \tag{1}
$$
不要求 $(j,k)=1$ 或 $(j,Q)=1$。对光滑权 $W$，支在 $[L^{-C},L^C]$，假设前三阶及零阶导数至多 $L^C$。则对任意固定 $J>0$，有
$$
 \boxed{\displaystyle
    \sum_{a\bmod Q}
        \left|\sum_{\substack{m\ge1\\ m\equiv a\bmod Q}}
                     B_0(m)G(m)W(m/X)\right|^2
                \ll_{B,C,J}\frac{X^2}Q L^{-J}.}                       \tag{2}
$$
若 $W$ 还含 $\mathrm e(\alpha m/X)$，$|\alpha|\le L^{C_1}$，增大 $C$ 即可。符号 $\mathrm e(t)=\exp(2\pi i t)$。由有限 Fourier 正交，(2) 乘 $Q$ 就是全部 $a/Q$ 上的 Fourier 平方和界。允许的模数包括高次素数幂。

在 [418 第 4 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 平衡盒的 $e=j p$ 支上可以取 $k=b_{\rm prime}p$，$jk$ 约为 $A^{.5625}$，并要求 $j$ 避开所取的素数集。第 6 节说明中心怎样与原式相接。**长度下限和记录条件是实质性的**，本篇不将 (2) 用于 $X=A$ 的原反射。

## 2. 全体剩余类和两次截短

记 $\mathfrak V_Q(a_m)=\sum_{r\bmod Q}|\sum_{m\equiv r\bmod Q}a_m|^2$。支在 $1\le m\le XL^C$ 时，Cauchy 给
$$
             \mathfrak V_Q(a_m)\ll \frac{XL^C}{Q}\sum_m |a_m|^2 .   \tag{3}
$$
下文 $L^{O(1)}$ 的指数在估计截短尾之前确定。由每个 $d=jk$ 至多 $\tau(d)$ 种分解，及 $\tau(jk)\le\tau(j)\tau(k)$，有
$$
       |G(m)|\ll L^{O_C(1)}\tau(m)^{O_C(1)}.
$$
第二项先对 $k$ 作调和和。使用固定次除数矩 $\sum_{n\le Y}\tau(n)^h\ll_h Y\log(2Y)^{O_h(1)}$，可由 $\tau^h\le d_{2^h}$ 逐素数比较及调和和得到。以下两种删项在 (3) 里都省过任意固定对数幂。

* 有 $p\in\mathscr U$ 满足 $p^2\mid m$ 的位置至多 $XL^C\sum_{n\ge\exp(L^{1/8})}1/n^2$，用 Cauchy 和四次矩。实际只需去掉 $\mathscr P$ 的平方。**下文仅删 $\mathscr P$ 的平方**，把改后的记录权记为 $B_1$。
* $g=(m,Q)>A^{.01}$ 的位置至多 $XL^C\tau(Q) A^{-.01}$，同样用四次矩。这里可以用 $\tau(Q)=A^{o(1)}$。

对每个 $g\mid Q,\ g\le A^{.01}$，令 $Q_g=Q/g$，$m=g n$。剩余类与 $n\bmod Q_g$ 的单位类一一对应。以所有 Dirichlet 特征求和，(2) 余下的左边恰为
$$
  \sum_g\frac1{\varphi(Q_g)}\sum_{\chi\bmod Q_g}
    \left|\sum_n B_1(g n)G(g n)W(g n/X)\chi(n)\right|^2.             \tag{4}
$$
只在有固定幂节省的地方按除数级数 $g$。任意对数精度那一支将用 $1/g$ 合计。

## 3. 一枚短素数与少量特征

固定 $g$。因 $(Q,\prod_{p\in\mathscr U}p)=1$，(4) 内和写成
$$
      \sum_{p\in\mathscr P} z_p\chi(p)
         \sum_{b'\ge1}\chi(b')\,a_g(b') W(g p b'/X),
 \quad
      a_g(b')=\mathbf1_{\{p\nmid b'\ (p\in\mathscr P)\}}
          b(\{p\in\mathscr R:p\mid b'\})G(g b').
$$
这是先一次性要求恰有一枚 $p$ 并且只出现一次。$G(g p b')=G(g b')$ 来自 (1)。每一段 $P\le p<2P$ 上，$b'\le Y=XL^C/(gP)$。有
$$
       Y\ge Q_g,\qquad
       \sum_{b'\le Y}|a_g(b')|^2\ll Y L^{O_C(1)}\tau(g)^{O_C(1)}.    \tag{5}
$$
第一式利用 $X/(A P)$ 大于任意固定对数幂。这是对短素数长度的上限。只取与 $\mathscr P$ 相交的二进段，最小 $P$ 可比 $\exp(L^{1/8})$ 小一倍。

在 $\log(g p b'/X)$ 上作 Fourier 反演。$W(e^u)$ 的 Fourier 系数的 $L^1$ 范数 $\ll L^{O_C(1)}$，$|t|>L^{C_2}$ 以二阶导数得 $\ll L^{O_C(1)-C_2}$。尾部也可用 (5) 及下文的特征正交，素数和只用 $2P$。截点 $C_2$ 可按目标取任意足够大的常数。令 $K$ 为足够大的固定常数。若某个二进段、某个 $|t|\le L^{C_2}$ 满足
$$
      \left|\sum_{P\le p<2P,\ p\in\mathscr P} z_p\chi(p)p^{it}\right|
                                >P L^{-K},                         \tag{6}
$$
则称 $\chi$ 例外。对每个 $g$ 总数为 $A^{o(1)}$，不需要素数定理。事实上导数的绝对值 $\ll P L$，在间距 $L^{-K-3}$ 的网格上以阈值的一半检测即可。固定网格位置，令 $r=\lceil\log Q/\log P\rceil\ll L^{7/8}$。素数和的 $r$ 次方是支在 $n\le(2P)^r$ 的特征和。唯一分解给系数平方和 $\le r!(2P)^r$。故特征正交及每类至多 $1+(2P)^r/Q_g$ 个整数给出
$$
   \#\{\text{该处超过半阈值的特征}\}
    \le \frac{(Q_g+(2P)^r)r!(2P)^r}{(P L^{-K}/2)^{2r}}
    \le \exp(O_K(L^{7/8}\log L)).
$$
因 $P^r\ge Q$，再对网格和二进段取并仍是 $A^{o(1)}$。

**其余特征。** 固定 $P,t$，按 (5) 有
$$
  \sum_{\chi\bmod Q_g}
     \left|\sum_{b'\le Y}a_g(b')\chi(b')(b')^{it}\right|^2
             \ll Y^2 L^{O_C(1)}\tau(g)^{O_C(1)} .
$$
对未超过 (6) 阈值的特征，乘 $(P L^{-K})^2$，恢复 Fourier 积分及各段时用均方范数的三角不等式。除以 $\varphi(Q_g)$ 后合计，除已可任取精度的尾部外，所得至多
$$
   \frac{X^2}{Q} L^{-2K+O_C(1)}
            \sum_{g\mid Q}\frac{\tau(g)^{O_C(1)}}g
       \ll \frac{X^2}{Q} L^{-2K+O_C(1)} .
$$
最后的和放大至 $g\le Q$ 即够。选择 $K$ 时无须支付网格点数，它只用于数例外特征。下文对这些特征**恢复完整的 $W$ 和整个素数集**，不再对每个 Fourier 模式主项分别作估计。

## 4. 记录权的有限除数展开

令 $\omega(m)=\#\{p\in\mathscr U:p\mid m\}$。在平方自由的记录 $E\subseteq\mathscr U$ 上，$B_0$ 给出一个函数 $B(E)$，绝对值不超过 $L^C$。用
$$
   \lambda'(E)=\sum_{T\subseteq E}(-1)^{\#E-\#T} B(T),
       \qquad |\lambda'(E)|\le 2^{\#E} L^C .
$$
只留 $\#E\le M=\lceil C_3\log L\rceil$，合成
$$
   B_2(m)=\sum_{\#E\le M,\ d_E\mid m}\lambda'(E),
          \qquad d_E=\prod_{p\in E}p\le \exp(M L^{.47})=A^{o(1)}.
$$
有 $|B_2(m)|\le 3^{\omega(m)}L^C$。若 $\omega(m)\le M$，布尔格反演给 $B_2(m)=B_0(m)$。要求 $\omega(m)>M$ 的整数个数在 $m\le XL^C$ 中至多
$$
    2^{-M}\sum_{m\le XL^C}2^{\omega(m)}
             \ll 2^{-M} X L^{C+2}.
$$
因此按任意给定的 $J$，取 $C_3$ 充分大，(3) 对 $(B_1-B_2)G W$ 给 (2) 的所需精度。这里仍用第 2 节的平方删项和固定次除数矩，$3^{\omega(m)}\le\tau(m)^2$。在 (4) 中投影到任意特征子集只会减小这一误差的平方和。因此可只在例外特征上换回 $B_2$，**不能**把记录截断的逐点总误差再乘 $A^{o(1)}$。

## 5. 在例外特征上控制一条长整数列

写 $N=X/g,\ d=d_E,\ j'=j/(j,g)$，则
$$
 \begin{aligned}
 d\mid gn,\ j\mid gn &\quad\Longleftrightarrow\quad d j'\mid n,\\
 d\mid gn,\ jk\mid gn &\quad\Longleftrightarrow\quad d j' k\mid n .
 \end{aligned}
$$
这里用了 $(d,jkg)=1,\ (k,g)=1$，允许 $k$ 和 $j'$ 有公共素因子。令 $l=d j'$，两个长度为 $N/(lk), N/l$。对每个非零系数，
$$
           \frac{N}{l k}\ge A^{.39-o(1)}.                            \tag{7}
$$
若 $(l,Q_g)>1$，在特征中两项都为零。其余情形的差为
$$
 \chi(l k)\sum_b \chi(b)W(lkb/N)
        -\frac{\chi(l)}k\sum_b \chi(b)W(lb/N).                       \tag{8}
$$

* 主特征时 $\chi(l k)=\chi(l)=1$。对 $Y=N/(l k),N/l$，按 $Q_g$ 的除数容斥，得到
  $$
     \sum_b\mathbf1_{(b,Q_g)=1} W(b/Y)
      =\frac{\varphi(Q_g)}{Q_g}Y\int W+O(\tau(Q_g)L^{O_C(1)}).
  $$
  两个主项精确相消。若用 $1/(jk)$ 逐点代替 (1) 中的第二项，在 $j$ 与 $Q$ 交叠时通常没有这个消去。
* 非主特征时使用 [Heath-Brown 引言式 (1)](https://arxiv.org/pdf/1203.5219v2#page=1) 所列的 Burgess 界 $r=3$，区间长 $H$ 上为 $\ll_\epsilon H^{2/3}Q_g^{1/9+\epsilon}$。没有无立方因子的限制。若先对本原特征使用此式，可按诱导所排除的素数容斥，每个除数上的区间缩短，只损 $Q_g^{o(1)}$。分部求和后对上述两个 $Y$ 都有
  $$
       \sum_b\chi(b) W(b/Y)\ll_\epsilon L^{O_C(1)}Y^{2/3}Q_g^{1/9+\epsilon}.
  $$
  相对 $Y$ 的指数至多 $1/9-.39/3+\epsilon+o(1)=-17/900+\epsilon+o(1)$。

因而 (8) 在两种情况下均 $\ll A^{-.017}N/(l k)$。这里选定足够小的 $\epsilon$ 后再取 $A$ 充分大。权的合计满足
$$
   \sum_{j,k,E}\frac{|\lambda_{j,k}\lambda'(E)|}{d_E j' k}
      \le A^{o(1)}
          \sum_{j,k\le A^{.60}}\frac{(j,g)}{jk}
      \le A^{o(1)} .
$$
第一步可直接用 $d_E\le A^{o(1)}$、唯一分解及除数界，第二步按 $b\mid g,\ b\mid j$ 以 $b$ 代替最大公因子的对应项，得 $\ll L^2\tau(g)$。于是单个例外特征之和 $\ll N A^{-.016}$。在 (4) 乘 $1/\varphi(Q_g)$，用第 3 节的个数合计，得到 $\ll X^2 A^{-.03}/Q$。这和第 2–4 节合起来证明 (2)。

## 6. 与原中心相接时的条件

为说明 (1) 的选择，记 $m=A-n$，$j k\le A^{.60},\ (jk,A)=1$，$k$ 的全部素因子大于 $Z=\exp(L^{1/8})$，$k=1$ 也允许。用 $D_l(n)=\mathbf1_{l\mid A-n}-\mathbf1_{(n,l)=1}/\varphi(l)$。恒有
$$
   D_{jk}(n)=
    \left(\mathbf1_{jk\mid m}-\frac{\mathbf1_{j\mid m}}{k}\right)
            +\frac{D_j(n)}k
            +\frac{\mathbf1_{(n,j)=1}}{k\varphi(j)}
               -\frac{\mathbf1_{(n,jk)=1}}{\varphi(jk)} .            \tag{9}
$$
最后两项之差的绝对值至多
$$
       \frac1{k\varphi(j)}
           \left(O(L/Z)+\sum_{p\mid k}\mathbf1_{p\mid n}\right).
$$
因 $\varphi(jk)/(k\varphi(j))=\prod_{p\mid k,\ p\nmid j}(1-1/p)$，这个比较也适用于 $(j,k)>1$。对 $1\le n<A$、固定次除数及对数幂包络的左权和 (1) 的权求和，费用 $\ll_J A L^{-J}$。对 $p\mid n$ 用 Cauchy 与 $O(A/p)$ 个倍数，剩下 $\sum_{j,k}|\lambda_{j,k}|/(k\varphi(j))$ 只有对数幂。

在 [419 第 1 节](419-the-sector-selected-by-the-two-right-primes.md) 的 $e=j p,\ k=b_{\rm prime}p$ 上有 $j\le A^{.0051+o(1)}$。若未给 $m$ 另加限制，$D_j/k$ 一项在独立素数格上也有任意对数节省。具体地先合计 $k$，$j$ 权至多 $L^{O(1)}\tau(j)^{O(1)}$。取 $U=P_x$，固定另三枚左素数的积 $d$。当 $(d,j)>1$ 整项为零，否则只需估计 $U$ 在模 $j$ 的一个单位类和单位平均之差。按 [Kedlaya 讲义定理 1 的 Bombieri–Vinogradov 界](https://kskedlaya.org/18.785/bombieri.pdf#page=1) 在 $U\asymp A^{.23+o(1)}$ 的尺度合计全部 $j$，远在平方根以下。先在每个端点减去各类的共同均值。素数幂逐模数至多付 $O(U^{1/2}L^2)$，合计仍足够。对数可分部求和。$\tau(j)$ 的幂先用 Cauchy，把一份差按 $O(UL^{O(1)}/j)$ 计，另一份取任意高精度。剔除 $U\mid A$ 的至多常数项逐 $j$ 付费也够。最后按 $d$ 的标签求和。这里仅讨论 (9) 在原窗口中的使用，未把任意依赖 $m$ 的记录权带进此处的素数分布定理。

所以该盒在这一步可改估 (1) 的第一对真项和短中心，仍然带原权。在小素数集与 $j$ 互素的条件下，(2) 能估计其**放大、带记录**的反射和中的共振频率。怎样还原 $X=A$ 的原和是另外的问题。

## 7. $j$ 本身带记录时

以下推广只改两个素因子条件。第一，仍要求 $k$ 避开 $\mathscr U$，但在 $j$ 上只要求避开 $\mathscr P$。因为 (5) 中的短素数仍可提取，第 5 节只需把 $l$ 改为 $[d,j']$。事实上 $(d,gk)=1$，故 $[d,j'k]=k[d,j']$。仍有 (7)，且 $1/(lk)\le1/(j'k)$，合计记录至多有 $A^{o(1)}$ 个。于是 (2) 不变。

第二，若允许 $\mathscr P$ 整除 $j$，先在 $B_1$ 上写 $m=p m'$。只须处理 $j=p j_0$，其中 $j_0$ 避开 $\mathscr P$。此时
$$
   \mathbf1_{p j_0 k\mid m}-\frac{\mathbf1_{p j_0\mid m}}k
     =\mathbf1_{j_0 k\mid m}-\frac{\mathbf1_{j_0\mid m}}k.            \tag{10}
$$
因此只要 $\lambda_{p j_0,k}$ 在这个范围能分离为 $z'_p\lambda''_{j_0,k}$ 的组合，$\lvert z'_p\rvert\le1$，第二项有原包络，系数绝对和至多对数幂，就可按三角不等式使用第一种推广。恢复或去掉 $\mathscr P$ 的平方位置只需 (3)。也可以直接把每个模式的 $B_1$ 写成相应的 $B_0$ 再减平方位置。

例如 $j$ 上是 $\mu(j)$，$k$ 上是独立权，另外有限个条件给出 $j$ 和 $jk$ 的大小限制。此时 $\mu(p j_0)=-\mu(j_0)$，每个端点只比较两个整数秩 $p$ 与 $T(j_0,k)$。在长度大于两倍最大秩的循环群上，比较函数是秩差落在一段的指标。几何级数给归一化 Fourier 系数的绝对和 $\ll \log(2A)$，含等号和严格比较都可精确处理。每个模式把新短素数权与 $z_p$ 相乘即可。此结论用于**已经给定**的记录限制，不在 (9) 的短中心估计中添加新条件。

## 8. 复验

运行 `python -B -X utf8 collab/codex/check_426.py`。[程序](check_426.py) 用精确整数、有理数检查 837,665 组整除代换、37,128 组中心恒等式、256 种记录反演、52 个高次矩的剩余类投影和 642 个按最大公因子分开的类。锁定 Lean 4.36.0 下 [ShiftClasses](ShiftClasses.lean) 的 11 条局部定理通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。覆盖去掉最大公因子、公共素因子时的乘积代换、中心抵消、均方与长度余量。未形式化特征和估计、(2) 或原反射的规约。
