# 548 的短 ℓ 联合四次矩目标：确切足够条件，不声称已证明

沿用 [548](../codex/548-sparse-sets-in-the-last-additive-frequency.md) 与 [522](../codex/522-primitive-residues-and-bounded-common-factors.md)。原 \(u\asymp N,r\asymp S\) 是不同素数，均不整除 \(A\)，\(u<r\)。 \(P=N/F,\ C=NS,\ \ell\asymp P\)，选共同光滑短频帽 \(\psi_s(b/H)\)，在 \(s\in[S,2S]\) 的素数上取 \(0<|b|\ll H A^\epsilon<S/2\)。本稿只说明怎样一次正规的小幂改进即可从 548 关该物理条件，并区分已有 \(r\) 侧支撑修剪与真实 \(u/r\) 散布问题。

## 1. 实际 CRT 坐标，d 的素性可合法拿掉

原 \(d=u-g\ell\)，取 \(a=\overline d\bmod r\)。\(x=Ag\bar d\bmod ur\) 有
\[
 x_u=-A/\ell\bmod u,\qquad x_r=A(ua-1)/\ell\bmod r.
\]
带各自 CRT 因子，
\[
 e_{ur}(A g b\,\overline{d s})
  =e_u\!\left(-\frac{A b}{\ell r s}\right)
    e_r\!\left(\frac{A b}{\ell s}(a-\bar u)\right).
\]
这正是 548 §1；不是一个新的分离假设。只在原点使用 \(a=\bar d\)。
把 \(x\) 改定义为上述两坐标后，可在**原非负平方**下
把 \(d\) 放宽到 \(d\equiv u\bmod\ell,\ d\equiv\bar a\bmod r\) 的全部整数，
用非负光滑帽覆盖。新增 \(d\) 不要求为素数，也不再在模 \(u\) 对新增
\(d\) 求逆。若改为逐个展开项放宽，会失去此正性理由。这样
\(a\in\mathbb F_r^\times\) 自由，\(a=\bar u\) 恰是唯一的 \(x_r=0\) 点；
\(x_u\) 始终是单位。\(a=0\) 不属于原 \(d\)-完成，但下面可为四次矩按非负性添入。

## 2. 一条足够的短 ℓ 第四矩

定义
\[
 \mathcal E_4^{\rm short}=
 \sum_{u\asymp N,r\asymp S,\,\ell\asymp P}
   \sum_{\substack{a\bmod r\\a\ne\bar u}}
   |T(ur,x_{\ell,a})|^4,\qquad
 T(c,x)=\sum_s\sum_{b\ne0}\psi_s(b/H)e_c(bx\bar s).
\]
只需在这些实际 \(u,r\) 上，对共同模式及允许的帽证
\[
 \boxed{\quad \mathcal E_4^{\rm short}
     \lesssim A^{-\delta}N^2 S^4 H^2,\qquad \delta>.005285.\quad}
\]
允许对数和任意小幂损失，故需严格大于此界；例如 \(\delta=.006\) 够。
若工作在比全闭框小的盒上，可用 \(\delta>2h-\sigma\) 的当地阈值。
**没有**假设逐 \(u,r\) 的点态四次矩。

证明充分性：548 的 \(d\)-Poisson 对固定 \(u,\ell,r\) 带系数
\(N/(\ell r)\asymp F/S\)，短 \(j\)-窗含
\(J_*\ll S/F\) 个整频，\(D_{\mathcal J}(a)\) 各项
\(e_r(j\bar a\bar\ell)\) 的 \(j\) 模 \(r\) 互异。因此对任意选定
\(\mathcal J_{u,\ell,r}\)（哪怕随该三元组变化），
\[
 \sum_{a\ne0}|D_{\mathcal J}(a)|^2\ll r J_* .
\]
这同样允许每个 \(j\) 的任意有界复权，只要不依赖 \(a\)；Cauchy
不要求截出的 \(D_{\mathcal J}\) 非负。共有 \(O(NPS)\) 个外三元组。
按 548 原 \(W(\mathcal J)\) 在 \(a\ne\bar u\) 上的和，直接得
\[
 \frac{|W_{\rm unit}(\mathcal J)|}{N^2S^3}
 \lesssim
  \frac{F/S}{N^2S^3}(NPS^2J_*)^{1/2}
      (\mathcal E_4^{\rm short})^{1/2}
 \lesssim A^{-\delta/2} H\sqrt{FJ_*}/S
 \lesssim A^{-\delta/2}H/\sqrt S.
\]
\(|H/\sqrt S|\) 的最大指数 .0026425。独立的 \(a=\bar u\) 贡献
已有 548 §3 的 \(J_*/S\lesssim 1/F\)。因此真正改进四次矩即关闭
548(4) 的 signed 高频目标；不需要再假定高中频之外还有额外好区域。
\(\delta=.006\) 时，归一 \(W_{\rm unit}\) 的指数为
\(\le-.0003575\)，经 548 的外 Cauchy 取平方根可留严格负值。

