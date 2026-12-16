# 47.18 原线性 W：只留远差整数峰和交叉本原

承接 [#476 §2](../codex/476-a-short-right-factor-beyond-the-old-diagonal.md) 的 **第一次正方差内的原行 W** 和[完整右成对行的整数峰核](2026-12-16-4718-integer-peak-collisions.md) §1。此处直接在 W 的二槽展开（未对 g 作 Fourier，不经条件四次矩、不经左加权 J）付款。可以精确只留差商在帽长主尺度（容许 A 的任意小固定幂差），并让每个内半素数与**对侧的实际整数峰**互素。两槽全活跃时由此得到真正互素的两次 CRT 列；未估计剩余带符号主项，不闭格。

## 1. 原目标、原补偿与整数帽

采用 47.18 的原剩余 \(\delta=(t_1,t_2)=1\) 形状。记 \(u,d\asymp N,\ u-d=lg>0,\ l\asymp L,\ 1\le g\ll F=N/L,\ r=v_0p_0\asymp S=VR,\ c=ur,\ H\asymp_{\log}LS^2/M\)。另一方向交换两份。保留原真 u、r、所有单位条件；d 可限于原真 d（也可用 #476 正平方前许可的整数上包络，仍要求 \((d,c)=1\)）。\(g<F A^\epsilon\ll R\) 而 r 两因子至少 R，\(g\ll u\)，且 \((A,c)=1\)，故
\[
 X\equiv A g\overline d\pmod c,\qquad
 X\bmod u=-A\overline l,\quad X\bmod r=Ag/(u-lg)
\]
是真实**单位** CRT 样本。外权 \(\omega(u,d,g,r)\) 在原正平方处有界至对数/可预留小幂；允许保持该权、真实支集和任意外标签子集。记原本原内频的平方（或拆帽后一个合法模式）为
\[
 \mathcal W_{\rm nat}
   =\sum_{u,d,g,r}^{\rm actual}\omega(u,d,g,r)
          |T_r(X)|^2,\quad
 T_r(X)=\sum_{\substack{s=vp\\(s,c)=1}}\beta_s
           \sum_{a\in\mathbb Z:(a,s)=1}
                \psi_{u,l,r,s}(a)\,e_c(aX\bar s).
 \tag{1}
\]
所有先已付的原额外非本原子表不纳入 (1)。用于付款的真实外总质量 \(\ll N^2 S A^\epsilon\)：固定 u,d 非零差后 g 只是一枚除数，l 由差式恢复；无 \(g=0\) 或 \(d=u\) 人工格。若用 u,l,g 枚举，也有 \(NL F S=N^2S\)，不丢真实约束。

具体与冻结原线性量的尺度关系：#476 §2 在真乘积减完整周期的 m-Poisson 以后，零 m 频率已经由该单位周期补偿去掉；接着 \(u,d,g,r\) Cauchy 给
\[
   \frac{M}{LS^2}\bigl(N^2S\,\mathcal W_{\rm nat}\bigr)^{1/2}.
\]
当 \(\mathcal W_{\rm nat}\ll N^2S^3 A^{-\delta_1}\)，这是 \(MN^2/L\cdot A^{-\delta_1/2}\)，即该正方差相对原全尺度的足够付款。更早原 \((m,l)\) Cauchy 用 \(ML\) 量级，给 \(MN A^{-\delta_1/4}\)（固定对数幂吸收），因 \(MN\asymp_{\log}A\) 足够。于是本文归一是 **\(N^2S^3\)**，不是条件能量目标 \(N^2S^4\) 或自适应 Gram 的 \(N^2S^{10}F\)。这里 W 是原补偿之后用的正平方，没有另插 \(m_u^\circ\) 或左右均值；若只比较 W 减去某完整单位平均，以下逐位置上界也适于总质量相同的单位平均补项，但这不是将付款转移至其后的 J/J_Q 掩码。

对每槽将 \(\Psi_s(\lambda)=\psi_{u,l,r,s}(s\lambda)\)，令 \(\widehat\Psi_s(t)=\int\Psi_s(\lambda)e(-t\lambda)d\lambda\)。在共帽模式即 \(\psi_{u,l,r,s}(a)=\psi(a/H)\) 乘可提出的有界因子。真实未分离帽亦直接合法：若 \(\mathcal L=lsr,\ \tau=MH/\mathcal L\)，则 #476 实权
\[
 \psi_{u,l,r,s}(a)=\tau\widehat w(aM/\mathcal L)e(Aa/(u\mathcal L))
 \quad\Longrightarrow\quad
 \widehat\Psi_s(-n/c)=\frac{H}{s}\,w((A+l n)/(uM)).
 \tag{2}
\]
符号由下式 n=X−c j 的约定固定；这不是依赖 x 另选真实相位帽。式 (2) 的实际逆帽不依赖 r，且乘上 \(H/s\) 后也不依赖 s。其支撑给 \(|n|\ll A/L\asymp_{\log} cS/H\)。使用先前共同模式时同样 \(|\widehat\Psi_s(-n/c)|\ll (H/S) A^\epsilon\) 且在 \(|n|>c(S/H)A^\epsilon\) 有任意幂尾，取尾精度先压过 47.18 的整个多项式规模展开。可直接用真 (2)，不必付新的高速模式；已有模式的原权绝对总和、半范数及尾按原分离统一处理。S、H、L 的对数差可吸入 A^\epsilon。

自身倍频的精确容斥：对 \(d_0\mid s\) 换 \(a=d_0 b,t=s/d_0\)，互反与 Poisson 给
\[
 \sum_b\Psi_s(b/t)e_c(bX\bar t)
   = t\sum_{n\equiv X\ (c),\,t\mid n}\widehat\Psi_s(-n/c).
\]
故 \(T_r(X)=\sum_{n\equiv X(c)}B(n)\)，
\[
 B(n)=\sum_{\substack{s=vp\\(s,c)=1}}\!\!
 \beta_s\widehat\Psi_s(-n/c)
 \bigl(v{\bf1}_{v\mid n}-1\bigr)\bigl(p{\bf1}_{p\mid n}-1\bigr).
 \tag{3}
\]
四项正负 \(+,-,-,+\)；未活跃的 p 或 v 的**实际因子是 −1**，不是零，不改变两边其他背景。a=0 逐 s 精确抵消。原先若将非零 v 倍频作为任意幂尾省去，补回 (3) 只加同一尾，不改变付款。本表仅用于真实已共同的内权/实际 (2)；不将新增掩码塞入旧 #573、GRH 或 g 的 Fourier。

## 2. 原两槽的近差与四个交叉排除

设 \(K=S/H\)。每位置的两个整数 \(n,n'\) 都与 \(X\bmod c\) 同余、绝非零，\(n'-n=c k\)。各 n 在统一可截区间内是多项式大小，因此每尺度的整除 n 的真素数数目只为除数级。以 (3) 每一**全打开**槽取绝对，一个固定 n 的总槽包络 \(\ll (H/S) VR A^\epsilon=HA^\epsilon\)；这也包括 \(v,p\) 不活跃的背景。每位置至多 \(KA^\epsilon\) 个 n。对任何 \(0\le D\ll K\)，有 \(|k|\le D\) 的两槽量绝对至多
\[
 N^2 S\,K(1+D)H^2 A^\epsilon
       =N^2S^3\,(1+D)K^{-1}A^\epsilon .
 \tag{4}
\]
这先付款**真正相同峰** \(k=0\) 以及近差。例取 \(D=K A^{-.01}\)，相对最多 \(A^{-.01+\epsilon}\)。

以下只余 \(k\ne0\)，先作 \(p\mid n'\)（p 为 n 槽本身内短素数）的排除。若 p 在其自身 n 不活跃，\(|p1_{p\mid n}-1|=1\) 且 p 必为 n' 的除数，故在固定 n,n'，第一槽的限制包络为 \((H/S)V A^\epsilon=H/R\cdot A^\epsilon\)，第二槽仍为 \(HA^\epsilon\)。合每位置的 \(K^2A^\epsilon\) 对，付 \(1/R\) 的相对费用。若 p 在 n 活跃，则 \(p\mid(n'-n)\) 且 \(p\nmid c\)，故 \(p\mid k\)。固定 n 后只须数除数级个 p；每个 p 对 n' 仅给 \(\ll(1+K/R)A^\epsilon\) 种而非 K 种。各剩余槽包络仍为 \(HA^\epsilon\)，故相对费用 \((R^{-1}+K^{-1})A^\epsilon\)。

