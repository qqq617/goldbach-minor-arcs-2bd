# 短素数的两份辅助因子可以不同

## 1. 固定商以后所需的谱估计

沿用 [314 第 2 节](314-short-variance.md) 的谱系数、大筛和任意小幂的约定，$\theta=7/64$，$L=\log(2A)$。本篇使用 [327 式 (1)](327-switching-only-the-inverse-twist.md)。$\lesssim$ 允许任意预定的 $A^\epsilon$ 损失，多次使用时先缩小各自的 $\epsilon$。固定次的 $L$ 幂在本篇无害。下一篇的零差值则必须单算对数幂。

$Q$ 表示谱层，$q$ 表示原模数的指数。取
$$
 .1336\le x\le .136,\qquad .555\le q=\pi+\eta\le.5625,\qquad
           \pi\le.5,\quad \eta\le.0625 .
$$
设 $N=A^x,\ S=N^2,\ F=A^{x-\eta},\ H=A^{x+\pi+q-1},\ R=S/H$。各尺度允许固定次对数扰动，指数不等式有严格余量时也允许一致 $o(1)$ 扰动。在代表点有
$$
  A^{.1811}\le H\le A^{.1985},\quad
  A^{.0711}\le R\le A^{.0885},\quad
  R/N\le A^{-.0475},\quad
  R^2/S=(R/N)^2 .                                                  \tag{1}
$$

