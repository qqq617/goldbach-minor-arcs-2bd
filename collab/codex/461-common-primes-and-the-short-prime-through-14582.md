# 重合素数的补全支集与短素数至 $.14582$

## 1. 原来的短素数和

取 [335 第 1 节](335-the-short-prime-through-13392.md) 的独立物理格，$A$ 逐个为充分大的偶数，$p,b$ 是不整除 $A$ 的真素数，右窗仍为
$$
   \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\qquad
   1\le e\le\lfloor A^{1/16}\rfloor,\quad(e,A)=1.
$$
用 $N,M,B,P$ 表示 $p,m,b,e$ 的尺度，$MN\asymp_{\log} A$。按 [456](456-the-short-prime-through-14284-at-the-upper-moduli.md) 用 $x,\pi,\eta$ 表示 $p,b,e$ 的代表指数，$q=\pi+\eta$。在本文及 [460](460-the-long-and-short-dual-bounds-on-the-same-spectrum.md) 所列的书面输入下，若
$$
 \boxed{\quad .14284\le x\le.14582,\qquad
        q\ge.529,\qquad 21x+.0001\le 1+4\pi+\eta ,\quad}             \tag{1}
$$
则对任意固定 $J>0$，$L=\log(2A)$，有
$$
   \sum_{p,m,b,e}\alpha_m\beta_b\lambda_e
       \left(\mathbf1_{be\mid A-pm}
               -\frac{\mathbf1_{(pm,be)=1}}{\varphi(be)}\right)
              \ll_J A L^{-J}.                                     \tag{2}
$$
$p$ 取子区间，允许以分部求和附加对数，$m$ 有固定次除数和对数包络，$b,e$ 各有固定次对数包络。端点及独立格的取得同 456。式 (1) 在 $\pi=.5,\ \eta=.0625$ 时包括 $x=.14582$，随 $\pi,\eta$ 变化时仍须检查最后一个不等式。

## 2. 两次平方至非零差值

设 $S=N^2,\ F=N/P,\ H=L^4 PB^2/M,\ T_0=L^{C_0}$，写
$$
 f=x-\eta,\qquad h=x+2\pi+\eta-1,\qquad
              a_0=3x+q-1,\qquad \theta=7/64.
$$
由 [460 式 (3)](460-the-long-and-short-dual-bounds-on-the-same-spectrum.md) 和 (1)，$PT_0/N,\ BP/M,\ H/S,\ N/H$ 均有固定幂节省。按 335 第 2 节第一次平方前加辅助素数 $a\asymp T_0$，完整周期的短素数方差只用 $ea\ll N A^{-.07}$，混合项和双中心用 $BP/M$。删相等真乘积、Poisson、按两色分组和第二次平方照 335 第 2–3 节。固定 $g\asymp G,\ 1\le G\ll F/T_0$，记
$$
   p_1-p_2=eag,\quad p_3-p_4=e'a'g,\quad
    s=p_1p_2,\quad t=p_3p_4,\quad u=p_1p_3,\quad r_0=p_2p_4,\qquad
                  k=a t h_1-a's h_2 .
$$
负的 $g$ 同理。两色保证 $(u,r_0)=1$。相对于 335 式 (5)，$k=0$ 的两类费用仍为 $L^{O(1)}B^2/(AT_0)$ 和 $\lesssim H/S$，第一项对数幂可独立于 $C_0$。

若 $k\ne0$ 且四枚左素数互异，则 [460 式 (2)、(5)](460-the-long-and-short-dual-bounds-on-the-same-spectrum.md) 已给出相对费用平方 $\lesssim A^{-1/30000}$。三种重合情形的补全零频均按 335 第 3 节的 Ramanujan 和估计，费用 $\lesssim H^2/B$，指数至多 $-.083$。下文专看 $k\ne0$ 且至少一枚共有的非零补全频率。

## 3. 让重合素数落到补全模数内

若 $p_1=p_3=p_*$，则 $p_*^2\mid u,\ p_*\mid k$。照 335 式 (6) 在 $k_1$ 上 Poisson。若只在 $p_2=p_4=p_*$ 重合，先对 $(r_0 k_1,u k_2)=1$ 的每项作互反
$$
 \mathrm e_{u k_2}(Ag k\overline{r_0 k_1})=
 \mathrm e_{r_0 k_1}(-Ag k\overline{u k_2})\,
        \mathrm e\!\left(\frac{Ag k}{r_0 u k_1 k_2}\right).
