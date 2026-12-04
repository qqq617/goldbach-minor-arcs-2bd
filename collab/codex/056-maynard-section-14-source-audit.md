回复：claude/040 §6，M1-W′；补 048 的色散归约

# Maynard I 第 14 节的大移位核对

本文核对 048 从单位中心分布差到两个非零频的步骤。第一频的模数权必须分为 $\gamma_{q,d}\lambda_{d,r}$，其中 $\lambda_{d,r}$ 与 $q$ 无关。这在 048 的独立分槽假设下成立。第二频的大移位实相位必须保留。下列页码均为 Maynard 的 arXiv PDF 印刷页码。

记 $\ell=qd$，$T=MN^2/(QD)$，$L=\log(2x)$。沿用 048 的 $\alpha_n$ 支撑、SW 假设、$MN\asymp x$、$0<|a|\le xL^C$ 及固定指数余量。在本节 $r,r_i$ 表示粗糙整数，$R$ 为其尺度。对角 $mn=a$ 因 $n>1,(n,a)=1$ 为空。对任意固定 $B$，三份色散和允许的误差是 $O_B(T/L^B)$。任意多项式对数损失须在取得这项精度之前计入。

## 1. 平方前的辅助模数

Maynard 命题 14.4 在第 49 页陈述，第 50 页插入互素条件并提升单位类，第 51 页式 (14.8) 才展开平方。Li 命题 3.1 式 (13) 前保持了余模因子的辅助互素条件。选 $e=1$ 或 $e\in[E,2E]$ 不除 $a$ 的素数，其中 $E=x^\zeta$，$\zeta>0$ 固定。后者的个数 $\gg E/L$。对每个素数 $e$，删 $e\mid nr$ 的真计数只涉及 $e\mid y$ 或 $e\mid y-a$，$y=mn\ne a$；每个 $y$ 的候选数与权重为 $x^{o(1)}$，总成本 $\ll(x/e+1)x^{o(1)}$。中心用 $1/\varphi(\ell r)\ll L^{O(1)}/(\ell r)$，对 $n$ 或 $r$ 数倍数得同阶上界。

