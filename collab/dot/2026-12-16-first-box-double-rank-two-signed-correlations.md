# 第一盒短逆元盒：二维与四维有符号移位界

沿用 [primitive 二阶核](2026-12-16-first-box-double-rank-two-core.md)。令 $B=st$、$Q=dB$、$V=S/H$、$\mathcal Y=dV$、$X=Qg/N$、$Y=Q/R$，取 $S\le R\le A^{.303}$。逆元短投影写为 $y_1=y,\ y_2=y+d j$，$y\asymp$ 长 $\mathcal Y$ 的有符号区间、$j$ 长 $V$。在每个素数 $p$ 用归一化的局部函数
$$
 f_p(z)=p^{-1/2}\big(\operatorname{Kl}_{2,p}(z)-1/(p-1)\big)
                                     \mathbf1_{z\ne0}.
$$
在投影变量不是单位时对应项取零。$x\bmod Q$ 单位与 $d\nmid y,s\nmid y,t\nmid(y+d j)$ 等价。每枚局部的常数缩放明确为 $A\overline{(Q/p)^2}$（固定 $h,n$ 时再乘 $h n$）。因此两条右相位的参数分别为
$$
   A h n\,\overline{(dt)^2(y)}\pmod s,\qquad
   A h n\,\overline{(ds)^2(y+d j)}\pmod t,
$$
$d$ 因子为 $A h n\,\overline{(st)^2 y}\bmod d$。下文 $\lesssim$ 允许任意固定小幂。

## 1. 固定 $h,n$ 的独立二维估计

令 $J$ 为归一局部三因子在 $(y,j)$ 上乘共同平滑盒帽的带符号和，$h,n$ 都为模 $Q$ 单位。温和的 Schwartz 帽可截到 $A^\epsilon$ 倍盒，以任意精度丢尾；对有限阶导数归一损耗 $A^{O(\epsilon)}$。使用二维 van der Corput 移位
$$
             (y,j)\longmapsto (y+d\ell,j+m),\qquad
                          1\le\ell,m\le cV .
$$
$d$ 因子不动。对平均后的和 Cauchy、再按两份移位之差合并，得
$$
      |J|^2\lesssim\frac{\mathcal Y V}{V^2}
                    \sum_{|\ell|,|m|\ll V}|C_{\ell,m}|,
