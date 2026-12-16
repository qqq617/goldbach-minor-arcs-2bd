# 第一盒：定左差长，成对的 g、r 在短 k 窗内共同求和

依 [534](../codex/534-the-unique-short-direction-in-the-first-box.md)、[554](../codex/554-completing-every-solution-of-the-congruence.md) 和 [互反长举](2026-12-16-first-box-short-dual-lift.md) 的记号。$P F=N$、$V=S/H$、$\mathcal D=N^2S^3$，$d\asymp N$ 为不整除 $A$ 的素数，右侧两枚不同素数 $s,t\asymp S$ 也不整除 $A$。$g\asymp G\le F A^{o(1)}$、$u=d+g\ell\asymp N$，其中 $\ell$ 指原左列而非频率；$|\ell|\ll N/G$，$\ell=0$ 由 $d\nmid u$ 排除。$\lesssim$ 允许任意固定小幂。取原 $R=S$ 或实际长举 $R=A^{.303}$。

## 1. 共模与原正性；不是把各交叉项分别放宽

[517(4)](../codex/517-a-right-prime-and-the-actual-projective-sample.md) 固定原共同模式后，短帽 $\psi_s(a/H)$ 不依 $d,g,u,r$。在原有界正位置逐内项互反：
\[
 e_{ur}(Ag a\overline{ds})
 =e_{ds}(-Ag a\overline{ur}),
     e\left(\frac{A g a}{u r d s}\right).
\]
最后因子在 $u/N,r/S,d/N,g/G,s/S,a/H$ 的固定支盒用光滑 Fourier 分离，尺度系数 $AGH/(N^2S^2)\lesssim1$。各固定模式中前四变量的因子在 $s,a$ 和外（取绝对平方时可以消去或作有界外权）；只有 $s/S,a/H$ 模式入右帽。先对模式索引作带权 Cauchy，保持每块是非负整个平方，绝对可和包络及其所需帽导数只损小幂。**此后**可以保留原 $u,r$ 素数样本（不用放宽）或照 [双补全](2026-12-16-first-box-double-reciprocal-completion.md) 的同一非负放宽，$u$ 为所有正整数、$|r|\ll R$ 且 $d\nmid ur$，光滑外帽覆盖原位置。原相位不在新增的 $r$ 位置重新作分离。小 $G$ 按 554 的原样本估计先付；若要求到任意 $F A^{-\epsilon}$，也可使用原样本点态 $|T|\lesssim S$（见下）和原有限位置数 $\lesssim N^2SG/F$。绝不以已放宽的标签计数代替这一步。

展开允许的正平方。固定 $d,\ell,s,t$、$Q=dst$，置
\[
 x_{g,r}=Ag\overline{u r}\pmod Q,qquad k=a t-b s .
\]
每行 $(d,\ell,s,t)$ 的异 $s,t$ 量恰可写成 $\sum_k c_{s,t}(k) U(k)$，其中
\[
 c_{s,t}(k)=\sum_{at-bs=k}\psi_s(a/H)\overline{\psi_t(b/H)},\quad
 U(k)=\sum_{g,r} w_{d,\ell,s,t}(g,r) e_Q(-k x_{g,r}).
\]
右两帽包含上述固定新模式；$a,b$ 原来均非零且可截在 $A^\epsilon H<\min(s,t)/2$（快速衰减尾任意小）。因此 $k$ 恢复 $a,b$，$\sum|c_{s,t}|^2\lesssim H^2$、$|k|\lesssim K=S H A^{O(\epsilon)}$。权 $w$ 可依整个行，且仅要求一致有界、**不依赖 k**：原位置限制、$u$ 帽、$r$ 帽、$d\nmid ur$ 与 $(ur,st)=1$ 均放这里；频率非零要求另在 $c_{s,t}$。绝不要求任意联动的 $(g,r,k)$ 权。这一步中实际保留 $g,r$ 的复相位；最后仍对不同行取绝对值。

## 2. 短 k Poisson 的碰撞

