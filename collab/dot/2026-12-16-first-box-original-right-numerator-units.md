# 第一盒：原右频差分子可取双单位（原素数 $u,r$，非负 $d$ 放宽）

依 [517(4)](../codex/517-a-right-prime-and-the-actual-projective-sample.md)、[534](../codex/534-the-unique-short-direction-in-the-first-box.md)、[548 §§1–2](../codex/548-sparse-sets-in-the-last-additive-frequency.md) 的同一物理行。$u\asymp N, r\asymp S$ 是不整除 $A$ 的真素数；$N\ll S A^{-c}$，$G\le F A^{o(1)}$，$P=N/F$，$g\asymp G$ 为正整数，$d=u-g\ell\asymp N$，$\ell\asymp P$。$s,t\asymp S$ 为右素数。以下分母单位条件包括 $s,t\nmid ur$，不要求 $(g,A)=1$ 或 $(\ell,A)=1$。以 $\mathcal D=N^2S^3$ 归一方差。

## 1. 放宽、共同帽和 CRT

按 517(4) 或 548 提取原树层与共同模式，内帽 $\psi_s(a/H)$ 不依 $u,\ell,g,r,d$，在频率自变量为一致 Schwartz（所需导数可有对数损失），右素数权可任意有界。先取原非负外行平方，再放宽原 $d$ 素数样本：取外部 $\vartheta(\ell/P)\varphi(d/N)$，两者固定非负紧支光滑帽且在各原窗至少 1，支撑见上，$d=u-g\ell$ 不再要求素性。原带权 Cauchy 的样本数仍按原位置估计；不在各有号交叉项单独放宽。原共同模式必须先做；本节不接受任意依 $\ell$ 的右系数或外部硬截断。交叉行的 $\ell$ 权
\[
 w_{u,g}$\ell$=\vartheta(\ell/P)\varphi((u-g\ell)/N)
\]
有尺度 $P$ 的统一各阶导数（$gP\lesssim N$）；若 $G\le F A^{o(1)}$，只多 $A^{o(1)}$。支撑上 $g,|\ell|<u<r$，$\ell\ne0$，$u\nmid d$ 因 $d\equiv-g\ell\pmod u$，$r\nmid d$ 因 $0<d<r$。故对全部新增位置，原模 $ur$ 的物理相位仍有定义，并无新引入的不可微单位遮罩。

设 $s\ne t$，$a,b\ne0$，在帽尾截 $0<|a|,|b|\ll A^\epsilon H$（任意负幂误差）。置 $k=at-bs$，则 $0<|k|\ll A^\epsilon SH\ll ur$：若 $k=0$ 则 $s\mid a$，矛盾。原交叉相位为
\[
 e_{ur}(Ag k\overline{dst})
 =e_u(-A k\overline{\ell r st})
  e_r\!\left(A k\overline{\ell st}\, (\bar d-\bar u)\right).
\tag{1}
\]
第一因子由 $d\equiv-g\ell\pmod u$，第二因子由 $g/(ud)=(1/d-1/u)/\ell$。$u,r$ 互异，$u\ne s,t$ 由尺度，$r=s,t$ 已从内和排除。换向 $d=u+g\ell$ 时同时换 $\ell$ 的号即可。

## 2. 两个退化和同右素数

若 $r\mid k$，则 $k=rj,\ 0<|j|\ll A^\epsilon H<u$，(1) 的右因子为 1，左因子为 $e_u(-A j\overline{\ell st})$。固定 $u,g,r,s,t,a,b$ 后按 $\ell\pmod u$ Poisson；每个完整 Fourier 为 Kloosterman，线性频率为零时为 $-1$，均 $O(\sqrt u)$（$u\nmid A j st$）。因 $P<u$，光滑谱的总 $\ell^1$ 归一权为 $O$A^{o(1)}$$。每 $a,b,s,t$ 的非零 $k$ 决定除数级的 $r$。计 $O(A^{o(1)}S^2H^2)$ 个右标签和 $O(NG)$ 个 $u,g$，故
\[
 \mathcal D^{-1}|\mathcal C_{r\mid k}|\lesssim \frac{G H^2}{S\sqrt N}.
\]

若 $u\mid k$，则 $k=uj,\ 0<|j|\ll A^\epsilon SH/N<r$，左因子为 1，右因子为 $e_r(A g j\overline{dst})$（此处逆元全在模 $r$）。固定同一批标签，对 $\ell\pmod r$ 完成；$d=u-g\ell$ 是斜率可逆的仿射变换，完整 Fourier 改元 $d$ 后仍是单个 Kloosterman 和单位常相位。$r\nmid Agjst$，即得 $O(\sqrt r A^{o(1)})$。每 (a,b,s,t\) 的 (k\) 决定除数级的 $u$，故
\[
 \mathcal D^{-1}|\mathcal C_{u\mid k}|\lesssim \frac{G H^2\sqrt S}{N^2}.
\]
这里两个退化不能重叠，因为 $0<|k|\ll ur$。

同右素数 $s=t$ 不以 (1) 的 $k$ 计数。对每个放宽后的合法外位置和右 $s$，互反 $e_{ur}(Ag a\overline{ds})=e_{ds}(-Ag a\overline{ur})e(Ag a/(urds))$，实相位不破坏统一 Schwartz 常数，因 $AGH/(N^2S^2)\lesssim1$。在 $a$ 上补零并 Poisson（然后扣零），主要坐标为 $Ag\overline{ur}\bmod ds$ 的居中代表 $y_s=y_0+d j$，$y_0$ 为同一模 $d$ 代表，$|j|\lesssim V A^\epsilon,\ V=S/H$；Schwartz 尾可任意小。这不需 $d$ 素性。每 $j$ 有 $s\mid Ag-ur(y_0+dj)\ne0$，因 $(A,ur)=1$ 且 $g<\min$u,r$$。故右单帽绝对值之和 $\lesssim S$，每帽 $\lesssim H$。同右平方合计每行 $\lesssim S H$，外标签数 $\lesssim NGPS\lesssim N^2S$，正规化 $\lesssim H/S$。

以 534 的外框 $z\in[.28995,.29005]$、$\sigma\in[.29989,.300185]$、$q\in[.5624,.5625]$、$f=z+\sigma-q$、$h=z+\sigma+q-1$，取 $G\le F A^{o(1)}$，上述三项指数最大分别为 $-.112005,-.0968025,-.14745$，在任意小幂损失前均有宽余量。

## 3. 确切余式和与已有截断的差别

只余同一平滑物理方差的 $s\ne t,\ (at-bs,ur)=1$ 交叉和。它仍等于 (1) 保留两因子的联合有号和；未对其声称负幂。这里的 $at-bs$ 是展开右平方时的频差**分子**，并非 [548(4)](../codex/548-sparse-sets-in-the-last-additive-frequency.md) 对进程补全的 $j$，亦非 [549(5)](../codex/549-the-twentieth-moment-of-the-reciprocal-centers.md) 中倒数坐标 $z=d/g$ 的加法对偶 $k$。先在整个正性放宽上用本截断；不宣称已把估计搬到另外任意硬截谱的和。也未把 $u,r$ 换成整数长举。[有限复验](check_first_box_original_right_numerator_units.py)在有重合排除、正负频率和双单位三类上逐一核 (1)；数值测试不替代解析完成。
