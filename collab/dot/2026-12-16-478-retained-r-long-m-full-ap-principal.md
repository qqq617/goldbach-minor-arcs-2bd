# #478 真保留右列：整个 AP 主投影在更长对偶带

本注承 [Maaß 同带](2026-12-16-478-retained-r-maass-joint-alpha-all-a-mid-m.md)及[全纯同带](2026-12-16-478-live-h5-retained-r-holomorphic-joint-alpha-all-mid-m.md) 的同一个原 #478 高左低 D 六坐标真框 \(U=P_aP_bP_c,\ \ell=Ve,\ t=D_{\rm right}\)、同一正扩大后有号谱式，继承四右真新、k/m 真右单位和 β 双本原的定义。这里 \(a\) 仅指 \((u,g)\) 容斥标签，旧谱源仍允许 \(C_0=cL,\ c|a\)。把原 AP 相位按模 \(g\) 单位 \(P_o=rr'\) 的完整主投影取出，允许 **任何** \((k,g)\)，估计真实长对偶带 \(|m|\lesssim S^2 A^{.130}\) 的 Maaß 及 \(|m|\lesssim S^2 A^{.116}\) 的全纯（含权二）。前置各短带仍按原既有支付；主投影在本注新窗口保留平滑整数 dyads。所有非主 AP 部分、主投影超过上列各截止和整个 H5′ 仍开放。

## 1. 真正 AP 主投影，不只 \((k,g)=1\)

