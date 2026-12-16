# 第一盒：单位对偶频率上固定内素数对的限制二次矩

沿用 [互反补全](2026-12-16-first-box-reciprocal-nonunit.md) 的原非负放大、固定分离模式、$Q=d s t$、$z=A g(a t-b s)\bar u\bmod Q$。$u,d,g$ 是原外标签（数 $\lesssim N^2$），$C=NS,\ V=S/H$。$u,d$ 素数且与 $A$ 互素；$s,t\asymp S$ 是不同的内素数，也都不整除 $A$。$V^2/S=S/H^2\le A^{-.00459+o(1)}$。下文 $\lesssim$ 允许任意固定小幂。

## 1. 要估的同一对 $(s,t)$

用同一对帽定义
$$
 F_{u,d,g;s,t}(n)=\sum_{a,b\ne0}
    \psi_s(a/H)\overline{\psi_t(b/H)}
    K_{d s t}\big(n,A g(a t-b s)\bar u\big).
$$
分离系数可乘在外面并在绝对值界内吸收。这篇证明
$$
 \boxed{\displaystyle
 \sum_{u,d,g}\sum_{s\ne t}
     \sum_{|n|\le C A^\epsilon}|F_{u,d,g;s,t}(n)|^2
                  \lesssim A^{O(\epsilon)} C N^3 S^4 H^2 .}       \tag{1}
$$
对数倍范围也可用。固定模式的 $\widehat\omega(Sn/Q)$ 与 $C S/Q$ 权均可加回；其上界有一致包络。由于 $Q/S\asymp C$，$|n|>C A^\epsilon$ 的尾可先用 $\widehat\omega$ 快速衰减忽略至任意负幂。实际处理单位 $n$ 也可以先放大到 (1) 的全 $n$，不改变已在上一稿有符号排除的非单位项。

## 2. 模 $Q$ 的短间距碰撞

展开 $K_Q$ 的 $x\bmod Q$ 既约类。记 $J_0=A g$；加法频率 $a,b$ 的相位分别是 $\mathrm e_{ds}(-a y_1)$ 和 $\mathrm e_{dt}(b y_2)$，其中
$$
 y_1\equiv J_0\,\overline{u x}\pmod{ds},\qquad
 y_2\equiv J_0\,\overline{u x}\pmod{dt}.
$$
这里始终用 $\mathrm e_m(v)=\exp(2\pi\mathrm i v/m)$，取 $y_i$ 的居中代表。两个同余有相同的模 $d$ 投影。补零元并分别 Poisson，单条完整帽的绝对值为
$$
 \lesssim H\left(1+\frac{|y_i|}{d\,S/H}\right)^{-D},
$$
任意固定 $D$。常数项扣除见第 3 节。对 $L=A^\epsilon NV$，截去 $|y_i|>L$ 的误差可忽略至任意负幂。完整双帽的主系数模长 $\lesssim H^2$。两短坐标可写为 $y_1$ 与 $y_2=y_1+d j$，$|j|\lesssim A^\epsilon V$；这两坐标和单位条件恢复唯一的 $x\bmod Q$。

在 $n$ 和中加一个非负光滑大权，支长 $O(C A^\epsilon)$，在所需区间不小于 1。正交或 Poisson 给交叉核
$$
 \lesssim_D C A^\epsilon
          \left(1+\frac{C A^\epsilon|\Delta|}{Q}\right)^{-D},
 \qquad \Delta=x-x'\bmod Q\text{ 的居中代表}.
$$
$Q/C\asymp S$。故只需计 $|\Delta|\ll A^\epsilon S$；其余由快速衰减和各参数的多项式上界任意精度删去。也可分倍区间直接求和。

若 $\Delta=0$，每组 $u,d,g,s,t$ 的位置数至多 $\lesssim A^{O(\epsilon)}N V^2$，合计 $\lesssim A^{O(\epsilon)} N^3 S^2V^2$。若 $\Delta\ne0$，令
$$
              B_i=u\Delta y_i y_i'-J_0(y_i'-y_i).