**已付过的 r-侧事项。** j 的零频、小基数子集和低 \(|j|\) 已由原
548 §3–4 的频率数上界支付；条件只看每组基数，不要求连续频带。
非单位 \(a=\bar u\) 已独立处理；\(a=0\) 没有真实样本。
单就原短样本的四次矩上界来说，任一额外的 \(r\) 轴点的实际代价
至多 \(O(NP S^5)\)，因为实际 \(x_u\ne0\) 且非整零类，
已有 \(|T|\lesssim S\)。相对 \(N^2 S^4H^2\) 为
\((P/N)S/H^2\)，指数 \(\le-.03203\)（同一闭框）。不过下面为分出已经
可估的 \(u\)-主投影，**保留 \(x_r\ne0\)**；完整化后若再投影 \(x_u\)，
就会新加 \(x=0\) 的全局零类，此时 \(|T|\lesssim S\) 不可用。
549 的逆 \(g\) 指数二十阶矩是在不同的
倒数坐标上，不能把它的薄集节省乘给此 \(j\) 侧估计。

## 3. 真正的有符号 u 剩余

把保留 \(x_r\ne0\) 的 \(a\)-四次矩展开。令
\[
 \Delta=\frac{b_1}{s_1}+\frac{b_2}{s_2}
       -\frac{b_3}{s_3}-\frac{b_4}{s_4},\qquad
 D=\prod_{i=1}^4 s_i,\quad n=D\Delta .
\]
对每个元组 \(D\) 在模 \(u,r\) 都是单位；所有原 \(s_i\nmid ur\) 条件仍保留。
因为 \(a\mapsto x_r\) 是仿射双射，只删 \(a=\bar u\)
得到准确 \(r\,1_{r\mid n}-1\)（零 \(x_r\) 的减项不丢），剩相位
\[
                       e_u(-A n\,\overline{\ell r D}).
\]
两侧右表的帽可为复数；在统计所需相位之前不逐元组取绝对值。

若 \(n=0\)，一个出现一次的素数无法消去其最大极点，故只有
一个 \(s\) 重复四次（\(O(SH^3)\)）或两枚各两次（\(O(S^2H^2)\)）。
有理对角因此是 \(O(N P S^4 H^2)\)，真正带 \(P/N=1/F\)：
不只是原第四矩的泛用上界。
**\(n\ne0,\ u\mid n\) 的有符号项也可支付，但不能先无条件补上右零轴。**
对固定 \(u,r\)，记 \(L_\ell=\sum_\ell w(\ell/P)\ll P\)。把整个
\(u\mid n\) 子和（含 \(n=0\)）合并：\(\ell\) 相位为 1，且完整
对 \(x_u\) 做正交时正好选择 \(u\mid n\)，故此子和**精确等于**
\[
 \frac{L_\ell}{u}
    \sum_{x_u\bmod u}\sum_{x_r\ne0\bmod r}
                    |T(ur,(x_u,x_r))|^4 .
\]
对 \(x_u\ne0\) 应用 522 的全可逆类估计，产生 \(P/N=1/F\) 的真节省。
对 \(x_u=0,\ x_r\ne0\)，\(T\) 退化到**非零**模 \(r\) 余类，仍可用
\(|T|\lesssim S\)，付 \(O(P S^6)\)。相对 \(N^2 S^4H^2\) 指数为
\(2-4z-\sigma-q\le-.02209\)，也小于 \(-.006\)。
故减去此前单独可控的 \(n=0\)，整个 \(n\ne0,\ u\mid n\) **带着
\(r\,1_{r\mid n}-1\)** 的和仍支付得起。若先丢 \(-1\)，此投影在
\(x_u=x_r=0\) 就产生全原点 \(|T(ur,0)|^4\)；粗两除数锁
\(P S(SH)^4\) 的归一指数可到 \(+.28787\)。不能把 \(-1\) 在
同相位轴视为单独的无关误差。

若 \(u\nmid n\)，光滑 \(\ell\) 完成确实将剩余一维相位变成
\[
 \sum_\ell w(\ell/P)e_u(-A n\,\overline{\ell rD})
  =\frac Pu\sum_h \widehat w(hP/u)\,{\rm Kl}_{2,u}
                     (h,-A n\,\overline{rD})
\]
（符号取决于 Fourier 约定）。\(h=0\) 的素数 Ramanujan 和为 \(-1\)；
其他有效 \(h\) 长 \(u/P\asymp F\)，含很短的真 cutoff。
仅用逐个 \(\ell\) 和 \(\sqrt u\) 并对 n 元组逐项取绝对值会给
\(N^{3/2}S^5H^4\)，远大于目标。保持 \(h\) 的符号或
\((u,r,\mathbf s,\mathbf b)\) 的联合协方差仍是新输入。

直接在 520 射影换长中插入条件也有确切问题：固定 \(u,\ell\) 的
格点余类 \(c\equiv0,\ x'\equiv-A/\ell\bmod u\) 是仿射的，
其有限 Fourier 在模 \(mu\) 上带相位 \(e_u(A k\bar m/\ell)\)（\(k\)
为 \(x'\) 的对偶坐标，按正负频号换号）。二维旋转把它放入对偶
\(c\) 坐标，尺度 \(D_m=m/(CV)\) 变 \(u D_m\)，前因子额外 \(u^{-2}\)。
正径向权的原方向归组此时还要求射线乘子在指定模 \(u\) 的进程内，
因此不能将原 520 的正 \(P_m\) 直接带过。对 \(\ell\) 只用逐频 Weil
仍不够抵消长 \(uD_m\) 的体积。短斜率共振、两侧相位是否联动，必须
保留为待证的 signed 剩余，而不是一条已知均匀性。

有限算术和阈值交叉复验见[配套检查](check_first_box_short_ell_fourth_target.py)。
