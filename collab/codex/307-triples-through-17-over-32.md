# 三枚左素数的局部估计与六枚的整个 $be\le A^{17/32}$

## 1. 目标

保留 [298 第 1 节](298-the-lower-half-products.md) 的 $A,n,L,\mathscr A_5,v,l(v),U,\mathcal B,W^\circ$、各取整与互素条件。对每个充分大的偶数 $A$，在下述书面输入下
$$
 \boxed{\displaystyle
  \sum_{\substack{\mathscr A_5,\ b\in\mathcal B,\ 1\le e\le U,\ (e,A)=1\\
                    be\le A^{17/32}}}
       (l(v)-3)(\log v)\,W^\circ(av;b,e)\ll A L^{-1/2}.}             \tag{1}
$$
先由 298 去掉 $be\le A^{21/40}$，本篇用
$$
   .525<q=\pi+\eta\le17/32,\quad\pi=\log_A b,\quad
   \eta=\log_A e,\quad .4625<\pi\le.5,\quad .025<\eta\le.0625.
$$
固定任意 $J>0$，由 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 可先去掉有一枚左素数的指数 $\le.144$ 的情形，费用 $O_J(AL^{-J})$。确实 $-2+7/96+2q+6(.144)\le-.00058$。整格和穿格处理同 298，允许先限制各槽到子区间。以下均要求 $\min(n,A-n)\ge A/L^{C_0}$，故左指数之和在 $[.99999,1]$，所有固定极限不等式允许一致 $o(1)$ 的尺度扰动。

## 2. 合数内除数的非零差值

先改进 [276 式 (4)](276-using-composite-divisors-of-the-right-variable.md)。保留其 $z_1=ss',\ y=f(hs'-h's)$，$s,s'\asymp S$ 为正整数，不要求互素。设 $1\le |f|\ll F,\ 1\le|h|,|h'|\ll H,\ 1\le H\lesssim S$，$K\ge1/2$。系数按 $z_1,y$ 合并，每个标签的绝对权 $\lesssim1$，仍用 $\lesssim$ 允许任意指定的 $A^\epsilon$。则
$$
           \sum_{z_1,\ 0<|y|\ll K}|b_{|y|,z_1}|^2
                           \lesssim S H K.                            \tag{2}
$$
这里 $F$ 及其余尺度最多是 $A$ 的固定幂。给定非零 $y$ 和 $z_1$，有 $\lesssim1$ 种 $s,s',f$。故固定这三个标签，对 $k=hs'-h's\ne0$ 的重数平方求和即可。

记 $g=(s,s')$。若 $g\le S/H$，固定 $k$ 后由解的步长重数 $O(1)$。于是可反过来固定 $h,h'$，写 $a=(|h|,|h'|),\ M=\max(|h|,|h'|)$，非零 $k$ 只有 $O(K/(|f|a))$ 个。给定 $k$，可能的 $s,s'$ 至多 $O(1+Sa/M)\lesssim Sa/M$。合计 $1/M$ 为 $O(H)$。这是 [301 第 2 节](301-the-difference-with-variable-hecke-divisor.md) 的直线计数。

若 $g>S/H$，固定 $s,s'$，现在 $k$ 只能是 $g$ 的非零倍数，重数 $O(Hg/S)$。对固定 $f$，该部分至多
$$
   \ll\sum_{S/H<g\ll S}\left(\frac Sg\right)^2
               \frac K{|f|g}\left(\frac{Hg}S\right)^2
       \lesssim \frac{K H^2}{|f|}\lesssim \frac{K S H}{|f|}.
$$
两段都能按 $1/|f|$ 合计。零差值没有使用上述计数。

回到 [275 第 2–3 节](275-the-full-e-window-with-two-right-primes.md) 的两次平方。定义 $N\asymp u,\ NM\asymp_{\log} A$，$be=l r_0 s_0$，尺度 $P,R,S$，$B=NR,\ F\asymp N/P,\ H\asymp_{\log} PR^2S^2/M$。置
$$
 \beta=\log_A B,\quad \sigma=\log_A S,\quad
 f_*=\beta+\sigma-q,\quad h_*=\beta+\sigma+q-1.
$$
则 (2) 相对于 $F S^2 H^2$ 有 $K/(FHS)$，吸收 Bessel 权的 $(FHS/K)^{7/32}$，**不再需要** $(FHS)^{7/32}\lesssim H$。可用以下充分条件，所有严格不等式都有固定余量
$$
\begin{gathered}
 f_*>0,\qquad \log_A N+q<1,\qquad 2\beta+\sigma<1,\qquad
                    2\beta+q+2\sigma<2,\\
       \beta+q+4\sigma+\Delta<2,\qquad
 \Delta=\min\left\{7/64+(1/4-\sigma)_+,\,
                    7/96+4(1/4-\sigma)_+/3\right\}.                \tag{3}
\end{gathered}
$$
仍须按 276 验证短列的完整周期和分解条件。第三式给 $FH/S$ 有幂节省，也给 $H\ll S$，第四式付补全零频。$\Delta$ 的首项依 276，次项依 [306 第 5 节](306-three-right-groups-in-the-high-range.md) 第 2 行的共用光滑列及 [011 式 (1)](moments/011-smooth-indices-at-arbitrary-levels.md)。长列现在用 (2)，同一层 $z_1$ 仍只拆成 $s,s'$ 和各自标签，$f$ 已合入差值。这里及以下**不使用** 305 对单枚素数的加强。

## 3. 三枚的判据

设左边有三枚素数，其升序指数为 $r,t,w$，乘积 $u$ 的指数 $\nu=r+t+w$，满足
$$
         .144\le r,\qquad .5\le\nu\le.53175,\qquad u/b\ge L^{B_*}.    \tag{4}
$$
在各自独立的素数区间上，剩余左列为乘积 $m$，$um\asymp_{\log}A$，带固定除数幂和对数幂包络。右侧原素数 $b$，$e$ 可带任意有界权。则在第 1 节所列尺度内、先固定任意 $J$ 再取 $B_*$ 充分大后，中心化的格和为 $O_J(AL^{-J})$。$u/b$ 的下界是选定格的尺度条件，先在原格选好三枚，不在格内再做联合筛选。$b$ 的权只用区间和对数。右端 $be$ 的两个端点若横穿物理格，按 306 第 2 节先去掉边带，$k$ 光滑化后不保留秩比较。

**两种直接情形。** 用 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md)，将 $b$ 保留在第一次平方外，$\rho=\eta$。目标是
$$
        \tfrac32(\nu+\eta)<1,\qquad
  3\nu-\pi+2\eta-1-\tau<0,\qquad
   \nu+\eta+\tfrac32\tau-1+7/192+\tfrac23(1/4-\tau)_+<0.
