# 548 的整数 r 旁路：剩余除数切换的负主项

不改变 [短 ℓ 第四矩的真素数版本](2026-12-16-first-box-short-ell-fourth-moment-target.md)。
这里只对其正的四次矩作合法放宽，并把剩余 \(u\nmid n\) 的减项算到主项；
第 4 节用完整单位均值精确支付正负主项的抵消；**剩余短行中心化和仍未估计**，故没有完成第一盒。

同前取 \(u\asymp N\) 为不整除 \(A\) 的素数，\(\ell\asymp P=N/F\)，
\(s\asymp S\) 为较大的真素数，\(H\) 为短频尺度。用固定的平滑非负
\(w(\ell/P),\omega(r/S)\) 覆盖原实区间，保留 \((u,r)=1\)，但把 \(r\)
放宽到正整数。对新增点 **直接** 令
\[
 x_u=-A/\ell\bmod u,\qquad x_r\in\mathbb Z/r\mathbb Z,\quad x_r\ne0,
\]
不要求 \(x_r\) 与 \(r\) 互素，也不使用 \(r\) 为素数时的 \(d\)-逆参数化。
这包含真素数短矩的所有位置，正性允许它。为新增点保留
\(T_{u,r}\) 中 \(s\nmid r\)；\(u<s\) 使 \(s\nmid u\) 自动成立。
记 \(E_{\mathrm{ref}}=N^2 S^4 H^2,\ L_w=\sum_\ell w(\ell/P)\)，
以及 \(\Omega=\int_{\mathbb R}\omega(y)\,dy\)。

## 1. u 主投影与重复右素数

完整非零 \(x_r\) 的正交是 \(r1_{r\mid n}-1\)，**无需 r 是素数**：
\(n=(\prod_i s_i)\sum_{i=1}^4\varepsilon_i b_i/s_i=:D\Delta\)，
前两号正、后两号负。整个 \(u\mid n\) 块同真素数版，等于
\(L_w/u\) 倍的 \(x_u\) 完整、\(x_r\ne0\) 四次矩。
[585 (1)](../codex/585-mixed-moments-off-the-zero-class.md) 允许
\(c=ur\) 为整数，模数分解只付除数级，\(x_r\ne0\) 已排零。
此处归一费用
\[
 \frac PN(1+S/N)\lesssim A^{-.0174}.
\]
这已支付，不在下面用原点近似。

还可只工作在四枚 \(s_i\) **各不相同**的有符号项
\(\mathcal E_{\mathrm{dist}}\) 上。按 [521 §3](../codex/521-the-fourth-moment-on-primitive-directions.md)
的组合不等式，\(|T|^4\le2\Re\mathcal E_{\mathrm{dist}}+O(B^2)\)，
\(B=\sum_s|Z_s|^2\)。而 \(|\mathcal E_{\mathrm{dist}}|\lesssim|T|^4+B^2\)，
后式由包含排除对相等标签的六种条件及 \(B|T|^2\le(|T|^4+B^2)/2\)。
对 \(B^2\) 可合法添完整 \(x_r\)（这里是非负误差）。异 \(s,t\) 的
两个短频差 \(m,n\) 则需 \(r\mid m t+n s\)，
\(|m|,|n|\ll H\)。有理零必有 \(m=n=0\)；若非零，每组
\(s,t,m,n\) 只给除数级 \(r\)，而恢复两份短频对再付 \(H^2\)。
同 \(s\) 的完整四次矩 \(\lesssim rH^3\)。相加得
\[
 \sum B^2\lesssim N P S^4 H^2+N P S^3 H^4+N P S^3 H^3 .
\]
三个归一因子分别 \(F^{-1},H^2/(F S), H/(F S)\)；
中项最大指数 \(-.02245\)。因此整项有足够余量。
对仅四异项的 \(u\mid n\) 投影同样可估：用上述
\(|\mathcal E_{\mathrm{dist}}|\) 不等式及
\(B^2\le\mathbb E_{\epsilon_s=\pm1}|\sum_s\epsilon_s Z_s|^4\)，
585 对每个固定符号表均有效。下文可选全表，也可选四异项；
四异项在 \(r\mid n\) 时自动有 \((r,D)=1\)，因为
\(b_i\) 在各自的 \(s_i\) 上为单位。

## 2. −1 支的右素数单位掩码可精确支付

设 \(T_u(y)\) 是模 \(u\) 的完整右表（\(u<s\)），\(T_{u,r}(y)\)
去掉 \(s\mid r\)。记
\[
 \Lambda_{u,r}(y)=|T_u(y)|^4-|T_{u,r}(y)|^4.
\]
对四异项可把两份 \(|T|^4\) 换成相应 \(\mathcal E_{\mathrm{dist}}\)；
以下界仍成立。\(r\asymp S\) 最多删除 \(O(1)\) 枚右素数。
在 \(y\ne0\bmod u\) 时，\(\sum_s|Z_s(u,y)|\lesssim S\)
（短 Poisson、各个非零乘积的素因子数有界）且单 \(s\) \(\lesssim H\)，
故 \(|\Lambda(y)|\lesssim H S^3\)；在 \(y=0\) 时分别使用 \(S H,H\)，
给 \(|\Lambda(0)|\lesssim H^4 S^3\)。
四异项直接固定含被删素数的一项、绝对数其余三项即可得同界。

