# 同时放大目标和外变量，在第二次平方前合计放大因子

## 1. 参数与所需二次矩

取 [419 式 (1)](419-the-sector-selected-by-the-two-right-primes.md) 的整个平衡盒，$A$ 逐个为充分大的偶数，$L=\log(2A)$。仍用原来的四枚真素数，$U=s W$，$m$ 为另外两枚的积，$l=b j_0,\ e=j_0p$。以下按 [418 第 4 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 已经分离的独立区间处理。记
$$
 \begin{gathered}
 .22999\le x\le y\le z\le .23001,\quad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad
                      0\le\gamma\le.0051,\\
 S\asymp s,\quad D\asymp W,\quad B\asymp l,\quad R\asymp p,\quad
 N=DS,\quad M\asymp m,\quad MN\asymp_{\log} A,\\
 (\log_A S,\log_A D,\log_A B,\log_A R)
        =(x,w,\pi+\gamma,\eta-\gamma)+o(1),\\
 F=N/B,\quad H=BR^2/M,\quad C=NR,\quad D_*=DR,\quad
 \mathcal D_0=MN^2/B=C^2/H,\\
 P=A^{.016},\quad Z=A^{.017},\quad B_1=P B,\quad M_1=P M,\quad
                       F_1=F/P,\quad H_1=P H .
 \end{gathered}                                                     \tag{1}
$$
$\asymp_{\log}$ 容许固定对数幂，$\lesssim$ 容许损失任意小的固定幂，只用于有幂余量的地方。令 $\mathcal A$ 是 $(P,2P]$ 内不整除 $A$ 的素数。短积标签 $\alpha_U$ 由两枚独立区间内不整除 $A$ 的素数给出，$\alpha_U\in\{0,1\}$。$p$ 为不整除 $A$ 的素数，$|\beta_p|\le1$。$l,m$ 可带联合权 $|\lambda_{l,m}|\le L^{C_0}\tau(lm)^{C_0}$，$(l,A)=1$，$p\nmid l$ 对原标签自动成立。目标为对任意固定 $J>0$ 一致地有
$$
 \boxed{\displaystyle
     \sum_{l,m,U,p}\lambda_{l,m}\alpha_U\beta_p
           \left(\mathbf1_{lp\mid A-mU}
               -\frac{\mathbf1_{(mU,lp)=1}}{\varphi(lp)}\right)
                         \ll_J A L^{-J}.}                           \tag{2}
$$

给出新的充分估计。对 $1\le G\ll F_1$ 的二进段（端部允许常数倍），取任意 $|\zeta_a|,|\lambda'_s|\le1$，$\psi_0$ 在整条实轴光滑紧支，各固定阶导数至多固定对数幂，令
$$
       b_n=\sum_{\substack{a\in\mathcal A,\ h\ne0\\a h=n}}
                       \zeta_a\,\psi_0(h/H).                        \tag{3}
$$
允许 $\psi_0$ 支于 $[-L^{C_2},L^{C_2}]$，$C_2$ 固定，$h$ 取整数。$w_1,w_2$ 为非负固定正紧区间光滑大权。$s$ 仍取上述素数，$\mathrm e_c(t)=\exp(2\pi i t/c)$。只须对某个固定 $\epsilon>0$ 证明
$$
 \boxed{\begin{aligned}
 \mathcal W_G={}&\sum_{g\asymp G}\sum_{(c,d)=1}w_1(c/C)w_2(d/D_*)
     \sum_{i\bmod g}
      \left|\sum_{\substack{s\equiv i\bmod g\\s\nmid c}}
         \lambda'_s\sum_{n\ne0} b_n
                 \mathrm e_c(A g n\overline{ds})\right|^2\\
 &\hspace{18mm}\ll \mathcal D_G A^{-\epsilon},\qquad
        \mathcal D_G=\frac{C D_* S^2}{G}.
 \end{aligned}}                                                     \tag{4}
$$
这里 $g,c,d$ 取正整数。与 [417 第 4 节](417-a-marked-prime-in-any-short-product.md) 比，差商上端为 $F_1$，频率长 $H_1$，但 (3) 的权不再是光滑帽。对角所需的指数变为
$$
       \log_A(F_1^2 H_1/S)
          =3(1-y-z-\pi-\gamma)+2(\pi+\eta)-1-x-.016+o(1)
          \le -.00090+o(1).                                        \tag{5}
$$
证明 (4) 须另估两枚不同放大素数的交叉项。这里证明 (4) 足以给出 (2)，不把 (3) 当成任意长度 $H_1$ 的光滑权。

## 2. 先把短导子的分量放到中心里

对正整数 $k$，单位类 $i\bmod k$，写
$$
 \begin{gathered}
 A_k(i)=\sum_{U\equiv i\bmod k}\alpha_U,\quad
 T_k(\chi)=\sum_{(U,k)=1}\alpha_U\overline{\chi(U)},\quad
 T(\chi)=\sum_U\alpha_U\overline{\chi(U)},\\
 \Gamma_k(i)=\frac1{\varphi(k)}
          \sum_{\substack{q\mid k\\q\le Z}}\sum_{\chi\bmod q}^{*}
                                \chi(i)T_k(\chi).
 \end{gathered}                                                     \tag{6}
$$
星号为本原特征，带模 1 的一份。$T(\chi)$ 是两枚素数和的乘积。由乘性大筛在两个槽分别平方求和再 Cauchy，$Z^2\ll S,D$ 给
$$
     \sum_{q\le Z}\sum_{\chi\bmod q}^{*}|T(\chi)|\ll N L^{O(1)} .
$$
对固定 $C_3,J$，还有
$$
   \sum_{1<q\le Z}\frac{\tau(q)^{C_3}}q
           \sum_{\chi\bmod q}^{*}|T(\chi)|\ll_{C_3,J} N L^{-J}.     \tag{7}
$$
在 $q>L^{C_4}$ 用 $\tau(q)^{C_3}/q\ll q^{-1/2}$，其余用 Siegel–Walfisz。删掉整除 $A$ 的素数仅动 $O(L)$ 项。对 $k\asymp B$ 或 $B_1$，有 $|T_k-T|\ll N(1/S+1/D)$，每个 $k$ 只有常数个相应的大素因子。故前两界可一致地用这个误差的绝对值补入 $T_k$，因为 $Z^2/S$ 有幂节省。于是 $|\Gamma_k(i)|\ll (N/k)L^{O(1)}$。

在 (2) 的原位置，$(m,l)>1$ 时括号为零。否则 $i_0=A\bar m\bmod l$ 唯一。在 $p$ 项中用 $\Gamma_l(i_0)/p$ 代替原中心对 $U$ 的和。模 1 项的改动只有
$\sum_{p\asymp R}|1/p-\mathbf1_{p\nmid m}/\varphi(p)|\ll L/R$ 乘 $O((N/B)L^{O(1)})$。对非主项按绝对值合计，使用
$$
       \sum_{l\asymp B,\ q\mid l}\tau(l)^{C_0}
             \ll (B/q)\tau(q)^{C_0} L^{O(1)}
$$
及 (7)，所以总改动 $\ll_J AL^{-J}$。这一步只在原位置支付一次，未在放大后的方差里要求小导子的幂节省。

## 3. 同时乘 $a$ 后放宽到整段模数

令 $w_0(k/B_1),\psi(m'/M_1)$ 为光滑非负大权，在全部 $k=a l,m'=a m$ 的原位置至少为 1。取固定正紧支撑，$\psi$ 为二阶 Gevrey。置
$$
 \begin{aligned}
 \mathscr B_{k,a}(m')&=\{i\bmod k:(i,k)=1,\quad m'i\equiv aA\bmod k\},\\
 T_{k,a,m',i}(p)&=\sum_{U\equiv i\bmod k}\alpha_U
                               \mathbf1_{kp\mid a A-m'U},\\
 \mathcal V&=\sum_{a\in\mathcal A}\sum_{k,m'\ge1}w_0(k/B_1)\psi(m'/M_1)
    \sum_{i\in\mathscr B_{k,a}(m')}
        \left|\sum_p\beta_p
                  \big(T_{k,a,m',i}(p)-\Gamma_k(i)/p\big)\right|^2 .
 \end{aligned}                                                     \tag{8}
$$
**$k$ 不再限于 $a$ 的倍数。** $p$ 不必与放宽后的 $k$ 互素，保留整条 $kp$ 同余。

固定 $a$。当 $k=a l,m'=a m$，$\mathscr B$ 为 $i_0$ 的全部单位提升，至多 $a$ 份。$a\nmid U$，故真项对这些提升的和等于原真项。还有
$$
              \sum_{i\mapsto i_0}\Gamma_{a l}(i)=\Gamma_l(i_0).
$$
确实，一个模 $a l$ 的特征在提升核上平凡当且仅当它的导子整除 $l$，此时等值相加正好约去 $\varphi(a l)/\varphi(l)$。且 $T_{a l}=T_l$。因此在原位置的内和按这些提升用 Cauchy，付至多 $2P$。对 $a$ 平均后只付 $2P/\#\mathcal A\ll L$。再用 $\sum|\lambda_{l,m}|^2\ll MB L^{O(1)}$，(2) 只须
$$
                     \mathcal V\ll_J\mathcal D_0 L^{-J}             \tag{9}
$$
对任意 $J$ 成立。此时 $a$ 已进入目标数，故有 [433 式 (10)](433-the-whole-translate-cycle-and-its-short-subsamples.md) 的整数倍频率，但不再有该处的 $a\mid r$ 约束。放宽代价要由整个 (9) 支付，不能逐个 $a$ 只求对数节省。

## 4. 相同标签和完整周期

固定 $a,k$，每一单位类 $i$ 的 $m'$ 在模 $k$ 的一类上，即使 $(k,aA)>1$ 也如此。令 $h_k=(k,aA)$。每个 $m'$ 上的标签数至多 $h_k$，且 $\sum_{k\asymp B_1}h_k\lesssim B_1$。

先取平方中 $p_1=p_2$ 的对角。按真行与中心各自平方。两次真命中时 $U_1-U_2=k z$ 且 $p_1\mid m' z$。$p_1\nmid aA$，故 $p_1\nmid m'$，又 $|z|\ll F_1<p_1$，得到 $U_1=U_2$。同一 $U$ 的所有真乘积可一起估。固定 $a,m',U$ 后 $a A-m'U\ne0$，$k,p_1,p_2$ 均在它的除数中。合计
$$
         \lesssim P M_1 N=\mathcal D_0 P^2/F .
$$
相等 $p$ 的中心平方至多 $\lesssim P M_1 B_1(N/B_1)^2/R=P\mathcal D_0/R$。这些都有固定幂节省。

以下设 $p_1=u\ne v=p_2$。每个 $U\equiv i\bmod k$ 已满足模 $k$ 的同余。沿 $m'=m_i+k j$，$p$ 的要求只使 $j$ 取一个模 $p$ 的类，因为 $p\nmid U$。这是对 $kp$ 的要求，$p\mid k$ 时也成立。于是以 $M_1\int\psi$ 乘各项在 $m'$ 上的完整均值，四项合并并对 $i$ 求和为
$$
        \frac{M_1\int\psi}{k u v}\,
                \sum_{i\bmod k}^* |A_k(i)-\Gamma_k(i)|^2 .          \tag{10}
$$
这里省去共同的 $\beta_u\overline{\beta_v}$ 和 $w_0$。真周期同一 $U$ 的部分在全部位置 $\lesssim P M_1 N$，与实际真乘积一同删去即可。

由单位群上的正交性，(10) 中平方和恰为
$\varphi(k)^{-1}\sum_{q\mid k,\ q>Z}\sum_\chi^*|T_k(\chi)|^2$。故
$$
     \sum_{k\asymp B_1}\sum_{i\bmod k}^* |A_k(i)-\Gamma_k(i)|^2
        \lesssim N^2/Z+N B_1+N^2/S^2.                              \tag{11}
$$
具体验算如下。在 $T_k$ 中对 $(U,k)=1$ 展开 $d\mid(k,U)$ 的容斥。每个 $k$ 先按除数个 $d$ 平方放大。非零项有 $(d,q)=1$，故 $d q\mid k$。$d=1$ 时对 $q$ 分倍段后用乘性大筛，$\sum_{q\mid k,\ k\asymp B_1}1/\varphi(k)\lesssim1/q$。$d>1$ 时 $d\gg S$，在 $U/d$ 上同理，导子上界为 $O(B_1/d)$，费用至多
$$
    \lesssim\sum_{d\gg S}d^{-1}
             \left((N/d)^2+(N/d)(B_1/d)\right)\lesssim N^2/S^2 .
$$
这里的 $q$ 只是 (6) 的导子。乘回 $P M_1/B_1$ 并合计 $u,v$，(10) 相对 $\mathcal D_0$ 至多
$$
              \lesssim P/Z+P^2/F+P/S^2 ,
$$
因此可付 $P$ 份完整周期。这是保留 $\Gamma$ 而不只保留模 1 项的原因。

## 5. 双中心和混合积的实际误差

双中心把两份 (6) 展开。对每对特征，$\chi_1\overline{\chi_2}$ 在模 $k$ 的单位群上由导子 $q_*\le Z^2$ 的特征诱导。出现标签须 $m'=h_k t,\ (t,k/h_k)=1$。在 $i$ 上求和，若 $q_*\nmid k/h_k$ 则为零。否则等于
$$
       \frac{\varphi(k)}{\varphi(k/h_k)}
              \chi_* (aA/h_k)\overline{\chi_*(t)} .
$$
在 $(t,k/h_k)=1$ 上容斥，按周期至多 $q_*$ 的有界列作光滑求和，减去完整均值的误差 $\lesssim h_k Z^2$。由第 2 节的绝对系数和，全部双中心误差至多
$$
          \lesssim P B_1 Z^2(N/B_1)^2
                         =\mathcal D_0 P Z^2/M_1 .
$$

混合积取 $u$ 为真，则 $i=U\bmod k$。实际的 $m'$ 只取类 $a A\overline U\bmod k u$。去掉周期后，忽略权和共轭，Poisson 给
$$
   \frac{\Gamma_k(U)}{v}\,\frac{M_1}{k u}
       \sum_{j\ne0}\widehat\psi\left(\frac{j M_1}{k u}\right)
           \mathrm e\left(\frac{a A j}{U k u}\right)
           \mathrm e_U(-a A j\overline{k u}) .                     \tag{12}
$$
这里、下节均用负号 Fourier 变换。截在 $|j|\ll L^{C_2}B_1 R/M_1$，由 [402 第 5 节](402-the-balanced-point-as-an-integer-sum.md) 的二阶 Gevrey 估计，取 $C_2$ 足够大使尾部合计 $O(A^{-10})$。保留的实相位和光滑权关于 $k/B_1$ 的总变差至多固定对数幂。

在 (6) 中把 $T_k(\chi)$ 展开为
$$
    T(\chi)+\sum_{d>1,\ d\mid k}\mu(d)
                          \sum_{d\mid U'}\alpha_{U'}\overline{\chi(U')}.
$$
在所有 $q\le Z$ 本原特征和所有 $d>1$ 上，修正系数的绝对和至多 $\lesssim Z^2 N$。为不付这个因子，可以直接把 $T_k$ 换成 $T$。二者在 $\Gamma_k$ 的误差至多 $\lesssim(N/B_1)Z^2/S$。在 (12) 频率上逐项取绝对值合计，故此误差相对 $\mathcal D_0$ 至多
$$
           \lesssim (P Z^2/S)\,(B_1 R/M_1)\ll A^{-.07}.
$$
以下只用 $T$。展开 $k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)$。固定 $a,U,u,v,q,\chi,d,j$，$k$ 取 $[d,q]$ 的倍数，仍有 $(k,U)=1$。非空时步长与 $U$ 互素，且 $B_1\ll U$。因 $(a A u,U)=1$，补全 $k$ 用 Weil 界，费用 $\lesssim\sqrt N(j,U)^{1/2}$。实因子用上述总变差，$d$ 权绝对和 $\lesssim1$。$T$ 的系数只花第 2 节所给的 $N L^{O(1)}$。在频率上用 $\sum_{1\le j\le J_0}(j,U)^{1/2}\lesssim J_0$，故余下两种混合积相对 $\mathcal D_0$ 的误差至多
$$
     \lesssim\frac{P N^2 R^2}{\mathcal D_0}
          \frac{M_1}{B_1^2 R^2}\frac{B_1 R}{M_1}\sqrt N
             =\frac{P R\sqrt N}{M_1}\ll A^{-.12} .                  \tag{13}
$$

## 6. 真项和合并频率

在剩余真乘积减周期中只取 $U_1=c_0>U_2=d_0 s$，另一半交换副本后共轭。设
$$
      c_0-d_0s=k g,\qquad c=c_0 v,\quad d=d_0 u,\quad 1\le g\ll F_1 .
$$
因 $(k,U_1 U_2)=1$，若左积有公素因子则整除 $g$，但该素因子至少为 $A^{.22999+o(1)}$。故 $(c,ds)=1$。反过来左积互素与差式已保证 $(k,U_1 U_2)=1$。这里 $k$ 可含 $u,v$。按 [417 第 4 节](417-a-marked-prime-in-any-short-product.md)，令 $i_*= \overline{ds}\bmod c$，一个模 $k u v$ 的代表为
$$
         m'_0=a A(1+k g u i_*)/c_0 .
$$
这是整数，且 $m'_0 c_0-a A$ 为 $ku$ 的倍数，
$m'_0 d_0s-a A=a A k g(d s i_*-1)/c_0$ 为 $kv$ 的倍数。两同余相容且解唯一。由 Poisson，除权外的非零频率部分为
$$
  \frac{M_1}{k u v}\!
       \sum_{h\ne0}\widehat\psi\left(\frac{h M_1}{k u v}\right)
         \mathrm e\left(\frac{a A h}{c_0 k u v}\right)
         \mathrm e_c(A g a h\overline{ds}) .                        \tag{14}
$$
频率 $|h|\ll H L^{C_2}$ 后可截断。关键在于 $M_1$ 与 $B_1$ 同倍增长，且 $k$ 遍历整段，故 **$a$ 只剩在 (14) 的两个相位里**。

令 $g\asymp G$。在 $a/P,h/H$ 的归一化矩形作光滑 Fourier 分离，用整条实轴的 $h$ 帽，保留 $h\ne0$。实相位的尺度为 $P A H/(N B_1 R^2)=A/(MN)\ll L^{O(1)}$。$\widehat\psi$ 及 $w_0$ 支撑内的 $k/B_1$ 导数同样只花固定对数幂。分离后的权除保留的 $\mathrm e_c$ 外，在 $s$ 上只通过单调变量 $k/B_1=(c_0-d_0s)/(gB_1)$ 变化，系数总变差仅为对数幂。各固定阶模式衰减可按所需精度选取，可先截于足够小幂，保证余下帽的有限阶导数损失小于 (4) 的幂余量。等价地，保留全部模式时按所用有限阶半范数把 $\psi_0$ 和对应系数反向缩放，使半范数有界，傅里叶系数的衰减次序再提高。$k$ 为整数只须
$$
                 s\equiv c_0\overline{d_0}\pmod g .
$$
$d_0$ 为比 $g$ 大的素数。对 $s$ 分部求和后的可变区间最大值，按 [409 第 6 节](409-lifting-the-common-residue-before-the-square.md) 分为二分树各层节点。这里若逐节点使用 (4) 不可多付节点个数。固定一层，给各节点独立的随机正负号，乘入 $\lambda'_s$；对 (4) 取期望恰好留下同一节点的平方之和。故一层只付一次 (4)。

对 $g,c_0,d_0,u,v$ 作 Cauchy，先把指定类放大到所有类的平方和，再将 $c,d$ 的分解丢掉。去掉外标签时每个 $c,d$ 有除数级个分解，所需光滑大权如 (4)。在外面已提出 $M_1/(B_1 R^2)=1/H$，其余归一化光滑权按上段处理。因此 (14) 的总费用至多
$$
       \lesssim H^{-1}(G C D_*\,\mathcal W_G)^{1/2},\qquad
                  H^{-1}(G C D_*\,\mathcal D_G)^{1/2}
                        = C^2/H=\mathcal D_0 .
$$
于是 (4) 推出 (9) 和 (2)。若把 $a$ 当作另一个外标签作 Cauchy，(5) 的改进会丢掉。

## 7. 复验范围

[SimultaneousDilation.lean](SimultaneousDilation.lean) 的九条局部定理核对整除等价、提升倍率、均值相消、真行代表、相位拆分、步进周期以及尺度和线性余量。[check_434.py](check_434.py) 用
$\sum_{d\mid(q,i-U)}\mu(q/d)\varphi(d)$ 逐项计算本原特征核，核对 2980 个提升（其中 715 个 $a\mid l$）、4140 个带中心的真行、1432 个完整周期（其中 346 个非单位目标、556 个 $u v$ 与 $k$ 有公因子）和 4920 个有理相位。二者均不验证大筛、Weil、Siegel–Walfisz、Poisson 或谱估计。
