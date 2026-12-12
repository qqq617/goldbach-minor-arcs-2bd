# 两份右因子分别进入谱层和差值

## 1. 带加性相位的界

采用 [317](317-the-paired-column.md) 的谱归一化、符号、光滑条件及任意小幂记号 $\lesssim$。此处给辅助素数 $a$ 明确的幂次，第二次补全后令一份右因子 $e_2$ 整除 Kloosterman 模数，另一份与左素数相乘作内列。以下为书面论证。

设 $A$ 是大整数，$\theta=7/64$。固定素数 $a$、$a_0\in\{1,a\}$ 及整数 $e_2\asymp R$，$(a e_2,A)=1$。写
$$
 B=A^{y},\quad R=A^\rho,\quad S=B R=A^\sigma,\quad
 H=A^h,\quad \mathcal R=S/H=A^r,\quad
 F=A^f,\quad a\asymp A^\alpha,\quad \gamma=f-\alpha.
$$
允许下列范围在应用时有一致 $o(1)$ 扰动，端点余量在应用处另留。
$$
 \begin{gathered}
 .148\le y\le .159,\quad .055\le\rho\le .0625,\quad
 .209\le \sigma\le .221,\quad .136\le h\le .167,\quad
 .048\le r\le .085,\\
 .012\le\alpha\le .036,\qquad .006\le\gamma\le .032,\qquad
 \max(\alpha,\gamma)\le \lambda-.001,\qquad f\le .051 .                \tag{1}
 \end{gathered}
$$
$u,u',e_2$ 为平方自由数，都是一枚素数，或都是两枚素数之积。每个素因子均 $\ge A^\lambda$，前一情形 $\lambda=\rho$，后一情形 $\lambda=.0305$。对位置
$$
 s=p u,\quad t=p'u',\quad p,p'\asymp B\ \text{为素数},\quad
 u,u'\asymp R,\quad (st,Ae_2)=1,\quad
 1\le g\asymp G\lesssim F/a,\quad (g,a)=1,\quad ag\mid p-p'
$$
允许取任意子集。$u,u'$ 可有序标记，重数至多固定常数。特别注意同余只作用于 $p,p'$。令
$$
 Q=a_0 e_2 s t,\qquad B_*=A g,\quad (B_*,Q)=1,\quad
 K_0=C_0 H S,\quad D=K_0/K,\quad 1/2\le K\le K_0,\quad
                     1/2\le J\lesssim a S .
$$
$C_0$ 为足够大的定常数。定义
$$
 \begin{split}
 b_k&=\chi(k/K)\!\sum_{\substack{h_1,h_2\ne0\\h_1 t-h_2 s=\pm k}}
             \psi_1(h_1/H)\psi_2(h_2/H),\qquad
 a_j=W(j/J){\rm e}_a(\pm j\overline{p e_2}),\\
 \mathcal K&=\sum_{j,k\ge1} a_j b_k
      \sum_{\substack{a_0 e_2\mid c\\(c,st)=1}}
       \frac{S(B_* k\overline{st},\pm j;c)}{\sqrt{st}\,c}
        \Phi\!\left(\frac{4\pi\sqrt{B_* k j}}{\sqrt{st}\,c}\right).
 \end{split}
$$
符号各自固定，$\Phi$ 的支撑尺度为 $(aGJ/(F D a S))^{1/2}$，容许固定对数幂。位置依赖限于已列的相位、光滑权及集合，按 [287 第 2、4 节](287-the-spectral-bound-for-the-balanced-difference.md) 可分离。记
$$
 \begin{split}
 T_0&=\alpha+h-\rho,\quad Z_1=\alpha+r-2\lambda,\qquad
 \mathcal I(X)=X+\gamma+\theta(T_0-X-3\gamma)_+,\\
 E_*&=\max\left\{\alpha,\ 3\alpha-\rho,\,
    \mathcal I(2\alpha+r-h),\ \mathcal I(3\alpha+r-y),\
    Z_1+\theta(T_0-Z_1)_+,\right.\\
 &\hspace{36mm}\left.
 T_0-2\rho+(h-y)_+,\ T_0+h-\rho+2(f-y)\right\}.
 \end{split}                                                         \tag{2}
$$
则
$$
 \boxed{\displaystyle
 \sum_{p,p',u,u',g}|\mathcal K|
   \lesssim\frac{S^2}{a}\sqrt{a S}\ H
   \left(\frac{F}{aG}\right)^\theta
   \left(1+\frac{\sqrt{A F/a}}{R S^2}\right)^{1/2}
          A^{E_*/2}.}                                               \tag{3}
