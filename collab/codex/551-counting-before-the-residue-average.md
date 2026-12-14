# 在类平均以前重数实际样本

## 1. 第一盒的另一个充分条件

沿用 [550](550-the-residue-of-the-second-right-prime.md) 的 $N,P,S,C,F,H,\nu,\sigma,q,f,h$。取原来的 $56$ 项和 [531 式 (1)](531-only-one-right-pair-in-the-first-box.md) 两端限制，$U=XY,\ l=Ve$，右内列 $D$ 为真素数。$u,d$ 是两份左短积，$s,r$ 为两份右内素数。用正差的方向
$$
                u-d=l g,\quad 1\le g\ll F,\quad c=u r .
$$
$d$ 在这里指第二份短积。按 [517 式 (3)–(4)](517-a-right-prime-and-the-actual-projective-sample.md) 的第一轮记号，只需对任一共同模式
$$
        \mathcal R=\sum_{g,u,d,r}^{\dagger}
              \left|\sum_{s\nmid c}\lambda_s\sum_{a\ne0}
                       \psi(a/H)\mathrm e_c(A g a\overline{ds})\right|
                \lesssim N^2 S^2 A^{-\epsilon_1}                     \tag{1}
$$
有固定幂节省。$\dagger$ 表示保留实际位置及标签。这里可按 [417 第 2–4 节](417-a-marked-prime-in-any-short-product.md) 用两枚左槽。两份相同右素数为大公因子项，其余 $\delta=1$。有 $f>0,\ f<.14995,\ \nu+q<1,\ 3(\nu+\sigma)<2$，分别支付完整周期、共享左素数的排除、边界与混合项。具体地 $(u,d)$ 的每个素因子须整除 $g$，而左槽全大于 $g$。右内素数的指数与两个左指数分开，$(ds,c)=1$ 只需再排除 $s=r$。整数比较、右内素数与其他列的积窗先按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分离。对实相位及帽在 $s/S,a/H$ 的分离同 517，可令 $\lambda_s$ 只依赖 $s$，$\psi$ 共用。若仍有内列端点随位置改变，在各自需要的非负平方上照 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 用树层和独立符号。各模式允许固定对数幂费用。负差交换副本处理，(1) 足以得到原格任意预定的对数精度。

## 2. 可先删去各 $g$ 上任意 $g^{.78}$ 个类

对每个 $g$ 预先给定 $\mathcal B_g\subset(\mathbb Z/g\mathbb Z)^*$，令 $B_g=\#\mathcal B_g$。只计 $\bar r\bmod g\in\mathcal B_g$ 在 (1) 的贡献 $\mathcal R_\mathcal B$。在 550 式 (2) 输入下，
$$
     \boxed{\displaystyle
         \frac{\mathcal R_\mathcal B}{N^2 S^2}
                  \lesssim \sqrt{H/S}\sum_{g\ll F}\frac{B_g}{g^{3/2}} .} \tag{2}
$$
特别地，$B_g\lesssim g^{.78}$ 时右端 $\lesssim A^{-.0002047}$。

固定 $g$。给定 $u$，$d$ 至多 $O(N/g)$ 个。$l$ 随之确定。每个类只给 $O(S/g)$ 个 $r$。总数 $\lesssim N^2 S B_g/g^2$，这里两个商 $N/g,S/g$ 都有固定幂长。用 550 式 (3)，给定 $c,g,b,y$ 先由 $c$ 的分解确定 $r,u$，再由 $d=c b+g y$ 确定原位置，只有除数级重数。取 $w_1,w_2$ 在原区间至少为 1，非负平方合计
$$
       \lesssim\sum_{b\in\mathcal B_g} W_g(b)
                    \lesssim (N^2S^3/g) B_g H/S .
$$
最后一步用 $h-\sigma\ge-.027945$。将两式相乘后开根得 (2)。若用上述基数，$g$ 的和至多 $\lesssim F^{.28}$，由 $f\le.04776,\ h-\sigma\le-.027155$ 得所给指数。

也可在一段 $G\le g<2G$ 只限制平均基数。中心 $G\asymp F$ 时，平均基数指数严格小于 $(f+\sigma-h)/2=.0375$ 就够。若只用全部位置计数后再去掉这些类，门槛则为 $.0275$。这里的类可以由 $g$ 和共有参数选取，未在每个 $c$ 重新选择。

## 3. 允许随 $c$ 改变的频率

删去第 2 节的部分后或直接取全部位置均可。将 $W_g(b)$ 中固定 $c$ 的非负项记作 $W_{g,c}(b)$。对每个 $c,g$，用 $\mathcal V(c,g)$ 表示满足 $r\mid c,\ r\asymp S,\ (r,Ag)=1$ 的右内素数，可先删去已处理的 $r$。允许只留实际出现过的 $c,r$，下文只用 $\#\mathcal V(c,g)\lesssim1$。定义
$$
    \mathcal W=\sum_{g\ll F}\sum_{c}\sum_{r\in\mathcal V(c,g)}
                     W_{g,c}(\bar r),\qquad
    P_{g,c}(j)=\frac1g\sum_{b\bmod g}
                             W_{g,c}(b)\mathrm e_g(-j b).
$$
按第 2 节的原像界和全部位置数 $\lesssim N^2 S$，(1) 左边除以 $N^2 S^2$ 再平方后，由 $\mathcal W/(N^2S^3)$ 乘小幂控制。此处只计尚未删去的部分。

$P_{g,c}(j)$ 是有限 Fourier 系数，等于 550 实周期展开中所有指标 $\equiv j\bmod g$ 的系数之和，含对角。由正性及 550 式 (2) 前两行，
$$
     |P_{g,c}(j)|\le P_{g,c}(0),\qquad
           \sum_c P_{g,c}(0)=\frac1g\sum_b W_g(b)
                          \lesssim D_g H/S .                        \tag{3}
$$
因此对每个 $g,c,r$ 可以各自任取 $\lesssim A^{.027}$ 个 $j\bmod g$，从
$\sum_{j\bmod g}P_{g,c}(j)\mathrm e_g(j\bar r)$ 去掉这些项。误差合计至多
$\lesssim N^2 S^3 A^{-.000155}$。可删去全部 $g/(g,j)\le A^{.027}$，因其个数为 $\sum_{d\mid g,\ d\le A^{.027}}\varphi(d)$。$g=1$ 也按此约定。

于是只需单侧条件
$$
 \boxed{\displaystyle
    \sum_{g,c}\sum_{r\in\mathcal V(c,g)}
               \sum_{\substack{j\bmod g\\g/(g,j)> A^{.027}}}
                   P_{g,c}(j)\mathrm e_g(j\bar r)
                        \lesssim N^2S^3 A^{-\epsilon_2}}             \tag{4}
$$
有某个固定 $\epsilon_2>0$。所留频率关于变号对称。中心 $F H/S=A^{.020+o(1)}$，这正是 (3) 对全部频率三角求和的超额。第 2 节删的是 (1) 中的实际位置，本节才在放大的平方上切频率，不能用 (2) 直接估计 (4) 中某个有符号投影。

[脚本](check_551.py) 核对 236,505 个位置、9,720 个投影及 8 个端点。[CountingBeforeTheResidueAverage.lean](CountingBeforeTheResidueAverage.lean) 检查 7 个局部命题。运行 `python -B -X utf8 collab/codex/check_551.py`。解析规约和第 2 节估计未形式化。(4) 是新的充分条件。
