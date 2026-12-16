# 第一盒：互反补全后删去全部非单位对偶频率

基准 1692168，沿用 [534 §1](../codex/534-the-unique-short-direction-in-the-first-box.md) 及 [554 §§1,3](../codex/554-completing-every-solution-of-the-congruence.md)。以下 $\lesssim$ 允许任意固定小幂。$C=NS$、$PF=N$，$u,d\asymp N$ 为真素数且不整除 $A$，$d\ne u$；$u-d=lg$，$1\le g\ll F$，$0<|l|\ll P$。内层 $s,t\asymp S$ 为不整除 $A$ 的真素数，$0<|a|,|b|\ll H$，取共同光滑帽。第一盒有 $F,H\ll N<S$，而 $A F H/(N^2 S^2)$ 至多固定对数幂。固定对数包络、有限分离后外权均可吸收。

## 1. 先用正性，再互反

原一次绝对和 $\mathcal R_G$ 已按共同帽分离。由原位置数 $\lesssim CN$，对应二次量的归一目标为 $\mathcal D=CN S^2=N^2S^3$。固定允许的 $(u,d,g)$，**在展开前**用非负平滑 $\omega(r/S)$ 放宽外素数 $r$ 到所有正整数且 $d\nmid r$。取 $\omega\ge1$ 于原区间，支在固定正半轴倍区间。这个替换只用于非负 $|T(ur,A g\bar d)|^2$，不对有符号项逐项放宽。若原标签或权随 $r$ 变化，可一并舍去选择，并以固定对数包络放大；之后 $(u,d,g)$ 的权只需界 $\lesssim1$。$u\nmid A g$，故即使放掉 $(r,A)=1$、$(u,r)=1$，此处 $A g\bar d\bmod ur$ 也不为零。总 $(u,d,g)$ 数 $\lesssim N^2$（$g\mid u-d$）。同内素数对按 554 §3 的逐点估计 $\sum_s|z_s|^2\lesssim SH$，归一后 $\lesssim H/S$，可先去掉。

对 $s\ne t$，置
$$
 Q=d s t,\qquad k=a t-b s,\qquad z=A g k\bar u\bmod Q.
$$
因 $u,d$ 区间低于 $s,t$，原内表的 $(st,ur)=1$ 与 $d\nmid r$ 合成 $(r,Q)=1$；且 $(u,Q)=1$。$k\ne0$，$(k,st)=1$。互反恒等式为
$$
 \mathrm e_{ur}(A g k\,\overline{dst})
   =\mathrm e_Q(-z\,\bar r)
     \mathrm e\left(\frac{A g k}{ur Q}\right).
$$
在固定尺度 $r/S,a/H,b/H$ 的紧支盒上，实相位的系数和任一固定阶导数仅为对数幂。因此可乘 1 的平滑盒帽作 Fourier 级数分离。每个模式留下各自共同的 $a,b$ 权和新的 $\omega$，均模长有界（新 $\omega$ 不必为正）；模式系数可依 $u,d,g,s,t$，但有一致快速衰减包络。对任意固定阶数的 $\widehat\omega$ 迅速衰减所需导数仍可由取更高阶 Fourier 系数界支付。以下固定一个模式，全部估计一致后合计；$r$ 权在模式固定后不再依 $u,d,g,s,t,a,b$。

取
$$
 K_m(n,z)=\sum_{x\bmod m}^*\mathrm e_m(n x-z\bar x).
$$
对 $r$ 在模 $Q$ 的既约类 Poisson，得到精确式
$$
 \sum_{\substack{r>0\\(r,Q)=1}}\omega(r/S)\mathrm e_Q(-z\bar r)
     =\frac S Q\sum_{n\in\mathbb Z}\widehat\omega(S n/Q)K_Q(n,z).   \tag{1}
$$
$Q/S\asymp C$；尾 $|n|>C A^\delta$ 对任何固定 $\delta>0$ 可忽略至任意负幂。下文等式均含完整和，不在局部正交前截去尾。CRT 给 $K_Q$ 为 $d,s,t$ 三个局部和，参数各乘其余模数的逆。$s$ 因子的第二参数只依赖 $a$，$t$ 因子的第二参数只依赖 $b$；在各自模数上这两项都是非零单位倍。

## 2. $s\mid n$ 或 $t\mid n$

$s\mid n$ 时 $s$ 因子恒为 $-1$，包括 $n=0$。展开 $d$ 因子，以 $j\in(\mathbb Z/d)^\times$ 表示其求和变量。频率 $a,b$ 的因子各自有加法扭转 $\mathrm e_d(\alpha a\bar j), \mathrm e_d(\beta b\bar j)$，$\alpha,\beta$ 为单位（用 $(A,d)=1,\ g<d,\ d\ne s,t$）。开 $d$ 因子还留下模长 1 的 $j$ 因子。
在 $j$ 上 Cauchy，并以全部 $d$ 模加法扭转完成两条平方和。因 $2H<d$ 到固定倍数，两边的 $a,b$ 频率无重数。$a$ 边平方和 $\lesssim dH$；$b$ 边用素模 Weil 界，平方和 $\lesssim dHS$。故该 $(a,b)$ 核至多 $\lesssim dH\sqrt S$。加权的 $s\mid n$ 数量 $\lesssim C/S=N$，对称 $t\mid n$ 同理。乘 $S/Q$、$O(N^2)$ 个外标签和 $O(S^2)$ 个内素数对，归一费用
$$
                     \lesssim NH/S^{3/2}.                         \tag{2}
