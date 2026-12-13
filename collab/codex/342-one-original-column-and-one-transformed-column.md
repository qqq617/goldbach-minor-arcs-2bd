# 只变换一个逆元列并保留共同的除数

## 1. 要改进的平方和

沿用 [339 第 1–4 节](339-a-fourth-moment-after-raising-the-level.md) 的参数，尤其 $S=N^2$，$s$ 由两枚互异的 $\asymp N$ 素数组成，$q_0/s,\ p/s$ 均为至多固定对数幂的正整数。记
$$
 C_p(m)=\sum_{\substack{0<|r|\lesssim R\\(r,p)=1}}
        z_r\,\mathrm e_p(a m\overline{v r}),\qquad
 |z_r|\le1,\quad 0<|a|\ll_{\log}1,\quad(v,p)=1 .
$$
设 $S^{1/4}\lesssim R,\ vR\lesssim X\le N A^{-\epsilon_0},\ X\lesssim R S^{1/4}$，$d_*$ 为正整数，$Y\gtrsim S,\ d_*Y\lesssim SX$。$\lesssim$ 允许任意小幂，$\epsilon_0>0$ 固定。$V$ 表示谱高，$\theta=7/64$。本篇只证换层后的两个局部界。目标是在后文用
$$
        W=\max\{S(X/R)^2,\ S^{3/7}X^2\}                             \tag{1}
$$
替代 339 式 (3) 的 $S^{1/2}X^2$，不改变系数支撑或实相位。$R\le X$ 可取到尺度允许的小幂。

设换层后的层为 $P=q_0 l,\ l\ge1$，$b=(v,P)$。固定本原层 $C\mid P,\ D_0=P/C,\ D_1\mid D_0$。按 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 取 $b_1,b_2\mid D_1,\ B_0=b_1b_2=D_1 k k_2^2$，于是
$$
        Z_0=\frac{D_1 k^{2\theta}}{D_0 B_0}\le1/D_0,\qquad
        I_i=Y/(b_i U),\qquad D_i=d_* b_i u .
$$
$u\asymp U$ 取正整数，原有 $(u,C D_1)=1$。下述估计允许任意子集与 $|\xi_u|\le1$。空列不计。定义
$$
  \mathcal U_{i,\pi}(u)=
   \frac1{\sqrt{I_i R}}
    \sum_m F_i(b_i u m/Y) C_p(D_i m)\lambda_\pi(m)
   =\mathcal P_{i,\pi}(u)+\mathcal V_{i,\pi}(u).
$$
分解取 [338 式 (1)–(3)](338-small-denominators-in-the-inverse-twist.md)，$\mathcal P$ 为移线的极点。以 $\mathbb E_u$ 简记 $U^{-1}\sum_{u\asymp U}$，并定义
$$
  [B]^2=Z_0 V^{-2}\sum_{\pi\ {\rm prim.}\ C}^{V,*}w_\pi |B_\pi|^2 .
$$
记号沿 285，包括 339 规定的连续谱扣除。各处只需光滑帽的有限阶导数，允许如 338 作小幂扰动。

**一列不动。** 本篇的主要界是
$$
 \boxed{\displaystyle
 \left[\mathbb E_u \xi_u\mathcal U_{1,\pi}(u)\mathcal V_{2,\pi}(u)\right]^2
 \lesssim V\left[X+
  \frac{\sqrt b X^2}{U}
    \left(1+\frac{S U}Y\right)\left(1+\frac{UR}S\right)
       \left(1+\frac{Y}{P V^2 U}\right)\right].}                     \tag{2}
$$
这里 $\mathcal U_1$ 保留原列，第二列只取对偶余项。对 $u$ 逐个取范数再求和会失去长度项中的 $1/U$。两份原列的乘积只差 $\mathcal U_1\mathcal P_2$，后文处理。

**两列均变换。** 当 $U$ 很小时，取任意 $T_0\ge1$，将 $\mathcal V_1$ 分成对偶指标 $n\asymp T$ 在 $T\le T_0$ 和 $T>T_0$ 的 $\mathcal L_1,\mathcal H_1$，$n$ 已除去 338 式 (10) 中的 $b'$。有
$$
 \begin{aligned}
 [\mathbb E_u\xi_u\mathcal L_1\mathcal U_2]^2
   &\lesssim V X\left(1+\frac{T_0 Y}{P V^2 U}\right),\\
 [\mathbb E_u\xi_u\mathcal H_1\mathcal V_2]^2
   &\lesssim V\left[
       X(b+X^2/T_0)+
       \frac{b X^4}{P V^2}
        (1+C V^2/I_1)(1+C V^2/I_2)\right] .                         \tag{3}
 \end{aligned}