固定 $1\le g\asymp G\ll F$ 和至多为固定对数幂的两枚素数 $a,a'$。取 $s,t\asymp S$，各为两枚不同素数之积，素因子均 $\asymp N$，$(s,t)=(Ag,st)=1$。设 $ru=st,\ r,u\asymp S,\ (r,u)=1$，可随位置改变。令
$$
  K_0=C_0\max(a,a')HS,\quad 1/2\le K\le K_0,\quad D=K_0/K,\quad
      1/2\le J\ll_{\log} S,
$$
其中 $a,a'$ 在相同倍区间，$C_0$ 是足够大的常数。令 $\iota=\pm1$，对 $k\ge1$ 写
$$
 b_k=\chi(k/K)
       \sum_{\substack{a t h_1-a' s h_2=\iota k\\ h_1 h_2\ne0}}
                          \psi_1(h_1/H)\psi_2(h_2/H).
$$
定义两尖点和
$$
 \begin{split}
 \mathcal K_{s,t}={}&\sum_{j,k\ge1}W(j/J)b_k
    \sum_{\substack{u\mid c\\(c,r)=1}}
       \frac{S(Ag k\bar r,\pm j;c)}{\sqrt r\,c}
         \Phi\left(\frac{4\pi\sqrt{Ag k j}}{\sqrt r\,c}\right),\\
 X_0\asymp_{\log}{}&\left(\frac GF\,\frac1D\,\frac JS\right)^{1/2}.
 \end{split}
$$
$W,\chi$ 支于正紧区间，$\psi_i$ 可在零点非零，均取固定紧支光滑权。$\Phi$ 支于自变量 $\asymp X_0$，归一化光滑性、截断尾和各位置的权同 [317 第 1–2 节](317-the-paired-column.md)。依赖位置的光滑权按共同的归一化坐标作 Fourier 分离，费用须只为任意小幂。

设 $\mathscr P$ 为任一组这样的有序对，每一坐标的投影各有 $\lesssim S/G$ 个元素。固定 $s,t$ 的附加标签数至多为除数幂。则
$$
 \boxed{\displaystyle
       \sum_{\mathscr P}|\mathcal K_{s,t}|
       \lesssim \frac{S^2}{G^2}\sqrt S\, H
        \left(\frac FG\right)^\theta
              \sqrt{G\left(1+\frac{\sqrt{AG}}{S^2}\right)} .}         \tag{2}
$$
只在对偶谱平方和一侧把 $t$ 补到全长。代价 $\sqrt G$ 已写在 (2) 中。$g$ **先固定**，不对随 $t$ 变化的 $g$ 使用 (2)。

## 2. 分离固定指标

若 $a=a'$，把 $a$ 乘入 $Ag$，$k$ 除以 $a$，空块略去，归一化的 $D$ 不变。以下以 $B_*=Ag$ 或 $Aga$ 记固定指标，$a=a'$ 时在差式中改用 $a=a'=1$。于是 $(at,a's)=1$。因 $H\ll S$ 有固定幂余量，固定 $k$ 后 $h_1$ 的类给出有界重数。固定 $h_1$ 再数 $h_2$，得到
$$
     \|b\|_2^2\lesssim H^2(1/H+1/D),\qquad K_0^{2\theta}/H\lesssim 1 .
                                                                    \tag{3}
$$

按 [Pascadi 引理 B、命题 E、引理 G、H](https://arxiv.org/html/2404.04239#S3) 用层 $Q=st$ 的 $\infty,1/u$。Bessel 费用至多 $\lesssim(FDS/(GJ))^\theta$。用 314 及 317 的截断，高谱部分先由任意高次的变换衰减去掉。对 $R_\omega(B_* k)$ 用层外 Hecke 反演
$$
 R_\omega(B_*k)=\sum_{v\mid(B_*,k)}
           \mu(v)\lambda_\omega(B_*/v)R_\omega(k/v).
$$
连续谱及全纯谱用层外本征值界 $\lesssim1$、两列各自的大筛及 (3)，因 $J,K\lesssim Q$，已足够。对 Maaß 谱取 $j=bj_1,\ b\mid Q^\infty,\ (j_1,Q)=1$。按 317 第 2 节和 [296 式 (5)–(6)](296-short-dual-column.md)，固定 $b,v$，用 Cauchy 后第一列是 $R_{\omega|W_r}(b B_*/v)$，由引理 G 其平方和
$$
                  \lesssim b\left(1+\sqrt{AG}/S^2\right).
$$
第二列取 $J_1=J/b$，所需平方和为
$$
 E_{s,t}=\frac1{J_1 H^2}\sum_\omega
   \left|\sum_{(j_1,Q)=1}W(j_1/J_1)\lambda_\omega(j_1)
                  \sum_{n\ge1} b_{vn}R_\omega(n)\right|^2.           \tag{4}
$$
外面的 $b$ 与 $J_1/J$ 抵消。每位置的 $b$ 个数为任意小幂。将 $J_1$ 按倍区间取尺度，重新分离光滑帽时只需给各位置的模式系数取一致的模长上界。每个固定 $g$ 的 $v$ 只有除数个。为得 (2)，只须对固定 $s,v$ 和共同的 $J_1$ 证明
$$
      \sum_{t\asymp S} D^{2\theta} E_{s,t}\lesssim S .              \tag{5}
$$
仍限于第 1 节中允许的 $t$。确实第二列的归一化平方和合计至多 $\lesssim S^2/(G D^{2\theta})$，第一列除去 $b$ 后的位置数至多 $\lesssim S^2/G^2$，再用 $J(S/J)^{2\theta}\lesssim S$。

## 3. 不同辅助素数时升一次层

若 $a'>1$，先从 $j_1$ 取出全部 $a'$ 幂 $b_0$。因 $a'\nmid Q$，乘性留下的系数至多 $\lesssim b_0^\theta$，光滑短列长度 $J_2=J_1/b_0$。以 $J_2$ 替代 (4) 的 $J_1$ 作归一化，二范数外的代价 $b_0^{\theta-1/2}$ 可求和。$a'=1$ 时取 $b_0=1$。

将 (4) 的上界移到 $Q'=a' Q$ 的**全部** Maaß 尖点谱，短列限制 $(j_2,Q')=1$。这一步的平方代价至多 $a'+1$。理由是把原层的标准正交系看作高层的旧向量，其 Petersson 内积同乘 $[\Gamma_0(Q):\Gamma_0(Q')]=a'+1$（$a'>1$ 时）。无穷远处宽度仍为 1，层外 Hecke 作用保持，除以该指数的平方根后可在共同本征子空间中补成完备正交基。于是可用高层非负平方和。这里已经提出了 $\lambda_\omega(B_*/v)$，故不需 $a'\nmid g$。

记 $Y=K/v,\ \beta=Dv$，在对数幂内 $Y\asymp HS/\beta$。对新层仍记归一化平方和为 $E$。对第二列支于 $n\asymp Y$ 的任意系数 $d_n$，按 296 式 (6) 有
$$
    E\lesssim (1+J_2Y/Q')\|d\|_2^2/H^2.                              \tag{6}
$$
当 $Y\le S$，固定 $h_1$ 后 $h_2$ 在长度 $O(K/S)$ 的区间且模 $v/(a',v)$ 的一类中，故 $\|b_{v\cdot}\|_2^2\lesssim H$。用 (3) 中第二项即可。当 $Y>S$，同理有 $\|b_{v\cdot}\|_2^2\lesssim H^2/\beta$，得到
$$
                         E\lesssim 1/\beta+H/\beta^2 .               \tag{7}
$$
在后一情形补入两条轴，每条有 $\lesssim H/\beta$ 项，用 (6) 得 $\lesssim1/\beta$。这些计数只用 $(v,st)=1$，$v$ 与 $a,a'$ 的公因子只损对数幂。

对补轴后的系数在
$h_1\equiv\iota vn\overline{at}\bmod a's$ 上用 Poisson。以 $m_0=a's$ 记分母，得到
$$
     \frac H{m_0}\sum_{\ell\in\mathbb Z}
      {\rm e}_{m_0}(\iota\ell v\overline{at}\,n)\,
           W_1(\ell H/m_0,n/Y).
$$
权的第一变量有任意次衰减，第二变量的归一化导数可由 $K\ll_{\log} HS$ 控制。因 $R\ll N$ 有固定幂余量，非零 $\ell$ 取到 $A^\epsilon m_0/H$ 即止，且 $(\ell,s)=1$。令 $d=(\ell v,m_0)$，则 $d=1$ 或 $a'$，约分后 $p=m_0/d$ 是 $Q'$ 的正合因子。按 [283 式 (2)–(6)](283-voronoi-on-the-difference-of-two-frequencies.md)，变换导子为 $p Q'$，对偶相位为
$$
    {\rm e}_p\!\left(\pm m\,
               \overline{(\ell v/d)\,\overline{at}\,(Q'/p)}\right)
        ={\rm e}_p\!\left(\pm m\, a\,\overline{d\,(\ell v/d)}\right). \tag{8}
$$
右端的逆元在模 $p$ 下取，$Q'/p=dt$，$t$ 已消掉。若 $d=a'>1$ 且 $a'\nmid v$，先令 $\ell=a'\ell_1$，其余直接取 $\ell_1=\ell$。因而 (8) 为 $\mathrm e_p(wm\overline{\ell_1})$，其中 $w$ 是固定单位。$W_{Q'/p}$ 是酉算子，和层外 Hecke 算子交换。

## 4. 对偶列只需一次层平均

$\ell=0$ 时导子为 $Q'$，长度 $Q'/Y\asymp_{\log}R\beta$，前因子为 $(H/m_0)Y/\sqrt{Q'}$。按 (6) 及 $R\beta\ll_{\log}S$，该项至多 $\lesssim1/(R\beta)$，缩短对偶长度时二范数平方按长度比例的一次幂下降，足以支付核在零点的 $2\theta$ 次损失。

在 (8) 中，新长度及前因子为
$$
 M_*=\frac{pQ'}Y\asymp_{\log} SR\beta,\qquad
       \frac H{m_0}\frac Y{\sqrt{pQ'}}\asymp_{\log}\frac{H\sqrt S}{M_*}.
$$
每个 $m\asymp T\lesssim M_*$ 的块令 $u_0=T/M_*$，核损失 $\lesssim u_0^{-\theta}$。照 317 第 4 节的顺序，先分离光滑权，保留变换后的一列
$$
      C_p(m)=\sum_{0<|\ell_1|\lesssim R,\ (\ell_1,p)=1}
            z_{\ell_1}\mathrm e_p(wm\overline{\ell_1}),\qquad
      |z_{\ell_1}|\le1.
$$
例如 $p=s$ 时也可能只在 $a'\mid\ell$ 或 $a'\mid v$ 的情形出现，该限制与 $t$ 无关。对 $m\asymp T$，正交和平凡界给出平方范数 $\lesssim\min((T+S)R,TR^2)$。$T\le S$ 时由 (6) 得费用
$$
 \lesssim \frac{u_0^{-2\theta}}{\beta}
             \min(1/(R\beta),u_0 R)
 \le \frac{R^{4\theta-1}}{\beta^{2-2\theta}} \le \frac1\beta .
$$
$T>S$ 时相应费用为 $u_0^{1-2\theta}/\beta$ 乘下式
$$
  \frac1{J_2TR}\sum_\omega
     \left|\sum_{(j,Q')=1}\!W_2(j/J_2)\lambda_\omega(j)
       \sum_m W_3(m/T) C_p(m) R_\omega(m)\right|^2.                  \tag{9}
$$
$W_{Q'/p}$ 已通过酉性去掉。若 $S<T\le p$，直接用 (6) 即可，因为 $p/S$ 至多是固定对数幂。

按 317 第 5 节用 Hecke 关系合并 (9)，公因子记 $b_1\mid(j,m)$。$b_1\ge\sqrt{J_2T}/S$ 的部分输出长度 $\ll S^2$，由合并二范数及一般大筛付 $\lesssim1$。其余写 $j=b_1 j',m=b_1m'$。对每个 $b_1$，有 $(b_1,Q')=1$，新长度
$$
        X=J_2/b_1,\qquad Y_1=T/b_1\ge S\sqrt{T/J_2}\gtrsim S .
$$
在二范数中带有 $1/b_1$，可以调和求和。只在合并后的 $R_\omega(j'm')$ 上去掉 $(j',st)=1$。新加的 $j'$ 每组被一个 $\asymp N$ 的素数整除，归一化系数二范数平方 $\lesssim1/N$，由 $Y_1\gtrsim S$ 的正交给出。大筛费用 $\lesssim N^{-1}(1+J_2T/S^2)$。保留 $(j',a')=1$，用全列减去 $a'$ 倍数列。

现在可以按 327 式 (1) 及式 (7) 估计这两列，逆元模数是 $p$，取一枚 $\asymp N$ 的素因子为 $P_*$，余因子 $\asymp_{\log} N$，$q_0=a's,\ q_b=d,\ W_{\rm length}\asymp S$，第一列无加性相位。$p$ 平方自由，$(p,d)=1$，$R<P_*$ 有幂余量。给定 $b_1$ 时的相位分子多乘 $b_1$，仍是固定单位。在非负谱和上放宽 $t$ 时可以去掉 $(b_1,t)=1$。将右侧除以 $S$，除 $O(1)$ 项外至多是任意小幂乘
$$
     \frac{X Y_1}{S^3}
         \left(R+\frac S N+
                      \frac{S(X+S)}{Y_1}+\frac{S N}X\right)
       \lesssim 1+\frac{TR}{S^2}+\frac{T}{S N}.
$$
这里 $X\ll_{\log}S,\ Y_1\le T$。加回此前的去限制误差并恢复 (9) 的前因子，得到
$$
        \frac1S\sum_t E\lesssim\frac1\beta+\frac{R^2}S+\frac RN .
$$
这是对原列的合计上界，故可和 (7) 取小。最末两项由 (1) 合为 $O(R/N)$，且
$$
   D^{2\theta}\min\{H/\beta^2,R/N\}
       \le H^\theta (R/N)^{1-\theta}
       \le A^{-.020+o(1)} .
$$
最后一步用 $\theta(.1985)-(1-\theta)(.0475)=-.02059375$。$D^{2\theta}/\beta\le1$。至此证得 (5) 和 (2)。未假定 $s,t$ 来自同一条同余，也没有把 $a,a'$ 当成固定次数以上的幂尺度。

## 5. 复核范围

[335](335-the-short-prime-through-13392.md) 说明为何须允许两枚不同的辅助素数。[QuotientPair.lean](QuotientPair.lean) 与 [check_335.py](check_335.py) 检验约分、相位及尺度。本篇涉及的谱估计是书面推导。