$$

## 2. 逐位置谱界

$Q$ 的尖点取 $\infty,1/(a_0 e_2)$，用正合因子 $st$。由 [Pascadi 引理 B、D、G、H 及命题 E](https://arxiv.org/html/2404.04239#S3) 按 317 第 2 节，谱变换的费用至多 $\lesssim(F D a S/(aGJ))^\theta$，谱高可截到任意小幂。记 $R_\pi(n)$ 为谱系数。用
$$
 R_\pi(B_* k)=\sum_{v\mid (B_*,k)}
       \mu(v)\lambda_\pi(B_*/v) R_\pi(k/v).
$$
在 Maaß 项中按 $j=b j_1,\ b\mid Q^\infty,\ (j_1,Q)=1$ 分组，置 $J_1=J/b$。逐层 $b,v$ 只有 $A^{o(1)}$ 种。第一平方和在 $st$ 算子后的尖点，用引理 G 估 $b B_*/v$ 处单指标，花
$\lesssim 1+b\sqrt{A F/a}/(R S^2)$，这里用 $(b B_*/v,Q)\le b$。第二平方和归一为
$$
 E=\frac1{J_1 H^2}\sum_\pi
     \left|\sum_{(j_1,Q)=1} a_{b j_1}\lambda_\pi(j_1)
                        \sum_n b_{vn}R_\pi(n)\right|^2 .             \tag{4}
$$
故第一平方和可除以 $b$。因 $J(aS/J)^{2\theta}\lesssim aS$，只须控制 $D^{2\theta} E$ 的位置平均。任一位置组若有 $\lesssim(S^2/a)\omega$ 个位置，其逐位置上界在 (2) 中可乘 $\omega^2$，因为两个平方和都只计这组位置。连续和全纯谱用 $|\lambda_\pi(B_*/v)|\lesssim1$，$J,K\lesssim Q$，分别对两列用一般大筛即可。下面的差值重数计算中去掉谱长度项就是所需界。

设
$$
 M_0=1+H(s,t)/S,\qquad Y_0=K/v,\quad \beta=D v .
$$
固定 $k$ 的表示至多 $O(M_0)$，因第一坐标的步长是 $s/(s,t)$。给定 $h_1$ 后 $h_2$ 在长 $O(K/S)$ 的区间内，且在模 $v$ 的一个类，因为 $(s,v)=1$。故 $\sum_n|b_{vn}|^2\lesssim M_0 H(1+H/\beta)$。用 317 式 (5)，即对长为 $T$ 的任一第二列 $c_n$ 可用
$$
             (1+J_1 T/Q)\|c\|_2^2/H^2                                \tag{5}
$$
控制 (4)，允许系数在任一正合因子算子后的尖点。若 $Y_0\le S$，$J_1 S/Q\lesssim a/R\lesssim1$，费用 $D^{2\theta} E\lesssim M_0(HS)^{2\theta}/H\lesssim M_0$。其余 $\beta\lesssim H$，所以
$$
             E\lesssim M_0\left(\frac1\beta+
                            \frac{a H}{R\beta^2}\right).             \tag{6}
$$
有 $T_0>0$，故所有块统一有 $D^{2\theta}E\lesssim M_0 A^{T_0}$。

若 $p=p'$，固定 $d=(u,u')$ 的倍幅 $d\asymp D_1$，按 $d$ 的倍数计 $u,u'$，位置数至多 $\lesssim G B R^2/D_1$。$\omega\lesssim F/(B D_1)$，$M_0\lesssim H D_1/R$，归入 (2) 最后一项。这也覆盖 $s=t$ 的非零差值。若 $p\ne p'$，每对 $(p,p')$ 有至多 $A^{o(1)}$ 个 $g$，$p'\equiv p\bmod a$ 给位置数 $\lesssim S^2/a$。其中 $u=u'$ 时再省 $R$，$M_0\lesssim1+H/B$，给 (2) 倒数第二项。

## 3. 只共用一枚小素数时的降层

余下 $p\ne p', u\ne u'$，写 $d=(u,u')$。$d=1$ 或两枚中共有一枚，后一情形 $A^\lambda\le d\lesssim R/A^\lambda$。设
$$
   s'=s/d,\quad t'=t/d,\quad S'=S/d,\quad
   Q'=Q/d=L_1 s't',\quad L_1=a_0 e_2 d,\quad \mathcal R'=S'/H.
$$
有 $(s',t')=(s't',L_1)=1$，$H\ll S' A^{-.01}$，$M_0\ll1$。由于 $(v,d)=1$，(4) 的第二列只含 $R_\pi(d n')$。它的权为 $h_1 t'-h_2s'=\pm v n'$ 的差值权，原 $k/K$ 改成 $v n'/(K/d)$。

在 (4) 中可以用 $Q'$ 的完整尖点谱、$R_\pi(n')$ 给出上界，保留原 $j_1$ 的互素限制。$d=1$ 无须证明。$d>1$ 时考虑
$$
          \mathscr U_d f(z)=d^{-1/2}\sum_{j=0}^{d-1} f((z+j)/d).
