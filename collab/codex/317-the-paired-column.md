# 两枚素数组成一列时的差值估计

## 1. 目标和尺度

将 [287](287-the-spectral-bound-for-the-balanced-difference.md) 的两枚层素数换为两个互素的半素数 $s,t\asymp S$，分别由两个不同素数构成，且都与 $A$ 互素。各因子至少为 $P$。$a\asymp A^\kappa$ 为不整除 $A$ 的辅助奇素数，$\kappa>0$ 是充分小的定常数，$a_0=1$ 或 $a$。记 $\theta=7/64$。使用 [315](315-switched-level-with-residue-weights.md) 的 $\lesssim,\ll_a^*$，但**最后的界不允许另付 $a$ 的幂**。$F,G,H$ 为正尺度，$1\le G\lesssim F/a$。下文的纯数是以 $A$ 为底的指数，允许一致 $o(1)$ 扰动。假设
$$
\begin{gathered}
 \log_A P=x,\quad\log_A S=\sigma=x+y,\quad
 \log_A F=f,\quad\log_A H=h,\qquad R=S/H,\quad r=\sigma-h,\\
 .1336\le x\le y,\quad \sigma\le .28135,\quad
      .001\le f\le .03662,\quad .1333\le h\le .1618,\quad
 h-f\ge .1008,\quad r\le x+.0002 .
\end{gathered}                                                       \tag{1}
$$
于是 $P\ge S^{.47},\ S^{.36}\le R\le S^{.502},\ R\le S^{.002}P$。$P$ 是公共下界，不必等于每个 $s$ 的最小素因子。

设 $\mathscr P$ 为满足上述条件和
$$
        g\sim G,\qquad a g\mid s-t,\qquad (a,g)=1
$$
的三元组 $(g,s,t)$ 的任意子集。写 $q=a_0 st,\ B=A g,\ K_0=C_0 H S,\ D=K_0/K$，$C_0$ 固定且足够大。取 $1/2\le K\le K_0,\ 1/2\le J\ll_{\log} a S$，定义
$$
 b_k=\chi_0(k/K)\!\!\sum_{\substack{h_1,h_2\ne0\\
               h_1t-h_2s=\iota k}}\psi_1(h_1/H)\psi_2(h_2/H),\qquad
 a_j=W(j/J){\rm e}_a(\epsilon_0 j\bar s).
$$
$\iota,\epsilon_0\in\{1,-1\}$。所有归一化光滑条件、权对位置的依赖同 287 式 (1)。特别是加性相位单列处理，不把它当作 $j/J$ 的慢变权。令
$$
 \mathcal K=
  \sum_{j,k\ge1}a_j b_k
    \sum_{\substack{a_0\mid c\\(c,st)=1}}
          \frac{S(Bk\overline{st},\pm j;c)}{\sqrt{st}\,c}
          \Phi\left(\frac{4\pi\sqrt{Bkj}}{\sqrt{st}\,c}\right),
 \qquad
 X\asymp_{\log}
      \left(\frac{a G}F\frac1D\frac J{a S}\right)^{1/2},
$$
$\Phi$ 支于 $x'\asymp X$。若有固定因子的范围扰动，只需上述支撑和导数条件。将证明
$$
 \boxed{\displaystyle
     \sum_{\mathscr P}|\mathcal K|\lesssim
          \frac{S^2}a\sqrt{a S}\ H
                 \left(\frac F{aG}\right)^\theta .}                  \tag{2}
$$
本篇和 [316](316-level-in-a-residue-class.md) 都保留 $s\equiv t\bmod a$。若只在单指标一侧使用这个条件，经过 Cauchy 后会少省 $\sqrt a$。

## 2. 谱展开和旧形式

每对 $s,t$ 的 $g$ 至多有 $A^{o(1)}$ 种，故 $\#\mathscr P\lesssim S^2/a$。有 $(B,q)=1$。由 $0<|h_i|\ll H\ll S$ 以及 $(s,t)=1$，给定 $k$ 的表示至多一种。固定 $h_1$ 再计 $h_2$ 得
$$
 \|b\|_2^2\lesssim H^2(1/H+1/D),\qquad
        (HS)^{2\theta}/H\le A^{-.036+o(1)}.                          \tag{3}
