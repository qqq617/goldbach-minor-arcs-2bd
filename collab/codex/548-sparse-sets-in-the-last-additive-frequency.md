# 最后一个加法频率可删去任意稀疏子集

## 1. 固定原来的第一坐标

这次回到 [534](534-the-unique-short-direction-in-the-first-box.md) 的第一轮方差，$u,d\asymp N,\ r\asymp S$ 为不整除 $A$ 的素数，$l\asymp P$ 是公共模数，$F=N/P,\ C=NS$。仍有 $l<u<r,\ (l,ur)=1$，允许 $(l,A)>1$。取 [522](522-primitive-residues-and-bounded-common-factors.md) 的逆元和
$$
       T(c,x)=\sum_{s\asymp S,\ s\nmid c}\sum_{h'\ne0}
                  \psi_s(h'/H)\,\mathrm e_c(h'x\bar s)
$$
及同一套光滑帽，$s$ 为右内素数。可按 516 的二分树处理所需的区间。固定 $u,l,r$ 后，对每个模 $r$ 的单位类 $a$ 定义 $x=x(a)\bmod c,\ c=ur$，
$$
       \boxed{\qquad x\equiv-A\bar l\bmod u,\qquad
                       x\equiv A(u a-1)\bar l\bmod r.\qquad}       \tag{1}
$$
若 $d=u-lg$ 为实际第二枚素数，$a=\bar d\bmod r$，则 $x\equiv A g\bar d\bmod c$。这正是 534 的原位置。反向对固定 $u,r$，第一类由 $x$ 唯一反求 $l$，因为 $(A,u)=1$ 且 $l<u$。再从第二类唯一反求 $a$。唯一的非单位 $x$ 在 $a=\bar u\bmod r$，此时 $(x,c)=r$。

取非负实偶 Schwartz 函数 $\Phi$，变换支于 $[-1,1]$，对实际 $d$ 有 $\Phi(d/N)\ge1$。把 $d$ 放成所有满足 $d\equiv u\bmod l,\ d\equiv\bar a\bmod r$ 的整数，只在原位置先作 (1) 的代换。新增位置上没有用 $\bar d\bmod u$。对这个进程作 Poisson，得到非负权
$$
 \frac{N}{l r}\sum_{j\in\mathbb Z}\widehat\Phi(j N/(l r))
               \mathrm e_l(j u\bar r)\mathrm e_r(j\bar a\bar l).
$$
这个 $j$ 直接在模 $lr$ 的进程上出现，以下给出独立于 [546](546-the-single-kloosterman-sum-after-two-completions.md) 的推导。

## 2. 所需的有符号和

取每个 $(u,l,r)$ 自己的一组频率 $\mathcal J_{u,l,r}\subset[-lr/N,lr/N]\cap\mathbb Z$，写
$$
 \begin{aligned}
   D_{\mathcal J}(a)
       &=\sum_{j\in\mathcal J_{u,l,r}}
             \widehat\Phi(j N/(l r))
               \mathrm e_l(j u\bar r)\mathrm e_r(j\bar a\bar l),\\
   W(\mathcal J)
       &=\sum_{u,l,r}\frac{N}{lr}
                   \sum_{a\bmod r}^* D_{\mathcal J}(a)|T(ur,x(a))|^2 .
 \end{aligned}
$$
全体频率记为 $\mathcal J_{\rm all}$。只对全体先用正性。由 534 第 3 节在换代表之前的实际点数 $\lesssim N^2 S$ 和 Cauchy，
$$
   \left(\frac{\mathcal R}{N^2 S^2}\right)^2
                             \lesssim\frac{W(\mathcal J_{\rm all})}
                                                 {N^2 S^3}.         \tag{2}
$$
每个实际 $d$ 对应一个 $g$，每个进程中的权已包含所有这些 $d$。若有可变区间，先按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 在原非负平方中用树层和独立符号换成共同帽，再放入进程。以下对截出的频率集合不假设正性。

## 3. 频率个数即代价

以 $J_*$ 为每组的基数上界，$1\le J_*\ll S/F$。则
$$
 \boxed{\displaystyle
   \frac{|W(\mathcal J)|}{N^2 S^3}
           \lesssim \frac{H\sqrt{F J_*}}S+\frac{J_*}S .}            \tag{3}
$$
第一项也允许对每组加任意模长至多 1 的复系数，系数可依赖 $u,l,r,j$，不依赖 $a$。

先计 $a=\bar u$。$x$ 不是零类。取 $0<x<c$，用 [522 第 3 节](522-primitive-residues-and-bounded-common-factors.md) 的互反或直接在 $h'$ 上补零元 Poisson。后者给
$$
   |T(c,x)|\ll_{\log} S+
    H\sum_s\sum_{b\in\mathbb Z,\ s\mid x-b c}
                   (1+|b-x/c|/V)^{-4}\lesssim S .
$$
没有 $x=b c$，故可直接用 536 的除数计数。用 $|D_{\mathcal J}|\ll J_*$，这部分在 (3) 中至多
$N P S\,(F/S)J_* S^2/(N^2 S^3)=J_*/S$。

对其余各 $a$，固定 $u,l,r$，$\bar a\bar l$ 走过全部单位类，删去一个只会减小平方和。因 $2lr/N<r$，$j$ 两两模 $r$ 不同。由 Parseval
$$
     \sum_{a\bmod r}^{*}|D_{\mathcal J}(a)|^2\ll r J_* .
$$
对 $|T|^4$ 用 (1) 的单射，$c$ 的分解只有除数级重数。[522 式 (1)](522-primitive-residues-and-bounded-common-factors.md) 给
$$
     \sum_{u,l,r}\sum_{a\ne\bar u}^{*}|T(ur,x(a))|^4
       \lesssim (C^2+S^3 H)(S H)^2\lesssim C^2(S H)^2 ,
$$
因 $\sigma+h-2z<-.12$。于是 (3) 的主要部分至多
$$
    \frac{F/S}{N^2 S^3}
            \big(N P S\cdot S J_*\cdot C^2(S H)^2\big)^{1/2}
                  =\frac{H\sqrt{F J_*}}S .
$$
特别地，取全部频率仍给 $H/\sqrt S+1/F$，和 [542](542-counting-after-adding-the-gaussian-weights.md) 的精度一致。这里的稀疏性是每组基数限制，删去的频率不必相邻。

## 4. 中心和整盒

可删掉一切基数至多 $S^2/(F H^2)A^{-\epsilon}$ 的组，$\epsilon>0$ 任意固定。第一项给 $A^{-\epsilon/2}$，第二项由 $J_*/S\ll1/F$ 支付。对 534 的整个外框有 $2\sigma-f-2h\ge.266475$，故可一致删去 $|j|\le A^{.266}$。若使用代表点自身的界，中心处取 $\epsilon=.001$，删去 $|j|\le A^{.2665}$ 仍有固定幂节省，允许常数和对数因子。对剩余的对称集合 $\mathcal J_{\rm hi}$，只差单侧条件
$$
       W(\mathcal J_{\rm hi})\lesssim N^2 S^3 A^{-\epsilon_1},
                       \qquad\epsilon_1>0\text{ 固定}.             \tag{4}
$$
在中心这些频率位于 $A^{.2665}<|j|\ll A^{.2725+o(1)}$。下端与上端的指数差只有 $.006$，但其中仍有接近全部的整数频率。仅由范围缩窄不能宣称中心已消去。

[脚本](check_548.py) 核对实际类、非单位位置、带复权的稀疏投影和连续端点。[SparseRowsOfTheLastAdditiveFrequency.lean](SparseRowsOfTheLastAdditiveFrequency.lean) 复核 8 个局部结论。运行 `python -B -X utf8 collab/codex/check_548.py`。第一次方差、全体第四矩及 (3) 为书面推导，(4) 待证。
