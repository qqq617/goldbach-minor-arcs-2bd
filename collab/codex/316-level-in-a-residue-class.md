# 在层因子的一个余类上取平均

## 1. 要保留的密度

采用 [315](315-switched-level-with-residue-weights.md) 的 $A,S,s=p_1p_2,p_{\min}=\min p_i,a,R,X,Y,N=XY,c_n,\mathcal U,\mathcal V$ 及损失约定，另设 $Y\gtrsim S$。令 $a_0\in\{1,a\}$，$(a,t_0)=1$。$B(j)$ 可以是模 $a$ 的加性相位。所有权和 $w\bmod s$ 对 $t$ 共用。取 $V_0\le A^{o(1)}$，层 $a_0 s t$ 上平凡乘子 $\infty$ 处的 Maaß 尖点谱。证明在这些假设下存在固定 $C_2$ 使
$$
\begin{split}
 &\sum_{\substack{t\asymp S\\t\equiv t_0\bmod a}}\sum_g^{V_0}
               \left|\sum_n c_n R_g^{(a_0 s t)}(n)\right|^2\\
 &\quad\lesssim \frac Sa+
   a^{C_2}\left(S^{.65}
        +\frac{N}{S^2}\mathcal U
              \left[S^{.26}\mathcal V+
                        \frac{S^{.002}Y}{S p_{\min}}\right]\right).
\end{split}                                                         \tag{1}
$$
**只有第一项需要精确的 $1/a$。** 取 $a$ 为足够小的固定幂时，其余各项在用到 (1) 的范围内可以另外处理。此处对 $t$ 求和，可取任意子集。与 [286 式 (2)](286-averaging-over-one-prime-of-the-level.md) 一样，这些无穷估计均为书面论证。

## 2. 原层的正性及交换

系数满足 $\sum_n|c_n|^2\lesssim1$。这是各乘积的除数界和 $Y\gtrsim S$ 下的完整加性正交。按 286 第 3 节和 [005c](moments/005c-a-test-function-for-switching.md) 取非负谱权 $h$，使它在所需范围有固定正下界。以 $\mathcal H(t)$ 表示在层 $a_0 s t$ 上用完整 $h$ 计的 Maaß 谱与连续谱平方和，扣除两来源特征导子均整除 $a$ 且在 $|v|\le A^\delta$ 的连续谱。$\mathcal H(t)$ 非负。以 $W(t/S)$ 为光滑非负大权。先把目标余类增至 $\pm t_0$，用偶特征正交。主特征部分至多
$$
                  \frac2{a-1}\sum_{t\ge1} W(t/S)\mathcal H(t).
$$
这里只在**完整**谱权下去掉 $(a,t)=1$。其他特征 $\chi$ 要估计 $\sum_t \chi(t) W(t/S)\mathcal H(t)$。不同特征的个数及投影系数至多损固定的 $a$ 幂。

原侧同号 Kuznetsov 反演的几何权记为 $\Phi_Z$，按 005c 的有限截断。截断误差按每层 $\lesssim1$ 使用。只保留 005c 的固定幂间的二进块，并记上述三个谱变换的共同上界
$$
 |\mathcal B_v(\Phi_Z)|\lesssim
 \begin{cases}
      Z^{10}(1+|v|)^{-D},&Z\le1,\\
      Z^{-1}(1+v^2/Z)^{-D},&Z\ge1 .
 \end{cases}                                                        \tag{2}
$$
为保持余类节省，先把 $W(t/S)\mathbf1_{t\equiv\pm t_0}$ 乘上截断近似，误差合计 $\lesssim S/a$，再展开特征。主特征块可再以 $\lesssim S/a$ 的误差恢复到完整谱，放宽 $t$ 后重新截断。非主特征块以下只处理截断的几何式减去截断的低连续谱。分离出的子谱误差仍由 005c 的全谱误差上界支付。

置 $q_0=a_0s$。换 $c=q_0 t l$，写
$$
        Q_0=N/S^2,\qquad L_Z=N/(q_0 S Z),\quad
              P=q_0l,\qquad l\asymp L_Z .
$$
每个几何块是
$$
 \sum_l\sum_{m,n}\overline{c_m}c_n
 \sum_{t\ge1}\frac{\chi(t)}{P t} S(m,n;P t)
       \Phi_Z(x)\,W\!\left(\frac{4\pi\sqrt{mn}}{x P S}\right),
                  \quad x=\frac{4\pi\sqrt{mn}}{Pt}.                  \tag{3}
