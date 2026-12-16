# 整数 r 的中心余项：共享右质因子和同 r 可付

此稿把 [真素数 r 的共享标签方法](2026-12-16-first-box-short-ell-centered-overlap.md)
转到 [整数 r 放宽](2026-12-16-first-box-integer-r-divisor-switch.md)。
这里仅支付中心平方能量的重合几何；**不同 r、全异右组的协方差仍未估**。
不把真素数外列的结论原封不动套给合数 r；下文显式记
完整混合矩增加的 \(1+S/N\)。

固定 \(u\) 真素数、\(r\asymp S\) 整数且 \((u,r)=1\)，
\(x\in\mathbb F_u^\times\)，\(y\bmod r\)。取共同平滑 \(r\) 帽，
并按原方式在完整非负短 \(\ell\) 四次矩中放宽后再展开。记
\(Z_s=Z_s(u,r,x,y)\)，在 \(s\mid r\) 或其它失去逆元时置零，
否则
\[
 Z_s=\sum_{a\ne0}\psi_s(a/H)e_u(a x\overline{rs})e_r(a y\overline{us}).
\]
\(u<s\) 自动。真右素数表共同，无依赖 \(r\) 的任意短帽。
其绝对点值 \(\sum_s|Z_s|\lesssim S,\ |Z_s|\lesssim H\) 来自非整零类
短 Poisson；因为 \(x\ne0\bmod u\)，即使 \(y=0\) 也不是全零点。

令 \(\Pi_u\) 为在 \(x\in\mathbb F_u^\times\) 扣掉完整单位均值，设
\(Q_{u,r}(x)=\omega(r/S)\sum_{y\ne0\bmod r}\mathcal E_{\mathrm{dist}}(Z_s)\)，
其中 \(\mathcal E_{\mathrm{dist}}\) 是四枚右素数互异的四次有号项。
短 \(\ell\) 帽在 \(x=-A/\ell\bmod u\) 的像权 \(M_u(x)\)，
因为 \(|\ell|\ll P\ll u\)（或固定有限正负支撑），
\(\sum_x|M_u(x)|^2\lesssim P\)（额外除数级重数也只损小幂）。
因此如下中心能量界已经足够（下面可将各个重合类直接按实际短 \(\ell\) 归一支付）
\[
 \mathcal V=\sum_{u,x}\left|\sum_r\Pi_u Q_{u,r}(x)\right|^2
                  \lesssim A^{.015}N^2 S^8 H^4 .
\]
因为乘 \(N P\) 后开平方并除 \(N^2S^4H^2\)，指数为
\(-f/2+.015/2\le-.00617\)；均值已按整数 r 主投影估。
可用全 \(y\) 替代：其 \(y=0\) 部分先在每个 u 扣均值，
模 \(u\) 函数 \(x\mapsto T_u(x/r)\) 在平滑整数 r 上各 \(r\bmod u\)
的权严格相等至 Schwartz 小误差，故不删 \(s\mid r\) 时它的
中心为任意负幂。恢复每个 r 仅删 \(O(1)\) 枚右素数，
逐点差 \(\ll H S^3\)，给归一能量 \(\lesssim H^{-2}\)。
四异表同样可对被删项固定一枚并用 \(\sum|Z_s|\lesssim S\)。

## 1. 同 r 和共享至少一枚右素数

由 \(|\mathcal E_{\mathrm{dist}}|\lesssim |T|^4+(\sum_s|Z_s|^2)^2\)
及点态 \(|T|\lesssim S,\sum_s|Z_s|^2\lesssim SH\)，对同 r 用
\(\sum_y\) 的 Cauchy，完整混合四次矩 [585(1)](../codex/585-mixed-moments-off-the-zero-class.md)
给
\[
 \sum_{u,r,x}|\Pi_u Q_{u,r}(x)|^2
    \lesssim (1+S/N)N^2 S^9 H^2.
\]
其中 \((u,r)\to c=ur\) 至多除数级多值，且 \(x\ne0\bmod u\) 确保
整 c 上非零。相对 \(N^2S^8H^4\) 是
\((1+S/N)S/H^2\)；乘短 \(\ell\) 平方根后最大指数 \(-.011045\)。

对不同 r，用真素数 r 稿的四染色/共享集合容斥。固定共享颜色集合
\(J\ne\varnothing\) 及其实际右素数 \(\mathbf s_J\)，投影收缩后相关的
绝对值由（至多两个对角/全量的和）
\[
 \sum_{u,x,\mathbf s_J}
  \left(\sum_{r,y}\left|
       \prod_{i\in J} Z_{s_i}(u,r,x,y)\prod_{i\notin J}T_i(u,r,x,y)
                   \right|\right)^2
\]
支付。若 \(|J|\ge2\)，逐共享位作 Cauchy
并用 \(\sum_s|Z_s|^2\lesssim SH\)，剩下至多两个 \(T_i\)；
[585(1)] 给 \((1+S/N) N^2 S^8H^4\)。经外平方根后最大
\((q-2z)/2\le-.00870\)。

若恰一枚共享，对固定 \(u,x,s\) 有
\(\sum_{r,y}|Z_s|\lesssim S^2\)：固定 r 后 \(r\)-局部相位
\(e(a(\theta+j/r))\)，\(j\) 在完整网格（或合法子集）上；
短帽 Poisson 对任意 \(\theta\) 的绝对合计 \(\ll r\)，
这不要求 r 素。先把 \(|Z_s|\) 放在带权 Cauchy 两边，后合计
\(\sum_s|Z_s|\lesssim S\)，余三因子一份用 \(S^2\) 点态，另两份
用 585，得到 \((1+S/N)N^2S^9 H^2\)。
每一步在固定共享条件的整个 Gram 上完成；恰好共享的情况
用有限容斥恢复，不能从无条件正平方推出任一带符号子和的上界。
覆盖的两类都优于所需 \(-.006\)。