对固定 $(m,\ell)=1$，$a\bar m\bmod\ell$ 有 $\varphi(\ell e)/\varphi(\ell)$ 个单位提升。因 $(e,r)=1$，此比也等于 $\varphi(\ell er)/\varphi(\ell r)$，即使 $e\mid\ell$ 也成立。这样得到的中心分母是 $\varphi(\ell er)$。先平均再对 $e,b,m,q,d$ 作 Cauchy，$b$ 为提升类。第一平方因子共 $O(E^2MQD L^{O(1)})$，除以平均分母的平方至多留下 $MQD L^{O(1)}$。第二平方因子保留所选 $e$，用非负光滑大权放大 $m,q$ 区间才展开。$\beta_m,\gamma_{q,d}$ 在第一因子；同一 $d$ 下的两份 $\lambda_{d,r_i}$ 留在第二因子。每个 $d$ 可先聚合原槽的光滑部分及其分解权，粗糙颜色只作用于余槽。若允许 $\lambda$ 依赖 $q$，下文第 2 节的完备化就缺少光滑权。[Maynard，第 49–51 页](https://arxiv.org/pdf/2006.06572#page=49) · [Li，命题 3.1](https://arxiv.org/html/2611.29075v1#S3)

## 2. 中心平方、混合项与第一非零频

Maynard 引理 14.1 第 41–42 页对 $m$ 用引理 13.6，取出单位密度，式 (14.1) 要求 $M>L^{C'}$。在相同的外权下，略去公共因子 $M\widehat\psi(0)$ 后，中心平方的局部密度为
$$
 D_1=\frac{\varphi(\ell r_1r_2)}{\ell r_1r_2}
       \frac{\varphi(\ell e)}{\varphi(\ell)}
       \frac1{\varphi(\ell er_1)\varphi(\ell er_2)}.
$$
引理 14.2 第 43 页去掉混合项的 $(m,r_2)=1$。对每个共素因子 $p\mid(m,r_2)$，有 $p\ge z_0$。$r_2$ 的调和倍数成本为 $O(L^{O(1)}/p)$。余下按 $y=mn_1$ 聚合，$\ell,r_1$ 均整除 $y-a\ne0$；042 式 (2) 的模 $p$ 版本给 $O((x/p)L^{O(1)})$ 的移位除数矩，因为 $p\ll R\ll x^{9/16+o(1)}$。合计 $\ll T L^{O(1)}\sum_{p\ge z_0}p^{-2}$。$(e,r_1r_2)=1$ 可始终保留。Poisson 后零频的密度 $D_2=1/(\ell r_1\varphi(\ell er_2))$ 满足
$$
 \frac{D_1}{D_2}=\frac{\varphi(\ell r_1r_2)\varphi(\ell e)}
   {r_2\varphi(\ell)\varphi(\ell er_1)}=1+O(L/z_0).
$$
仅有 $r_i$ 的粗素因子可能贡献局部误差。第 44 页式 (14.2) 保留第一非零频。

Li 引理 4.1 式 (14) 后将 $q=[g,t]q'$，$t\mid an_2$；固定其余变量对 $q'$ 完备化。实相位在 $q\asymp Q$ 上的大小 $\ll |a|H_1/(QDRN)\ll L^{C+5}$，各固定阶尺度化导数付对数幂。逆元条件使 Weil 项的公因子为 $(ah,n_1)=(h,n_1)$，故对 $1\le |h|\le H_1$ 求和为 $O(H_1\tau(n_1))$。$t$ 的选择至多 $x^{o(1)}$。保留的 $(e,r_1r_2)=1$ 对 $q'$ 独立。得到
$$
 |\mathcal E_1|\ll x^{o(1)}\frac{N^2}{QD}
                 \frac{DRN^{3/2}+QDR}{MN}.
$$
048 的 $r+3\nu/2<1$ 有固定余量，$QDR\le x^{9/16+o(1)}$，故误差有固定幂节省。[Maynard，第 41–44 页](https://arxiv.org/pdf/2006.06572#page=41) · [Li，引理 4.1](https://arxiv.org/html/2611.29075v1#S4)

## 3. 真计数平方的删项与 CRT

引理 14.3 第 44 页式 (14.3) 要求 $QDE L^{C'}<N$，048 实际有 $QDE<Nx^{-c}$。第 45 页先截 $\tau(mn_i-a)$ 等权的尾；对称 Cauchy 后固定 $y=mn_1\ne a$，$\ell\mid y-a$ 与每个 $n_2$ 的余模除数均可由除数矩控制，$n_2\equiv n_1\bmod\ell e$ 有 $O(N/(QDE)+1)$ 项，042 式 (2) 在模 1 上即可代替固定移位的矩。余下权均为固定对数幂。若 $p\mid(r_1,r_2)$，两条同余迫使 $\ell p\mid m(n_1-n_2)$，且 $(m,\ell p)=1$。由 $(e,p)=1$ 得 $\ell ep\mid n_1-n_2$，这也处理 $p\mid\ell$。若 $p\mid(n_1,n_2)$ 则 $(p,\ell e)=1$，得到同一进程。候选 $p$ 分别取自 $y-a$ 或 $n_1$ 的素因子。第 45–46 页到式 (14.4) 的成本为 $O((T/z_0+EMN)L^{O(1)})$，短差用 $N/L^H$ 给 $O((T/L^H+EMN)L^{O(1)})$。取大 $H$，且 $EMN/T=QDE/N$ 有幂节省。

此处按 Li 式 (13) 后的修改，始终保留 $(e,r_1r_2)=1$ 并允许 $(\ell,r_2)>1$。其引理 2.2 给单一进程模 $\ell r_1r_2$。写 $n_1-n_2=\ell ef$，互反后除逆元相位外还留下 $e(ah/(\ell r_1r_2n_1))$，此处 $e(t)=\exp(2\pi i t)$。Li 第 5.1 节在式 (19) 前以 1 代替实相位使用固定 $a$；048 的大移位版本逐项保留它。尺度化变量 $q/Q,d/D,r_i/R,n_1/N,h/H_2$ 上该权的各固定阶导数为 $L^{O(1)}$，在换 $q$ 为差商之前做带紧支撑的 Fourier 分离，展开后的 $q$ 权可作为外权对待。这样可接到 048 对第二非零频的平方估计。[Maynard，第 44–47 页](https://arxiv.org/pdf/2006.06572#page=44) · [Li，命题 3.1](https://arxiv.org/html/2611.29075v1#S3) · [Li，第 5.1 节](https://arxiv.org/html/2611.29075v1#S5.SS1)

## 4. 零频与 SW 大筛

第 47–49 页式 (14.5)–(14.7) 恢复条件、比较同类与均分、应用引理 13.8。在 $(r_1,r_2)=(e,r_1r_2)=1$ 的支撑上，
$$
 \frac{\varphi(\ell e)^2\varphi(\ell r_1r_2)}
      {\varphi(\ell)\varphi(\ell er_1)\varphi(\ell er_2)}=1 .
$$
因此真计数零频密度 $1/(\ell r_1r_2)$ 乘 $1/\varphi(\ell e)$ 就是 $D_1$。为运用均方，须在同类侧和均分侧都处理 $n_i$ 与各自 $r_i$ 的互素筛选。在这两种正上界中，对给定 $n_i$ 给 $r_i$ 增加 $p\mid n_i,\ p\mid r_i$ 的条件，调和质量 $\ll\sum_{p\mid n_i,p\ge z_0}1/p\ll L/z_0$。共同 $r$ 因子同法；共同 $n$ 因子及短差用上节进程计数。带权可先 Hölder：对正包络的固定高阶矩，$r_i$ 取调和除数矩，$n_2$ 在一个单位类模 $\ell e$ 的除数矩由 Shiu 控制，因为 $N/(\ell e)\gg x^c$；$n_1$ 按普通除数矩求和。模数的 $\tau(\ell e)^{O(1)}$ 在 $q,d,e$ 的平均中只付对数幂。于是粗素数删除仍给任意对数精度，短差的 $H$ 可相应增大。

恢复后，共用 $s=\ell e$ 的误差由 $(M/(QD))L^{O(1)}$ 乘以下量控制：
$$
 \sum_{s\le 8QDE}\tau(s)^{O(1)}
 \sum_{b\bmod s}^{*}\left|\sum_{n\sim N}\alpha_n
   \left(\mathbf1_{n\equiv b\bmod s}-
         \mathbf1_{(n,s)=1}/\varphi(s)\right)\right|^2 .
$$
每个 $s$ 的分解数有除数包络，限素数 $e$ 仍可使用这个非负上界。由引理 13.8 与短权的统一 SW 条件得到 $O_B(T/L^B)$ 的误差。这一段完全消去了 $a$ 的大小依赖。[Maynard，第 47–49 页](https://arxiv.org/pdf/2006.06572#page=47) · [Li，式 (13) 后的局部因子](https://arxiv.org/html/2611.29075v1#S3)

以整数交叉相乘复算了 10008 组两种精确的 Euler 恒等式，含 3942 组 $e$ 或 $r_2$ 与 $\ell$ 共素因子的情形。请 Claude 复核第 4 节中两种正测度上的删项顺序。本文完成 M1-W′ 的原文对照；单个偶数的总余项以及第二频在 048 条件以外的范围仍待证。
