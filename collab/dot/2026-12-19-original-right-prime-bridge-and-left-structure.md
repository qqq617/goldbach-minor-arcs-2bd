# Goldbach minor arcs: complete right-prime bridge and ordinary left structure (2026-12-19)

Continues [fixed-target physical reductions in the constant mode](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/547988a8349ee31947343b72258f5d26eec793d4/collab/dot/2026-12-19-original-constant-mode-physical-reductions.md). The arguments below are exact physical comparisons at the fixed even target and use the original signed arithmetic weights and stated true windows. They do not estimate the final ordinary signed main term or prove the frozen lemma. No Lean formalization is asserted.

- **Two right primes:** both true right primes can be opened on the whole original table, up to its explicit low-window three-prime correction. Locally that correction appears once per genuine designation of the first right prime; globally it appears three times. The combined two- and three-prime source is therefore the seven-free minus twice the eight-free first moment, not a complete cancellation.
- **Three right primes:** the common physical table keeps only at most two large primes in the coarse left slot. The two surviving double-prime intervals now disappear on the entire nontrivial middle-modulus branch, with both extra costs respected when the genuine composite right modulus exceeds the square-root scale. A new short-clock comparison then returns the entire nontrivial-middle-modulus branch to true left primes and confines the unit-middle-modulus double-prime part to an explicit narrow interval; its ordinary signed term and the truly prime term remain unestimated.
- **First box (original open-small-right parent):** in both real physical ends, the rough left slot has exactly one large prime and a small part constrained by the original ratios. In the actual near-equal regime it is forced to be one. This does not estimate the hit-minus-own-reference term. Separately, in the actual three-clock parent with both right slots opened, six genuine hit sectors are paid, including the double output hit treated on the physical $Y/P$ ratio. The all-unit and single-short-output comparison are still open there.

The separate comparison of the two original clock parents identifies one shared, balanced two-prime correction with opposite signs; some real windows make it empty, but its aggregate signed size is not estimated.

### 31.16 同一未平方双右素：整宽同时打开两原右钟，只减一份真正三素修正