$$
主特征放宽后改用恒等权 1。整数 $l$ 的支撑可以另加一个固定光滑帽，帽在全部可能位置上为 1。按 286 第 5 节对 $W$ 作 Mellin 分离，产生 $m^{i\xi/2}, n^{i\xi/2}$，$\Phi_Z(x)$ 乘 $(x/Z)^{-i\xi}$，$l$ 的帽乘 $(l/L_Z)^{-i\xi}$。变换及其对帽的导数仍有 (2) 的界，$\widehat W$ 衰减支付导数。以下凡需用 $l$ 的积分均在这一步保留光滑帽。

不带特征的两层要比较低连续谱的主值。与 286 略有不同，因为第一列还有模 $a$ 的周期权，这里对两来源导子都整除 $a$ 的整个低处子空间作比较，包括两导子同为 $a$ 的非平凡对。非主 $\chi$ 的两层则将分别利用特征正交。

## 3. 非主特征的两个尖点

采用 [Drappeau 引理 4.5](https://arxiv.org/pdf/1504.05549#page=12) 的广义 Kloosterman 和及谱公式。以下用 $\overline{\omega(D)}$ 表示矩阵右下角给出的权，故取乘子 $\omega=\bar\chi$。若采用反向共轭的公式，将字符同时共轭即可。固定 $l$，新层为 $aP$。

**$a\nmid P$。** 取 $a u-Pv=1$，令
$$
    W_a=\frac1{\sqrt a}\begin{pmatrix}a u&v\\ aP&a\end{pmatrix}.
$$
这是正合因子 $a$ 的算子。在 $\Gamma_0(aP) W_a$ 中矩阵可写成
$$
   \begin{pmatrix}\alpha\sqrt a & \beta/\sqrt a\\
                   Pt\sqrt a&d/\sqrt a\end{pmatrix},
 \qquad \alpha d-\beta Pt=1,\qquad a\mid d .
$$
乘回 $W_a^{-1}$，左下角为 $P(a t-d)$，右下角等于 $-Ptv+du\equiv t\bmod a$。这也证明反向包含。$a\nmid t$，对每个 $d\bmod Pt$ 的单位类有唯一的 $a\mid d$ 提升至模 $a Pt$。故尖点 $\infty,W_a\infty$、模数 $\sqrt a Pt$、指标 $m,an$ 的广义和就是 $\chi(t) S(m,n;Pt)$。Bessel 自变量不变，分母产生外因子 $\sqrt a$。$W_a$ 将乘子映为其共轭，作用酉。

**$a\mid P$。** 对 $b\in(\mathbb Z/a)^*$ 取
$$
                \gamma_b=\begin{pmatrix}1&0\\ P b&1\end{pmatrix}.
$$
$\gamma_b\infty$ 在 $\Gamma_0(aP)$ 宽度 1，对模 $a$ 的乘子奇异。事实上共轭平移的左下角为 $-P^2 b^2$，右下角为 $1+Pb$。任意行列式 1 的矩阵 $M$ 下行为 $(Pt,d)$，$d$ 必为模 $a$ 的单位。$M\gamma_b^{-1}\in\Gamma_0(aP)$ 当且仅当 $t\equiv b d\bmod a$，右下角仍是 $d$。因此用 $\infty,\gamma_b\infty$ 和指标 $m,n$，外乘 $\chi(b)$ 再对 $b$ 求和，恰得到 $\chi(t) S(m,n;Pt)$，$a\mid t$ 的行自动为零。这里未对 $P$ 中 $a$ 的重数作上限。

将所有偶乘子的空间放在一起，等于
$$
 \mathscr G=\{M\in\Gamma_0(aP):M_{22}\equiv\pm1\bmod a\}
$$
的不变空间，范数作同一个层指数换算。它在 $\Gamma_0(P)$ 中正规。可对角元模 $a$ 和左下角除以 $P$ 后模 $a$ 同时作共轭计算，因 $a\mid P$，$\mathscr G$ 中该三元组为 $(\pm1,\pm1,0)$ 且两符号相同。故 $\gamma_b$ 在总空间上酉，包括连续谱的谱测度。对几何公式两列用 Cauchy，换尖点后允许在 $\infty$ 对所有这些偶乘子取平方和。尚需核实低连续谱的子空间保持不变，见第 4 节。

## 4. 低连续谱中随层变化的特征

固定谱参数 $|v|\le A^\delta$。以下的子空间取两本原来源导子都整除 $a$。其本原层只可能为 $1,a,a^2$。首先分开外面层因子中的 $a$ 幂，写
$$
         P=a^j s l_1,\qquad (l_1,a)=1,\qquad L=s l_1 .
$$
未换层时也用 $t$ 代替 $l$ 作同样分解。在不带乘子的情形取底层 $a^j$，第 3 节取底层 $a^{j+1}$。二者再乘 $L$。以下称底层为 $a^h$。用 $\nu(n)=n\prod_{p\mid n}(1+1/p)$。

**$a$ 以外的提升。** 令 $F$ 为底层正交向量，$V_d$ 表示缩放 $z\mapsto dz$，按 285 的约定给出 $\sqrt d$ 的 Fourier 因子。对每个 $B_1\mid L$，使用正交向量
$$
        \frac1{\sqrt{\nu(L)}}\sum_{d\mid B_1}
           \xi_{B_1}(d) F|V_d,\qquad
           |\xi_{B_1}(d)|\lesssim (d/B_1)^{1/2}.                      \tag{4}
$$
系数只依赖于本原来源、$B_1,d,v$，不依赖于 $L$ 的其他部分。这里只在低连续谱用后一个指数。为说明这一点，对 $p\mid L$ 的两个无分歧局部参数同时除以其乘积的一个单位平方根 $\epsilon_p$。两个新参数互逆且模为 1。由 [Young 引理 8.3](https://arxiv.org/pdf/1710.03624#page=22) 的 Gram 矩阵，分别给第 $i$ 个提升乘一个 $\epsilon_p^{\pm i}$ 后，局部内积正是 [005a 第 2 节](moments/005a-principal-eisenstein-mean.md) 的实矩阵，$\tau_v(p)$ 换为两新参数的和。也可由球函数的二阶递推逐项核对。005a 的三角正交化只使用第 $i,i-1,i-2$ 项，系数分别为 $O(1),O(p^{-1/2}),O(p^{-1})$。还原单位相位再作张量积给出 (4)。底层 $a^h$ 内的提升按 315 式 (2)，正交基矩阵的项数和系数至多损 $a^{O(1)}A^{o(1)}$，平均平方因子为 $\ll a^{O(1)}/a^h$ 乘各缩放的指标。底层的该子空间维数对每个 $v$ 至多 $O(a^2(h+1))$，只使用了导子至多 $a$ 的来源。

**$j=0$ 的非主特征。** 第 3 节中的 $\omega$ 非平凡，底层为 $a$。对 $d\mid L$ 有
$$
 V_d W_a=
 \frac1{\sqrt a}\begin{pmatrix}a u&dv\\ a L/d&a\end{pmatrix} V_d .
$$
这里右上角的 $v$ 是第 3 节的 Bézout 整数。左因子乘底层全 Fricke 矩阵的逆，得到 $\left(\begin{smallmatrix}-dv&u\\-a&L/d\end{smallmatrix}\right)$。故在这一项的变换中产生 $\omega(L/d)$。提取 $\omega(l_1)$ 后只余与 $l_1$ 无关的因子。底层全 Fricke 保持所选来源的集合，作用酉。在底层 $a$ 处无其他导子组合，提升到整层后上述计算给出该低处子空间在 $W_a$ 下的保持性，用逆矩阵也一样。

**$j\ge1$ 的非主特征。** 对 $d\mid L$ 有
$$
     V_d\gamma_b=
       \begin{pmatrix}1&0\\a^j(L/d)b&1\end{pmatrix} V_d .            \tag{5}
$$
底层矩阵只需知道 $(L/d)b\bmod a$。在 $\sum_b\chi(b)$ 加权的作用中，把 $b$ 换为 $(L/d)b$，抽出 $\bar\chi(L/d)$，又含一个非主特征 $\bar\chi(l_1)$。这一步在每个提升上作，不能假设换尖点后每个旧形式都不变。

核对 (5) 的底层酉性在所选子空间中成立。先把所有模 $a$ 偶乘子的底层连续谱合并。同第 3 节的正规性，这些矩阵酉。来自层 $a^c,\ c\le2$、缩放 $a^e$ 且 $c+e\le j$ 的向量在 (5) 的底层矩阵下不变，因为缩放移到右边后左下角被 $a^c$ 整除，右下角为 1。余下 $c+e=j+1$ 的向量都是层 $a^2$ 的向量再缩放 $a^{j-1}$。在其上只需用左下角为 $a$ 的倍数的矩阵作用于层 $a^2$，仍是同样的正规性。在该层全部模 $a$ 乘子的连续谱中两来源导子必都整除 $a$，否则由中心特征一来源含 $a^2$ 就迫使另一来源也含 $a^2$，导子积过大。因此保持性对这些向量也成立。$a$ 外的缩放由 (5) 逐项处理，逆矩阵给出反向包含。于是对该子空间及正交补可分别用酉性。特别是，不会把导子很大的连续谱混入 (4) 的低处估计。

## 5. 求和次序及余项

置 $H_Z=\min(Z^{10},Z^{-1})$。在 (4) 固定 $B_1$ 后，写
$$
        m_0=B_1/(B_1,s).
$$
$B_1\mid s l_1$ 等价于 $m_0\mid l_1$，且 $B_1\mid s m_0$。由第 4 节，除去几何光滑权后对 $l_1$ 的所有依赖均在
$$
   \frac{\mathbf1_{m_0\mid l_1}\mathbf1_{(l_1,a)=1}}{\nu(s l_1)}
     \quad\text{或此式乘一个模 $a$ 的非主特征}.                       \tag{6}
$$
原层的非主权 $\chi(t)$ 只允许 $a\nmid t$，也符合后者。

**离散和。** 令 $W_0$ 支于固定正紧区间，$U>0$。用 $W_0(l_1/U)$ 对 (6) 求和，不带特征时得到与 $U$ 无关的常数乘 $\int W_0(y)\,dy/y$，带非主特征时主值为零。两者的误差均为
$$
   \ll_a^* \frac{\|W_0\|_{1,\infty}}S
                     \min(U^{-1},m_0^{-1}) .                         \tag{7}
$$
确实，提出 $1/\nu(s)$ 后对 $p\nmid s$ 所添因子 $1-1/(p+1)$ 展开，得平方自由 $r\mid l_1$ 的权，模至多 $1/r$。令 $d=[m_0,r]$，写 $l_1=d n$。若 $a\mid d$ 无项，否则对固定周期分别按平均值和零均值部分求和。含 $1/d$ 后误差至多 $O(a\|W_0\|_{1,\infty}\min(U^{-1},d^{-1}))$。主值的级数绝对收敛，尾项也满足 (7)。例如用 $\min(U^{-1},d^{-1})\le\min(U^{-1},m_0^{-1})^{1-\eta} r^{-\eta}$，取任意小的 $\eta>0$。

不带特征的主值在原层与新层抵消。具体地，对同一个 $j$ 在 $a_0 t=a^jt_1,\ a_0 l=a^j l_1$ 下比较，两个 $U$ 取 $S a_0/a^j$ 和 $L_Z a_0/a^j$。固定 $m,n,v$ 后，原权为 $\mathcal B_v(\Phi_Z) W$，新权为
$$
            W_*(y)=\mathcal B_v\!\left(\Phi_Z(x)
                       W\left(\frac{4\pi\sqrt{mn}}{x q_0 S L_Z y}\right)\right).
$$
积分用 $y\mapsto4\pi\sqrt{mn}/(x q_0 S L_Z y)$ 换元即得相同值，见 [286 第 4 节](286-averaging-over-one-prime-of-the-level.md)。在 (4) 两侧取同一底层与同一 $B_1$ 的基。只需比较至少有一侧有整数的 $j,B_1$，两侧都空时直接略去。分别在有限支撑并集上作这项抵消，然后对差中的误差求和。即使一边 $U<1$，(7) 仍可用。

**保留两列的光滑结构。** (7) 的误差是作用在光滑帽上的线性泛函。对新权可在该泛函中作第 2 节的 Mellin 分离，保留外层的帽，先用 (7) 再作谱上 Cauchy。此时两指标乘相同符号的复幂，分别并入两份 $c$ 中，允许一份先共轭。(2) 及帽的一阶导数只损 $H_Z$ 和 Mellin 频率的固定次幂，故以下只需估两份分离后的谱线性式。这样不对单个 $c_n$ 取绝对值来估计 $m$ 列的扭转。

分 $m_0\asymp K$。除去 (7)、$H_Z$ 和底层的 $a^{-h}$ 之后，在这一组 $B_1$ 上两个线性式乘积的绝对值合计并积分，至多为
$$
                 \ll_a^* N\left(S^{-.36}+R K/Y\right).              \tag{8}
$$
说明如下。第 4 节提取特征后，可能每个 $d\mid B_1$ 的底层向量有不同的单位相位或酉矩阵。逐项用 Cauchy，分别在两份 $B_1,d$ 和底层谱上合计平方。底层酉矩阵及其线性组合只付前述维数和 $O(a)$ 的费用。每个单独缩放 $d$ 的平方系数由 (4) 至多为 $\lesssim d/B_1$。再按底层正交基展开到本原来源，缩放指标为 $D=a^e d$，自带 $D$ 倍平方因子。指标 $an$ 如 315 第 2 节，至多把 $D$ 改一份 $a$ 因子。去掉这个 $D$ 的缩放后，315 式 (6) 的计算恰给
$$
  D\left|\sum_{D\mid n} c_n\lambda_\pi(n/D)\right|^2
               \ll_a^* N\,\mathcal M(D).
$$
本原第一系数的积分同 315 第 5 节。每个 $d$ 的 $\sum_{B_1:d\mid B_1}d/B_1$ 至多是调和和。又 $d\mid s m_0$，故全部 $D$ 在 315 式 (8) 的集合中，$j_0=h+1,\ L_0\asymp K$ 取覆盖上端。该式及 $R/ p_{\min}^2\lesssim S^{-.438}$ 证明 (8)。

由 (7)–(8)，对单侧尺度 $U$，总误差至多
$$
     \ll_a^* H_Z\frac{N}{a^h S}
            \left(\frac{S^{-.36}}U+\frac RY\right).
$$
这里 $\min(1/U,1/K)$ 乘 $K$ 至多为常数。对不带特征的差，在两侧各取一次。$a^hU$ 等于 $S$ 或 $L_Z$ 乘有界的 $a$ 幂，故上述各项合计
$$
      \ll_a^* H_Z\left[(Q_0+S Z)S^{-.36}
                             +\frac{X R}S\right].                  \tag{9}
$$
对 $Z$ 求和得到 $\ll_a^* S^{.64}$，用了 $Q_0\lesssim a^2 S$。这里低处的损失没有再乘 $L_Z$。逐个 $l$ 用 315 式 (1) 的最后一项并取绝对值无法得到这一步。

## 6. 其余谱与合计

对 (3) 的其余谱，第 3–4 节的换尖点、(2) 及 315 式 (1) 的**第一部分**给出每个 $l$ 合计谱高后的上界
$$
   \ll_a^* \min(1,Z^9)\mathcal U
        \left[S^{.26}\mathcal V+
                     \mathbf1_{(s,l)>1} S^{.002} Y/S\right].
$$
这里 315 的 $Z=N/(S^2 l)$ 与几何块的尺度相差固定的 $a$ 幂，故 $1+\Omega+\Omega^{-1}$ 的代价只增固定的 $a$ 幂。Bessel 衰减始终对实际几何尺度使用。若 $a_0=a$ 且再升一层，$P$ 在 315 的记号中正好取 $i=2$。因为 $l\asymp L_Z$，有 $O(L_Z)$ 个整数，其中含 $s$ 的任一素因子者有 $O(L_Z/p_{\min})$ 个，包括空区间。将上述估计按 $l,Z$ 累加，加上 (9) 和截断误差，得 (1)。所有 $\ll_a^*$ 均使用有限个固定次数的代换或长度、层指数的固定次幂，故可取与 $\epsilon$ 无关的 $C_2$。

## 7. 局部核对

在仓库根运行 `python -B -X utf8 collab/codex/check_316.py`。[程序](check_316.py) 重跑 315 的算术核对，另检查 19,823 个正合因子提升和 86 个空块，175,636 个下三角矩阵余类和 28,160 个应排除的位置，35,328 个旧形式缩放，33,939 个底层指数关系，71,632 个层整除条件及 1,486 个调和权。[ProgressionLevel.lean](ProgressionLevel.lean) 新增 10 条局部引理，与 315 合计 20 条在锁定版本中通过，无警告，仅见三项标准公理。有限检查不代替 (1) 的谱论审阅。
