# 第二枚标记素数上的偶特征

## 1. 只含一次命中的估计

沿用 [411 第 1 节](411-short-integer-translates-of-positive-hits.md) 的平衡格、$A,L,\omega,w_\omega,\mathscr I,\mathcal S_{\omega,I},\Phi$ 和 $C,D_*,X,S,H,H_c,V,F,G,\mathcal D_G$。总是逐个充分大的偶数 $A$，保持原开闭端点、单位中心和左侧四枚真素数。代表范围为
$$
 \begin{gathered}
 .22999\le x\le y\le z\le.23001,\qquad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\qquad
 q=\pi+\eta,\quad 0\le\gamma\le .006,\\
 f=x+w-\pi-\gamma,\quad h=2q+f-1,\quad
 \log_A(S,H,F)=(x,h,f)+o(1),\\
 V=S/H,\quad G\ll F,\qquad G^2H>S A^{-.0005},\qquad
 K=\lfloor V A^{-.0012}\rfloor,\quad
 \mathcal M=C D_* S/G^2,\quad \mathcal D_G=G S\mathcal M.
 \end{gathered}
$$
这里 $K$ 是 411 式 (4) 的一种平移长度，$K\ge E=\lceil G A^{.0006}\rceil$。较小的 $G$ 沿用 410 第 6 节。

取正整数 $r\asymp G$，素数 $t\nmid A$ 属于区间组的某个 $I$，它只属一个区间。对模 $t$ 的乘性特征 $\chi$，约定在 $t$ 的倍数上取零，包括主特征。置
$$
 \begin{split}
  B_t(\chi)&=\frac1K\sum_{0<|k|<K}
                       (1-|k|/K)\overline{\chi(k)},\\
  M_{r,t}(\chi)&=\sum_{\substack{\omega\ \text{的首坐标为 }r}}\!\! w_\omega
       \sum_{\substack{s\in\mathcal S_{\omega,I}\\s\equiv t\bmod r}}
       \sum_{\substack{Y>0\\d sY\equiv-A r\bmod c}}
       H_c\Phi(Y/X)\Phi(sY/(t X))\ \chi(sY)\overline{\chi(c)} .
 \end{split}                                                        \tag{1}
$$
具体地 $c=v c_0,\ d=u d_0,\ (c,d)=1$，$u,v$ 为 $\asymp A^{\eta-\gamma+o(1)}$ 的不同素数且 $(uv,A)=1$，$c_0\equiv d_0s\bmod r$，$s\in I$ 为不整除 $Ac$ 的素数。$H_c=c/X$。这里 $M_{r,t}(\chi)$ 只对一次命中求和。后文 $\lesssim$ 允许任意预定的小幂。

令 $\mathcal J$ 为下列标号
$$
   (r,t,\chi),\qquad
   \chi\ne\chi_0,\quad \chi(-1)=1,\quad
   |B_t(\chi)|\le A^{-.0165},\qquad
   |M_{r,t}(\chi)|>\mathcal M A^{-.199}.
$$
则以下一个单侧有符号和上界足以得到 [409 式 (2)](409-lifting-the-common-residue-before-the-square.md) 和原格任意对数精度
$$
 \boxed{\displaystyle
  \operatorname{Re}\sum_{\mathcal J}
              \frac{S}{t-1} B_t(\chi)\,M_{r,t}(\chi)
           \ll \mathcal D_G A^{-\epsilon_1}}                       \tag{2}
$$
要求某个固定 $\epsilon_1>0$ 一致成立。另一个充分条件是对某个固定 $\epsilon_2>0$ 有
$$
 \boxed{\displaystyle
    \sum_{\mathcal J}|M_{r,t}(\chi)|^2
                  \ll \mathcal M^2 G K\, A^{-\epsilon_2}.}          \tag{3}
$$
**(2)、(3) 都还待证，只需其中一个。** (3) 较强，可把指标进一步放宽到全体非主偶特征。中心点、$\gamma=0$、$G\asymp F$ 时，$K$ 指数为 $.0638$，$\mathcal M$ 指数为 $1.125$。下文给出 (2) 的推导和两端截断。第 5 节还给出一个只用初等大筛的十四次矩，它只作用于 $B_t$。

## 2. 第二次命中变成一个整除条件

