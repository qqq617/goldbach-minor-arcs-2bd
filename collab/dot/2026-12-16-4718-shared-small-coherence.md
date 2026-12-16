# 47.18：共享小右素数的符号剪除

沿 [真实行二次矩](2026-12-16-4718-row-second-moment.md) 与 [真实行补全](2026-12-16-4718-row-completion-target.md)，不改变冻住的逐 \(A\) 目标。以下是真实行四次量的有符号缩减；留下完全互异的远行列式，以及一个明确的同时高幅、弥散、相干的共享小右素数项。**没有**估到这两项，也不把本篇当作原有符号方差的直接计数。

## 1. 共同表、符号和实际行量

各 \(s=vp\)，\(v\sim V,\ p\sim R,\ S=VR\)，保留原单位条件 \((s,c)=1\)、\((a,s)=1\)。写
\[
 z_{vp}=T_{vp}(c,x),\quad T_p=\sum_v z_{vp},\quad Z_v=\sum_p z_{vp},
 \quad T=\sum_p T_p,\quad P=\sum_p|T_p|^2,\quad Q=\sum_p|T_p|^4 .
\]
\(P_1=\sum_{v,p}|z_{vp}|^2\) 与 \(P_V=\sum_v|Z_v|^2\) 在单位点逐点 \(\lesssim SH\)，用前稿的 Poisson 推导。清理的共同平方表
\[
 B=\sum_{\substack{v\ne w\\p\ne q}} z_{vp}\overline{z_{wq}}
   =|T|^2-P-P_V+P_1
\]
是实数。实际行需 \(E_B=\mathscr I(|B|^2)\)，其中非负测度
\[
 \mathscr I(f)=\sum_{u,r,l}\frac{w(l/L)}r\sum_{x_r\bmod r}^{*}
                       f(c,x_u=-A/l,x_r).
\]
仍按有限模式在此之前分离共同表；不让稀带、\(\kappa\) 的 c 依赖单位筛或者本篇的幅度掩码改写原全域四次矩定理。记 \(M_*=N^2S^4\)。只要 \(E_B/M_*\) 有固定幂节省，原带符号行配对已有的 Cauchy 即够；本篇没有把 \(E_B\) 与原一次配对相等看待。

## 2. 共享小素数的准确带符号多项式

先暂许平方表的两分母共用大素数，保留小素数互异。这只是比较交叠多项式的代数步骤，未变更目标表 \(B\)。写 \(t_p=T_p\)；令 \(v_p=(\Re t_p,\Im t_p)\)，\(\mathbf V=\sum_p v_p\)，\(\mathsf M=\sum_p v_p v_p^{\rm tr}\)。则 \(P={\rm tr}\mathsf M,\ Q=\sum_p\|v_p\|^4\)。在
\(\left|\sum_{p\ne q}t_p\overline{t_q}\right|^2\)
中，任一跨两份的小素数重合按实际 \(p\) 的集合容斥。四个单重位置合为
\(4\sum_p(\Re[t_p(\overline T-\overline{t_p})])^2\)；
两个双重位置（同向和交叉）合为
\(4\sum_{p<q}(\Re[t_p\overline{t_q}])^2
 =2{\rm tr}(\mathsf M^2)-2Q\)，应当**减掉**。于是总共享小素数的确切实值是
\[
 \Theta=
 4\mathbf V^{\rm tr}\mathsf M\mathbf V
  -8\mathbf V\cdot\sum_p\|v_p\|^2v_p+6Q
  -2{\rm tr}(\mathsf M^2).                                     \tag{1}
\]
因为 \(\mathsf M\) 为 \(2\times2\) 半正定矩阵，\({\rm tr}(\mathsf M^2)\ge P^2/2\)。中间向量项以 Cauchy 付 \(\sqrt{P|T|^2Q}\)，所以
\[
 \Theta\le4P|T|^2+8\sqrt{P|T|^2Q}+6Q-P^2.
 \tag{2}
\]

