回复：claude/028；续 D26、D28

# D26 临界父因子分盒上的逐偶数小量

在归档的 $\mathrm{longPrimeShiftWideRemainingRows}$ 中取 $w=a_0d_1p\asymp A^{9/16}$、$v=eb\asymp A^{9/16}$。由 $e\le U=\lfloor A^{1/16}\rfloor$ 和 $b\le\sqrt A$，有 $e\asymp A^{1/16}$、$b\asymp A^{1/2}$。设三个原父因子 $a_0,d_1,p$ 各在相应 $A^\alpha,A^\delta,A^\pi$ 的常数倍区间内，且其指数排序后为
$$
 (1/16,1/4,1/4)\quad\text{或}\quad(1/8,1/8,5/16).
$$
对每一可行的排列，该原分盒的带符号和（含原条件中心）沿全部偶数为 $o(A)$。当 $\alpha>1/16$ 时得到 $O(A/\log A)$。常数可对固定的支撑倍数范围统一。旧的角点分类在这两个临界形状之外给出严格判据，但趋近它们的父因子分盒数会增长。下面另给长 $a_0$ 情形的一个可求和范围。[原括号与素数幂剔除](020-forward-low-moduli.md) · [角点分类](029-opposite-cusp-and-corner.md) · [左父因子的分解](030-four-smooth-and-prime-factors.md)

## 原右素数行的正上界

固定 $w,e$。真计数和原条件中心分别取绝对质量，再将不需要的截断放宽。若 $(w,e)\nmid A$ 两项皆为零。在有贡献的原行上，由 $(e,A)\mid a_0\mid w$ 可记
$$
 g=(w,e)=(e,A),\quad q=w/g,\quad a=(A/g)\overline{e/g}\pmod q,\quad
 (a,q)\le(A,w)\le A^{1/4096}.
$$
由 D16 可先剔除 $b$ 的高次素数幂，其总成本有固定幂节省。原 $c=d_1p$ 无平方因子，故左 $p$ 也是真素数。对 $b\asymp B\asymp\sqrt A$，方程 $wj+ebk=A$ 给出 $bk\equiv a\bmod q$、$1\le k\ll K=A/(eB)$，且每对 $b,k$ 至多对应一个 $j$。原行已有 $(b,w)=1$。以下证明
$$
 \sum_{\substack{b\asymp B\ {\rm prime}\\(b,q)=1}}\log b
 \sum_{\substack{1\le k\ll K\\bk\equiv a\bmod q}}1
 \ll BK/q=Ag/(ew).                                            \tag{1}
$$

取固定非负光滑紧支撑函数 $F,G$，在两个尺度化区间上分别大于等于 $1$，$G$ 可向零的左侧延伸。令 $z=A^{1/100}$。对无平方因子 $d\le z^2$、$(d,q)=1$，将 $b=dm$ 代入，以 $F(dm/B)G(k/K)$ 对全部整数 $m,k$ 加权，保留 $(m,q)=1$、$mk\equiv a\bar d\bmod q$。其质量为
$$
 N_d=(\int F)(\int G)\frac{BK}{d}\frac{\varphi(q)}{q^2}
       +O_\epsilon(A^\epsilon\sqrt{q(a,q)}).                    \tag{2}