$$
其中 $C$ 的 $s,t$ 局部分别是平移差 $d\ell$、$d(\ell+m)$ 的相关。若一枚素数 $p$ 的平移非零，该相关在模 $p$ 的**每个**加性 Fourier 频率上均为 $O(\sqrt p)$：用 [Fouvry–Kowalski–Michel, A study in sums of products, arXiv 版 Corollary 3.3](https://arxiv.org/pdf/1405.2293)，偶秩 2，两个 $\mathrm{PGL}_2$ 变换为 $\mu/(z+c)$ 与 $\mu/(z+c+\Delta)$，$\mu$ 单位、$\Delta\ne0$，故不同且是 normal；允许任意加法扭转。rank 2 Kloosterman 实值；primitive 常数扣除改变完成和仅 $O(p^{-1/2})$。无位移时亦可用该推论处理非零 Fourier 频率，零频为 $O(p)$。不能在极点处把非单位位置补成任意大值。

一般的两个非零位移，完成 $(y,j)$ 后有效 Fourier 频率须满足
$$
   |\xi d|_t\ll A^\epsilon t/V,\qquad
       \left\|\frac{k}{s}+\frac{\xi}{t}\right\|
                        \ll A^\epsilon/\mathcal Y .
$$
此处 $|\cdot|_t$ 是居中剩余类的绝对值。平滑二维 Poisson 给外因子 $\mathcal Y V/(st)$；两局部 Fourier 系数相乘仅 $O(S)$。取 $b=\xi d\bmod t$ 与 $c=\xi s\bmod t$ 的居中代表，上式要求 $|b|\ll A^\epsilon H$、$|c|\ll A^\epsilon SH/N$、$s b\equiv d c\bmod t$，且每个 $\xi$ 只给一个 $k$。记这种 $\xi$ 数为 $K(d,s,t)$。零 $(b,c)$ 给 1，其余 $s b-d c\ne0$，因为 $d,s$ 为不同素数、$|b|<d,|c|<s$。先选 $d,s,b,c$ 后 $t$ 只有除数级选择。故
$$
       \sum_{d,s\ne t}K(d,s,t)\lesssim N S^2+S^2 H^2.
$$
这是计数界，独立于各 $\mu_p$，所以对任意单位 $h,n$ 一致；也可放掉 $A,h,n$ 的素数排除。一般相关 $\lesssim(\mathcal Y V/S)K(d,s,t)$。若恰一位移为零，除这一界外仅有 $\ll\mathcal Y V/\sqrt S$：左/右任一局部 Fourier 频率取零时，$\mathcal Y\gg S$ 强制另一频率也为零，非零平移一侧仍省平方根。两位移都零只有一个真对角，用 $\mathcal Y V$。故
$$
  \sum_{d,s\ne t}|J|
    \lesssim N S^2\,\mathcal Y V
              \left(V^{-1}+(V\sqrt S)^{-1/2}+ H/\sqrt{NS}\right).
$$
乘实际 $H^2\sqrt Q$，每个三素数块平均尺度 $\lesssim Q^{3/2}H/\sqrt{NS}$，比 $QH^2$ 省 $\sqrt S/H\le A^{-.002295+o(1)}$。再对 $h,n,g$ 和所有右对取绝对值，**完整归一费用**为 $G H S^{3/2}$，至多 $A^{.6307475+o(1)}$，不是闭合。

## 2. 一个可逐项核查的二变量完成

令 $p$ 为奇素数、$c,c'$ 单位，$\alpha,\beta,a,b$ 模 $p$ 任意。定义
$$
 C=\sum_{h,n\bmod p} f_p(c h n)\,
        \overline{f_p(c'(h+\alpha)(n+\beta))}
                      \mathrm e_p(a h+b n).
$$
则 $C\ll p$，只有以下两种允许更大上界：

* $c=c'$ 且 $a=b=0$、$\alpha\beta\ne0$，用 $O(p^{3/2})$；
* $c=c'$ 且 $a=b=\alpha=\beta=0$，用 $O(p^2)$。

证明先用未扣常数且在零处取 $\operatorname{Kl}_{2,p}(0)=-1$ 的归一核。原 $h n$ 单位掩码删去的是至多四条直线，每个受影响的乘积有一个局部零值 $O(p^{-1/2})$，故完成误差 $O(\sqrt p)$；primitive 常数扣除也只增 $O(\sqrt p)$。开两核的 $v,w$ 单位变量并完成 $h,n$。写 $z=c w-c'v$。当 $z\ne0$，完成后相位为
$$
 v-w-\frac{c c'\alpha\beta+a b\,v w-c'v(a\alpha+b\beta)}{z}.
$$
令 $w=(z+c'v)/c$。原 $v,w$ 单位限制只在每个 $z$ 删至多两个 $v$，费用 $O(p)$。若 $ab\ne0$，相位对 $v$ 为真二次，二次 Gauss 化成 $\sqrt p$ 乘关于 $z$ 的 Salié 和：相位形如 $A_0z+B_0/z+C_0$，二次特征来自 $v^2$ 系数为常数除以 $z$。该和 $O(\sqrt p)$（退化时也成立）。若 $ab=0$，$v$ 系数是
$$
                       1-c'/c+c'(a\alpha+b\beta)/z .
$$
$c\ne c'$ 时至多一个 $z$ 给主项。$c=c'$ 时若系数非零没有主项；若它为零则余下 $p$ 倍的 $\sum_{z\ne0}\mathrm e_p(-z/c-c^2\alpha\beta/z)$，$\alpha\beta=0$ 时仅 $-p$，否则为 $O(p^{3/2})$ 且必须 $a=b=0$。最后 $z=0$ 的完整 $h,n$ 和，仅当 $a=\beta c'/w,\ b=\alpha c'/w$ 可贡献；有非零位移时至多一个 $v,w$，否则 $a=b=0$ 时仍有关于 $v$ 的完整非零线性相位，除 $c=c'$ 才有 $p^2$ 量级。这证明两类退化的**确切**位置。

## 3. 四维同一相关式与完整归一费用

固定 $d,s,t,g$，分 $h\bmod g$ 的类 $\rho$。这样同时尊重 $(h,g)<L_*$（选择类）和 $\mathrm e_g(h\overline{st})$（类上为常数）。写 $h=\rho+g H_0$；$H_0$ 的窗宽 $Z=X/g\asymp st$，$n$ 的窗宽 $Y\asymp NS^2/R$。对四个变量用移位
$$
       (y,j,H_0,n)\longmapsto
                   (y+d\ell,\ j+m,\ H_0+d\alpha,\ n+d\beta)
$$
并分别取长度 $L_y,L_j\asymp V$、$L_h\asymp S$、$L_n\asymp Y/d$ 的移位盒，小绝对常数保证任两个右素数上非零移位不变成零类。实际 $h$-位移是 $g d\alpha$，不改变其模 $g$ 类。各轴移位不超过相应实窗的固定倍，$d$ 因子（含单位指示）不动。平滑衰减和 $n$ 帽跟着移位，依旧有统一的缩放导数界。

Cauchy 后固定 $y,j$，在 $H_0,n$ 上完成右两局部相关。若 $s\mid y$ 或 $s\mid y+d\ell$，该局部乘积直接为零；$t$ 的两个位点同理。其余位置的 $c,c'$ 保持单位，$s$ 上 $c=c'$ 等价于 $\ell=0$，$t$ 等价于 $\ell+m=0$。局部 $h,n$ 的位移是相应的 $\alpha,\beta$ 乘单位，第二节可直接用（$H_0$ 步长 $g$ 与 $st$ 互素）。完成模数 $st$ 在 $H_0,n$ 两轴上给因子 $ZY/B^2$，有效 Fourier 频率数 $\lesssim A^{O(\epsilon)}(1+B/Z)(1+B/Y)$。这里 $Z\asymp B$，**不可**只取 $H_0$ 加性零频；第二节对任意 Fourier 频率已覆盖。若未分 $h\bmod g$ 且相位为一个独立加法模，则 $X\asymp BG$，剔除该固定加法模后的非零 $h$ Fourier 项才可由 $X/B\asymp G$ 的快速衰减丢去。以上完成均用完整 Schwartz 权再截尾，不硬截对偶级数。

因此每个固定 $(y,j)$ 的相关普通界为 $\lesssim Z$；若
$$
  I_s=\mathbf1_{\ell=0},\qquad I_t=\mathbf1_{\ell+m=0}
$$
则至多再乘 $S^{(I_s+I_t)/2}$，除 $\alpha=\beta=0$ 时改为 $S^{I_s+I_t}$。在移位差盒上平均：右单退化两条线只占 $O(1/V)$，双退化只占 $O(1/V^2)$，$h,n$ 同时未移位占 $O(1/(L_hL_n))$。故平均因子至多
$$
 \lesssim 1+\sqrt S/V+S/V^2+
         \frac{1+S/V+S^2/V^2}{L_hL_n}\lesssim H^2/S.
$$
此处 $L_hL_n\asymp S^3/R$；包括 *四个变量都不移位* 的真对角，其归一权由最后一项的 $S^2/V^2$ 支付，未丢。对所有 $(y,j)$ 完成相关后再用四维移位 Cauchy，归一的四变量和至多
$$
   A^{O(\epsilon)}\,(\mathcal Y V ZY)\,\frac{H}{\sqrt{S Y}} .
$$
在 $R=A^{.303}$ 时这个相对指数至多 $-.29092$。还原 $g$ 个 $h$ 类、乘 $H^2\sqrt Q$ 与前因子 $NR/(gQ^2)$，固定 $d,s,t,g$ 的完整 signed 量 $\lesssim QH\sqrt{R/S}$。再逐个取绝对值计 $N G S^2$ 个标签，**全量归一为**
$$
             \boxed{\quad \lesssim G H\sqrt{RS}
                      \le A^{.4820625+o(1)}.\quad}
$$
独立 Mellin-GRH 方案合计为 $H\sqrt R\le A^{.304235+o(1)}$（少 $G\sqrt S$）。所以此四维 signed 估计对固定核确有节省，却**没有**改善全第一盒界，亦不证明右无序对的联合剩余。它保留了真实的单位/公因子约束与 $n$ 权，仅说明若再能联合平均 $g,s,t$，哪部分局部相关可省。