对 n 槽内长 \(v\mid n'\)，未活跃给 \(1/V\)（交换上述 p,v 标签）；两边均整除者须 \(v\mid k\)，然而已去掉 k=0，且 \(0<|k|\ll KA^\epsilon<V\)，精确空。反方向 \(p'\mid n\) 与 \(v'\mid n\) 完全同理；不使用 n/n' 的权共轭后正性，只用其绝对槽包络。对四张排除作有限容斥；每个非空至少画像都被**其中一条**的全打开绝对和支配，包括同一槽同时有长短外除，及反方向同时出现的情况。四种带号背景依然在剩余目标中。这里不从带符号估计推断加掩码单调。

独立放宽角点给
\[
 \max(-\log_A K)=-.172445,\quad
 \max(-\log_A R)=-.059684,\quad
 \max(-\log_A V)=-.282824,\quad
 \max\log_A(K/V)=-.109773 .
\]
所有尺度对数及表示次数损耗只取任意预定小幂，故 (4) 与四排均对原 \(N^2S^3\) 有固定节省；例统一可留任意小于 .01 的固定节省。

## 3. 原仍开有符号项和可用的 CRT 排他性

充分估计是 (1) 的二槽打开中只留 \(|k|>KA^{-.01}\)，并留
\[
 (s,n')=(t,n)=1,\quad s=vp,\ t=v'p',\quad n'-n=ck.
\]
仍按 **\(T_r(X)\overline{T_r(X)}\)** 的原帽与权，和两槽原四项带符号背景；不换右位置、外测度或 u,l 样本。特别在两槽全部内因子都活跃（\(s\mid n,\ t\mid n'\)）的正正支，真有 \((s,t)=1,\ (k,st)=1\)：若一枚公因子或 k 的 s 因子存在，就违反其交叉本原与 \((st,c)=1\)。此支写 \(n=s b,\ n'=t b'\)，则
\[
 b=-c k\,\bar s\pmod t,\qquad b'=c k\,\bar t\pmod s
\]
皆单位（模相应独占分母）。只激活部分因子时，同结论用于**激活的子除数**；双边都不激活的某个标签不宣称是本原导子。这给后续局部 Gauss 或倒数补全一个明确的非退化 CRT 前提，不等同于估出所有活跃正正支，更不等同于付其与负背景的真正有符号和。

见[有限再参数、四类排除及角点](check_4718_native_linear_w_exclusive_peaks.py)。
