# 第一盒：删近频率带而不合并两条频率

基准 `1692168`；沿用 [534](../codex/534-the-unique-short-direction-in-the-first-box.md) 的第一盒闭框、[554](../codex/554-completing-every-solution-of-the-congruence.md) 的共同表和 [逐对选倍 §6](2026-12-16-first-box-pair-dilates.md) 的好对。以下 $\lesssim$ 允许任意小幂，$C=NS$，$P F=N$，所有样本的位置数为 $\lesssim CN$。用 $x_p=g\bar d\bmod c$，$c=ur$。系数 $|b_{s,a}|\le1$ 与 $c,p$ 无关；$s\asymp S$ 为素数，$0<|a|\le H$。任何固定对数包络可吸收。

## 1. 按整数频率分列：两条频率接近时已有节省

令
$$
 T_a(c,x)=\sum_{\substack{s\asymp S\\s\nmid c}}b_{s,a}\mathrm e_c(a x\bar s),\qquad
 U_a=\frac{1}{CN S^2}\sum_{c,p}|T_a(c,A x_p)|^2 .
$$
则
$$
 \boxed{\displaystyle \sum_{0<|a|\le H} U_a^2\lesssim S^{-1},
 \qquad \sum_{0<|a|\le H} U_a\lesssim\sqrt{H/S}.}                   \tag{1}
$$
这使用 [578 §1](../codex/578-rational-differences-in-primitive-characters.md) 的**加性**单位大筛（在转到乘法特征之前），而不是将 [583](../codex/583-variable-weights-on-short-dilations.md) 标注的 $A^{.127}$ 范围直接延用于 $H$。

证明。先固定 $a=m>0$；负半同理。展开平方，同一 $s$ 的部分逐点 $O(S)$，对 $U_m$ 至多 $\lesssim1/S$，在 (1) 左式上的平方合计至多 $\lesssim H/S^2\ll1/S$。余下用任意 $\gamma_m$ 加权，交叉项频率是
$$
 v=s t,\qquad k=m(t-s),\qquad s\ne t.
$$
因 $1\le m\le H<S$, $(k,v)=1$。既约分母 $v$ 给出无序对 $\{s,t\}$，正 $m$ 时分子符号给出次序、绝对值给出 $m$。因此这批有理数不重合。用 578 的加性式取 $Q\asymp S^2,\ V\asymp S/H$；$Q^2/V\asymp S^3H\ll C^2$，因 $2z-\sigma-h\ge.12708$。$v$ 两枚素因子使 578 的除数权和 $D_2$ 都可吸收。于是任意复数 $\gamma_m$ 满足
$$
 \sum_{c,x}^*\left|\sum_m\gamma_m
       \sum_{\substack{s\ne t\\(st,c)=1}}
       b_{s,m}\overline{b_{t,m}}\,\mathrm e_c(A x m(\bar s-\bar t))\right|^2
 \lesssim C^2 S^2\sum_m|\gamma_m|^2 .
$$
星号限单位 $x$；$(A,c)=1$ 使 $A$ 不影响大筛。每 $c$ 的实际标签在单位位置单射（574 §1），故与其指示作 Cauchy，归一化得对 $U_m$ 去同素数的部分 $U_m^\circ$，
$$
 \Big|\sum_m\gamma_m U_m^\circ\Big|^2
 \lesssim \frac{CN\,C^2 S^2}{(CN S^2)^2}\sum_m|\gamma_m|^2
 =S^{-1}\sum_m|\gamma_m|^2.
$$
取对偶，并加回同素数，再在 $m$ 上作 Cauchy 得 (1)。

设 $w(c,p,q)$ 为任意模长 $\le1$ 的外权。允许每对选不同的矩阵 $\Theta_{c,p,q}(a,b)$，只要每行、每列的模长和 $\le D$；不能随 $s,t$ 另选，所以必须在完整的 $T_a,T_b$ 后配对。对每对使用 $2|T_a(c,A x_p)T_b(c,A x_q)|\le |T_a(c,A x_p)|^2+|T_b(c,A x_q)|^2$，再用每模数有 $\lesssim N$ 个标签，得到
$$
 \boxed{\displaystyle
 \frac{\big|\sum_{c,p,q}w(c,p,q)
       \sum_{a,b}\Theta_{c,p,q}(a,b)T_a(c,A x_p)\overline{T_b(c,A x_q)}\big|}
      {CN^2 S^2}\lesssim D\sqrt{H/S}.}                              \tag{2}
$$
例如可删所有 $|a-b|\le A^{.07}$，相对费用至多 $A^{-.003725+o(1)}$；也可删所有 $\gcd(|a|,|b|)\ge A^{.083}$，每行每列至多 $\lesssim H/A^{.083}$ 项，费用至多 $A^{-.00399+o(1)}$（用 $h\le.152735,\ \sigma-h\ge.14745$）。可同时删两类，且不需对外样本对另作独立性假设。这里不把剩余频率的长度降为 $A^{.07}$：删带后绝大多数 $(a,b)$ 仍在。

## 2. 在差的坐标上删任意稀疏的联合频率

