# 顶部单位 β 纵轴：内除数从 .284 推至 .2972

这是 [原同权 Ramanujan 展开](2026-12-16-first-box-inverse-row-unit-y-ramanujan-divisor.md)
的追加，不改原论证。只支付其中实际内除数 \(d\le A^{.2972}\)
的整个有号项；不截原 \(\beta\) 或原 \(\gamma\) 谱，不推出大 \(d\)、D8 或闭合。

## 1. 原项按约分 \(h\) 重排

原注 (1) 的 \(u\nmid x'\) 门仍在。逐项置
\[
   h=(x',d),\quad e=d/h,\quad r=bh,\quad \beta=e r,\quad
   x'=h x''\pmod{u d}.
\]
因 \((u,d)=1\)，\(x''\) 唯一模 \(u e\)，且 \((x'',ue)=1\)。
这包括 \(x'\bmod d=0\) 时 \(h=d,e=1\)，不加入 \(x''=0\)。
右列一律与原 \(u e r\) 互素，因此
\(e_{ud}(a x'\bar p)=e_{u e}(a x''\bar p)\) 恰成立，右帽不变。
左 \(f_u(b(x'\bmod u))=f_u(r(x''\bmod u))\)。
对一项固定 \(e,r\)，\(b=r/h,\ d=e h\)；若选原 \(d\) 集
\(\mathcal D\subset\mathbb N\)，唯一新系数是
\[
    M_{e,r}=\sum_{\substack{h\mid r\\eh\in\mathcal D}}\mu(r/h),
                  \qquad |M_{e,r}|\le\tau(r).                  \tag{1}
\]
一切 \(w_{u,\beta},(u,\beta)=1\) 等不依赖 \(h\)，原右排除门
\(p\nmid uer\) 亦然。故真部分和准确是
\[
 \sum_{u,e,r}w_{u,er}M_{e,r}
   \sum_{x''\bmod ue}^{*}
    f_u(r(x''\bmod u))\,Z^{(r)}(ue,x'')\,\overline{Z'^{(r)}(ue,x'')}.
                                                                  \tag{2}
\]
没有另乘 \(h,d,e\) 的比例。真 \(\alpha\) 光滑窗、共同模式、
两符号和右颜色仍按原注第 4 节处理。
这里 \(\mathcal D=\{d:d\le A^{.2972}\}\) 时，在 (2) 中
\(e\le A^{.2972}\) 自动成立。

## 2. 单位矩适用后逐壳支付

暂回补 \(p\mid r\) 的右列。固定 \(e\asymp E\)、\(u\) 和单位 \(v\)，
由 (1) 与原同权 \(f_u\)，先把全 \(r\asymp S/E\) 放在同一个
\(r\ell v=A_0\bmod u\) 整数乘积计数中；一个乘积给除数级权，
故新外权 \(\lesssim1+PS/(NE)\)，负均值用后一项。
原来 \(r\mid\beta\) 的任何额外相依位置窗没有放进本式。

右矩真在单位 \(x''\bmod ue\)，故对两对各用 Cauchy 和
[573 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md)
的 \(m=2\)。\(c''=ue\asymp NE\) 仅除数级分解，
放入矩前右表真的与 \(u,e,r\) 无关。除以 \(C^2(SH)^2\) 得
\[
  \left(\frac{E^2}{S^2}+\frac{SH}{N^2}\right)
          \left(1+\frac{PS}{NE}\right).                       \tag{3}
\]
对 \(E\le A^{.284}\) 改在正 Cauchy 每边放开 \(x''\) 到非零类，
以原 #585 得 \(E/N+PS/N^2\)。
对 \(A^{.284}\le E\le A^{.2972}\)，
\(PS/(NE)\le A^{.5625-.28995-.284}=A^{-.01145}\)。
(3) 首项 \(\le A^{2(.2972-.29989)}=A^{-.00538}\)，
后项 \(SH/N^2\le A^{-.12708}\)。
与原真实缺口 \(H^2/S\le A^{.005285}\) 对比，
保留至少 \(.000095\) 的严格余量（联合角落还略强），
所以壳、模式和除数费用统一取 \(A^\varepsilon\) 远小于余量。

**回补误差。** 如 \(p\sim S,\ p\mid r\sim S/e\)，必
\(e=O(1), r=pj,\ j=O(1)\)，且至多一枚不同的右素数整除 \(r\)。
现在固定 \(e,j\) 后 \(|M_{e,pj}|\le\tau(pj)=O(1)\)，
虽然不同 \(h\mid r\) 有些含 \(p\)、有些不含 \(p\)，
原排除门永远是 \(p\nmid er\)，不是 \(p\nmid b\) 或 \(p\nmid h\)
择一，已在 (2) 合并到唯一 \(r\) 上。
因此直接复用原注第 3 节的标记槽 Cauchy；这里的
\(x''\not\equiv0\bmod ue\) 比原要求更强，#585 一色相同。
单、双标记仍相对 \(1/N,1/(NS)\)，不依赖 \(p\) 的区间滑动。

## 3. 原有号项和真正余项的区别

以上估计对只选含 \(d\) 的掩码可以逐 \(e\) 使用，
但**不能**把 \(e\) 当成原来一个另外出现的模数。
若不截 \(d\)，在同一 \(e,r\) 上 \(\sum_{h\mid r}\mu(r/h)=1_{r=1}\)，
所以 (2) 精确回到真 \(\beta=e\) 的单位纵轴。
特别地，不能把所有关于小 \(e\) 的界额外算成独立本金；
本追加真正改进的是原**内因子 \(d\)** 从 \(A^{.284}\)
推到 \(A^{.2972}\)。大的内因子（特别是素数 \(\beta\) 的 \(d=\beta\)）
及两边都宽的目标仍未证。

## 4. 另外的原长图 \(\beta\) 壳：直接正矩

这项与 (1)–(3) 无关。仅在原长代表图顶部 \(D\asymp H S^2\)、
原真公因子 \(k\) 固定且有界后用约分的 \(\alpha_0,\beta_0\)。
保留实际 \((\alpha_0,u|\beta_0|)=1\)：
原 \(k\) 的约分给 \((\alpha_0,\beta_0)=1\)，真实左单位门给
\(u\nmid\alpha_0\)。**不必**有 \((u,\beta_0)=1\)；
本段没有在 \(u,\beta_0\) 上用 CRT，也不把同一 \(u\mid\beta_0\)
位置的另一已付费用叠加进来。
令 \(|\beta_0|\asymp B\ge1\)，
\(c=u|\beta_0|,\ |\alpha_0|\lesssim X=NSV\)，右表直接用
\(e_p(a\alpha_0\overline{u\beta_0})\)，不作实互反，负号各自处理。
\(|F_u|\ll1\)，且同一 \(c\) 至多除数级多个 \(u,\beta_0\) 分解；
可合法在非负矩上放到 \(c\ll N B,\alpha_0\ll X\) 的本原矩形
（宽尾逐壳以原实函数的快速衰减付）。没有用上述有号 \(d\) 展开。

施行行列式为 1 的各向缩放，面积 \(\mathcal V_B=N B X\)。
由 [572 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/572-projective-moments-from-local-projections.md)
及四个 \(L^4\) 根，真矩 \(\lesssim(\mathcal V_B+S^4)(SH)^2\)。
右表补无穷远零是逐素数本原分量，因 \(a\ne0\bmod p\)，
真实短帽尾先给任意负幂。
真外前因在顶壳是 \((S/L)(D^2/S^4)(L/D)=D/S^3\)，
（这里 \(k\) 有界且无额外的 \(k\)-求和损失）。除以原单位 \(N^2S^5\) 就是
\[
                   \frac{B H^2}{S^2}+\frac{H^3}{N^2}.
\]
若 \(B\le A^{.2944}\)，第一项同一角落指数
 \( .2944+2z+2q-2\le-.0005\)，次项
 \(z+3\sigma+3q-3\le-.121895\)。
有限实际盒和 \(\log\) 壳以小幂吸收，故这是**真实原 \(|\beta_0|\)
下壳的正支付**，不是 Ramanujan 内因子的另一解释；
\(|\beta_0|\asymp S\) 的全宽余项未动。

[有限检查](check_first_box_inverse_row_unit_y_ramanujan_reduced.py)核对 12,486 个有号约分类和两项的精确端点。脚本不代替解析证明。
