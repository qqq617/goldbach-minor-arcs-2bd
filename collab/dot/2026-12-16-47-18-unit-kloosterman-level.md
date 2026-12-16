# 47.18：剩余带可同时限制两个 Kloosterman 指标为单位

接 [47.18 中间频带](2026-12-16-47-18-row-band.md) 和 [四枚互异素数及本原内频](2026-12-16-47-18-primitive-frequencies.md)。在余下 \(J_*\) 中 \(k\) 已为模 \(c=uP'V'\) 的单位。两内列 \(s,t\asymp S\) 各由两枚不同尺度的素数组成，长短尺度 \(V,R\)，\(S=VR\)。两列无公共素因子，\((a,s)=(a',t)=1\)，故 \(\kappa=at-a's\ne0\) 且 \((\kappa,st)=1\)。下面可再要求 \((\kappa,c)=1\)。仍依赖 [571](../codex/571-primitive-components-at-prime-powers.md)、[572](../codex/572-projective-moments-from-local-projections.md)、[573](../codex/573-even-moments-for-integer-denominators.md) 的书面矩，不把本篇当作整个 34 形状的估计。

## 1. CRT 投影

对一个非平凡有标签因子 \(b\mid c\)（\(b\asymp B\)），写 \(c_0=c/b\asymp C_0=C/B\)。在模 \(c\) 的 \(x\) 坐标，把 \(\kappa\equiv0\bmod b\) 写成 \(a/s=a'/t\bmod b\)。令 \(x_0=x\bar b\bmod c_0\)，定义
\[
 U_{\tau,b}(c_0,x_0)=
 \sum_{s:(s,c)=1}\ \sum_{\substack{a\equiv\tau s\bmod b\\(a,s)=1}}
               \psi_s(a/H)e_{c_0}(a x_0\bar s),\qquad
 \Xi_b=\sum_{\tau\bmod b}|U_{\tau,b}|^2 .
\]
这正是完整平方的 \(b\mid\kappa\) 投影。删去共享素数后的投影可由完整平方减、加对应的三个重合平方获得；下面各自估计。因 \(x=A\bar z\)，在 \(z\) 的单位类上，投影只依赖于 \(z_0=z\bmod c_0\)。其模 \(c\) 的 DFT 在单位 \(k\) 处有一个 \(b\) 因子的 Ramanujan 和 \(\mu(b)\)（\(c\) 平方自由），另一个因子是 \(c_0\) 上的 DFT，频率 \(k\bar b\bmod c_0\)。\(|k|\lesssim K\) 时每个基频至多出现 \(O(1+K/C_0)\) 次。

可在五个因子 \(u,P',V',uP',P'V'\) 上做容斥。另两个 \(uV',c\) 在完全互异的目标中恒不整除 \(\kappa\)，因为 \(|\kappa|\lesssim HS\ll uV'\)（用 \(\nu-\log_A R-h>.0287\)），且 \(\kappa\ne0\)。不会遇到 \(c_0=1\) 的重合项。

## 2. 完整平方的投影范数

写 \(a=bj+\tau s,\ x'=b x_0\bmod c_0\)。\(j\) 模 \(s\) 为单位。提出 \(e_{c_0}(\tau x_0)\)，再取 \(y=x'+l c_0\) 的 \(V_*=SB/H\) 个代表。互反相位的实因子 \(e((j/s)y/c_0)\) 中，\(e(-(\tau/b)y/c_0)\) 是整张表的公因子，模长为一。剩余实频率 \(j/s+\tau/b=a/(bs)\ll1/V_*\)；在 \(y/(c_0V_*)\) 的固定支集上分离，二次导数给可积 Fourier 包络。按 571 构造各 \(s\) 的本原分量，再用 572 的射影形变 \(\operatorname{diag}(\sqrt{V_*},1/\sqrt{V_*})\)、半径 \(O(C_0\sqrt{V_*})\)，并除以代表数 \(V_*\)，得到体积 \(C_0^2+S^4/V_*=C_0^2+S^3H/B\)。

- \(B\lesssim H\)：每个 \(s,\tau\) 的 \(j\) 列长 \(O(1+H/B)\)，没有模 \(s\) 回绕损失；局部 Parseval 能量 \(\lesssim H/B\)。由 572(1)，\(U_{\tau,b}\) 的四次矩至多体积乘 \((SH/B)^2\)。开平方再按 \(\tau\) 合计。
- \(B\gtrsim H\)：每个 \(s,\tau\) 只有 \(O(1)\) 个频率。记支持分母数 \(M_\tau\)，则 \(\sum_\tau M_\tau\lesssim SH\)。这里须在 572(2) 的有限投影证明里保留支持：每个分母是长短素数间的一条边；由 572(3) 的一次出现消失，能贡献的四边图不是两对重复边，就是四边形。两对重复边由两条边确定；四边形由相对边确定，故总共 \(O(M_\tau^2)\) 个有序标签。每个有限投影配对用投影的 \(L^2\) 收缩和逐函数 \(O(1)\) 界；各投影模数只含这四边的有限个素因子，其权与标签数均除数级。因此四次矩至多体积乘 \(M_\tau^2\)，同样开平方求和。

均得 \(\|\Xi_b\|_2\lesssim (C_0^2+S^3H/B)^{1/2}SH\)，其中模数和单位坐标均以计数测度求和。按 DFT Parseval、频率别名数和 \(O(B)\) 个 \(b\) 合计，相对于原 \(\sum|\widetilde B|^2\) 的尺度 \(C^3(SH)^2\)，投影平方模总量至多
\[
        B^{-2}+\frac K{CB}+\frac{S^3H}{C^2B}+\frac{K S^3H}{C^3}.
\]

## 3. 共享素数的交叉项

三类共享平方轮廓 \(\sum_p |T_p|^2,\ \sum_v |T_v|^2,\ \sum_{p,v}|T_{vp}|^2\) 在**所有非零** \(x\bmod c\) 上仍有 \(L^2\) 范数 \(\lesssim CSH\)。共享长素数与两枚都共享的逐点证明只用 \(x\ne0\)，对本原频率的数法见 [上一稿](2026-12-16-47-18-primitive-frequencies.md)。对共享短素数，固定 \(p\)，按 \(d_0=(x,c)\) 引入 \(\bar x_0\) 位置 \(x/d_0\bmod c/d_0\)（单位），并按 \(d_0\asymp D_0\) 调用 573(1)。若 \(d_0=1\) 或 \(P'\)，合计四次矩至多
\[
      (C^2/D_0+D_0 V^3H)(VH)^2\lesssim C^2(VH)^2 .
\]
其它 \(d_0<c\) 含 \(u\) 或 \(V'\)，因此 \(D_0\gg V^2/H^2\)（指数至少 .2669 对至多 .2268）；逐点 \(|T_p|\lesssim V\) 和 \(\lesssim C^2/D_0\) 个位置给同一上界。固定 \(p\) 的原表允许其本原频率排除项；按上一稿拆原平滑帽和短倍数帽，两个矩各自成立。最后用 Minkowski 合计 \(p\)。

在固定非零 \(c_0\) 单位坐标上，对共享轮廓的 \(b\)-投影就是对全部 \(b\) 个 CRT 补位取均值。Jensen 给 \(1/B\) 的平方范数因子；原 \(x\) 不会为零。每个 \(c\) 对固定标签的 \(b\) 选择只有常数个。再按同样的 DFT Parseval，归一平方范数至多 \(B^{-2}+K/(CB)\)。结合完整平方，容斥后可删去 \(\kappa\) 的全部非单位项。按上篇端点 \(K/C\le A^{-.211499+o(1)},\ B\ge A^{.059684+o(1)},\ S^3H/C^2\le A^{-.008839+o(1)}\)，最慢项仍节省至少 .068523 的平方指数；乘回该行的 \(H/\sqrt S\le A^{.001959+o(1)}\)，净节省至少 .0323。这里仅在**原来的单位中间频带 \(J_*\)**上操作，无需证明每个投影在全频非负放大下仍有小量。

因此最后的 \(W(J_*)\) 可只保留
\[
 (k,c)=1,\qquad (s,t)=1,\qquad (\kappa,cst)=1,
\]
并仍须证明这些层拼起来的带符号估计。复算 [check_primitive_row_projection.js](check_primitive_row_projection.js) 在有限域上精确核了 576 项 CRT 平均及 648 项单位频率 Ramanujan/DFT 恒等式；不覆盖书面解析矩。
