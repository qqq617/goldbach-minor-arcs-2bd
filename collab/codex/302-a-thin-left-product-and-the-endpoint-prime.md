# 一组子乘积和右侧素数同时靠近平方根

## 1. 要证的窄带估计

用 [298](298-the-lower-half-products.md) 第 1 节的左标签、$\mathcal B,\ U,\ W^\circ,\ L$，$k=3$ 或 $5$，$n=av$。以下估计也允许有固定多个左素数槽，均 $>A^{.1336}$，其中有一枚指定素数 $\le A^{1/4}$，仍要求 $n<A,\ (n,A)=1$。固定 $C_1,C_2>0$。只要求某个固定非空真子集的乘积 $u$ 以及真素数 $b$ 满足
$$
 \sqrt A L^{-C_1}\le u\le\sqrt A L^{C_1},\qquad
            \sqrt A L^{-C_2}\le b\le\sqrt A .                       \tag{1}
$$
令 $E_b$ 为 $[0,U]$ 中的整数，允许逐个 $b$ 改变，要求同一 $b$ 倍区间上所有正前缀上限之比至多一个固定常数。写 $\ell=1+\log L$。对每个充分大的偶数 $A$ 有
$$
 \boxed{\displaystyle
 \sum_{\text{左标签},\, b\text{ 满足 (1)}} L
       \left|\sum_{\substack{e\le E_b\\(e,A)=1}}
                   W^\circ(n;b,e)\right|
               \ll_{C_1,C_2} A\ell^{O(1)}/L .}                      \tag{2}
