# 第二份右素数给出的剩余类

## 1. 换一个短积

在 [531 式 (1)](531-only-one-right-pair-in-the-first-box.md) 取 $U=XY$、公共模数 $l=Ve$、右内素数 $D$。这里不用 534 的选列。按 [475](475-keeping-the-second-right-factor-in-the-level.md) 的记号，短积、公共模数、内素数的尺度分别为 $N,P,S$。写
$$
   C=NS,\quad F=N/P,\quad H=L^{C_1}PS^2/M,\quad MN\asymp_{\log} A,
   \qquad L=\log(2A).
$$
设 $\nu=x+y,\ \sigma=\log_A D,\ q=\pi+\eta$ 为格代表，$f=\nu+\sigma-q,\ h=\nu+\sigma+q-1$。以下取稍大的闭框，
$$
 \begin{gathered}
 .40990\le\nu\le.41010,\quad .199815\le\sigma\le.200060,\quad
                     .56240\le q\le.56250,\\
 .047215\le f\le.047760,\qquad .172115\le h\le.172660 .
 \end{gathered}                                                       \tag{1}
$$
仍用 $\lesssim$ 允许任意预定小幂。$s$ 过任意一组不整除 $A$ 的区间素数，$s\asymp S$。取共用的 $|\lambda_s|\le1$ 和实轴紧支光滑帽 $\psi$，允许 $\psi(0)\ne0$。帽和以下两个正半轴非负光滑帽 $w_1,w_2$ 的尺度化导数允许固定对数幂。另记
$$
      T(c,y)=\sum_{s\nmid c}\lambda_s\sum_{a\ne0}
                              \psi(a/H)\mathrm e_c(A a\overline{ys})
                   \qquad ((y,c)=1).
$$
这次 $y$ 为分母。给定 $1\le g\ll F$ 和**一个实数** $b$，置
$$
     W_g(b)=\sum_{c\ge1}w_1(c/C)\sum_{\substack{y\in\mathbb Z\\(y,c)=1}}
                     w_2((c b+g y)/N)|T(c,y)|^2,\qquad
     D_g=N^2 S^3/g .