在同分母层内取一组好对 $\mathfrak P_c$ 使 $\delta=x_p-x_q$ 在每个 $c$ 上单射；已排除 $p=q$。设
$$
 \nu=a\bar s,\quad \mu=b\bar t,\quad \eta=\nu-\mu,\qquad
 W_{c,\eta}(v)=\sum_{\nu-\mu=\eta}
                 b_{s,a}\overline{b_{t,b}}\,\mathrm e_c(A\nu v).
$$
模 $c$ 的 $\nu$ 唯一恢复 $(s,a)$：若 $a t-b s\equiv0\bmod c$，其绝对值小于 $c$，于是有理分数相等；$s,t$ 为素数且不整除各自的非零分子。恒等式
$$
 \mathrm e_c(A\nu x_p-A\mu x_q)
        =\mathrm e_c(A\nu\delta)\mathrm e_c(A\eta x_q)
$$
保留了两条原始频率。对每对允许用不同的掩码 $M_{c,p,q}(\eta)$，甚至看过表再选，仅要求 $\sum_\eta|M_{c,p,q}(\eta)|^2\le B$。则
$$
 \boxed{\displaystyle
 \frac{\sum_{c,(p,q)\in\mathfrak P_c}
     \left|\sum_\eta M_{c,p,q}(\eta)
                      \mathrm e_c(A\eta x_q)W_{c,\eta}(\delta)\right|}
      {CN^2 S^2}\lesssim \sqrt B\,H/\sqrt C .}                     \tag{3}
$$
先对 $\eta$ 作 Cauchy。再对所有好对作 Cauchy、由单射放大到全部 $v\bmod c$。各 $\eta$ 内对 $v$ 作 Parseval，故
$$
 \sum_{c,v,\eta}|W_{c,\eta}(v)|^2
   =\sum_c c\sum_{\substack{s,t,a,b\\(st,c)=1}}|b_{s,a}b_{t,b}|^2
   \lesssim C^2 S^2 H^2 .
$$
乘 $\sqrt{CN^2 B}$ 得 (3)。取 $B=A^{.28}$ 得相对指数至多 $-.0023825$。例如在单位差上可以删 $\eta\delta$ 落入以逐对任意选的 $y_{c,p,q}$ 为中心、半径 $\lfloor A^{.28}\rfloor$ 的小区间的项，也可删任意同规模等差数列。非单位差事先按逐对选倍原稿处理，不需要在此取逆。宽度 $B$ 是 $\ell^2$ 预算；对缓变掩码则使用其平方和，而非非零项数。

若掩码另只占某一素数 $e\in\{u,r\}$ 上的**固定** $J$ 个类（每 $c$ 可不同，但同一 $c$ 的各对须共用该支集），可更强：
$$
 \frac{\sum_{c,(p,q)\in\mathfrak P_c}
       \left|\sum_{\eta\in\mathcal J_c\bmod e}M_{c,p,q}(\eta)
             \mathrm e_c(A\eta x_q)W_{c,\eta}(\delta)\right|}{CN^2S^2}
      \lesssim J H/e_* ,                                           \tag{4}
$$
其中 $|M|\le1$，$e_*=\min_c e$. 确实，对模 $e$ 的任一非零 $\mu$，每个 $b$ 固定 $t$ 的剩余类，故 $\lesssim H(1+S/e)\asymp HS/e$ 个标签；$\mu=0$ 不会出现。于是进入给定 $\eta\bmod e$ 的频率对至多 $\lesssim S^2H^2/e$。以 $B\asymp JC/e_*$ 且 Parseval 质量乘 $J/e_*$ 回代 (3)，得 (4)。例如可逐 $c$ 删除任取 $A^{.13}$ 个模 $u$ 的差类，或 $A^{.14}$ 个模 $r$ 的差类，分别至少节省 $.007215$ 或 $.00745$。若选哪个差类的集合随样本对变，仍能用 (3)，不能沿用 (4)。

这些删带互不依赖，可将删项按固定次并集顺序分配。比如先用 (2) 剪近 $a,b$，再使用 (3)/(4)，这时掩码若逐对依赖 $(a,b)$ 而非仅依赖 $\eta$，须用容斥或固定的整数频率剪裁（在 $W$ 的系数内部剪），不能直接套 (3) 的逐对版本。取固定剪裁已足够上述例子。

## 3. 尚余目标

二次 Cauchy 后原绝对和 $\mathcal R^2$ 由 $C$ 倍的有权两点乘积控制（取外权使各 $T$ 对齐），上述删项皆对任意模长不超过一的外权成立。对同层好对，仍须在其余 $\eta$ 上得到节省，保留精确因子 $\mathrm e_c(A\eta x_q)$。未找到将该因子无损替换为只依赖 $\delta$ 的符号的办法，不能用原稿 $T(k\delta)$ 的估计代替。算术复核仅检查有限频率、Parseval、带宽和闭框指数，不复证 578 的解析输入。


另见[固定斜率与逐对掩码](2026-12-16-first-box-slanted-strips.md)。复算：同目录运行 `python3 -B check_first_box_two_frequency_strips.py`。