$$
**取绝对值的位置**在 $e$ 前缀合计之后。故可限制任意左标签和 $b$ 的子集，系数例如 $l(v)-3$ 有界，$\log v$ 可由 $L$ 支付。可取 $E_b=\min(U,\lfloor A^{21/40}/b\rfloor)$，或整个 $U$，或两个前缀相减。还允许 $E_b$ 随左标签改变，只要同一倍区间上的比值限制仍成立。隐常数也可依赖这个固定常数。核心解析输入为 [279](279-removing-the-shift-primes-before-completion.md) 的两次补全与 [001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的逐层谱界。

## 2. 前缀的平方主项

对每个整数 $B\ge1$ 定义完全积函数的素数值
$$
        w_B(p)=\begin{cases}p&p\mid B,\\p-1&p\nmid B.\end{cases}
$$
本节只在平方自由数上使用它。这时 $w_B(d)=\varphi(Bd)/\varphi(B)$。均匀于 $1\le B,D\le A^4,\ 1\le Y\le A$，
$$
   \left|\sum_{\substack{d\le Y\\(d,D)=1}}\frac{\mu(d)}{w_B(d)}\right|
              \ll\frac{\ell^{O(1)}}{(1+\log Y)^2}.                   \tag{3}
$$
事实上该权为 $\mu(d)/d$ 与乘性权 $g$ 的 Dirichlet 卷积，$i\ge1$ 时
$$
        g(p^i)=
       \begin{cases}
           p^{-i}&p\mid D,\\
           0&p\mid B,\ p\nmid D,\\
           -p^{-i}/(p-1)&p\nmid BD.
       \end{cases}
$$
有 $\sum_d |g(d)| d^{1/\ell}\ll\ell^{O(1)}$。在 $p\le L^2$ 时用 $p^{1/\ell}\le e^2$（自然指数）及 $\sum_{p\le L^2}1/p\ll\log\ell$，后者按 Chebyshev 分块。较大且整除 $D$ 的素数至多 $O(L)$ 个，各费 $O(L^{-2+2/\ell})$，其余绝对收敛。由 [BridgeFinal.lean](major_bridge/BridgeFinal.lean) 的 `harmonic_mu_all` 取参数 $\lfloor t\rfloor$、模数 1、上限 $\lfloor t\rfloor$，得
$\left|\sum_{j\le t}\mu(j)/j\right|\ll (1+\log t)^{-2}$（有界 $t\ge1$ 调大常数）。卷积后用 $1+\log Y\le(1+\log d)(1+\log(Y/d))$ 与 $(1+\log d)^2\ll\ell^2 d^{1/\ell}$ 即证 (3)。

取 $D\le A^3,\ 1\le E\le U$。令 $h_B(g)=\prod_{p\mid g}(w_B(p)-1)$，有
$$
 \begin{split}
  \mathcal Q_B(D,E)
   &:=\sum_{\substack{i,j\le E\\(ij,D)=1}}
          \frac{\mu(i)\mu(j)}{w_B([i,j])}\\
   &=\sum_{\substack{g\le E\\(g,D)=1}}
      \frac{\mu(g)^2 h_B(g)}{w_B(g)^2}
      \left(\sum_{\substack{d\le E/g\\(d,Dg)=1}}
                           \frac{\mu(d)}{w_B(d)}\right)^2
       \ll \ell^{O(1)} .                                            \tag{4}
 \end{split}
$$
对平方自由 $i,j$ 先按 $w_B((i,j))=\sum_{g\mid(i,j)}h_B(g)$ 展开。系数非负，$h_B(g)\le w_B(g)$。由同一个素数和估计，对 $g\le A^4$ 有 $g/\varphi(g)\ll\ell^{O(1)}$。故用 (3) 后只须合计 $\sum_{g\le E}g^{-1}(1+\log(E/g))^{-4}\ll1$。这解释了即使筛权展开后 $B$ 可能与 $ij$ 有公因子，仍可在平方主项中保留两个 Möbius 符号。

## 3. 在真计数上加筛以后再展开平方

先删 $n<A/L^{C_0}$，费用 $O_J(AL^{-J})$，取 $C_0$ 充分大。真项用固定阶移位除数矩，中心也可直接按倒数求和。把 $b$ 取作一个倍区间 $b\asymp B_0$，共有 $O(\ell)$ 个。取该段正上限的最小值 $E$，若全为零则略去。对 $(n,A)=1$ 的真行，$c=(A-n)/b$ 与 $A$ 互素。令
$$
  M_E(c)=\sum_{\substack{e\le E,\ e\mid c\\(e,A)=1}}\mu(e).
$$
在 $b\mid A-n$ 上，由上限比值至多 $C_3$，
$$
     |M_{E_b}(c)|\le 1+M_E(c)^2+
                      \sum_{\substack{E<e\le C_3 E,\ e\le U\\e\mid c,\ (e,A)=1}}1 . \tag{5}
$$
三项都非负。用 [031 的 $q=1$ Selberg 权](031-prime-majorant-at-the-corner.md)，取 $z=A^{1/1000}$，
$$
        W_z(B)=\left(\sum_{d\mid B,\ d\le z}\lambda_d\right)^2,\qquad
         \lambda_1=1,\quad |\lambda_d|\le\tau(d),\qquad
               \sum_{B\asymp B_0} W_z(B)\ll B_0/L .                  \tag{6}
$$
最后一句对任意固定支撑倍数成立，因该文的二次型是 $1/G_1(z)\ll1/\log z$，取整误差 $O(z^2\log^2(2z))$。用 $W_z(B)$ 和非负的共同光滑大权 $w(B/B_0)$ 覆盖真素数 $b$。此后 $B$ 为正整数，保留 $(B,A)=1$。将 $L\log b$ 直接上估为 $O(L^2)$。

左边也可放大到所有与 (1)、中央带及原区间相交的素数倍区间笛卡尔积，保持各枚素数不整除 $A$，指定素数记 $p\asymp N$。即使放宽后 $n>A$，$p\nmid A$ 保证 $n\ne A$，(5) 中的 $c$ 可换成 $|A-n|/B$，三份权都非负。余下素数并到 $m\asymp M$，$MN\asymp_{\log} A$，$m$ 的分解权有界。分箱只用对数幂个。每份 (5) 与 (6) 现在可以展开。

具体地，筛平方产生 $d=[d_1,d_2]\le z^2$，$B=d k'$。三项的同余模数均为 $B t$，$t=1,[i,j]$ 或 $e$，$(t,A)=1,\ t\le U^2$。将 $l=dt$ 放在外列，$k'$ 留为光滑整数。对 $d$ 再作一次倍区间分割，$d\asymp D_1,\ k'\asymp K=B_0/D_1$。在 $d/D_1,k'/K$ 上对 $w(d k'/B_0)$ 用固定光滑帽及 Fourier 分离。每个模式中 $k'$ 列在共同尺度上光滑，$d,t$ 的标签可并到 $l$ 上。因为 $[i,j]=t$ 只有 $\le\tau(t)^2$ 个分解，所有外列权逐项仅花固定阶除数幂。在 $l\asymp P$ 上用 [279 式 (2)](279-removing-the-shift-primes-before-completion.md) 的方差论证，将真同余 $\mathbf1_{B t\mid A-n}$ 换到
$$
                       \frac{\mathbf1_{(n,B t)=1}}{\varphi(B t)} .    \tag{7}
$$

核对 279 在这里的尺度。令 $\nu=\log_A N,\ \lambda=\log_A P,\ \kappa=\log_A K$，省去一致 $o(1)$。有
$$
 .1336\le\nu\le .25,\qquad 0\le\lambda\le .127,\qquad
 .498\le\kappa\le.5,\qquad .5\le\lambda+\kappa\le .625 .
$$
从而
$$
\begin{array}{ll}
 \lambda-\nu\le-.0066, & \log_A(PK/M)\le-.125,\\
 \log_A(PK^2/M)\ge.1316,& \log_A(K^2/A)\le0,\\
 -1+7/64+1/4+2\nu+\lambda\le-.013625 .
\end{array}                                                          \tag{8}
$$
前两式保证 279 第 2–3 节的完整周期及舍弃步骤，连同 $a_i=p_i\nmid A$ 保证平移约分计数中的非零差。后面三式对应 279 第 4–5 节的 $H_0$ 下界、$Y_0/q_*$ 上界与式 (9)。$Y_0/q_*$ 允许为 $A^{O(\xi)}$，大筛保留这个因子即可；先取 $\xi$ 足够小，$Z\le A^\xi$ 的标签、$\delta\le A^\xi$ 和分离总损失 $A^{O(\xi)}$ 由末行支付。$l=1$ 允许，$k'$ 无需与 $l$ 互素。第一轮 Cauchy 后，方差只含 $l,m$ 上的光滑大权和 $p,k'$，每个 $l$ 的分解代价由外列二矩的固定对数幂支付。各模式的 $k'$ 导数损失为模式序号的固定幂，用更高阶 Fourier 衰减求和。故 (7) 的**合计误差**可取任意 $O_J(AL^{-J})$。这里是在展开后合计分解，不能对 $U^2 z^2$ 个标签逐个付对数误差。

## 4. 重组和计数

换到 (7) 后，先在原来的 $B$ 上合回 $W_z(B)w(B/B_0)$。固定 $n,B$，若 $(B,n)>1$ 中心为零。否则平方项内 $i,j$ 的贡献恰为 $\mathcal Q_B(An,E)/\varphi(B)$，由 (4) 至多 $\ell^{O(1)}/\varphi(B)$。第一项同样成立，最后一个短倍区间用 $\varphi(Be)\ge\varphi(B)\varphi(e)$ 及 $e/\varphi(e)\ll\ell^{O(1)}$ 直接求和。故按 (6) 每个 $n$ 在一个 $B_0$ 上花 $\ll \ell^{O(1)}/L$，尚未乘 $O(L^2)$。

所有放大后的左标签数 $\ll A\ell/L^2$。固定 $u$ 一侧除一枚以外的素数，剩余一枚的可能值在固定对数幂比的区间内，倒数和 $\ll\ell/L$。补积一侧也留一枚到最后，按乘积 $\ll A$ 及素数 $\gg A^{.1336}$ 用 Chebyshev 得 $O(A/L)$ 乘所有已选素数的倒数积。其他各枚素数的全段倒数和为 $O(1)$。放大到倍区间只使 (1) 的两个端点变化常数倍。所有箱的总数在此按标签本身计，未再乘分箱数。合计 $O(\ell)$ 个 $B_0$ 并乘 $O(L^2)$，真项得到 (2)。原先 $W^\circ$ 中的负中心在真素数 $b$ 上直接用 (3)，并用每段 $\sum_{b\asymp B_0}1/\varphi(b)\ll1/L$（只计素数）。这就证明了 (2)。

此处保留 $b$ 的窄带至关重要。若 $b$ 占固定正宽的指数区间，求和可能多出 $L$ 倍。(2) 也不允许把前缀任意替换成缺少指定除数的 $e$ 子集。

## 5. 复验

[脚本](check_302.py) 检验 19,386 组最小公倍数权，其中 7,953 组与 $B$ 有非平凡公因子、7,650 组两 Möbius 符号相反。另核对 12,411 组前缀及平方的重组。[ThinEndpoint.lean](ThinEndpoint.lean) 的 `thin_prefix_gram` 给出 (4) 的有限双和换序，连同素数处等式及尺度检查共 6 条。以 `python -B -X utf8 collab/codex/check_302.py` 在锁定环境编译通过，仅使用标准三项公理。这里尚未将 (2) 的无穷估计形式化。
