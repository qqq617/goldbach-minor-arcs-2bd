# 单位类中心的完整 Möbius 和

## 目标

继续 [291](291-marked-cofactor.md)。取 $L(A)=1+\log(A+2)$，$U(A)=\lfloor A^{1/16}\rfloor$。给定自然数 $J$，要对所有充分大的整数 $A$、所有正整数 $g,D$ 满足 $g\le A^{1/256}$，$D\le A^2$，证明
$$
 \left|\sum_{\substack{1\le m\le U(A)/g\\(m,D)=1}}
          \frac{\mu(m)}{\varphi(m)}\right|\le L(A)^{-J}. \tag{1}
$$
这里的截断取整，$D$ 允许随 $A$ 变化。此界应先用于整个中心，再对带中心的差分组。

## 有限卷积

记
$$
 H(D,y)=\sum_{1\le k\le y,\,(k,D)=1}\mu(k)/k .
$$
先证对所有 $D,y\in\mathbb N$ 有
$$
 \sum_{\substack{1\le m\le y\\(m,D)=1}}\frac{\mu(m)}{\varphi(m)}
 =\sum_{\substack{1\le d\le y\\(d,D)=1}}
   \frac{\mu(d)}{d\varphi(d)} H(Dd,\lfloor y/d\rfloor).             \tag{2}
$$
按 $m=dk$ 合并，内层互素要求 $(d,k)=1$。当 $m$ 非平方自由时，互素的 $d,k$ 中至少一个有平方因子，故所有项为零。在其余情形每组因子都互素，利用 $\varphi(d)\varphi(k)=\varphi(m)$ 与 $\sum_{k\mid m}\varphi(k)=m$ 即得。右侧的模数含 $d$，不能直接删掉这项互素要求。

## 估计及取整

取 $B=A^2U(A)$。使用 `harmonic_mu_all`，其变量为 $B$，要求 $1\le Dd\le B$ 和 $B^{1/40}\le\lfloor y/d\rfloor\le B$，结论为 $|H|\le L(B)^{-J-2}$。这里 $y=\lfloor U(A)/g\rfloor$，所以第一项要求及求和上界自动满足。若 $d\le L(A)^{J+3}$，则对充分大的 $A$ 有 $d\le A^{1/256}$。利用
$$
 \frac1{320}+\frac{33}{640}+\frac1{256}+\frac1{256}=\frac1{16},
 \qquad B^{1/40}\le A^{33/640},\qquad 2\le A^{1/320},
$$
可得 $2 B^{1/40}gd\le A^{1/16}$。若 $k=\lfloor U/(gd)\rfloor<B^{1/40}$，则 $A^{1/16}<U+1\le(k+1)gd\le 2 B^{1/40}gd$，矛盾。此处取整没有减少下界。

若 $d>L(A)^{J+3}$，用 $|H|\le L(A)$ 即可。两种情形统一给出 $|H|/d\le L(A)^{-J-2}$。由 $\varphi(k)\le\varphi(d)$ 对 $k\mid d$ 成立，再用一次除数求和恒等式，得 $1/\varphi(d)\le \tau(d)/d$。对 (2) 取绝对值，调用 `tau_harm` 在 $k=1$ 时的界 $\sum_{d\le A}\tau(d)/d\le L(A)^2$，即得 (1)。

## 已核验的范围

[TotientCenter.lean](TotientCenter.lean) 的 `GoldbachCollab.MajorBridge.unitMu_convolution`、`unitScale_input`、`unitHarm_scaled`、`unitMu_all` 分别给出 (2)、取整后的下界、统一逐除数估计和 (1)。`divisor_rectangle` 对任意加法交换幺半群成立，`totient_reciprocal` 不要求模数平方自由。共 12 条定理，已用 [294 的复验程序](check_294.py) 从冻结定义重编。使用的 Möbius 估计来自仓库中已证的 [BridgeFinal.lean](major_bridge/BridgeFinal.lean)，没有额外假设。