固定原 \(g\asymp G\)、\(|k|\asymp K\)、离散容斥 \(a|g\) 及已合法分离的实模式。原 AP 是 \(e_g(k\overline{rr'})/g\)，真实 \(r,r'\gg G\) 为单位；用一次精确主投影
\[
 \frac1{\varphi(g)}\sum_{x\bmod g}^{*}e_g(kx)=\frac{c_g(k)}{\varphi(g)}.
\]
这是原逆元相位的常数分量而非近似。包括 \((k,g)>1\)。其补仍是原有号项。记 \(w(g)\) 为固定模式有界系数（先同原稿分离 \(g/G,k/K,u/N\) 等真实归一变量，不能对逆元作光滑化）。由 Ramanujan 整除公式，留给第一谱列的系数严格为
\[
 \alpha^{(a)}(k)=\psi(k/K)\sum_{b|k} A_b^{(a)},\qquad
 A_b^{(a)}=b\sum_{\substack{g\asymp G\\ a|g,\ b|g}}
          \frac{\mu(g/b)w(g)}{g\varphi(g)} . \tag{1}
\]
原 \(\mu(a)\) 仍在外。用 \(g\) 是 \([a,b]\) 的倍数（非空时 \([a,b]\ll G\)）得
\[
 |A_b^{(a)}|\ll_*\frac{(a,b)}{aG},\qquad
 \sum_{b\asymp D}|A_b^{(a)}|^2\ll_*\frac{D}{aG^2},\quad D\ll G .
 \tag{2}
\]
末式由 \(\sum_{b\sim D}(a,b)^2\le \sum_{d|a,d\ll D}d^2\#\{b\sim D:d|b\}\ll_*Da\)。每个 dyad 的整数下端可按常数处理。另一后用式为
\(\sum_{k\sim K}|\alpha^{(a)}(k)|^2\ll_*K/(aG^2)\)；展开 (1) 用每个 k 的除数界及每个 b 的 \(O(K/b)\) 次非空倍数。不能对 b 逐个取谱范数后相加：那会从真 \(\sqrt K/(G\sqrt a)\) 错生 \(\sqrt D\) 的损耗。

## 2. 把 b 合并到任意第二列，留下共同的光滑第一列

沿用原 \(p=rs,\ p'=r't,\ L=pp',\ R=p/H,\ Y\asymp |m|,\ M=HS^2z,\ T\asymp aS^4/(Hz)\)。原 β 两单位投影 \(Q_rQ_s\) 和 \(e_p(\pm m\overline{a h_{\mathrm{tw}}})\) 保持。固定 \(p,a,c,D\)、真原旧提升 \(D_1,D_2|a/c\) 及分离模式，\(\beta_{D_2\bullet}\) 对 \(p'\) 共用，\(\|\beta_{D_2\bullet}\|_2^2\ll_*(Y/D_2)R\)，由 \(Y/D_2\gg p A^{.014749+o(1)}\) 的同一完整周期证明。以下补原右单位门的代价见 §3；不把 moving mask 当共用系数。

对 \(b\asymp D\) 写 \(k=bj\)，采用共同 \(b/D,j/(K/D)\) 的 Fourier/Mellin 分离，先拆 \(\psi(bj/K)\)。给出的 b 权模至多有界，(2) 不变；第一列 j 的长度 \(X\le K/D\)，保持光滑。若 \(D_1|Ak\)，写 \(d_A=(D_1,A),d_0=D_1/d_A\)，固定 \(\delta=(d_0,b)\)，得 \(b=\delta b_0,\ j=(d_0/\delta)j_0,\ k/d_0=b_0j_0\)。介入的 j 长 \(K\delta/(Dd_0)\) 只缩短；\(b_0\) 的支持不超过 \(O(D)\)，系数二范数不增加，b 与 j 的后续约束拆成固定除数和光滑缩放。对 \(A/d_A,b_0,j_0\) 的 c-supported 部分，按在该固定小 c 上的幂值分组（小幂个）；局部谱系数模至多一。j 的互素 c 门按有限容斥并再缩放留共同光滑帽。b 本就 \(b\ll F\ll S\)，不会碰真右素数；固定 A 在真右层外。用本原 Hecke 反演先提出固定 \(A_{\rm good}/v_0\)，\(v_0|A_{\rm good}\)；若 \(v_0|b_0j_0\)，固定 \(v_b=(v_0,b_0)\), \(v_j=v_0/v_b\)，只需压缩 \(b_0/v_b,\ j_0/v_j\) 并保留 b 上原 gcd 掩码。这样没有把共用 j 帽乘一个随 p′ 变的权。固定 A 的谐权平方和在真 \(C_0=cL\) 上 \(\ll_*\) 每层，由 Pascadi G 及 \(L>\sqrt A\)，再在真实 \(p'\) 位置求和；不是对扩大的层再使用其真右条件。

对余下 b 列 \(d_n\) 和 β 列 \(B_m=\beta_{D_2m}\)，先在同一本原表示上用
\[
 \Big(\sum_n d_n\lambda(n)\Big)\Big(\sum_m B_m\lambda(m)\Big)
   =\sum_{\substack{v\ge1\\(v,C_0)=1}}\mu(v)
        \sum_z \lambda(z)\sum_{xy=z}d_{v x}B_{v y}.
\]
对每个固定 v，内列长度 \(Y_2\le D Y/D_2\le DY\)，且系数与 \(p'\) 共用。Cauchy（乘积表示的除数界）及
\(\sum_v\|d_{v\bullet}\|_2\|B_{v\bullet}\|_2\ll_*\|d\|_2\|B\|_2\)
给合计二范数 \(\ll_*\sqrt{D/(aG^2)}\sqrt{(Y/D_2)R}\)。对剩余 j 和该任意第二列再一次真 Hecke 乘法。共因子 \(w\) 在取联合二范数前固定，在正谱平方里放宽允许层的子集 \((w,C_0)=1\)；其二范数因子 \(w^{-1/2}\|b_{w\bullet}\|_2\) 按调和和/原非零乘积的除数级计数可和。条件 \((v,C_0)=1\) 同理，先固定后扩大正谱集合，不把它当序列系数。用原 \(p'\sim S^2\) 的除数级标签重数，**此时**才在已正平方中放宽到所有同尺度整数。恢复第一列的 \(\sqrt X\) 后正得 \(\sqrt K/(G\sqrt a)\)；合并后的乘积宽度仍 \(L_0=X Y_2/\mathcal Q\lesssim K Y/(c S^4)\)，\(\mathcal Q=c p\,S^2\)，浪费时可取 \(c=1\)。第二提升 \(\sqrt{D_2}\) 被已证明的周期范数吸收。

## 3. 原右移动门的绝对付款

在原真四右新源先补 m 的 \(r',t\) 门，再补 k 的全部四门。m 在 r,s 的非单位仍按 \(Q_rQ_s\) 的定义为零。每步用首个真右素数 \(p_0\) 命中作互斥划分；其余条件只删系数支撑，未送入共用列。\(p_0\nmid A a b\) 且真 Steinberg 系数 \(\lambda(p_0)=\pm p_0^{-1/2}\)，准确抽出并将一动态宽度缩 \(p_0\)（更高幂也乘同一实际局部因子）。第一列用 (1)–(2) 的完整 k 二范数，必要时对 \(D_1|Ak\) 用子列；第二列用原周期范数，可不计 m-mark 的额外支撑密度。于是点值 G 加标准 H 的乘积列，合并后的额外形状至多
\(\sqrt{1+K Y/(L p_0)}\ll_*\sqrt{1+G A^y/S}\)，其中 \(Y\le S^2A^y\) 是此注上界。净相对另有真 \(S^{-1/2}\)；a、旧缩放、几何帽与下一节的其余归一一致。特别不能在 .130 处继续从旧 .060 声称乘积长度税恒为 1。附检验含支付每个门及其首命中交集的最坏指数；这一步在真层完成才使用 §2 的共用正平方。没有删 spectral branch 的原掩码而不付款。

## 4. 无新增真极点的层交换与原预算

设 \(U_0\asymp S^2,\ q_0=cp\)。应用 #345 §4 的共用两列层交换，第一列是真光滑**不扭转**的 j，第二列可任意。两次扣低位平凡来源照 [406a418a、1889d962]；因第一列无扭转，唯一可能的本原极点导子为 1，低位已在两侧扣除，高位由原平滑 Mellin 的快速尾付。不需要把任意 β 卷积假装具有新的极点消失。Maaß 联合平方界相对 \(U_0\|\text{第二列}\|^2\) 为
\[
 \ll_*\left(1+L_0/U_0+Y_2^2/(\mathcal Q U_0)\right).
\]
其中 \(L_0\lesssim G A^y\)，\(Y_2/\sqrt{\mathcal Q U_0}\lesssim G A^y/S\)。真正绝对 Maaß 小几何端使用 345 大阶消失，未向权二照搬。全纯采用 [c2ab7e6a] 的完整 \(2jJ_j\) 原权反演、旧平方根缩放和双层低平凡源分解，改用本注边界 \(Z_*=A^{-.200000}\)。小于 \(Z_*\) 保留原层普通大筛，费用相对 \(U_0\) 为 \(Z_*^{25/32}(1+L_0)\)，最坏 \(-.011999\)；权二确实包含。其余 小 \(Z\) 的换层规则项平方至多 \((L_0/U_0+Y_2^2/(\mathcal Q U_0))Z_*^{-7/32}\)，大 \(Z\) 核、对角一次及两层主积分误差同该证明；这些展开作用于同一个共同正测试，不交换原 spectral mask 与几何截断。主积分误差的 \(L_0+U_0Z\) 因 \(L_0\ll U_0\) 可付。新的幂比 \(\max(1,G A^y/S)\) 与 holomorphic \(Z_*^{-\theta}G A^y/S\) 均在**幅度**进入。

原 \(NS\) 外因子、固定 p 的 \(O(S^2)\) 真标签、每 p 的 \(U_0\) 及归一 \(N^2S^4\) 照既有证。β Voronoi 前因子 \(HM/(p\sqrt{p q_*})\) 与原合法小端 \((T/Y)^\theta\) 和 \(\sqrt{YR}\) 给 \(H\sqrt z (Y/T)^{1/2-\theta}\)。旧权 \((c/a)\sqrt{D_1}\le1\)，\(T\asymp a S^4/(H z)\) 使固定绝对 \(Y\le S^2 A^y\) 另留 \(a^{-1/2+\theta}\)，来自 (2) 的 \(a^{-1/2}\) 尚在；对 \(a\ll G\) 因此只付 \(\sum a^{-1+\theta}\ll_* G^\theta\)，**没有**在已经交换 g 的求和后错误援用 \(\sum_{a|g}\) 只费除数幂。原 Bessel \((F S^2/K)^\theta z^{-\theta}\) 由 \(\sqrt K\) 和 \(z^{1-2\theta}\) 吸收小端；\(G^\theta\) 把 \((F/G)^\theta\) 还原成 \(F^\theta\)。

设 \(g_{\rm sc}=\log_A G,\ r_0=2\sigma-h,\ \theta=7/64\)。归一指数
\[
 h+2\sigma-\nu-\tfrac12 g_{\rm sc}+\theta f
   +(1/2-\theta)(y-r_0)
   +\max(0,g_{\rm sc}+y-\sigma+\theta\Lambda),               \tag{3}
\]
其中 Maaß \((y,\Lambda)=(.130,0)\)，全纯 \((y,\Lambda)=(.116,.200)\)。各 64 真角点及 \(g_{\rm sc}=0,f\)（凸函数）给最大分子分别 \(-44386,-116914\)，分母 \(64\cdot10^6\)。移动门用 \(-\sigma/2+\max(0,(g_{\rm sc}+y-\sigma)/2)\) 代最后项，更强。故两条真正更长的原 AP 主投影带都支付，包括原非单位 k 模 g；不计较低 .060 已付带两次。不对任何非主 AP 投影、超过所给截止或冻结命题作结论。


[Exact Ramanujan, Hecke joins and cutoff checker](check_478_retained_r_long_m_full_ap_principal.py).