## 2. 对方的右素数整除 r，以及非常近的 r,r′ 公因子

先固定 \(J\) 同上。若对方一枚给定颜色 \(s'_i\mid r\)，且
\(i\in J\)，则本组已由 \(s_i\nmid r\) 置零。否则在
\((u,r,\mathbf s_J,s'_i)\) 作 Cauchy，左侧是固定 r 的中心行；
每个 r 只有 \(O(1)\) 个这样尺度的素因子，
右侧固定 \(s'_i\) 后也只有 \(O(1)\) 个本尺度 r 倍数，
所以平方由共享 \(J\cup\{i\}\) 的界支付。
对 \(s_j\mid r'\) 对称；同时发生时两个平方分别固定各自的新
共享右标签，再按另一 r 求和并用
\(\sum_r|Q_r|^2\le(\sum_r|Q_r|)^2\)。这些有限交集均受同一上界，
不是把复合 r 强行当成素数。故可余下 \((r,D')=(r',D)=1\)。

**大公因子必须在同一共享/对方整除条件下处理。** 取
\(Y=S A^{-.010}\)，用精确的除数容斥
\[
 \mathbf1_{(r,r')\ge Y}
  =\sum_{m\mid r,r'}\gamma_Y(m),\qquad
 \gamma_Y(m)=\sum_{\substack{h\mid m\\h\ge Y}}\mu(m/h).
\]
故固定每个 \(m\ge Y\) 后，两侧都只在 \(r\asymp S,\ m\mid r\)
上取样，各有 \(O(S/m)\) 个位置；这一条件在两侧独立，可以与
共享颜色条件和对方整除事件一起保留。不能把全组的同 r 界直接
套给已挑出的全异右组。

实际所需是固定共享标签的**逐 r 中心平方和**。记
\[
 \mathscr E_{J;m} =
    \sum_{u,r:\,m\mid r}\sum_{x,\mathbf s_J}
            |\Pi_u Q_{u,r,\mathbf s_J}(x)|^2,\qquad
 \mathscr E_J=\mathscr E_{J;1}.
\]
空 \(J\) 的 \(\mathscr E_{\varnothing}\) 由 §1 同 r 界。
若 \(|J|\ge2\)，在固定 r 的 \(y\) 上 Cauchy，只付 \(O(S)\)
（不是全 \((r,y)\) 的 \(S^2\)）；然后按 §1 求共享
\(\sum |Z_s|^2\) 及剩下两个颜色的混合矩，给
\(\mathscr E_J\lesssim(1+S/N)N^2S^7H^4\)。
若 \(|J|=1\)，固定 \(u,r,x,s\) 的
\(\sum_y|Z_s|\lesssim S\)，因此按 §1 的带权 Cauchy 只付 \(S\)
（不是全部 r 上的 \(S^2\)），再求共享 s，余三色一项点态，
两项混合矩，给 \(\mathscr E_J\lesssim(1+S/N)N^2S^8H^2\)。
任意 \(J\) 上均 \(\mathscr E_J\lesssim(1+S/N)N^2S^9H^2\)。

固定 \(m,J\)，无对方整除条件时，按 \(r\) Cauchy 给
\(O((S/m)\mathscr E_{J;m})\)，去同 r 对角不放大这一量纲。
另指定某色 \(s'_i\mid r\) 时，若 \(i\in J\) 项为零；
否则按 \((u,x,r,\mathbf s_J,s'_i)\) Cauchy。左侧平方和
\(\lesssim\mathscr E_{J;m}\)（每个 r 只给 \(O(1)\) 个尺度 \(s'_i\)）；
右侧先按 \(r':m\mid r'\) Cauchy，再对固定 \(s'_i\) 数 \(O(1)\)
个 r 倍数，至多 \((S/m)\mathscr E_{J\cup\{i\};m}\)。
同时指定两侧对方质因子时，两个平方各自固定一个额外共享标签；
被该质数整除的另一 r 仍只有 \(O(1)\) 个，故可用两份
\(\mathscr E_{J\cup\{i\};m}\) 型界（再多付 \(S/m\) 也无妨）。
交换两侧完全相同。这里所有条件都是先固定在完整组上，
再用共享集合与对方质因子的有限容斥恢复所需精确掩码。

最后对固定 \(m\) 的上界乘 \(|\gamma_Y(m)|\le\tau(m)\)，
在逐 r 能量上合计：\(\sum_{m\mid r}|\gamma_Y(m)|\lesssim A^\epsilon\)，
且 \(S/m\le S/Y\)。所得交集的总能量不超过同 r 基本界乘
\(A^{.010+o(1)}\)。经短 \(\ell\) Cauchy 的指数
\(\le-.006045\)，有很小但严格的余量。
这只删去极大公因子；**不能删掉一般合数配对**。

## 3. 残余范围

现在保留 \(r\ne r'\)；两侧共八枚右素数互异；
\((r,D')=(r',D)=1\)；\((r,r')<S A^{-.010}\)。
在 \(y\ne0\) 的定义下每侧的精确局部权
\(r1_{r\mid n}-1\) 和完整左中心的常数减项都须保留；
若采用完整 y，上述零轴投影已付，可先统一改成
\(r1_{r\mid n}\)，但不可逐个交叉择优。这个**复合 r 的全异协方差**
还未估到 \(A^{.015}N^2S^8H^4\)；没有把此前真素数十一异
素数条件当作本余项。

[有限复验](check_first_box_integer_r_centered_overlap.py)核对完整复合网格、带符号最大公因数分解和指数。