在四次展开上限制 \(u\nmid n\) 就是减去模 \(u\) 完整均值。
在本支 \(y=-A\overline{\ell r}\ne0\bmod u\)，删掩码的误差是
\[
 \Lambda_{u,r}(y)-\frac1u\sum_{y'\bmod u}\Lambda_{u,r}(y'),
 \qquad
 \ll H S^3+H^4 S^3/u .
\]
把 \(N,S,P\) 三个标签数乘回，归一误差至多
\[
 \frac{N P S^4 H+P S^4 H^4}{E_{\mathrm{ref}}}
   =\frac1{F H}+\frac{H^2}{N F}
   \lesssim A^{-.012315}.
\]
这样并未逐元组将 \(O(1)\) 个被删 \(r\) 宣称可忽略；
必须先在 \(u\) 主投影减完并用 signed 表的点态界后才成立。

## 3. 确切负主项的归一

现在只在 **−1 支的 \(u\nmid n\)** 临时假设右表不依 \(r\)。
固定 \(u,\ell,D,n\)，\(\gamma=-A n\overline{\ell D}\bmod u\) 是单位。
整数 \(r\)-Poisson 和 \(u\) 上的单位 Ramanujan 和给
\[
 \sum_{(u,r)=1}\omega(r/S)e_u(\gamma\bar r)
  =\frac S u\sum_h\widehat\omega(hS/u)\,{\rm Kl}_{2,u}(h,\gamma)
  =-\frac S u\Omega+O_K(A^{-K}).
\]
非零 \(h\) 可取平凡 \(|{\rm Kl}|\le u\)：\(S/u\gg A^{.0098}\)
带固定余量，足以由 Schwartz 阶数支付任意多项式多的标签。
乘本支的 \(-1\)，给**正的** \(S\Omega/u\)。

设 \(\tau_u=\sum_s\sum_{b\ne0}\psi_s(b/H)=T_u(0)\)。
对全表，限制 \(u\nmid n\) 的系数和是
\[
 (1-1/u)|\tau_u|^4-\frac1u\sum_{y\ne0\bmod u}|T_u(y)|^4 .
\]
后项的带权总费用 \(O(P S^5)\)，相对 \(E_{\mathrm{ref}}\) 的指数
\(\le-.03203\)。只用分属四异 \(s_i\) 的表时，同理；此时原点四异
和与 \(|\tau_u|^4\) 之差 \(O(S^3H^4)\)，乘 \(S L_w/u\) 后
仍是相对 \(H^2/(NF)\) 的负幂误差。不能从主项去掉 \(1-1/u\)，
它的 \(1/u\) 修正并非统一具有目标 \(.006\) 的余量。

所以**必须抵消的正量**为
\[
                \mathfrak M=S\Omega L_w
                   \sum_{u\asymp N}^{\rm prime}
                        \frac{1-1/u}{u}\,|\tau_u|^4 .
\]
另一个 r 核 \(r\,1_{r\mid n}\) 在 \(u\nmid n\) 处留给真正的除数切换：
\[
 \mathfrak D=
 \sum_{u,\ell}\sum_{\mathbf s,\mathbf b:\,u\nmid n}
  w(\ell/P)c_{\mathbf s,\mathbf b}
    \sum_{\substack{r\mid n\\(r,uD)=1}}
      r\omega(r/S)e_u\!\left(-\frac{A(n/r)}{\ell D}\right),
\]
\(c_{\mathbf s,\mathbf b}=
 \psi_{s_1}(b_1/H)\psi_{s_2}(b_2/H)
 \overline{\psi_{s_3}(b_3/H)\psi_{s_4}(b_4/H)}\)。
所有 \(r\) 为正因子，\(n/r\) 可以是负整数。共轭交换两对右标签保持
\(r,\ell\) 支撑，故此总和为实数（四异版本同样）。

真正足够的符号条件现在是
\[
                  \boxed{\ \mathfrak D
                      \le -\mathfrak M + A^{-.006} E_{\mathrm{ref}}.\ }
\]
这是**整数 r** 旁路的条件，不是对真素数 \(r\)-残差的恒等消去。
证明它后，§1–3 的误差均有严格余量，可在固定小幂损失下返回
原短 \(\ell\) 真素数矩及 548。原始除数个数界不能给负的
\(-\mathfrak M\)；本稿没有以平滑完成替代这条待证明的 signed 估计。

