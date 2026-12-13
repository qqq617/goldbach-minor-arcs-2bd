# 平衡点上原始整数对的四次平均

## 1. 估计

在 [404 式 (1)](404-the-nonzero-classes-at-an-auxiliary-prime.md) 的平衡点，若在第二次 Cauchy 前直接用所有类的平方和覆盖指定类，对角还差 $A^{.015}$。本篇考察指定类的四次方。在做 $d$ 的 Poisson 后，先正面处理**完整周期**。逐项用 Ramanujan 和的绝对值在这里不够。

记 $A$ 为趋于无穷的参数，$P=A^{.0395}$。$S,H,K$ 为正尺度，允许一致的 $o(1)$ 指数误差。下面只需
$$
 \begin{split}
  .22999\le x\le.23001,\qquad .16494\le h\le.16503,\qquad
           .6017\le\kappa\le.603,\qquad
  S=A^{x+o(1)},\quad H=A^{h+o(1)},\quad K=A^{\kappa+o(1)} .
 \end{split}                                                       \tag{1}
$$
这里 $K$ 是模数尺度。设 $m$ 是任意 $\ge P$ 的整数，$s\asymp S$ 取任意一组素数，$|\lambda_s|\le1$。$\psi$ 是实轴上的光滑紧支函数，Fourier 变换取负号。下式的 $c\asymp K$ 表示固定正倍数之间的区间。置
$$
 \begin{split}
 Y_s(b,c)&=\mathbf1_{s\nmid c}
        \sum_{\ell\ne0}\psi(\ell/H)\,\mathrm e_c(b\ell\bar s),\\
 Z_i(b,c)&=\sum_{s\equiv i\bmod m}\lambda_s Y_s(b,c).
 \end{split}
$$
约定 $s\mid c$ 时整项为零，不取逆。对任意 $\epsilon>0$，本篇证明
$$
 \boxed{\displaystyle
 \sum_{c\asymp K}\sum_{0<b<c,\ (b,c)=1}\ \sum_{i\bmod m}|Z_i(b,c)|^4
                   \ll_\epsilon A^\epsilon K^2\,\frac{S^2 H^2}{P}.} \tag{2}
$$
常数只需 $\psi$ 的固定支撑和有限阶导数的固定多项式。允许固定对数幂费用。以下 $\lesssim$ 表示可损任意小正幂。特别地，右端不随 $m/P$ 增长。$m$ 可取 $a g\delta T$，即使 $T$ 大也可用。$c$ 的非负有界权可在估计前去掉。

在中心点，除 $K^2$ 外，(2) 的指数为 $.7505$。原来一组外标签可用的四次方预算为 $(S/F)^4$，指数 $.76$。本篇没有把只取 $b\equiv Aag\bar d\bmod c$、$d\asymp K/S$ 的样本当成完整周期。该处还要处理非零频率。

## 2. 从频率到直线

称整数对 $(b,c)$ 为原始的，是指 $(b,c)=1$。置 $V=S/H$。在 $s\nmid c$ 时，Poisson 给出
$$
     Y_s(b,c)=H\sum_{z\in\mathbb Z}
          \mathbf1_{s\mid b+c z}\widehat\psi\left(-\frac Hs(z+b/c)\right)
                               -\psi(0) .                           \tag{3}
$$
事实上 $\ell$ 的完整和对应所有 $y\equiv b\bar s\bmod c$，且 $s y=b+c z$。若 $s\mid c$，则 $s\nmid b$，(3) 的右端为 $-\psi(0)$。

取充分小的固定 $\xi>0$，以下还可依 $\epsilon$ 缩小。所有 $z$ 限至 $\mathcal Z=\{z:|z|\le A^\xi V\}$，由快速衰减可使尾小于 $A^{-20}$。写
$$
   X_s=H\sum_{z\in\mathcal Z}w_{s,z}\mathbf1_{s\mid b+c z}-\psi(0),
           \qquad w_{s,z}=\widehat\psi(-Hz/s).                     \tag{4}
$$
在原始对上，$b+c z\ne0$，且 $|b+c z|\ll K(1+A^\xi V)$。每个 $z$ 只有有界个可用的素因子 $s\asymp S$。由中值定理，删 $b/c$ 在每个有效位置的误差为 $O(H/V)$，而 $s\mid c$ 只另添有界个常数项。因此逐原始对
$$
  \sum_i\left|\sum_{s\equiv i\bmod m}\lambda_s(Y_s-X_s)\right|^4
       \le\left(\sum_s |Y_s-X_s|\right)^4\ll A^{4\xi}H^4 .
$$
因 $H^2P/S^2$ 小固定幂，这项合格。下文估计 $X_s$。对每个 $s$，(4) 里的事件彼此不交。若同时命中两个不同的 $z$，则 $s\nmid c$ 且 $s\mid z-z'$，与 $2A^\xi V<s$ 矛盾。