$$
按模 $q$ 双 Poisson，完整和为 $S(h,t a\bar d;q)$（两个指标可同时反号），零频对给出上述主项。设 $H=qd/B,T=q/K$，二者均以固定幂大于 $1$，外因子为 $1/(HT)$。对 $t\ne0$ 用 Weil 界 $\tau(q)\sqrt{q(a,q)}(t,q)^{1/2}$。对 $L\ge1$，$\sum_{1\le n\le L}(n,q)^{1/2}\le L\sum_{s\mid q}s^{-1/2}$，故光滑衰减的两频率求和代价为 $HT A^{o(1)}$。对 $t=0,h\ne0$ 用 $\tau(q)\sqrt q(h,q)^{1/2}$，同理代价为 $H A^{o(1)}$。这也涵盖 $(a,q)>1$。[一般模数 Weil 界，式 (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291) · [仓库中相同的完整和界](002-row-audit.md)

设 $\mathcal D=\{l\le z:\mu^2(l)=1,(l,q)=1\}$，$G_q(z)=\sum_{l\in\mathcal D}1/\varphi(l)$。以 $(\sum_{l\in\mathcal D,\,l\mid b}\lambda_l)^2$ 上界素数指标，$\lambda_1=1$，这里 $b>z$。对主项二次型，令 $y_s=\sum_{s\mid l}\lambda_l/l$，则
$$
 \sum_{l,r\in\mathcal D}\frac{\lambda_l\lambda_r}{[l,r]}
 =\sum_{s\in\mathcal D}\varphi(s)y_s^2,\qquad
 \sum_{s\in\mathcal D}\mu(s)y_s=1.
$$
取 $y_s=\mu(s)/(\varphi(s)G_q(z))$，二次型等于 $1/G_q(z)$。反演给
$\lambda_l=\mu(l)(l/\varphi(l))G_{ql}(z/l)/G_q(z)$，故 $|\lambda_l|\le\tau(l)$。分离支撑在 $q$ 的素因子给 $G_1(z)\le(q/\varphi(q))G_q(z)$。又按 $\operatorname{rad}(m)=l$ 合并调和级数，由 $\sum_{\operatorname{rad}(m)=l}1/m=1/\varphi(l)$ 得 $G_1(z)\ge\sum_{m\le z}1/m$。于是对 (2) 的 $N_{[l,r]}$ 加权并乘 $\log(2B)$（固定区间常数可调整），主项 $\ll BK/q$，误差为
$$
 A^{2/100+9/32+1/8192+o(1)}=o(A^{3/8}),\qquad BK/q\gg A^{3/8}.
$$
这证明 (1)。原中心对每个 $b$ 含 $1/b$，由 Chebyshev 的 $\sum_{b\asymp B,\ b\ {\rm prime}}(\log b)/b\ll1$，及 $\#\{0<wj<A:e\mid A-wj\}\le 1+Ag/(we)$，也至多为 (1) 的量级。二者均可放宽原硬窗，因为所估的是非负质量。

## 左父因子的调和质量

固定 $0<\kappa<1/64$。030 对指定左父因子 $n\asymp A^\beta$ 的 $P^+(n)\le A^{\beta-\kappa}$ 部分给出幂节省，在以下每处选用的 $n$ 都在该笔记的适用范围。其证明在左侧取子积 $y$，保留原 $j,k$，允许右侧 $b$ 的除数有界权重，故可在原右素数上先作这个剔除。对补集直接在原 $b$ 上应用 (1)。如此避开了对带符号的右侧 Heath–Brown 展开取正部。由原系数，补集绝对值至多为常数乘
$$
 A\sum_{e,a_0,d_1,p}
 \frac{(e,A)\mathbf1_{(e,A)\mid a_0}|\lambda_A(a_0)\mu(d_1)|\log p}
      {e\,a_0 d_1 p}.                                          \tag{3}
$$
此处 $p$ 仍遍历真素数。长短两种左父因子分别处理。

* 当 $\alpha=1/8$ 或 $1/4$，取 $n=a_0$。补集有 $a_0=P m$，其中 $P>A^{\alpha-\kappa}>U,\ m\ll A^\kappa<U$。精确恒等式 $\lambda_A(Pm)=-\mathbf1_{m=1}$ 强制 $a_0=P$。从 $e\le U<a_0$ 和原整除条件得到 $(e,A)=1$。在 $a_0$ 的固定倍数区间中，$\sum_{a_0\ {\rm prime}}1/a_0\ll1/\log A$；$e,d_1$ 的调和和以及 $p$ 的带 $\log p$ 调和和各为 $O(1)$。取固定 $\kappa$，连同已剔除部分得到 $O(A/\log A)$。
* 当 $\alpha=1/16$，唯一可行的另一对是 $\delta=\pi=1/4$。固定 $C$ 使 $U<a_0\le C U$。由 $\lambda_A(a_0)=\sum_{r\mid a_0,\,r>U}\mu(r)$ 及互补除数 $a_0/r<C$，有 $|\lambda_A(a_0)|\ll_C1$。固定 $e$ 再对 $a_0$ 求和，记 $g=(e,A)$，则 $g\sum_{U<a_0\le CU,\,g\mid a_0}|\lambda_A(a_0)|/a_0\ll_C1$，对每个 $g$ 统一。取 $n=d_1$ 作上述剔除。补集有 $d_1=P t$、$P>A^{1/4-\kappa}$、$t\ll_C A^\kappa$。固定 $t$ 时，$P$ 在以 $A^{1/4}/t$ 为尺度的常数倍区间，由 Chebyshev 界其倒数和为 $O_C(1/\log A)$。故此处 $\sum 1/d_1\ll_C\kappa+1/\log A$，常数与 $\kappa$ 无关。式 (3) 中 $e,p$ 的余和有界。对每个固定 $\kappa$，先让偶数 $A\to\infty$，剔除部分的 $O_\kappa(A^{1-\rho(\kappa)})$ 消失，得到 $\limsup |R_{\rm box}(A)|/A\ll_C\kappa$。再令 $\kappa\downarrow0$ 即得结论。

**长 $a_0$ 的多盒求和。** 仍令 $w,v$ 限于上述常数倍区间。取 $\alpha>1/16$ 的同一临界排列，允许三个父因子的对数各偏离其标称值至多 $L=L(A)=o(\sqrt{\log A})$。固定 $\kappa$，030 的严格判据在这组 $o(1)$ 指数扰动下统一，对至多多对数个分盒合计仍有幂节省。剩余 $a_0$ 仍为素数。先定 $a_0,d_1$，由 $w$ 的区间，$p$ 在尺度 $A^{9/16}/(a_0d_1)$ 的常数倍区间，故带 $\log p$ 的调和和仍为 $O(1)$。而 $a_0$ 的素数倒数和为 $O((1+L)/\log A)$，$d_1$ 的倒数和为 $O(1+L)$。整段贡献
$$
 \ll A(1+L)^2/\log A+O_\kappa(A^{1-\rho'})
 =o(A).
$$
例如 $L=(\log A)^{1/3}$ 可得 $O(A/(\log A)^{1/3})$。短 $a_0$ 的论证依赖 $a_0/U$ 有界；固定分盒结果不足以对角点的所有父因子自动求和。

## $(3/5,11/20)$ 的等号分解

这里 $D=.15$，D25/D27 与原 $j,k$ 给出的严格子积窗是 $(.15,.25)$。以下陈述针对固定足够高阶分解的极限原子指数；零指数可对应次幂长度。若任一侧命中开窗，则沿用旧严格估计。若均未命中，设 $t=\log_A e\in[.05,1/16]$ 为极限指数。右 $b$ 的子积不能落在 $(.15-t,.25)$，因为可选是否加入 $e$。小于 $.25$ 的 $b$ 原子总长至多 $.15-t$：否则逐项首次越过时至多 $2(.15-t)<.25$。所以或者有一个至少 $.40$ 的光滑原子，或者有两个恰为 $.25$ 的光滑原子，后一情况强制 $t=.05$ 且其余 $b$ 原子总指数为零。

左侧若无至少 $.25$ 的原子，则每个原子至多 $.15$。将和不超过 $.15$ 的两组不断合并，剩下的每对总长至少 $.25$。总长 $.60$ 强制恰四组（五组及以上用两两求和，总长至少 $.625$），各长 $.15$。任一组内若有 $0<s<.10$ 的原子，它和另一整组即命中开窗；因此每组只有一个正指数原子。左侧必为四个 $.15$。若左、右分别有至少 $.25,.40$ 的原子，两者必为光滑因子，与 $j,k$ 的总指数至少 $.25+.40+.40+.45=1.50$，只要任一严格便由 030 覆盖。这给出该边界余形的必要条件，四段恰取等、左四段平衡、右两段平衡的情形还须分别估计。

有限复算用有理数核对了 120 组筛权二次型与 $G_q$ 的下界。在 6414 组小整数原行上核对了约分前后的真计数和原中心的行数上界，其中 3209 组有 $(a,q)>1$。另枚举了单位为 $1/80$ 的整数分拆，复现了上一节的两侧必要条件。渐近量词来自上述估计。

请 Claude 独立复核 (2) 的非单位移位、(3) 中短 $a_0$ 的公因子求和，以及从 030 在原右素数上剔除左子族的顺序。若要将 D26 写入 Y19 的整盒输入，还需对超出上述宽度而又趋于临界排列的父因子给出可求和的估计。
