# 顶部真行：单位 β 纵坐标的短 Ramanujan 因子

沿 [长代表](2026-12-16-first-box-physical-inverse-row-ramanujan-long-rep.md)、
[窄 β 谱](2026-12-16-first-box-physical-inverse-row-short-beta-spectrum.md)。
本文支付**同一顶部真单位成对平方的带中心展开**中
\(d\le A^{.284}\) 的 Ramanujan 因子。\(d\) 是 \(\beta=db\)
的内除数，不是原 \(\beta\)，也不是截去一块 \(\gamma\) 谱。
大 \(d\) 仍未证。以下估计不需要增加任何 GRH 输入，不是 D8。

## 1. 同权单位矩及精确变换

取顶部 \(D\asymp HS^2,\ k\asymp1,\ X\asymp NSV\)。固定已提出的有界真 gcd \(k\)，以下 \(\alpha,\beta\) 是约去 \(k\) 的变量，真正 \((\alpha,\beta)=1\) 仍保留；不另乘与两坐标相依的筛。记
\(C=NS,\ V=S/H,\ u\asymp N\) 真素数，\(\beta\asymp S>0\)；
负 \(\beta\) 逐符号同理。保留原 \(u\nmid A_0\)，其中同一模式的
\(A_0=A\eta gn/k\bmod u\)（可随 \(u\)，但不得随 \(\beta\)）。
\(\nu_\ell\ge0\) 是同权短 \(\ell\) 的有界权，\(P_\nu=\sum_\ell\nu_\ell\ll P\)。
这些不同的 \(\ell\ne0\) 是互异单位模 \(u\)。写
\[
 R_u(v)=\sum_\ell\nu_\ell 1_{\ell v=A_0\ (u)},\quad
 \rho_u=P_\nu/(u-1),\quad f_u(v)=R_u(v)-\rho_u1_{u\nmid v}.
\]
特别是 \(f_u(0)=0,\sum_v f_u(v)=0\)；下文不使用把非零
\(t\) 的乘法主模同 \(t=0\) 分开的步骤。

各色右单表
\(T_i(c,x)=\sum_{p\sim S,(c,p)=1}\sum_{a\ne0}
  \psi_{i,p}(a/H)e_c(a x\bar p)\)。
