# 第一盒：primitive 二阶余式中薄单坐标谱条的削除

沿用 [双补全](2026-12-16-first-box-double-reciprocal-completion.md)、[primitive 降阶](2026-12-16-first-box-double-rank-two-core.md) 与 [高 gcd 投影](2026-12-16-first-box-double-gcd-projection-strengthened.md) 的记号。固定共同分离模式，$Q=d s t$，$s,t\asymp S$ 互异，$d\asymp N$；三素数均不整除 $A$，$g\asymp G<d,s,t$。帽系数可依 $d,g,s,t$，但不依 $h,n,u,r$，快速衰减且一致。目标量纲 $\mathcal D=N^2S^3$。此处 $\lesssim$ 允许固定小幂损失。

## 精确的局部逆变换

取素数 $p$，令 $L_p(h,n,c)=\sum_{v,w\bmod p}^* e_p(hv+nw+c/(vw))$，以及 $S_p(h,z)=\sum_v^*e_p(hv+z/v)$。当 $h,c\ne0\pmod p$ 时，
\[
 \sum_{n\bmod p}1_{n\ne0}
 \left(L_p(h,n,c)+\frac1{p-1}\right)e_p(-r n)
 =p1_{r\ne0}\left(S_p(h,c/r)-\frac1{p-1}\right).
 \tag{1}
\]
开 $w$ 后完整 $n$ 和选 $w=r$，得 $p S_p(h,c/r)$（$r=0$ 时为零）。去掉 $n=0$ 要扣 $L_p(h,0,c)=1$，加回的中心常数乘单位 Ramanujan 和，正好给 (1)。$h,n$ 对称。同一个中心常数来自三阶核对单位第三参数的均值 $-1/(p-1)$（先对第三参数求和，开着的两个单位一次和各为 $-1$）。

因此，对 $k=a t-b s$ 且 $(k,Q)=1$，$\Pi_Q^{\rm prim}$ 的单位三阶核是三个 CRT 局部 $(L_p+1/(p-1))$ 的乘积；对非单位 $k$ 核恰为零。每个局部的三系数分别按原 additive CRT 比例缩放，(1) 选中的是物理坐标的同一 CRT 残类。该投影逐 $h,n$ 与短逆元盒二阶式严格相等，故**先投影再加下面的薄条掩码**，不会混入非 primitive 分量。

## 两个分开的削条结论

1. 对每份 $d,g,s,t$，可任取至多 $B_0$ 个整数 $h$（可斟酌这些标签，不可依 $n,a,b$）；在这些 $h$ 上用 (1) 把完整整数 $n$ 求和逆 Poisson。剩余前因子 $N/(gQ)$，$r$ 只在长度 $O(R)$ 的平滑帽内，且 $(r,Q)=1$。仍要求 $(h,Q)=1$。因帽权可一起反转，未提前硬截完整求和维度；Schwartz 尾可先用任意负幂还原。
2. 或对每份 $d,g,s,t$ 取至多 $B_0$ 个整数 $n$（不得依 $h,a,b$）；用 (1) 的对称式逆转完整整数 $h$ 和，剩 $R/Q$。外相位 $e_g(h\bar{st})=e(hd/(gQ))e_Q(-hd\bar g)$ 照常给 $u=d+g\ell\asymp N$，完整局部坐标为 $v=u\bar g\bmod Q$，要求 $(u,Q)=1$；原留 $(n,Q)=1$。物理 $u$ 数为 $O(N/g)$。若还保留 $(h,g)<L_*$，先按原高 gcd 容斥分成 $m\mid g$、$m\mid h$：仍有同一局部逆变换，物理进程改为 $u\equiv d\pmod{g/m}$，额外乘 $1/m$，相抵后只多除数级因子。第 1 种情况中直接把 gcd 要求并入被选 $h$ 即可。

若同时要求两个薄条，差集上被逆向的坐标通常已不是完整和；上述一条证明不自动给任意自适应交叠/并集。每条结果只依赖自己所在坐标的基数（亦可换作该坐标权的总绝对质量）。

## 一致绝对界

逆转其中一个坐标后，固定未逆转单位坐标及物理单位坐标。截帽到 $|a|,|b|\le A^\epsilon H<d/10$，保留 $a,b\ne0$。此时 $s,t\nmid k$，两边的局部二阶核分别只依 $a,b$，点态各 $\lesssim\sqrt S$（含中心扣除，素数 Weil）。开 $d$ 局部的二阶核，两个内频和的系数平方和各 $\lesssim S H$；相位为 $e_d(\alpha a/\xi)$ 与 $e_d(\beta b/\xi)$，其中 $\alpha,\beta\ne0\pmod d$。暂补上 $d\mid k$ 以分开两和，对 $\xi^{-1}\bmod d$ Cauchy–Parseval（$a,b$ 在模 $d$ 各自互异），给统一 $\lesssim d S H$。被开的 $d$ 局部减去的中心项，上界为 $O(SH^2/d)\ll dSH$。

补上的 $d\mid k$ 必须另扣，不属于原 primitive 核：延拓公式里的二阶 d 局部此时为 $S_d(h,0)-1/(d-1)=O(1)$（或保留变量为 $n$）。每份 $s,t,a,b$ 的非零整数 $k$ 只定下除数级的 $d$；不等于零因 $s,t$ 互异且 $0<|a|,|b|<S/2$。这项归一代价至多 $B_0 R H^2/(N^2 S^2)$, 可忽略。其余用 $d S H$：不论反转哪个坐标，物理数乘剩余外因子均为 $\lesssim NR/(gQ)$。数 $O(N G S^2)$ 组外标签并各取 $B_0$ 薄条，在目标量纲上得到
\[
             \boxed{\lesssim B_0 R H/S^2.}
\]
例如 $B_0=A^{.137}$，$R=A^{.303}$ 有至少 $.00734$ 幂余，$R=A^{.3095}$ 至少 $.00084$。这只删薄谱，不估计剩下的不同右素数对交叉和。

同目录测试逐项检查素数局部逆变换（含零物理坐标）、模素数乘积的 CRT，以及薄 h/n 截取各自反转的有限模型；测试不验证任何渐近界。