## 3. 原始对在一组直线上的计数

取 $1\le j\le4$ 个互异素数 $s_1,\ldots,s_j\asymp S$，各选 $z_\nu\in\mathcal Z$。令
$$
 Q=\prod_\nu s_\nu,\qquad
 \Lambda=\{(v,u)\in\mathbb Z^2:s_\nu\mid v+u z_\nu\ (1\le\nu\le j)\}.
$$
这是行列式为 $Q$ 的格，因给定 $u$ 后 $v$ 恰限于模 $Q$ 的一类。令 $\lambda$ 为该格非零向量的最小欧氏长度。取边长 $\lceil\sqrt Q\rceil$ 的整数正方形，比较 $(v,u)$ 在 $\mathbb Z^2/\Lambda$ 中的像，得 $\lambda\ll\sqrt Q$。

在区域 $\Omega=\{(b,c):0<b<c,\ c\asymp K\}$ 上，有
$$
 \begin{split}
 N(\boldsymbol s,\boldsymbol z)
  &:=\#\{(b,c)\in\Omega\cap\Lambda:(b,c)=1\}\\
  &=\frac{|\Omega|}{\zeta(2)}\prod_{\nu=1}^j\frac1{s_\nu+1}
                            +O\left(\frac{K\log(2K)}\lambda\right).
 \end{split}                                                       \tag{5}
$$
这里 $|\Omega|$ 指面积。还可将误差用 $O(K^2/Q)$ 控制。空组时用 $Q=\lambda=1$。

先说明格点误差。对行列式 $D$、最短长度 $\lambda_0$ 的二维整格，在与 $\Omega$ 同形、尺度 $Y$ 的区域上，点数是面积除以 $D$ 加 $O(1+Y/\lambda_0)$。沿最短向量取平行截线。该向量在格中本原，可补为一组基，故线距为 $D/\lambda_0$，线上点距为 $\lambda_0$。每段取整共费 $O(1+Y\lambda_0/D)$。截长作为横坐标的函数总变差 $O(Y)$，故将其按线距的和换成积分，再除以 $\lambda_0$，误差 $O(Y/\lambda_0)$。由同样的正方形论证 $\lambda_0^2\ll D$。这也适用于开闭端点的改变。

在 $\Lambda$ 上，原始性已要求 $(c,Q)=1$。先加此条件，再对 $n\mid(b,c),\ (n,Q)=1$ 作 Möbius 反演，按 $b=n v,\ c=n u$ 缩放；直线条件不变。对 $(u,Q)=1$ 以 $e\mid Q$ 容斥，添 $e\mid u$ 后行列式为 $eQ$，最短长度至少是 $\lambda$。可限 $n\ll K/\lambda$，格点误差为 $O((K/\lambda)\log(2K))$，因 $\tau(Q)\le16$。主项补回全部 $n$ 多出 $O(K\lambda/Q)$，合格。其密度为
$$
       \frac1Q\prod_{p\mid Q}(1-1/p)
          \sum_{(n,Q)=1}\frac{\mu(n)}{n^2}
       =\frac1{\zeta(2)}\prod_{p\mid Q}\frac1{p+1}.
$$
这给出 (5)。若 $\lambda$ 小于 $Q/K$ 的一个充分小常数倍，$\Omega$ 内的格点与最短向量平行。否则二者行列式是 $Q$ 的非零倍数而绝对值小于 $Q$。一条过原点的直线上至多两个原始整数点，且 $K^2/Q\gg1$。若 $\lambda$ 较大，对**全格点数**用上一段的 $O(1+K/\lambda)$ 误差即可得到 $O(K^2/Q)$。因此在任一情形，原始点数与 (5) 的主项都 $\ll K^2/Q$。这里没有用全格点数来估计有很短向量的那一支。

## 4. 在同一余类的素数上平均最短向量

记 $\mathcal E(\boldsymbol s,\boldsymbol z)$ 为 (5) 的误差除以 $|\Omega|/\zeta(2)$。对 $j\ge1$ 记 $B_j=S^j/P^{j-1}$。所有 $s_\nu$ 两两不同，且彼此模 $m$ 同余，不固定是哪一个类。总元组数 $\ll S(1+S/m)^{j-1}\ll B_j$。下面证明
$$
  \sum_{\boldsymbol s}\sum_{\boldsymbol z\in\mathcal Z^j}
           |\mathcal E(\boldsymbol s,\boldsymbol z)|
   \ \lesssim\ (A^\xi V)^j\,\frac{B_j}{S^j}\,\Delta_j,\qquad
  \Delta_j=
  \begin{cases}
        S^j/K,&j=1,2,\\
        V^{-1}+S^{j/2}P^{(j-1)/2}/K,&j=3,4 .
  \end{cases}                                                       \tag{6}
