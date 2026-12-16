# 原两坐标 Schatten 矩形：两个局部模数的本原斜率格

延 [原矩形](2026-12-16-first-box-physical-schatten-rectangle.md)（56332e5c / f4005733）与
[公共素数带](2026-12-16-first-box-physical-schatten-bands.md)（a884f233 / eaa63d0d）。
在同一原帽下支付 \(j=5\) 最后的重次型 \((2,2,2,1,1)\)，并支付 \(j=6\)
重次型 \((2,2,1,1,1,1)\) 中两个重复素数连接同样两角的双边布局。
绝对上界为 \(\mathcal V_4(1+H^2/S)A^{o(1)}\)。归一至 \(\mathcal V_4\)
可损 \(A^{.005285+o(1)}\)，小于全迹充分门槛的 \(A^{.016}\)，并非相对
\(\mathcal V_4\) 的负幂。其余 \(j\ge6\) 未证。

## 1. 两模数的格点计数

\(c=ur\asymp C=NS\)，\(u,r\) 为原素数。对两个不同的右素数 \(p,q\asymp S\)，
\(p,q\nmid c\)，令
\[
 \Lambda_v(p,q)=\{(a,b)\in\mathbb Z^2:aq-bp\equiv0\bmod v\},\qquad
 \ell_v=\min_{0\ne x\in\Lambda_v}\|x\|_\infty,\qquad v=u,r.
\]
其行列式为 \(v\)。一个宽 \(O(H)\) 的盒内任一仿射格陪集
都有 \(\ll 1+H/\ell_v+H^2/v\) 个点。

更一般地，对任何秩二整数格，行列式 \(D\)，最短长 \(\ell\)。
最短格向量在格内本原，可补成格的基，沿它减去整数倍后，
第二个基向量的平行分量 \(O(\ell)\)，垂直分量 \(\asymp D/\ell\)。
据此在宽 \(R\) 的任一平移方盒先数横向格线，再沿每线数点，
给 \(O((1+R\ell/D)(1+R/\ell))\)。由 \(\ell\ll\sqrt D\) 得上式。
对**原点中心**的 \(O(S)\) 盒，若 \(S\ell/D\) 足够小，只见最短向量直线，
其上至多两个在 \(\mathbb Z^2\) 中本原的点；若 \(\ell\gg S\) 无非零点；
其余情形总格点 \(O(S^2/D)\)。故盒内环境本原点总数
\[
                           \ll 1+S^2/D .                       \tag{1}
\]
本原指两坐标互素，不能把它换成所有整数对。证明未要求格基向量
在环境 \(\mathbb Z^2\) 中本原。

若 \(\ell_u\le L,\ell_r\le M\) 且 \(L\ll\sqrt u,M\ll\sqrt r\)，选两条非零
短向量，各自每个坐标模其素数均非零：一坐标为零即另一坐标为零，
短坐标都将是零整数。因此两条向量分别固定 \(p/q\bmod u,r\)，合并
固定 \(p/q\bmod c\)。对每组 \(O(L^2M^2)\) 向量，\((p,q)\) 在
固定 CRT 比例格、环境本原（因两个素数不同），由 (1) 至多
\(\ll 1+S^2/c\ll S^2/(NS)\) 个。单模数亦同；越过各自平方根时
只须漏掉该限制。于是对所有 \(L,M\ge1\)，有一致边际/联合界
\[
 \#\{(p,q):\ell_u\le L,\ell_r\le M\}
       \lesssim S^2\min(1,L^2/N)\min(1,M^2/S).                 \tag{2}
\]
整数对可放宽只要仍排除非本原对；这里不换掉原系数中的素数。
由 (2) 按倍区间，或写成倒数的层饼积分，对
\(f_v=1+H/\ell_v+H^2/v\) 得
\[
  \sum_{p,q} f_u f_r
       \lesssim S^2(1+H^2/N)(1+H^2/S).
                                                                    \tag{3}
\]
例如 \(\sum\ell_u^{-1}\lesssim S^2/\sqrt N\)，双倒数求和
\(\lesssim S^2/\sqrt{NS}\)；吸收 \(H/\sqrt v\le 1+H^2/v\)。
帽尾的固定小幂伸长等同于换 \(H\) 后取任意小幂损失。
在整个尺度框 \(H^2/N\gg1\)。

## 2. 完整加频与双向堆叠算子界

记 \(A_{pq}\) 是两个固定右素数帽的逐元积物理矩阵，允许任一共轭，
原单位行列，或再左、右作单位去常数投影。
先在**完整** \(u\times r\) 物理格点上，从频率矩阵
\(M_{pq}(\lambda,\mu)\) 通过两侧归一 Fourier 复原，外乘 \(\sqrt c\)。
\(M\) 把所有短标签 \(a/p\pm b/q\) 按 \((\lambda,\mu)\) 合箱且保留带相位系数。
\(A\) 在 \(u,r\) 的缩放 \(A/r,A/u\) 都只是置换。物理单位截取和去常数
投影用范数至多 1 的左、右算子实现，尚未索取频率单位。
故
\[
 \left\|\sum_q A_{pq}A_{pq}^*\right\|_{\rm op}
       \le c\left\|\sum_q M_{pq}M_{pq}^*\right\|_{\rm op},
 \qquad
 \left\|\sum_q A_{pq}^*A_{pq}\right\|_{\rm op}
       \le c\left\|\sum_q M_{pq}^*M_{pq}\right\|_{\rm op}.          \tag{4}
\]
理由是中间左右截取/投影的 Gram 算子 \(\le I\)，外侧亦收缩。
允许两种不同帽/共轭组合分别使用上界。

