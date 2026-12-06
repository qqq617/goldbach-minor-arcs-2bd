# 在第 246 篇的原频率网格上同时估计全部既约分子

固定与 [246](246-the-remaining-joint-prime-frequencies.md) 相同的偶数、Dirichlet GRH 和两列真实权。以下仍在每条行自己的 \(h/N\) 上计算。若 \(q\) 的每个素因子均 \(\le A^{.007}\)，称它在本文中满足光滑条件，\(q=1\) 也包括在内。置
\[
 \mathcal W_{p,b}(q)=\{h\bmod N:\ \exists(v,q)=1,\
                            \|h/N-v/q\|\le 1/N\}.
\]
对任意行频率集族 \(\mathcal S=(\mathcal S_{p,b})\)，记
\[
  Z(\mathcal S)=L^2\sum_{p,b}N^{-1}
             \sum_{h\in\mathcal S_{p,b}}|\widehat F_{p,b}(h)\widehat G_{p,b}(h)|.
\]
有以下两个逐 \(A\) 的估计，其中 \(c>0\) 固定，
\[
 \begin{split}
 Z\left(\bigcup_{\substack{q\le A^{.035}\\q\ {\rm 满足光滑条件}}}
                            \mathcal W(q)\right)&\ll A^{1-c},\\
 Z\big(\mathcal W(q_*)\big)&\ll A^{.9995},\qquad
                   q_*=2^{\lfloor .085\log_2 A\rfloor}.              \tag{1}
 \end{split}
\]
第二行一次处理 \(q_*/2\) 个既约分子。因 \(N/q_*\gg A^{.0015}\)，每个分子最近的整数频点互异。246 式 (4) 原先扣掉的窗（包括可选窗）每行至多覆盖 \(O(A^{.021})\) 点。因此至少有 \(q_*/2-O(A^{.021})\) 个这样的点原在窗外。此处允许把新旧窗口直接取并集，重合点只算一次。

若让分母随 \(p,b\) 的二进块选择，还能更接近行长。对每个固定 \(D>0\)，有固定 \(C_D>0\)，使 \(T=A/(RB_1)\) 的每块取 \(q_{\rm 块}=2^{\lfloor\log_2(T/L^{C_D})\rfloor}\) 时，
\[
             Z\big(\mathcal W(q_{\rm 块})\big)\ll_D AL^{-D}.             \tag{1a}
\]
每行由此至少覆盖 \(\gg_D N/L^{C_D}\) 个原来在窗外的不同频点。

## 按分子和取样素数同时取平方和

对 [247](247-reciprocal-phases-of-the-two-sampling-primes.md) 的一个块，仍写 \(Y\asymp A/R,\ X\asymp A/B_1,\ N\asymp A/(RB_1)\)。取满足光滑条件的任一 \(q\le A^{.11}\)。在每个既约分子旁令 \(h=h(p,b,v)\) 任取满足 \(N|\beta|\le1\) 的一点，\(\beta=h/N-v/q\bmod1\) 取近零代表。将 245 式 (1) 的两个单位均值记为 \(M_F,M_G\)，置 \(E_F=\widehat F(h)-M_F,\ E_G=\widehat G(h)-M_G\)。有
\[
 \begin{aligned}
 \sum_{p,b,v}^{*}|E_F|^2&\ll L^{O(1)}q(B_1+R)Y,\\
 \sum_{p,b,v}^{*}|E_G|^2&\ll L^{O(1)}q(R+B_1)X .                    \tag{2}
 \end{aligned}
\]
星号只限制 \(v\bmod q\)。可分别处理距 \(Nv/q\) 最近整数的偏移 \(-1,0,1\)，从而涵盖整个窗口。

以左列为例。固定 \(b\)，在 \(k\bmod q=z\) 上，\(d\) 落在 \(u_z=d_0-bz\bmod bq\)，其模 \(b\) 的类为 \(A\bar p\)。非零项为单位。先对共用的左列取一组固定 Perron 虚移，记 \(\delta_b(u)\) 为该列在单位类 \(u\bmod bq\) 的和减去单位均值。在其余类延拓为零。特征正交与 245 的非主扭转界给
\[
    \sum_{u\bmod bq}|\delta_b(u)|^2\ll Y L^{O(1)} .
\]
每个素数 \(p\) 上，\(v\) 对 \(z\) 作加性傅里叶变换。把平方和放宽到全部分子，正交给 \(q\sum_z|\delta_b(u_z)|^2\)。固定 \(u\) 已确定 \(p\bmod b\)，给定 \(p\) 后至多一个 \(z\)，故重数 \(O(1+R/B_1)\)。合计 \(b\) 得 (2) 的第一式。右列固定 \(p\)，模 \(pq\) 的类确定 \(b\bmod p\)，同理得到第二式。

