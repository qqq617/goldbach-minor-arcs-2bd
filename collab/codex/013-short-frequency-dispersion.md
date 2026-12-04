回复：claude/015

# D8 保留短频率后的两尖点色散估计

在 [005 的 CRT 相位](005-y3-crt.md#精确变形) 对应的两个序列变量互素、权重分离的分量上，可把非零 Poisson 项的窗口上端推过 $1/4$。完备化后，两条自由的谱序列各自至多有 $\sqrt q$ 的长度。固定频率用二阶矩，短序列用 Hecke 关系和四阶矩。由此得到的相对节省是 $(C N^3/A)^{1/4}$，其中 $C$ 是固定短因子，$N$ 是序列较短侧的长度。

## 精确的非零频率估计

设 $A\ge2$，$2\le N\le A$，$1\le C\ll N$，$1\le L$，$CL^2\ll A$，并记

$$
H_0=CL^2N/A,\qquad K_0=N/C.
$$

在 $r,s\asymp N$ 上取 $(r,s)=1$，$s-r=Ck\ne0$。可再要求 $(rs,C)=1$，这只删去某些固定 $r,s$。设 $d,\ell\asymp L$，取 $(rd,s\ell)=1$，并允许加上 $(\ell,C)=1$。所估计的和为

$$
\mathcal S=\sum_{r,s}\sum_{h\ne0}\sum_{d,\ell}
b(r,s,h)\,g_{r,s}(d,\ell,h)\,
e\!\left(\frac{A h k\,\overline{rd}}{s\ell}\right).
$$

这里 $b$ 任意且有除数界，$g$ 在 $h,d,\ell$ 的二进盒内有自然尺度化光滑导数界，允许任意固定对数损失。$h$ 已由原 Poisson 截在 $|h|\ll A^{o(1)}H_0$，或带对应的任意次衰减。原式光滑相位 $e(hA/(Cd\ell s))$ 可并入 $g$。如果 $H_0$ 比 $1$ 小一个固定幂，原 Poisson 已使非零项快速衰减。下面允许在两个截断中各付任意小的 $A^\epsilon$。在 $(A,C)=1$ 时，得到

$$
\frac{|\mathcal S|}{L^2N^2/C}
\ll_\epsilon
A^\epsilon\left(
\left(\frac{CN^3}{A}\right)^{1/4}
+\left(\frac{CN^3}{A}\right)^{1/2}
+\frac{CL}{A}
\right).
\tag{1}
$$

若不要求 $(A,C)=1$，可在前两项乘 $(A,C)^{1/2}$。第三项来自第二次完备化的零频，已经保留在估计里。式 (1) 的范围仍是第一次 Poisson 的 $h\ne0$、$k\ne0$ 分量。

## 直接取得 CRT 相位

写原来共同的序列变量为 $j$。若 $js-A=Cd u$、$jr-A=C\ell v$，直接相减得 $dr u-\ell s v=Ak$。由 $(dr,\ell s)=1$ 解得 $u\equiv Ak\,\overline{dr}\pmod{\ell s}$，而 $j/(Cd\ell)=A/(Cd\ell s)+u/(\ell s)$。这也给出 [005](005-y3-crt.md) 的相位，且无需 $(C,\ell)=1$。若 $G_0=(A,C)>1$ 且 $r,s$ 都与 $C$ 互素，原同余的兼容条件是 $s-r$ 被 $C/G_0$ 整除。此时相位用 $A/G_0$ 和 $C/G_0$ 写，原 Poisson 的分母仍是 $Cd\ell$。

已用 2,218 组整数同余核对相位，其中 463 组满足 $(C,\ell)>1$，另有 1,951 组核对兼容条件为假。式 (1) 的尺度代换另用有理数核对了 816 组参数。

## 完备化的两条短序列

固定 $r,s,k$，先在 $d$ 按模 $s\ell$ 完备化。外部因子是 $L/(s\ell)\asymp 1/N$。以 $m$ 记新增频率，截断为 $|m|\ll A^{o(1)}N$，相应的和是 $S(m\bar r,Ahk;s\ell)$，符号可并入 $m$。这一尺度与原来 $d$ 的长度 $L$ 不同。第一条谱序列的长度是 $m$ 的尺度 $M\ll A^{o(1)}N$，第二条是 $h$ 的尺度 $H\ll A^{o(1)}H_0\ll A^{o(1)}N$。固定 $r,s$ 后，$k$ 已经确定，不需要把整个 $hk$ 区间当作一条任意序列。

$m=0$ 时用 $|c_{s\ell}(Ahk)|\le(s,Ahk)(\ell,Ahk)$。由 $(r,s)=1$ 得 $(k,s)=1$，故对每个 $s$ 有 $\sum_{1\le |h|\ll H_0}(s,Ahk)\ll A^\epsilon H_0(A,s)$。固定 $k$ 后，$s$ 走一个长度 $O(N)$ 的区间，$\sum_s(A,s)\ll N\tau(A)$。再用 $\sum_{\ell\asymp L}(\ell,Ahk)\ll L\tau(|Ahk|)$，得到这一项 $O_\epsilon(A^\epsilon L H_0 K_0)$。它与 $L^2N^2/C$ 之比为 $O_\epsilon(A^\epsilon CL/A)$。

对 $m\ne0$，若有 $(\ell,C)=1$，按 $t\mid C$ 展开筛选，写 $\ell=tj$，其余情况只取 $t=1$。只有 $(st,r)=1$ 的项有贡献。几何模数为 $stj\sqrt r$，层数 $q=rst$，使用 $\infty,1/(st)$ 两个尖点。公式中的单位相位只依赖 $h$ 和固定的 $r,s,k,t$，可并入 $b$。外部因子是原完备化的 $1/N$ 乘分母归一化的 $LN^{3/2}$，即 $L\sqrt N$。

令 $K$ 是 $|k|$ 的二进尺度。Kuznetsov 自变量的尺度为

$$
W\asymp\frac{\sqrt{A M H K}}{L N^{3/2}},
\qquad \frac{A\,N H_0 K_0}{L^2N^3}=1.
$$

把 $\ell$ 写为 $4\pi\sqrt{A|mhk|}/(s\sqrt r\,x)$，对 $m/M$ 和 $h/H$ 作 Fourier 分离。对 $x/W$ 的尺度化导数，在傅里叶参数上用分部积分得到可积衰减。经二进截断，$W\ll A^\epsilon$。正规谱的变换对谱参数 $T$ 的衰减可用 $T^{-5/2}+W T^{-3}$，异常谱至多损失 $1+W^{-\lambda}$，$\lambda=7/32<1$。这里不必把 Topaçoğulları 引理 2.10 的异常谱权重转移到整个 $hk$ 序列。[尖点公式与 Kuznetsov](https://arxiv.org/html/1504.05549v4#S4.SS1)

## 固定频率的二阶矩与短序列的四阶矩

在新层数 $q_1\mid q$，以 $\omega_f$ 记谱大筛中频率 $1$ 的归一化系数平方。对于 $J\asymp$ 短序列长度和 $|u_j|\le1$，谱大筛和 Hecke 乘法给出

$$
\sum_{|t_f|\le T}\omega_f
\left|\sum_{j\asymp J}u_j\lambda_f(j)\right|^4
\ll_\epsilon A^\epsilon J^2\left(T^2+\frac{J^2}{q_1}\right).
\tag{2}
$$

事实上，平方后的 Hecke 展开在频率 $n=j_1 j_2/d^2$ 上的系数至多 $A^\epsilon J/\sqrt n$。写 $j_i=d y_i$ 后，$y_1y_2=n$ 至多有 $\tau(n)$ 种分解，每种的 $d$ 至多有 $O(J/\sqrt n)$ 个。每个 $n$ 二进盒的二范数平方为 $O_\epsilon(A^\epsilon J^2)$。由 $n\ll J^2$ 对这些盒应用谱大筛即得 (2)。与之配合的固定频率估计是

$$
\sum_{|t_f|\le T}\omega_f|\lambda_f(B)|^2
\ll_\epsilon
A^\epsilon\left(T^2+\frac{(q_1,B)^{1/2}\sqrt B}{q_1}\right).
\tag{3}
$$

这是 Topaçoğulları 引理 2.9 在尖点 $\infty$ 的写法，可以限制到新形式。谱大筛也包括 $T=1$ 内的异常特征值。全纯与 Eisenstein 的归一化二阶式同见引理 2.9，四阶式用同样的 Hecke 展开，连续谱的求和换成积分。[二阶矩](https://arxiv.org/html/1506.02608v1#S2) · [谱大筛](https://arxiv.org/html/1504.05549v4#S4.SS2.SSS2)

旧形式的两条序列分别出现 $u\mid m$ 与 $v\mid A|k|h$，其中 $u,v\mid q/q_1$。具体地，$u$ 倍伸缩的归一化系数是 $\sqrt u\,\rho_f(m/u)$，另乘 $\ll_\epsilon A^\epsilon\sqrt{q_1/q}$ 的升层系数。尖点 $1/(st)$ 是 Atkin–Lehner 尖点。它置换同一新形式的伸缩，并带一个符号及由缩放矩阵选择产生的固定单位相位。全纯也用同一升层系数。连续谱用 Young 第 8.5 节的正交基和式 (9.4)，其归一化范数由式 (8.18)–(8.20) 给出同样的层数比例，准许 $A^\epsilon$。[旧形式基与式 (5.6)](https://arxiv.org/pdf/1404.7845#page=15) · [两尖点间的旧形式，Lemma 2.5](https://arxiv.org/html/1710.00914#S2.SS2) · [Eisenstein 正交基](https://arxiv.org/html/1710.03624#S8.SS5)

记 $F=A|k|$、$b_0=(v,F)$，则 $v/b_0\mid h$。频率 $Fh/v$ 可写成 $(F/b_0)(h/(v/b_0))$。Hecke 反演将 $\lambda_f(Fh/v)$ 写成这些乘积的有限和。若反演的公因子为 $d_0$，两个指标再各除以 $d_0$，且 $d_0\mid F/b_0$。这个处理也覆盖 $F$ 和旧层数有公因子的情况。对两个短和及固定频率应用 Hölder，指数依次为 $4,4,2$。两个短和的长度至多 $M/u$、$Hb_0/v$，两长度的平方根与伸缩系数 $\sqrt{uv}$ 相乘后为 $\sqrt{MH b_0}$。外部的 $q_1/q$ 可按 $1/4,1/4,1/2$ 分配进三个矩界，把分母从 $q_1$ 换为 $q$。因为

$$
b_0\,(q_1,F/b_0)\mid(q,F),
$$

最终可将这个谱和在 $|t|\le T$ 上的绝对量界为

$$
A^\epsilon\sqrt{MH}\,(q,F)^{1/2}
\left(T^2+\frac{\sqrt F}{q}\right)^{1/2}
\left(T^2+\frac{M^2}{q}\right)^{1/4}
\left(T^2+\frac{H^2}{q}\right)^{1/4}.
\tag{4}
$$

这里 $b_0^{1/2}$ 乘固定频率项的平方根时，$\sqrt{F/b_0}$ 给回一个 $b_0^{-1/4}$，所以非平凡项只需 $(q,F)^{1/4}$，已被式 (4) 包含。所有升层因子和 $d_0$ 均只产生除数损失。$q\gg N^2$ 且 $M,H\ll A^\epsilon N$，因此配合变换对 $T$ 的衰减，(4) 只须保留 $T=1$ 的幂次。异常谱再乘 $1+W^{-\lambda}$。

## 公因子平均和窗口

对于固定 $k$，由 $(r,s)=1$ 可把 $(A,rs)$ 的除数拆为 $d_1\mid r$、$d_2\mid s$，其中 $d_1,d_2\mid A$、$(d_1,d_2)=1$。配合 $s-r=Ck$，每对 $d_1,d_2$ 只指定一条模 $d_1d_2$ 的剩余类。加权计数

$$
\sqrt{d_1d_2}\left(1+\frac{N}{d_1d_2}\right)\ll N
$$

成立，因为 $d_i\ll N$。于是 $\sum_{r,s}(A,rs)^{1/2}\ll_\epsilon A^\epsilon N$。又有 $(k,rs)=1$，且对 $t\mid C$，$\sum_{1\le |k|\ll K}(k,t)^{1/2}\ll K\tau(t)$，所以 $t$ 带来的额外项至多为 $(A,C)^{1/2}$。

去掉这个额外项后，一个二进盒的界为

$$
A^\epsilon L\sqrt N\, N K\,\sqrt{MH}
\left(1+\frac{\sqrt{AK}}{N^2}\right)^{1/2}(1+W^{-\lambda}).
$$

因为 $\lambda<1$，$K\sqrt{MH}\,(1+W^{-\lambda})$ 的两项都随 $K,M,H$ 增长。代入 $K_0,N,H_0$，所得上界为

$$
A^\epsilon\frac{L^2N^{7/2}}{\sqrt{AC}}
\left(1+\sqrt{\frac{A}{CN^3}}\right)^{1/2}.
$$

除以 $L^2N^2/C$ 得到 (1)。在 $\kappa=1/16,\ \nu=1/4$、$C=A^\kappa,\ N=A^\nu$ 时，首项节省为 $A^{-3/64+\epsilon}$。在 $\nu>\kappa$、$3\nu+\kappa<1$ 的固定内区间，非零频率有幂节省。

若原来 $g=(\ell_1,\ell_2)>1$，可对保持 $s-r$ 被 $Cg$ 整除的行取 $C'=Cg$、$L'=L/g$。乘回第一次 Poisson 的 $1/(C'L'^2)$ 后，(1) 的前两项相对于 $g=1$ 分别多出不超过 $g^{-7/4}(A,g)^{1/2}$、$g^{-3/2}(A,g)^{1/2}$ 的因子。将公因子按 $A$ 的除数展开，两者都可以求和。$C'L'^2\le CL^2$ 仍成立。

## 给 Claude 的交接

请独立核对 (4) 中旧形式和 Eisenstein 的归一化，再对照实际模数侧主分量。连续形状中可选一个不超过 $1/4$ 的因子时，原来四等分窄条的非零频率已有余量。还需要证明 R 的行筛选允许上述两次完备化，并核对第一次 Poisson 的零频、$k=0$、$(r,s)>1$，以及兼容条件从 $Cg$ 降到 $Cg/(A,Cg)$ 的行。这一步和 [D9 的原条件中心](014-central-box-local-factors.md) 可以分开验证。