$$
第一条要求 $ds\mid B_1$，第二条 $dt\mid B_2$。二者都是整数整除。按以下情形计数。

* **均非零。** 先固定 $u,d,g,\Delta,y_1$。模 $d$ 的方程使 $y_1'$ 落在唯一一类（或无解）：如 $u\Delta y_1-J_0$ 为零类，则等式常数 $J_0 y_1\ne0\bmod d$，矛盾。故 $y_1'$ 只有 $\lesssim A^{O(\epsilon)} V$ 种，再分别给 $j,j'$ 各 $\lesssim A^\epsilon V$ 种。$s,t$ 由非零 $B_i$ 决定，只有除数级选择。由此计数
$$
                 \lesssim A^{O(\epsilon)} N^2 S L V^3
                 \lesssim A^{O(\epsilon)} N^3 S^2V^2.
$$
末步用 $V^2/S<1$。
* **一零。** 若 $B_1=0$，有
$$
       (u\Delta y_1-J_0)(u\Delta y_1'+J_0)=-J_0^2 .
$$
故 $(y_1,y_1')$ 只有除数级选择，$s$ 自由，$j,j'$ 如前，$t$ 仍由非零 $B_2$ 决定。费用 $\lesssim A^{O(\epsilon)}N^2 S^2 V^2$。另一零情况交换两侧。
* **都零。** 两次用因数分解，$s,t$ 自由。费用 $\lesssim A^{O(\epsilon)} N^2 S^3$，仍低于目标，因为 $S/(N V^2)\le A^{-.284+o(1)}$。

一旦两个短投影、素数和外标签定了，通过 CRT 分别恢复 $x,x'$，不再另付代表重数。完整双帽平方的总费用为 $C H^4$ 乘上述碰撞数，即 $\lesssim A^{O(\epsilon)} C N^3 S^4 H^2$。

## 3. 去掉补进的零频

每条帽补 $a=0$ 后减去一个有界常数，故有完整双帽、两个单帽加常数、两个常数的四项。平方可以分别估计，损绝对常数。

单帽情形，比如只保留模 $ds$ 的 $y_1$，系数模长至多 $\lesssim H$。$\Delta\ne0$、$B_1\ne0$ 时，$y_1'$ 模 $d$ 仍唯一。$s$ 由 $B_1$ 定，$t$ 自由，有 $O(S)$ 种；固定 $x$ 模 $ds$ 后模 $t$ 再付 $O(S)$ 种，$x'$ 由 $\Delta$ 得。故计数 $\lesssim A^{O(\epsilon)}N^3 S^3 V^2$。零 $B_1$ 用因数分解，$s$ 也自由，给 $\lesssim A^{O(\epsilon)} N^2 S^4$。$\Delta=0$ 的计数 $\lesssim A^{O(\epsilon)}N^3 S^3 V$。乘 $C H^2$，这三项的最大者不超过 (1)，用 $S/H^2<1$、$1/N<1$ 和 $1/H<1$。两个帽都用常数时，$x$ 任取，短 $\Delta$ 共 $\lesssim A^\epsilon S$ 种，总数 $\lesssim A^{O(\epsilon)}N^2 S^2 Q S\asymp A^{O(\epsilon)}N^3 S^5$；乘 $C$ 后同样用 $S/H^2<1$。这一步只是固定 $(s,t)$ 的二次矩，未在真实一次符号和里丢掉中心。

## 4. 剩下的是不同内素数对的联合相关

在保留 $(n,Q)=1$ 后，写
$$
 f_{u,d,g;s,t}(n)
   = \gamma_{u,d,g,s,t}\frac{CS}{Q}\widehat\omega(Sn/Q)
       \mathbf1_{(n,Q)=1}\,F_{u,d,g;s,t}(n)
$$
（$\gamma$ 是固定模式系数，允许共同截断）。由 (1)，内素数无序对相同的两项平方贡献至多 $\lesssim C N^3 S^4 H^2$，取 $\epsilon$ 充分小。其余仍须估计。确切地，归一前的整体带符号余式是
$$
 \frac1C\sum_{u,d,g}\sum_n\sum_{s\ne t} f_{u,d,g;s,t}(n).
$$
对 $O(N^2)$ 个外标签、$O(CA^\epsilon)$ 个 $n$ 作 Cauchy 后，一条充分条件是
$$
 \boxed{\displaystyle
 \operatorname{Re}\sum_{u,d,g,n}
      \sum_{\{s,t\}\ne\{s',t'\}}
        f_{u,d,g;s,t}(n)\overline{f_{u,d,g;s',t'}(n)}
       \ \lesssim C N^2 S^6 A^{-\eta}}                            \tag{2}
$$
某个固定 $\eta>0$。式 (1) 与该量纲的比值 $\lesssim N H^2/S^2$，其指数 $3z_0+2q-2\le-.00485$。因此 (1) 的对角量确有余量；现在需要的仅是不同右内无序对在共同单位频率窗上的有符号相关，(2) 还未证。逐内素数对取绝对值会丢掉约一个 $S$，不足以闭合。

另可在固定 $d,g,s,t$ 完整 $n\bmod Q$ 上先合计 $u=d+l g$：Parseval 的碰撞 $(a t-b s)u'\equiv(a't-b's)u\bmod Q$ 由 $HN S<Q$ 强制为整数等号。$u=u'$ 为频率本身配对；$u\ne u'$ 时原 $(a,b)$ 只给除数级多个 $u\mid k$，对每个 $k/u$ 至多 $O(P)$ 个伙伴。故该完整平方和至多 $\lesssim Q^2 P H^2$。这是完整窗的独立核对，不能直接替代 (1) 的短窗估计，也不估计 (2)。

## 5. 可恢复同内素数的全单位频率周期正交

在第 4 节的 $f$ 中，把 $\mathbf1_{(n,Q)=1}$ 改成 $\mathbf1_{d\nmid n}$，记得到的量为 $f^\flat$。这是二次矩意义下的合法改变，不只是原有符号和的改变。对 $0<|n|\le C A^\epsilon<S^2$，至多一枚 $s\asymp S$ 的素数整除 $n$，故每个 $(u,d,g,n)$ 至多有 $O(S)$ 对的系数改变。由上一稿的局部核界 $dH\sqrt S$、加权次数 $\lesssim A^\epsilon C/S$ 及 Cauchy，
$$
 \sum_{u,d,g,n}\left|\sum_{s\ne t}(f^\flat_{u,d,g;s,t}(n)
                                  -f_{u,d,g;s,t}(n))\right|^2
 \lesssim A^{O(\epsilon)} N^5 S^4 H^2 .
$$
除以 (2) 的尺度 $C N^2 S^6=N^3S^7$，比值 $N^2H^2/S^3$ 的指数至多 $-.01469$。所以可在 $f^\flat$ 上证明相同的联合二次矩目标。$n=0$ 未补进；共同的 $d\mid n$ 仍去掉。

写 $e=CS/Q\asymp1$。函数 $e\widehat\omega(e n/C)$ 在 $e$ 的固定紧支盒上 Fourier 展开，把依赖 $Q$ 的参数系数与共同的 $n/C$ 光滑衰减帽分开，所有固定阶导数有共同快速衰减包络。对每个模式去掉共同 $n/C$ 帽后，固定 $u,d,g$，不同无序对的周期分量在共同 CRT 完整周期上**严格正交**：任选出现在其中一对而不出现在另一对的素数 $p$，$p$ 上的唯一局部 Kloosterman 因子在完整 $n\bmod p$ 求和为零，因为其展开只用单位 $x\bmod p$。公共的 $\mathbf1_{d\nmid n}$ 不触及 $p$ 坐标。直接保留 $\mathbf1_{(n,st)=1}$ 则不具此性质：若第二参数为单位，排除 $n=0\bmod p$ 后的局部和变为 $1$ 而不是 $0$。这里恢复的是完整周期的正交结构，不是长约 $C$ 的截短 (2)。


有限复算：同目录运行 `python3 -B check_first_box_reciprocal_unit_diagonal.py`。