$$
末式用 $(7/32)(.28135+.1618)-.1333<-.036$。按 [Pascadi 引理 B、D、G、H 与命题 E](https://arxiv.org/html/2404.04239#S3) 的两尖点公式，层为 $q$，尖点为 $\infty,1/a_0$，后者用正合因子 $st$ 的算子。外部损失 $\lesssim (F D S/(G J))^\theta$，谱高截到任意小的固定幂。截断次序、形式依赖的归一化权分离等同 287 第 2 节。对
$$
 R_\pi(Bk)=\sum_{v\mid(B,k)}
          \mu(v)\lambda_\pi(B/v)R_\pi(k/v)
$$
按 287 先作层外反演。连续谱和全纯谱用 $|\lambda_\pi(B/v)|\lesssim1$ 和两次一般大筛，因 $J,K\ll q$，(3) 已给 (2)。

对 Maaß 谱按 $j=bj_1$，$b\mid q^\infty,\ (j_1,q)=1$ 分组。每层只有 $A^{o(1)}$ 种 $b$，包括 1。$J_1=J/b$，略去空列。由
$$
 R_{\pi|W_{st}}(b j_1)=\lambda_\pi(j_1) R_{\pi|W_{st}}(b),
 \qquad \lambda_\pi(B/v)R_{\pi|W_{st}}(b)=R_{\pi|W_{st}}(b B/v)
$$
用 Cauchy，第一列平方和逐位置、$b,v$ 由引理 G 至多
$$
           \lesssim 1+b\sqrt{AF}/S^2 .
$$
已用 $(q,b B/v)^{1/2}\le\sqrt b$。第二列平方和按 $J_1 H^2$ 归一，所以将第一列界除以 $b$。记
$$
         \Delta=P^{-1}+\sqrt{AF}/S^2\le A^{-.016+o(1)}.
$$
分三种情形。

1. $(b,st)>1$。因为 $b\ge P$，第一列除以 $b$ 后至多 $\lesssim\Delta$。
2. $(b,st)=1$，本原层漏掉 $st$ 的某素数 $p$。同样至多 $\lesssim\Delta$。事实上 $p\nmid bB/v$，在 $p$ 处旧子空间用 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 的提升，含 $p$ 的缩放对该指标为零。故在 $\infty$ 处的平方和至多是层 $q/p$ 相应全谱平方和的 $\lesssim1/p$ 倍。可先在层 $q/p$ 的任意正交基上作两个提升，局部 Gram 矩阵的非对角元为 $\lambda_\pi(p)\sqrt p/(p+1)$，其逆一致有界。不同层外本征空间分别处理。$W_{st}$ 保持各本原来源的提升空间并酉，故在换过的尖点也成立。用引理 G 于 $q/p$ 即得。四个 $p$ 可分别取上界。
3. $(b,st)=1$，$st$ 每枚素数均在本原层。第一列除以 $b$ 后至多 $\lesssim1$。且对每个 $p\mid st$，平凡中心特征及 $p\Vert q$ 给出
$$
                  R_\pi(pn)=\lambda_\pi(p)R_\pi(n),\qquad
                  |\lambda_\pi(p)|=p^{-1/2}.
$$
这是一次整除的本原坏素数关系，提升仅在 $a_0$ 处，不改变此关系。正合因子算子作用后仍成立。

对每种情形的第二列记
$$
 E=\frac1{J_1 H^2}\sum_{\pi}
 \left|\sum_{(j_1,q)=1}a_{bj_1}\lambda_\pi(j_1)
                     \sum_n b_{vn} R_\pi(n)\right|^2 .               \tag{4}
$$
只在相应的本原来源上求和，谱高略写。$E$ 还依赖于位置、$b,v$。同 287 式 (5)–(6)，只需证 $\sum_{\mathscr P}\sum_{b,v} D^{2\theta} E$ 乘上述对应的 $1$ 或 $\Delta$ 后至多 $\lesssim S^2/a$。确实可先把第一列除以 $\sqrt b$，在第二列中乘回 $\sqrt b$，再对所有位置用 Cauchy。$J(aS/J)^{2\theta}\lesssim aS$ 支付外部变换中的 $J$ 损失。

## 3. 逐位置的直接估计和两条轴

记 $Y_0=K/v,\ \beta=Dv$。任意长 $T$ 的第二列 $c_m$，即使已换成 $R_{\pi|W}(m)$，其对应的 (4) 至多
$$
          \lesssim(1+J_1 T/q)\|c\|_2^2/H^2,                         \tag{5}
$$
由 [287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md) 的层外乘法可得。若 $Y_0\le S$，固定 $h_1$ 后 $h_2$ 在模 $v$ 的一类中，区间长 $O(K/S)$，因为 $(s,v)=1$。故 $\sum |b_{vn}|^2\lesssim H$。(5) 给 $\lesssim a/H$，由 (3) 还有固定幂节省。以下 $Y_0>S$，则 $1\le\beta\ll H,\ \sum |b_{vn}|^2\lesssim H^2/\beta$，所以
$$
                    E\lesssim\frac1\beta+\frac{a H}{b\beta^2}.       \tag{6}
$$
该界以后在较大的 $\beta$ 处截断其余估计。

补 $h_1=0$ 或 $h_2=0$。每条轴有 $O(H/\beta)$ 项，由 (5) 其费用至多 $\lesssim (1+a H/(b\beta))/(H\beta)$。情形 1、2 因另有 $\Delta$ 已经足够。情形 3 每条轴的指标是 $s n'$ 或 $t n'$，$n'\ll H/\beta$，用第 2 节的本原关系取出 $s$ 或 $t$，平方后付 $O(1/S)$，并可在 (5) 中改用短长度。因此轴项在三种情形中均合格。

## 4. 半素数分母的变换

对补轴后的差值列用 [283 式 (1)](283-voronoi-on-the-difference-of-two-frequencies.md) 在模 $s$ 的一类上补全 $h_1$，对偶变量记为 $r'$，长度 $\lesssim R$。加性扭转分子为 $\iota r' v\bar t$。令
$$
          M_*=\frac{a_0 S^3}{Y_0}\asymp a_0 S R\beta .
$$
$M_*$ 只用于尺度比较。$r'=0$ 的无扭转变换长度 $\asymp M_*/S$，前因子 $\asymp H\sqrt{a_0} S/M_*$。一般地，若 $d=(r',s)$，分母约为 $s/d$，它是层 $q$ 的正合因子。变换导子 $(s/d)q$，长度尺度 $M_*/d$，前因子 $H\sqrt{a_0 S d}/M_*$。由 283 的矩阵证明
$$
 \text{对偶相位}=
       {\rm e}_{s/d}\left(\pm m\overline{a_0 d v(r'/d)}\right).
$$
因为矩阵的 $W_*=a_0 t d$，消去了 $t$。变换核的每个 $m\asymp T\lesssim M_*/d$ 块的费用为 $(M_*/(d T))^\theta$。所有归一化的权先按 287 第 4 节分离。对非零 $r'$ 的模式有效长度只有任意小幂的延长。换尖点在求平方和前由正合因子算子的酉性处理，前面三种谱子集在该算子下保持不变。

* 零模式由 (5) 的二范数及 $2\theta<1$，至多 $\ll_a^*1/(R\beta)$。
* 非零且 $d>1$。$d\ge P$，逐 $r'$ 计至多 $\lesssim R/d$ 种。按三角不等式求和，由 (5) 得
$$
              \ll_a^*\frac{R}{d^2\beta}\left(1+\frac{R\beta}{d}\right).
$$
将其乘 $D^{2\theta}$ 仍有固定幂节省，因为 $R/P\le A^{.0002+o(1)}$，$2\theta h<.036$。
* 其余只看 $d=1$。对 $T\le a^2 S$，模 $s$ 正交给出第二列的加性和平方范数 $\ll_a^* SR$。由 (5)，合计前因子和小指标的费用，至多
$$
          \ll_a^* \frac1\beta\frac{S^{2\theta}}{(R\beta)^{1-2\theta}} .
$$
由 $r=\sigma-h\ge .1054$ 及 $2\theta\sigma\le .06155$，有固定幂节省。此处及本文后面用小 $\kappa$ 吸收 $\ll_a^*$ 时都要保留严格余量。

若 $T>a^2 S$，写 $u=T/M_*\lesssim1$。实际出现的线性式为
$$
 \sum_{(j_1,q)=1}W_1(j_1/J_1){\rm e}_a(\epsilon_0 b j_1\bar s)
     \lambda_\pi(j_1)
 \sum_m G_1(m/T) C_s(m) R_\pi(m),\qquad
 C_s(m)=\sum_{\substack{0<|r'|\lesssim R\\(r',s)=1}}
      u_{r'}{\rm e}_s(\pm m\overline{a_0 v r'}).                      \tag{7}
$$
以 $J_1 T R$ 除 (7) 的谱平方和后，再乘 $\lesssim u^{1-2\theta}/\beta$ 就是 (4) 中相应费用。因 $a_0 S T R/M_*^2\asymp u/\beta$，这里不额外损失 $a_0$。若在单个位置用 (5) 及 $\sum_{m\asymp T}|C_s(m)|^2\lesssim TR$，则 (7) 对 (4) 的费用至多
$$
                          \lesssim 1/\beta+a R/b .                  \tag{8}
$$
情形 1 只需 (6) 与 (8)。余下两种情形 $b$ 是 1 或 $a$ 的幂，给定 $b,v,s$ 时 (7) 的三列共用，允许位置和形式依赖只出现在提取的有界 Fourier 系数中。选择模式以及对导数的处理同 287 式 (9)。

## 5. 去掉层素数对第一列的限制

对 (7) 的层外 $j_1$ 用 Hecke 乘法写成
$$
      \sum_{d\mid (j_1,m)} R_\pi(j_1 m/d^2).
$$
$d\ge\sqrt{J_1T}/S$ 的部分整体用 285 式 (5) 前的合并二范数，其输出指标 $\ll S^2$，所以每个位置经一般谱大筛对 (4) 贡献 $\lesssim u^{1-2\theta}/\beta$。对其余 $d$ 保留 $(d,q)=1$，写 $j_1=d j',\ m=d m'$。$X_1=J_1/d,\ Y_1=T/d$，有
$$
       X_1\lesssim aS,\qquad
       Y_1>S\sqrt{T/J_1}\gtrsim S,\qquad Y_1\lesssim a S^2 .
$$
$Y_1$ 用到了 $T>a^2 S$。在 $J_1TR$ 归一化的二范数中，每个 $d$ 的线性式自带 $1/d$，系数正是 315 的 $c_n$，其中 $n=j'm'$，逆元相位分子多乘 $d$。$B(j')$ 包含 $(j',a_0)=1$ 和模 $a$ 的相位。**对已合并的形式和**去掉 $(j',st)=1$。若 $d$ 还含 $t$ 的素因子则原项为空，应用 316 的平方和正性可以去掉 $d$ 与 $t$ 的互素条件。

新加的 $j'$ 中有某个 $p\mid st,\ p\mid j'$。对多个 $p$ 可以先按最小者分组。每个 $p$ 至多有 $O(X_1/p)$ 个 $j'$，因为 $Y_1\gtrsim S,\ (d,s)=1$，对应 $c_n$ 二范数平方 $\lesssim1/p$。用一般谱大筛，该组平方代价至多
$$
             \lesssim p^{-1}(1+J_1T/q).
$$
情形 3 由本原关系还可再乘 $p^{-1}$，乃至把指标上界再除以 $p$。合计 $1/d$ 后，情形 2 在 (4) 上需加 $\lesssim P^{-1}(1/\beta+aR)$，情形 3 需加 $\lesssim P^{-2}(1/\beta+aR)$。这里延长的是 $R_\pi(j'm')$ 的线性式，没有对坏素数直接套用层外乘法。

## 6. 平均、截断及幂次余量

现在对刚延长的式子固定 $b,v,d,s$，位置权已经分离。对给定 $s,t$，$g$ 仍按 $s-t$ 的除数计。扩到所有 $t\asymp S,\ t\equiv s\bmod a$ 后用 [316 式 (1)](316-level-in-a-residue-class.md)。除以 $S/a$，第一项是 $\lesssim1$，右边 $a^{O(1)}S^{-.35}$ 亦被它吸收。其余代价至多
$$
             \ll_a^* S^{.26}(T/S^2+R/S)
                        + S^{.002}\frac{T^2}{P S^3}.
$$
确实 $X_1(1+S/X_1)\ll_{\log} aS$ 且 $Y_1\le T$。$1/d$ 仍按调和和支付。乘回 $u^{1-2\theta}/\beta$ 及合计 $s$ 后，每个固定 $v$ 的这部分费用除以 $S^2/a$ 至多为
$$
       \lesssim \frac1\beta+
            a^{C_3}\left(\frac{S^{.26}}H
                        +S^{.002}\frac R P\frac{\beta}H\right),      \tag{9}
$$
其中 $C_3$ 是一固定常数。$\beta$ 可能变化到 $H$，不可把括号中的最后一个加数上界直接取到端点再合计全部 $v$。

**合计实际的 $v$。** 设 $v\asymp V$，长列有 $D V\ll H$。因 $v\mid A g$，只有 $\lesssim \min(G,V)$ 种可能，通过 $v_1=(v,A)$ 及 $v/v_1\mid g$ 即见。$1/\beta$ 的和 $\lesssim1/D$。以下费用均已除以 $S^2/a$ 并另外乘 $D^{2\theta}$。第一种误差由
$$
        S^{.26}D^{2\theta}\min(G,V)/H
                  \lesssim S^{.26}(G/H)^{1-2\theta}
                  \le A^{-.0055+o(1)}
$$
控制，因为 $.26(.28135)-(25/32)(.1008)=-.005599$。第二种误差与 (6) 中的 $H/\beta^2$ 取小，(6) 按**每个实际位置**的 $v\mid B$ 求和，故不乘 $\min(G,V)$。用 $\min(L,U+W)\le U+\min(L,W)$ 分开不需要插值的项。在允许的固定 $a$ 幂内，令 $\lambda=(1+2\theta)/3=13/32$，插值结果为
$$
 \begin{split}
 D^{2\theta}\left(\frac H{D^2 V^2}\right)^\lambda
    \left(S^{.002}\frac R P\frac{D V}H\min(G,V)\right)^{1-\lambda}
  &\lesssim \left(S^{.002} R/P\right)^{19/32}
                      H^{-3/16}G^{3/8}\\
  &\le A^{-.010+o(1)} .
 \end{split}                                                        \tag{10}
$$
因为 $D$ 的幂为零，$V^{-2\theta}\min(G,V)^{1-\lambda}\le G^{3/8}$。最后用 $.002\sigma+r-x\le.000763$，$2 f-h\le-.06006$。大筛给出的三种误差可以分别取与 (6) 的最小值，因为对非负量 $\min(L,\sum U_i)\le\sum\min(L,U_i)$。在取实际位置平方和之后用此式，不对单个对偶块假设反变换之前的点态界。

**含层素数或漏层的修正。** 情形 3 新加的 $j'$ 有 $P^{-2}$，即使乘 $H^{2\theta}$ 也足够。情形 1 用 $b\ge P$ 在 (8) 中取 $a R/P$。情形 2 的新增费用同样只需 $a R/P$。两种情形均有第一列的 $\Delta$，可各自与 (6) 插值。丢掉 (6) 的 $1/b$ 仍有
$$
     \Delta\, D^{2\theta}\min\{H/\beta^2,R/P\}
             \le \Delta (R/P)^{1-\theta} H^\theta
             \le A^{-.0013+o(1)} .                                   \tag{11}
$$
核对最后一个指数。$(1-\theta)(r-x)+\theta h=(1-2\theta)(r-x)+\theta y$，从而对 $\sqrt{AF}/S^2$ 的分量至多
$$
       .5+.03662/2-2x-(2-\theta)y+(1-2\theta)(.0002)
                 \le -.00132 .
$$
$1/P$ 的分量更小。这里使用 $r+h=x+y$，独立地取 $r,h$ 的上端会损失所需余量。

上述每个需要固定 $a$ 幂的量都有严格负指数。先依据 315–316 的有限常数选 $\kappa>0$ 使这些损失小于相应余量的一半，再选择任意小幂及所需截断。其余 $\lesssim1$ 的主项没有固定 $a$ 幂。合计 (3)–(11)、所有除数及二进块，得到 (2)。

## 7. 局部核对

[程序](check_317.py) 检查 8,124 个唯一表示的差值，2,408 个单位相位与 784 个约分后的相位，以及 80,656 组端点、122,877 组插值指数。[PairedColumn.lean](PairedColumn.lean) 的 10 条局部引理在锁定版本下通过，包括 (10) 的插值权和 (11) 的联立余量。只对有限关系及指数不等式作了形式核验。
