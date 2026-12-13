# 右侧平方自由内组的加强判据

## 1. 适用范围

逐个充分大的 $A$，在 [306 第 4–5 节](306-three-right-groups-in-the-high-range.md) 已分离的物理格上考虑
$$
 \sum_{u,m_1,l,r_0,s_0}
       \alpha_u\beta_{m_1}\lambda_l\,\rho_{r_0}\kappa_{s_0}
             D_{l r_0 s_0}(u m_1),\qquad
 D_d(n)=\mathbf1_{d\mid A-n}-\frac{\mathbf1_{(n,d)=1}}{\varphi(d)}.
$$
$u$ 是一个或两个指定的左素数槽之积，素数 $>A^{.1336}$，区间权及对数同 306，余下左列及各右列是固定除数幂和对数幂包络的独立权。保持 $(u,A)=(l r_0 s_0,A)=1$。涉及中心和端点的原始删项由引用的整格处理负责。右侧把平方自由的粗糙 $b$ 的各素数槽分到三列，$e$ 带 $\mu(e)$ 放入其中一列，某列可为 1。要求 $s_0$ 为平方自由。当 $e$ 并入这一列时，可先在该列要求它与列中 $b$ 的部分互素。被删的真项有某个 $p>z_0=\exp(L/(\log(2L))^2)$ 满足 $p^2\mid A-n$，其中 $L=\log(2A)$，$0<A-n\le A$。这样的 $n$ 总数 $\ll A/z_0$，用 306 的移位除数矩及 Cauchy 后任意对数精度仍成立。中心用
$\sum_{d\ll A,\ p^2\mid d}\tau(d)^C/\varphi(d)\ll_C L^{O_C(1)}/p^2$
再对 $p>z_0$ 求和。未要求不同右列普遍互素。

取 $u,m_1,l,r_0,s_0$ 的尺度依次为 $N,M,P,R,S$，$NM\asymp_{\log} A$。令
$$
   B=NR,\quad F=N/P,\quad H\asymp_{\log} PR^2 S^2/M,\quad
   \beta=\log_A B,\quad q=\log_A(PRS),\quad \sigma=\log_A S,
$$
以及 $f_*=\beta+\sigma-q,\ h_*=\beta+\sigma+q-1$。在以下条件下，该格的和为 $O_J(AL^{-J})$，$J>0$ 任意
$$
 \boxed{\begin{gathered}
 f_*>0,\quad \log_A N+q<1,\quad 2\beta+\sigma<1,\quad
                    2\beta+q+2\sigma<2,\\
 3 f_*\le\sigma,\qquad 2 h_*\ge\sigma,\\
 \beta+q+4\sigma+
             2(.25-\sigma)_+ +(11\sigma/17-h_*)_+<2 .
 \end{gathered}}                                                     \tag{1}
$$
各严格不等式要求统一正余量。非严格的两式在对数、$A^{o(1)}$ 和取格误差下按任意预定小幂理解。这里没有限制 $s_0$ 是单素数，也不把 $A$ 当作固定平移常数吸收入估计。

## 2. 两次平方

对照 [307 式 (3)](307-triples-through-17-over-32.md)，前四式未变。第一轮外列为 $l,m_1$。先截去标签数超过足够大对数幂的项，按 306 的整格除数矩恢复。小 $\delta=(r_{0,1}s_{0,1},r_{0,2}s_{0,2})\le L^{C_2}$ 的完整周期由 [276 式 (3)](276-using-composite-divisors-of-the-right-variable.md) 的本原特征展开及删单位标签处理，$PL^{C_2}\ll N A^{-c}$，$c>0$。该处 $.134$ 换为 $.1336$，仍有整段真素数的 Siegel–Walfisz 界。大 $\delta$ 和共享左素数仍按同一真项、周期的计数处理，$PRS/M$ 有固定幂节省。小 $\delta$ 若非 1，只能来自带 $e$ 的那一列，把该列除以 $\delta$ 后长度只变化对数幂，$s_i$ 仍平方自由。若 $e$ 在 $l$ 中则 $\delta=1$。