$$
第一项显然。若 $\nu\le.514$，取 $\tau=r+\eta$。$r\le\nu/3$，后两项分别至多 $-.002,-.02$。若 $\pi\ge.486$，$\eta\le.04525$，取 $w\le.206$ 时 $\tau=w+\eta$，其余 $\tau=w$。由 $\nu/3\le w\le\nu-.288$ 得对角至多 $-.006$，$\tau\le.25125$，谱项至多 $-.009$。

**余下 $\nu\ge.514,\ \pi\le.486$。** 要选出三枚中一对作 275 的短列，其指数和记 $B_1$。另指定一枚左素数，指数 $a_*$，用于先换掉 $b$。按以下规则选。

* 初取 $B_1=t+w$。若 $t+w>.3775$ 而 $r+w\le.3775$，改取 $B_1=r+w$。有 $.33275\le B_1\le.38775$，因为初值至少 $2\nu/3\ge.3426$，改取时 $w>.3775/2$。若最终 $B_1>.3775$，则 $r+w>.3775$，故 $t<.15425$，另记 $B_2=r+t\in[.288,.3085]$。
* 当 $B_1\ge.3426$ 时取 $a_*=r,\ f_0=.1438$；否则取 $a_*=t,\ f_0=.154$。后一种情形 $B_1=r+w$，所以 $.1714\le t\le.194$。

因此
$$
 \begin{gathered}
    .144\le a_*\le.194,\qquad a_*-f_0\ge.0002,\\
             B_1+f_0-\pi\ge.0004,\qquad 3 f_0<\pi .                  \tag{5}
 \end{gathered}
$$

## 4. 右侧的两次方差

取 $F_0=\lfloor A^{f_0}\rfloor$。按 [306 第 2 节](306-three-right-groups-in-the-high-range.md) 先处理权 $\mathbf1_{P^-(b)>z_0}M_{F_0}(b)$，写 $b=l_0 k$，$t_0=\log_A l_0\le f_0+o(1)$。第一轮只以指数 $a_*$ 的单枚素数作短列。记 $K$ 为 $k$ 的长度尺度。分为两段。

* $t_0\le.07$。取公共模数 $el_0$。[279 式 (9)](279-removing-the-shift-primes-before-completion.md) 的平方比值指数至多 $-1+7/64+1/4+2a_*+t_0+\eta\le-.12$。公共模数比短列小至少 $.0115$ 个指数。$H_0$ 的指数 $q+\pi-t_0+a_*-1\ge.0615$。
* $t_0\ge.07$。公共模数 $l_0$，$e$ 留在内列。用 [292 第 2 节](292-inner-divisor.md)、[295 式 (5)–(6)](295-two-cusp-product.md)。公共模数比短列小至少 $.0002$ 个指数。$H_0$ 的指数 $2q-t_0+a_*-1\ge.0502$，$K$ 的指数至少 $.3085$，$H_0/K$ 的指数 $q+\eta+a_*-1\le-.21225$。最后非零频率平方比值指数至多
$$
    3a_*+4\eta+t_0-1+(.5-2a_*-2\eta)_+
                      +(a_*+\eta+2\pi-2t_0-1)_+\le-.009 .