每次命中 $P=(s,Y)$ 使用同一个 $0\le j<K$ 上的均匀分布。沿用 411 式 (5)–(10)，把 $a_P$ 和 $x_P$ 分别记作 $sY/(S X)$ 与 $H_c\Phi(Y/X)$。令 $Z=sY$。允许 $k$ 有两个符号，(10) 中 $k=0$ 总共 $\lesssim (G/K)\mathcal D_G$，因为固定 $P$ 后只可能有 $t\mid Z$。于是对 (10) 的非零项，每个 $t$ 必须在同一 $I$，有 $t\nmid A,\ t\equiv s\bmod r$。其余条件恰是
$$
         0<|k|<K,\qquad t\mid Z-kc,\qquad Y_2=(Z-k c)/t.            \tag{4}
$$
确实 $Z\gg S X L^{-O(1)}$，$K C/(S X)\ll A^{-.0012}$，故 $Y_2>0$。若 $t\mid c$，则 $t\mid Z$，与 $d Z+A r\equiv0\bmod c$ 及 $t\nmid A r$ 矛盾。由于 $t>K$，$t\mid Z$ 也不可能。特别是 $t\ne s$。反向由 $tY_2=Z-kc$ 得 $d tY_2+A r\equiv0\bmod c$，$t\equiv s\bmod r$ 恢复指定类。$\Phi(Y_2/X)=0$ 的位置可直接补上。

因此记 $\sum^w$ 为 410 的外位置与区间求和，$\sum_P$ 为该组命中，$\sum_t'$ 为本组内以上同余和不整除 $A$ 的素数求和，有
$$
 \sum\nolimits^w\int T^2 =
 \sum\nolimits^w\sum_P x_P\frac{S}K
    \sum_t'\sum_{0<|k|<K}
       \left(1-\frac{|k|}K\right)
       \Phi\left(\frac{Z-kc}{t X}\right)\mathbf1_{t\mid Z-kc}
                +O_\epsilon(A^\epsilon(G/K)\mathcal D_G).            \tag{5}
$$
这里 $T$ 是 411 第 2 节的阶梯函数。没有把一次命中行上的正整数 $L_s$ 当作另一独立变量。

## 3. 在正和中固定第二个实权

在 (5) 中直接用导数界乘每次命中所能产生的所有差商会损失 $G$。这里对正权作相对比较。取 [410 第 6 节](410-positive-determinant-and-a-local-density.md) 明写的帽
$$
  \phi=\mathbf1_{[-1/2,1/2]}*\varrho,\qquad
  \varrho(v)=c_*\exp(-1/(1-16v^2))\mathbf1_{|v|<1/4},
  \qquad \Phi(y)=\phi(T_0 y-\nu),\quad T_0=L^{B_0},
$$
$\varrho$ 在支撑外及端点定义为零。对任意固定 $J$，有
$$
    |\Phi(y+\delta)-\Phi(y)|
       \ll A^{-.001}\Phi(y)+O_J(A^{-J})
           \qquad (|\delta|\ll A^{-.0012}).                         \tag{6}
$$
证明如下。在 $\phi$ 的右过渡带令 $z\in[1/4,3/4)$，$b=3/4-z$。此时 $\phi(z)=\int_{z-1/2}^{1/4}\varrho(v)\,dv$，$|\phi'(z)|=\varrho(z-1/2)$。在 $b\le1/8$ 时，从积分左端取一个长 $c b^2$ 的子区间，其上 $(\log\varrho)'=O(1/b^2)$。故 $\phi(z)\gg b^2|\phi'(z)|$，同时 $\phi(z)\ll\exp(-c'/b)$。其余远离右端点的部分比值有界；左侧由对称性得到。若线段 $[T_0 y-\nu,T_0(y+\delta)-\nu]$ 的任一点距任一支撑端点不超过 $L^{-2}$，则两端值均为 $O_J(A^{-J})$，因为全长 $\ll L^{B_0}A^{-.0012}=o(L^{-2})$。否则或两值均为零，或在整段上 $|(\log\phi)'|\ll L^4$，积分即得 (6)。

记 $\mathcal N$ 为 (5) 主和把最后的 $\Phi$ 换为 $\Phi(Z/(t X))$ 的结果。它非负。用 (6)，加性误差先取 $J$ 大到超过所有标签计数的幂，得到
$$
         \sum\nolimits^w\int T^2
            =\mathcal N+O\left(A^{-.001}\mathcal N
                            +A^{-.02}\mathcal D_G\right).            \tag{7}
