# 顶部真单位长窗：等差 u 谱可与 .2972 内除数同时拆除

续 [.011 任意谱的一体化](2026-12-16-first-box-inverse-row-integrated-short-cuts.md)
及 [物理短 u 谱 .1342](2026-12-16-first-box-inverse-row-u-spectrum-gram.md)。
在同一个实际有号积、同一边右对上，若每个原 \(c=u\beta\)
的 \(\Gamma_c\subset\mathbb F_u\) 是一个等差数列
\(\{t_0+s j:0\le j<M_c\}\), \(s\ne0\bmod u,\ M_c\le A^{.1342}\)，
可连同原 \(|\Omega_\beta|\le A^{.115}\) 和短内除数 \(d\le A^{.2972}\)
完全拆除。起点、步长、长度可随 \(u,\beta\) 变。
不是把 .011 任意集合结论改成 .1342；不是 D8 或宽谱闭合。

## 1. 真约分后投影的位置

保留原共同实模式、原 \(w_{u,\beta}\)、真实
\(c=u\beta,\ (u,\beta)=1,\ u\asymp N,\beta\asymp S\)，
及 \(f_u=R_u-\rho_u1_{v\ne0}\)。
按原一体化注 (1) 开 \(d\mid\beta,\ b=\beta/d,\ x=b x'\)
并保留 \(u\nmid x'\)；再令
\(h=(x',d), e=d/h,r=bh,\beta=e r,x'=h x''\)。
则 \(x''\) 单位模 \(ue\)，\(x=r x''\bmod c\)，
原 \(v=x\bmod u=r v''\)。
给定 \((u,e,r)\) 的有号权为
\(w_{u,er}\sum_{h\mid r,\ eh\in\mathcal D}\mu(r/h)\)；
在非负 Cauchy 可界 \(\tau(r)\)。
原 \(p\nmid uer\) 门保留。

原投影按 \(\xi\bmod u\)，样本 \(x=r x''\) 不改右标签；
CRT 相位
\[
     e_u\!\left(v\,\overline{\beta}\,\xi\bmod u\right)
         = e_u\!\left(v''\,\bar e\,\xi\bmod u\right)
\]
（以及另一轴的递降）准确成立。故在 \(ue\) 模的真
\(Z'^{(r)}\) 相对平方、和被投影的同一对 \(Z^{(r)}\) 上，
是同一个 \(\Gamma_{u,e r}\) 的 \(P_u\) 作用在完整 \(v''\)；
集合实际允许依赖 \(r\)，没在有号和冻结它。
左权是 \(|f_u(r v'')|\le R_u(r v'')+\rho_u1_{v''\ne0}\)。

## 2. 按 \(E=e\) 正辅助平方配对

同一小内除数中，未投影相对平方
沿原一体化 §2 在各 \(E\) 壳有上界 \(E/N+PS/N^2\)，
或在 \(E\ge A^{.279}\) 用原单位 #573 的
\((E^2/S^2+SH/N^2)(1+PS/(N E))\)。
归一总单位 \(\mathcal N=(NS)^2(SH)^2\)。
这对取绝对有号权的辅助平方成立，不是把旧 signed 项当作它。
\(R+\rho\) 的版本也由同一个 \(r\ell\) 乘积计数和均值成立。

投影边暂回补 \(p\mid r\)，其余列完全与 \(r\) 无关。
在真非负平方用 Fourier Gram 注的光滑包含；\(r\) 是 u 单位，
它只把每个非零差频乘单位，不影响归一 Schur 界
\[
               g_*=\rho+M_u/\sqrt N\lesssim A^{-.010775+o(1)}
\]
（均值 \(\rho=P/N\) 已在内）。
先拆原投影输入 \(v''\ne0\) 与 \(v''=0\)。
第一支在 \(ue\) 的原输入是**单位**；
先 Gram，再投影范数收缩，于各 \(r\) 可取相同的该支右范数。
\(\sum_{r\asymp S/E}\tau(r)\lesssim(S/E)A^\varepsilon\)，
此处是真 \(r\) 的数目，不是误把有号投影冻结后和 \(r\ell\)。
固定 \(e,r\) 右帽仅删 \(p\mid r\) 的固定列，回补见下。
用 [573 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
或 [585 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)，
两种投影平方比率分别
\[
   g_*(E/S+S^2H/(E N^2)),\qquad
   g_*(E/S+S/N).
\]
如 \(E\le A^{.279}\)，第二界 \(\lesssim A^{-.00054+o(1)}\)，
当壳相对平方 \(\lesssim A^{-.01095+o(1)}\)；
配对后 \(\le A^{-.005745+o(1)}\)。
如 \(A^{.279}\le E\le A^{.2972}\)，第一界
\(\lesssim A^{-.013465+o(1)}\)，因为 \(E/S\le A^{-.00269}\)
且 \(S^2H/(E N^2)\le A^{-.105895}\)；
当壳相对平方 \(\lesssim A^{-.00538+o(1)}\)，
配对后 \(\le A^{-.0094225+o(1)}\)。
故最弱壳仍严格超过原缺口。除数级 \(ue\) 分解按原注不变。

若输入 \(v''=0\) 但 \(e>1\)，其 \(y''\) 仍单位，故非零 \(x''\)。
先取 \(\|P_u\delta_0\|_2^2\le M_u/u\) 再取 Gram（含 \(\rho_u\)），
#585 非零矩给比率 \(g_*(M_u/N)(1+S/N)\)，比前两支小。
回补 \(p\mid r\) 仅有 \(e=O(1),r=pj,j=O(1)\)，同一 r 至多一枚不同
右素数 p。固定 r 真条件 \(p\nmid r\) 可直接删列；等价回补差
以标记对 \(Z_p=t_p T_j\) 正平方界。
先 Gram/正收缩（单零另 \(M_u/N\)），
再以原 \(\sum_p|t_p|^2\lesssim SH\)、#585 一色付
\(\sum_{u,p,x''\ne0}|Z_p|^2\lesssim NS(SH)^2\)。
双零另在下节直接处理。无把相依 r 系数送进 #573/#585。

## 3. 真双零投影泄漏：用等差核而非点态大界

只余投影输入 \((v'',y'')=(0,0)\)，故 \(e=1\)，\(r=\beta\asymp S\)。
该输入原右表值 \(\ll(SH)^2\)，任意原排除门亦同。
在最终 \(v''\ne0\) 上，核
\[
 K_{\Gamma}(v'')=\frac1u\sum_{t\in\Gamma_{u,r}}e_u(v''\bar e\, t)
\]
的点态绝对值 \(\ll\min(M_u/u,1/|s\bar e v''|_u)\)，
截距仅单位相位，步长 \(s\bar e\) 是 u 单位（本支 \(e=1\)）。
记 \(w\) 为 \(s\bar e v''\) 的带符号最短代表。
对 \(1\le |w|\le L\)，正左权有
\[
 \sum_{\substack{v''\ne0\\1\le |s\bar e v''|_u\le L}}
                (R_u(r v'')+\rho_u)
        \lesssim A^\varepsilon (1+P L/u).
\]
确实每个真 \(\ell\) 满足
\(\ell w\equiv A_0 s\bar e\,\bar r (u)\)，
是非零整数乘积，一个预定模 u 的单位类；
两符号半区同样由整数除数计数，均值直接数 \(O(L)\)。
以 \(L\approx u/M_u\) 分割核，其余带按倍壳：
合权 \(\lesssim A^\varepsilon(\rho+M_u/u)\lesssim A^\varepsilon\rho\)
（\(M_u\ll P\)）。有效支为空则整项零。

直接与未经投影点态 \(|Z'(u,v'')|\lesssim S^2\) 配对，
因为最终 \(v''\ne0\)，按原光滑峰除数界。
聚合原 \(O(NS)\) 个 \(u,r\) 位置及 \(\tau(r)\) 小幂，
除以 \(\mathcal N\) 得
\[
           \frac{N S\cdot (SH)^2 S^2 \rho}{\mathcal N}
                          =PS/N^2\lesssim A^{-.0174}.
\]
这一步只用等差形核，不能代入任意同基数的 \(\Gamma\)。

## 4. 同侧拆除

\(\beta\)-only 以及 joint \(u,\beta\) 与小 d 相交，
原一体化 §3 的抬升 Cauchy 依旧有效；
这里替换为后来物理 Gram 的同基数 .1342 联合投影平方，
因而没有偷偷使用旧 .011 联合界。未经投影相对方仍用同一个
绝对小 d 辅助平方。
§2–3 补齐仅 u 投影的大基数等差交项。
用原同一边四项谱恒等式、及与 \(1_{d\le A^{.2972}}\) 的
精确交集展开，即可只保留该对两谱都宽且大 d 的真余项；
没有对相对另一对施加谱门。全签 bulk 仍未证。

[有限复验](check_first_box_inverse_row_integrated_ap_spectrum.py)核 19,152 个真 CRT、等差核与有向除数格点，以及精确端点；不代替解析界。