$$
可对 $s\mid n$ 或 $t\mid n$ 的任意子集用同一绝对估计；重叠可以任意分配，不必重复计作主项。

对一般 $n$ 同样 Cauchy，给 $dHS$ 的核上界。因此每套 $u,d,g,s,t$ 中可再去掉任意不超过 $B$ 个 $n$ 的集合，归一费用 $\lesssim B H/S$。此处集合不依赖 $a,b$；$B\le A^{.147}$ 时已有固定节省。

## 3. $d\mid n$：背景加一条真正有符号的余式

此节先取**完整** $d\mid n$，最后由 (2) 扣除与 $s\mid n$ 或 $t\mid n$ 的重叠。写 $n=d j$。$d$ 因子精确是
$$
                           -1+d\,\mathbf1_{d\mid k}.
$$
背景 $-1$ 项：任给 $s$，固定 $u,d,g,s,t$ 和模式，记
$$
 L_s(j)=\sum_a \beta_{s,a}\,
              K_s(j\bar t,\alpha_s a),
$$
$\alpha_s$ 在模 $s$ 可逆。展开 $K_s$，分别在 $j\bmod s$ 正交及将非零 $x^{-1}$ 扩到全模 $s$，得
$$
 \sum_{j\bmod s}|L_s(j)|^2
 =s\sum_{x\bmod s}^{*}
               \left|\sum_a\beta_{s,a}\mathrm e_s(-\alpha_s a\bar x)\right|^2
 \lesssim s^2 H .
$$
$t$ 边相同。$\widehat\omega(Sj/(st))$ 的有效长度 $\asymp S$，用倍区间加衰减将两边乘积的绝对值和界为 $\lesssim S^2 H$。乘 $S/Q$ 后归一费用 $\lesssim H/N$。

共振 $d\mid k$：此时 $d$ 因子的系数为 $d$，而 $s,t$ 两因子合为
$$
           K_{st}\big(j,A g(k/d)\bar u\big).
$$
因此 $d(S/Q)=S/(st)$，对 $j$ 的完整和用 (1) 的逆向，正好得到
$$
 \sum_{\substack{r>0\\(r,st)=1}}
        \omega(r/S)\mathrm e_{st}
              \big(-A g(k/d)\overline{(d+l g)r}\big).              \tag{3}
$$
此处允许 $d\mid r$，因为是 $d$-坐标的投影，不再是原来的非负表达。它没有被当作逐点主项估计。

固定 $s,t,d,g,a,b$，连同允许的 $l$、素数 $u=d+l g$ 限制、原外权和模式系数，写 $l$ 权为 $\lambda_l$，有 $|\lambda_l|\lesssim1$。系数 $A g(k/d)$ 是模 $st$ 的单位，而且 $l\mapsto A g(k/d)\overline{d+l g}$ 在有效 $l$ 上单射。令 $E_{s,t}$ 为 $r_i$ 在固定 $S$ 倍区间、皆与 $st$ 互素、满足
$\bar r_1+\bar r_2\equiv\bar r_3+\bar r_4\bmod st$ 的四元组数。对 (3) 与 $\lambda_l$ 的和，Hölder、放大频率集及正交给
$$
                         |B|^4\lesssim P^3 st\,E_{s,t} .          \tag{4}
$$
有 $\sum_{s\ne t}E_{s,t}\lesssim S^4$：若倒数等式在有理数中为零，四分母最小公倍数 $\le O(S^2)$（每个素数最高阶至少出现两次），分母从其除数取出，总四元组 $\lesssim S^2$，再付 $O(S^2)$ 个 $s,t$。否则先选 $r_1,\ldots,r_4$，由有理数差的非零分子确定除数级多个 $s,t$。特别地此处不需要每个固定 $s,t$ 上的倒数能量都有平方级上界。

对于固定 $s,t$，先选 $a,b$，$k\ne0$，$d\mid k$ 只给除数级多个 $d$，合计 $\lesssim H^2$ 份三标签。$g$ 有 $O(F)$ 种；(4) 对这些选择统一。对 $s,t$ 作 Hölder，得共振绝对和
$$
 \lesssim F H^2 P^{3/4} S^{1/2}
             (S^2)^{3/4}(S^4)^{1/4}
 = F H^2 P^{3/4} S^3.
$$
归一后是 $H^2/(N P^{1/4})$。该项如果在 $r,l$ 上逐项取绝对值，只有 $H^2/N$，大于目标；(4) 是此新缩减必需的带符号步骤。

## 4. 余项和精确余量

用 534 的闭框，$N,S,PS,H$ 的指数分别为 $z_0,\sigma,q,h=z_0+\sigma+q-1$。在整个框内，
$$
 \begin{split}
 z_0+h-\tfrac32\sigma&\le-.007345,\\
 h-z_0&\le-.137315,\\
 2h-z_0-\tfrac14(q-\sigma)&\le-.05015875 .
 \end{split}
$$
故原第一盒在此方案中只余 $(n,d s t)=1$ 的带符号 Poisson 和（还能按第 2 节删很短的 $n$）。这些结论是原第一盒辅证，并未估完该单位频率的和。附带检查核互反、补全的离散 CRT 代数、$d\mid n$ 投影以及指数，不把有限样例当作解析证明。


复算：同目录运行 `python3 -B check_first_box_reciprocal_nonunit.py`。