按 [275 式 (3)–(4)](275-the-full-e-window-with-two-right-primes.md)，$u_1-u_2=l\delta f\ne0$，在第二次 Cauchy 前保留 $s_1,h$ 的和。光滑分离在整条 $h/H$ 实轴上完成，做法同 [305 第 5 节](305-the-free-quotient-in-the-second-square.md)，整数 $h=0$ 在取和时删去。$f\mid u_1-u_2$ 只用来数外列，$l$ 可恢复。在非负平方和内放宽外列，$d=u_2 r_1,\ c=u_1 r_2 s_2$ 的分解重数至多除数级。要求正是 $(d s_1,c)=1$，内权还含 $(s_1,A)=1$。没有从 $r_1$ 和 $s_1$ 的不同乘积中额外筛去相等素因子。目标成为
$$
     \mathcal W\ll \mathcal D A^{-c'},\qquad
     \mathcal D=B^2 S^3,\qquad c'>0 ,
$$
其中 $\mathcal W$ 如 [387 第 2 节](387-moving-the-quotient-before-completing-the-square.md)。由 $F H/S\asymp_{\log} A^{2\beta+\sigma-1}$ 及 (1)，该文的两个零项已合格。

## 3. 非零项

沿用 387 的 $g,m,s,t,Q,k,u,j$，本节 $u$ 是该文约去 $g$ 后的差商，左侧短变量已合并。取 $m\asymp M_0$。令 $1/2\le X\ll F/g,\ 1/2\le J_1\lesssim S/g$ 为 $u,|j|$ 的尺度。于是 $Q_*=S^2/M_0$，位置数 $\lesssim Q_*$。按 387 式 (3)–(4) 使用两尖点公式。在 $A k$ 一侧只抽出 $A$，按 [287 式 (4)](287-the-spectral-bound-for-the-balanced-difference.md) 的层外反演，固定一个 $v\mid A,\ \mu(v)\ne0$ 后有指标 $A/v$ 和 $k=v n$。有 $(v,Q)=1$，$v$ 平方自由。不抽出差商。

先说明连续和全纯谱的估计。按 $K=C_2 H S/(m D')$ 分块。光滑乘积列长 $\lesssim F S/g^2$，二范数 $\lesssim\sqrt{X J_1}$。若长度超过层，需要支付
$(1+F M_0/S)^{1/2}\lesssim\sqrt{M_0}$。差值列长 $\lesssim HS/m\lesssim Q$。用 388 第 2 节 $D=1$ 的计数对任意 $v$ 有
$$
   (D')^{2\theta}\sum_n |b_{v n}|^2
       \lesssim H^2(1+mH/S)(D')^{2\theta}(1/H+1/D')
       \lesssim H^2 M_0 .
$$
因 $D'\lesssim HS\lesssim H^3,\ 6\theta<1$。连续及全纯谱的层外本征值只付除数界，故两次谱大筛合计除 $\sqrt{X J_1}\,H$ 外至多多付 $M_0$。小 $J_1,X$ 的损失在下文一起计入。

对 Maaß 尖点谱，照 [350 第 4 节](350-two-fourth-moments-for-the-six-prime-range.md) 先在每个本原表示的旧空间内 Cauchy。其后用 $\mathbb E$ 表示对所有位置和旧空间权的和除以 $Q_*$。各项在谱高度截断后分离，跨 $k=0$ 的共同实轴核按 [388](388-the-fourth-moment-with-a-shared-inner-divisor.md) 处理，因 $Z^2$ 中除 $1/D'$ 以外正是 $(gJ_1/S)(gX/F)$ 乘一个对数尺度的正参数。对固定指标、乘积列、差值列用 $2,4,4$ 次 Hölder。三份依次至多
$$
  \left(1+\frac{\sqrt A}{Q_*}\right)^{1/2}
    \lesssim M_0^{1/2}A^{(.25-\sigma)_+},\qquad
  M_0^{1/12},\qquad
  M_0^{3/4}\max(1,\sqrt{R_0/S^{6/17}}).
$$
首项用 350 的未缩放向量提升及固定指标二阶界，后两项分别为 387 式 (5) 和 388 式 (1)，$R_0=S/H$。归一化以外的基本量为
$$
  \frac{(BS/\sqrt{M_0})\,Q_*\,\sqrt{XJ_1}\,H}{B^2 S^3}
       \left(\frac{FS}{g^2 X J_1}\right)^\theta
     \lesssim \frac{H\sqrt{FS}}{B g M_0^{3/2}}.
$$
$1/2-\theta>0$，故短块没有额外损失。$M_0$ 合回后的指数
$-3/2+1/2+1/12+3/4=-1/6$；连续及全纯谱给 $-1/2$。对 $g$ 作调和求和。最终相对于 $\mathcal D$ 的费用至多
$$
   \lesssim \frac{H\sqrt{FS}}B
       A^{(.25-\sigma)_+}\max(1,\sqrt{R_0/S^{6/17}}).
$$
其平方的指数是 (1) 末行左端减 2，有固定幂节省。这证明所述判据。

## 4. 一段旧判据未覆盖的范围

例如
$$
       .354\le\beta\le.355,\quad .266\le\sigma\le.269,\quad
                      .561\le q\le.5625 .
$$
此时 $f_*\ge.0575,\ 3 f_*\le.189,\ h_*\ge.181$，有 $17h_*>11\sigma$。对角 $2\beta+\sigma\le.979$，补全零频 $2\beta+q+2\sigma\le1.8105$。又有 $\log_A N\le\beta$，(1) 谱项至多 $1.9935$。307 式 (3) 的同一谱项则至少 $1.979+7/96>2$。例如左侧两枚 $.1775$，取右侧 $.5$ 的粗糙整数的一组指数 $.205$，与 $\eta=.0625$ 的 $e$ 一起放入内组，$r_0=1$，便落在新范围。这里举的是分组后方差的适用例，尚未由这一例合回真素数 $b$ 的整格。

## 5. 复验边界

在仓库根目录运行 `python -B -X utf8 collab/codex/check_389.py`。[复算](check_389.py) 检查 1,792 组互素置换、945 组新增的非互素标签、8,772 行有限 Fourier 正交，以及 17,428 组差值相位，其中 133 组同时有共有因子和非平凡逆元约分。另用本原系数的有限递推模型检查 2,716 个删 Euler 系数、3,600 个旧缩放乘积，包含 92 个两种公因子重叠的例子。大 $v$ 及对偶长度各核对 9,792 和 1,236 组有理数数据。

[QuotientTransfer.lean](QuotientTransfer.lean) 在锁定 Lean 4.36.0 / Mathlib 上复编，10 条局部定理无警告通过，公理仅用 `propext`、`Classical.choice`、`Quot.sound`。包括有限和非负扩张、逆元与尺度等式、大小两段的指数和第 4 节的连续范围。无穷谱估计及 (1) 推出整格界的分析论证未形式化。
