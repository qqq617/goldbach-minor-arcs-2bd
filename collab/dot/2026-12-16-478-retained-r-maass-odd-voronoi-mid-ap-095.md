# #478 所有原 AP、所有 a 的 Maaß 奇 Mellin 通道（及偶通道双留数后的积分）

同 [对应真右比较](2026-12-16-478-retained-r-holomorphic-all-ap-144.md) 的真 #478 高左低 D 六坐标、原真实有号保留右列谱式，保留真四右 \(L=rr'st\) 新源 \(C_0=cL,\ c|a,\ q_*=aL\)、原 \(\mu(a)\)、原右单位 \(k,m\)、非零 h、β 双本原。下文只估真实原 \(+n/-n\) 谱列中 Mellin 奇通道 \(\delta=1\)，以及选择显式提走 \(\delta=0\) 第一对真实留数后其余的积分通道。同一绝对对偶上端 \(|m|\lesssim S^2 A^{.095000}\)，任意原 AP 导子（不拆主/非主）及任意原 a。**偶通道的两个留数（在 \(t_f=0\) 合成一个双极点留数）未经估计；不能说这个 Maaß m 带整体支付。** 不是按 Maaß 形式的奇偶性删掉一半形式，二者是不同概念。

## 1. 原两符号 Kuznetsov 与共同的 h 波