$$
用了 $G/K\lesssim A^{-.0237}$。这里只需在上界方向吸收相对误差，无需预先知道 $\mathcal N\ll\mathcal D_G$。

## 4. 主特征和单个类的质量

由 (4)，对 $0<|k|<K$ 恰有
$$
 \mathbf1_{t\mid Z-kc}=
          \frac1{t-1}\sum_{\chi\bmod t}
                \chi(Z)\overline{\chi(c)}\,\overline{\chi(k)} .
$$
非单位的情形两边皆零。于是
$$
  \mathcal N=\sum_{r,t}\frac S{t-1}
                    \sum_{\chi\bmod t} B_t(\chi)M_{r,t}(\chi).       \tag{8}
$$
$B_t(\chi)=0$ 当 $\chi(-1)=-1$，且 $B_t(\chi_0)=1-1/K$。主特征部分中每一份 $P$ 至多有 $O(1)$ 枚 $t$ 整除 $Zc$，补进这些项的费用 $\lesssim(G/S)\mathcal D_G$。把 $S(1-1/K)/(t-1)$ 改为 $S/t$，每项相对费用 $O(1/K+1/S)$，主和以 $\#\{t\}'\ll S/G$ 和 $\sum^w\sum_P x_P\lesssim(G/S)\mathcal D_G$ 控制。最后再删 $t\mid c$，补删均是对非特征权进行。剩下的是
$$
       \sum\nolimits^w\sum_P x_P B(a_P),
       \qquad B(a)=\sum_{t\in\mathcal S_{\omega,I}}\frac S t\Phi(S a/t).
$$
由 [411 式 (6)–(9)](411-short-integer-translates-of-positive-hits.md)，它等于 $\mathcal B_G^{\,*}+O(\mathcal D_G A^{-.0009})$，且 $\mathcal B_G^{\,*}\lesssim\mathcal D_G$。这说明主特征恢复了积分所需的局部因子。

后面要用逐个 $r,t$ 的界
$$
                    |M_{r,t}(\chi)|\lesssim\mathcal M.              \tag{9}
$$
去掉 $\Phi(Z/(t X))$ 及特征后的正质量可由 410 第 3 节的**单列**估计得到。为说明单列的一致性，固定 $r,u,v,s$。用 $c_0,d_0$ 及其指定类求和，常数 $\kappa$ 的费用为 $\lesssim N D/G$，因为给定 $d_0$ 后 $c_0$ 只有一类。410 对 $Z_s$ 的线性和在这些固定位置先取绝对值再求和。该文 $j=0$ 一项逐位置 $\lesssim D H/G$；$j\ne0$ 的逐位置界为
$$
 \lesssim \frac{D\sqrt{R S}}G\sqrt{G S R H}\,(F/G)^\theta
     (1+\sqrt A/(S R^2))^{1/2}(1+G H/R)^{1/2},
$$
除以 $ND/G$ 正好给 410 式 (6)。故单列全质量 $\lesssim N D/G$。对 $R^2$ 量级的右标签和至多 $O(S/G)$ 个 $s$ 求和即为 (9)。未使用每个类中的素数定理。

## 5. 删去两端与一个充分的平方和

乘性正交直接给
$$
       \sum_{\chi\bmod t}|B_t(\chi)|^2\ll t/K,                       \tag{10}
$$
因为正负两半段模 $t$ 互不相交。对全体 $\asymp S$ 的素数 $t$ 还有
$$
        \sum_t\sum_{\chi\ne\chi_0}|B_t(\chi)|^{14}
                             \lesssim 1+S^2/K^7.                    \tag{11}
$$
给出短证明。只用正半段，偶特征前乘 2，七次乘积的系数 $b_n$ 支在 $1\le n\le K^7$，有 $|b_n|\le 2^7\tau_7(n)/K^7$，$\sum_n|b_n|^2\lesssim K^{-7}$。令 $P(x)=\sum_n b_n{\rm e}(n x)$。模素数的非主特征满足
$$
   \sum_{a=1}^{t-1}\chi(a){\rm e}_t(a n)=\tau(\chi)\overline{\chi(n)},
                              \qquad |\tau(\chi)|^2=t .
