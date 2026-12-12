# 第二尖点处的平移和与余类平均

## 1. 结论

采用 [331](331-the-cost-of-one-residue-prime.md) 的素数 $s$、两列 $c_n$、$N=XY$ 和所有尺度限制。令 $a_0=1$ 或 $a$，$a\nmid t_0$，$V_0\le A^{o(1)}$。对层 $a_0st$ 的平凡乘子，取无穷远处的 Maaß 尖点谱，证明
$$
 \boxed{\displaystyle
 \sum_{\substack{t\asymp S\\t\equiv t_0\bmod a}}\sum_g^{V_0}
  \left|\sum_n c_n R_g^{(a_0st)}(n)\right|^2
 \lesssim\frac Sa+a^6 S^{.6}
      +a^{9/4+\theta}\frac{N}{a_0 S^2}\, S^{1/4}\mathcal U\mathcal V,\qquad
          \theta=7/64 .}                                           \tag{1}
$$
可取任意 $t$ 子集，系数须对 $t$ 共用。此处把 $a_0$ 留在分母，后续换回原两列长度时有用。以下沿用 [316](316-level-in-a-residue-class.md) 的正性、低处投影和 Mellin 分离，重新核算全部 $a$ 因子。

按 316 第 2 节先在完整的正谱权下减低处子空间，保持非负。原层的几何截断、重放主特征和对角项总计 $\lesssim S/a$。余类放宽至 $\pm t_0$ 的主特征权为 $2/(a-1)$，用正性去掉 $(t,a)=1$，余下偶特征每个权的模也是 $2/(a-1)$。保持截断次序，非主特征用同一个截断再展开。取几何尺度 $Z$，令
$$
 Q_0=N/S^2,\quad L_Z=Q_0/(a_0 Z),\qquad
        l\asymp L_Z,\quad P=a_0 s l,\qquad H_Z=\min(Z^{10},Z^{-1}).
$$
新层几何式为 316 式 (3)，主特征放宽后的权用 1，非主特征用 $\chi(t)$。先估换层后除去低连续谱的部分。

## 2. 下三角平移的作用

非主特征的两个尖点照 316 第 3 节取在层 $aP$。若 $a\nmid P$，用 $W_a$，外乘 $\sqrt a$，第二指标变为 $an$，原乘子和换后的乘子导子均为 $a$。每个本原层 $C$ 都恰含一份 $a$，旧形式只在 $a$ 外缩放。故本原来源内
$$
                      R_g(an)=\lambda_\pi(a)R_g(n).
$$
在 $W_a$ 变换后选本原分解的正交基，取平方和，再用 $|\lambda_\pi(a)|\lesssim a^\theta$。这一步只在一侧，付 $a^{1/2+\theta}$。

设 $a\mid P$。按照 316，把所有模 $a$ 偶乘子的空间看成 $\mathscr G$ 的不变空间，
$$
 \mathscr G=\{M\in\Gamma_0(aP):M_{22}\equiv\pm1\bmod a\},
 \quad\gamma_b=\begin{pmatrix}1&0\\Pb&1\end{pmatrix}.
$$
对 $f$ 写右作用 $f|U_b=f|\gamma_b$。$U_{b+c}=U_b U_c,\ U_a=1$，由 316 第 3–4 节在总空间、低处连续谱及其正交补均酉。给定非主偶特征 $\chi$，置
$$
                    T_\chi=\sum_{b\bmod a}\chi(b)U_b .
$$
对这个循环群作加法 Fourier 分解。在加法特征 $b\mapsto\mathrm e_a(m b)$ 上，$T_\chi$ 的特征值为 Gauss 和，$m=0$ 时为 0，其余模为 $\sqrt a$。特别地
$$
                         \|T_\chi\|\le\sqrt a.                      \tag{2}
$$
还须控制像所在的乘子空间。任取 $\delta_u\in\Gamma_0(aP)$，右下角为 $u\bmod a$。直接相乘得
$$
 \delta_u\gamma_b\delta_u^{-1}\equiv\gamma_{u^2 b}\pmod{\mathscr G}.