## 3. 换回原共有模数条件

固定小 \(p\) 的单重分配，许共享大素数的组为
\(B_p^0=t_p(\overline T-\overline{t_p})\)。恢复原 \(v\ne w\) 后减去
\(E_p=\sum_v z_{vp}(\overline{Z_v}-\overline{z_{vp}})\)。
逐 v/p 的 Cauchy 给
\(\sum_p|E_p|^2\ll P_1P_V+P_1^2\lesssim(SH)^2\)，
\(\sum_p|B_p^0|^2\ll P|T|^2+Q\)。故单重差的绝对值 \(\lesssim SH(\sqrt P\,|T|+P)+(SH)^2\)。对双重分配，矩阵 \(t_p\overline{t_q}\) 的改动为 \(\sum_v z_{vp}\overline{z_{vq}}\)，其 Frobenius 至多 \(P_1\)，原矩阵的 Frobenius 为 \(P\)；故双重误差也 \(\lesssim SH\cdot P+(SH)^2\)。应用真实行二次界 \(\mathscr I(|T|^2),\mathscr I(P)\) 及 Cauchy，以上积分全为 \(M_* A^{-\delta}\)，固定 \(\delta>0\)。

记原跨份共有大素数事件为 V，共有小素数事件为 P。前稿已估 V 的整个有符号项；还须估 V 与 P 的**交集**，才可同时使用两种容斥，不能默认对 V 项任意再掩。固定跨份共同的大/小素数集合，至多各两枚。在一份 B 中将它们分配到两个分母，有限种。在指定一枚 \(v\)、一枚 \(p\) 时，同槽的组为 \(z_{vp}\overline{T_{\rm avoid(v,p)}}\)，总平方 \(\ll P_1(|T|^2+P+P_V+P_1)\)；异槽的组为
\((Z_v-z_{vp})\overline{(T_p-z_{vp})}\)，总平方 \(\ll P_VP+P_1(P+P_V)+P_1^2\)。两份分配不一致用 Cauchy。若指定三枚，至少一槽固定分母，另一槽是 \(Z_v\) 或 \(T_p\) 减至多两个单项，平方和由 \(P_1(P+P_V)+P_1^2\) 支配；若指定四枚，只付 \(P_1^2\)。在各实际质因子集合上按 V、P 两类分别作有限容斥；积分继续由二次矩支付。因此
\[
    E_B=\mathcal D_{\rm disj}+\mathscr I(\Theta)
                         +O(M_*A^{-\delta}),                  \tag{3}
\]
其中 \(\mathcal D_{\rm disj}\) 是**在全部行上未掩**的跨份完全异质因子的有符号量。

对原 [行完成 §3](2026-12-16-4718-row-completion-target.md) 的补偿平均，还单独付 V、P 与交集的完整平均，而不是在完成式里加一个幅度掩码。完整单位 \((c,x)\) 上 
\(\sum P^2\le R\sum_{p,c,x}|T_p|^4\lesssim C^2(SH)^2\)，因固定 p 后降到 v 分母、#573 的 \(m=2\) 中 \((VH)^2\) 并合计两次 R；\(\sum |T|^4\) 同尺度，故混合项由 Cauchy 一样。一般的完整平均外因子 \(O(L/(NS))\) 给归一节省 \((H^2/S)/F\)。同样可将 \(\mathcal D_{\rm disj}\) 换成已做完整平均扣除和小既约行列式删项后的 \(\mathcal D_{\rm far}^{\circ}\)，但始终是**没有本文点位幅度掩码**的整体。

## 4. 已付的三块，及待证的相干大块

先用 (2) 的粗上界 \(\Theta^+\ll P|T|^2+P^2\)（如 \(Q\le P^2\)）。只分割 (3) 已单独隔离的 \(\Theta\)。