取配对 \(Z=T_1T_2,\ Z'=T_3T_4\)，符号、共轭可吸收入每槽帽；
同一对内颜色互斥，左右两对可共用颜色。若原项指定四枚真素数全异，可对各实际素数独立四色着色并取固定槽配色的期望，乘回常数；固定着色后的四表完全分开，以下界一致。定住原共同实模式后，
系数只依赖 \(p,a\)。可取实际两种光滑帽的有限线性组合。
先在真正非负平方处选 \(\beta\) 的完整同壳上包络和整数代表，
不把额外硬 \(\alpha,\beta\) 交叉掩码带入以下有号展开。
\(w_{u,\beta}\) 是只依赖外水平、绝对值一致有界的公共权；
特别可取共同平滑 \(\beta/S\) 帽。若原有额外实际 \(\alpha\) 帽，
在非负 Cauchy 方以共同实互反模分离并以上包络代替它，
不在以下式中使右表依赖 \(u,\beta\)。
原真单位条件 \((\alpha,\beta)=1\) **保留**，它是 CRT 的
\((y,\beta)=1\)。没有在单位纵轴上假装 Fourier 正交。

考虑以下实际真单位辅助平方（可极化为混合两对）的中心量：
\[
 \mathcal W^\circ=
 \sum_{u,\beta:(u,\beta)=1}w_{u,\beta}
 \sum_{\substack{x\bmod u\beta\\(x,u\beta)=1}}
 f_u(x\bmod u)\, Z(u\beta,x)\overline{Z'(u\beta,x)}.
\]
先对 \(y=x\bmod\beta\) 的单位类做完整求和。对任意两个实际
有理标签 \(\xi,\xi'\)（分母都与 \(u\beta\) 互素），此处因子恰为
\(c_\beta(\xi-\xi')\)。外乘单位 \(\bar u\) 不改变 Ramanujan 和。
展开
\[
 c_\beta(\xi-\xi')=
    \sum_{\substack{d\mid\beta\\\xi\equiv\xi'\ (d)}}d\,\mu(\beta/d).
\]
令 \(\beta=db\)，把上一步的 \(u\) 坐标重命名为 \(bv\bmod u\)。
则其相位
\(e_u((bv)\overline{db}(\xi-\xi'))=e_u(v\bar d(\xi-\xi'))\)。
再将 \(d\,1_{\xi=\xi'\ (d)}\) **准确**写为全 \(y'\bmod d\) 的
\(e_d(y'\bar u(\xi-\xi'))\) 和。这一步换的是完整 Ramanujan 的
一个项，不是把原 \(y\) 单位门丢掉。由此真贡献等于
\[
 \sum_{u,d:(u,d)=1}\sum_{b:(b,u)=1}
 \mu(b)w_{u,db}
 \sum_{\substack{x'\bmod ud\\u\nmid x'}}
 f_u(b(x'\bmod u))\,
       Z^{(b)}(ud,x')\,\overline{Z'^{(b)}(ud,x')}.                 \tag{1}
\]
\(Z^{(b)}\) 只是额外删去 \(p\mid b\) 的右列；所有右相位及
帽已经和 \(b\) 无关。没有遗漏 \(1/d\) 或 \(1/b\)。
\((b,u)=1\) 是真外门，\(x'\bmod u=0\) 即便补上也总为零；
绝不把原 \(x=0\) 或新 \(x'=0\) 引进 (1) 的非零点矩。
原 \(u\nmid A_0\)、\(p\nmid ud\) 等其它门完整保留。
这个推导使用完整 \(\gamma\) 谱，不应用于另乘相依投影的窄谱项。

## 2. 无标记内因子：先合整数 \(b\ell\)

先将 (1) 的右表回补所有 \(p\nmid ud\)，回补误差下一节支付。
同一 \(u,d\)、单位 \(v\) 的带符号权变成
\[
 G_{u,d}(v)=\sum_{b:(u,b)=1}\mu(b)w_{u,db}
   \sum_\ell\nu_\ell
       \left(1_{b\ell v=A_0\ (u)}-\frac1{u-1}\right).
\]
存 \(d\asymp \Delta\)。\(b\ell\) 的绝对值 \(O(PS/\Delta)\)
（负 \(\ell\) 也可逐符号计），每个非零整数乘积给除数级多个 \(b,\ell\)；
单位因子锁定一个模 \(u\) 的非零类。因此
\[
 \sup_{u,v}|G_{u,d}(v)|
     \lesssim 1+\frac{PS}{N\Delta}.                             \tag{2}
\]
均值单独满足已显示的第二项。没有把 \(\mu\) 假定为同号，也不需要
用 Dirichlet GRH 估任意 \(b\) 谱。

在 (2) 后，分别对 \(Z,Z'\) 用 Cauchy。
令 \(c'=ud\asymp N\Delta\)，这种分解的重数是除数级。
真 \(u\nmid x'\) 排除全零类，之后才可在各自**非负**平方中放
到所有 \(x'\not\equiv0\bmod c'\)。
[585 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
的两表矩给，每一边同样 \(\lesssim((N\Delta)^2+N\Delta S^2)(SH)^2\)。
这里没有让帽依赖被放宽的模数或位置。故单壳相对 \(C^2(SH)^2\) 的费用
\[
 \left(\frac{\Delta^2}{S^2}+\frac{\Delta}{N}\right)
         \left(1+\frac{PS}{N\Delta}\right)
    \lesssim\frac{\Delta}{N}+\frac{PS}{N^2},\qquad \Delta\lesssim S. \tag{3}
\]
所用 \(\Delta N\ll S^2\) 是有余量的原角落 \(N<S\)。
后两项的指数分别至多 \(.284-.28995=-.00595\) 与
\(.5625-2(.28995)=-.0174\)，均为同一原角落精确判定。
\(\log\) 壳数及有界尾可取足够小幂。由于
\(H^2/S\le A^{.005285}\)，若某有号预算已按该基准付费，
(3) 的小 \(d\) 费用本身不留正缺口。然而这**不**付剩余大 \(d\)，也不是
从这个有号部分宣布完整正平方已经缩小到 (3)。

## 3. \(p\mid b\) 的有限标记误差

当 \(p\asymp S,\ b\asymp S/d,\ p\mid b\)，必 \(d=O(1)\)、
\(b=p j\) 且 \(j=O(1)\)。大 \(A\) 下 \(b\) 不可能同时含两枚不同的
右素数。固定 \(d,j\)。在 (1) 中，左右各以原单槽列删去这个 \(p\)；
展开差，只会有一边标记，或两边标记同一个 \(p\)。每对内部颜色互斥，
一个标记 \(p\) 只改一槽，另槽是固定原单表。
这也涵盖四异条件和两对间共享 \(p\)；没有把可共用的两个标记
错误地当两枚不同素数。此时可先取 \(|f_u(bv)|\ll1\)，无 \(b\) 个数损失。

记一槽固定素数列 \(t_p\)、同一对未标记槽 \(T_j\)，标记乘积
\(Z_p=t_p T_j\)。在 \(x'\ne0\bmod c'\) 上
\[
        \sum_{p\sim S}|t_p(c',x')|^2\lesssim SH.
\]
确实补零频再对短平滑帽 Poisson；
若 \(x'\) 用 \(0<x'<c'\) 代表，各整数峰的素因子锁为
\(p\mid x'-m c'\ne0\)，而 \(|m-x'/c'|\lesssim V\) 有 Schwartz 尾。
逐峰除数界给 \(\sum_p |t_p|\lesssim S+H V\lesssim S\)，
再用 \(\sup_p|t_p|\lesssim H\) 即得。即使另有单位门也只删峰。
一色 [585 式 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/585-mixed-moments-off-the-zero-class.md)
在 \(c'=ud\asymp N\) 给
\[
 \sum_{u,x',p}|Z_p|^2 \lesssim NS(SH)^2 .
\]
未标记两表在同一预算给
\(\sum_{u,x',p}|Z|^2\lesssim S(N^2+NS^2)(SH)^2\)。
一边标记以 \(p,u,x'\) 同时 Cauchy，费用
\(\lesssim NS^2(SH)^2\)，相对 \(1/N\)；
两边标记也以同一 Cauchy，费用相对 \(1/(NS)\)。
有界的 \(d,j\) 和实际多个帽/颜色模式原样合计。
这些是回补误差，不依赖小 \(b\) 的 Dirichlet \(L\) 或不合法的右权冻结。

所以 \(d\le A^{.284}\) 的**内 Ramanujan 因子**在同一次
(1) 中可整体支付；原 \(\beta\sim S\) 不变，且大 \(d\)
（尤其 \(\beta\) 是素数时的 \(d=\beta\)）仍在。
不与单独的硬小公因子窗、原 \(\gamma\) 谱投影或 D8 合并。

## 4. 有号回到实 \(\alpha\) 的共同窗

若只用上述真单位辅助平方，则前面无需实代表的有号回换。
若要在同一完整光滑模式中回换，请用**精确周期化**，不是
以「至多 \(O(V)\) 个代表」代替有号和。令 \(c=u\beta\)，
\(\theta=\alpha/(cV)\)；实际互反
\[
 e_p(a\alpha\overline{u\beta})
    =e_c(-a\alpha\bar p)\,e\bigl(\theta\,a V/p\bigr)
\]
逐槽成立。四角的共同比例 \(s=D\beta V/Q\asymp1\)，
故长代表实帽的两变量恰为 \((s\theta,s)\)。
在原共同实模提取中，把 \(Q/S^4\) 及
\(\sum_i\epsilon_i a_i V/p_i\) 在固定紧集上分别作 Fourier
分离（\(\log(Q/S^4)=\sum_i\log(p_i/S)\) 也可用）；每个槽
留下的依然是原 \(p,a\) 帽乘与 \(a/H\) 共尺度的平滑模式。
\(\theta,\beta/S,u/N\) 的余权 \(\mathscr w(\theta;u,\beta)\)
不再依赖右槽和原 \(\ell\)。其 Schwartz 半范数可由所取实模的
充分高阶衰减求和：各固定导数只产生固定多项式，按原长代表
的共同紧比例与快速尾处理。该过程不改 \(x\bmod c\) 的单位门。

对 \(a_0\bmod c\)，直接 \(\alpha=a_0+c j\) 后 Poisson：
\[
 \sum_{\alpha\equiv a_0(c)}
       \mathscr w(\alpha/(cV);u,\beta)
   = V\sum_{m\in\mathbb Z}
        e(m a_0/c)\widehat{\mathscr w}(Vm;u,\beta)
   = V\,\widehat{\mathscr w}(0;u,\beta)+O_B(V^{-B}).
\]
尾对 \(a_0\) 一致，亦可在所有原有模加总后任取固定负幂。
故共同因子 \(V\) 外提后余 \(w_{u,\beta}=\widehat{\mathscr w}(0;u,\beta)\)
正是 (1) 可含的外权；它可以有号但与右分母和分子无关。
这不适用于带锐 \(\alpha\)-依赖额外门的任意模式。
\(u\mid\beta\) 则明确不在全文式内，仍按长代表图中已分开的
薄 \(\beta\) 支支付；未把 \(u\) 和 \(\beta\) 的非互素 CRT 当单位情形。

[有限精确检查](check_first_box_inverse_row_unit_y_ramanujan_divisor.py)核对 1,275 个 CRT、单位纵轴及带号 Ramanujan 恒等式，600 个单标记排除和精确端点；不以有限检查代替解析估计。
