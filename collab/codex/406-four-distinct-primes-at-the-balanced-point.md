# 平衡点上只留四枚互异素数和中高频

## 1. 另一条充分估计

保持 [404 式 (1)](404-the-nonzero-classes-at-an-auxiliary-prime.md) 的真素数、$a,g,u,v,\delta,T$、$S,D,N,B,M,E,F,H,R$，以及 $\psi,\lambda_s$ 的约定。取
$$
  C=NR,\qquad D_*=DR,\qquad C=D_* S,\qquad
  r=ag,\quad m_r=r\delta T,\quad P=A^{.0395}.
$$
$a$ 是 $(P,2P]$ 中不整除 $A$ 的素数，$1\le g\ll F/(a\delta)$。$s$ 是尺度 $S$ 上不整除 $A$ 的素数，$\lambda_s$ 模长至多 1。$r$ 的不同表示至多有除数个。各平衡尺度的指数是
$$
 \begin{gathered}
 .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta,\\
 \log_A S=x,\quad f=x+w-\pi,\quad h=2q+f-1,\quad
 \log_A F=f,\quad\log_A H=h,\quad\log_A C=q+f .
 \end{gathered}                                                       \tag{1}
$$
第二行给代表指数，允许一致 $o(1)$。$w_1,w_2$ 为正紧区间上的光滑非负大权，归一后的导数允许固定对数幂。$\lesssim$ 的小幂约定同 [405](405-the-fourth-moment-on-primitive-pairs.md)。

对四枚**两两不同**的素数 $s_\nu\asymp S$，要求全部在同一模 $m_r$ 的类内。写
$$
 \begin{split}
 Q&=s_1s_2s_3s_4,\qquad
 k=\sum_{\nu=1}^4(-1)^{\nu-1}\ell_\nu Q/s_\nu,\qquad
 z_\nu=\lambda_{s_\nu}\psi(\ell_\nu/H),\\
 \ell_\nu&\ne0,\qquad
 S(m,n;c)=\sum_{d\bmod c}^{*}\mathrm e_c(m\bar d+nd).
 \end{split}
$$
$H$ 比 $S$ 小固定幂，所以 $(k,Q)=1$，特别是 $k\ne0$。以下只需某个固定 $\epsilon_0>0$ 的单侧界
$$
 \begin{split}
 \mathcal J={}&\sum_{a,g}\sum_{\boldsymbol s,\boldsymbol\ell}
 z_1\overline{z_2}z_3\overline{z_4}
 \sum_{\substack{c\ge1\\(c,AaQ)=1}}
       \frac{D_*}c w_1(c/C)
 \sum_{A^{.009}<|j|\le S A^{.0001}}
       \widehat w_2(jD_*/c)\, S(Ar k\bar Q,j;c),\\
 &\boxed{\displaystyle
  \operatorname{Re}\mathcal J\ll \mathcal D_4 A^{-\epsilon_0},\qquad
                  \mathcal D_4=C D_* S^4/F^3 .}                     \tag{2}
 \end{split}
$$
每个 $\delta,T$ 单独估计，模式的常数如 404 第 1 节允许多项式增长。目标在中心点为 $A^{1.775+o(1)}$。下文证明在列出的书面输入下，(2) 足以推出原格对任意 $J>0$ 的 $O_J(A\log^{-J} A)$。**(2) 尚未证明。** 与 404 式 (2) 相比，$u,v$ 已从模数和层中消失，频率上端由 $P S R$ 换到 $S$ 附近。代价是 $Q$ 由二枚素数的乘积变为四枚。本篇不要求两个充分估计同时成立。

## 2. 从第一次方差直接用四次方

按 404 第 2 节做到 $m$ 列 Poisson 后的非零频率。用该文第 5 节说明的 Fourier 分离，固定一个模式。将 $c=c_0v$、$d=d_0u$，原位置满足
$$
  (c,d)=1,\qquad (c,Aa)=1,\qquad s\equiv c_0\bar d_0\bmod m_r .
$$
这里 $c_0$ 为两枚大素数的积，$(v,Aa)=1$。保留 $(c,Aa)=1$，不要求 $(c,g)=1$。模 $m_r$ 的指定类在每个固定外位置上唯一，但在合并后的 $c,d$ 上可以随分解改变。记
$$
  y_s(b,c)=\lambda_s\mathbf1_{s\nmid c}
        \sum_{\ell\ne0}\psi(\ell/H)\mathrm e_c(b\ell\bar s),\quad
  Z_i(b,c)=\sum_{s\equiv i\bmod m_r} y_s(b,c),\quad
  V_i(b,c)=\sum_{s\equiv i\bmod m_r}|y_s(b,c)|^2 .
$$
有逆元的项才计算相位。原内和为 $Z_i(Ar\bar d,c)$。对 $a,g,c_0,d_0,u,v$ 用 Hölder，外位置数 $\lesssim F C D_*$。**现在**才以所有类的四次方和覆盖一个指定类的四次方，按除数重数合并 $c,d$，以非负权放大。所需为
$$
 \mathcal W_4=\sum_{a,g}\sum_{\substack{c,d\ge1\\(c,d)=(c,Aa)=1}}
       w_1(c/C)w_2(d/D_*)\sum_{i\bmod m_r}|Z_i(Ar\bar d,c)|^4
                      \ll\mathcal D_4 A^{-\epsilon_1} .             \tag{3}