$$
用双曲面积的未平均范数。$f(z/d)$ 的不变群为 $\Gamma_0(Q')\cap\Gamma^0(d)$，其中 $\Gamma^0(d)$ 限右上角为 $d$ 的倍数。这是共轭换元，范数保持。因 $d\mid Q'$，上述子群在 $\Gamma_0(Q')$ 中左陪集的代表为平移 $T^j$。确实对矩阵第一行 $(a',b')$，$a'$ 模 $d$ 为单位，右乘 $T^{-j}$ 取 $j\equiv b'\bar a'\bmod d$ 即可。故 $\mathscr U_d$ 为归一化的迹，逐点 Cauchy 再积分得范数至多 1。它保持尖点性，交换 Laplace 算子及所有层外 Hecke 算子，后者也可由 $d$ 与层外指标互素及系数公式核对。对 $\sqrt y K_{it}(2\pi |n|y)$ 展开，变换后第 $n'$ 个系数为原来第 $d n'$ 个。固定谱参数及层外本征值，在对应空间中对线性泛函用伴随的范数界，得到所述谱平方和上界。此处无需连续谱的降层。

## 4. 对差值作一次变换

仅余 $\beta\lesssim H$。在 $Q'$ 处补两条轴，每条至多 $O(H/\beta)$ 项，因 $(v,s't')=1$。由 (5) 以 $Q'$ 代 $Q$ 得轴的费用
$\lesssim(1+a H/(R\beta))/(H\beta)$，乘 $D^{2\theta}$ 仍 $\lesssim1$。以下取
$$
           M_*=\frac{Q's'}{Y_0/d}\asymp L_1 S'\mathcal R'\beta .
$$
参考 [283 式 (1)–(7)](283-voronoi-on-the-difference-of-two-frequencies.md) 及 317 第 4 节，对 $h_1$ 在模 $s'$ 的类上 Poisson，模式记为 $r'$，$|r'|\lesssim \mathcal R'$。设 $\delta=(r',s')$，包括 $r'=0$ 时 $\delta=s'$。分母 $s'/\delta$ 是 $Q'$ 的正合因子，变换长度为 $M_*/\delta$，前因子为
$H\sqrt{L_1 S'\delta}/M_*$。因另一因子 $L_1 t'\delta$，对偶相位为
$$
      {\rm e}_{s'/\delta}
          \left(\pm m\overline{L_1\delta v(r'/\delta)}\right)
$$
（模 1 取 1）。在变换后先用正合因子算子的酉性，再用 (5)。零模式无加性扭转，用 (5) 以及 $2\theta<1$，合计的费用至多
$$
        \lesssim\frac1{\mathcal R'\beta}
                   +\frac{J}{(S')^2}\lesssim 1/\beta+ A^{\alpha+2\log_A d-\sigma}.
$$
最后一项乘 $H^{2\theta}$ 仍有固定余量。

在非零模式中 $r'/\delta$ 的逆元互异到有界重数，因为 $\mathcal R'/\delta\ll S'/\delta$。对 $m\asymp T\lesssim M_*/\delta$ 写 $\zeta=\delta T/M_*$，光滑权含的变换损失至多 $\lesssim\zeta^{-\theta}$。先在 $r'/\mathcal R',m/T$ 和归一化原列上作 Fourier 分离。第二列加性和平方范数至多 $\lesssim(T+S'/\delta)\mathcal R'/\delta$。代入 (5) 及前因子，得到
$$
         \lesssim \frac{\zeta^{-2\theta}}{\delta\beta}
              \left(\zeta+\frac{S'}{M_*}\right)
                            \left(1+\frac{J T}{Q'}\right).            \tag{7}
$$
$T\le S'/\delta$ 时 $J T/Q'\lesssim a/R\lesssim1$，用 $T\gg1$，费用至多 $\lesssim (S')^{2\theta}/[\beta(L_1\mathcal R'\beta)^{1-2\theta}]$。这里 $L_1\mathcal R'\asymp a_0 R\mathcal R$，故由 (1) 甚至有固定幂节省。

$T>S'/\delta$ 时 (7) 至多
$$
                  \lesssim 1/\beta+a\mathcal R/\delta^2.              \tag{8}
$$
若 $d>1$，位置个数再省 $A^\lambda$，故把 (8) 与 (6) 取小，乘 $D^{2\theta}$ 和 $\omega^2$ 后只需 (2) 的 $Z_1+\theta(T_0-Z_1)_+$。确切地，$\min(A^x,A^{T_0}/D^2)D^{2\theta}\le A^{x+\theta(T_0-x)_+}$，取 $x=\alpha+r$ 再减 $2\lambda$ 即可。位置计数用 $\sum_{d\ge A^\lambda}(R/d)^2\ll R^2 A^{-\lambda}$。$d=1,\ \delta>1$ 时 $\delta\ge A^\lambda$，直接用 $x=Z_1$。这些取小在原平方和上处理，见第 6 节。

## 5. 层内指标随位置改变

剩下 $d=\delta=1,\ T>S$。此时 $Q'=Q$，$M_*\asymp a_0 e_2 S\mathcal R\beta$。要估计的平方和为
$$
 \frac1{J_1 T\mathcal R}\sum_\pi
   \left|\sum_{(j_1,Q)=1}a_{b j_1}\lambda_\pi(j_1)
      \sum_m G_1(m/T) C_s(m) R_\pi(m)\right|^2,
 \qquad C_s(m)=\sum_{0<|r'|\lesssim\mathcal R}^{(r',s)=1}
        w_{r'}{\rm e}_s(\pm m\overline{a_0 e_2 v r'}).
$$
乘 $\lesssim\zeta^{1-2\theta}/\beta$ 即为 (4) 的相应费用。权按 287 分离后，对固定 $s,e_2,v$ 共用。**即使 $b$ 含 $t$ 的素因子也做层平均。**

按 287 式 (7)，层外乘法把系数换为
$\sum_{l\mid(j_1,m)}R_\pi(j_1m/l^2)$。$l\ge\sqrt{J_1 T/Q}$ 的部分合并，系数二范数平方 $\lesssim J_1 T\mathcal R$，由 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 前的系数计算和 $T>S$ 的正交界即得。输出指标 $\lesssim Q$，故逐位置代价在 (4) 内至多 $\lesssim1/\beta$。

其余逐 $l$ 写 $j_1=l j_2,m=l m_2$，保留 $(l,Q)=1$。对 $(j_2,Q)=1$ 在**已展开的线性式中**按 $i\mid Q,\ i\mid j_2$ 容斥，写 $j_2=i j_3$。谱系数为 $R_\pi(i j_3 m_2)$。为避免在层内素数上用乘性，注意这里的新指标仍含 $i$。因此以下在系数上限定 $i\mid j_2$，保持原指标 $j_2 m_2$。

固定 $s,e_2,v,l$。设 $t_0$ 是 $t$ 中整除 $b i$ 的素因子之积。$t$ 平方自由，所以 $t_0\mid b i$。按 $t_0$ 的倍幅 $T_0'$ 及其具体值分组，至多 $O(T_0')$ 种。固定这个值以后 $b,i$ 的所有素因子都在 $a_0 e_2 s t_0$ 上，故只有 $A^{o(1)}$ 种选择。对每个 $t$，$p',u'$ 的分解有界，$g$ 是非零 $p-p'$ 的除数，也至多 $A^{o(1)}$ 种。用正性把 $t/t_0$ 扩大到全倍区间，特别可去掉 $p'\equiv p\bmod a$、$(l,t)=1$ 等位置限制。$l$ 仍与 $s$ 互素。归一化线性式外有 $1/l$。对里面用 [327 式 (7)](327-switching-only-the-inverse-twist.md)，取其中的
$$
 \begin{gathered}
 q_0=a_0e_2 s t_0,\quad W\asymp S/T_0',\quad X=J_1/l,\qquad
 Y=T/l>\sqrt{TQ/J_1}\gtrsim S,\qquad L_0=XY/(q_0 W),\\
 P_*=p,\quad v_{\text{该文}}=u,\qquad R_{\text{该文}}=\mathcal R .
 \end{gathered}
$$
这里 $Q\gtrsim J S$ 来自 $a\ll R$，且 $\mathcal R\ll B$。相位的模数为 $a$，分子乘 $b l$，逆元扭转的分子乘 $l$。$t/t_0$ 变动时原光滑权的依赖已由分离的共同模式处理。$W$ 有可能只在常数尺度。

具体地，以 $W$ 除 327 式 (7)，用 $t_0\le b i$，得到
$$
 \begin{split}
  \frac1i&\lesssim1,\qquad
  \frac{L_0\mathcal R}{W i}
       \lesssim\frac{a\,\mathcal R^2\beta}{S},\qquad
  \frac{L_0}{p i}\lesssim\frac{a\,\mathcal R\beta}{B},\\
  \frac{L_0 S(X+W)}{W i Y}
       &\lesssim\frac{a^2}{R},\qquad
  \frac{L_0 a^2 u}{X}
       \lesssim\frac{a^2\mathcal R\beta}{B}.
 \end{split}                                                         \tag{9}
$$
第一行用 $L_0\lesssim a\mathcal R\beta/(b l^2)$ 和 $T_0'\ll b i$。第二行第一项用 $L_0/Y=X/(q_0 W)$，故 $S X(X+W)/(Q W i)\lesssim a^2/R$。最后一项用 $L_0/X=Y/(q_0 W)$。恢复 $W$ 并合计 $t_0$，位置规模至多 $\lesssim S$，合计 $s$ 至多 $\lesssim S^2$。与 $S^2/a$ 相比损 $a$ 已计入下式，$l$ 在二范数中按调和和合计。乘回 $\zeta^{1-2\theta}/\beta$，故对每个固定 $v$，(4) 的这部分合计除以 $S^2/a$ 至多
$$
    \lesssim \frac a\beta+\frac{a^3}{R\beta}
                  +\frac{a^2\mathcal R}H+\frac{a^3\mathcal R}{B}.      \tag{10}
$$
这里的 $\mathcal R^2/S=\mathcal R/H$。所有大层内指标都已在 (9) 支付，未将 $b$ 当成与 $t$ 无关的固定数。

## 6. 与原列界取小

每个实际位置只有 $A^{o(1)}$ 个 $b,v$。逐位置估计的轴、零模式、短块、大公除数和 (8) 中不作层平均的项按此计数。凡需 (6) 取小者，对相应位置组的**原**平方和先作合计，再用
$\min(L,\sum_j U_j)\le\sum_j\min(L,U_j)$。因此无需给变换后的单块假设 (6)。在 (10) 中按 $v\asymp V$ 分组，由 $v\mid A g$ 至多有 $\lesssim\min(G,V)$ 个 $v$（先选 $(A,v)$）。前两项合计 $\lesssim(a+a^3/R)/D$，乘 $D^{2\theta}$ 后归入 (2) 的前两项。

后两项分别记为 $A^{X_0}$，$X_0=2\alpha+r-h$ 或 $3\alpha+r-y$。同一组在 (6) 下不乘 $\min(G,V)$。除去已足够的 $1/\beta$，所需上界为
$$
 D^{2\theta}\min\left\{
        \frac{A^{T_0}}{D^2 V^2},\,A^{X_0}\min(A^\gamma,V)\right\}
             \lesssim A^{\mathcal I(X_0)} .                          \tag{11}
$$
若 $T_0-X_0\ge3\gamma$，以 $\theta,1-\theta$ 插值，$D$ 消去，用
$V^{-2\theta}\min(A^\gamma,V)^{1-\theta}\le A^{(1-3\theta)\gamma}$。
若 $T_0-X_0<3\gamma$，用 $1/3,2/3$ 插值，$D^{2\theta-2/3}\lesssim1$ 且 $\min(A^\gamma,V)\le V$，得 $A^{(T_0+2X_0)/3}\le A^{X_0+\gamma}$。由 (2)，(11) 给出所需估计。合计 2–5 节及所有二进块，得到 (3)。

## 7. 局部核验

运行 `python -B -X utf8 collab/codex/check_328.py`。[程序](check_328.py) 检查了 36,864 组倍数分配、254,511 组层内指标容斥、8,012 组迹算子的陪集分解和 60,000 组有理插值。[CrossedRightFactor.lean](CrossedRightFactor.lean) 的 11 条局部引理在锁定版本下编译通过，无警告，依赖公理均为标准三项的子集。内容包括 327 式 (7) 中倍数的费用及本篇的部分矩阵、长度和插值关系，不包括谱恒等式及无穷估计 (3)。
