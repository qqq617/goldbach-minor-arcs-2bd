# 第一盒全异六素数项：合并四频率后在共同短双频窗作平移

沿用 [h-first 物理反转](2026-12-16-first-box-h-first-physical-addendum.md) 的 exact primitive 单位表。固定共同光滑分离模式及 \(g\asymp G\)，\(S\le R\le A^{.303}\)，记 \(Y=NS^2/R,\ \mathcal D=N^2S^3\)。本稿估计物理 \(n\) 二次展开中 \(d,s,t,d',s',t'\) **六枚全部不同**的项。没有证明这些交叉项达到原目标。结论不固定 \(k=at-bs\)，也不要求两个右素数组合共享右素数。

## 1. 真四频率保留在周期表中

一个物理行 \(i=(d,s,t,g,u=d+g\ell)\) 给 \(Q=dst\asymp NS^2\) 及
\[
 J_i(n)=\sum_{k}c_{i,k}
   \prod_{p\mid Q}\mathbf1_{p\nmid nk}
     \left(\operatorname{Kl}_{2,p}(c_{i,p}nk)-\frac1{p-1}\right),
\]
其中 \(c_{i,p}\) 是由 \(A,u,g\) 与 CRT 因子形成的单位；非单位的地方依原 primitive 定义置零。\(k=at-bs\)，模 \(s,t\) 可分别恢复 \(a,b\)，因此固定行 \(\sum_k |c_{i,k}|^2\lesssim H^2\)、\(\sum_k|c_{i,k}|\lesssim H^2\)，且完整模 \(Q\) 上的非零 \(k\) 标签互异。\(k\) 非单位者可从该行删去。第二个帽 \(\widehat\omega(Rn/Q)\) 先在 \(d,s,t\) 的尺度上作 Fourier 分离，以便对共同 \(n\) 窗 Cauchy；模态绝对可和。这只让物理行系数依赖 \(d,s,t,g,u\)，不动 \(k\) 表的独立频率量词。

素数上，中心二阶核的单输入 \(n\) 加法变换是
\[
 \sum_{n\bmod p}e_p(\nu n)\,\mathbf1_{n\ne0}
  \left(\operatorname{Kl}_{2,p}(a n)-\frac1{p-1}\right)
 =p\mathbf1_{\nu\ne0}\left(e_p(-a/\nu)+\frac1{p-1}\right)
\]
（\(a\) 单位；在 \(\nu\ne0\) 的常数项是 \(1+1/(p-1)=p/(p-1)\)）。据此写 \(\widehat J_i(\nu)=Q U_i(\nu)\)，其中 \(U_i\) 是 \(Q\)-周期，并把 \(\overline{Q/p}\) 及后来补全的相应逆元因子吸入各局部单位。经过这样的单位缩放后，\(U_i(\nu)\) 仍是至多 \(O(H^2)\) 项 \(k\) 加权的三局部中心倒数相位，每项在局部 \(\nu=0\) 保持零。

**完整二范数。** 每枚素数的中心二阶 multiplicative Gram 在单位 \(k\) 上为
\[
 p^2\mathbf1_{k=k'}-p-1-\frac1{p-1}.
\]
这是 \(p^2\) 倍恒等减非负的秩一算子；取三枚素数的张量并限制到实际互异 \(k\) 标签，完整平方和 \(\sum_{n\bmod Q}|J_i(n)|^2\lesssim Q^2 H^2\)。故由 Parseval
\[
 \sum_{\nu\bmod Q}|U_i(\nu)|^2\lesssim QH^2 .
\]
这一步不对 \(k,k'\) 各取绝对值。仅在下面非零移位相关中才使用 \(\ell^1\) 范数 \(H^2\)。

## 2. 一次以整行 Q 为步长的短窗 A-process

在 \(n\) 的二次展开中取两行 \(i,i'\)，\(Q_i=Q,\ Q_{i'}=Q'\)，六枚素数互异。模 \(QQ'\) 的 \(n\) Poisson 后，右因子是同一整数 \(\nu\) 上的两个重标度 CRT 周期 \(U_i(\overline{Q'}\nu),U_{i'}(-\bar Q\nu)\)，窗长
\[
 L = QQ'/Y\gg Q,Q' ,
\]
并乘 \(n\)-Poisson 的总尺度 \(Y\)（两枚 \(\widehat J\) 的因子 \(QQ'\) 抵消模数归一）。要估的是 \(\sum_{\nu}W(\nu/L)U_i(\nu)\overline{U_{i'}(\nu)}\)，其中 \(W\) 是固定尺度的光滑迅减帽。

用 \(\nu\mapsto\nu+j Q\) 平移，取 \(1\le j\le J\asymp L/Q\asymp R\)。整个 \(U_i\) 周期固定；在包含移位的共同窗用 Cauchy，外平方和由上面的 Parseval 至多 \(O(LH^2)\)。于是
\[
 |\sum_\nu W U_i(\overline{Q'}\nu)\overline{U_{i'}(-\bar Q\nu)}|^2
 \lesssim LH^2\left(\frac{LH^2}{J}
       +\frac1J\sum_{0<|j|<J}\left|C_{i'}(jQ)\right|\right).
\]
这里 \(C_{i'}(jQ)\) 用原整数 \(\nu\) 坐标记平移，带差分后的 \(L\) 尺度光滑权；其 \(j\) 依赖不改变导数界。在 \(U_{i'}\) 自身的周期坐标中，实际平移是 \(-j\)，不是 \(jQ\bmod Q'\)。需要时先光滑截到 \(A^\epsilon L\)，远尾可丢到任意精度。对角保留完整 \(LH^2\) 帽。

在 \(C_{i'}\) 展开两份 \(k,k'\)。对每枚 \(p\mid Q'\)，若 \(p\nmid j\)，倒数相位的极点分别为 0 与 \(-jQ\)，系数都是单位，故任意加性扭转的完整和 \(O(\sqrt p)\)。可用 [Bombieri, *On Exponential Sums in Finite Fields*, Theorem 5](https://doi.org/10.2307/2373048)：一个未抵消的单极点排除 Artin–Schreier 退化。单位零穴至多两处；加常数 \(1/(p-1)\) 改变完整相关 \(O(1)\)。若 \(p\mid j\)，只用 \(O(p)\)。CRT 后对每个加性频率的完整相关至多
\(\lesssim \sqrt{Q'}\,\sqrt{(j,Q')}\)。
因 \(L\gg Q'\)，补全 \(L\) 窗只会付 \(L/Q'\) 这一尺度；再按 \(k,k'\) 各 \(H^2\) 个计数，得
\[
 |C_{i'}(jQ)|\lesssim
 \frac{LH^4}{\sqrt{Q'}}\,\sqrt{(j,Q')}.
\]
不需要假装 \(j\) 对每枚素数随机：
\[
 \frac1J \sum_{1\le j<J}\sqrt{(j,Q')}
 \le \sum_{e\mid Q'}\frac{\sqrt e}{J}\left\lfloor\frac{J-1}{e}\right\rfloor
 \le \sum_{e\mid Q'}e^{-1/2}\ll1.
\]
综上，这一段真实短窗中
\[
 \left|\sum_\nu W(\nu/L)U_i(\nu)\overline{U_{i'}(\nu)}\right|
 \lesssim LH^2\left(J^{-1}+H^2/\sqrt{Q'}\right)^{1/2}
 \lesssim \frac{L H^3}{(Q')^{1/4}} .
\]

## 3. 最终量纲

乘回 \(n\)-Poisson 的因子 \(Y\)，得固定异行对的相关 \(\lesssim Q(Q')^{3/4}H^3\)，而非把两行或右素数当独立随机。数至多 \(O(N^2S^2)\) 个物理行、在 \(n\) 上取 \(\sqrt Y\) 的 Cauchy 因子、乘物理反转前因 \(R/(NS^2)\) 并除 \(\mathcal D\)，得到六素数全异块
\[
                \boxed{\ \lesssim \sqrt R\, N^{3/8}H^{3/2} S^{-1/4}.\ }
\]
\(R=A^{.303}\) 的最大角点指数 \(+.41432500\)（不合并四频率、按固定 \(k\) 作多步平移的可比六异项约 \(+.4414\)）。相对同一行对的 \(n\) 点态界 \(Y \sqrt{QQ'}H^4\)，在真实 \(n\) 窗的有符号收益为
\[
 \frac{(NS^2)^{7/4}H^3}{Y(NS^2)H^4}
       =\frac{R}{(NS^2)^{1/4}H}.
\]
这个收益来自一整个不同右原行的三素数相位都留在另一个 \(Q'\) 周期上，不能在共享素数的块上无条件重用。共享右素数或左素数的块另按已建立的分类估计。下一节在每个固定三素数模上平均物理行，再改进这个六异项上界。


## 4. 改进：右物理行把短平移展开为低乘数有理数

**实际 CRT 位移。** 固定内侧 \(d',s',t'\)，写 \(q=Q'=d's't'\)，以及
\(\rho=u'/g'\) 作为模 \(q\) 单位。h-first 物理反转的二阶参数在
各个 \(p\mid q\) 均有 \(A\) 与固定 CRT 单位乘 \(\rho^{-1}\) 的形式。
按[共同光滑分离](2026-12-16-first-box-double-gcd-projection.md)固定模态后，
原 \(a,b\) 系数或由其聚合同余得到的 \(c_k\) 与
\((g',u')\) 无关；物理权可放在整行外面，由一致界控制。因此
\[
 J_{i'}(m)=J_0(\rho^{-1}m),\qquad U_{i'}(v)=U_0(\rho v),\qquad
 U_0=\widehat J_0/q .
\]
单位零穴在单位伸缩下不变。\(\nu\mapsto\nu+jQ\) 对
\(U_{i'}(-\bar Q\nu)\) 的移动是 \(-j\)。接着变到 \(U_0\) 的坐标，
完整相关才成为
\[
 C_0(-j\rho),\qquad
 C_0(\delta)=\sum_{v\bmod q}U_0(v)\overline{U_0(v+\delta)} .
\]
所以**不能**靠变化外侧 \(Q\) 去散开 \(jQ\bmod q\)；可用真正的物理伸缩
\(\rho\)。由于 \(L/q\asymp R\) 有固定幂余，带差分帽的周期补全中，
只有零加性频率需要保留。其系数 \(O(L/q)\)；任意非零频率
\(\ll_K (L/q)(1+(L/q)|f|_q)^{-K}\)，其中 \(|f|_q\) 为最小绝对整数代表，
用周期表的平凡界可把非零频率统统吸收到任意小的误差。
这一点依靠原光滑窗，不对额外的硬截断使用。

**真实短标签的除数重数。** 取 \(J\asymp R\) 为固定共同移位数。
\(1\leq |j|<J\)、\(g'\asymp G\)、\(u'\asymp N\) 下，模 \(q\)
有理数 \(j u'/g'\) 相等 ⇒ 交乘整数相等，因为其差
\(\ll R N G\ll q\)。对一个既约非零有理数 \(a/b\)，
\(u'\mid a\)：原 \(\gcd(u',g')=\gcd(d',g')=1\)，所以约分只约掉
\(j\) 与 \(g'\) 的公因子。然后 \(g'\mid u'-d'\ne0\)，因为
\(u'=d'\) 被 \((u',q)=1\) 排除；最后 \(j\) 唯一。
每个 \(\delta\) 的重数至多 \(A^\epsilon\)。正负 \(j\) 都允许；
即便某枚素数整除 \(j\)，同一证明有效，不需要分别剔除。
每个三素数组合的 \((g',u')\) 行数至多 \(O(N)\)（先数 \(g'\)，再数
\(u'=d'+g'\ell'\)）。故移位与行的总表至多 \(O(JN)\) 个标签。

**完整四次矩。** 用 \(\widehat J_0(v)=\sum_m J_0(m)e_q(vm)\) 约定，
\[
 \sum_{\delta\bmod q}|C_0(\delta)|^2
    =q^{-1}\sum_{m\bmod q}|J_0(m)|^4
    \lesssim q^{3/2}H^8.
\]
最后一步证明如下：展开四个 \(k_i=a_i t'-b_i s'\)，各 \(a_i,b_i\)
在实际短区间内。逐素数先把原始二阶核除以 \(\sqrt p\)，使其有界。
对每个局部四元组，若某个 \(k_i\bmod p\) 的出现次数为奇数，
[Fouvry–Kowalski–Michel, *A study in sums of products*, Corollary 3.3, \(r=2\)](https://arxiv.org/pdf/1405.2293#page=18)
给完整归一和 \(O(\sqrt p)\)：这里的四个射影变换是非零倍乘
\(m\mapsto c_p k_i m\)，且二阶核实值，即使系数 \(c_{k_i}\) 复数也可用。
只在单位 \(m\) 上应用；每个归一主扣项大小
\(1/(\sqrt p(p-1))\)，造成的局部总误差 \(O(p^{-1/2})\)。
剩余非正常四元组一定满足三个成对配法之一，粗取 \(O(p)\)。

在任一枚素数上发生配对时，至多有 \(O(H^6)\) 个原
\((a_i,b_i)_{i=1}^4\) 四元组：\(s'\) 的匹配钉住两个 \(a_i\)，
\(t'\) 钉住两个 \(b_i\)，而 \(d'\) 在固定 \(b_i\) 后钉住两份
\(a_i\)。所有短区间长度 \(O(H)\) 小于各素数。任意两枚有配对时至多
\(O(H^4)\)：\(s',t'\) 直接钉各自短变量；\(d',s'\) 先选两份
\(a_i\)，然后 \(d'\) 成对关系钉两份 \(b_i\)。\(d',t'\) 对称，
配法可以彼此不同。三枚都配对仍用 \(O(H^4)\)。
因此对任意配对子集 \(E\)，恢复平方根的额外因子
\[
 H^{-2\min(|E|,2)}\prod_{p\in E}\sqrt p\lesssim1.
\]
其中 \(H^2\gg S,N\)，以及 \(H^4\gg\sqrt q\) 都有固定幂余。
CRT 三个局部归一相关、再乘回原始四份核的 \(q^2\)，恰得
\(\sum_m |J_0(m)|^4\lesssim q^{5/2}H^8\)。未假设 \(k\) 系数随机，
也不把四次矩的对角误算成只有四个 \(k_i\) 整数相同。

**恢复短窗口。** Cauchy 和上述除数重数给
\[
 \frac1{JN}\sum_{g',u',\,0<|j|<J}|C_0(-ju'/g')|
   \lesssim \frac{q^{3/4}H^4}{\sqrt{JN}}.
\]
先对每个固定外行 \(i\) 和内侧三个素数、再对内侧物理行的方根用
Cauchy。于是 §2 的方括号在该**物理行平均**后，除以 \(LH^2\)，
从 \(J^{-1}+H^2/\sqrt q\) 改成
\[
 J^{-1}+\frac{H^2}{q^{1/4}\sqrt{JN}} .
\]
第二项仍较大，但比原短窗口估计省 \(q^{1/4}/\sqrt{RN}\)。
没有把整周期的均方错误地直接用于 \(0<|j|<J\)。
同样的顶层 Cauchy 和体积恢复给
\[
 \boxed{\ \frac{R}{NS^2}\frac{\sqrt Y\,(N^2S^2)}{\mathcal D}
       \left(\frac{(NS^2)^{15/8}H^3}{(RN)^{1/4}}\right)^{1/2}
   = R^{3/8}N^{5/16}H^{3/2}S^{-1/8}.\ }
\]
角点最大指数为 \(+.395845\)（\(R=A^{.303}\)）和 \(+.394789375\)
（\(R=S\)）；短移位相对逐点 Weil 的上界比至少节省 \(A^{-.073895}\)。
这里所有符号收益只属于六素数互异项。角点与有限单位表的演算见
check_first_box_disjoint_six_prime_gram.py；FKM 的完整平方根界为引用，
不是脚本或 Lean 证明。即使优化过，这路线仍弱于
[固定右对 \(+.2992\)](2026-12-16-first-box-double-dg-right-gram.md)；
不构成对冻结第一盒的证明。