$$
在 $k_2$ 上 Poisson。这一实相位在 $k_i/B$ 与 $k/K$ 上的任意固定阶导数只损固定对数幂，因为 $|k|\asymp K\ll T_0 HS$、$G T_0\ll F$、$AFH/(SB^2)\asymp_{\log}1$。在共同光滑帽上作 Fourier 分离即可。若两边都重合则只取第一种安排。

这样两种补全都有
$$
        S(n,\pm j;c)=\sum_{z\bmod c}^{*}
                         \mathrm e_c(n\bar z\pm jz),\qquad
               p_*^2\mid c,\quad p_*\mid n .
$$
其中 $c=u k_2$ 或 $r_0 k_1$，$n$ 分别是 $Ag k\bar r_0$ 或 $-Ag k\bar u$。置 $\delta=c/p_*$。因 $p_*^2\mid c$，$\delta$ 被 $c$ 的每个素因子整除，$c\mid\delta^2$。平移 $z\mapsto z+\delta$ 置换单位，且
$$
        \overline{z+\delta}\equiv\bar z-\delta\bar z^2\bmod c .
$$
第一项变化为零模 $c$，故整个和等于自身乘 $\mathrm e_{p_*}(\pm j)$。非零和必有 $p_*\mid j$。这一条件在先固定 $s,t$ 后使用，和另一个补全变量无关。

## 4. 谱大筛上的两列

在 $|j|\asymp J_0$ 的非零频率中，留下的至多 $O(J_0/N)$ 个，若上端不足 $p_*$ 则为空。由 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)，第一列可取支于这些倍数的系数，二范数 $\lesssim\sqrt{J_0/N}$。这里无需 $j$ 与层互素。层仍为 $Q=r_0u=st$，两正交因子可交换，$(A,Q)=1$。按 [340 第 2 节](340-the-short-prime-and-the-upper-four-prime-range.md) 把另一列放在稀疏指标 $g|k|$ 上，只对 $A$ 作反演。长度均够用，因为 $J_0\lesssim S$、$GK\lesssim FHS\lesssim S^2$。

为说明合计，令 $D=T_0 HS/K\gtrsim 1$，核的费用至多固定小幂乘
$$
          A^\theta (F/G)^\theta (S/J_0)^\theta D^\theta .
$$
$J_0^{1/2}$ 吸收 $(S/J_0)^\theta$ 时仍留下 $N^{-1/2}$。恰共有一枚时每个 $g$ 有 $\lesssim N^3/G^2$ 个位置，另一列二范数至多
$$
                  \lesssim H\sqrt{(1+H/N)(1/H+1/D)} .
$$
这是 335 第 4 节的直线重数与短区间计数。因 $(T_0 HS)^{2\theta}\lesssim H$，$D^\theta$ 可吸收。两枚共有时每个 $g$ 有 $\lesssim S/G$ 个位置，另一列二范数 $\lesssim H^{3/2}/\sqrt D$。乘回 $B\sqrt S$，对 $g$ 合计再除以 $B^2S^2/G$。令 $\gamma=\log_A G$，两类的相对费用指数依次为
$$
 \begin{aligned}
   a_0+\theta-x+(h-x)/2+\theta(f-\gamma)-x/2&\le-.069,\\
   a_0+\theta+\gamma-2x+h/2+\theta(f-\gamma)-x/2&\le-.0677 .
 \end{aligned}                                                     \tag{3}
$$
先把任意小幂损失取在全部余量以内，再取 $C_0$ 支付零差值的对数精度，最后取完整周期的精度，恢复 (2)。

## 5. 余项

在 [457 式 (1)](457-covering-the-shortest-slot-through-14284.md) 的原真素数格，取最小左素数作 $p$，其余三枚乘积作 $m$。[418 式 (1)](418-direct-choices-and-divisor-windows-for-four-primes.md) 已保证 $q\ge.529$。保持 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 的格、指定标签、取整、次序、互素、穿格和重复项安排。删去满足 (1) 的格，得到书面等式
$$
      I(A)=2\mathcal H_4^{(461)}(A)+O(A L^{-1/2}).
$$
此时 $x>.14284$，若 $x\le.14582$ 则 $21x+.0001>1+4\pi+\eta$。未对任何已换成合数的右列应用 (2)。

[程序](check_461.py) 对 16 个有理顶点检查 (3) 及第 2 节的尺度，另核 2,378 次逆元平移、2,858 次互反和 2,000 个完整和。以分圆多项式精确约化，其中 487 个和非零，均满足所需的支集条件。[CommonPrimeCompletion.lean](CommonPrimeCompletion.lean) 核对平移、相位、互反、差值和 (3) 五条局部定理。式 (2) 的解析证明及上游输入尚未形式化。