取平滑非负 $W(k/K)\ge1$ 覆盖 $k$ 支撑。固定 $(d,\ell,s,t)$，展开 $\sum_k W(k/K)|U(k)|^2$，设 $\Delta$ 是 $x_{g,r}-x_{g',r'}$ 最小代表。Poisson 核
\[
 K\sum_{j\in\mathbb Z}\widehat W(K(j+\Delta/Q))
       \ll_D K(1+K\|\Delta/Q\|)^{-D}.
\]
按此选任意小固定 $\delta>0$，只保留 $|\Delta|\le A^\delta Q/K\ll A^\delta N V$；外标签总数和每项粗界均多项式量，故取 $D$ 足够大后尾任意小。取绝对值的是完成 $k$ 二次矩后的核，前一节的有号 $U(k)$ 已整体平方。

固定 $d,\ell,g,g',r,r'$，因为 $u\equiv g\ell\pmod d$、$d\nmid ur$，
\[
               \Delta\equiv A\bar\ell(\bar r-\bar r')\pmod d.
\]
故只有 $O(A^\delta V)$ 个整数 $\Delta$，即使 $r=r'$ 也一样。设 $u'=d+g'\ell$。此处 $\Delta$ 代表的强制整数等式为
\[
 Q\mid \mathcal L,qquad
 \mathcal L=\Delta u u' r r'-A(g u'r'-g'u r).
\]
若 $\mathcal L\ne0$，先固定上述标签及 $\Delta$，非零多项式大小整数 $\mathcal L$ 只给除数级的 $(s,t)$，并不存在再挑一份 $x$ 的自由度。合计此类
\[
              \lesssim (N^2/G) G^2 R^2 V=N^2 G R^2 V .
\]

若 $\mathcal L=0$，说明两标签的 $Ag/(u r)$、$Ag'/(u'r')$ **小数类**相同。原素数支撑中 $(A,ur u'r')=1$，于是 $\Delta$ 必为 $A$ 的倍数，而两份 $g/(ur)$ 均 $o(1)$，故 $\Delta=0$ 且两份为相同既约分数；$g$ 小于两素数、u 与 r 尺度分离，标签相同。对 $R=A^{.303}$ 的任意整数延长（包括负 $r$）用下面独立的除数计数，不把这条素数论证强加给整数。

固定 $(d,\ell,s,t)$ 及一个小数类，其既约分母（$0$ 类取 1）为 $b$。写 $|ur|=b q$，$q=(|ur|,Ag)$、$q_A=(q,A)$、$q_g=q/q_A$。逐素数指数知 $q_A\mid A$、$q_g\mid g$。因 $(u,g)=(d,g)=1$，故 $u\mid b q_A$；由除数界可选 $q_A,u$，再由 $g=(u-d)/\ell$ 唯一恢复 $g$，再选 $q_g\mid g$ 和 $r$ 符号即恢复 $r$。于是每个小数类在这一行至多除数级的标签，不依赖 $(A,ur)=1$。每行总标签 $\ll G R$，从而 $\mathcal L=0$ 有序对总量 $\lesssim (N^2S^2/G)GR=N^2 R S^2$（包括真对角）。这也包括 $ur\mid Ag$ 的小数类 0；不存在除零或擅自丢掉非单位 $A$。

综上
\[
 \boxed{\sum_{d,\ell,s\ne t}\sum_k W(k/K)|U(k)|^2
           \lesssim K N^2 R S^2
               \left(1+\frac{G R}{S H}\right).}
\]
$G R/(S H)$ 在 $R=A^{.303}$ 的指数至多 $-.12169$；用 $G\le F$，$f-h=1-2q$。与固定 $Q$ 的完整 $n$ Gram 不同，本步骤是固定 $\ell$ 的**短 k** Gram，靠共有素数 $d$ 的同余先除掉候选差值的一个 $N$。

## 3. 归一、同右素数和比较

数 $O(N^2S^2/G)$ 行，用 $\|c_{s,t}\|_2\lesssim H$ 及上式 Cauchy，异右素数物理和除以 $\mathcal D$ 至多
\[
                       \boxed{\lesssim H\sqrt{H R/(G S)}.}
\]
在 $G\ge F A^{-\epsilon_G}$ 时指数至多 $.2166425+\epsilon_G/2$（$R=A^{.303}$），原真素数 $R=S$ 时 $.215235+\epsilon_G/2$。还原同一右素数平方不影响比较：固定外坐标，若 $ur\nmid Ag$，每个右短峰的 $y_s=y_0+d j$ 只有 $\lesssim V$ 个 $j$，且 $s\mid Ag-u r(y_0+d j)\ne0$，故 $\sum_s |Z_s|\lesssim S$、$|Z_s|\lesssim H$。正规化花费 $RH/S^2$。例外 $ur\mid Ag$，固定 $d,g$ 只有除数级 $u,r$，用 $(SH)^2$ 得 $G H^2/(NS)$。两者已为固定负幂。原样本用同一多峰论证给点态 $|T|\lesssim S$，因为 $ur$ 与 $A g$ 互素。

本稿在共同模式、实际 $u,r,g$ 合计取绝对值之前保留整行符号；异右对之间依然最后 Cauchy，未得到联合右对的负指数。可估的是同一个正性长举产生的**整个物理异右和**；已有非单位和 imprimitive 删除若合法恢复到此共同模式且是独立小量，可以用三角不等式把上界传给同一 $R=.303$ 的 primitive 主余式（此处不把硬频谱掩码塞进物理 Gram）。相对前录的 $+.2991675$ 有实际数量级的改进，离目标 $A^{-\eta}$ 仍有正幂差。有限测试核对 Δ 同余、整数述词和非素数零类，不是对渐近论证的替代。

## 4. 更强版本：直接在两条短频上作 Parseval，不填满 k 窗

式 (1) 的右系数本来是 $(a,b)$ 的积，故可以直接用二元 Cauchy。取各自非负的平滑罩 $W_a(a/H_*),W_b(b/H_*)\ge1$，$H_*=H A^{O(\epsilon)}$，不将 $k$ 填到整个 $SH$ 间距。平方后同一对物理标签给出两个独立核：
\[
 e_Q(-(at-bs)(x-x'))
   =e_{ds}(-a\Delta_s)e_{dt}(b\Delta_t),\qquad
 \Delta_p=x-x'\bmod dp\text{ 的居中代表}.
\]
各核的大小为 $H_*(1+H_*\|\Delta_p/(dp)\|)^{-D}$；以多项式总界排掉任一 $|\Delta_p|> A^\delta dp/H_*$ 的尾。因此各 $|\Delta_p|\lesssim A^\delta NV$，而两个整数代表分别有同一模 $d$ 约束
\[
              \Delta_s,\Delta_t\equiv A\bar\ell(\bar r-\bar r')
                      \pmod d.
\]
给定 $d,\ell,g,g',r,r'$，只有 $\lesssim V^2$ 对 $(\Delta_s,\Delta_t)$。对 $p=s,t$ 置
\[
 \mathcal L_p=\Delta_p uu'rr'-A(gu'r'-g'ur),\qquad dp\mid\mathcal L_p .
\]
若二者均非零，由相应整数除数界分别定 $s,t$，合计 $\lesssim N^2 G R^2 V^2$。若**任一个**为零，则两物理位置的 $Ag/(ur)$ 小数类相同，直接用 §2 的逐行小数类重数：与另一坐标是否为零无关，给定行和两位置后两坐标的居中代表早已唯一。合计 $\lesssim N^2 R S^2$，包括所有重叠。故
\[
 \boxed{\displaystyle
 \sum_{d,\ell,s\ne t}\sum_{a,b}
 W_a(a/H_*)W_b(b/H_*)|U(at-bs)|^2
          \lesssim H^2 N^2R S^2(1+G R/H^2).
 }
\]
两帽系数二范数仍 $\lesssim H$；本变体不能假定在整个整数 $k$ 区间上有同一个界。乘 $O(N^2 S^2/G)$ 行的平方根，再除 $\mathcal D$，实际更强的结果为
\[
                        \boxed{\displaystyle
                 \lesssim \frac{H^2}{S}\sqrt{R/G}+\frac{H R}{S}.}
\]
在 $G\ge F A^{-\epsilon_G}$、$R=A^{.303}$，两项角点分别为 $+.1429175+\epsilon_G/2$ 和 $+.15555$；在原真素数 $R=S$ 分别为 $+.14151+\epsilon_G/2$、$+.152735$。这是同一物理完整余式的独立提高，不叠加 §3 的估计。相对 h-first 的 $+.2991675$ 更好，但仍保留正幂，且最后 Cauchy 仍未估不同右对的联合有号相关。相同对角、模式及小 $G$ 条件如 §1–3。