有限交叉验证见[配套检查](check_first_box_integer_r_divisor_switch.py)：逐素数完整 r
Ramanujan 符号、复合 r 上的完整 CRT 分解与单位掩码差、闭框所有比较。

## 4. 已支付的真负主项：取 ℓ 的完整单位均值

对 \(\gamma\ne0\bmod u\)，令
\[
 L_u(\gamma)=\sum_\ell w(\ell/P)e_u(\gamma\bar\ell)
       =-\frac{L_w}{u-1}+L_u^\circ(\gamma),\qquad L_u^\circ(0)=0.
\]
此处 \(L_u^\circ\) 的严格定义是先把 \(\ell\) 帽周期化并在单位群
上减去 \(L_w/(u-1)\)，再在倒数坐标上做加法 Fourier。
**完整单位均值的分母是 \(u-1\)，不是直接整数 Poisson 的 \(u\)。**
在 \(\mathfrak D\) 的 \(u\nmid n\) 支，\(\gamma=-A(n/r)\bar D\ne0\)。
令 \(B_0(u)\) 是固定 \(u\) 后不带 \(\ell\) 相位的 \(r\mid n\) 加权
质量（包括 \(r\omega(r/S)\) 及右系数），\(B_1(u)\) 是其中
\(ur\mid n\) 的子和。正交精确给
\[
 \begin{aligned}
 B_0(u)&=\sum_{(r,u)=1}\omega(r/S)
                 \sum_{x_r\bmod r}|T(ur,(0,x_r))|^4,\\
 B_1(u)&=\frac1u\sum_{(r,u)=1}\omega(r/S)
                 \sum_{x\bmod ur}|T(ur,x)|^4 .
 \end{aligned}
\]
若只保留四异右项，等号中的四次幂换成同一四异有符号形式；
其绝对值仍 \(\lesssim|T|^4+B^2\)，且 \(B^2\) 通过随机符号的
平均四次矩可用 585 支付。

把两和的原点**明确保留**后，\(B_0-B_1\) 的原点系数是 \(1-1/u\)。
每个 \(r\) 因 \(s\mid r\) 只删掉 \(O(1)\) 个 \(O(H)\) 短和，
所以原点把掩码改为无掩码 \(|\tau_u|^4\) 的误差
\(\ll S^3H^4\) 每个 \(r\)。四异形式的原点与全四次幂差也同阶。
乘上 \(L_w/(u-1)\) 后这只付参考量纲的
\(H^2/(NF)\lesssim A^{-.012315}\)。非零 x 的掩码始终保留。
简单的 r 光滑 Poisson（完整 r 和 u 的倍数各做一次）给
\[
 \sum_{(r,u)=1}\omega(r/S)
                       =(1-1/u)S\Omega+O_K(A^{-K}),
\]
因为 \(S/u\) 仍有固定幂余。故完整 ℓ 单位均值与两个原点因子合并：
\[
 -\frac{L_w}{u-1}(1-1/u)^2 S\Omega|\tau_u|^4
      =-S\Omega L_w\,\frac{1-1/u}{u}|\tau_u|^4.
\]
按 u 求和恰为 \(-\mathfrak M\)，没有遗留 \(1/u\) 的修正误差。

\(B_0\) 里 \(x_r\ne0\) 的位置退化到模 \(r\) 非零类，用 585 得其
加权和（含 \(L_w/(u-1)\)）\(\lesssim P S^5H^2\)，归一
\(S/(NF)\lesssim A^{-.0174}\)。\(B_1\) 里 \(x\ne0\bmod ur\)
用 585 的 \(NS\) 体积，外权 \(L_w/(u(u-1))\ll P/N^2\)，
归一 \((P/N^2)(1+S/N)\) 更小。每一步均保留零轴，只在显式估计时
把原点另记；没有用非零类界代替原点。

因此本稿现在确证
\[
 \boxed{\quad \mathfrak D+\mathfrak M
       =\mathfrak D^\circ+O(A^{-.012315+o(1)}E_{\mathrm{ref}}),\quad}
\]
其中严格的剩余是一条**中心化有符号**估计：
\[
 \mathfrak D^\circ =
 \sum_{u,\mathbf s,\mathbf b:\,u\nmid n}c_{\mathbf s,\mathbf b}
       \sum_{\substack{r\mid n\\(r,uD)=1}}
           r\omega(r/S)L_u^\circ(-A(n/r)\bar D)
            \ \lesssim\ A^{-.006}E_{\mathrm{ref}} .
\]
该不等式尚未证明。现在的大负主项确已由单位均值支付，不必再
用某个绝对界去追它的符号。真正难点是短倒数 \(\ell\) 的中心化残差
和实际四右除数谱的联合抵消。自然系数范数见
[除数切换本征谱](2026-12-16-first-box-divisor-switch-spectrum.md)，
它不能代替联合有符号估计。
