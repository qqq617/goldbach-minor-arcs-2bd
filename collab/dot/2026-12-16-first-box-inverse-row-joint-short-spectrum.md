# 顶部真单位长窗：窄 u 谱与窄 β 谱的交项

沿 [窄 u 谱](2026-12-16-first-box-inverse-row-short-u-spectrum.md)、
[窄 β 谱](2026-12-16-first-box-physical-inverse-row-short-beta-spectrum.md)、
[真单位有号周期化](2026-12-16-first-box-inverse-row-unit-y-ramanujan-divisor.md)。
只支付两种原谱截取的**准确交项**，使同一边可以作完整包含排除。
不假定已有任一估计在另一个投影后自动成立，不估两边都宽或 D8。

## 1. 两个正交 Fourier 投影

仍 \(c=u\beta,\ C=NS,\ u\asymp N\) 为原素数，
\(\beta\asymp S,\ (u,\beta)=1\)，\(x=\operatorname{CRT}_{u,\beta}(v,y)\)。
右同一对 \(Z=T_1T_2\) 的原固定共模光滑系数与 \(u,\beta\) 无关。
每个 \(c\) 任取 \(\Gamma_c\subset\mathbb F_u,\ |\Gamma_c|\le M_u\)，
每个 \(\beta\) 任取 \(\Omega_\beta\subset\mathbb Z/\beta,\ |\Omega_\beta|\le M_\beta\)。
在**完整** \(v,y\) 群定义
\[
 \begin{split}
 P_u F(v,y)&=\frac1u\sum_{\gamma\in\Gamma_c}
       e_u(v\bar\beta\,\gamma)\sum_{w\bmod u} F(w,y)e_u(-w\bar\beta\,\gamma),\\
 P_\beta F(v,y)&=\frac1\beta\sum_{\omega\in\Omega_\beta}
       e_\beta(y\bar u\,\omega)\sum_{z\bmod\beta} F(v,z)e_\beta(-z\bar u\,\omega).
 \end{split}
\]
两投影交换且分别是其完整加性空间上的正交投影。
对应实际 \(\xi=B/Q\) 的两个谱条件仍是
\(\xi\bmod u\in\Gamma_c,\xi\bmod\beta\in\Omega_\beta\)；
CRT 的单位倍率未丢。
原真因子 \(|f_u(v)|\le R_u(v)+\rho_u1_{v\ne0}\)，
\(\sum_v R_u(v)=P_\nu\ll P\)，\(\rho_u\ll\rho=P/N\)。
在真最终单位 \(v\ne0,(y,\beta)=1\) 上，
对 \(P_u P_\beta Z\) 和独立的**未经投影**右对 \(Z'\) 作正 Cauchy。
其第二因子直接是
\(\bigl(\sum_{u,\beta,v\ne0,y^*}|f_u(v)||Z'|^2\bigr)^{1/2}
 \lesssim \mathcal N^{1/2}\)，其中 \(\mathcal N=C^2(SH)^2\)，由
[573 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
和 \(R_u\ll1\)。
只在第一个已非负的联合投影平方处允许放宽 \(y\)。
若需实际 \(\alpha\) 实帽之有号回换，用原注第 4 节精确周期化；
两个掩码是固定模上的频谱截取，均保留同一 \(V\) 因子。
仍用同一个互斥四色固定真四异标签再取期望；
两幅图的有限颜色/符号拆分不改变以下统一估计。

## 2. 输入 \(v\ne0\)：窄 β 投影的自然尺度

设 \(Z_{\ne}=1_{v\ne0}Z\)。先证完全 \(v,y\) 上的
\(\sum_{u,\beta}\|P_\beta Z_{\ne}\|_2^2\lesssim\mathcal N\)，
范数均用计数测度。令 \(D_*=A^{.126}\)；
按 \(d=(y,\beta)\le D_*\) 与 \(d>D_*\) 拆输入。
对前者先用 \(P_\beta\) 的**完整**范数收缩。
实际 \((x,c)=d\)，写 \(x=d x'\)、\(c'=c/d\)，
则 \(x'\) 单位且右表精确变为 \(c'\) 逆元表。
固定 \(d\) 时，原 \(p\nmid c\) 门的额外条件 \(p\nmid d\)
只是删去若干固定右列，允许直接应用 #573。
每个 \(c'\) 只有除数级多个 \(u,\beta/d\) 分解；
固定 \(d\) 费用 \(\lesssim[(C/d)^2+S^3H](SH)^2\)。
**逐整数 \(d\)** 合计，\(\sum d^{-2}\ll1\)、
体积以外的项数至多 \(O(D_*)\)；归一为
\[
                           1+D_* SH/N^2 = O(1)+A^{-.00108}.
\]

对 \(d>D_*\)，在每个 \(\beta\) 的坏 \(y\) 集 \(Y\)
有 \(\#Y/\beta\le\sum_{d\mid\beta,\,d>D_*}1/d\lesssim
A^\varepsilon/D_*\)（包括 \(y=0\)）。精确 Hilbert–Schmidt 恒等式
\(\|P_\beta 1_Y\|_{\rm HS}^2=M_\beta^{\rm act}\#Y/\beta\)
来自每个输入点列平方和 \(M_\beta^{\rm act}/\beta\)。
故此尾用 \(M_\beta A^\varepsilon/D_*\) 乘原总输入能量。
仍 \(v\ne0\) 排除真实 \(x=0\bmod c\)，用
[585 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
到全非零类，归一 \(O(1+S/N)\)。合尾费用至多
\(A^{.115-.126+\max(\sigma-z)+\varepsilon}\le A^{-.000765+\varepsilon}\)。
这证明所需自然尺度，不在任一有号 Gram 上乱放单位。

对该输入再作 \(P_u\)：
固定 \(y,v\)，正交投影行和 Cauchy 给
\(|P_u F(v,y)|^2\le (M_u/u)\sum_w|F(w,y)|^2\)。
乘 \(R_u(v)\) 后总权至多 \(P_\nu M_u/u\)；
同权中心的 \(\rho_u\) 部分则用完整 \(P_u\) 的正收缩，
费用至多 \(\rho_u\)，不额外使用假稀疏。
故这一支的第一个联合平方 \(\lesssim M_u\rho\,\mathcal N\)。

## 3. 原输入 \(v=0\)：单零及双零核

这里 \(P_u\delta_0\) 点态 \(\le M_u/u\)，完整能量
\(M_u^{\rm act}/u\)。所以 \(R_u\) 部分权
\(P_\nu M_u^2/u^2\)，\(\rho_u\) 部分权
\(\rho_u M_u/u\)；两者严格分开，后者不大于前者量级。
若 \(y\ne0\) 输入，原 \(x\ne0\)，#585 和 \(P_\beta\) 正收缩
后相对 \(\mathcal N\) 费用至多
\((P M_u^2/N^2)(1+S/N)\le A^{-.27535+o(1)}\)。

仅对原双零 \((0,0)\)：\(P_\beta\delta_0\) 的完整能量是
\(M_\beta^{\rm act}/\beta\)。\(|Z(c,0)|^2\lesssim(SH)^4\)；
**先**合每个 \(u,\beta\) 有
\(\sum_{u,\beta} (M_\beta/\beta)(SH)^4\lesssim
N M_\beta(SH)^4\)，相对 \(\mathcal N\) 为 \(M_\beta H^2/N\)。
于是带 \(R_u\) 的费用 \(\lesssim P M_u^2 M_\beta H^2/N^3\)
及带 \(\rho_u\) 的费用 \(\lesssim P M_u M_\beta H^2/N^3\)，
指数分别至多 \(-.155265,-.171265\)。
没有把原双零直接投影后塞进 #585 伪装为原非零输入。

三输入以二范数三角、有限次 Cauchy 合回。
\(M_u\le A^{.016}, M_\beta\le A^{.115}\) 时，共面第一个
非负平方 \(\lesssim M_u\rho\,\mathcal N\)；
乘 §1 未投影另一对的因子，原交项相对 \(\mathcal N\)
为 \(\sqrt{M_u\rho}\le A^{-.00567+o(1)}\)。

## 4. 同一边的完全包含排除

精确恒等式
\[
 Z=P_u Z+P_\beta Z-P_uP_\beta Z+(I-P_u)(I-P_\beta)Z
\]
保持同一个 \(f_u\)、同一个真单位物理样本、同一个未投影 \(Z'\)。
前两个**单投影**分别用原已付的独立估计（在没有另一投影时）；
第三个由本注。故只剩这边的两谱都宽的真补集。
没有在另一对重加交集掩码，也不把任意随 \(\alpha\) 变的点掩码
塞进投影或周期化。全部 dense 余项及 D8 仍然未付。

[有限复验](check_first_box_inverse_row_joint_short_spectrum.py)独立核对 7,700 个投影/CRT 输入层及精确角点，不代替解析估计。