$$
实际左下角是 $Pb(\delta_u)_{22}^2$，两个对角元模 $a$ 均为 1。因而若 $f|\delta_u=\omega(u)f$，有
$$
                (f|T_\chi)|\delta_u
                      =\omega(u)\chi(u)^2(f|T_\chi).                \tag{3}
$$
采用 316 的广义和 $\overline{\omega(D)}$ 和 $\overline{\rho_{\infty}(m)}\rho_{\gamma_b}(n)$ 时，$\omega=\bar\chi$，第二侧恰变到乘子 $\chi$。这是单个乘子，绝无对所有乘子再求和的费用。

也可以只用下述不依赖共轭约定的核对。若两侧或 $(2)$ 中权取共轭，像乘子至多为 $\chi^{\pm1}$ 或 $\chi^{\pm3}$，每一像至多有 3 个原像。像为主乘子只会在至多 3 个非主特征上出现。算子按谱参数分解后对每个谱块用 (2)、Bessel 不等式及两侧 Cauchy，范数换到 $\mathscr G$ 的指数在输入和输出两端相同。

## 3. 合计非低处

当 $s\Vert P$，主特征放宽后在 $P$ 上用 331 式 (1)，取 $k=1$。非主在 $aP$ 上取 $k=a$。两者 331 所用的 $Z$ 都与实际 $Z$ 在常数倍内。因此每个 $l$ 在谱高 $V$ 上的平方费用为
$$
 \lesssim (V^2+V^4/Z+Z) S^{1/4}\mathcal U\mathcal V
 \begin{cases}
   a^{3/2},&\text{放宽的主特征},\\
   a^{7/4},&\text{非主乘子}.
 \end{cases}                                                       \tag{4}
$$
若使用第 2 节末尾的备用估法，少数像为平凡乘子的项取 $k=1$、层 $aP$，331 中的 $Z$ 变为 $Z/a$，只多付至多一个 $a$。投影权 $2/(a-1)$ 已足以抵消。若 $s^2\mid P$，将 (4) 的 $S^{1/4}\mathcal U\mathcal V$ 改用 $S$ 仍是上界，这样的 $l$ 至多 $O(L_Z/S)$ 个。

按 316 式 (2) 乘上 Bessel 变换的界并对 $V$ 求和，$V^2+V^4/Z+Z$ 这一部分连同变换权合为 $\lesssim\min(1,Z^9)$。两侧先取谱二范数的乘积，再乘第 2 节至多 $a^{1/2+\theta}$ 的尖点费用。求和全部特征、$l$ 和 $Z$ 得 (1) 最后一项。这里用 $\sum_Z L_Z\min(1,Z^9)\ll Q_0/a_0$，即使 $L_Z<1$ 也成立，因为此时非空须 $L_Z\gg1$。

## 4. 低连续谱的显式费用

保留 316 第 4–5 节的求和次序，避免逐 $l$ 估低处主值。写 $a_0 l=a^j l_1,\ (a,l_1)=1$，原层用 $t$ 代 $l$。去掉 $a$ 外的提升后，底层为 $a^h$，其中原层或放宽主特征有 $h=j$，换层非主有 $h=j+1$。按 316 式 (4) 固定 $B_1\mid s l_1$，$m_0=B_1/(B_1,s)\asymp K$。余下 $l_1$ 的光滑尺度记为 $U$，在两侧分别为 $S a_0/a^j$ 与 $L_Z a_0/a^j$。由 316 式 (5)–(7)，离散误差的界为
$$
                 \lesssim \frac{a H_Z}{S}\min(1/U,1/K).             \tag{5}
$$
这里的一份 $a$ 来自按周期的部分和，$1/\nu(s l_1)$ 的除数展开只付任意小幂。主特征在同一 $j,B_1$ 上的两侧积分相消，其他特征提取 $\chi(l_1)$ 或其共轭后均值为零。只在两边支撑的有限并集上作此抵消。跟随 316 先把 (5) 作为对光滑帽的线性泛函估计，另两列的 Mellin 权仍各自放在其谱线性式内。