$$
前两项由 $\lambda\ge1$ 即得。$j\ge3$ 时，若 $z$ 中有相等的两项，按 $O((A^\xi V)^{j-1})$ 个元组和 $O(1/Q)$ 的误差估计。这是第一项。

固定两两不同的 $z_\nu$。若最短向量 $(v,u)$ 满足某个 $v+u z_\nu=0$，则 $u\ne0$，其余每个 $s_\mu$ 整除 $u(z_\mu-z_\nu)$，故整除 $u$。这样 $\lambda\gg S^{j-1}$，与 $\lambda\ll S^{j/2}$ 矛盾。因此这些整数都非零。给定一个长 $\asymp B$ 的最短向量，从 $v+u z_\nu$ 的除数选各 $s_\nu$，只有 $\lesssim1$ 种。故这段向量对 $\sum_{\boldsymbol s}1/\lambda$ 的贡献
$$
                    \lesssim \min(B,B_j/B)\le\sqrt{B_j}.
$$
按二进段合计，用 (5) 得第二项。这一计数不需要素数在模 $m$ 的类中有渐近式。

## 5. 比较独立模型

将 (4) 中每个 $s$ 的事件换为独立试验。具体说，各 $s$ 相互独立，在给定 $s$ 时每个 $z\in\mathcal Z$ 以概率 $1/(s+1)$ 被选中，剩余概率不选，仍至多选一个。记此时的变量为 $X_s^*$。有
$$
 |\mathbb E X_s^*|\ll 1/S,\qquad
       \mathbb E|X_s^*|^2\ll H,\qquad
       \mathbb E|X_s^*|^4\ll H^3 .                                 \tag{7}
$$
确实 $H\sum_{z\in\mathbb Z}w_{s,z}=s\psi(0)$，由 Poisson 及 $s/H$ 大于固定支撑半径。截断只带任意小尾项。另有 $\sum_z|w_{s,z}|^r\ll_r S/H$ 对 $r=2,4$ 成立。对独立变量先减均值，在四次展开中只有两对或全同的项。设第 $i$ 类有 $n_i$ 个 $s$，则
$$
 \sum_i\mathbb E\left|\sum_{s\equiv i}\lambda_s X_s^*\right|^4
   \ll\sum_i\left(n_i^2 H^2+n_i H^3+n_i^4/S^4\right)
   \ll S^2 H^2/P                                                     \tag{8}
$$
因为 $\sum n_i\ll S,\ \max n_i\ll S/P,\ HP<S$。

最后核查比较误差。实际的四次展开按 $|\Omega|/\zeta(2)$ 归一。固定一个有序四元组的相等关系，设有 $d$ 个不同素数。第 $\nu$ 个素数出现 $r_\nu$ 次，含共轭，$\sum r_\nu=4$。将其对应乘积写为常数项加单个事件指标的线性组合。事件互斥，常数项 $O(1)$，每个 $z$ 的系数 $\ll H^{r_\nu}$。模型中有完全相同的展开。

若选出 $j\ge1$ 个素数使用事件项，其余为常数项，则事件系数之积至多 $O(H^{4-d+j})$。给定这些素数后，其余 $d-j$ 个素数有 $O((S/P)^{d-j})$ 种。故由 (6)，这一种展开的总误差
$$
 \begin{split}
  &\lesssim H^{4-d+j}(S/P)^{d-j}(A^\xi V)^j
                               \frac{B_j}{S^j}\Delta_j\\
  &\le A^{4\xi}\,\frac{S^4}{P^3}\,(HP/S)^{4-d}\Delta_j .
 \end{split}                                                        \tag{9}
$$
$j=0$ 只用空组计数，合计 $\lesssim (S^4/P^3)/K$。由 (1)，不计一致 $o(1)$，
$$
    2(x-h-.0395)<.052,\qquad
       \max_{1\le j\le4}\log_A\Delta_j\le-.0649+o(1).
$$
故 (9) 全部小于 $S^2 H^2/P$ 一个固定幂，先取 $\xi$ 足够小即可。由 (8)、(4) 后的误差及 $|\Omega|\asymp K^2$，得到 (2)。证明只用一维 Poisson、二维格点计数和原始性的容斥。

## 6. 复验

[check_405.py](check_405.py) 的入口为 `python -B -X utf8 collab/codex/check_405.py`。核对 (3) 的 4,335 组代表与 530 组缺项，枚举 28,251 个原始剩余对和 663 个局部联合类。另以二维基约化检查 8,000 组格，有 2,708 组截距两两不同，还核对 80 种四次方代价和 16 个平衡端点。

锁定 Lean 4.36.0 与 Mathlib，六模块 50 条局部定理通过，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound`。新增 [PrimitiveFourth.lean](PrimitiveFourth.lean) 七条，包括两向量行列式的整除、出现零表达式时的约分、(9) 的幂次恒等式与实参数覆盖。有限测试及局部定理没有形式化 (2) 的渐近界。