对 \(M_{pq}M_{pq}^*\) 的某固定频率行 \(\lambda\)，展开绝对 Schur 行和。
每个第一标签 \(\xi_u=\lambda\) 是 \(\Lambda_u\) 的一个仿射盒点，
有 \(O(f_u)\) 个；再找第二标签 \(\xi'_r=\xi_r\)，两短标签差给
\(\Lambda_r\) 盒内点，有 \(O(f_r)\) 个，包括零差。所有帽权由统一包络控制。
交换两模数得 \(M_{pq}^*M_{pq}\) 同一界。两侧是 Hermitian，故 Schur
适用于列和；符号正负由 \(b\mapsto-b\) 消去。
于是固定 \(c,p\) 两种堆叠范数均
\[
 \le L_p(c):=O\!\left(C\sum_{q\sim S,\ q\ne p,\ p,q\nmid c} f_u f_r\right),
 \quad \sum_p L_p(c)\lesssim
       \mathscr L:= C S^2(H^2/N)(1+H^2/S).                    \tag{5}
\]
这里分别要求 \(p\nmid c\) 和 \(q\nmid c\)；
同样界适用于任意色类和其子集。将全部 \(p,q\) 同时堆叠，也直接得
两范数 \(\lesssim\mathscr L\)。

若共享的标签变量出现在迹中两个相邻角，横向或纵向堆叠后
其乘积之和的 op 范数 \(\le \sqrt{L_p L_t}\)；
若处于对角，用实际迹的 Frobenius Cauchy
\[
 \left|\sum_q\operatorname{Tr}(A_{p,q}U^*B_{q,t}V^*)\right|
 \le\left(\sum_q\|A_{p,q}U^*\|_F^2\right)^{1/2}
       \left(\sum_q\|B_{q,t}V^*\|_F^2\right)^{1/2}
 \le \sqrt{L_pL_t}\,\|U\|_F\|V\|_F .                           \tag{6}
\]
相邻也以 \(\|U\|_F\|V\|_F\) 收余角。不以绝对值拆开四个有限核，
是对完整投影迹的上界。

## 3. 逐布局用于原迹

如带方法，统一随机染 \(j\) 色，对每个角色指定互异颜色，取期望
乘 \(j^j\) 恢复每种布局。两个出现的同一颜色变量不独立放开。
\(j=5\) 重次 \((2,2,2,1,1)\) 对应四角图的三条重复素数边，
顶点度至多 2，故只有路径、三角加孤角、双边加一边。不存在环自边，
因每角的两个分母不同。每种共轭方向固定后估计。

* **三边路径。** 四角为 \(U_p=T_p\odot T_i,\ A_{pq},B_{qt},\
  V_t=T_t\odot T_j\)。固定 \(c,p,t\)，先以 (6) 对中间共享 \(q\)。
  再对 \(p,t\) 各自 Cauchy，由 (5) 支付
  \(\mathscr L(\sum_p\|U_p\|_F^2\sum_t\|V_t\|_F^2)^{1/2}\)。
  在 \(c\) 上 Cauchy，两组全能量各 \(\lesssim C^2(SH)^2\)
  （点态 \(\sum_p|T_p|^2\lesssim SH\)，再用 \(T_i\) 的 Parseval）。
* **三角加孤角。** 四角 \(A_{pq},B_{qt},C_{tp},\
  D=T_i\odot T_j\)。先同样对 \(q\)。按 \(p,t\) Cauchy 时
  \(\sum_{p,t}L_p L_t\lesssim\mathscr L^2\)，
  \(\sum_{c,p,t}\|C_{tp}\|_F^2\lesssim C^2(SH)^2\)
  由前述点态平方和平方后直接得，且
  \(\sum_c\|D\|_F^2\lesssim C^2(SH)^2\) 由 #573 \(m=2\)。
  再在 \(c\) 上 Cauchy。
* **双边与单独一边。** 两角 \(A_{pq},B_{pq}\) 用全部 \((p,q)\)
  堆叠，即 (6) 的 \(\mathscr L\) 版本。余两角 \(U_t,V_t\)
  是共享 \(t\) 乘各自独立色类表。全 \((c,t)\) 两个 Frobenius
  能量各 \(\lesssim C^2(SH)^2\)，同第一种。
* **双边与两个孤角，\(j=6\) 子类。** 同上，但余两角各有两个
  独立单现色类，故 \(\sum_c\|U\|_F^2,\sum_c\|V\|_F^2
   \lesssim C^2(SH)^2\) 直接由 #573 \(m=2\)。

所有布局上界均
\[
                     \lesssim \mathscr L\, C^2(SH)^2
                 =\mathcal V_4(1+H^2/S).                      \tag{7}
\]
右素数单现使有理 \(\Delta\ne0\)。前两种各处分母互异；后两种可有两
\(pq\) 角有理谱同为 \(z\)，须单付交项以移除四谱互异的精确残余。
若相等沿一个轴邻边，另两角的原矩形中心核收缩成
\(c^2\) 乘各自 \(P^U,P^V\) 对应行（或列）的二范数积；
若相等在对角，则为 \(c^2|P^U(z_u,z_r)P^V(z_u,z_r)|\) 型。
此处 \(P^U,P^V\) 是原矩形 §1 的单位谱投影。
\(z\) 的无条件桶为 \(S^2H^2/N,SH^2,SH\)（行、列、CRT）；
各取最大 \(S^2H^2/N\)。两余角在 \((c,t)\) 或 \(c\) 的全投影能量
各 \(\lesssim C(SH)^2\)；因此交项
\(\lesssim C^2(S^2H^2/N)\, C(SH)^2=\mathcal V_4\)。
各系数仍保留原帽；并非将相等交项作为非负丢去。

`check_first_box_physical_schatten_lattice.py` 核同余和最短向量恢复、
CRT 斜率的环境本原点及有限频率堆叠例；有限核查不替代格点计数。