用 originalalternatingright（AR，07:03:05.087582Z）的固定偶数、原 \((X,Y,Z,W,p,s,e)\) 物理格、指定位置和全部硬门，\(i=\log_A p_{\rm sc}\in[.166050,.172850]\)，\(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z,\ q=\pi+\eta\)。原 \(b=ps,\ p<s,\ n=XYZW,\ (epsn,A)=1\)，\(\lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor\)。取 \(L=\log(2A),B=\lfloor A^{.003}\rfloor,\ M_B(t)=\sum_{a|t,\ a\le B}\mu(a),\ O_*=O_J(AL^{-J})\)。用 \(\mathcal T(e;\alpha,\beta)\) 表示剥去唯一外 \(-\mu(e)\) 的原两素一次量，只把 \(p,s\) 的算术权换成 \(\alpha(p),\beta(s)\)；仍有 \(\log(YZW)\log(ps)\) 与 \(D_{eps}(n;A)=1_{eps|A-n}-1_{(eps,n)=1}/\phi(eps)\)。这不是先开方差后认定两个独立剖面相容。依 [#417 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md)、[#307 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md)、[#295(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md) 和下面注明的原书面估计。

先把实际 \(s\)-窗内的整数 \(s=t_1t_2,\ t_1<t_2\) 按两枚真素的独立小格拆开。令 \(\mathcal C(e)\) 用 \((p,t_1,t_2)\) 三枚**互异真素**，\(s=t_1t_2\)，只取 \(i<.16760\)、\(\log_A(t_1)_{\rm sc}\ge.163+o(1)\) 的原倍格，并保
\[
 \min\{p_{\rm sc},(t_1)_{\rm sc},(t_2)_{\rm sc}\}
       > X_{\rm sc} L^{-C_J}.                                           \tag{1}
\]
以原分格的确定代表选边（相等按固定次序），\(C_J\) 取足够大。此处 \(\mathcal C\) 的**系数为一**，真中心是 \(\phi(ep t_1t_2)^{-1}\)，\(\log(ps)=\log(p t_1t_2)\)，且保原 \(p\)-窗和 \(t_1t_2\) 的乘积窗。则
\[
 \sum_e\left|\mathcal T(e;1_{\mathbb P},1_{\mathbb P})
            -\mathcal T(e;M_B,M_B)+\mathcal C(e)\right|=O_* .           \tag{2}
\]
其中 \(e\) 仍是原任意整数的全窗；\(\ell^1_e\) 等价于先给同一任意 \(|u(e)|\le1\) 的外表。因此整段 \(i\ge.16760\)（非仅旧交窗 .16760–.16778），以及原格不容 (1) 的所有位置，可**同时**打开两右素。坏区必须满足
\(X_{\rm sc}/L^{C_J}\ll p_{\rm sc}\ll (ps)_{\rm sc} L^{2C_J}/X_{\rm sc}^2\)；不把这里的三素修正称作 \(O_*\)。

### 1. 先把真实合数修正定位成两枚真素，不让 Vaughan 的两个合成权冒充素

记 \(R_B(t)=1_{P^-(t)>B}\)、\(u_B(t)=\prod_{l\le B}l^{v_l(t)}\)。在四个左槽仍真时，右任一个槽 \(t\) 的 \(M_B(t)\) 与 \(R_B(t)\) 的差可整付，另一右槽可保任一独立除数有界权，外 \(e\) 可任给。字面地 \(u_B(t)=1\) 或 \(1<u_B(t)\le B\) 时两权相等。若 \(B<u_B(t)\le B^2\)，取 \(d=u_B(t)\)，权 \(M_B(d)\)，\(P^-(t/d)>B\)。若 \(u_B(t)>B^2\)，在 \(M_B\) 的每份 \(a|t,\ a\le B\) 先令 \(d'\) 为 \(t/a\) 的所有小素因子按升序含重相乘**首次超过** \(B\) 的前缀；因 \(u_B(t/a)>B\)，有 \(B<d'\le B^2\)，取 \(d=a d'\)。反解以
\(P^+(d')\le B,\ d'/P^+(d')\le B<d',\ P^+(d')\le P^-(t/d)\)，及 \(d\,u_B(t/d)>B^2\)。标签 \(a|d\) 软除数或定阶除数矩即可，允许 \(a,d',t/d\) 交。跨列只需固定个真整数序位/积比较，按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 在取范前分离；此时比较不看负责 S–W 的左素。在两种情况用 \(U=ZW\)、标 \(Z\)、内 \(d\)（\(B<d\le B^3\)）、公共模 \(eps/d\)。AR(2) 的十项在 \(\log_A d=.003,.009\) 与各原角的最大值为 \(-.000296+o(1)\)。真项从两个非零整数 \(n,A-n\) 还除数权，中心另还调和高矩，先在此截大再进只给负对数的范。因此
\[
   1_{\mathbb P}(t)\equiv M_B(t)
    -\sum_{\substack{g g'=t,\ g=P^-(t)>B\\ g'\ge g}}1                 \tag{3}
\]
在这个一次量中成立至 \(O_*\)。\(g\) 真素，\(P^-(g')\ge g\) 是反解门；无 \(g|A\) 的新行。

先保**真** \(p\)，对长 \(s\) 用 (3)。若 \(i\ge.16760\)，直接是 AR(1) 的整个 \(s\) 移动，不留修正。以下只需 \(i\in[.166050,.16760]\)。在 \(\tau=\log_A g\le.163\) 的补正中用以下相接整表。记 \(A(m,k,r),D(m,l,r,s_0)\) 恰为 AR(2),(3) 的实际十、八项；位从低到高分别为左 \(X,Y,Z,W\) 与右 \(p,g,g',e\)，本表没有把 \(g'\) 假作素。右比较 \(g\le P^-(g')\) 用真实两列的有限分离。给每行 \((i,\tau)\) 及五原坐标的所有端点，其仿射/凸分量之最大如下：
\[
\begin{array}{c|c|r}
[.003,.02793]&A(12,2,2)&-.000090\\
[.02793,.04615]&A(4,2,4)&-.000088\\
[.04615,.05364]&A(8,3,4)&-.000084\\
[.05364,.10221]&D(8,4,2,9)&-.000094\\
[.10221,.11578]&D(2,9,2,4)&-.000082\\
[.11578,.163]&D(1,2,4,9)&-.003088 .
\end{array}                                                             \tag{4}
\]
\(D\) 取 AR(3) 的 \(7/96\) 分支，各自小 \(\delta\) 的真实降幂与非零差照原，不从数字安全框之外直接援引命题。\(g>A^{.163-o(1)}\) 时 \(g'\le A^{.17055+o(1)}<g^2\) 且其每枚素均不小于 \(g\)，故 \(g'\) **必为一真素**。\(g=g'\) 或 \(p\in\{g,g'\}\) 的行由真 \(\xi^2|A-n\ne0\) 与中心的相应 \(\xi^{-2}\) 调和合，各费 \(A^{1-.16+o(1)}\)。

尚有三素的某个**整格**不满足 (1) 时，取最短那枚 \(r\) 作公共模，左短积及标素皆为 \(X\)，[#530(1)–(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/530-a-left-prime-with-one-right-factor-removes-036.md) 中 \(r_1=1,\ r_2=eps/r\)，故 \(f=\log_A(X_{\rm sc}/r_{\rm sc})\le.003109+o(1),\ \sigma=x\)。除 \(-f\) 外八差（第四以 \(7\sigma/25-h\) 计）依次至多 \(-.130491,-.159870,-.1022596,-.0760057,-.034165,-.309888,-.1235785,-.03890925+o(1)\)。仅 \(F^{-1}\) 不一定省幂：#530 §2 与 #417 §§2–4 的同 \(U\)、大 gcd 和小 \(\delta\) 短周期先从真 \(n,A-n\) 的移位除数矩与调和矩付 \(L^{O(1)}(F^{-1}+L^{-C_1})\)，依次选 \(C_1,C_J\)；绝不对这项损 \(A^\epsilon\)。诱导单位和谱非零仍有固定幂，低导用真 \(X\) 子区间。三素原来 \(g<g'\) 的秩在真实右标签间真有限分离，不给 \(X\) 任意相。于是 (3) 对 \(s\) 只留下 (1) 的**实际** \(\mathcal C(e)\)。

### 2. 已松长右素后，在完整 \(M_B(s)\) 上买短素 \(p\) 的平衡真合数

现在只在另一个尚未剪的 \(\mathcal T(e;1_{\mathbb P},M_B)\) 上动 \(p\)；绝不在 \(\mathcal C\) 内照搬。\(i\le.16778\) 直接用 AR(1) 的 \(p\) 行，允许另一槽 \(M_B(s)\) 的定阶除数权。对其余（可放宽到 \(i\in[.16760,.172850]\)）用 (3)，\(p=g g'\)。\(\tau\le.074\) 时不拆 \(s\)，AR(2) 在相同真实原角、右位次 \(s,g,g',e\) 给
\[
\begin{array}{c|c|r}
 [ .003,.0278]&A(12,2,2)&-.000220\\
 [ .0278,.0475]&A(3,1,4)&-.000168\\
 [ .0475,.0553]&A(9,0,4)&-.000140\\
 [ .0553,.0648]&A(9,0,10)&-.000314\\
 [ .0648,.074]&A(5,2,10)&-.006840 .
\end{array}                                                             \tag{5}
\]
对 \(.074\le\tau\le i/2+o(1)\)，现在才用 \(s=a k,\ a\le B,\mu(a)\)，保 \(k\) 完整非调制整数（允许原光滑实帽）。设
\[
 U=X,\ N=X_{\rm sc},\ M=(YZW)_{\rm sc},\qquad
 \ell=e a g',\quad r_0=g,\quad k=s/a;\qquad
 \lambda=\eta+\log_Aa+i-\tau,\quad \kappa=\pi-i-\log_Aa.
\]
仓口 \(g\le P^-(g')\) 的高模式只给 \(g,g'\)。在给 \(a\) 一份倍格后，\(\mu(a),u(e)\) 与 \(g'\) 标签从实际 \(\ell\) 的因子读，**不可固定每个 \(a\) 后丢 \(1/a\) 再累加**。\(ak\)、\(gg'\) 与原积窗在第一次平方前按原实格磨肩，再在几何上分离为各自低实模；\(k\) 的帽导数至多对数幂。具体固定相邻被乘因子后，区间端点相对宽 \(L^{-C}\) 给 \(O(L^{-C}+1/k_{\rm sc})\) 的倒数和，原 \(n,A-n\) 移位高矩按 #417 §2 / AR §3 支付；涉及 \(n\) 的原两端先在原物理格还。平方依旧在完整 \((YZW,\ell)\) 上，第一正范按 \(\tau(\ell)^{O(1)}\) 的整二阶；没有外 \(a\) 人口。\(U\) 是单枚未扭 S–W 素。

写 \(P_\ell=A^\lambda,R=A^\tau,K=A^\kappa,T=NR,\ F=N/P_\ell,\ H=L^{O(1)}P_\ell R^2K^2/M\)，\(\mathcal V_0=MN^2/P_\ell\)。回到 [#292 §2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/292-inner-divisor.md) 与 #295(3),(5),(6) 的实际推导（不是套其指定五参数盒）：真周期、小导 S–W 和本原大筛、大 gcd/同 \(U\) 原支付分别需 \(P_\ell/N,\ P_\ell RK/M\) 小；\(\delta=(r_1 k_1,r_2 k_2)\le L^{C_1}\) 时 \(\delta|(r_i k_i)\) 以 \(k_i\) 的实际倍数约去，原 \(r_i/\!(r_i,\delta)\) 留在两混尖。此处 \(g>\!A^{.074-o(1)}\) 且 \(X\) 更大，真实单位有幂裕量。第一次 Poisson 的零项就是该真周期；第二次可补两 \(k_i\) 的真正完整剩余，零频需 \(H/K\) 小。#279 的 \(A\) 素孔先去大的真实缩量 \(Z_*|A\) 于原真/周期，余小 \(Z_*\) 在双尖点只费 \(A^{O(\epsilon)}\)。\(U_1-U_2=\ell\delta h_0\ne0\) 后合 \(h_0h\) 的系数与真实 \(r_i\) 两位，按 #292(4) 有 \(\sum |c_{y',r_c,s_c}|^2\lesssim NP_\ell R^2Y'\)，\(Y'\lesssim Y_0=NH/P_\ell\)：给两级因数、非零乘积先读 \(X_i,g_i,h_0,h\)，再由非零差读 \(\ell\)；反向给 \(X_1,\ell,g_1,g_2,y'\) 确定 \(X_2\)。这是在第一真实联合平方之后才用，不需 \((\ell,r_0k)=1\)。#295(3) 的固定指标为 \(A/Z_*\)，真变量是 \(|h h_0|\) 与 \(|j|\lesssim T\)；真实两单位混尖、缩孔及正负号同原。小 Bessel 的互补票由 \(Y'/Y_0,|j|/T\) 的根长吸收。除首次真方差的 \(O_J(\mathcal V_0 L^{-J})\) 外，非零部分有
\[
 \left|\mathcal V_{\ne0}/\mathcal V_0\right|^2
 \lesssim {N^3R^4P_\ell\over A}
       (1+\sqrt A/T^2)(1+TK^2/A).                                      \tag{6}
\]
在真 \(\tau\in[.074,i/2]\) 两端、\(\log_Aa=0,.003\) 与所有原角，\(\log_A(P_\ell/N,P_\ell RK/M,1.5\text{次混合比},H/K,1/H,1/K,R/N)\) 的上界分别为 \(-.002532,-.272594,-.127150,-.186169,-.125068,-.323722,-.079663\)；第三项明指 \(1.5(x+\tau+\kappa)-1\)。式 (6) 的全指数是 \(3x+4\tau+\lambda-1+(.5-2x-2\tau)_++(x+\tau+2\kappa-1)_+\)，最大 \(-.004845\)，已含第一正部可能达 \(+.019824\)。这是真平衡 \(g,g'\) 二波整支的平方节省，非只处理一个频率或一组后选物理样本。先选小 \(\epsilon\) 再合高矩真前门，可得 \(O_*\)。与 (4),(5) 合回即 (2)。

### 3. 原未调 \(-\mu(e)\) 的首量形式与限制

四左仍真、所有右标签尚在时，先将实际 \(-\mu(e)\) 替为
\(B_B(e)=\sum_{a_e|e,\ a_e\le B}(\mu*\mu)(a_e)\)；AR §2 的真实分组 \(g\in[B,\sqrt{2E}]\) 在 #417 内只用完整右 \(ps\) 表及其除数重，不要求其有额外自由整数。故亦可在 (2) 的各表（包括实际三素秩表）**各自**重做；若合开 \(e\) 前已有仅看 \(p,s\) 的 (1) 倍格门，应先定这些格再做，不能把 \(-\mu(e)\) 当未知扭。在主表开 \(M_B(s),M_B(p)\)，照 AR(5) 以 \(a_e a_p a_s>B_J'=\lfloor A^{.00290}\rfloor\) 的真实短积整作 #417 内因子，标 \(ZW\) 中的 \(Z\)，余 \(p/a_p,s/a_s,e/a_e\) 在外。小于等于 \(B^3\)，最小 \(f\) 为 .000196；全中心保真 \(eps\) 而非这三个商的乘积。再依 AR §2 在主表依次改粗 \(W,Z,Y,X\) 并作四份有限容斥，短积门在需要分开的 \(b,e\) 两表前按 log 积一次分离。因而原 \(-\mu(e)\) 首量可写为
\[
 \mathcal T^{\rm seven\,free}_{a_e a_p a_s\le B'_J}
       -\sum_e[-\mu(e)]\,\mathcal C(e)+O_* ,                            \tag{7}
\]
主表的七个实际正整数是四份左容斥长商、\(e/a_e,p/a_p,s/a_s\)，外系数含 \(+(\mu*\mu)(a_e)\mu(a_p)\mu(a_s)\) 和四份左 \(\mu(\delta)\) 原截，单位孔与两个原硬端口未换。这里也可只在未裁原 \(\mathcal T\) 和有界 \(M_B\) 主表分别重付 \(e\) 移动，而不必用三素已得的任何谱结论。这里应区分两种不同的等式：

1. **一份给定的 \(p,s\) 原物理格。** (2)、(7) 正是这个命名上的系数一；写成 \(\rho_1<\rho_2<\rho_3\) 时，只加使 \(p=\rho_j,\ s=\prod_{h\ne j}\rho_h\) 落本格的实际位置 \(j\)。不在单格把它乘三，也不在删去部分 \(p\) 后作下一条还原。
2. **同一原 \(X,Y,Z,W,b,e\) 格，合完整的 \(p,s\) 细分。** [原规约及不重计证明](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/e206a46852ea7fdadf9fb8c8c2b365a652444366/collab/dot/2026-12-16-first-box-handoff.md#L5069-L5144) 的 PQ 与 PQR 权都是 \(-\mu(e)(\log(YZW))\log b\)，各原 \(b\) 只计一次。将出现在 (1) 的三个真素和 \(X\) 放在同一套互不交整格，标签之间平局以原整数次序断；矩形交乘 \(s=t_1t_2\) 的边界仍取真正的积。所有三元组的最小枚 \(>A^{.166050}\)：在 (1) 内 \(X_{\rm sc} L^{-C_J}>A^{.166050}\) 留固定幂余量。反过来原 PQR 的每一枚至多 \(A^{.499592-2(.166050)+o(1)}=A^{.167492+o(1)}<A^{.16760}\)，三种 \(p=\rho_j\) 全在原 PQ 的 \(p\) 范围；对应的 \(s>\!p\)，\(ps=b\)，其余两素定序后唯一。原 PQR 不满足 (1) 的整个部分，可在原三真素父用 §1 的同一 #530、同一 \(u(e)\) 先付，仍是 \(O_*\) 的 \(\ell^1_e\) 误差；若细分代表相差常数，用同一三个具名槽决定 (1)，窄过渡只在令 \(F\gg L^{C_J}\) 的有号整格回付。因此在固定 \(e\) 的三素表中，三份修正合为完整 PQR 的三倍（至该 \(\ell^1_e\) 误差），而原 PQR 仅一次。记 \(\mathcal P_3\) 为乘回 \(-\mu(e)\) 的一次原 PQR 表，\(\mathcal F_7\) 为上式七自由表合回所有原 \(p,s\) 位置，则 **PQ 本身**等于 \(\mathcal F_7-3\mathcal P_3+O_*\)，**PQ 与 PQR 的原有号合量**等于 \(\mathcal F_7-2\mathcal P_3+O_*\)，而非直接全抵。若使用同盒 PQR eightjoint（06:45:30.429819Z）(1) 已写明的八自由表 \(\mathcal F_8\)，可在完整 \(\mathcal P_3\) 上再作其全部原换权，得到 \(\mathcal F_7-2\mathcal F_8+O_*\)；这里不把两个母的频率窗或谱字交叉。

若仅在首量拆 \(\log b=\log p+\log s\)，三份 **\(\log p\) 部分**的修正与原 PQR 的 \(\log b\) 确实同权逐三元组相消；三份 \(\log s\) 的总权却是 \(2\log b\)，仍保原命中与自身的单位参照。这份有号量以及七自由普通主表均未证小。

---

### 31.16 四个恒向来源：付全部三个以上的大左因子，原命名正行还回真素

固定充分大偶数 \(A\)，沿 sixprimephysicalcomparison（PC，09:09:11.230559Z）(1)–(3) 的四个**未扭、未重新选号**的物理首量及同一硬窗，\(O_*=O_K(A\log(2A)^{-K})\) 对任意固定 \(K\)。原 \(X,Z,W,P,s_1,s_2\) 为真素，\(M=u c\rho\asymp PE,\ U_B(M)=u\le A^{.003},\ \rho>(M/u)/\lceil A^{.0638}\rceil\) 素，\(c=1\) 或 \(A^{.0355}<c<\lceil A^{.0638}\rceil\) 的一枚素；\(Q_{\rm ar}=s_1s_2 M\)，\(q=\pi+\eta\) 为其尺度指数。\(n=XY'ZW,\ Y'\) 是原 \(z_0\)-粗左位，\(h=U_{A^{.0180}}(Y')<A^{.0016},\ H=Y'/h\)。保留 PC 的真 \(\mu(u)\)、\(\log(Y'ZW)\log(Ps_1s_2)\)、原单位参照和实际 \(M/P\) 窗；每 \(P^{-1}\) 表先固定 \(P\) 后调和还，\(1_{P=\rho}\) 表不先给 \(P\)。下面两类一阶有号误差各 \(O_*\)，依 PC 列明的上游及 [#528(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 所用 #520–527 书面分析输入；不作 Lean 断言。

交换两个未标右素的名称使其**尺度**指数 \(i\le j\)；\(p=\log_A P_{\rm sc}\)，\(i+j+p=\pi,\ \min(i,j,p)\ge .166050\)。\(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm .000010,\ w=1-x-y-z\)。定义
\[
 b_1=i+j-w+.000151,\qquad b_2=q-j-w+.000005,\qquad
 {\cal B}=(.0455,b_1)\ \cup\ (.1055,b_2).                              \tag{1}
\]
在 PC(3) 的同一 \(\Sigma_i\) 中可只留：
\[
 \begin{cases}
 Y'\text{ 真素},& b^\flat=s_1s_2\rho\le\sqrt A,\quad e^\flat=uc\le A^{1/16},\\[2pt]
 H\text{ 真素，或 }H=r_1r_2,\ r_1\le r_2\text{ 真素},\
                 \log_A r_1\in{\cal B}+o(1),&\text{其余}.
 \end{cases}                                                            \tag{2}
\]
第二行的 \({\cal B}\) 随同一右三角而动；\(o(1)\) 仅原独立实格的尺度误差。第一行是两个实际整数的不等式，含原 \(P=\rho\) 的**全部**正拷贝（此时 \(b^\flat=P s_1s_2\)、\(e^\flat=M/P\)）。因此除原真四素输入外，三份 \(1/P\) 修正中未消去的粗左查验已压至至多两枚 \(>.0180\) 指数的大素。第二行未估 \(H\) 真素或缺口内的双素，也不把 \(P=\rho\) 视作一个独立命中。

### 1. 原 \(e^\flat,b^\flat\) 回到短素估计的合法区间

先在 PC §1 得到 \(c=1\) 或一枚真素而**左中因子尚未剪**的表上工作。\(b^\flat\) 可按除数恢复 \(s_1,s_2,\rho\)，三枚大素的重数至多 \(3!\)；\(e^\flat\) 中由小素部唯一读 \(u,c\)。右秩、\(M/P\) 与其他原硬比较可以照 PC §1 及 #306 §4 在两真右列间分离，\(\mu(u)\) 仍在小模列。\(P=\rho\) 时 \(P\) 是大模内部标签，不增加外面的素数人数。两硬门直接加在各自一列。取 [#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 的短素档 \(z_0<d\le A^{.13938}\)、两任意整数模 \(b^\flat,e^\flat\)；其单位中心用的是 \(\phi(b^\flat e^\flat)\)，不假两模互素。

若 \(Y'\) 合数，必有 \(d\le\sqrt{Y'}\le A^{.13767}\) 的素因子。为使 #484 中的该素**不受高 Fourier 调制**，将 \((z_0,A^{.13767}]\) 拆成 \(O(\log A)\) 个不交倍区间。先可删 \(Y'\) 被某 \(d^2,\ d>z_0\) 整除的行：\(n\ll A\) 中这些数的个数 \(O(A/z_0+\sqrt A)\)；对 \(n\) 及真实非零 \(A-n\) 的移位除数高矩用 Cauchy，中心先用调和除数矩，代价 \(O_*\)，也适用于恢复标记后的平方因子。对余下每个合数取首个有素因子的区间 \(I\)，写 \(Y'=d m'\)；令该区间内的全部素因子都可标记，系数取 \((1+\omega_I(m'))^{-1}\)，恰有加权重数一。更早区间无素的门留在 \(m'\)。无需限制 \(d\le\sqrt{Y'}\) 的逐行条件：只要求 \(d\) 在上述短池，真素 \(Y'\) 远大于全池，任一合数必入池。此时外左 \(XZ Wm'\) 的权除数有界，\(d\) 是原素区间；物理边界先用原相对对数格和两端移位/调和矩付，不对负责 S–W 的素施高扭。#484 给出第一行中所有复合 \(Y'\) 的整有号估计。只有在该行之外才使用 PC §2 的 \(h<A^{.0016}\)。其 PC(5),(6) 仍可在这两个右门的补集重做：\(u,c,\rho\) 皆由 \(M\) 读出，所需仅有限个产品比较及原硬区间分离。这避免把两次有号估计误作子集单调。

### 2. 不动 \(M\) 的三条模列，及七段真实左因子

在第二行写 \(a\mid H,\ g=\log_A a\)。只须下列两种 \(a\)：一枚真素；或两枚指数在 \((.0455,b_1)+o(1)\) 的真素之积。令 \(V'=Y'/a\)。不把 \(M\) 中的 \(\rho,c,u\) 拆开使用；真模仍是 \(s_1,s_2,M\)。对下表每一行，在其注明的原归一中得 \(O_*\)。
\[
\begin{array}{c|l|l|l}
 &g\text{ 的区间}&\text{短左及标记}&\text{原独立模分法}\\ \hline
1&[.018,.026]& aZW,\ Z& \#417:\ t=1\\
2&[.026,.0455]& XV',\ X& {\rm L}:\ (Q_1,Q_2,Q_3)=(s_1M,s_2,1)\\
3&[b_1,.060]& aW,\ W&\#417:\ t=M\\
4&[.060,.064]& aZ,\ Z&\#417:\ t=M\\
5&[.064,.1055]& Xa,\ X&\#528:\ t=s_1s_2\\
6&[b_2,.125]& aW,\ W&{\rm L}:\ (Q_1,Q_2,Q_3)=(s_1M,s_2,1)\\
7&[.125,.13767]& XaZ,\ Z&\#417:\ t=1 .
\end{array}                                                             \tag{3}
\]
\({\rm L}\) 是 [Lichtman Prop. 5.2, Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20)，逐给定 \(A\ll (NM_{\rm left})^{1+\epsilon}\)。在 #417/#528 的行，公共模为 \(Q_{\rm ar}/t\)；\(t=1\) 时其完整辅助频率或进程照原定义，若给出的实际短内模等于一时，保留唯一的真实模值和其自身的单位参照。对 (1) 的 \(i,j\) 互换只调右表标号，不动 \(P\) 的原秩。三个右模各自的原像皆除数有界，且事先留原 \(A\) 单位条件。这里也可以在已用 (2) 第一行的右门补集上运行：\(s_1s_2\rho\) 由 \((s_1,s_2,M)\) 给出，\(uc\) 只是 \(M\) 内标签，分开一条真乘积比较即够；参照一直与原 \(Q_{\rm ar}\) 共用。

说明使用主体估计为何不要求每个新左素 \(>A^{.1336}\)。在标 **#417** 的四行，\(a\) 均为单素；短积中各素都比其 \(F=N/P_\ell=A^{f+o(1)}\) 大固定幂，其中 \(N\) 为短左尺度、\(P_\ell\) 为公共模尺度。在标 **#528** 的行，若 \(a\) 为双素积，两素各 \(>A^{.0455-o(1)}\)，而整个第五行 \(f\le .043872+o(1)\)。在两篇原第一平方的小 \(\delta\) 段，故 \(U_1-U_2=\ell\delta k\ne0,\ k\ll F\) 和原 \((U_1 U_2,\ell\delta)=1\) 排除一切共有素。模 \(j\) 的诱导单位孔直接用每个非平凡 \(d_0\mid U\) 至少 \(A^{.018-o(1)}\) 的两倍数人口（#417 §2 原和式以 .018 代 .1336）；短积标签数有界。固定右因子只删 \(O(LN A^{-.018+o(1)})\) 个短左。低导在表中的原 \(X,Z,W\) 上作区间 S–W，非标端可带模长有界的分离权；频率标的 Mellin 或 Fourier 分离要在这次 BDH 之后、或保持真子区间。后续 #417 只用标出的真素长度与下列四个原式，#528 §3 只需原本原位置及内列四阶筛（依书面 #520–527）。\({\rm L}\) 的两行不要求 \(V'\) 为素：先固定 \(V'\) 或 \(a\)，使用 \(X\) 或 \(W\) 的原 S–W 和单位孔，再合卷积，固定任一整数的标记大素表示有界。按 PC §2、[#402 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/402-the-balanced-point-as-an-integer-sum.md) 的真移位/调和矩先截到对数幂，若任一原列为除数有界，不以小幂消负对数。

选真因子不需要假定各候选彼此独立：\(H\) 每个素因子 \(>A^{.0180}\)，故含重至多 15 个。按实际个数、依序的有限标签位置写 \(H=\prod h_i\)（同尺度的重复素可先用原 \(n\) 的大素平方除数支付并还原）。将各 \(h_i\) 及原素槽放进相对 \(1+L^{-C}\) 格；15 固定，只费对数幂。每个格按确定次序先取一个可用的单因子；若无，再取两枚落在第一缺口的素，按位置选一对。替换 \(a,V'\) 后，比较各 \(h_i\) 的大小只涉及非 S–W 的这些因子，可有限 Fourier 分离；\(\alpha_{U}\) 的三个以内真素各在自己的区间，未标槽可带模长一的相：第一次平方的诱导和 S–W 如上；互素后第二次 Cauchy 只用未标槽除数重数上包。或在同小格用对称有序标签及固定的阶乘还原，完全无需对标记大素 \(X,Z,W\) 乘高频。若格恰过 (1),(3) 的切点，按代表点择父，原各行的严格裕量可容 \(o(1)\)；最终只在 (1) 加所述尺度误差。由此 (3) 是对每一族的**有号**相加，未从正计数的小子群倒推整个原量。

### 3. 同一右三角的认证和三素排除

在 #417 四行置 \(\nu=\log_A N,\ \sigma=\log_A S_{\rm mark},\ q_t=\log_A t_{\rm sc},\ f=\nu+q_t-q,\ h_0=2q+f-1\)。逐项用 [#417(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的四差 \(.00015-f,\ 2f+h_0-\sigma+.0002,\ q+1.25f+\sigma/2-.7498,\ q+f+1.5\sigma+\max(0,(10\sigma-27h_0)/134,(20\sigma-67h_0)/134)-.9998\)。再列混合票与短因子不共的票 \((1.5(q+f)-1,\ f-g)\)。原第 1、3、4、7 行的六个上界依次为
\[
\begin{array}{c|rrrrrr}
1&-.015146&-.082700&-.021540&-.001820&-.123049&-.002624\\
3&-.000001&-.127324&-.0332195&-.002877&-.141568&-.049010\\
4&-.001852&-.130376&-.041390&-.017692&-.146857&-.056536\\
7&-.005184&-.098596&-.028155&-.007112&-.130987&-.119586 .
\end{array}                                                             \tag{4}
\]
在两 \({\rm L}\) 行设 \(l=\log_AQ_1=i+p+\eta=q-j,\ r=j\)，\(Q_3=1\)。四差为 \(l-\nu,\ 2\nu+r-1,\ \nu+l+5r+7/32-2,\ \nu+l+5r+(7/16)(\nu-r)-2\)。原第 2、6 行分别不超过
\[
 (-.000618,-.001696,-.134578,-.244865625),\qquad
 (-.000005,-.016328,-.141894,-.255382375).                             \tag{5}
\]
第 5 行 \(s=i+j,\ \nu=x+g,\ f=\nu+s-q,\ h_0=\nu+s+q-1\)。#528 的
\[
 (-f,\,2h_0-s,\,3h_0-2\nu,\,1.5(\nu+s)-1,\, f-.0455)
 \le(-.000890,-.000646,-.043872,-.092275,-.001628).                    \tag{6}
\]
这些数均在五个原坐标分别取端点、\(w=1-x-y-z\)，再令有序三角 \((i,j,p)\) 遍历 \((m,m,\pi-2m),(m,\pi-2m,m),((\pi-m)/2,(\pi-m)/2,m)\)，\(m=.166050\)。每行最后令 \(g\) 分别等于表中两个端点；它们在同一三角内皆仿射。所有误差为仿射函数或仿射函数的最大值，足以查顶点。

现在若没有一个单素因子可用，\(H\) 每个大素要么在 (1) 的两缺口，要么指数 \(>.13767-o(1)\)；后一种至多一枚。第一缺口若出现两次，二素乘积指数在 \([.0910,.101326]+o(1)\)，整个落第 5 行。其余至多一个第一缺口。若尚有至少三枚：没有第一缺口时三个 \(>.1055-o(1)\)；若其中有一枚 \(>.13767-o(1)\) 并有第一缺口，则总指数至少 \(.0455+.1055+.13767>.275298\)。剩唯一候选是一小缺口加两大缺口。在同一原三角中 \(i+j\le2j\)，所以
\[
 b_1+2b_2
 \ \le\ 2q-3w+.000161,\qquad
 \max_{\rm true\ box}\{2q-3w+.000161-y+.0016\}=-.000031 .             \tag{7}
\]
这与 \(\log_A H\ge y-.0016-o(1)\) 相矛盾。有四个以上素时，若第一缺口至多一枚，其余至少三枚都 \(>.1055-o(1)\)，也直接不可能。故对任意 \(c\) 所余必满足 \(\Omega(H)\le2\)；若 \(\Omega(H)=2\)，其较小素 \(\le\sqrt H\le A^{.13767}\)，必须在 (1) 的两缺口中。这给出 (2)。所付的是这些真实普通一阶子源，不是它们的人口比例；余下真四素的 \(P=\rho\) 表与三份 \(1/P\) 的中心关联仍未证小。


---

### 31.16 四个恒向来源：解开平方根限制，非平凡中模的两个左双素缺口全部付掉

固定充分大偶数 \(A\)。记 \(L=\log(2A)\)，对每个固定 \(K>0\) 令 \(O_*=O_K(AL^{-K})\)。沿 sixprimephysicalcomparison（PC，09:09:11.230559Z）(1)–(3) 及 sixprimeleftmultiplicity（LM，09:20:54.609437Z）(1)–(7)，在**同一未调制的四个一次量** \(\mathcal S_0,\mathcal S_1,\mathcal S_2,\mathcal S_3\) 及同一硬窗下工作。保留 \(M=uc\rho\asymp PE,\ u=U_{A^{.0275}}(M)\le A^{.003},\ c=1\) 或 \(A^{.0355}<c<\lceil A^{.0638}\rceil\) 的一枚真素，\(\rho>(M/u)/\lceil A^{.0638}\rceil\) 真素。真右伙伴仍为 \(s_1,s_2\)；三原素 \(s_1,s_2,P\) 尺度指数 \(i\le j,p\)，其中 \(i+j+p=\pi,\ \min(i,j,p)\ge .166050\)，只给两个伙伴按尺度重命名，不改实际素的原秩。真左 \(X,Z,W\) 不放，\(Y'\) 是 PC 的 \(z_0\)-粗数，\(z_0=\exp[L/\log^2(2L)]\)，\(h=U_{A^{.018}}(Y')<A^{.0016},\ H=Y'/h\)。\(n=XY'ZW,\ D_Q=1_{Q\mid A-n}-1_{(Q,n)=1}/\phi(Q)\)。两个新模只是原整数的因子：
\[
 b^\flat=s_1s_2\rho,\qquad e^\flat=uc,\qquad
 Q=b^\flat e^\flat=s_1s_2M,\qquad
 a=\log_A(e^\flat)_{\rm sc},\quad\beta=\log_A(b^\flat)_{\rm sc}=q-a+o(1).       \tag{1}
\]
\(q=\pi+\eta,\ (x,y,z,\pi,\eta)=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z\)。原 \(P=\rho\) 的三份有真实 \(1/3\)，三个 \(1/P\) 的加权表无这个因子。每份保其 \(\mu(u)\)、对数权、实际 \(M/P\) 及 \(\phi(Q)\)，没有对 \(A\) 求均值。

**所付与所余。** 在 PC(3) 只须保以下实际有号物理表：
\[
\begin{array}{c|l}
 b^\flat\le\sqrt A & Y'\text{ 自身为真素（现在不要求 }e^\flat\le A^{1/16}\text{）}\\
 b^\flat>\sqrt A,\ c>1 &H\text{ 为一枚真素}\\
 c=1 & H\text{ 为一枚真素，或 LM(1),(2) 规定的两个缺口中的真实双素。}
\end{array}                                                                  \tag{2}
\]
\(c=1\) 时实际 \(b^\flat\gg A^{q-.003+o(1)}>\sqrt A\)。特别地，\(c>1\) 的**整个**剩余双素支（不限自然密度、\(e^\flat\) 或 \(b^\flat\) 是否落在旧小模框）为 \(O_*\)。此外在这同一余表，取 \(r\) 为 \(s_1,s_2,\rho\) 三枚中按尺度最短者（同尺度按标签），只需保
\[
             h_{\rm sc} X_{\rm sc}< r_{\rm sc} L^{C_K}.                        \tag{3}
\]
例如含 \(h\) 的行统一有 \(h\le A^{.000683+o(1)}\)；若 \(r_{\rm sc}/X_{\rm sc}<z_0 L^{-C_K-2}\)，必 \(h=1\)。未估真正素数 \(Y',H\) 所留的四个恒向相关，也未估 \(c=1\) 的两道双素缺口。用 PC、LM 已说明的书面上游；下文新增使用原 [moments/001(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的完整 \(K/\mathfrak q\) 票，不是把 [#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 的公告范围往外推，也不是新的 Lean 定理。

### 1. 低 \(a\) 的两个物理短积

LM 的真双素 \(H=dv\)，\(d\le v\) 真素，\(\xi=\log_A d_{\rm sc}\) 在
\([.0455,i+j-w+.000151]\) 或 \([.1055,q-j-w+.000005]\) 的原尺度范围上（临界的 \(o(1)\) 由严格余量容许）。只在 \(c>1\) 讨论，故 \(.0355+o(1)\le a\le .0668+o(1)\)。在 \(a\le .0520\) 取 [Lichtman Prop.5.2, Def.2.1](https://arxiv.org/pdf/2309.08522#page=20) 的真三模
\[
             Q_1=s_1s_2uc,\qquad Q_2=\rho,\qquad Q_3=1 .
\]
第一缺口短左列 \(Xhv\)，以 \(X\) 作 S–W；第二缺口取 \(Wd\)，以 \(W\) 作 S–W。其余左积是原长列，自身 \(A\)-单位与粗度都照旧；正行 \(P=\rho\) 就是第二模的同一枚素，负行才先定 \(P\) 再还 \(\sum 1/P\)。任一右表中的原像仅除数有界；先从 \(n,A-n\ne0\) 的真实移位除数矩及中心的调和矩把异常大权截掉，不给最终负对数乘任意小幂。\(h,v,d\) 的真实位置一旦分开，不需给负责 S–W 的 \(X,W\) 高扭；硬物理肩由原相对 \(1+L^{-C}\) 格、多项式长槽实际占位和移位矩先付。余下 \(u,c,\rho,s_i\) 间的实际秩、\(\rho>(M/u)/\lceil A^{.0638}\rceil\)、原左右比较与 \(\mu(u)\) 可在各自列内或按 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 在实际右列间分离。LM 缺口是**已定右原格**的尺度选择；短 \(d\) 仅需一个独立固定倍区间或其子区间。\(P^-(h)>z_0\) 及每个新增左位的有界标记保证了短列的粗度及实际表示控制。

置 \(l=i+j+a,\ r_2=p+\eta-a,\ \nu=x+y-\xi\) 或 \(w+\xi\)。Lichtman 的四差 \(l-\nu,\ 2\nu+r_2-1,\ \nu+l+5r_2+7/32-2,\ \nu+l+5r_2+(7/16)(\nu-r_2)-2\)，逐项上界为
\[
 \begin{array}{c|rrrr}
 1&-.005201&-.014490&-.049254&-.179538\\
 2&-.002988&-.015796&-.049907&-.1804766875 .
 \end{array}                                                            \tag{4}
\]
因此扩出 \(\ell=1\) 的低 \(a\) 区不宜一律用方差；这里两道缺口都在原一次量上直接付。

### 2. \(b^\flat\) 可过平方根的真实方差

其余记 \(B_s=(b^\flat)_{\rm sc}, F=(e^\flat)_{\rm sc}, N=d_{\rm sc}, M_0\asymp_{\log} A/N\)。暂时 \(d>z_0\) 可是被标记的任一真素。写 \(e^\flat=\ell j_0\) 取两张**不同的整列**：第一种 \(\ell=1,j_0=e^\flat\)，第二种 \(\ell=e^\flat,j_0=1\)。令 \(P_\ell,J_0\) 是各自尺度，\(a_l=\log_A P_\ell,\ \tau=\log_A(NJ_0),\ T_0=NJ_0\)。按 #484 §§2–4 先在 \(m,\ell\) 方差，\(m\) 是除去 \(d\) 的全部左长源，外权允许除数包络。取辅助素数 \(=1\)。因 \(Q_{\rm sc}/M_0=A^{q+\xi-1+o(1)}\) 小固定幂，混合项各换成自己的真单位中心；同一真素及大 \(\delta=(b_1 j_{0,1},b_2 j_{0,2})\) 用两份真 \(|A-d_i m|\) 的**对数**移位矩，花 \(L^{O(1)}(P_\ell/N+1/\Delta)\)，\(\Delta=L^C\)。小 \(\delta\) 的完整相容周期是 \(([Q_1,Q_2])^{-1}(1_{\ell\delta\mid d_1-d_2}-1/\phi(\ell\delta))\)，原短素 S–W 和大筛给任意负对数；\(P_\ell=1\) 时即便 \(N\) 接近 \(z_0\) 也只测对数模，另一张 \(P_\ell/N\) 有固定幂余。这里 \(d_i\nmid A\)，删其整除真实 \(b_i j_{0,i}\) 的标签只动 \(O(L)\) 个。以上没有假定 \(B_s^2\le A\)。

小 \(\delta\) 的两个共同因子要分别约：\(g_i=(j_{0,i},\delta),\ c_i=\delta/g_i,\ b_i=c_i v_i,\ R=d_2(j_{0,1}/g_1),\ S=d_1(j_{0,2}/g_2)\)。沿 #484(8),(9) 保完整 \((Rv_1,Sv_2)=1\) 及 \(f=(d_1-d_2)/(\ell\delta)\ne0\)。([moments/002(6)–(13)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/moments/002-reducing-the-left-cofactor-to-one-prime.md)) 原 \(m\)-Poisson 的归一 \(M_0/[\ell b_1 j_{0,1},\ell b_2 j_{0,2}]\)、\(A h_0/(d_1[\cdots])\) 实相及 \(Af h_0\,\overline{R v_1}/(S v_2)\) 均不因 \(B_s\) 上升而改。分离两个 \(v_i\) 的光滑帽再在这两列上平方；真实 \(\beta_{c_i v_i}\) 在正方外，其余各标签在方内，两份 \(R,S\) 用同一着色使所有跨色互素。记
\[
 E_0=B_s^2/A,\quad \epsilon_0=\log_A E_0=2\beta-1,\quad
 H_0\asymp_{\log}E_0 T_0 F,\quad Z\asymp_{\log}T_0^2,\quad
 Y_0=N H_0/P_\ell\asymp_{\log} E_0 Z,\quad K_0\asymp_{\log}E_0 T_0^4 .
\]
\(H_0\) 取真 Fourier 截断；为空则已足。若 \(X_i=R_iS_i\asymp_{\log}Z,\ y'=f_1 h_1X_2-f_2 h_2X_1\)，平方目标是 \(\mathcal D=B_s^2T_0^4\)。两个可核的改处如下：

* 完整整数 \(y'=0\)：约分分母 \(X_i/(X_i,f_i)\) 中真保两枚不同短素（\(d_i\perp f_i\) 由异素），再从非零素差读 \(\ell\)，对 \((f_i,X_i)\) 及 \(j_{0,i}\) 按除数还原。002(9) 给相对 \(\mathcal D\) 的 \(A^{o(1)}H_0/T_0^2\)，指数 \(\epsilon_0+a_l-\xi\)。非零 \(y'\) 上 \(v_1\)-Poisson 的零频用原 \(S(0,A y'\bar r;s v_2)\)，\(\sum_{v_2\asymp_{\log}B_s}(v_2,Ay')/v_2\ll A^{o(1)}\)；另有 \((s,Ay')/s\le1\)。002(12) 给相对 \(A^{o(1)}H_0^2/B_s\)。两次零项不是同一张票。
* \(y'\ne0\)：固定两组非频标签的同值重数 \(\ll 1+Y_0(X_1,X_2)/Z\)；给 \(X_2\) 求和 \(X_1\)，只需 \(A^{o(1)} Z(1+E_0)\)。给 \(r=R_1R_2,s=S_1S_2\) 拆 \(rs=X_1 X_2\) 仍只软多；\(\sum_{\rm 非频标签}1/|f_i|\ll A^{o(1)} Z P_\ell/N\) 如 002(10)，用真非零 \(d_1-d_2\)。固定 \(h_1\) 后 \(h_2\) 在 \(1+K/(|f_2|Z)\) 个值内，故原真实 \(K\)-胞的 \(\sum_{r,s}\Vert c_{\cdot,r,s}\Vert_2^2\) 仅比 002(10) 多 \(1+E_0\)。另在 001(1) 取真 \(\mathfrak q=rs\asymp_{\log} Z^2,\ D_{\rm out}\ll_{\log}s,\ K\ll_{\log}K_0\)，其 \( (1+K/\mathfrak q)^{1/2}\ll_{\log}(1+E_0)^{1/2}\)，谱界**平方**后另缴 \(1+E_0\)。\(D_{\rm out}^2/\mathfrak q\ll_{\log}1\)；实际 Bessel 尺度平方 \(\asymp_{\log}(K/K_0)(D_{\rm out}/s)\)，(001) 的 \(Z_{\rm Bes}^{-2\vartheta}\) 由这两个真实短端计，\(K_0^{2\vartheta}/H_0\) 的低端并未抹掉。由 002(13) 的推导（在其末次用 \(E_0\le1\) **之前**），\(|\mathcal W_{\ne0,\ne0}|^2/\mathcal D^2\le A^{G+o(1)}\)，其中
\[
 G=-1+\vartheta+6\tau+2a+(1/4-2\tau)_+
      +2(\epsilon_0)_+
      +\max\{\epsilon_0,\ 2\vartheta\epsilon_0+(8\vartheta-1)\tau-a\},\qquad
      \vartheta=7/64 .                                                    \tag{5}
\]
两份截断后 \(v_i\) 的原尺度可以相差 \(\Delta\) 的幂；与 #484 §4 完全相同，第二次 Poisson 的频率上界及光滑分离仅改对数幂。没有在 \(E_0>1\) 时偷用短差只一代表或只取无条件短谱窗。

### 3. 两模互换的证书，及真实小素的进入顺序

对 §1 两缺口当 \(a\in[.0520,.0668]\) 分别用 \(\ell=1\) 和 \(\ell=e^\flat\)。再取 \(a\in[.06245,.0668]\)、\(\ell=1\)，允许 \(z_0<d\le A^{.0016}\)。按同一原五维每维两端，及 \((i,j,p)=(m,m,\pi-2m),(m,\pi-2m,m),((\pi-m)/2,(\pi-m)/2,m)\)，\(m=.166050\)，再取本行 \(a,\xi\) 区间的两端，所有界均是仿射函数的最大值或其和，故足够。令 \(\eta_H=\epsilon_0+\tau+a\)。上述三行 \((a_l-\xi,\ q+\xi-1,\ \epsilon_0+a_l-\xi,\ 2\eta_H-\beta,\ G)\) 的最坏数为
\[
\begin{array}{c|rrrrr}
\text{第一缺口}&-.045500&-.388039&-.026904&-.147980&-.048177\\
\text{第二缺口}&-.038700&-.326479&-.034904&-.143660&-.031945\\
z_0<d\le A^{.0016}&0&-.437102&-.002304&-.246106&-.244429 .
\end{array}                                                              \tag{6}
\]
各数按原精度取整，第一列最后的 0 是实际 \(1/N\le1/z_0\)，只在已明列的**对数损**处用，此外 \(y'=0\) 尚有严格的 \(-.002304\)。余量吸收真实独立倍格端与对数尺度惯例。

进入顺序如下。先在 PC 的右形 \(uc\rho\) 已定、左中因子未剪时处理 \(a\ge.06245\)。若 \(Y'\) 有素 \(z_0<d\le A^{.0016}\)，如 LM §1：去任何这样 \(d^2\mid n\) 的行（人口 \(O(A/z_0+\sqrt A)\)，真非零移位与中心各自用固定对数矩），第一占用的普通倍区间 \(I\) 的权 \(1/(1+\omega_I(Y'/d))\) 在非标左列。故 (6) 第三行支付全部这类 \(Y'\)，无需先切会看 \(d\) 的 \(h\)；余下原 \(Y'\) 只有素 \(>A^{.0016}\)。在此状态重做 PC §2 的前缀和 LM 的左因子分组，它们在非标槽上可保这条**逐因子**的门，因此 \(h=1\)。原 LM 第一物理行可以整付；在其补集上应用 (4)、(6) 的前两行，所余双素全付。此时当 \(e^\flat>A^{1/16}\) 必属该高 \(a\) 状态，而当 \(e^\flat\le A^{1/16}, b^\flat\le\sqrt A\) 已是 LM 的整行；这证明 (2) 第一行的完整硬上限。也可按右侧互不重叠的实际 \(a\) 格先选母，\(.06245<1/16\) 的固定重叠足以容格宽。

在 \(a<.06245\) 及 \(c>1\)，只在 LM 未付的两种 \(H=dv\) 余表做 (4) 或 (6)。\(d\le A^{.11223}\) 与 \(v\ge A^{y-.0016-.11223+o(1)}\) 的尺度分开，故标小素唯一；\(h,v\) 在另一列，\(h\) 的全部素 \(\le A^{.018}\)，累计小部的门不切 \(d\)。不需在已经加总的有号表上删一个未重付的子集。未改 \(c=1\) 行。

最后在**当前**剩余物理表作 (3)。置 \(U=h X,\ m_0=H ZW,\ \ell=r,\ t_R=Q/r,\ N=U_{\rm sc},\ f=\log_A(N/r_{\rm sc})\in[0,.006772+o(1)]\)（仅对 \(N/r_{\rm sc}\ge L^{C_K}\)）；\(\rho\) 的最低指数 .160936 是 PC(7) 之前的原界。固定 \(h\)，\(X\) 仍真未扭标记，小导子先在其原素区间用 S–W；\(h\) 从 \(U\) 的完整 \(\le A^{.018}\) 部唯一读出。用 [#417 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的原第一次平方和 PC §1 同一粗素孔：两不等 \(U_i\) 的实际共素 \(l_0>z_0\) 必在已知 \(U_1\)；共同的 \(\ell,\delta\) 为 \(|A-m_0U_1|>0\) 的除数，\((l_0,\ell\delta)=1\)，另一 \(U_2\) 只有 \(O(1+N/(r_{\rm sc}\delta l_0))\) 个原整数。两份 \(\tau(|A-m_0U_i|)^C\) 对称平方后只用移位/调和**对数**矩；诱导非单位与 \(U\) 本身的 \(O(L^C/z_0)\) 同先按其真实素因子合。整真周期、相同 \(U\)、大 \(\delta\) 花 \(L^{O(1)}(r_{\rm sc}/N+1/\Delta)\)，前者不是给任意小幂的票。剩互素后 \(h\) 在非零差除以 \(\ell\delta\) 的模上是单位，标记的真实 \(X\) 正好进原第二平方。记 \(\sigma=x,\ h_0=2q+f-1\)，#417 的对角、同素和异素谱（用原安全垫），以及混合项，在 \(0\le f\le .006772\) 的保守上界是
\[
 (-.022976,\ -.096983,\ -.182568,\ -.147895)+o(1).                    \tag{7}
\]
从固定 \(C_1\) 的公因子截点 \(\Delta=L^{C_1}\) 再选 \(C_K\) 即足；#417 的 \(f\ge.00015\) 这一标题条件没有被当作真实绝对门。内模 \(t_R\) 的 \(\beta\) 可保存所有未测右素及真实 \(1/P\) 或 \(P=\rho\) 标签；跨 \(\ell,t_R\) 的比较仍按 (4) 前的同一规则放入原方差之前。若 \(c=1\) 的残余两素左小槽须看 LM(1)，先定各自原尺度格再施本票。\(r_{\rm sc}\le(s_1s_2)_{\rm sc}^{1/2}\le A^{(\pi-.166050)/2+o(1)}\)，故 (3) 给 .000683。取得的是原物理单次相关的删段，不由剩下真正互不相同的素推断独立性。

---

### 31.16 四个恒向来源：三模同一次方差去尽左小素，整数修正只余一窄型

固定同一充分大偶数 \(A\)，\(L=\log(2A),\ O_*=O_K(AL^{-K})\) 对任给 \(K>0\)。用 PC=sixprimephysicalcomparison (1)–(3)、LM=sixprimeleftmultiplicity (1)–(7)、UM=sixprimeunbalancedmoduli 最终 09:32:07.853689Z (1)–(7)。实际 \(M=uc\rho\asymp PE,\ u=U_{\lfloor A^{.0275}\rfloor}(M)\le A^{.003}\)，\(c=1\) 或区间 \((A^{.0355},\lceil A^{.0638}\rceil)\) 的真素；\(\rho>(M/u)/\lceil A^{.0638}\rceil\) 真素。保原 \(\mu(u)\)、三个真右素的各自秩 \(P,s_1,s_2\) 及 \(\mathcal W_i\) 全部硬窗。尺度指数 \(i\le j,p\) 按伙伴及所指 \(P\) 取，\(i+j+p=\pi,\ \min(i,j,p)\ge .166050\)；\(x,y,z,\pi,\eta=(.166098,.275288,.275554,.499582,.061696)\pm.000010,\ w=1-x-y-z,\ q=\pi+\eta\)。左 \(X,Z,W\) 均原真素。用 PC 所列上游（回进程处含书面 #573(1)），以及 [#275 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/275-the-full-e-window-with-two-right-primes.md)、[#276](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/276-using-composite-divisors-of-the-right-variable.md)、[#307(2),(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md)、[#532 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/532-three-independent-right-cutoffs-in-the-first-box.md) 的书面输入及 [Lichtman Prop. 5.2、Def. 2.1](https://arxiv.org/pdf/2309.08522#page=20)。不作 Lean 声称。

在 PC(3) 的同一四份有号一次量中，记 \(n=XY'ZW,\ Q=s_1s_2M,\ D_Q(n;A)=1_{Q\mid A-n}-1_{(n,Q)=1}/\phi(Q)\)。**可同时只保以下真左行**：
\[
\begin{aligned}
 &Y'=Y\quad\text{为原 }Y\text{ 窗上的一枚真素（全部 }c,u\text{）；}\\
 &\text{或 } c=1,\quad Y'=dv,\quad d<v\text{ 均真素},\quad
     0\le a=\log_A u_{\rm sc}<.001608+o(1),\\
 &\hspace{7mm}
 \frac{1-2z-p-\eta+a}{2}-.000015
       <\xi=\log_A d_{\rm sc}<
        q-j-a-w+.000015,\qquad .1055\le\xi\le q-j-w+.000005+o(1).
                                                                         \tag{1}
\end{aligned}
\]
所有尺度切口容原 \(o(1)\) 扰动。第二行相同真实右格内的宽度至多 \(.002411-1.5a+o(1)\)，\(d\) 指数至少 .109822（至 \(o(1)\)）。在**全部三个** \(1/P\) 票中 \(c>1\) 已真返四素，\(c=1\) 也**没有任何额外小整数左因子**；正 \(1_{P=\rho}\) 原本只许 \(c>1\)，三份实正拷贝的 \(1/3\) 原样。四真左素与这道余缝的 \(D_Q\) 仍未付，不是完整恒向消项。

### 1. 不在已剪频带找小因子：先在整个粗左槽独占一枚真短素

从 PC §1 中 \(c=1\) 或一素、\(P^-(Y')>z_0=\exp[L/\log^2(2L)]\) 的表开始，**还未切 \(U_{A^{.018}}(Y')\)**。先付所有含 \(z_0<d\le A^{.0510}\) 素因子的 \(Y'\)。按 LM §1，\(n\) 有这种大素平方的正整数至多 \(O(A/z_0+\sqrt A)\)，在真实 \(A-n\ne0\) 的位移矩及负端调和矩上各先付 \(O_*\)。分开 \(O(L)\) 个倍区间，取首个占用区间 \(I\)，在其中可标所有 \(d\)，以 \(1/(1+\omega_I(Y'/d))\) 逐记录还权，较早区间排素只看其余 \(Y'/d\)。于是 \(N=d_{\rm sc}\)，左长列是 \(XZ W(Y'/d)\)，有除数幂包络，\(d\) 自身不受任意高调制。正端的 \(P=\rho\) 仍在 \(M\) 内；负端先固定原 \(P\)，最后调和合 \(\sum P^{-1}\)。两伙伴的秩、\(P=\rho\) 时的跨列次序、大素上限及 \(M/P\) 窗按 PC §1 在首次平方前分离，\(r_0=s_1s_2\) 至多两种标号，由 \(M\) 真读 \(u,c,\rho\)；\(\mu(u)\) 完全留在这同一右表。粗左权及原硬边界保成小素的真区间：先按 PC、LM 的相对对数物理格在正母和各自参照付肩、分部，S–W 不用于高调制的素数。

在 #275 两次平方中选
\[
    (\ell,r_0,s_0)=(1,s_1s_2,M),\quad
     \beta=\log_A(Nr_{0,\rm sc})=\xi+i+j,\quad \sigma=p+\eta,\quad
     F\asymp N,\quad H\asymp_{\log} A^{\,h_0},\quad h_0=2q+\xi-1.      \tag{2}
\]
不能直接引 #307(3) 标题的固定 \(f_*>0\)。沿 [#417 §§2–4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的原完整周期及首次平方，\(m\sim A/N\)，右两次真实复本 \(t_i=r_{0,i}s_{0,i}\)，\(\delta=(t_1,t_2)\)。两短素相同或大 \(\delta>\Delta=L^{C_1}\) 的真项与其周期分别给 \(L^{O(1)}(1/N+1/\Delta)\)；真位移 \(A-d_i m\ne0\) 的两个除数幂先对称分给各自一端，固定短素与 \(m\) 后另一短素只有 \(O(1+N/\Delta)\) 个代表。小 \(\delta\) 的模仅 \(\delta\le\Delta\)，且 \(z_0>\Delta\)；所测真素不整除 \(\delta\)。给定 \(t_i\) 的额外非单位或 \(d\mid A\) 孔只删 \(O(L)\) 个素；这些缺位在原单位方差中只花 \(L^{O(1)}/N\) 或更少。实际素区间作 S–W，\(\log N\gg L/\log^2(2L)\)，对任意指定对数精度足够。先定 \(\Delta\) 再选 S–W 精度，绝不以 \(A^\epsilon\) 乘 \(1/z_0\)。

混合项的相对费 \(A^{(3/2)(q+\xi)-1+o(1)}\) 小固定幂。小 \(\delta\) 后 \(r_{0,i}\) 的两素都大于 \(\Delta\)，所以 \(\delta\mid s_{0,i}\)；将两份内列各除 \(\delta\)（不假 \(\delta\) 与余因子互素），保 \((t_1/\delta,t_2/\delta)=1\)、\((d_1,t_1)=(d_2,t_2)=1\)。对不同短素，\((d_1,d_2)=1\) 自动；在 \(d_1-d_2=\delta g\ne0\) 后的有限相与 (275)(3) 相同，把两个 \(r_{0,i}\) 和缩后的 \(s_{0,i}\) 合到各自列。真实 \(s_{0,i}=M_i\) 可为合数甚至与 \(r_{0,i}\) 共素因子，这在 #532 §3 的 \((s_{0,i},\delta)\) 规则中恰是两份都等于 \(\delta\) 的情形；只在第二个完整正平方把剩余光滑模与分母扩开。实际复合内列的零差值按 \(\sum_{s,s'\asymp S}(s,s')\ll S^2L\)；固定非零差用 #307(2)，层 \(ss'\) 无须为方免。按 PC 段的实际除数幂截断，所有仅靠 \(N^{-1},\Delta^{-1}\) 的账在此前已收。对 \(0\le\xi\le.0510\) 重新计算
\[
 \begin{split}
 (&q+\xi-1,\;1.5(q+\xi)-1,\;2\beta+\sigma-1,\;
          2\beta+q+2\sigma-2,\\[-2pt]
 &\quad \beta+q+4\sigma+7/96+\tfrac43(.25-\sigma)_+-2,\;
             h_0-\sigma)\\[-2pt]
 &\le(-.387702,-.081553,-.003160,-.214106,-.03815733,-.054160)+o(1).
                                                                         \tag{3}
 \end{split}
\]
#307(3) 全部二次低端、零频、非零谱均有固定余量。故这整个已标首区间并集的原有号一次差是 \(O_*\)。在其补集 \(P^-(Y')>A^{.0510}\) 才复跑 LM、UM：硬右分档照旧，PC 的右端投影可在该**逐因子**的真左支持上用原外列或先前的真 \(X,Z,W\) 标记；LM 所选 \(H\) 素因子皆保同一实际素池。故 \(h=1\)，且 LM 第一缺口因 \(i+j-w+.000151\le.050663\) 整空。UM 各计算中如需先于 LM 的小素现在本已为空；第一行 #484 与两个缺口方差亦只在其各自未裁入口或已指定的独立真素区间运行。结果：\(c>1\) 整表只余真 \(Y\)，\(c=1\) 除真 \(Y\) 外只可能有 LM 的第二缺口的 \(Y'=dv\)。不能从任意有号已估和中再剪子集。

### 2. 给 \(c=1\) 的两素余行两个不同真实门

\(c=1\) 时只出现在 \(P^{-1}\) 表。\(a=\log_Au_{\rm sc}\in[0,.003+o(1)]\)，\(\rho\) 的指数为 \(p+\eta-a\)。第二缺口的 \(d\le v\) 唯一且尺度严格相离，真 \(d\) 仍与原 \(X,Z,W\) 不混。先取真实短积 \(U=dZ\)、真公共模 \(\ell=s_1s_2u\)、\(r_0=1,\ s_0=\rho\)。令 \(\nu=\beta=z+\xi,\ \sigma=p+\eta-a,\ f=\nu-i-j-a,\ H\asymp_{\log} A^{h_0},\ h_0=2q+f-1\)。#307 的真对角 \(F H/S\) 是唯一须加门的费用；在
\[
       \xi\ \le\ \tfrac12(1-2z-p-\eta+a)-.000015                         \tag{4}
\]
其指数 \(2\beta+\sigma-1\le -.000030+o(1)\)。短积中的真 \(d,Z\) 均大于 \(F\) 固定幂（见 (5)）；两不同 \(U\) 的共同素因子在小 \(\delta\) 的真单位式中必整除 \(g=(U_1-U_2)/(\ell\delta)\)，故不能出现。诱导孔在 #276(3) 用下界 \(A^{.1055+o(1)}\) 取代 .134，仍小固定幂；短积有界重，低导固定 \(d\) 对真正 \(Z\) 子区间作 S–W。因此不需 \(d>A^{.1336}\) 的原标题。固定本格后 \(P\) 仍在自己的外 \(1/P\)；\(u,s_1,s_2\) 在 \(\ell\) 内读，\(\rho\) 与 \(d,Z\) 的所有硬门先行分离。小 \(\delta\) 若 \((\rho_1,\rho_2)>1\) 则为整枚大素已在大 \(\delta\) 付。其余各费在 LM 原第二缺口内合算，
\[
 \begin{split}
 (&-f,\;\nu+q-1,\;2\beta+q+2\sigma-2,\;
 \beta+q+4\sigma+7/96+\tfrac43(.25-\sigma)_+-2,\\[-2pt]
 &\quad 1.5(q+f)-1,\ f-\xi,\ h_0-\sigma)\\[-2pt]
 &\le(-.044502,-.050915,-.204732,-.03347033,-.0745225,-.056536,-.050915)+o(1).
                                                                        \tag{5}
 \end{split}
\]
另一端不复用 (4) 的正平方。取真短列 \(Wd\)、标记 \(W\)，另三左位为 \(XvZ\)，三模 \(Q_1=s_1\rho,Q_2=s_2u,Q_3=1\)。令 \(\nu'=w+\xi,\ r=j+a,\ l=q-j-a\)。在 \(\xi\ge q-j-a-w+.000015\) 时 \(l-\nu'\le-.000015\)，Lichtman 的另外三差在整个第二缺口上为
\[
 \left(2\nu'+r-1,\ \nu'+l+5r+7/32-2,\
     \nu'+l+5r+\tfrac7{16}(\nu'-r)-2\right)
     \le(-.040444,-.144173,-.26522093)+o(1).                             \tag{6}
\]
\((u,A)=1\) 留在 \(Q_2\)，\(M/P,\log(Ps_1s_2)\) 与原素序照 §1 作为真实跨右表的有限比较。两个右因子内部都只除数幂重，低导 S–W 用固定 \(d\) 下的真 \(W\)，没有把取 \(d\) 的条件放在其全谱平方后。条件 (4),(6) 只在同一真实外格择优，重叠选一。对 (3),(5),(6) 用原五坐标两端与右三角三顶点 \( (m,m,\pi-2m),(m,\pi-2m,m),((\pi-m)/2,(\pi-m)/2,m),\ m=.166050\)，其后 \(a=0,.003\)、\(\xi\) 各行两端。上下两个未付阈之差加 \(1.5a\) 的最大值是 .002411；下阈最小 .109822。这才给 (1)，没有声称仅差一个对数的两物理段之间也能做 #307。

### 3. 去掉未命名 \(P\) 上虚假的素波，保真命中与核本身

这一步仅针对 PC(3) 原来的 \(P^{-1}\)（在 (1) 各真实有限物理格也适用）。定全体其余整数标签，\(Q,n,\mu(u)\) 及 \(D_Q\) 不看 \(P\)。令 \(I\) 为该标签下 \(P\) 的真实正实允许区间：原素槽、\(P s_1s_2\) 窗、\(M/P\) 窗、\(P\) 与 \(s_i\) 的原秩，各为单调的实条件；若用多格就逐同一格取交。给定的 \(P\) 指数格及 (1) 里的尺度选择先固定。令 \(V(t)=\mathcal W_i(t;s_1,s_2,M,n,\ldots)\) 为留下的原对数与实帽，因 \(t\mapsto t s_1s_2\) 及 \(t\mapsto M/t\) 各单调，\(\sup_I |V|+\operatorname{Var}_I(V)\ll L^{O(1)}\)。在任一真固定倍区间 \(I\subset[T,2T]\) 上可作
\[
       \sum_{\substack{P\in I\ {\rm prime}\\\rm original\ holes}}
                  V(P)/P
         =\int_I\frac{V(t)}{t\log t}\,dt+O_J(L^{-J}) .                  \tag{7}
\]
直接用普通素数定理的任意对数精度、Stieltjes 分部；真 \(T\ge A^{.166050+o(1)}\)。除 \(A\)、属于已给 \(X,s_1,s_2\) 等词面的少数禁用素至多 \(O(L)\)，每项 \(O(L^{O(1)}/T)\)。不在 \(P^{-1}\) 中删 \(P=\rho\)，不把正拷贝的 \(P\) 当作独立未命名素。定整数后误差不能乘粗糙的逐行最大除数函数：真命中用 \(Q\mid A-n\ne0\)，\(s_1,s_2,\rho,u,c\) 均由 \(Q\) 的少数真因子读回，\(XYZW\) 或 \(XdvZW\) 的每 \(n\) 标签有固定除数幂，两个移位的固定阶矩用 Cauchy 得 \(O(A L^{C})\)；负单位参照按 \(\sum_Q\tau(Q)^{O(1)}/\phi(Q)\ll L^{O(1)}\) 及左列实际均方同付。原格数仅固定对数幂，故全 (7) 在这**一阶**有号表是 \(O_*\) 替代。这是未命名真 \(P\) 之起伏的估计，不是对真正 \(\rho\) 算素密度：正端 \(1_{P=\rho}/3\) 保原点质量，负端的积分核并不与它抵完，指定 \(A\) 的普通真素相关仍开。

---

## I‑56 普通 \(P\nmid k_D\) 的实际两端：同一左粗槽只留一枚大素与不超过 \(V/T\) 的小部

固定充分大偶数 \(A\)，仍是 nativephysicalthreeprimeintersection 08:58:53.604620Z (1999′)–(2005′)、ordinarycomparison 09:03:01.232069Z (2006′) 的**原松小右素 \(D\)** 父。本稿不动 swappedrightunits 的另一个 \(k_V\)。用原 [#531(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 盒，\(L=\log(2A),\ O_*=O_J(AL^{-J})\)，并承两篇原来明列的书面输入。借鉴 PQR sixprimephysicalcomparison 09:09:11.230559Z 对粗左短因子的选择，此处有两张足够接上的真实模：\(jw\) 和 \(V\)；可把新 \(X'\) 的余小部推到与原 \(V/T\) 亲自相比，而不只删一段可因式分解的自然人口。

具体，\(e=jP,\ |b(e)|\le1\)，\(n=X'YZT,\ P^-(X')>z_0=\exp[L/\log^2(2L)]\)，\(Y,Z,V,P\) 真素，\(T\) 是原一或两枚真素。整数 \(w\) 满足 (1992′),(1999′) 和自己的全部原窗，是一或两枚不同真素的积。\(D_{\rm phys}=w/P,\ b_{\rm phys}=Vw/P,\ m=jVw\)，且 \((n m P,A)=1\)。记 \(\sum^\flat,\mathcal H,\mathcal W,\mathfrak d_m\) 同 (2000′)，包括原指定左槽、原左右对数、\(e\) 与 \(DV\) 的真正范围。对任一 \(u\) 令 \(u_{\le H}=\prod_{p\le H}p^{v_p(u)}\)。给 \(\sum^\flat\) 下列额外条件，记 \(\sum^\natural\)：
\[
 \begin{gathered}
 a=(X')_{\le A^{.0840}}< A^{.00290},\qquad X'=a\rho,\qquad
 \rho>A^{.0840}\text{ 为一枚真素};\\
  a_{\rm sc} T_{\rm sc}/V_{\rm sc}<L^{C_J},\qquad
  a_{\rm sc}Y_{\rm sc}/(jw)_{\rm sc}<L^{C_J}.                            \tag{2015′}
 \end{gathered}
\]
后两条指原料的**独立倍格**；按同一份输入先分实际的 \(a,\rho\) 等槽再择覆盖法。选足 \(C_J\)，一次合回所有盒；整数实际比至多相差固定倍数。不视为任给一个积分点后选择新的号。原有
\[
\begin{split}
 \sum_e b(e)G_D(e)[\mathcal H,\ P\mid k_D]
     &=\sum^\natural {b(jP)\over P}\mathcal W\,\mathfrak d_m(a\rho YZT;A)+O_*,\\
 \sum_e b(e)G_D(e)[\mathcal H,\ P\nmid k_D]
     &=\sum^\natural b(jP)(1_{P|w}-P^{-1})\mathcal W\,
                        \mathfrak d_m(a\rho YZT;A)+O_* .                  \tag{2016′}
\end{split}
\]
\(\mathcal W\) 在 \(X'=a\rho\) 上计算，若原指定槽是 \(X\)，该槽就是整个 \(a\rho\)，不能擅自把分母换成 \(\rho\)。\(a\) 仍 \(z_0\)-粗。由 (2015′)，留下的实际 \(a\ll L^{C_J} V_{\rm sc}/T_{\rm sc}\le A^{.000235+o(1)}\)。特别若原盒 \(V_{\rm sc}/T_{\rm sc}\le z_0/L^{C_J+2}\)，两份表中均严格 \(a=1\)：包括 \(w\) 本身是一枚真素那个未带正命中权的分量，左边也全部回到真四/五素。此为指定 \(A\) 的有号估计，不是说小部为 1 的输入数量占比接近 1。

对独立的 \(b(jP)=b_1(j)b_2(P)\)（特别是原 \(\mu(jP)=-\mu(j)\)，\(b_i\) 有界），(2015′) 最后一条件可加强为 \(a_{\rm sc}Y_{\rm sc}/w_{\rm sc}<L^{C_J}\)。在**仅**第一行的 \(1/P\) 端，可对所有 \(b(jP)\) 取这条加强条件。这些结论不支付留下的真大素 \(\rho\)、真实 \(P|w\) 的另外一枚素，或未扭差本身。

### 1. 两个实体模分工，整张因子并可一次估计

设 \(T_0=A^{.00290},T_1=A^{.0840}\)。若 \((X')_{\le T_1}\ge T_0\)，按下列可逆规则选实际 \(g|X'\)，\(T_0\le g\le T_1\)，令 \(b_0=X'/g\)（与外表 \(b\) 不是同一字母）。若 \([T_0,T_1]\) 含 \(X'\) 的某一素因子，选最小者；否则把 \(<T_0\) 的素因子依升序计重相乘，刚到 \(T_0\) 的前缀满足 \(g<T_0^2<T_1\)。后一态用 \(P^+(g)\le P^-(b_0),\ g/P^+(g)<T_0\le g,\ P^+(g)<T_0\) 和 \(b_0\) 无目标素窗作真判据；前一态只比一枚素和 \(b_0\) 的首枚同窗素。允许 \((g,b_0)>1\)，临界素重复不会得到两个不同的整数 \(g\)。反过来任何该窗的整数因子均表明完整小部达到 \(T_0\)，故这付的是**并集**。粗/与 \(A\) 单位条件分到两端。固定次数的条件如 \(P^+(g)\le P^-(b_0)\) 可用 [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md) 的真整数序位 Fourier 分离；高模式只看 \(g,b_0\) 或右标签，不能给要作 S–W 的真 \(Y\) 素加高调制。

记 \(d=\log_A D_{\rm sc},\ \pi=\log_A (DV)_{\rm sc},\ v=\pi-d,\ \eta=\log_A E,\ q=\pi+\eta,\ c=\log_A g_{\rm sc}\)。在每个已选独立格的**完整** \(jVw\) 模上取 \(U=gY,\ p_{\rm mark}=Y,\ m_0=b_0ZT\)，两实际付款如表；在重叠区选第一条：
\[
\begin{array}{c|cc|c}
c&\ell\ {\rm 公共模}&t_R\ {\rm 内模}& f=\log_A(U_{\rm sc}/\ell_{\rm sc})\\ \hline
[.00290,.0440]&jw&V&y+c-d-\eta\\
[.0430,.0840]&V&jw&y+c-v .
\end{array}                                                               \tag{2017′}
\]
正端 \(1_{P|w}\) 必按 (2000′) 的真正 \(w=P D\) 先聚成一表，第一行的 \(\ell\) 和第二行的 \(t_R\) 各自都含完整 \(j,P,D\)，从它本身的除数读出 \(b(jP)\) 和真实两个素；没有对每个 \(P\) 求模后再乘其裸人口。另端先固定 \(P\)，只在最后合 \(\sum_P1/P\)；\(j,w\) 同归一列，真实一素、二素以及条件 (1992′),(1999′) 均可留。实 \(w/P,\ Vw/P\) 端点跨自己左右列时按原真算术格分开，每个额外标签的权至多固定除数幂。命中 \(m|A-n\ne0\) 和自身单位参照先付实际移位/调和高矩，才截大权。若 \(b_0,g\) 的选择涉及 \(Y\) 或 \(T_i\) 的原秩，先在原 \(n,A-n\) 的物理格以实际大素短肩和同一高矩支付，保持标记 \(Y\) 的未扭子区间。\(P|w\) 和 \(1/P\) 两端在这套计数中未互相借密度。

为核 [#417 §§2–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md) 的使用，\(U=gY\) 本身并非保证为二素积。各 \(U\) 的实际 \(Y\) 表示有界（\(g<Y\) 且 \(Y^2>U\)），所有素因子 \(>z_0\)。在原 \(m_0,\ell\) 方差中，依 (1883′)–(1885′)、(2001′) 的共享证明，先成同一单元四份真周期，两个混合及双中心各自付。两份不同 \(U_i\) 若共享素 \(l_0>z_0\)，在真相容的 \(U_2\equiv U_1\bmod \ell\delta,\ \delta=(t_1,t_2)\) 中 \(l_0\perp\ell\delta\)。对称平方两份 \(\tau(|A-m_0U_i|)^C\) 后，先由 \(U_1\) 读 \(l_0\)，从真实 \(|A-m_0U_1|>0\) 读 \(\ell,\delta\)，第二份人数 \(O(1+F/(\delta l_0))\)，\(F=U_{\rm sc}/\ell_{\rm sc}\)。实际真项及真周期的损只 \(L^{O(1)}(F^{-1}+z_0^{-1})\)，不可拿 \(A^\epsilon/z_0\)。大 \(\delta\)、同 \(U\) 及诱导/单位补价按 (2001′) 真实整母二能；尤其某一 \(l_0|t_i\) 删去的 \(U\) 是真 \(O(U_{\rm sc}/l_0+1)\) 整数，同一非零类上人数 \(\ll1+F/\delta\)。小导子定 \(g\) 后只用未扭 \(Y\) 的区间 S–W。余 \((U_1,U_2)=1\)；在 \(U_1-g_2Y_2=\ell\delta b\ne0\) 中 \(g_2\) 是 \(\delta b\) 的真单位；由真实 \(Y_2\) 在 \(\delta b\) 的指定一类取第二平方，绝不为整 \(U_2\) 外加一张任意测试。由此 #417 的相同素/不同素谱与完整非零差条件对同一真实 \(Y\) 适用。

把 \(\sigma=y,\ h=2q+f-1\) 代 #417(2)，按 \((y,\pi,d,\eta,c)\) 的真/放宽盒端点，在 (2017′) 两行的
\[
 (.00015-f,\ 2f+h-\sigma+.0002,\ q+5f/4+\sigma/2-.7498,\
 q+f+1.5\sigma+\max(0,(10\sigma-27h)/134,(20\sigma-67h)/134)-.9998,\
 1.5(q+f)-1)
\]
上界依次为
\[
 \begin{array}{c|rrrrr}
 jw&-.000140&-.009595&-.00509375&-.005490&-.0936475\\
 V &-.002615&-.002470&-.00212500&-.003115&-.0900850
 \end{array} \quad(+o(1)).                                               \tag{2018′}
\]
由此两物理端的整个已选短因子支都是 \(O_*\)。余 \(a=(X')_{\le T_1}<T_0\)。\(X'/a>1\) 且其中每素 \(>T_1\)，而 \(T_1^2>X'\) 在实际整箱有幂隙，故 \(X'/a\) 只能是一枚真素。这不是把两个双方稀表的单独估计相交。若 \(\rho\) 恰等于另一枚左命名素，须保两处真实原孔，或先按 \(l^2|n,\ l>A^{.1393}\) 的命中和调和真参照另去；若 \(\rho\mid jVw\)，两项原本全零。

### 2. 让压出的整个 \(a\) 进入别的短积：最后的对数窗

在**上述余表**里先分 \(a,\rho\) 的真独立盒，不再从它们回推另一幅原谱。先验 \((a\rho)_{\le T_1}=a,\ \rho>T_1,\ a<T_0\) 是两列各自的条件。对 \(a_{\rm sc}T_{\rm sc}/V_{\rm sc}\ge L^{C_J}\)，取
\[
     U=aT,\quad m_0=\rho YZ,\quad \ell=V,\quad t_R=jw,\quad
     \nu=t+\log_Aa_{\rm sc},\quad \sigma=d+\eta,\quad f=\nu-v.           \tag{2019′}
\]
\(\alpha_U\) 的 \(a\) 唯一：所有素因子 \(\le T_1\) 的完整幂部正是 \(a\)，组成 \(T\) 的一/两枚素均 \(>A^{.1393}\)。是真短积标签且所有素 \(>z_0\)；低导子定 \(a\) 及必要时 \(T_1^{\rm(prime)}\) 后在另一真素上作区间 S–W，两真实标签不会把同一素重复放大，粗 \(a\) 可有平方。给定 \(h_0=2q+f-1\)，按 [#528(1)–(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 的原证明而非只援其素积标题：先从原模位移去 \(t_R\) 中大的平方因子，实际受限仍是完整 \(t_R=jw\) 表。真乘积/中心各自去，含 \(j,w\) 共因亦无妨。第一次方差的共享素、同 \(U\)、大 gcd、完整周期与低导部分用 §1 完整证明，选择 \(F\ge L^{C_J}\) 后足付此处的 \(L^{O(1)}/F\)，没有小幂乘这张对数票。剩下 \(U_1-U_2=\ell\delta b\ne0,\ (U_1,U_2)=1\)，故 #528 §3 的 \(b/U_2\) 真既约并可从同一行地址读回；\(F U_{\rm sc}<U_{\rm sc}(t_R)_{\rm sc}/\delta\) 有固定幂余。实帽先分离后，原复合 \(t_R\) 的完整单位样本四矩不需 \(a\) 必为素。末两有幂余的费用为 \(H^2/S,H^3/N^2\)，其中 \(S=(t_R)_{\rm sc},\ N=U_{\rm sc},\ H=L^{O(1)}A^{h_0+o(1)}\)。直接取 \((\pi,\eta,d,t,\log_Aa_{\rm sc})\) 各两端给
\[
  f\le.003060,\quad 2h_0-\sigma\le-.006540,\quad
  3h_0-2\nu\le-.221870,\quad 1.5(q+f)-1\le-.151735.                   \tag{2020′}
\]
由此整个 (2019′) 选中的两有号物理端均已估去；并非只证明它们在无权自然数里很少。

剩格中如 \(a_{\rm sc}Y_{\rm sc}/(jw)_{\rm sc}\ge L^{C_J}\)，改用 (2017′) 的第一列法 \(U=aY,\ \ell=jw,\ t_R=V\)，\(0\le f\le .26005+.00290-.199815-.06245=.000685+o(1)\)。实际 \(F\ge L^{C_J}\) 的边际用 §1 的真同积/共享/短周期及 (2001′) 的取常数顺序。谱端除 \(f\) 外，#417(2) 与混项都仍有宽裕的固定幂。若准把 \(j,P\) 两表拆开，改用 \(\ell=w,\ t_R=jV\)，在 (2000′) 的 \(1_{P|w}\) 端 \(P\) 是实际 \(w=PD\) 的唯一相应大小的素因子，\(\omega_2(P)\) 仍在 \(\ell\)，\(\omega_1(j)\) 在 \(t_R\) 的除数表；\(1/P\) 端即使 \(b\) 不分离也可先定 \(P\)。真实 \(jg\) 的 (1999′) 各门是固定次数的右侧整数比较，在 \(w\) 的有序真素标签与 \(j\) 之间作有限模式分离，不给 \(Y\) 高调制。此时 \(0\le f\le .003305+o(1)\)。例如两档以同一个宽包 \(f\le.0034+o(1)\)，除第一门外四项依次至多 \(-.1245,-.0529,-.0437,-.1511+o(1)\)（均可取略松的 \(-.12,-.052,-.043,-.15\)）。先看每个原独立盒再定选择顺序，固定个数的准入/失败门从未塞入已经放大的二次方差。两边均付后回 (2000′)，得到 (2015′),(2016′)。未估的仍是指定 \(A\) 的那份 \(1_{P|w}\) 与 \(1/P\) 的真正有号差，不能将 \(P\) 当独立的均匀样本。

---

## I‑56：原两右槽同时自由化后的三整数波；同时击中两右钟时在原 \(Y/P\) 上作方差

固定充分大偶数 \(A,\ L=\log(2A)\)，写 \(O_*=O_J(AL^{-J})\) 对每一固定 \(J\)。用 [#531(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 的原实体窗、(1856′)、(1863′)–(1864′)、(1905′)、(2008′)、(2014′) 明列的书面算术和谱输入。不是 Lean 结论。\(n=XYZT\)，四个实尺度指数 \(x,y,z,t=(.150,.260,.290,.300)\pm.00005\)，\(T\) 是其原一枚或两枚真素，各 \(T_i>A^{.13937+o(1)}\)；原 \(D,V\) 是两真右素，\(d=\log_A D_{\rm sc}\in[.199815,.20006]\)，\(v=\log_A V_{\rm sc}=\pi-d,\ \pi\in[.49995,.50000]\)。原 \(e=jP,\ \mu^2(j)=1,\ \gamma=\log_A j_{\rm sc}\in[0,.00262],\ p=\log_A P_{\rm sc}=\eta-\gamma,\ .06245\le\eta\le.06250\)。求和保原左右素因子次序、\(\log(n/a_{\rm left})\log(DV)\)、两端 \(n,A-n\gg A/L^{O_J(1)}\)、以及 \(e,D,V,DV\) 的原硬窗；原 \(\mu(e)\) 包在允许的任意共同 \(|\omega(jP)|\le1\) 中。记 \(\mathfrak d_m(n;B)=1_{m|B-n}-1_{(n,m)=1}/\phi(m)\)，\(\mathcal T(e)\) 是原未裁内有号和。

原 \(G_D,G_V\) 是两张**不同的二频表**。这里两槽同换、产生一张三频表 \(G_3(e)\)，下标的三位依次是其**自身**的 \(\alpha,k_D,k_V\)。以 \(J_{abc}(e)\) 表示 \(P^a|\alpha,P^b|k_D,P^c|k_V\) 的整进程（零位不加条件），\(E_{abc}(e)\) 表示三个整除性均精确指定的胞，即零位要求 \(P\nmid\) 对应整数。则
\[
\begin{gathered}
 \sum_e|\mathcal T(e)-G_3(e)|=O_*,\qquad
 \sum_e\ \sum_{\sigma\in\{100,001,101,110,111,011\}}|J_{\sigma}(e)|=O_*,
 \\[-2pt]
 \sum_e|\mathcal T(e)-E_{000}(e)-J_{010}(e)|=O_*,
 \qquad \sum_e|E_{010}(e)-J_{010}(e)|=O_* .                        \tag{2021′}
\end{gathered}
\]
在第二式中以 \(E_\sigma\) 代 \(J_\sigma\) 亦成立。这里 \(011\) 的两次真命中**不要求** \(P\mid\alpha\)。\(E_{000}\) 三钟俱单位与短右 \(J_{010}\) 的真实物理还原并未估小；更未声称原冻结命题得证。

### 1. 三波共用的一对实倒数、一枚有限逆积和两个自己的零轴

左四槽仍真时先用 (1856′) 仅换 \(V\) 为 \(M_{B_V}(V)\)，\(M_B(m)=\sum_{a|m,\ a\le B}\mu(a),\ B_V=\lfloor A^{.00040}\rfloor\)。再按 (1863′)–(1864′)、widemoebius §1，取 \(B_D=\lfloor A^{.0200}\rfloor\) 换 \(D\) 为 \(M_{B_D}(D)\)：选整素幂前缀的门仍为 .00040，不是 .020；无中素且小部 \(\le A^{.00040}\) 时另枚大素 \(>.199415\)（指数），整 \(M_{B_D}\) 正确；两非平凡分支保 \((g,h)=1\) 后展开 \(a_1a_2\le B_D\)。所用另一右权 \(M_{B_V}(V)\) 与 \(D,e\) 原本分离。然后只用 [#484(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/484-the-short-prime-with-an-arbitrary-right-weight.md) 在这张实 \(DV\) 除数有界表上把短左素 \(X\) 松到 \(R_{z_0}(X')=1_{P^-(X')>z_0},\ z_0=\exp[L/\log^2(2L)]\)，不在 \(e,D,V\) 三元表任给相关号。原各槽实窗/指定左槽与原两侧权均在。先在真命中及其调和参照各自付任意负对数的实端肩，细分/分部得到下面的 \(F,W_1,W_2\) 紧帽，有限阶导数只费固定对数；可在最后还原多槽帽。粗 \(X'\) 上与 \(A\) 相交的 \(>z_0\) 素先在两原人口上付，有限 Brun 得 \(X'=\delta u,\ \delta=A^{o(1)}\)。令
\[
 D=a_1 h_1 R,\quad V=a_2 h_2 S,\quad a_i\le B_i,\quad
 Q=jPa_1a_2h_1h_2,\quad C=\delta YZT,\quad U=X_{\rm sc}/\delta,\quad
 R_0=D_{\rm sc}/(a_1h_1),\quad S_0=V_{\rm sc}/(a_2h_2).
\]
\(a_i\perp A,\ h_i|A\) 是各自完整余因子上的单位容斥。大 \(h_i>A^{.000001}\) 的正样本有 \(h_i|n,\ QRS|A-n\ne0\)，负端是自己槽上该整倍数的倒数和，两端有固定幂余。可保 \(h_1,h_2\) 共享；\(P\perp Ca_1a_2h_1h_2\)。原 \((C,QRS)=1\)；不要求 \(R,S,Q\) 两两互素。人工 \(h_i|A\) 行在 \(u\) 的一类中保原 \(A\bmod QRS\)，不误换成单位类。写 \(\mathcal Q=QR_0S_0\asymp_{\log}A^{\pi+\eta}\)。先在 \(u\) 作 Poisson，再互反并在 \(R,S\) 作整 Poisson，每个 \(G_3(e)\) 是各原标签权乘
\[
 \frac{U}{QC^2}\sum_{\alpha,k_D,k_V\ne0}
  \widehat\Psi_\alpha(k_D R_0/C,k_V S_0/C)
  \sum_{r,s(C)^*} e_C(-A\alpha\overline Q\,\overline{rs}+k_D r+k_V s),
\quad
 \Psi_\alpha(z,w)=\frac{W_1(z)W_2(w)}{zw}
     \widehat F\!\left(\frac{\alpha U}{\mathcal Qzw}\right)
      e\!\left(\frac{A\alpha}{C\mathcal Qzw}\right).                      \tag{2022′}
\]
Fourier 取负号，两实变量变换亦同。原 \(u\) 的零频与单位参照的零频精确抵；非零 Ramanujan 参照相对价格 \(\ll A^{o(1)}/U\) 如 (2008′)。右零轴 \(k_D=0\) 的有限和恰是 \(c_C(A\alpha)c_C(k_V)\)，另一轴反之，双零时 \(c_C(0)=\phi(C)\)。两次非零钟费分别用 \(\sum_{0<|k|\le H}|c_C(Bk)|\le2H(B,C)\tau(C)\)，\((A,C)\le\delta\)。合两轴相对 \(U/Q\) 的价 \(\ll A^{o(1)}(\mathcal Q/U)/C=A^{\pi+\eta-1+o(1)}\)，双零只收一次。这几个正上包允许在下文加/还真 \(P\) 进程；它们不是说任意 Fourier 子样本小。至此获 (2021′) 首式。

### 2. 一次真整翻回来：三位的单钟、双钟和三重钟各自的正常化

对 \(h=a+b+c\ge1\)，在 (2022′) 替 \((\alpha,k_D,k_V)=(P^a\alpha',P^b r',P^c s')\)。两处有限单位换变量后，整波形式的严格换元为
\[
 (A,U,Q,R_0,S_0)\longmapsto(AP^{h-1},\,UP^{h-1},\,Q/P,\,P^bR_0,\,P^cS_0),
                  \qquad\text{外系数 }P^{-h}.                          \tag{2023′}
\]
例如逆积的新增分子为 \(AP^{a+b+c}/Q=AP^{h-1}/(Q/P)\)；实相的分子 \(AP^{h-1}\) 和 Fourier 实帽分子 \(UP^{h-1}\) 必须一起走。反向先还两实整钟、再还新 \(\alpha'\)；**不**在所得整数上保 \(P^b|R'\) 或 \(P^c|S'\)。连续零位转回本模的单位参照，每格 \(O(\tau(m)L^{O(1)}/\phi(m))\)。这里回到的是
\[
 \sum_{j,P}\frac{\omega(jP)}{P^h}
 \sum_{X^\sharp,Y,Z,T;\ D^\sharp,V^\sharp}
  {\cal W}_{abc}\,R_{z_0}(X^\sharp) M_{B_D}(D^\sharp) M_{B_V}(V^\sharp)
   \mathfrak d_{jD^\sharp V^\sharp}(X^\sharp YZT;AP^{h-1}).
                                                                         \tag{2024′}
\]
误差在各真 \(e\) 的一范是 \(O_*\)。\((D^\sharp V^\sharp,A)=1\)，原一/两素 \(T\)、真 \(Y,Z\) 未改。\({\cal W}_{abc}\) 的原有理实地址是
\[
       X^\sharp/P^{h-1},\qquad D^\sharp/P^b,\qquad V^\sharp/P^c,\qquad jP .
\]
特别 \(011\) 的 \(P\) 既在新的 \(X^\sharp\) 帽、又在**两**个右实帽和它们的乘积窗内；不给任一 \(P_i\) 单独选新的 \(Y\) 模式。保原指定 \(\log(n/a_{\rm left})\) 于真实缩放地址。左 \(X^\sharp\perp A\) 可恢复；\(\delta\) 的 Brun 小因子均 \(\perp P\)。补 \(h_i,\delta\) 必须在各进程**各自**做：在正样本大 \(h_i|X^\sharp YZT,\ jD^\sharp V^\sharp|AP^{h-1}-X^\sharp YZT\ne0\)（真 \(Y\nmid AP\)），负样本按各 \(h_i\) 的分母调和费。固定 \(P\) 后各 \(a_i\) 与模标签从真实模的因子读。还 Brun 与大素 \(p_0|AP,\ p_0>z_0\) 的单位门用整母长 \(AP^{h-1}\) 上固定阶的原移位/调和除数矩及 \(\sum_{p_0|AP,p_0>z_0}1/p_0\ll L/z_0\)，不拿 \(A^{o(1)}/z_0\)。换帽前/后的小区间均在真实正、负人口上付端肩，乘 \(P^{-h}\) 后每 P 的基准是 \(A/P\)。

若 \(h\ge2\)，在此物理表去/还 \(P|jD^\sharp V^\sharp\) 或 \(P|X^\sharp YZT\) 有固定幂余：前者的命中迫 \(P|n^\sharp\)，按 \(P|n^\sharp\) 及 \(m|(AP^{h-1}-n^\sharp)\ne0\) 算，后者单独亦如此；在调和参照分别按模槽的真倍数倒数和、左槽的真倍数计数。每 \(P\) 未乘 \(P^{-h}\) 的费用 \(\ll AP^{h-2}A^{o(1)}\)。故可保 \((m n^\sharp,AP)=1\)。\(h=1\) 不声称这种照搬，仍是原目标 \(A\) 与本行自己的两端；下文的单击中实表示不需要任何新的 \(P\) 孔。

### 3. 五个可在定 \(P\) 后整估的进程

记 \(z_a=\log_A(a_2)_{\rm sc}\in[0,.00040]\)，\(\ell=j a_2 D^\sharp,\ K=(V^\sharp/a_2)_{\rm sc},\ L_0=\ell_{\rm sc}\)，
\(\lambda=\log_A L_0=d+bp+\gamma+z_a,\ \kappa=\log_A K=v+cp-z_a,\ \omega_0=1+(h-1)p\)。\(M_B(D^\sharp)\)、\(a_i|\) 及原 \(j\) 权可合进 \(\ell\) 的除数有界外列；没有另付 \(a_i\) 或 \(j\) 人口。实际 \(a_2 K/(P^c V_{\rm sc})\) 的尺度变化先在 \(a_2\) 的相对对数分格或光滑双帽 Mellin 后才取该列。原非因子化实帽按两实际物理端先分格，\(N=Y\) 或 \(T\) 需 SW 时保真子区间，内 \(V^\sharp/a_2\) 的整余因子保实际平滑；不准给它任意权。

* \(b=0\) 的 \(100,001,101\)：取 \(N=Y_{\rm sc},\ M\asymp_{\log} A^{\omega_0}/N,\ F=N/L_0,\ H=L_0K^2/M\)。以 (2011′),(2014′) 的方差证明（而非引用其原物理窗的结论）付：在 \(011\) 以外此处真平移是固定 \(A P^{h-1}\)，左素 \(Y\perp AP\)。五个前门 \(L_0/N,L_0K/M,1/K,1/H,H/K\) 跨三者的指数上界是 \(-.056870,-.177450,-.299490,-.059390,-.177450\)。剩余非零方差平方比的上界指数依次 \(-.008385,-.008385,-.038300\)，来自 \(E/2+(2(\lambda+\kappa)-\lambda-\omega_0)_+\)，\(E=3y+\lambda-\omega_0<0\)。各场同在本张物理表，\(h\ge2\) 时 \((\ell R,AP)=1\) 由 §2 回补；固定 \(P\) 后 \(\omega(jP)\) 附真 \(j|\ell\)。不对指定 \(D^\sharp\) 点态求消。
* \(a=b=1\) 的 \(110,111\)：用 [#528(1),(2)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/528-the-integer-right-column-and-a-continuous-four-slot-region.md) 的原证明，定 \(P\)，真短列 \(N=T_{\rm sc}\)、内整数 \(V^\sharp/a_2\)、外 \(\ell\)，目标 \(A^{\omega_0}\) 指真实整数 \(AP^{h-1}\)。\((\lambda+\kappa)/\omega_0\in[.529,.6015]\)。若 \(T=T_1T_2\)，真实差商不超过 \(F=T_{\rm sc}/L_0\) 的对数倍，严格小于最小 \(T_i\)：两副本共享的真素如不除 \(\ell\delta_0\) 则整除差商，如除 \(\ell\delta_0\) 则违本行的单位门。低本原导子固定一素后另一原素是 SW 列。这样用真实短差商检验共素，不把原盒最小素相对 \(AP^{h-1}\) 硬定为 .1336。四个量 \(\lambda-t,\ 2\log_A H-\kappa,\ 3\log_A H-2t,\ 1.5(t+\kappa)-\omega_0\) 的上界分别为 \(110:(-.036990,-.094475,-.291535,-.1594775)\)，\(111:(-.036990,-.034595,-.111895,-.1295625)\)。其中 \(H=L_0K^2 T_{\rm sc}/(AP^{h-1})\)，且内整数列保持真正无额外任意权。两档原前因给 \(P^{-h}AP^{h-1}=A/P\)，谐和合全部真 \(P\)。
  
### 4. 同时击中两右钟但不先钉第一钟：原 \(Y/P\) 的同一完整周期

\(011\) 仍为整进程，不先删或筛 \(\alpha\)。在 (2024′) 的 \(AP\) 目标上尝试逐 \(P\) 会丢 \(Y/\ell\) 的短差商。令 \(\mathsf P=P_{\rm sc},\ N=Y_{\rm sc},\ M\asymp_{\log} A\mathsf P/N,\ M_1=N\mathsf P\)，其余 \(\ell,L_0,K\) 如前。保真行的两枚素 \(P,Y\) 在平方内部，\(m_0=X^\sharp ZT\) 在外。先按原所有实端分格：实 \(X^\sharp/P,D^\sharp/P,V^\sharp/P,jP\) 的各个真比值窗可用相对对数格，两条物理边各用非零 \(AP-n^\sharp\) 的固定阶移位矩/调和矩付肩（固定 \(P\) 时原母长 \(AP\)）；单坐标界取真实区间。平滑 \(R\) 的尺度可按上述格取代表后把实际偏移以光滑分部处理；\(Y\) 保原素区间，不能给它一个任取的高调制。\(P^{-2}=\mathsf P^{-2}(\mathsf P/P)^2\)，其中有界的后一因子放入原 \(\omega_j(P)\)。\((P,m_0)=1\) 可依 §2 在原正、负回补。外 \(\tau(\ell)>L^C\) 依所需 \(J\) 先在真实两端付：对正端用 \(\ell|AP-n^\sharp\ne0\) 的任意固定阶除数矩，对单位端按模的实际调和除数矩；所失随 \(C\) 可任小的负对数。\(j|\ell\) 在取平方以前仍真标记，\(\sum_{\ell,m_0,j|\ell}|\beta_{m_0,\ell,j}|^2\ll ML_0L^{O(1)}\)，因为 \(m_0,\ell\) 各读出原因子。Cauchy 后的余方差是
\[
 \sum_{\ell\sim L_0}\sum_{j|\ell}^{*}\sum_{m_0}\psi(m_0/M)
 \left|\sum_{Y,P,R}\alpha_Y\omega_j(P) W(R/K)\,
                   \mathfrak d_{\ell R}(Ym_0;AP)\right|^2,\qquad
 {\cal V}_0=\frac{M M_1^2}{L_0},\quad F=\frac{M_1}{L_0},\
 H=\frac{L_0 K^2}{M}.                                                    \tag{2025′}
\]
\(\ell\perp A,\ (P,\ell R)=1,\ P\nmid A,\ (R,A)=1\)，星保 \(j\le A^{.00262+o(1)}\) 及实际 \(\tau(\ell)\le L^C\)；\(Y\) 为不除 \(A\) 的原素区间。两真 \(P\) 在同轮平方的两臂可不同。外权的同一个 \(j\) 只能给一张共同 \(P\) 表。要证的是 \(\ll_J{\cal V}_0 L^{-J}\)，不是逐 \(\ell,P\) 或给每个 \(Y\) 另择 \(P\) 表。

设 \(d_0=(R_1,R_2),\ t_0=\ell d_0,\ {\cal L}=\ell[R_1,R_2]\)。在两端自身 \(P_iY_i\) 与本端模互素时，\(m_0\) 整圈的四项为
\[
  {\cal L}^{-1}\left(1_{P_1Y_2\equiv P_2Y_1\ (t_0)}-
                               \frac1{\phi(t_0)}\right).                  \tag{2026′}
\]
即**每一**混合和双负原均值都是 \(1/[{\cal L}\phi(t_0)]\)：给第一命中 \(m_0=AP_1\bar Y_1(\ell R_1)\)，这一类与 \(t_0\) 是单位；在另一模的剩余补类中占 \(\phi(\ell R_2)/(\phi(t_0)\ell R_2/t_0)\)。双单位由 \(\phi({\cal L})/[\phi(\ell R_1)\phi(\ell R_2)]=1/\phi(t_0)\)。自身 \(Y_i\) 不单位时因 \((\ell R_i,AP_i)=1\) 两项都为零；\(P_i\) 自身单位是已付的物理孔。两混合/双负的非完整周期误按原 \(m_0\) 上各单进程及单位孔的除数展开，\(\ll {\cal V}_0 A^{o(1)}L_0 K/M\)；真实两份 \(P\) 人口已在 \(M_1^2\)。

大 \(d_0>\Delta=L^{B}\) 的真正项和自己的周期均值须分别实付。固定 \(m_0,P_1,Y_1\)，\(\ell,d_0\) 取 \(AP_1-m_0Y_1\ne0\) 的真除数。另 \((P_2,Y_2)\) 是扩展盒 \(\mathsf P\times N\) 中一枚**本原**向量，在过原点的指数 \(t_0\) 格的一条斜率类上，故数 \(\ll1+M_1/t_0\)；若共线仅一向，非共线可由格三角形面积计数。两侧余下 \(R_i\) 及真 \(j|\ell\) 为各自 \(AP_i-m_0Y_i\) 的除数级记录。先以 \(2ab\le a^2+b^2\) 把两端实际除数幂归回自己的平方，才按上式从一端真实位移读 \(\ell,d_0\)，另一端算本原向量。固定 \(P_i\) 后在 \(m_0Y_i\asymp MN\) 的定阶移位除数矩只费 \(L^{O(1)}\)，非把 \(\tau(A)\) 乘负对数。相应原均值按同一个 \(O(1+M_1/t_0)\) 及
\(\sum_{(R_1,R_2)=d_0}{\cal L}^{-1}\ll L^{O(1)}/(\ell d_0)\)；负常量按 \(1/\phi(t_0)\)。于是相对费用 \(\ll L^{O(1)}(F^{-1}+\Delta^{-1})\)。字面 \(P_1/Y_1=P_2/Y_2\) 是同一对真素，真项、自己的正均值相对 \(\ll L^{O(1)}F^{-1}\)；先完成整个有号周期，再在真乘积与自己的均值之差中删字面。\(Y_1=Y_2,\ P_1\ne P_2\) 与相容式及 \(\ell\gg\mathsf P,\ (Y_1,\ell)=1\) 冲突。

小 \(d_0\le\Delta\) 的 (2026′) 是 \(Y\bar P\) 在同一单位群上**减其均值的乘性二能**。每一端原 \(R_i\) 上的额外本地单位门删至多 \(O(L(N+\mathsf P))\) 个素对；固定单位类至多 \(O(1+M_1/t_0)\) 个真素对，其中的权有界。因而删改表在减均值投影的平方计数范至多 \(O(L(N+\mathsf P)(1+M_1/t_0))\)；以 Cauchy 配未切表仍有幂余，不是将单位门当独立概率。余下方差为
\[
 \frac1{\phi(t_0)}\sum_{\chi(t_0)\ne1}
   \left|\sum_Y\alpha_Y\chi(Y)\right|^2
   \left|\sum_P\omega_j(P)\bar\chi(P)\right|^2 .                         \tag{2027′}
\]
这是同一 \(j\) 的两端，非改为两个无关素集合的普通 BDH。低本原导子 \(f\le A^{.004}\) 的 \(P\) 和先用 \(\ll\mathsf P\)，再合实际 \(\#\{j|\ell\}\le L^C\)。\(f\le L^{C_1}\) 对真 \(Y\) 用区间 SW，小诱导缺素至多 \(O(L)\)；较大的 \(f\) 对真 \(Y\) 用乘性大筛，\(\sum_{t_0\sim L_0d_0,\,f|t_0}1/\phi(t_0)\ll L^{O(1)}/f\)，所得 \(L^{O(1)}(N^2/L^{C_1}+NA^{.004})\)。除去诱导余因子实际删 \(O(L)\) 个 \(Y\) 的平方误亦有幂余。高本原导 \(f>A^{.004}\) 才固定 \(j\) 后放大 \(\ell\) 范围（至多 \(A^{.00262+o(1)}\) 种 \(j\)）。取共轭使 \(|\sum\omega_j(P)\bar\chi(P)|=|\sum\bar\omega_j(P)\chi(P)|\)，两和的**绝对值乘积**于是来自 \(YP\sim M_1\) 的一张短乘积列、每位置软重至多常数。对原始角色的乘性大筛及 \(1/f\) 权给每 \(j\) 价
\(L^{O(1)}(M_1^2/A^{.004}+M_1 L_0)\)（\(d_0\le L^B\) 已含在对数内）。需要将原始 \(\chi_f\) 在 \(t_0/f\) 的真孔复原；可固定 \(b|(YP,t_0/f)\)，\(b>1\) 时 \(b\gg \mathsf P\)，每个数至多四个此种因子，Cauchy 至多 \(A^{o(1)}\)。按 \(bf|t_0\) 先合倒数，应用短 \(YP/b\) 列的大筛；非平凡 \(b\) 的总余价上界
\(A^{o(1)}\sum_{b\gg\mathsf P} b^{-1}[(M_1/b)^2+(M_1/b)(L_0 L^{O(1)}/b)]\)，即再合全部 \(j\) 仍有幂余。这里由于 \(M_1/L_0=F\gg A^{.05686}\)，高导两项都够；不是把全部 \(j\) 的个数乘到 SW 的低导误差。将 (2027′) 乘原 \(M/{\cal L}\) 在 \(R_i\) 的调和票，\(\ell\asymp L_0\) 仅除一次、小 \(d_0\) 与诱导余因子的倍数至多固定对数，即为所需 \( {\cal V}_0 L^{-J}\)。

### 5. 不同真实有理斜率的非零差商；同一基准的第二谱票

减完整周期后的实际正积，取 \(d_0\le\Delta\)。若为完成 \(R_i\) 要暂时恢复 \(P_i|R_i\) 的行，仍有 \(P_i\nmid\ell d_0\)，且 \(Y_i\nmid AP_i\)。新增真项必有 \(P_i|m_0\)；固定此 \(P_i,m_0,Y_i\) 从非零位移读 \(\ell,d_0,R_i\)、按 \(1+M_1/t_0\) 选伙伴、按其位移读 \(R_{3-i}\)，代价 \(\ll {\cal V}_0 A^{o(1)}/\mathsf P\)。本身完整均值按 \(P_i|R_i/d_0\) 的真调和倍数同省该素（有真倍数才计），兼有 \(F^{-1}\) 小端。不能要求 \(P_i\) 与对端的 \(R_{3-i}\) 互素。仍保原 \((R_i,A)=1\)。[ #279(5),(6)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/279-removing-the-shift-primes-before-completion.md) 逐个 \(p_0|A\) 的交替缩放在这两真实方程皆可做，因为 \(P_i\perp A\)。\(Z_*=Z_{*,1}Z_{*,2}|A,\ M'=M/Z_*, A'=A/Z_*\)。大 \(Z_*>A^\epsilon\) 在还未作谱分离时用真位移 \(A'P_i-m'Y_i\ne0\) 和同一斜率类人口，本身正项及完整均值各 \(\ll A^{o(1)}(M/Z_*)M_1(1+M_1/L_0)\)；即使所有 \(\tau(A)^2\) 原标签一起仍有幂余。小 \(Z_*\) 的末端原单位孔用 \(w_1w_2|Z_*\)，\(O(\epsilon)\) 聚到固定谱损。若 \(M'\) 在极端小于常数，仅当有真实 \(m'\) 时其倍段人数 \(\ll M'\)；完整均值直接带 \(M'\)。

给 \(P_1,Y_1,P_2,Y_2,\ell,d_0\) 的真非零差商
\[
 D_0=\frac{P_2Y_1-P_1Y_2}{\ell d_0}\ne0,\qquad
         Y_i\nmid A'D_0 .
\]
\(P_1,P_2\) 可相同，不需 \(P_i\nmid D_0\)。\(t_0=\ell d_0\) 与两 \(Y_i\) 互素（不能只靠尺度）。在 \(Y_i m'=A'P_i+t_0 u_i z_i\) 消 \(m'\)，有 \(Y_2u_1 z_1-Y_1u_2 z_2=A'D_0\)。故第一轮 \(m'\) 的 Poisson 真有限相在 \(Y_1u_2\) 上的系数为 \(A'D_0 h_{\rm sp}\overline{Y_2u_1}\)，实纠相另有 \(A'P_1h_{\rm sp}/(Y_1t_0u_1u_2)\)。后者及 Fourier 实帽按真实 \(A'P_1\asymp_{\log} M'N\) 作光滑分离，有限阶归一导数只花 \(A^{O(\epsilon)+o(1)}\)，不能再把 \(P_i\) 放入固定谱指标一次。#279(8) 的第二 Poisson 后混尖是 \(r_c=Y_2w_1,\ s_c=Y_1w_2\)，有限核 \(S(\pm A'D_0 h_{\rm sp}\bar r_c,j_{\rm sp};s_c v')\)，\((v',r_c)=1\)。第一零频是本身已算的正均值，第二零频 Ramanujan 按 \((A'D_0h_{\rm sp},s_c v')\le s_c(A'D_0h_{\rm sp},v')\) 只费 \(A^{O(\epsilon)+o(1)}H/K\)。

固定 \(Y_1,P_1\)，给非零整数 \(P_2Y_1-P_1Y_2\) 后 \(P_2\) 为模 \(P_1\) 一类且真区间长 \(O(P_1)\)，所以只有 \(O(1)\) 对 \(P_2,Y_2\)。非零差的 \(\ell,d_0,D_0\) 均从其因子读，再由 \(\ell\) 的因子读 \(j\)，并非再放一次全部 \(j\) 或 \(P\)。故 \(|D_0|\asymp F_0\) 有至多 \(A^{o(1)} M_1^2 F_0/F\) 个位置。固定位置之后两整谱频 \(|h_{\rm sp}|\sim H_1\lesssim H,\ |j_{\rm sp}|\sim J_1\lesssim N\)。Bessel 参数平方 \(\asymp A^{O(\epsilon)+o(1)}(F_0/F)(H_1/H)(J_1/N)\)，因为 \(AFHN\asymp_{\log} N^3K^2\)。其小端 \(7/64\) 税分别从真实位置数及两短频根长出。按 [#295(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md) 的证明取固定指标 \(A'|D_0|\) 而不合自由长 \(D_0 h_{\rm sp}\)。与谱层相交的素的整幂部只在 \(w_1 w_2\)，因为 \(Y_i\nmid A'D_0\)；按 sixprimetwooutputs §2 (5),(6) 的 Selberg 约模，好部 \(\kappa_{\rm good}\mid D_1\) 在第二臂调和 Cauchy 抵第一臂的 \(\sqrt{\kappa_{\rm good}}\)，坏部与非单位固定指标费 \(A^{O(\epsilon)}\)。用真实第一前因 \(M/(L_0 K^2)\)、第二 \(K\sqrt N\)、两范 \(\sqrt{J_1},\sqrt{H_1}\) 及位置，除 \({\cal V}_0=M M_1^2/L_0\) 只剩 \(N\sqrt H/K\) 和同两谱括号。即
\[
   \frac{|{\cal V}_{\ne0}|^2}{{\cal V}_0^2}
   \ll A^{O(\epsilon)+o(1)}\frac{N^3 L_0}{A\mathsf P}
       \left(1+\frac{\sqrt{A F}}{N^2}\right)\left(1+\frac{H}{N}\right).
                                                                         \tag{2028′}
\]
同一 \(P_i\) 出现在两个真实右帽与左帽，但真差商已经用尽其位置，自由谱频未再花一份 \(\mathsf P\)。此处
\((\log_A(L_0/M_1),\log_A(L_0 K/M),-\log_A K,-\log_A H,\log_A(H/K))
\le(-.056870,-.177450,-.359320,-.181670,-.177450)+o(1)\)。
设 \(E_1=3y+\lambda-1-p=3y+d+\gamma+z_a-1\)，中括号增量为 \(-E_1/2\)，末括号的指数在取正部前是 \(2(\lambda+\kappa)-\lambda-1-p\le-.074815\)。故平方比 \(\le A^{-.008385+O(\epsilon)+o(1)}\)。五个前门和 (2028′) 的数从独立的 \(\pi,d,\eta,\gamma,z_a,y\) 各端、以 \(p=\eta-\gamma,\ v=\pi-d\) 代入取得。依此次序先取充分小固定 \(\epsilon\)；完整 (2025′) 的小导部分只是任意负对数。外 Cauchy 所还的 \(\sqrt{ML_0{\cal V}_0}=M M_1\asymp_{\log} A\mathsf P^2\)，恰抵原 \(\mathsf P^{-2}\)。这付完整 \(011\)，没有先逼某一实钟变短。

末尾仅对三枚布尔门作有限容斥；例如 \(E_{010}=J_{010}-J_{110}-J_{011}+J_{111}\)。逐 \(e\) 可给所取状态的任意单位对偶号，有限个真实交各按本稿同一表重算，故得 (2021′)。\(J_{010}\) 的 (2024′) 上 \(D_{\rm phys}=w/P,\ V_{\rm phys}=v'\)，实权 \(P^{-1} M_{B_D}(w)M_{B_V}(v')\)，模 \(jwv'\)，目标 \(A\)，**不要求 \(P|w\)**。旧松 \(D\) 的单钟有真 \(V\)，不是本式的新 \(M_{B_V}(v')\)。未估的 \(E_{000}\) 也绝非另两张父的「已证单位」的交。

---

## I‑56：双自由三钟与单自由两钟的共同物理差；唯一修正是大右槽的两枚真素紧邻左短尺度

取 (1991′)–(1997′)、(1999′)–(2006′)、(2015′)–(2021′) 和 (2024′) 的原 [#531(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) 盒及其明确列出的书面输入。下文另在一段用 [#307(3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/307-triples-through-17-over-32.md) 的合数内列证明；没有形式化或无条件全余项结论。固定充分大偶数 \(A\)，\(L=\log(2A),\ O_*=O_J(AL^{-J})\) 对任意指定 \(J\)。在新、老两条路径回到同一组**原始**右素 \(D,V\)、同一 \(e=jP\) 和同一左输入 \(X,Y,Z,T\) 后再相减。记 \(E_{000}^{(3)},J_{010}^{(3)}\) 是 (2021′) 的三钟，\(G_D^+,G_D^-\) 分别是 (2000′) 两行，即仅松 \(D\) 的两钟原父在其自身 \(\mathcal H,P|k_D\) 与 \(\mathcal H,P\nmid k_D\) 上的量。它们的 \(k_D\) 不被识别为同一个采样整数。

写 \(x,y,z,t=(.150,.260,.290,.300)\pm.00005,\ d\in[.199815,.20006],\ \pi\in[.49995,.5],\ v=\pi-d,\ \eta\in[.06245,.06250],\ q=\pi+\eta,\ \gamma\in[0,.00262],\ p=\eta-\gamma\)。\(\log_A w_{\rm sc}=d+p+o(1)\)，\(D_{\rm phys}=w/P\) 不须为整数。\(T\) 为原一或两枚素数，若两枚则记 \(T_+\) 为已排序较大者，\(\log_A(T_+)_{\rm sc}\in[.149975,.16067]+o(1)\)。定义 \(X_* = X_{\rm sc}\)（单枚 \(T\)），或 \(X_*=\max(X_{\rm sc},(T_+)_{\rm sc})\)（两枚 \(T\)），各指**原独立实盒**的尺度，非依某一复制所选。令 \(\mathcal R_\gamma(w)\) 是 (1992′),(1999′) 那张一或两枚不同真素的既定表。真实差写 \(\mathfrak d_m(n;A)=1_{m|A-n}-1_{(m,n)=1}/\phi(m)\)。

本稿给出可同时验证的两个有号、逐 \(e\) 的比较：
\[
  \sum_e\left|J_{010}^{(3)}(e)-G_D^+(e)-{\cal C}(e)\right|
  +\sum_e\left|E_{000}^{(3)}(e)-G_D^-(e)+{\cal C}(e)\right|=O_* .
                                                                        \tag{2029′}
\]
其中修正只有**一套**物理表。对任意共同 \(|\omega(jP)|\le1\) 可写成
\[
 \sum_e\omega(e){\cal C}(e)
 =\sum_{j,P,w,\ g<h,\ X',Y,Z,T}
 \frac{\omega(jP)}{P}\,
 1_{\mathcal R_\gamma(w)}\,{\cal W}(P,j,gh,w,X',Y,Z,T)\,
 \mathfrak d_{j w g h}(X'YZT;A) .                                       \tag{2030′}
\]
这里 \(g,h\) 是两枚**真右素**，其积 \(V'=gh\) 在原 \(V\) 实窗；只有有序的一个表示，**没有** \(1/2\)、\(1/g\) 或 \(1_{P|w}\)。连前因算仅 \(1/P\)。\(X'\) 仍 \(z_0=\exp[L/\log^2(2L)]\)-粗，\(Y,Z,T_i\) 为原素，\((nPj wgh,A)=1\)。原 \(\mathcal W\) 含 \(e=jP,\ (w/P)gh,\ w/P,\ gh,\ n,\ A-n\) 的双侧实端、指定秩和原两对数；不添 \(w\perp gh\)。冲突的左右原素只按本模真单位门处理。可以在 (2030′) 的定义取下列限制（常数随 \(J\) 预选）：
\[
 g_{\rm sc}\ge X_*/L^{C_J},\qquad g\le h,\qquad
 X'=a\rho,\ P^+(a)\le A^{.0840},\ a<A^{.00290},\ \rho>A^{.0840}\ {\rm prime},
 \qquad a_{\rm sc}\ll L^{C_J}\min\{V_{\rm sc}/T_{\rm sc},\,w_{\rm sc}/Y_{\rm sc}\}.
                                                                          \tag{2031′}
\]
\(a=1\) 时 \(P^+(1)=1\)；准确的盒条件是 (2015′) 和该文允许于 \(1/P\) 端的加强；边界只差所选定的有界实倍率。因而若 \(V_{\rm sc}< X_*^2/L^{2C_J+2}\)，该盒的两比较**直接相等至 \(O_*\)**；普通符号仍是 (2029′) 第二式的负修正，不是把一个父的单位投影施到另一个父。在所有盒即使达不到空窗，\(h/g\le A^{.000285+o(1)}\)，且每枚皆 \(\gg X_*/L^{C_J}\)。本稿并没有估小其余整 \({\cal C}\) 或原恒字。

### 1. 先对接正负两条真实原路，再顺序做物理选因子

由 (2024′) 在 \(a=0,b=1,c=0\) 处，真目标是 \(A\)、原左实地址未缩、模为 \(jwV'\)；系数是 \(P^{-1} M_{B_D}(w)M_{B_V}(V')\)，\(B_D=\lfloor A^{.0200}\rfloor,\ B_V=\lfloor A^{.00040}\rfloor,\ M_B(s)=\sum_{u|s,u\le B}\mu(u)\)。与 (1996′) 的 \(G_D^+\) 相比，对端只从 \(1_{\mathbb P}(V')\) 变为 \(M_{B_V}(V')\)，包括单位参照与实窗均未变。这里先**保住全部 \(w\)**，用原 \(P^{-1}\) 逐 \(P\) 定后平均，没按两张图中的频率强行匹配。单自由父的两状态之和以 (1977′),(2000′) 返同一未剪 \(\mathcal T(e)\)；双自由父以 (2021′) 返同一 \(\mathcal T(e)\)，故作用于第一差的改动须在第二差完整取负。此项是等式的来源，而非假定两种分解正交。对两个差可以分别给任意单位对偶号，故有 (2029′) 的一范。

可先在前一真实差上将 \(M_{B_D}(w)\) 改为 \(1_{\mathcal R_\gamma(w)}\)。理由不是已证有号估计自动乘任意另一个投影，而是重做 (1996′)–(1997′)、(2001′)–(2003′) 的以下各项。给定 \(P\)，选大的整素幂及随后 \(w\) 的首次整幂前缀、最小素、三素里的两个小素，全部只读 \(w,j\)；所选行中的**完整**大右槽 \(V'\) 总归入一个右列（公共模，或 \(r_2\)，或全部内列）。其 \(M_{B_V}(V')-1_{\mathbb P}(V')\) 是这一列自己的固定除数幂表；在 \(\tau\) 截断尾照用 \(w jV'|A-n\ne0\) 的实际移位矩、负端的真实 \(\tau(jwV')^C/\phi(jwV')\) 调和矩。没有一行在 \(V'\) 用 SW 或开两份不相容的权。右槽的标签和 \(V' w/P,jP\) 端点在真实格先分离，分列时各标签由本整数因子读；(1997′) 后两行和 (2002′) 的较早失败门只比较有界数目的真实右标签。左 \(Y,Z,T_i\) 的低导实区间不加载高相，\(X'\) 共享先按 (2001′) 在真项、整周期分别还 \(L^{O(1)}(F^{-1}+z_0^{-1})\)。两组尺度仍仅用 \(v=\log_A V'_{\rm sc}\)，从未须 \(V'\) 真素。于是真三素 \(w\) 已在**本差**估掉，余 \(w\) 是 (2030′) 所列一或两真素。可保任意原 \(\omega(jP)\)，由于所有平方在 \(P\) 固定后进行。

### 2. 大右真两素出现之前：从截 Möbius 精确取出首达与大最小素

令 \(B=B_V\)。来自 \(V'\) 的某素整幂 \(\ell^k\parallel V',\ k\ge2,\ \ell^k>B\)，其原命中先由 \(\ell^k|A-n\ne0\) 及 \(\sum_{k\ge2,\ell^k>B}\ell^{-k}\ll B^{-1/2+o(1)}\) 支付，参照在 \(V'\) 上按同一倍数的倒数和，除数高度只在有幂余处使用。小素平方未被当作稀少。若全部 \(\ell\le B\) 的整幂部大于 \(B\)，取按素递增、第一次超过 \(B\) 的整幂前缀 \(g\)，则 \(B<g\le B^2,\ h=V'/g,\ (g,h)=1\)。这一状态 \(g,h\) 都是**整数**。末素整幂去掉后未达、\(P^+(g)<P^-(h)\) 是原两列可检的门，\(\sum_{a|g,b|h,ab\le B}\mu(a)\mu(b)\) 精确分出 \(M_B\)；端点比较按 #306 §4 用整数序位分离。此支在表 (2032′) 首行全付。

不然，小素整幂部 \(a_0\le B\)，恰 \(M_B(V')=\sum_{u|a_0}\mu(u)=1_{a_0=1}\)。因此 \(M_B(V')-1_{\mathbb P}(V')\) 精确留下全部 \(B\)-粗平方自由合数，带**正**权 1；若 \(a_0>1\)，这张表在本支为零。定唯一 \(g=P^-(V')\)，\(h=V'/g\)，此时 \(g>B\) 是真素，\(P^-(h)>g\)。不先要求 \(h\) 真素。每一个非空 \(\ell^1\) 物理格，含当前 \(g,h\) 的实比较与前面的 \(\mathcal R_\gamma(w)\)。下表 \(c=\log_A g_{\rm sc}\)，\(s=d+p,\ v=\pi-d\)。给相邻行有重合时按第一适用者选整倍格，不在获得估计后才取交。
\[
\begin{array}{c|c|c|c}
 c & U\text{、标记} & \ell\ ;\ \text{右内列}&\text{所用式}\\ \hline
 [.00040,.00280]&T&h\ ;\ jw g &\#528(1)\\
 [.00280,.03000]&YT,\ Y&jw h\ ;\ g &\#417(2)\\
 [.03000,.05700]&YZ,\ Y&jw h\ ;\ g &\#417(2)\\
 [.05700,.10800]&Z&jw\ ;\ (r_0,s_0)=(g,h)&\#307(3)\\
 [.10600,.14300]&X'Y,\ Y&jw g\ ;\ h&\#417(2)\ {\rm rough}\\
 [.14300,v/2+o(1)]&X',\ X'&g\ ;\ (1,jwh)&(2001′),\ X_{\rm sc}/g_{\rm sc}\ge L^{C_J}\\
 \text{余下五槽盒}&T_+,\ T_+&g\ ;\ (1,jwh)&(2001′),\ (T_+)_{\rm sc}/g_{\rm sc}\ge L^{C_J} .
\end{array}                                                               \tag{2032′}
\]
右 \(j,w\) 始终同列，故连二素 \(w\) 随 \(j\) 的实门也不必分着另认。真 \(P\) 给定后 \(\omega(jP)\) 放在同一 \(j,w\) 记录；\(w\) 的一或两素的真表示有界。左 \(X'\) 在第五行可以是粗整数：\(U=X'Y\) 的真 \(Y\) 表示有界，在 \(F=N/\ell_{\rm sc}\) 真实首差商前先用 (2001′) 的本原还孔、正负各合实际两份高矩后去共享，再用原 \(Y\) 的不扭短区间 SW，正如 (1997′) 的最后两档。倒数第二行 \(U=X'\) 直接用该式的完整粗区间 SW；选择 \(g,h\) 和 \(w\) 的任何次序比较都在右边，不能给 \(X'\) 高实扭。最后一行 \(T_+\) 原为真素，独立实盒内若须与 \(T_{\min}\) 比较，可先在不同倍段排序或保它给定后的真区间，不从已剪谱借该门。

重点说明中间的 #307 行。真 \(h\) 的每个素均 \(\ge A^{.057+o(1)}\) 且 \(g\) 本身是如此一枚素，因此两副本 \(\delta=(g_1 h_1,g_2 h_2)\) 若不超过前轮 \(L^{C_0}\)，必 \(\delta=1\)。大 \(\delta\)、同 \(Z\)、混合和双中心在 \(\ell=jw\) 的完整原周期作 #276 的真计数，\(\ell_{\rm sc}/Z_{\rm sc}\le A^{-.02739+o(1)}\)，\(j w g h/M\le A^{-.14745+o(1)}\)，\(M\asymp_{\log} A/Z_{\rm sc}\)。若本端含 \(Z|g_i h_i\)，原两项同为零；诱导或去单位比照 #276(3)，且本处 \(\ell_{\rm sc}<Z_{\rm sc}\)、\(h\) 也比 \(Z\) 小固定幂。两种 \(Z\) 不同才有 \(Z_1-Z_2=\ell f_0\ne0\)，其绝对值除 \(\ell\) 后 \(F=Z_{\rm sc}/\ell_{\rm sc}\ll g A^{-.02921}\)。依 #275(3),(4)，两部整光滑列来自本端 \(Z_2 g_1\)、另端 \(Z_1 g_2 h_2\)；\((Z_2g_1 h_1,Z_1g_2 h_2)=1\) 在该逆相域，\((h_1,A)=1\) 仍在其自己的有界系数。若两个 \(Z_i\) 跨本端模碰撞亦须按这份原域而非独立素模型处理。固定 \(Z_1,Z_2\) 从非零差读 \(f_0,\ell\)；含 \(jw\) 及其它实际标签的上界为固定除数幂。真实 \(g_i<h_i\) 及 \(g_i<P^-(h_i)\) 等经已付序位分离才作第二平方；短频、长频正是 #307(2) 包括合数 \(h,h'\) 的零差和非零差，故可用 (3) 主张的实际矩，不借首述 #307(1) 的其它 \(q\) 区域。

### 3. 一致端点与真实对数间距

(2032′) 首行 \(f=t-(v-c)\), \(H_0=2q+f-1,\ \sigma=q-v+c\)。四数 \((-f,2H_0-\sigma,3H_0-2t,1.5(q+f)-1)\) 上界为 \((-.000165,-.009540,-.216370,-.151885)\)。第 2、3、5 行用 \(f=\log_A U_{\rm sc}-\log_A\ell_{\rm sc},\ H_0=2q+f-1\) 和真标 \(Y\)；按 (2018′) 五数（含 #417 的 .00015、.0002 门）为
\[
\begin{array}{c|rrrrr}
YT&-.000050&-.051950&-.022750&-.019625&-.114850\\
YZ&-.017250&-.000950&-.001500&-.002625&-.089350\\
X'Y&-.004190&-.009445&-.00503125&-.005440&-.0935725 .
\end{array}                                                               \tag{2033′}
\]
第四行 \(\beta=z+c,\ \sigma=v-c,\ f=z-d-\eta\)。#307(3) 五式 \((-f,z+q-1,2\beta+\sigma-1,2\beta+q+2\sigma-2,\beta+q+4\sigma+7/96+4(1/4-\sigma)_+/3-2)\) 上界为 \((-.027390,-.147450,-.011715,-.257030,-.0357066)\)；\(H_0-\sigma\le-.03945\)，\(f-c\le-.029215\)。最后两行 \(\nu=\sigma=x\) 或 \(t_+\)，\(f=\sigma-c\)，只在真实比 \(\ge L^{C_J}\) 用。按 (2001′) 略去首个 \(-f\) 的八数上界是
\[
\begin{array}{c|rrrrrrrr}
X'&-.126550&-.135950&-.0971166&-.082786&-.003900&-.298400&-.139350&-.0376375\\
T_+&-.122880&-.139230&-.0934466&-.082687&-.003510&-.291060&-.117915&-.025905 .
\end{array}                                                               \tag{2034′}
\]
第二行只在上一实际比失败处用，即 \(c\ge x-o(1)\)；若 \(c-x\) 仅对数，前面的同短积、大 \(\delta\)、共享和本原中心依 (2001′) 仅用 \(L^{O(1)}/F\)，不乘小幂。所有数是以本稿开头的实上下端、各 \(c\) 端点（涉及 \(x\) 时用同一 \(x\)）逐一带入而来。此时未付者 \(g\ge A^{.143-o(1)}\)，\(g^3>V'\) 有固定余量，余 \(h\) 不可能合成；因大平方已付且 \(V'\) 为合数，恰 \(g<h\) 两枚真素，Möbius 系数为 1。由 \(V_{\rm sc}\le A^{.300185+o(1)}\) 和 \(X_{\rm sc}\ge A^{.14995+o(1)}\) 得所述比值窗。进一步如保原有 \(T_{\rm sc}/V_{\rm sc}\) 及 (2004′) 的真比检验，只能在该物理两素表重做，不能免费移其它频率掩膜。

说明 (2031′) 的左端。此时先到两枚真素的物理表，不在 E000 中新增一个 \(X'\) 因子图。把 (2017′) 的两条 \(g_0Y\) 付款在本表重做：\(V'=gh\) 整进原 \(V\) 列，\(X_*,T_+\) 的盒先固定，\(V'\) 自身恢复有序两个素而不看 \(Y\) 或新 \(g_0\)；\(\mathcal R_\gamma(w)\) 及 \(j\) 的实际标签同在 \(jw\)。真 \(g_0,b_0\) 共享、本原、正负高矩与低导 \(Y\) 各依 (2017′) 前提，(2018′) 五数不变。然后在 \(a=(X')_{\le A^{.0840}}<A^{.00290}\) 的余下物理表重做 (2019′),(2020′)，以 \(\ell=V'\) 并将其两素表示归外列，\(t_R=jw\)。在 \(a_{\rm sc}Y_{\rm sc}/w_{\rm sc}\) 检验则取 \(\ell=w,\ t_R=jV'\)，给定 \(P\) 后 \(\omega\) 只看 \(j\)；\(\mathcal R_\gamma\) 跨 \(j,w\) 的固定个数整数比较照 (1997′),(1999′) 分离，未扭真 \(Y\) 不改。先选真实多槽格再择行，末次 \(a_{\rm sc}\) 的两比约束不须回头截此前的方差。于是 (2031′) 完整成立。若 \(V_{\rm sc}/T_{\rm sc}\le z_0/L^{C_J+2}\) 则实际 \(a=1\)，适用原指定的左 \(\log(n/a_{\rm left})\)，其中分母仍取其原槽。

### 4. 局部真实大小而非全宽估计

补一个同一修正的可量化后果。只固定 \(j,P,V',T,w\) 在各一个倍区间，不另外预选 \(g\)；两素 \(T\) 时可固定组成素的原指数盒。同传统单倍框 (1998′) 相比有额外一个可见的对数密度：
\[
 \big|{\cal C}\big|_{\rm one\ box}\ll
 A L^{-4+o(1)}
 \bigl(1+\log_+(V_{\rm sc}/X_*^2)\bigr),\qquad
 \log_+(u)=\max(0,\log u).                                                \tag{2035′}
\]
这里左边指 (2030′) 这个真实倍框各项取绝，\(|\omega|\le1\)；常数可依 \(J\)，\(\log L\) 计入 \(L^{o(1)}\)。固定 \(j,P,T,w,g,h\)，\(H_*=X'YZ\le A/T,\ (H_*,j w g h)=1\) 的中心与 \(H_*\equiv A\bar T\bmod j w g h\) 的真进程均可用 (1998′) 的整 Brun 上筛。每个 \(H_*\) 的 \(Y,Z\) 选择有界，\(P^-(H_*)>z_0,\ A/(Tj wgh)>A^{.1373}\)。给定模的相对人口均至多常数倍 \(A/[T\phi(jwgh)\log z_0]\)，若 \(T\) 非模单位则原项为零。由两枚真素有序且 \(g\ge X_*/O(L^{C_J})\)，其倒数和对一个 \(V'\) 倍段为
\(\ll L^{-2}(1+\log L+\log_+(V_{\rm sc}/X_*^2))\)：可能 \(g\) 只在这么多个倍段，各 \(\sum_{g}1/g\ll1/L\)，每个 \(g\) 后 \(h\) 也只一倍段。其余三项 \(P,T,w\) 的倍段倒数和各 \(\ll1/L\)，\(j\) 的为 \(O(1)\)；\(\phi(m)^{-1}\le m^{-1}L^{o(1)}\)，再乘原两个对数及 \(1/\log z_0=L^{-1+o(1)}\) 即得。没有把每个标签的独立素筛密度乘入同一个进程。这个额外对数在 \(V_{\rm sc}/X_*^2\) 至多对数幂的真实盒最清楚；全宽所有框数与仍在 (2030′) 的真实两素差不能抹去。