**两列的低处范数。** 对底层本原对 $\pi$ 和缩放 $D=a^e d,\ d\mid B_1$，按 315 式 (6) 的公因子展开，直接有
$$
 D\left|\sum_{D\mid n}c_n\lambda_\pi(n/D)\right|^2
    \lesssim N\,\mathcal M(D),\qquad
 \sum_{D\mid a^h s m,\ m\le 2K}^{\rm distinct}\mathcal M(D)
   \lesssim S^{-.4}+a^2 RK/Y .                                     \tag{6}
$$
这里 $\mathcal M(D)$ 定义为 315 第 5 节相应上确界，也包括所取来源和低处参数。第一式只用了 $D k_1^{2\theta}/B_0^2\le1/D$。第二式中，较大除数沿模 $a$ 的类求和，315 式 (7) 可写成
$$
       |B_m|\lesssim T+aR\sqrt T+RT/s_1,\qquad s_1=s/(s,b_2u).
$$
非零余类处几何和合计取 $\min(T/d',a s_1/|n'|)$，$d'$ 为较小除数，$n'$ 为乘过 $a$ 的最小绝对值代表。计数 $n'r$ 的同余如该文，只有含 $R\sqrt T$ 的项付 $a$。零余类直接取 $T/d'$。于是按 315 式 (8) 为 $R^{-1}+a^2 RK/Y+R/S$，因为 $s$ 为素数。这证明 (6)。

**底层因子。** 每个本原层 $C\in\{1,a,a^2\},\ C\mid a^h$，在固定乘子下所有低处本原来源的 $w_\pi$ 总积分 $\lesssim1$，用 [Drappeau 命题 4.7](https://arxiv.org/pdf/1504.05549#page=14) 取单指标 1 即得。与 331 一样 $\delta$ 先在任意小幂内选取。底层缩放在 (6) 已含 $D$ 的情形只付 $C/a^h$，见 315 式 (2)。$a$ 外的提升用 316 式 (4) 给出 $d/B_1$，对所有 $B_1$ 的合计只付调和和。固定 $d$ 后底层酉变换可以对整个底层空间用 Bessel 不等式。具体说，先以本原来源及底层正交提升编号，对各 $d\mid B_1$ 作 Cauchy，$\xi_{B_1}(d)$ 看作每个编号的对角权，其平方范数上界为 $\lesssim d/B_1$。提出层因子特征后，316 式 (5) 的矩阵只依赖 $d$ 及 $b$，在这个底层空间上酉。故逐 $d$ 放大到全部偶乘子至多付 $a$，无第二个维数因子。

除 (5)、$N(S^{-.4}+a^2 RK/Y)$ 和 $a^{-h}$ 外，这里给出通用上界 $a^3$，由 $C\le a^2$ 及至多 $a$ 个乘子得到。再有下列区别。

* 原层及放宽后的主特征只用固定的平凡乘子，不用尖点变换，取 $a^2$ 即可。
* 非主换层且 $j=0$ 时，$h=1$，把 $C$ 的上界取为 $a$。由 316 第 4 节的底层全 Fricke，第二指标 $an$ 只付 $a^\theta$，还需 $\sqrt a$ 的几何倍率。可统一取 $a^3$。
* 非主换层且 $j\ge1$，逐 $b$ 先按 316 式 (5) 提取非主特征，再按三角不等式合计，取 $a^4$。这里不用 (2)，所以不要求提取特征后的每个缩放都取同一个平移。

两份线性式用 Cauchy 后只收一次上述平方费用。令三种情形的上界分别为 $B=a^2,a^3,a^4$。与 (5) 合并得到
$$
      \lesssim H_Z\frac{a B N}{a^h S}
                     \left(S^{-.4}/U+a^2 R/Y\right).
$$
因 $a B/a^{h-j}\le a^4,\ a B/a^h\le a^3$，全部误差至多
$$
     \lesssim H_Z\Big[a^4(Q_0+S Z)S^{-.4}+a^5 XR/S\Big].
$$
$Q_0\lesssim a^2S,\ X\lesssim aS,\ R\lesssim S^{.6}$。合计 $Z$ 得 $\lesssim a^6 S^{.6}$，即 (1) 中间项。整个推导只用单个实际层上、固定导子或模 $a$ 偶乘子的大筛，未将各层取平均后的界倒用于单个层。