$$
$b$ 的周期为 $g$。展开 $|T|^2$，两位置为 $(s,a),(t,a')$，记完全相同位置的贡献为 $D_g^{(0)}(b)$，其余为 $E_g(b)$。用 $\widehat E_g(j)$ 表示相对于 $\mathrm e_g(j b)$ 的系数，积分测度 $db/g$。在 [295 式 (3)](295-two-cusp-product.md)、[348 式 (5)](348-fourth-moment-of-the-periodic-column.md)、[350 第 4 节](350-two-fourth-moments-for-the-six-prime-range.md) 和 [388 式 (1)](388-the-fourth-moment-with-a-shared-inner-divisor.md) 等书面谱输入下有
$$
 \boxed{\begin{aligned}
       0\le D_g^{(0)}(b)&\lesssim D_g H/S ,\\
       \sum_{j\in\mathbb Z}|\widehat E_g(j)|&\lesssim D_g A^{-.039},\\
       |E_g(b)|&\lesssim D_g A^{-.063}
                       &&(b\in\mathbb Z,\ (b,g)=1).
 \end{aligned}}                                                       \tag{2}
$$
实际 $c=u r$，其中 $r\asymp S$ 为第二份右素数，$u,d$ 为两份左短积，$u-d=l g$。取 $b r=1+g v$，则
$$
       d=c b+g(-l-u v),\quad y=-l-u v,\qquad
                       g\bar d\equiv\bar y\bmod c .                 \tag{3}
$$
此处 $(g,c)=1$，因 $g$ 小于各个素因子。故 (2) 可以用在 $r\bmod g$ 事先固定的部分。它在 $c$ 求和**之后**估计 $E_g$，目前不能取 $b=b(c)$。

## 2. 补全和两种重复

对角只用 $O(N/g)$ 个 $y$，故费用 $\lesssim C(N/g) S H$。不同位置上，$s=t$ 时取 $Q=s,\ k=a-a'$，其余取 $Q=st,\ k=a t-a's$。有 $k\ne0$，因为 $H<S$ 有固定余量。可先截在 $|a|,|a'|\ll H L^{O(1)}$，符号一起保留。对各固定 $c,s,t,a,a'$，在 $y$ 上 Poisson 得
$$
  \frac N{gc}\sum_j
   \widehat w_2(jN/(g c))\,\mathrm e_g(j b)
                        S(A k\bar Q,j;c), \qquad (c,Q)=1.             \tag{4}
$$
此处 $S(m,n;c)=\sum_z^*\mathrm e_c(m\bar z+n z)$。$c$ 不要求与 $g$ 互素，(3) 只在原位置上使用。$j=0$ 用 Ramanujan 和及 $\sum_{c\asymp C}(c,A k)\lesssim C$，相对 $D_g$ 至多 $\lesssim H^2/(NS)$。

设 $j\ne0$，按 $|j|\asymp J\lesssim g S$ 分块。远尾由分部积分任意次截断。取 $\theta=7/64$。两种 $Q$ 的 Bessel 自变量平方均为
$$
       \asymp_{\log} \frac J{F S}\frac{|k|}{K_0},\qquad
        K_0=H\ \ (s=t),\qquad K_0=HS\ \ (s\ne t).
$$
使用 $C^2\asymp_{\log} AFH$，几何光滑参数可按 [277 第 6 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 分离。为证 (2) 中行，允许乘任意 $|\xi_j|\le1$，其值只依赖 $j$。末行固定 $\xi_j=\mathrm e_g(j b)$。

先取 $s=t$。在 $|k|\asymp K$ 上差值系数二范数 $\ll H\sqrt K$。用 295 式 (3)，层 $s$，乘回 $N\sqrt s/g$，合计 $O(S)$ 个位置，除以 $D_g$ 得
$$
 \lesssim \frac{H^{3/2}\sqrt g}{N S}
              \left(1+\frac{\sqrt A}S\right)^{1/2}
                       (1+gH)^{1/2}(F/g)^\theta .                    \tag{5}
$$
这里 $(gS/J)^\theta(H/K)^\theta$ 已由两个平方根长度支付。该式允许任意上述 $\xi_j$。

## 3. 不同素数及两种第一列

在 $s\ne t$ 上按 [389 第 3 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md)，这里 $m=1,\ Q=st$，大指标只有 $A$。$k=a t-a's$ 唯一确定非零 $a,a'$，因二者的支撑宽小于两枚素数。两种符号都在。全纯和连续谱先在 $|k|\asymp K$ 上分离，对 $v\mid A$ 有
$$
            \sum_n |b_{v n}|^2\lesssim H^2(H^{-1}+K/(HS)),
$$
$b_k$ 为差值系数。给定 $a$ 即可用 $a'$ 的区间长度 $O(K/S)$。故 $(HS/K)^{2\theta}$ 可由右边支付，使用 $(HS)^{2\theta}\lesssim H$。$J,HS\lesssim Q$，两次普通谱大筛及层外 Hecke 展开给出下式 (6) 去掉最后两因子后的界。截高沿 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md)，作为系数的 $\xi_j$ 不参加光滑求导。

对低位 Maaß 尖点谱用 350 第 4 节的旧空间范数及 $2,4,4$ 次 Hölder，层平均除以 $S^2$。$A$ 与 $st$ 互素，按 [287 式 (4)](287-the-spectral-bound-for-the-balanced-difference.md) 抽出 $A$，固定 $v\mid A,\ \mu(v)\ne0$，指标为 $A/v$，差值列限于 $k=v n$。指标的二次平均开根至多 $\lesssim(1+\sqrt A/S^2)^{1/2}$。

差值列用 [351 式 (3)](351-keeping-both-signs-through-the-cusp-transform.md) 在两种符号上一起操作，再用 388 式 (1)，对偶长度按 $HS$ 计算。确切地，先固定 $j$ 的符号，把 $c/C$、$|j|/J$ 和 $s/S,t/S$ 放在正紧区间，(4) 的变换权中没有 $k$。在以 $k/(HS)$ 作变量的有符号核中，伸缩参数为 $A H S J/(Q C^2)$ 乘正紧区间因子。提出 $(FS/J)^\theta$ 后的光滑分离正是 388 的约定。截断和小幂次序同 [462](462-the-order-of-cutoffs-in-the-balanced-box.md)。乘在各位置上的 $\lambda_s\bar\lambda_t$ 有界。$H\ge\sqrt S,\ 11\sigma<17h$，故除以 $H$ 后的第四范数 $\lesssim1$。

剩下第一列 $a_j=\xi_j W(|j|/J)$，两种符号分别处理，以 $\sqrt J$ 归一化。其第四范数至多 $\lesssim B_j$，其中
$$
 B_j=
 \begin{cases}
  1,&\xi_j=\mathrm e_g(j b),\ b\in\mathbb Z,\ (b,g)=1,\\
  \sqrt g,&|\xi_j|\le1 .
 \end{cases}
$$
首行对 $s$ 固定，在 $t$ 上用 348 式 (5)，$q_0=s,\ R\asymp S$。有 $(s,g)=1,\ g^4\lesssim S,\ J\lesssim g S$。其中 $W$ 为分离后的共同帽，后两参数的标量已移至位置权，再对 $s$ 合计。次行可逐层用 [285 式 (5)–(6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)。具体地，记本原层为 $Q/L_0$，旧缩放因子 $d\mid L_0$。系数 $a_{di}$ 的二范数平方至多 $\lesssim J/d$，非空时 $d\ll J$。按 348 式 (4) 的第四矩归一，其费用
$$
      \lesssim \frac{1+(J/d)^2/(Q/L_0)}{L_0}
              \le\frac1{L_0}+\frac{J^2}Q\lesssim g^2 .
$$
按除数界合计即可，两种方法都允许 $j$ 与层有公因子。

乘回 $(NS/g)S^2\sqrt J\,H$ 并除以 $D_g$，由 $J\lesssim g S$ 得
$$
       \lesssim\frac{H\sqrt{g S}}N(F/g)^\theta
                          (1+\sqrt A/S^2)^{1/2} B_j .               \tag{6}
$$
(5)、(6) 的上界均随 $g$ 增大。按 (1) 独立放宽端点，$j=0$、(5)、(6) 首行和次行的指数依次至多
$$
              -.264395,\qquad -.0665425,\qquad
                                  -.063145,\qquad -.039265 .
$$
选足小幂余量。对任意系数的结论取 $\xi_j$ 为共轭相位，得到 (2) 中行。

## 4. 可用范围

对每个 $g$ 可各选任意 $\ll A^{.027}$ 个既定的单位类。把 (2) 合计后相对 $N^2 S^3$ 有固定幂节省，因为 $h-\sigma\le-.027155$，且 $\sum_{g\ll F}1/g$ 只损对数。事实上，对实数的同样数量也成立。若把所有类都加上，对角则又为 $F H/S$。在中心其指数是 $.020$。此处真正需要保留的是每个 $c$ 只有除数级个相关类这一事实。

[程序](check_550.py) 核 636 个换元、21,168 个完整和位置及 72 次有限 Fourier 重建，另验 8 个参数顶点。[TheResidueOfTheSecondRightPrime.lean](TheResidueOfTheSecondRightPrime.lean) 查 8 个局部结论。运行 `python -B -X utf8 collab/codex/check_550.py`。解析谱输入与 (2) 未形式化。