$$
首式由换元及非主特征的和为零得到；第二式展开平方令两个单位之比为 $b$，则内和 $t\mathbf1_{b=1}-1$。因而
$$
   \sum_{\chi\ne\chi_0}\left|\sum_n b_n\overline{\chi(n)}\right|^2
                        \le\frac{t-1}{t}\sum_{a=1}^{t-1}|P(a/t)|^2.
$$
圆周上这些分数互距 $\gg S^{-2}$。每点取长度 $\delta=c/S^2$ 的不交小区间。用区间平均加 $\int |(|P|^2)'|$ 控制点值平方，合计得
$$
 \sum_{t,a}|P(a/t)|^2\le\delta^{-1}\|P\|_2^2+2\|P\|_2\|P'\|_2
                            \ll(S^2+K^7)\sum_n |b_n|^2 .
$$
即 (11)。此处只适用于非主特征的部分已经在 (8) 后分出。

设 $e_K=x-h-.0012$。有
$$
       e_K\ge .06377,\quad
       13(.0165)+(2x-7e_K)_+-x\le-.00186,\qquad
       x-e_K/2-.199<-.0008.                                       \tag{12}
$$
第一式用 $x-h=1-\pi-2\eta-w+\gamma$；第二式即使在正部内取 $x=.23001$、末项取 $x=.22999$ 也成立。第三式同理。$K=A^{e_K+o(1)}$。

* 对 $|B_t|>A^{-.0165}$ 的非主偶特征，用 $|B_t|\le A^{13(.0165)}|B_t|^{14}$，(9)、(11) 和 $O(G)$ 个 $r$。相对 $\mathcal D_G$ 的总费用 $\lesssim A^{13(.0165)}(1+S^2/K^7)/S$。这里 $t$ 只落在一个 $I$ 内。
* 对 $|M_{r,t}|\le\mathcal M A^{-.199}$ 的部分，由 (10) 得 $\sum_\chi|B_t|\ll S/\sqrt K$。相对费用 $\lesssim S A^{-.199}/\sqrt K$。

据 (12)，两项合计 $O(\mathcal D_G A^{-.0007})$。非主偶特征仅余 $\mathcal J$。若 (2) 成立，(8) 先给 $\mathcal N\lesssim\mathcal D_G$，(7) 的相对误差可吸收。再用 411 式 (5)、(8)、(9)，得
$$
        \mathcal W_G\ll \mathcal D_G A^{-\min(.0005,\epsilon_1)}.
$$
这里 $\mathcal W_G$ 是 409 中的方差。反过来，(5)–(9) 的非负性给 (2) 左边的下界 $-O(\mathcal D_G A^{-.0006})$，不用假设 (2)，因为 (7) 也给 $\mathcal N\ge(\sum^w\int T^2-O(\mathcal D_G A^{-.02}))/(1+O(A^{-.001}))$。

最后由 (10)，(2) 左边的绝对值至多
$$
             \ll \left(\frac{G S^2}{K}\right)^{1/2}
                        \left(\sum_{\mathcal J}|M_{r,t}(\chi)|^2\right)^{1/2}.
$$
代入 (3) 得 $\epsilon_1=\epsilon_2/2$。这一步舍弃了 $B_t$ 和 $M_{r,t}$ 之间的符号。不能用 (10) 或 (11) 本身推出 (3)。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_412.py`。[程序](check_412.py) 在 7 个素数模数和 3 个三角权长度上构造完整特征表。对 50,220 个带重数的一次命中位置，直接整除求和与 504 组特征重建的最大绝对差小于 $2\cdot10^{-12}$；9,744 行含非单位。把短权的共轭取反会使 332 组重建出错。另核对 183 组七次卷积和 32 个有理顶点。复数使用浮点数，整除与顶点使用精确运算。

[SecondPrimeCharacters.lean](SecondPrimeCharacters.lean) 的 8 条局部定理在锁定的 Lean 4.36.0 下通过，覆盖第二次命中的代回、非单位、指定类、实位移、奇特征配对代数、三角权总量、大值截断和指数。公理只含 `propext`、`Classical.choice`、`Quot.sound`。导数、逐位置谱界、特征大筛和误差合计须书面复核。(2)、(3) 尚未由复验得出。