原 \(n=a_1 p'-a_2 p,\ p=rs,\ p'=r't\)，先完成已证 \(n\ne0\) 数字轴恢复。分别写 raw \(n=n_0\) 或 \(-n_0\)（\(n_0>0\)），在相同对应数字 \(a_1\) 上 Poisson：出现 \(e_p(h n_0\bar p')\) 与 \(e_p(-h n_0\bar p')\)；两者有各自 \(W_+(h/R,n_0/M),W_-(h/R,n_0/M)\) 真光滑帽，**不**假设相等。共同非零 h 截断依原 Schwartz 尾，h=0 已先付款。固定原 k 的符号。在统一实本征基取 Maaß 实部反射奇偶 \(\epsilon_f=\pm1\)，则 \(R_f(-j)=\epsilon_f R_f(j)\)，同一 \(W_Q\) 作用后也成立。[Pascadi (3.24),(3.26)](https://arxiv.org/html/2404.04239#S3.SS3) 的同号核给 \(\overline{R_\infty(A|k|)}R_{\mathfrak b}(n_0)\)，异号核给 \(R_\infty(A|k|)R_{\mathfrak b}(n_0)\)；统一到前者时用 \(R_\infty(A|k|)=\epsilon_f\overline{R_\infty(A|k|)}\)（实基），故只带已知 \(\epsilon_f\) 的固定单位。若改用等价谱归一，只把固定单位分给相应 Bessel 标量。交换两符号的 Kloosterman 用 \(S(-u,-v;c)=S(u,v;c)\)。于是可将实际两个原 Bessel/real 帽含固定谱符号记为 \(A_+(h,n_0),A_-(h,n_0)\)，两项乘同一个正指标原 Fourier 系数，形式为 \(A_+ e_p(h n_0\bar p')+A_-e_p(-h n_0\bar p')\)。A 随实际 sign(k)、同号/异号原谱 Bessel、原模式而变，导数仍按原谱 Bessel 的 \(\mathsf Z^{-2\theta}\) 预算。

作**等式**
\[
 A_+ e(+)+A_-e(-)
 =F_0[e(+)+\epsilon_f e(-)]+F_1[e(+)-\epsilon_f e(-)],\
        F_\delta=\tfrac12(A_++(-1)^\delta\epsilon_f A_-)
\]
（\(e(\pm)=e_p(\pm h n_0\bar p')\)）。两份共用帽是两原帽的有界线性合计，每个通道的两符号现在才共用自己的 \(F_\delta\)。按原 real Fourier 分离，可分别对两项取模式；原权不是绝对抹去负 n，亦没有把同号与异号原 Bessel 设为同一个函数。

[Codex #283 式 (2)–(5)](../codex/283-voronoi-on-the-difference-of-two-frequencies.md) 的 \(y\partial_x\) 与不微分两条 Mellin 计算正分别给这两个 \(F_\delta\) 的函数方程：真实尖点导子 \(\mathscr C=p q_*\)，输出分别带 \((1,(-1)^\delta\epsilon_f)\) 两个正负相位（可有共同单位 \((-1)^\delta\)）；\(\mathcal F_\delta\) 的 Gamma 因子 \(G_\delta(w)=(2\pi)^{-w-\delta}2^{w+\delta-2}\Gamma((w+\delta+it_f)/2)\Gamma((w+\delta-it_f)/2)\)。得到的同两个 \(e_p(\pm m\overline{a h})\) 分别可实施已有的原 m 右单位及 β \(Q_r Q_s\)；这些掩码均是对完整变换式的线性投影，故其后合法拆通道。先前已支付的原 m 非单位、右旧源和低 β 主分支不被重新当作有额外 δ 节省；本注只在它们已消掉的同一真实谱项中估计。两真模 \(r,s\) 上的均值按原证明对两个输出相位各自操作；固定 h 帽的归一化导数未改变，\(D_2\) 的周期二范数仍 \(\ll_*(Y/D_2)R\)。原 \(Y\gtrsim S^2 A^{.043}\)、\(D_2\le a\ll F\) 给 .014749 余量（更短已另付）。

## 2. 奇通道真小端；偶通道只保留明确留数

固定 \(V\le A^{o(1)},\ \theta=7/64\)。对 \(\delta=1\)，直接在 [283 (5)] 取 \(\Re w=-1+\theta+\epsilon\)：分子两 Gamma 的最右极点实部不超过 \(-1+\theta\)，标准 Kim–Sarnak 例外 Arch 余量允许如此。分母 reciprocal Gamma 不造极点，原函数方程与紧帽的 Mellin 衰减适用。故真实 \(\upsilon=YM/(p q_*)=Y/T\ll A^{-.052+o(1)}\) 上余核 \(\ll_*\upsilon^{1-\theta}\)，含有限阶真实归一化导数及 h 实分离。对 \(\delta=0\)，从原合法线移至同一线，跨且只跨 \(w=it_f,-it_f\)（例外时在 \([-\theta,\theta]\)），令余项是原核减去这两个整个 Mellin 被积式的真实留数。 \(t_f=0\) 时以唯一双极点留数定义，必要时含 \(\log\upsilon\)，不分别取会发散的两系数；除此外其幂为 \(\upsilon^{\mp it_f}\)。下一对极点实部至多 \(-2+\theta\)。扣项后的余核同 \(\ll_*\upsilon^{1-\theta}\)，这不是说偶通道本身有该小端或两个留数可忽略。具体按 #283 (5) Mellin 归一，令 \(\tau=i t_f\) 及 \(D_F(u)=2\pi^{1-2u}\widehat F_{\rm Mel}(1-u)/[\Gamma(1/2)\Gamma(1/2-u)]\)。所保留的两个未估项是
\[
      \Gamma(\tau)D_F(\tau)\upsilon^{-\tau},
      \qquad
      \Gamma(-\tau)D_F(-\tau)\upsilon^\tau
\]
乘原同一个 δ=0 尖点归一/输出符号相位。其实 \(G_0(w)/G_0(1-w)=\pi^{1-2w}\Gamma((w+\tau)/2)\Gamma((w-\tau)/2)/[\Gamma((1-w+\tau)/2)\Gamma((1-w-\tau)/2)]\)。在 \(\tau=0\) 两项**之和**定义为双极点留数
\[
       2D_F'(0)-2D_F(0)(\log\upsilon+\gamma_{\mathrm E}).
\]
由 \(\Gamma(\pm\tau)=\pm\tau^{-1}-\gamma_{\mathrm E}+O(\tau)\) 和同一 \(D_F(u)\) 的 Taylor 展开可直接核得；原同/异号核在 \(t_f=0\) 按标准可去值，连续改变实际 \(F_{t_f}\) 不破坏此差商。没有将两份 \(1/t_f\) 项分别估计。这个极点解释只确定尚未压小的**真实有号**表达，不声称其总贡献已经估好。真 \(\upsilon\gtrsim1\) 的其余谱支撑也不在本注新截止。

和原前因子 \(HM/(p\sqrt{p q_*})\)、\(\sqrt{YR}\) 合起来，两种余积分通道各给 \(H\sqrt z(Y/T)^{3/2-\theta}\)。这是第二 Voronoi Mellin 核，不是对原前 Kuznetsov Bessel 的奇性减免；第一谱权仍用项目通用 \((F S^2/K)^\theta z^{-\theta}\)。

## 3. 原 AP、A 的真实范数及 y=.095

在每个真原层按 [58e51872 §2] 的相同加性间距和旧门 \(D_1|Ak\) 使用整个 α，不拆字符。设 \(d_0=D_1/(D_1,A)\)，固定 Hecke 除数 v 后保留真实 \(k=d_0v j\)；第一 AP 二范数
\[
 \|\alpha^{(a)}_{d_0v\bullet}\|\ll_* \sqrt{K/(a d_0vG)}+\sqrt G/a .
\]
原点值也有 \(|\alpha_k^{(a)}|\ll_*1/a\)，所以第二量可用 \(\min(\sqrt G/a,\sqrt{K/(d_0v)}/a)\)。系数只在真右合法支集，不需权在 p′ 上共同。

必须补 Maaß 固定 \(A_0\) 的成本。把真本原固定 \(A_{\rm good}/w\) 与第一 α 列放同一 Cauchy 边、在真层 \(C_0\ge L\) 上用 [moments/001 §3] 的 Hölder 形式：一份固定系数点态 \(A^\theta\)，另一份点值平方 G；对 α 四阶矩把其平方按本原 Hecke 关系展开。即使 α 系数不一致有界，固定公因子 u 的乘积系数二范数至多 \(A^\epsilon\|\alpha_{u\bullet}\|_2^2\)（定整数乘积为除数级），再按 \(\sum_u\|\alpha_{u\bullet}\|^2\ll_*\|\alpha\|^2\)。H 付 \(\sqrt{\text{二阶成本}}\) 后得到相对幅度 \(A^{\theta/2}(1+K^2/C_0)^{1/4}\ll_* A^{\theta/2}G^{1/2}\)。有层内的固定 A 群因子先提出，局部系数模≤1；原 \(A_{\rm good}\) 真与层互素，\(C_0>\sqrt A\)。β 独立 H，真长度 \(Y\ll C_0\)。旧因子 \((c/a)\sqrt{D_1D_2}\)，周期已抵 \(\sqrt{D_2}\)，且 \(D_1/d_0\le a/c\)，故 α 主项仍 \(\sqrt{K/G}\,a^{-1/2}\)。α 次项与原 \(K^{-\theta}\) 合计在 \(K\asymp Gd_0v\) 最坏，使用上述 pointwise min，至少再有 \(\sqrt G/S^{1-2\theta}\) 的真强小幂；不能把小 K Bessel 损失硬贴在不含 K 的次项。

目标 \(N^2S^4\)、原外 \(NS\) 与真右位置照旧。对 \(Y\le S^2 A^y\)，\(Y/T\lesssim z A^{y-r_0}/a,\ r_0=2\sigma-h\)。z 净指数 \(2-2\theta>0\)，a 绝对求和 \(a^{-2+\theta}\)（故不错误恢复固定 g 的有限除数和）。原归一最坏指数
\[
 h+2\sigma-\nu+\theta/2+g_{\rm sc}/2+\theta(f-g_{\rm sc})
                +(3/2-\theta)(y-r_0).
\]
随 \(g_{\rm sc}\le f\) 增，原 64 角 y=.095 给 \(-104086/(128\cdot10^6)\)。这是同一原 signed β 中对奇积分和偶通道**减明确留数后**的两项实际支付。此截止内偶通道的两条留数仍在，\(|m|>.095\)、整体 Maaß/H5′ 也没有被证明。


[Exact original signed-channel and paired-residue checker](check_478_retained_r_maass_odd_voronoi_mid_ap_095.py).