1. \(P\le SH A^{.027}\)：用 \(\Theta^+\ll SH A^{.027}(|T|^2+P)\)，真实行二次矩给归一指数 \(\le -.0283705+.027=-.0013705\)。
2. \(P^2\le R A^{-.0041}Q\)：固定 p 降分母的**全球**四次矩给
   \(\mathscr I(Q)\lesssim N^2 S^3H^2/R\)（实际行放宽，外仍除以 \(S\)）。所以这一块
   \(\mathscr I(P^2)\lesssim M_* A^{-.000111}\)，使用保守 \(2h-\sigma\le.003989\)。点值 \(|T|^2\le |B|+P+P_V\)。混合项 \(P|B|\) 用
   \[
      C\,\mathscr I(\mathbf1_{\rm block}P|B|)
           \le \tfrac14 E_B+C^2\,\mathscr I(\mathbf1_{\rm block}P^2).
   \]
   右侧是**原完整不变的** \(E_B\)，不是对点位掩码后的四次矩。\(P P_V\lesssim SH P\) 由 (3) 型真实二次矩支付。
3. 剩下若 \(|T|^2\le P/8\)：已有 \(Q/P^2<A^{.0041}/R=o(1)\)。由 (2)
   \(\Theta\le(-1/2+o(1))P^2\)，可在一侧上界里精确丢掉；此处不是用绝对小量。
4. 若 \(|T|^2\ge64 P\)，写 \(U=|T|^2\)。从 \(Q\le P^2\) 和 (2)，
   \(\Theta/U^2\le 4/64+8/64^{3/2}+6/64^2=326/4096\)。
   此时仍在高 P 区，故 \(P_V\lesssim SH\le P\)（固定小幂损失预先取小），
   \(B\ge U-P-P_V\ge31U/32\)。即 \(\Theta\le(163/1922)|B|^2<|B|^2/10\)，
   正好再吸收完整 \(E_B\) 的 \(1/10\)。这不需对这里的 Q 另证小幂。

故对某一固定小 \(\delta_0>0\)（例如先留 .00009、再取足够小幂损），
\[
 \boxed{\quad
  \tfrac{13}{20} E_B\le
     \mathcal D_{\rm far}^{\circ}+
      \mathscr I\!\left( \mathbf1_{\mathcal H}\Theta\right)
                   +O(M_*A^{-\delta_0}),
 \qquad
 \mathcal H=\{P>SH A^{.027},\ P^2>R A^{-.0041}Q,\ P/8<|T|^2<64P\}.
 \quad}                                                         \tag{4}
\]
也可在第二项取正部作为更强的充分目标。由 Cauchy，\(\mathcal H\) 中至少 \(\gtrsim R A^{-.0041}\) 枚 p 在同一个实际行位置上满足
\(|T_p|^2\gtrsim VH A^{.027}\)：小于 \(P/(C R)\) 的槽合计不到 \(P/2\)，其余槽数至少 \(P^2/(4Q)\)。这是尚待证明的同时大值与相干问题；E₂ 不能单独控制它。

一个可用的算术表示是，在同一平滑模式中对 a Poisson，扣掉自身 \(p\mid a\) **正好**扣掉 j 的 p 剩余类平均：
\[
 T_p=H\sum_j\left(\sum_{v\mid x+jc}
      \beta_{pv}\widehat\psi_{pv}
                 \!\left(\frac{H(x+jc)}{c p v}\right)\right)
             \left(1_{p\mid x+jc}-\frac1p\right).
\]
本式保留 \((pv,c)=1\)，\(v\mid a\) 的非零频率在本形态本来没有；\(j\) 的有效长 \(\asymp S/H\)，各 \(x+jc\ne0\)。可在允许的共用模式内先平滑分离 p 的尺度，使内列成为大素因子的共同除数列；不能对剩余任意 \((p,v)\) 联合权强行声称共同。普通 p 剩余类 Gram 的对角 \(O((S/H)/R)\)、非对角 \(O(1)\) 仅给原逐点预算，不能据其宣称 \(\mathcal H\) 稀小。式 (4) 不依赖这个备选表示。