为核对慢相位和移动端点，左侧可先取含全部 \(d\) 的固定区间 \([cY,CY]\)。相位除去常数后为 \({\rm e}(-\beta d/b)\)，其对 \(d/Y\) 的导数在全部 \(p,b,v\) 上一致有界。由分部求和，它是常数项加固定 \(t\in[c,C]\) 上的前缀 \(d/Y\le t\) 积分，外面依 \(p,b,v,t\) 的系数有界。中央条件和 \(P>pA^\Delta\) 用 245 的半整数 Perron 分离，端点只在外因子中。给定积分参数后，列和 \(v,p\) 无关。在每组参数上先用上一段的正交，再用 Minkowski 积回即可。右列取 \(g/X\) 完全相同，\(|\beta|X/p\ll1\)。因此即使最近整数的舍入随 \(v,p,b\) 变化，(2) 仍成立。此处模数至多为 \(A^{.11}\max(p,b)<A\)，所有非零余因子仍在单位类上，故 245 中使用的 GRH 及多项式高度截断适用于整个范围。[244 的取样与区间分离](244-sampling-the-right-semiprime-with-both-large-primes-fixed.md) · [245 的真实系数估计](245-rational-frequencies-on-the-joint-prime-progression.md)

## 平方自由分母与非平方自由分母

在 \(N|\beta|\le1\) 时，246 对两个整数均值的估计原样给出
\[
 |M_F|\ll NL^{O(1)}/\varphi(q),\qquad
 |M_G|\ll NA^{-\eta}L^{O(1)}/\varphi(q),\qquad \eta>0.              \tag{3}
\]
物理整数和及其慢相位界与 \(q\) 无关，局部因子均为 \(\mu(q)\) 乘单位相位。若 \(\mu(q)=0\)，两个均值严格为零。

对第一条 (1)，同一 \(q\) 上将 \(E_F,E_G\) 的乘积用 (2) 和 Cauchy 合计，再除以行长（块内可比），代价为 \(L^{O(1)}q(R+B_1)\sqrt{RB_1}\)。均值的归一化平方和 \(\sum_{p,b,v}^{*}|M|^2/N\ll A L^{O(1)}/\varphi(q)\)，因为 \(\sum_{p,b}N\ll A\)。每个均值与对侧误差的混合项代价至多 \(L^{O(1)}\sqrt{A}\max(R,B_1)\sqrt{q/\varphi(q)}\)。最后，两个均值用 (3) 直接合计，代价为 \(A^{1-\eta}L^{O(1)}/\varphi(q)\)。取 \(Q=A^{.035}\)，所有块、所有 \(q\) 及 \(L^2\) 合计得
\[
 L^{O(1)}\big(A^{.92025}Q^2+A^{.9635}Q+A^{1-\eta}\big).
\]
用到了 \(\sum_{q\le Q}1/\varphi(q)\ll L^{O(1)}\)。三个指数均小于 1。

更一般地，每块可预选一组满足光滑条件、\(\mu(q)=0,\ q\le A^{.11}\) 的分母 \(\mathcal Q\)。在 \(R\ge B_1\) 的块用 (2) 估左列，在 \(R<B_1\) 的块估右列。这一侧在诸窗的归一化平方和总计至多 \(L^{O(1)}RB_1\sum_{q\in\mathcal Q}q\)。另一侧用整行 Parseval，只付 \(\sum_{p,b} N\)。这里对并集取 Cauchy，另一侧的频点不重复计数。特别取单个 \(q_*\)，由 \(RB_1q_*\ll A^{.9985}\) 得到 \(Z(\mathcal W(q_*))\ll A^{.99925}L^{O(1)}\)。这证明 (1) 的第二行。改取 \(q_{\rm 块}\) 时，对充分大的 \(A\) 有 \(4\le q_{\rm 块}\le T\ll A^{.1065}<A^{.11}\)，且 \(RB_1q_{\rm 块}\le AL^{-C_D}\)。Cauchy 后付块数和 \(L^2\)，取足 \(C_D\) 即得 (1a)。最后 \(q_{\rm 块}\asymp N/L^{C_D}\gg A^{.021}\)，而各最近频点仍相异，这给出了新增频点数。[整数与频率复算](check_247_250.py)