$$
这由展开两项正部取四个上界即可。小公因子按 292 式 (3) 约去后再做 279 式 (5) 的平移约分。

两段混合项的比值指数都至多 $q+a_*-1\le-.27475$。$a_*$ 比 $\eta$ 大固定量。由此可在原格上把真素数 $b$ 换成 $-C_{F_0}(b)$，中心仍在 $be$ 上，误差任意对数精度。

**选右除数。** 每个余下的 $b$ 有除数指数 $\delta$ 满足
$$
                          f_0\le\delta\le\pi/2.                       \tag{6}
$$
若有素因子指数至少 $f_0$，由 $P^+(b)< b/F_0$ 及补因子为整数，任取该素数及其补因子中较小者。否则按递增顺序相乘，首次达到 $A^{f_0}$ 时指数小于 $2f_0$，再取该积与补因子中较小者，因 $3f_0<\pi$。用 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分离选择条件。具体只需将 $\le A^{.00001}$ 的小素数从第一步开始连乘，若它们的总积不足 $A^{f_0}$ 则把它们整体作一个槽继续。规模以上的素因子数有绝对上界。若有单枚大素因子优先按第一种选择。第一个选择条件使用整数 $\lfloor A^{f_0}\rfloor$ 及严格或非严格比较，故所有行只选一次。记所得除数为 $d$，$b=dV$。

**应用 (3)。** 再按实际尺度取格，跨下列分界的格按任一实际代表点决定分组，用统一余量吸收 $o(1)$。左列的 $B_i$ 表示那两枚左素数之积的指数。右列按下表指定。第一行优先。

| 使用条件 | $\log_A N$ | $(l,r_0,s_0)$ | $(\beta,\sigma)$ |
|---|---|---|---|
| $\delta\le q-B_1+.0002$ | $B_1$ | $(V,1,de)$ | $(B_1,\delta+\eta)$ |
| 其余且 $B_1\le.3775$ 或者其余且 $\delta\le.203$ | $B_1$ | $(Ve,1,d)$ | $(B_1,\delta)$ |
| 其余 | $B_2$ | $(V,e,d)$ | $(B_2+\eta,\delta)$ |

差商指数 $f_*$ 在三行分别至少为 $.0004,.0002,.005$。首行用 (5)，末行用 $B_2+.203-\pi\ge.005$。逐行的其余上界为
$$
\begin{array}{c|ccc}
    &\sigma&2\beta+\sigma&\beta+q+4\sigma+\Delta\\ \hline
 1&.2612&.983&1.983\\
 2&.243&.998&1.998\\
 3&.243&.985&1.991
\end{array}
$$
第一行用 $\sigma\le q-B_1+.0002+\eta$，代入 $\Delta$ 第二项，展开正部后两式关于 $B_1$ 都递减。后两行用 $\Delta$ 第一项。又 $\log_A N+q\le.919$，$2\beta+q+2\sigma\le1.8$。两素数短列、$de$ 合并、$l=Ve$ 合并和相同槽的误差如 306 第 4–5 节。$d$ 可能是合数，(2) 正为此用。由 (3) 得到第 3 节的三枚判据。

## 5. 取得 (1)

沿 [298 第 3 节](298-the-lower-half-products.md)，若最大三枚的积小于 $\sqrt A L^{B_*}$，则六枚长度只差对数幂，取原总质量估计。否则取最小的 $\ge\sqrt A L^{B_*}$ 的子乘积 $u$。若 $\nu\ge q+.0005$，用 [013 第 2–3 节](moments/013-the-smallest-left-product-above-the-midpoint.md)，包括 298 第 3 节所述 $U_+\le A^{.514}$ 时的补充。该整模判据原已允许 $q$ 到 $9/16$。若 $\nu\le q+.0005\le.53175$，$u$ 至少有三枚（否则补集至少四枚），至多三枚（因为 $4(.144)>.53175$）。所以 (4) 成立。

作物理格时可以先按左槽确定最小子积，端点误差同 298。亦可用 [302](302-a-thin-left-product-and-the-endpoint-prime.md) 对乘积和 $b$ 都接近平方根的薄段单独取绝对质量。选取三枚所需的格内区间不依赖换掉的 $b$ 的素数性质，原 $l(v)$ 与 $\log v$ 的分离仍在最前面完成。固定精度取各格的估计，合计即得 (1)。特别是下游处理 (4) 时不再需要对 $e$ 挑选非平凡的除数。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_307.py`。[整数测试](check_307.py) 有 184,444 个非零差值和 996 个零差值，包含 26,468 个大公因子下的不同 $(s,s',k)$ 标签。52 个二进块另作有限平方和检查。三枚尺度中首、中、末三行分别核对 21,523、68,255、232 次；其中 6 个样本不满足旧的 $K_0^{7/32}\le H$ 尺度限制。[TripleUpperRange.lean](TripleUpperRange.lean) 的 15 条局部声明通过 Lean 4.36.0 及锁定 Mathlib 的编译检查，公理为标准三项的子集。这些程序没有核验完整的无穷估计。