$$
由 $(N^2R^2)^4/(FC D_*)^3=\mathcal D_4$，这正是 404 第 2 节末的预算。各固定对数幂由任意固定的正节省支付。即使多个分解落入同一类，也仅把整个非负项的权扩大除数倍。

## 3. 同标记项的吸收

对任意有限复数列 $y_s$，省略 $i,b,c$，记 $Z=\sum y_s,\ V=\sum |y_s|^2,\ B_2=\sum y_s^2,\ B_3=\sum |y_s|^2 y_s,\ B_4=\sum |y_s|^4$。记 $U$ 为 $|Z|^4$ 展开时四指标两两不同的有序和。按相等关系容斥得
$$
 U=|Z|^4-4V|Z|^2-2\operatorname{Re}(B_2\bar Z^2)
          +2V^2+|B_2|^2+8\operatorname{Re}(B_3\bar Z)-6B_4 .
$$
确实一对相等有四种异号、两种同号，两对相等有三种，三元块的容斥系数为 2，全相等为 $-6$。于是 $U$ 是实数。由 $|B_2|\le V,\ |B_3|\le V^{3/2},\ B_4\le V^2$ 及 $8V^{3/2}|Z|\le4V^2+4V|Z|^2$，
$$
   |Z|^4\le 2U+120V^2,\qquad
   |U|\le 2|Z|^4+63V^2 .                                            \tag{4}
$$
两处都可用 $10V|Z|^2\le |Z|^4/2+50V^2$。这一步尤其处理了恰一对相同、另两枚不同的项。对那几类逐项取绝对值会失去余量。

将 (3) 的 $|Z_i|^4$ 换为 $V_i^2$ 得 $\mathcal V$。下一节证明
$$
                     \mathcal V\lesssim\mathcal D_4 A^{-.0092} .    \tag{5}
$$
由 (4)，其余只须给 $U_i$ 的有符号合计一个上界。

## 4. 在原来的短 $d$ 区间上估计 $\mathcal V$

展开每个 $|y_s|^2$。频率差为零的系数为 $O(H)$。非零差为 $l$ 时，除 $|\lambda_s|^2$ 外的系数是 $H\gamma(l/H)$，其中
$$
 \gamma(t)=\frac1H\left\{
 \sum_{n\in\mathbb Z}\psi(n/H+t)\overline{\psi(n/H)}
 -\psi(t)\overline{\psi(0)}-\psi(0)\overline{\psi(-t)}\right\}.
$$
它是整条实轴上的光滑帽，所有固定阶导数只花原导数的固定幂。两条被减的轴在 $l\ne0$ 时不相交。故对常数和非零部分用平方和上界，有
$$
  \mathcal V\ll C D_* F H^2 S^2/P+H^2\mathcal W_2,                   \tag{6}
$$
常数项只用 $\sum_i n_i^2\ll S^2/P$，$n_i$ 是每类的素数个数。$\mathcal W_2$ 由 (3) 将四次方改成平方、$\lambda_s,\psi$ 改成 $|\lambda_s|^2,\gamma$，并**在非负平方上**去掉 $(c,Aa)=1$ 得到。记
$$
                    \mathcal D_2=C D_* S^2/F .
