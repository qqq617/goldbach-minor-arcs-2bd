# 第一盒：可延长互反前的整数变量，缩短单位对偶窗

沿用 [普通互反补全](2026-12-16-first-box-reciprocal-nonunit.md) 与 [限制二次矩](2026-12-16-first-box-reciprocal-unit-diagonal.md) 的 $u,d,g,s,t,N,S,H,V=S/H,C=NS$，以及归一化 $\mathcal D=N^2 S^3$。设 $S\le R\le A^{.3095}$；$R=A^{.3095}$ 是有效的统一选择。写 $M=N S^2/R$（实际同一模数 $Q=d s t$ 的对偶尺度为 $Q/R\asymp M$）。以下 $\lesssim$ 允许固定小幂。

## 1. 为什么可在原区间外放大

这次先在**原** $r\asymp S$ 上对每个 $s,a$ 互反：
$$
 \mathrm e_{ur}(A g a\,\overline{ds})
 =\mathrm e_{ds}(-A g a\,\overline{ur})\,
      \mathrm e\left(\frac{A g a}{ur ds}\right).
$$
正数 $r/S$ 在固定紧倍区间、远离零；实相位在 $r/S,a/H$ 等变量上光滑，固定阶导数只损对数幂。先将它分成 $r/S$、$a/H$ 的绝对可和 Fourier 模式；系数可以依 $u,d,g,s$，均有一致衰减包络。这时 $r/S$ 模的单位标量在完整 $s,a$ 和之外。三角不等式及带权 Cauchy 后，只须在**先分离过的**模式上控制
$$
 \sum_{r\sim S,\ r\ \mathrm{prime}}
 \left|\sum_{\substack{s\asymp S\\s\nmid ur}}\sum_{a\ne0}
         \beta_{s,a}\mathrm e_{ds}(-A g a\,\overline{u r})\right|^2 .
$$
$\beta_{s,a}$ 对 $a$ 仍为平滑帽，允许固定模式的导数损失；对同一外三标签不随 $r$ 变。此时再用光滑非负 $\omega(r/R)\ge1$ 在原区间外放宽到所有整数 $r$ 且 $d\nmid r$，可包括负 $r$，$r=0$ 自动不出现。**不**在放宽后的长区间内对有奇点的实相位作分离，也不逐项放宽有符号交叉和。

对任意新 $r$，$y_s=A g\,\overline{ur}\bmod ds$ 在模 $d$ 上有共同代表 $y_0$。近整数条件 $\|y_s/(ds)\|\le J/S$ 意味着可取 $y_s=y_0+d j$，只有 $O(J+1)$ 个 $j$。每个这样的 $s$ 整除
$$
                    A g-u r(y_0+d j)\ne0.
$$
不等于零由 $u\nmid A g$。整数为多项式大小；除数界与光滑帽单素数上界（或其有界变差版）给 $\sum_s|z_s|\lesssim S$，而 $|z_s|\lesssim H$。同一 $s$ 的对角归一费用于是 $\lesssim R H/S^2$，在整个放宽范围仍有固定节省。

## 2. 较短的对偶窗和各局部费用

展开 $s\ne t$ 后，与原稿完全同一个 $K_Q(n,z)$，只是 Poisson 外因子变为 $R/Q\asymp1/M$，权变为 $\widehat\omega(R n/Q)$。先忽略 $|n|>M A^\epsilon$ 的快速衰减尾。旧的非单位处理照用：

* $s\mid n$ 或 $t\mid n$：加权 $n$ 数由 $C/S$ 换成 $M/S$，正好抵销外因子的改动，仍为 $\lesssim NH/S^{3/2}$。
* $d\mid n$ 背景：$n=d j$ 时的 $j$ 长度 $M/d\lesssim S$，仍用完备 Parseval 的 $\lesssim S^2H$。归一费用为 $\lesssim RH/(NS)$。
* $d\mid n$ 共振：逆向 Poisson 得 $r$ 长 $R$ 的带符号双线性和。平均倒数能量 $\sum_{s\ne t}E_{s,t}(R)\lesssim S^2 R^2+R^4\lesssim R^4$，前项来自有理等式，后项由非零分子锁定 $s,t$。同一 Hölder 给归一费用 $\lesssim (R/S)H^2/(N P^{1/4})$。在 $R\le A^{.3095}$ 上此指数至多 $-.04084375$。

$M A^\epsilon<S^2$，故若为恢复完整周期正交而在方差里补回 $s\mid n$ 或 $t\mid n$，每个外标签、$n$ 仍仅有 $O(S)$ 个改变的内素数对。方差费用 $\lesssim M N^4 S^3 H^2$，相对新目标 $M N^2 S^6$ 仍节省 $\gtrsim .01469$ 的指数（先选足够小的 $\epsilon$）。$d\mid n$ 保持去除。

## 3. 短窗对角的重新归一化

相邻 $x\bmod Q$ 的距离阈值由 $S$ 变为 $R$，因为 $Q/M\asymp R$。完整双帽短投影仍在 $|y_i|\lesssim A^\epsilon NV$，与 $R$ 无关。按旧稿的两个 $B_i$ 分类，全部短碰撞数依次为
$$
  \lesssim A^{O(\epsilon)}
           \big(N^3 S^2V^2 + N^3 R V^4
                         +N^2 R S V^2+N^2 R S^2\big).
$$
四项分别对应 $\Delta=0$、两个非零、恰一个零、两个零。乘 $M H^4$。一帽时主碰撞数变为 $N^3 R S^2V^2$，乘 $M H^2$；双常数是 $N^3S^4 R$，乘 $M$。零情形仍如原稿按因数分解。故新同内素数对二次矩除以所需量纲 $M N^2S^6$ 至多
$$
                    \boxed{\quad
                  \lesssim NH^2/S^2 + NR/S^2 .\quad}              \tag{1}
$$
在闭框，前一项指数至多 $-.00485$，后一项在 $R\le A^{.3095}$ 时至多 $-.00023$，均有固定节省。对 $R=A^{.3095}$，$M$ 的代表上端指数为 $.58092$，而旧 $C$ 的上端为 $.590235$。可以取稍低的 $R$ 换取较大的对角余量。伸长至 $R>S^2/N$ 会在 (1) 把朴素短块计数推过临界，不宜不经符号估计再伸长。

余下的充分条件仍是不同无序内素数对的有符号交叉项，对共同的 $|n|\lesssim M$ 窗，在量纲 $M N^2 S^6$ 上有固定节省。此篇只合法缩短这个窗，并重算被放宽的各项，没有估出该交叉项。


有限复算：同目录运行 `python3 -B check_first_box_reciprocal_lift.py`。