$$
这里省去共同指标 $\pi,u$。特别地可用
$\mathcal U_1\mathcal U_2=\mathcal L_1\mathcal U_2+\mathcal H_1\mathcal V_2+
 \mathcal P_1\mathcal U_2+\mathcal H_1\mathcal P_2$。短对偶块只须和一个未变换的列相乘。

## 2. 对偶指标长度项中只须付 $\sqrt b$

保留 338 第 3–5 节的 $M,g,w,k_0,c_0,e,b',C',B$。$M$ 是 $|r|$ 的倍区间，$g=(aD_i,vr)$。固定 $w\mid C$，以 $b_w=(v,w)$，则 $b_w\mid b$。$w$ 的各素数幂均只部分含在 $C$ 中。写 $\ell^\alpha\Vert w,\ \ell^c\Vert C$，有 $\alpha<c$。由 338 式 (7) 前的扭转导子界，
$$
      C'/C\le\prod_{\ell^\alpha\Vert w}\ell^{(2\alpha-c)_+}\le w .
$$
在 [338 式 (13)](338-small-denominators-in-the-inverse-twist.md) 中保留 $(e b')^{2\theta-1}$ 的衰减。以 $E_T$ 表示那里归一化系数的平方范数上界，合计 Gauss 权，$\partial_\tau$ 亦同。由加性大筛及逐个 $r$ 的平凡界，
$$
 E_T\lesssim X,\qquad
 T E_T\lesssim (e b')^{2\theta-1} b_w
                 \left(T+\frac{X^2}{w^2}\right).                   \tag{4}
$$
第二式只用了间距 $\gtrsim(w/(vM))^2$ 及 $B vM\lesssim X$。允许不固定 $g$。事实上固定 $u$ 后同一分母的重数至多为 $\tau(|aD_i|)$ 的固定倍数，因 $v |r|=g w k_0$。分母不同的既约分数仍有上述间距。由 338 式 (8)–(9)，
$$
           T\lesssim \frac{e C' V^2 X^2}{b'I_i w^2}.
$$
代回 (4)，$e\mid w^2$，$4\theta<1/2$ 给
$$
 \begin{gathered}
 b_w(e b')^{2\theta-1}\frac{e C'}{b' C w^2}
   \le b_w w^{4\theta-1}\le b_w^{4\theta}\le\sqrt b,\\
 \boxed{\displaystyle
  E_T\lesssim \min(X,b+X^2/T),\qquad
          T E_T\lesssim \sqrt b X^2(1+C V^2/I_i).}                  \tag{5}
 \end{gathered}
$$
这里 $\sqrt b$ 只用于含长度的界。对一个给定的 $C$，$w,c_0,e,C',b'$ 与符号的选择个数在小幂内。$\chi_0\bmod w$ 的正幂费用只记一次，已含于 (4) 的 $b_w$。

## 3. 两种频率同时相等的计数

先固定 (2) 第二列的对偶块和第 2 节各标签，暂不合计 $\chi_0$。这一步不固定 $g$。第一列的相位为
$$
 \alpha_{u,r}=\frac{a d_* b_1 u\overline{v r}}p\bmod1 .
$$
记 $g_1=(a d_* b_1,p),\ p_1=p/g_1$，则 $g_1\lesssim b_1$，因 $d_*\lesssim X\ll N$ 不含 $s$ 的素因子。第二列的相位 $\gamma_{u,r'}$ 由 338 式 (8)、(10) 给出，约分后分母为 $k_0$。固定 $u$ 时同一相位的重数 $\lesssim1$，对全部 $u$ 合起来的不同相位仍有间距 $\gtrsim(w/(vM))^2$。这里 $r'$ 是第二列的短逆元标签，$r$ 为第一列的，$|r'|\asymp M$。

数两个三元组 $(u,r,r')$、$(\tilde u,\tilde r,\tilde r')$ 同时给出同一对相位。先取 $u,\tilde r$，再用 $u\tilde r\equiv\tilde u r\bmod p_1$。候选的非零整数 $\tilde u r$ 至多 $O(1+UR/p_1)$ 个，按除数计分解。随后在固定 $u,\tilde u$ 上，$r'$ 至多 $O(M b_w/w)$ 个，每个 $r'$ 给出 $\lesssim1$ 个 $\tilde r'$。总碰撞数为
$$
                   \lesssim U R (1+UR/p_1) M b_w/w .                 \tag{6}
$$
这里只用了第二组分母在每个固定 $\tilde u$ 上的重数。无需在所有 $u$ 合计以后仍假定 $g$ 的个数很少。

固定谱参数 $\tau$，先取第一列的光滑权 $F_1$ 的 Fourier 分离，使它在 $m/I_1$ 的权与 $u$ 无关，$u$ 侧的有界因子并入 $\xi_u$。对偶列按 338 式 (10)，实相位全部保留在 $F_{u,r',\tau}(\log n)$ 中。按 338 第 3 节，固定 $w,\chi_0,c_0,e,b',C'$ 后，如本原扭转有更细的导子或局部次数限制，先在给定表示子集上用模长上界提出局部标量，再以非负性放宽所求的平方和。扭转本身依赖固定的 $\chi_0$，正合因子的本原标量只依赖 $c_0$ 和扭转表示。缩放矩阵的中心特征值由整数矩阵及固定特征给出，可逐个 $(u,r')$ 吸收到系数。这样一个块中只有 $\tau$ 的光滑依赖在矩阵内，且 (11) 型导数界与 $u$ 一致，因为 $D_2 I_2\lesssim S X$。这一步是保留共同 $u$ 所必需的。

记矩阵 $B_{mn}$ 为两列系数的张量积按 $\mathbb E_u \xi_u$ 相加。对
$\sum_{m,n}|B_{mn}|^2$ 先在 $m$ 变量用完整周期 $p_1$ 正交，代价 $O(I_1+p_1)$，使第一相位相同。每个第一相位内对 $n$ 用 338 式 (12) 的分段大筛，同一第二相位内的权先相加，取其函数及导数的二范数平方用重数的平方控制。故乘 $T+X^2/w^2$ 后只须乘 (6)，无需再乘最大的单个重数。恢复 $U^{-2}(I_1 R)^{-1}(e b' R T)^{-1}$，以及 Gauss 权和标量界，记矩阵平方范数合计的上界为 $H_B^2$。于是
$$
 \begin{aligned}
 T H_B^2
  &\lesssim \frac1U(1+p_1/I_1)(1+UR/p_1)
              (e b')^{2\theta-1} b_w(T+X^2/w^2)\\
  &\lesssim \frac{b_1}U(1+S U/Y)(1+UR/S)
                         \sqrt b X^2(1+C V^2/I_2) .                 \tag{7}
 \end{aligned}
$$
末行用 (5) 的长度计算及
$(1+S b_1 U/(g_1Y))(1+g_1 U R/S)
 \lesssim b_1(1+S U/Y)(1+UR/S)$。同样适用于一次 $\tau$ 导数。

## 4. 代回矩阵大筛

[330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md) 中的长度项是 $I_1 T H_B^2/(C V^2)$。乘 $Z_0$ 后用 $Z_0 b_2\le1,\ Z_0/C\le1/P$ 即得 (2) 括号的第二项。

常数项不能直接乘矩阵秩。对 330 的 $L(B)=\sum_h H_h(B)$，使用三角不等式及两个列向量的乘积界
$$
     L(\alpha\otimes\beta)\lesssim\|\alpha\|_2\|\beta\|_2.
$$
这是在 $h$ 上用 Cauchy 和除数界。第二列用 (4) 的 $X$，原列在 $u$ 上的平均平方至多 $b_1$ 乘允许的小幂。后者由 [339 式 (8) 之后的平均](339-a-fourth-moment-after-raising-the-level.md) 得出，直接把 $u m$ 合并，再对 $m$ 所得乘积区间按模 $p_1$ 完整正交，界为 $(1+p_1 b_1/Y)(1+R/p_1)\lesssim b_1$。由 $Z_0 b_1\le1$，常数项至多 $X$。按 338 第 5 节用单位谱高区间上的积分处理 $\tau$ 依赖，全纯权逐个处理，因此两项合计再乘 $V$。这证明 (2)。

最后证 (3)。对 $u$ 可逐个取二范数。低块以 (4) 中的 $X$ 配第二列原始平方范数，用 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 及上述 $u$ 平均，得 $V Z_0 X b_2(1+T_0 I_2/(CV^2))$。高块与第二对偶列配对，同一大筛的常数项由 (5) 第一式及 $E_T\lesssim X$ 给出。长度项用两次 (5) 第二式和 $Z_0/C\le1/P$。两列同乘时仍只须对谱参数分一次单位区间，导数由乘法法则控制。(3) 得证。

本篇保留的是相位相等时的整数计数。直接把 339 中的公因子与换层后的 Möbius 变量抵消，会漏掉换层权在合并指标上引起的 Mellin 因子，以上未用这种抵消。
