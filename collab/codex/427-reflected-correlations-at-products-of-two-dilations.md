# 对两个乘子的积平均反射相关

## 1. 每个 $A$ 上的估计

设 $A$ 为任意充分大的偶数，$L=\log(2A)$。沿用 [426 式 (1)](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 的 $G(m),B_0(m),\mathscr P,\mathscr R$ 以及 $W$ 的光滑条件。记
$$
     H(m)=B_0(m)G(m).
$$
要求 $k$ 与 $A$ 互素，且 $k$ 的每个素因子大于 $\exp(L^{1/8})$，仍需避开 $\mathscr U$。则自动可用 426 的 $(k,Aq)=1$，对每个所需的固定对数幂上限内的 $q$ 都成立。也允许 426 第 7 节的扩展。

固定 $C>0$，取实尺度 $D,E\ge\exp(L^{.31})$，$D E\le\exp(L^{.79})$，$X=A D E$。$d\in[D,2D), e\in[E,2E)$ 是整数，本文的 $e$ 只是放大倍数的一部分。设
$$
  \sum_d|\alpha_d|^2\le L^C/D,\qquad
  \sum_e|\beta_e|^2\le L^C/E,\qquad
  \sum_{1\le n\le XL^C}|f(n)|^2\le X L^C .
$$
$f$ 在这个区间外取零。$W$ 可任意选择且满足 426 的条件。则对任意固定 $J>0$，
$$
 \boxed{\displaystyle
 \left|\sum_{d,e}\alpha_d\beta_e
   \sum_{\substack{n,m>0\\n+m=Ade}} f(n)H(m)W(m/X)\right|
               \ll_{C,J} X L^{-J}.}                               \tag{1}
$$
与 [Walsh 第 6.1 节](https://arxiv.org/html/2610.40439v2#S6.SS1) 相同的双线性乘子出现在这里。主要区别在于平移本身有大小 $A$，用 [426](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md) 控制全部 $Aq$ 上的剩余类。这里允许左列任意，反射是加号。此处**对 $d,e$ 平均**，没有得到逐个 $d,e$ 的结论。

## 2. 乘子的界

记 $\mathrm e(t)=\exp(2\pi i t)$，$\|t\|$ 是到最近整数的距离，
$$
       K(\theta)=\sum_{d,e}\alpha_d\beta_e\,\mathrm e(-de\theta).
$$
恒有 $|K|\ll L^C$。若 $(a,q)=1,\ |\theta-a/q|\le q^{-2}$，则
$$
      |K(\theta)|^2
        \ll L^{2C}\log(2q)
          \left(\frac1D+\frac1E+\frac1q+\frac q{DE}\right).         \tag{2}
$$
为核对带权情形，在 $d$ 上用 Cauchy，展开第二项的平方和。$e=e'$ 给出 $O(L^{2C}/E)$。差 $h=e-e'\ne0$ 上 $\sum_e|\beta_e\beta_{e-h}|\le L^C/E$，余下至多
$$
            \ll\frac{L^{2C}}{DE}
                  \sum_{1\le h\le 2E}\min(2D,1/\|h\theta\|).
$$
$q\ge2$ 时，把整数切成每段至多 $\lfloor q/2\rfloor$ 项。段内两点距离至少 $1/(2q)$，故每段至多 $O(D+q\log(2q))$。$q=1$ 直接用平凡界。展开 $(1+E/q)(D+q\log(2q))/(DE)$ 即得 (2)。

令 $P=L^{B}$，$B$ 稍后取得充分大。由 Dirichlet 逼近，对每个实数 $\xi$ 取既约分数 $a/q$，
$$
    1\le q\le\lfloor D E/P\rfloor,\qquad
    |A\xi-a/q|\le 1/(q\lfloor D E/P\rfloor).
$$
如果 $q>P$，由 (2) 得 $|K(A\xi)|\ll L^{C+1}P^{-1/2}$。否则
$$
        \left|\xi-\frac a{Aq}\right|\le\frac{2P}{qX}.               \tag{3}
$$
故只有 (3) 的并须另估。$a$ 在 $\bmod A q$ 内可以取超过 $A$ 个值。不能把它只数到 $q$。

## 3. 大分母附近的 Fourier 质量

写
$$
     F(\xi)=\sum_n f(n)\mathrm e(n\xi),\qquad
     T(\xi)=\sum_m H(m)W(m/X)\mathrm e(m\xi).
$$
由正交，(1) 绝对值内的和为 $\int_{\mathbb R/\mathbb Z} F(\xi)T(\xi)K(A\xi)\,d\xi$。Parseval、426 第 2 节的除数矩给出
$\int |F|^2,\int|T|^2\ll X L^{O_C(1)}$。因而可选 $B=B(C,J)$ 使 (3) 外的积分合格。固定这个 $B$ 后，对所有 $q\le P,\ |\alpha|\le 2P$ 用 426 式 (2) 于 $W(y)\mathrm e(\alpha y)$。对 $Q=A q$ 取离散 Fourier 变换，任意固定 $J_1$ 均有
$$
       \sum_{a\bmod Q} |T(a/Q+\alpha/X)|^2
       = Q\sum_{r\bmod Q}
            \left|\sum_{m\equiv r\bmod Q}
                H(m)W(m/X)\mathrm e(\alpha m/X)\right|^2
       \ll_{B,C,J_1} X^2 L^{-J_1}.                                \tag{4}
$$
令 $\mathfrak M$ 为 (3) 在圆周上的并，不要求不交。放宽到全部分子，把 (4) 在 $|\alpha|\le 2P/q$ 上按 $d\alpha/X$ 积分，得到
$$
     \int_{\mathfrak M}|T(\xi)|^2\,d\xi
                       \ll X P(1+\log P)L^{-J_1}.
$$
用 $|K|\ll L^C$、$F$ 的全周期平方和及 Cauchy，最后选 $J_1$ 即得 (1)。这个次序不需要乘子对小分母本身有节省。

## 4. 按素数表取平均的形式

设有两组彼此独立的有序素数表。每组的槽数在 $1$ 与 $C\log L$ 之间。每个槽从某个素数集 $\mathcal P_i$ 独立取一枚素数，分布为
$$
   \mu_i(p)=\frac1{V_i p},\qquad
   V_i=\sum_{p\in\mathcal P_i}\frac1p,\qquad
   \tfrac12\le V_i\le2,\qquad
   \exp(L^{1/3})\le p\le\exp(L^{.47}) .
$$
一组内采用的不同集合互不相交，同一集合可以在至多 $C$ 个槽内重复。允许有重复抽样的素数。两组的乘积分别记为 $d,e$，$\alpha,\beta$ 是两张有序表各自的任意模长不超过 1 的函数。若 $|f(n)|\le L^C\tau(n)^C$，$\Psi,\Psi'$ 支在 $[L^{-C},2]$ 且各固定阶导数费用为固定对数幂，则
$$
 \boxed{\displaystyle
  \mathbb E\,\alpha\beta
    \sum_{\substack{n,m>0\\n+m=A d e}}
       \frac1n\Psi\!\left(\frac n{A d e}\right)
              \Psi'\!\left(\frac m{A d e}\right) f(n)H(m)
                        \ll_J L^{-J}.}                             \tag{5}
$$
只需有限阶导数。右列仍须具备第 1 节的记录和中心。它可另乘只依赖 $\mathscr R$ 记录的任意对数幂大小的函数，左列也可保留任意这样的权。

将每组按乘积合并。给定 $d$，同一个素数集的有序分解只有该组相应槽数的阶乘种。按不交性，所有分解数至多 $(\lceil C\rceil !)^{O_C(\log L)}=L^{O_C(1)}$。概率权另付至多 $2^{O_C(\log L)}/d$。乘 $\alpha$ 合并后仍有绝对值 $\ll L^{O_C(1)}/d$，第二组同理。两个乘积各分 $O(L)$ 个二进块，自动满足第 1 节的上下限。用 $X=A D E$ 后，取 $y=n/X,\ z=m/X,\ t=de/(D E)$。将
$$
           \frac1y\,\Psi(y/t)\Psi'(z/t)
$$
在 $t\in[1,4]$ 外加光滑帽，再在 $\log t$ 上作 Fourier 反演。每个模式给 $d^{i\xi}e^{i\xi}$ 乘公共常数。输出对 $y,z$ 的权可先分开，分别在 $\log t$ 上展开 $y^{-1}\Psi(y/t)$ 和 $\Psi'(z/t)$，使用两个独立模式。归一化支撑在 $y,z\in[L^{-C}/2,16]$，各自的系数及所需三阶导数由两次分部积分给出 $\ll L^{O_C(1)}(1+|\xi|)^{-2}$，此处对数幂还可依赖固定的导数界。于是左权的平方和、右帽的三阶导数、两列乘子权均符合 (1)，另提 $1/X$。积分各模式的绝对上界及合计二进块即得 (5)。两列上标 $i\xi$ 指相应正整数的纯虚次幂。

(5) 只需控制每份双线性平均，与有多少份平均无关。对固定对数幂个系数、绝对和也至多固定对数幂的组合，可以事后提出更高的 $J$。它本身不蕴含 $d=e=1$，因为证明用到了两个乘积的下限及 $X/A$ 的下限。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_427.py`。[程序](check_427.py) 以有限群代数核对 45 个反射卷积，检查 2,720 个放宽到全部分子的弧端点、22,484 次段内间距、21,294 份允许重复的有序素数表。锁定 Lean 4.36.0 下 [ReflectedDilations](ReflectedDilations.lean) 的 10 条局部定理通过，公理只涉及 `propext`、`Classical.choice`、`Quot.sound`。内容为反射相位、段内间距、双线性代价、分母换元和调和归一化。未形式化估计 (1)、(4)、(5)。
