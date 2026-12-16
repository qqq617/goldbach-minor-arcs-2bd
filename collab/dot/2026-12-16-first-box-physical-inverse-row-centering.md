# 真倒数行：同权左均值与中心化后的小分母

这是 [真倒数行](2026-12-16-first-box-physical-inverse-row-integer-slope.md) 与
[小既约斜率分母](2026-12-16-first-box-physical-inverse-small-slope-denominator.md)
的同权中心修正。原 \(A^{.121}\) 的线性短提升和 D8 不变。
以下只为实际完整倒数行二次，把核心再限到 \(u\nmid K\)，
而且不遗失中心新增的 \(P_u/(u-1)\) 项。

## 1. 先扩大正行平方，再减均值

在原样本先照真倒数行 §1 作右行收缩、左单位常数费用、
真单位条和非负扩大；之后辅助完整行平方为
\[
   \sum_{u,r} w(r/S)\sum_{\ell\bmod u}^{*}\nu_u(\ell)
       \sum_{\substack{X\bmod ur\\X\equiv-A\bar\ell(u)}}
                          |U_{ur}(X)|^2 .
\]
可取 \(\nu_u\) 为原全短倒数行的指示（其余原复权只在最初
Cauchy），或共同有界非负行权，独立 \(r\)、右标签、频率。
支持 \(0<|\ell|\ll P\)，\(P_u=\sum_\ell\nu_u(\ell)\ll P\)。
真 \(u\nmid A\)，\(X\) 总在模 \(u\) 非零；允许扩大
\(r\) 是任意整数。**在任何有号展开或选择匹配前**，
减去同一个 \(w(r/S)\)、同一个真 \(u\) 的完整单位行平均，
即 \(\nu_u^{\circ}(\ell)=\nu_u(\ell)-P_u/(u-1)\)。
减去一项由 [585(1)](../codex/585-mixed-moments-off-the-zero-class.md)
的非零第四矩控制，相对 \(N^2 S^5\) 为
\[
        \lesssim (1+S/N)\frac{H^2}{S F}
                          \lesssim A^{-.012315+o(1)}.
\]
确实遍历全部单位 \(\ell\bmod u\) 后，(1) 每个 \(X\)
恰出现一次，只需 \(u\nmid X\)，不要求 \((u,r)=1\)；
\(c=ur\) 的 \(u\) 原像只有除数级。
原一共享与两共享分别在原行权、平均行权各自展开支付，
不是把原有限权当平均。对平均权的一共享，按同一三色
保持其他两色素数和，用 \(\sum_p|T_p|^2\lesssim SH\)
乘另两表全非零二次的 Cauchy；[585(1)](../codex/585-mixed-moments-off-the-zero-class.md)
取 \(m=1\) 给 \(\lesssim C^2SH\)，遂其相对
\(\lesssim H^2/(SF)\)。两共享用点态 \((SH)^2\)。
原行权的角落仍是 \(-.003515,-.02245\)，
因此合 \(\nu_u^\circ\) 后全重叠仍已付。
真实 \(y=0\) 条平均权同样由之前的固定 \(r\)
单位 \(u\) 估计（再乘 \(P_u/(u-1)\)），不影响。

## 2. 真双格里的中心权

同权的四异双格（完整两提升）对 \(\ell\) 只出现
\(e_u(-AK\overline{\ell Q})\)。完整单位和在
\(u\mid K\) 时 \(u-1\)，否则 \(-1\)，因为
\(A,Q\) 均为 \(u\) 单位。故中心后真正权为
\[
 {\bf1}_{u\nmid K}\left(
        \sum_{\ell}\nu_u(\ell)e_u(-AK\overline{\ell Q})
                       +\frac{P_u}{u-1}\right).
\]
即 \(u\mid K\) **精确为零**，不是一条可扔的条件平均。
原右素数中心、正外指示 \(p'\mid X\) 和 \((K,Q)=1\)
保持；完整外素数负均值仍然整体消去。
新 \(+P_u/(u-1)\) 必须与原逆元和合在一起看；
不会将它在核心独立逐项取绝对。

## 3. 小 \(b\) 的均值校正

原 \(\nu_u\) 小分母 \(b=|K|/(|K|,|X|)\le A^{.022}\)
由 [原小分母证明](2026-12-16-first-box-physical-inverse-small-slope-denominator.md)
支付；非负有界权 \(\nu_u\) 只在最终
\((u,\ell,\gamma)\) 除数上界中出现，不动坐标或频率。
要传到中心权，仍须估计同一 \(b\) 子区的**完整平均**。

取其精确 \(c_b(B)\)、真频数 \(B\ne0\)，
\(L=|B|/S\)，以及 \(K\)-单位包含排除的
\(\delta\mid Q\) 中 \(D=b\delta\)。
和前注一样 \(\delta\) 含三枚或更多右素数时根本无 \(K\)，
且 \(D\) 是 \(u\) 单位（\(b<u\)，右素数异于 \(u\)）。
设
\[
 J(D)=\frac{S}{L}\sum_{j\ge1}\phi(Dj/L),\qquad
          \phi(t)=t^{-2}w(1/t)\in C_c^\infty((0,\infty)).
\]
固定 \(B,b,\delta,u\) 后，完整单位平均恰等于
\[
                  \frac{P_u}{u-1}\,[\,uJ(uD)-J(D)\,].
\]
若 \(L/(uD)\) 小于由 \(\phi\) 支撑决定的固定常数，
\(uD\) 进程**真正为空**，只有 \(J(D)\)；
且 \(J(D)\ll S/D\)，由 \(L/D\) 小处同样空进程，
以及 \(L/D\gg1\) 时的项数 \(O(L/D)\)。在固定中段
两项仍用这个计数。若 \(L/(uD)\gg1\)，分别两次
光滑 Poisson：\(uJ(uD)\)、\(J(D)\) 的零模都是
\(S\widehat\phi(0)/D\)，恰相消，任意次剩余尾给
\[
 \left|\frac{P_u}{u-1}[uJ(uD)-J(D)]\right|
       \ll_{B_*}\frac{P S}{uD}\left(1+\frac L{uD}\right)^{-B_*}.
\]
合 \(u\sim N\)，并用 \( (1+L/(ND))^{-B_*}\le ND/L\)，
得 \(\lesssim PN S^2/|B|\)（同原逆元行因子）。
所以固定 \(B\) 四频率恢复 \(\ll S^2H^2\)、
\(\sum_{b\le B_0}|c_b(B)|\le B_0\tau(B)\)
原样给完整平均的小 \(b\) 成本
\(\lesssim B_0 P N S^4 H^2\)，相对 \(\le A^{-.00045}\)。
两部分合起来，小 \(b\) 对**中心**真行确已付。

实际剩余只是 \(b>A^{.022}\) 的四异有号真倒数行，
\[
        X/K\notin\mathbb Z,\quad p'\mid X,\quad
                         (K,uQ)=1,
\]
及上面联合中心权。未借用完全 \(X\) 窗口的截分，
不碰原任务其他盒或 D8。

`check_first_box_inverse_row_centering.py` 核完整单位和、
同权减均值、两进程的精确代数及角落。