$$
这里有较大的余量，只用 [moments/001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 即可得到
$$
                       \mathcal W_2\lesssim \mathcal D_2 A^{.020}.    \tag{7}
$$
以下为细节。$\mathcal W_2$ 为 [284 式 (7)](284-the-balanced-three-prime-window.md) 的形式，差商为 $r$。两枚标记记为 $s,t$，频率 $l_1,l_2$，写 $k_2=l_1t-l_2s$。$k_2=0$ 只可能 $s=t,l_1=l_2$，相对 $\mathcal D_2$ 的代价为 $\lesssim F^2 H/S$，指数小于 $.0152$。$k_2\ne0$ 时，不同素数的 $(a,g,s,t)$ 不超过 $\lesssim S^2$ 个，因为 $r\mid s-t$。相同素数的位置数 $\lesssim F S$。补全 $d$ 的零频用 $\sum_{c\asymp C}(Ar k_2,c)/c\lesssim1$，相对代价 $\lesssim F H^2/C$。

非零频按 $|j|\asymp J_1\lesssim S,\ |k_2|\asymp K_1\lesssim H S$ 分块，置 $D_1=C_1 H S/K_1\ge1$，$C_1$ 为固定大常数。取谱层 $st$，包括相同素数时的 $s^2$，固定指标为 $Ar$，与层互素。测试函数前的因子 $\asymp D_* S$，Bessel 自变量平方的尺度为
$$
         \frac{Ar K_1 J_1}{st C^2}
            \asymp_{\log} \frac rF\frac1{D_1}\frac{J_1}S .
$$
按 284 第 5 节分离光滑权。对于不同素数，每个 $k_2$ 的表示数有界；固定 $l_1$ 后 $l_2$ 在长度 $O(H/D_1)$ 的区间内。因此其系数二范数至多
$\lesssim H(1/H+1/D_1)^{1/2}$。相同素数时为 $\lesssim H^{3/2}D_1^{-1/2}$，因为非零差为 $s$ 的倍数。令 $\theta=7/64$。有 $2\theta(x+h)<h$，故 $D_1^\theta$ 被两种二范数的衰减支付。按 001 式 (1)，$J_1^2/(st),K_1/(st)\lesssim1$，小 $J_1$ 的损失由 $\sqrt{J_1}$ 支付。合计后，不同素数部分除 $\mathcal D_2$ 的代价为
$$
 \lesssim\frac{F H\sqrt S}{D_*}(F/P)^\theta
               (AF)^{\theta/2}\left(1+\frac{\sqrt{AF}}{S^2}\right)^{1/4}.
$$
同素数部分再乘 $F\sqrt H/S$。不同素数的指数上界为
$$
 q+f+1.5x-1+\theta(f-.0395)
           +\tfrac\theta2(1+f)+\tfrac14((1+f)/2-2x)<.020 .         \tag{8}
$$
最后一项的括号为正。由此有 (7)。将 (6) 除以 $\mathcal D_4$，两项的指数依次为
$$
           4f+2h-2x-.0395<-.0092,\qquad
           2f+2h-2x+.020<-.029 .
$$
这证明 (5)。在这里若把 $k_2=0$ 当作原来二次估计中的最终对角，仍然不能过关。

## 5. 完整周期和一段非零频率

回到有符号的 $U_i$。此处保留 $(c,Aa)=1$。用 (3) 的权在 $d$ 上补全。对每个 $j$，得到
$$
     \frac{D_*}c\widehat w_2(jD_*/c)
        \sum_{d\bmod c}^{*}\mathrm e_c(jd)
                         \sum_{i\bmod m_r} U_i(Ar\bar d,c).          \tag{9}
$$
对 $|j|\le A^{.009}$，先去掉 $j$ 的相位，对 $U_i$ 用 (4) 右式。$V_i^2$ 也可用同一完整四次平均控制。确实取独立等概率正负号 $\varepsilon_s$，
$$
   V_i^2=\left(\mathbb E\left|\sum_{s\equiv i}
                      \varepsilon_s y_s\right|^2\right)^2
         \le\mathbb E\left|\sum_{s\equiv i}\varepsilon_s y_s\right|^4 .
$$
下面的界对每一种共同的符号选择一致。

置 $b_0=(Ar,c)=(g,c)$，$c=b_0 c'$。$b_0\le g\ll F/P<S$ 且 $s>b_0$，故原单位条件 $s\nmid c$ 即 $s\nmid c'$。相位化为
$$
             \mathrm e_{c'}\big((Ar/b_0)\bar d\,\ell\bar s\big).
$$
因 $(Ar/b_0,c')=1$，$d$ 遍历模 $c$ 单位时，$(Ar/b_0)\bar d$ 化到模 $c'$ 的任意单位最多出现 $b_0$ 次。这个因子由 (9) 的 $1/c$ 支付。固定 $b_0\mid g$，现在可按非负性扩大到 $c'\asymp C/b_0$ 的全段。其尺度指数介于
$$
       q+f-(f-.0395)=q+.0395>.6017,\qquad q+f<.603 .
$$
用 [405 式 (2)](405-the-fourth-moment-on-primitive-pairs.md)，取 $m=m_r$，连同 $D_*/c'$ 和原 $w_1$ 的上界，所得每个 $a,g,j$ 的费用至多 $\lesssim CD_* S^2 H^2/P$，已合计 $b_0\mid g$。故 (9) 中 $|j|\le A^{.009}$ 的全部贡献除以 $\mathcal D_4$ 后
$$
              \lesssim A^{.009}\frac{F^4 H^2}{P S^2}
                            \le A^{-.0002+o(1)}
$$
其中任意小幂可取得充分小。此处若把 $c$ 在 (3) 中扩大为含任意 $A$ 的因子，或只逐个估计 Ramanujan 和再取绝对值，上述推断都不成立。

对 $|j|>S A^{.0001}$，由 $\widehat w_2$ 的快速衰减先取足够多阶，所有标签及模数只在固定幂内，故总和可忽略。其余 $j$ 展开 (9) 的四个互异标记，恰得 (2)。合并 (3)–(5)，得第 1 节的充分性。

## 6. 复验

[check_406.py](check_406.py) 用高斯整数检查 3,000 组四次展开、2,053 组符号平均与 42,000 组双轴扣除。对四标记的单位差值复算 11,500 组，另核 191,970 组相位、3,253 组提升及 16 个尺度端点。

`python -B -X utf8 collab/codex/check_406.py` 包括七个模块的 57 条局部定理。在锁定 Lean 4.36.0 和 Mathlib 下无警告通过，公理均在标准三项以内。新增 [DistinctFourth.lean](DistinctFourth.lean) 七条，包括 (4) 的吸收不等式、四次方归一化、(8) 及两个频段的指数。没有用有限检验代替 (2)。
