# 把模数上的加性相位写成一组尖点上的平均

## 1. 目标和谱归一化

为使用 [354 式 (9)](354-a-determinant-after-two-fourier-transforms.md)，需要同时处理模数变量 $I_0$ 上的 $\mathrm e_g(w I_0)$ 和 Kloosterman 和内部的单位类 $j\equiv j_*\bmod g$。固定
$$
     g\ge2,\quad B_0\equiv0\bmod g,\quad L=g B_0,\quad
     K=\Gamma_0(L),\qquad
     U_x=\begin{pmatrix}1&0\\ B_0 x&1\end{pmatrix}\quad (x\bmod g).
$$
用模 $g$ 的任意 Dirichlet 特征 $\chi$，作为层 $L$ 的乘子。单位权斜线作用记 $f|\gamma$，即 $f|\gamma=\chi(d_\gamma)f$ 对 $\gamma\in K$。全纯情形先乘 $y^{k/2}$。按 [Drappeau 第 4.1 节](https://arxiv.org/html/1504.05549v3#S4.SS1) 的归一化，记 $R_f(n)$ 为无穷远 Fourier 系数乘 $\sqrt{|n|}$，Maaß 和连续谱再除以 $\sqrt{\cosh(\pi t_f)}$，全纯再乘 $\sqrt{\Gamma(k)}$。固定绝对常数无关。非平凡奇特征对应用权 1 的 Maaß 展开。谱和 $\sum_f^T$ 包括 $|t_f|\le T$ 的正交规范 Maaß 基、连续谱带 Plancherel 测度及 $k\le T$ 的全纯基；全纯只需 $k\ge2$。$T\ge1$，允许多项式的 $T$ 损失。内积按基本域积分，不除以面积。

记
$$
            P_s f=\frac1g\sum_{x\bmod g}\mathrm e_g(sx)\,f|U_x .
$$
所有 $f|U_x$ 都有宽 1、平移乘子为 1 的 Fourier 展开。沿用 354 的 $\lesssim$，令 $a_n$ 支于 $N\le|n|\le 2N$，同一符号，$N\ge1/2$。本篇的书面估计为
$$
 \boxed{\displaystyle
    \sum_{f,\chi}^{T}
         \left|\sum_n a_n R_{P_s f}(n)\right|^2
       \lesssim (g,s)\,(1+T)^{C_1}(1+N/L)\sum_n|a_n|^2 .}           \tag{1}
$$
左端只对**一个给定的** $\chi$ 的基求和。常数 $C_1$ 绝对。还将证明单位指标处的恒等式
$$
       R_{P_s f}(\pm n)=\lambda_f(n) R_{P_{s n} f}(\pm 1),
                            \qquad n>0,\ (n,L)=1 .                  \tag{2}
$$
这里取层外 Hecke 本征基。取 $B_0=g^3$ 时，这些公式不要求 $(I_0,g)=1$。

## 2. 无穷远处不带乘子导子幂的界

先说明 (1) 中将 $P_s f$ 换成 $f$ 时可去掉 $(g,s)$。这一点在 $N$ 达到 $L$ 时重要。[Drappeau 命题 4.7](https://arxiv.org/html/1504.05549v3#S4.SS2) 的一般尖点版本含有乘子模数的正幂。这里在无穷远直接用该文式 (4.26)–(4.27) 的几何侧，并对每个模数先作加性正交。更精确的预迹公式归一化见 [Humphries 定理 2.2](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=7)。

先取 $r$ 为非负实数。令 $\kappa=0,1$ 为 $\chi$ 的奇偶性，考虑
$$
  I_\pm(u,r)=-2u\int_{-i}^{i}
        (-i\zeta)^{\pm\kappa-1}K_{2ir}(u\zeta)\,d\zeta,
                 \qquad |\zeta|=1,\quad\Re\zeta\ge0 .
$$
对 $u\asymp Y$ 乘一个固定的相对光滑帽后，对 $\log u$ 作 Fourier 变换，其 $L^1$ 范数
$$
                     \ll \min(1,Y^{1/2})                            \tag{3}
$$
一致于 $r$。为核对这点，在开半圆上用 [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9) 的全实线积分，按 $\cosh t\asymp H,\ H=1,2,4,\ldots$ 分光滑块。$|\Im\zeta|\ge1/2$ 时相位为 $2rt-u\Im\zeta\cosh t$，二阶导数绝对值 $\gg uH$。故 $j=0,1$ 时，$(u\partial_u)^j$ 的块贡献在乘外部 $u$ 以前至多
$$
       \ll(1+uH)^j\min(1,(uH)^{-1/2})
                     \exp(-c u H\Re\zeta).
$$
这是对振幅及总变差的界使用二阶导数判别法，振幅中的 $uH\Re\zeta$ 幂可吸收到指数。半圆其余部分由绝对值和指数衰减得同一界。沿圆积分再得 $(1+uH)^{-1}$。因此乘回 $u$ 后两导数的和在 $Y\le1$ 时分别 $\ll Y(1+|\log Y|)$，在 $Y\ge1$ 时分别 $\ll Y^{-1/2},\,Y^{1/2}$。块界可和，两个纯虚端点由内侧极限解释。对 $\log u$ 的 Fourier 变量在 $1+Y$ 处分段，低段用零阶 Plancherel，高段用一次导数和 Cauchy，即得 (3)。

对 $c\equiv0\bmod L$，预迹核自变量为 $4\pi\sqrt{mn}/c$，故 $Y\asymp N/c$。在每个 Fourier 模式中，两个实幂并入两列，模 $c$ 的单位乘子取绝对值，再对单位剩余类用 Cauchy 及加性正交。包括 $1/c$ 时费用至多
$$
             \ll(1+N/c)\sum_n |a_n|^2 .
$$
因为任何长 $\ll N$ 的区间中同一模 $c$ 类的重数 $\ll1+N/c$，而取逆是单位类的置换。在 $c\le N$ 合计用 (3) 即可。$c>N$ 的无限尾部需要更细的界，单用 (3) 中的 $Y^{1/2}$ 不可和。令 $M=2+L+N$。在 $N<c\le M^{30}$，由上面小 $Y$ 时零、一阶导数界及一次 Sobolev，取更强的 $O((N/c)\log(2+c/N))$，合计只需 $O((N/L)\log^2 M)$。在 $c>M^{30}$，将乘子按模 $g$ 作有限加性展开，系数绝对值之和至多 $g$，另一 Kloosterman 指标不变。用 [普通 Weil 界](https://arxiv.org/html/1504.05549v3#S4.SS1) 得每个和 $\ll g\,\tau(c)^{O(1)}(2Nc)^{1/2}$。用 $(\sum |a_n|)^2\ll N\sum |a_n|^2$ 和 $\tau(c)^{O(1)}\ll c^{1/8}$，不加 $L\mid c$ 的尾和亦 $\ll\sum |a_n|^2$。故全部模数合计 $\ll (1+N/L)\log^2 M\sum |a_n|^2$。对角项同样合格。

对 $|t_f|$ 在 $[r,r+1]$ 的实谱，预迹公式除去几何侧的 Gamma 因子后，$\sqrt{mn}\overline{\rho_f(\pm m)}\rho_f(\pm n)/\cosh(\pi t_f)$ 的权为正且 $\gg(1+r)^{-O(1)}$。正指标直接由
$\cosh(\pi t_f)/(\cosh(\pi(r-t_f))\cosh(\pi(r+t_f)))$ 与
$|\Gamma(1-\kappa/2-ir)|^2$ 比较，负指标取 $1+\kappa/2$。例外谱取 $r=0$，其余权非负。连续谱同一比较。以整数 $r$ 合计即可。

全纯对每个固定 $k$ 用 Petersson。核 $J_{k-1}$ 的 (3) 可带 $(1+k)^{O(1)}$，因为 $u\ge 2k+2$ 时整数阶积分表示和一、二阶导数判别法给 $J_{k-1}(u),J_{k-1}'(u)\ll u^{-1/2}$（将驻点附近与其补集分开）。$1\le u\le 2k+2$ 用积分的绝对值，$u\le1$ 用级数及 $k\ge2$。参见 [DLMF 10.9.2](https://dlmf.nist.gov/10.9.E2) 和 [10.2.2](https://dlmf.nist.gov/10.2.E2)。在 $u\le1$ 的段取 $O(u)$，大模数合计同上。这就得到
$
   \sum_{f,\chi}^T\left|\sum_n a_n R_f(n)\right|^2
      \lesssim (1+T)^{C_1}(1+N/L)\sum_n|a_n|^2 .                    \tag{4}
$$
这里只需多项式谱高依赖，未声称在 $T$ 上最优。

## 3. 平移后对角元的平方作用

把所有相关空间同时放到主同余子群 $\Gamma(L)$ 上。取它的积分内积除以从 $\Gamma_0(L)$ 到它的基本域面积比，故每个 $\chi$ 子空间上的内积仍为原来的内积。所有 $U_x$ 都正规化 $\Gamma(L)$，右斜线作用酉。$U_{x+g}U_x^{-1}\in K$ 且右下角为 1，故平移下标确实可取模 $g$。对 $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in K$，
$$
  U_x\gamma=\gamma' U_y,\qquad
       y\equiv a^2 x\bmod g,\quad \gamma'\in K,\quad d_{\gamma'}\equiv d\bmod g .
$$
直接计算左边底行为 $(B_0 x a+c,B_0 x b+d)$，将第二项乘 $B_0 y$ 从第一项扣除即被 $L$ 整除。故
$$
       (P_s f)|\gamma=\chi(d)P_{s d^2}f,\qquad
                  \sum_{j\bmod g}\|P_j f\|^2=\|f\|^2 .             \tag{5}
$$
第二式是有限 Parseval。所有模 $g$ 单位都能作 $d$，先取与 $L$ 互素的提升，再与 $L$ 作 Bézout 等式。于是 $P_s f$ 属于所有模 $g$ 特征空间的正交直和：它在 $K$ 中 $d\equiv1\bmod g$ 的子群下不变。其平方轨道有
$$
   \#\{s d^2\bmod g:(d,g)=1\}\gtrsim g/(g,s)
$$
个元素，因为约去 $(g,s)$ 后，单位群的平方映射核大小至多 $2^{\omega(g)+1}$，且 $\varphi(n)\gtrsim n$。轨道上的范数相同，从而
$$
              \|P_s\|^2\lesssim (g,s)/g                             \tag{6}
$$
作为从指定的一个 $\chi$ 空间到上述直和的算子范数成立。这里的约去也允许 $s=0$。

在每个谱高截断上，(4) 给出线性泛函 $f\mapsto\sum_n a_n R_f(n)$ 在直和上的对偶范数平方上界，至多是 (4) 右边的 $g$ 倍。每个斜线作用与权 Laplace 算子和谱投影交换，故将这个泛函与 $P_s$ 复合，用 (6) 正好给 (1)。在连续谱上可先用紧支的谱波包。对支撑在有限谱高的波包，泛函按谱展开中的系数积分定义，(4) 使之连续。平移在每个谱参数上作用，Fourier 展开的归一化因子在同一个参数内相同，故复合泛函给出的系数就是 $R_{P_s f}$。也可先在 $\Gamma(L)$ 上取谱直积分，同一参数的不同正交基不改变对偶范数。常数函数的非零 Fourier 项为零。全纯权按 $k$ 分开。这一论证未对单个 Eisenstein 级数取 $L^2$ 范数。

## 4. 在平移之后提取一个层外指标

取 $(n,L)=1$。层外算子用单位权斜线形式
$$
       T_n f=\frac1{\sqrt n}\sum_{a d=n}\chi(a)
          \sum_{b\bmod d} f\left|\begin{pmatrix}a&b\\0&d\end{pmatrix}\right. .
$$
使用平凡或一般特征的乘法关系，见 [Humphries 第 3 节](https://msp.org/ant/2018/12-7/ant-v12-n7-p02-s.pdf#page=9)。连续谱可在每个谱参数上同样取正规算子的共同本征基。以下直接核对 (2)。将上三角矩阵 $M$ 右乘 $U_x$，作行 Hermite 分解
$$
     M U_x=\gamma M',\qquad
     M'=\begin{pmatrix}a'&b'\\0&d'\end{pmatrix},
          \quad a'd'=n,\quad 0\le b'<d',\quad\gamma\in{\rm SL}_2(\mathbb Z).
$$
$M'$ 再次遍历全体上三角代表，因为右乘置换行列式为 $n$ 的整数矩阵的左陪集。在 $M U_x$ 的底行比较得
$$
      c_\gamma a'=d B_0 x,\qquad
          c_\gamma b'+d_\gamma d'=d .
$$
因 $(a'd',L)=1$，有 $B_0\mid c_\gamma$，$d_\gamma\equiv d/d'\bmod g$，所以 $\gamma=\gamma_0 U_{d'x/a'}$，其中 $\gamma_0\in K$，下标在模 $g$ 下解释。又 $\chi(a)\chi(d_{\gamma_0})=\chi(a')$。因此对本征形式有
$$
 \lambda_f(n)\,f|U_x=
       n^{-1/2}\sum_{a'd'=n}\chi(a')
         \sum_{b'\bmod d'} (f|U_{d'x/a'})|M' .
$$
每个 $f|U_y$ 以 1 为周期。和过 $b'$ 后只留 $d'$ 的倍数，故取指标 $\pm1$ 时只剩 $a'=1,d'=n$。右边的 $\sqrt n$ 正由 $R_f(\pm n)$ 的定义吸收，得到
$$
          \lambda_f(n)R_{f|U_x}(\pm1)=R_{f|U_{n x}}(\pm n).
$$
乘 $\mathrm e_g(s n x)$ 后对 $x\bmod g$ 平均即为 (2)。对 $x=0$ 恢复无穷远的层外乘法公式。这里没有将一般平移后的向量视为本原向量。

## 5. 具体要用的几何恒等式

令 $j_*$ 是模 $g$ 的单位，$w$ 任意。用 [Drappeau 式 (4.2) 之前的定义与引理 4.5](https://arxiv.org/html/1504.05549v3#S4.SS1)，两尖点的缩放矩阵取 $1,U_x$。后者可为任意 $x\bmod g$，也包括 $x=0$。确实 $U_x\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)U_x^{-1}$ 的左下角为 $-B_0^2 x^2$，右下角为 $1+B_0 x$，故宽 1 且奇异。写底行 $(c,j)$，进入 $K U_x$ 的充要条件是
$$
               c=B_0 I,\qquad I\equiv j x\bmod g .
$$
乘子取 $\overline{\chi(j)}$。因此对 $I\ge1$，以 $S^\chi_{1,U_x}$ 表示两尖点 Kloosterman 和，无该模数时作零，有
$$
 \boxed{\displaystyle
   \mathrm e_g(w I)
      \sum_{\substack{j\bmod B_0I\\(j,B_0I)=1\\j\equiv j_*\bmod g}}
                    \mathrm e_{B_0 I}(m\bar j+n j)
    =\frac1{\varphi(g)}\sum_{\chi\bmod g}\chi(j_*)
       \sum_{x\bmod g}\mathrm e_g(w j_* x)\,
                          S^\chi_{1,U_x}(m,n;B_0 I) .}              \tag{7}
$$
给定单位 $j$，恰有一个 $x\equiv I\bar j\bmod g$。若只取单位 $x$ 会漏掉 $(I,g)>1$。两个指标同时变号时先将 $j$ 换成 $-j$，再将 $j_*$ 换成 $-j_*$。第二指标的负号按异号公式保留。

应用几何到谱的公式时，第二尖点的 Fourier 系数对 $x$ 的和直接变成 $g R_{P_{w j_*} f}(n)$，第一个尖点仍在无穷远。于是 (1) 的效力在于，取 $w$ 为单位时，除去这一个 $g$ 以后可以对第二列用长度 $L$ 的大筛，且可借 (2) 把具有固定单位余类的指标合到同一个系数上。这个结论仍须配合具体系数的二范数和谱核估计使用。
