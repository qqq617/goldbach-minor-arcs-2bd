# 本原乘法特征上的有理数大筛与第一盒的有符号和

## 1. 一张有理数表

取 $Q,C,V\ge1$，$Y=\max(3,Q)$，$1\le v\le Q$，$0<|k|\le v/V$，$(k,v)=1$。令 $b_{v,k}$ 为任意复数，$D_j=C_0 j!(C_1\Lambda)^j$ 用 [571 第 3 节](571-primitive-components-at-prime-powers.md) 的常数。乘法特征在非单位上取零。则
$$
 \boxed{\displaystyle
 \sum_{c\le C}\sum_{\chi\bmod c}^{*}
  \left|\sum_{v,k} b_{v,k}\chi(k)\overline{\chi(v)}\right|^2
 \ll (1+\log Y)^2\left(C^2+\frac{Q^2}V\right)
   \sum_v \tau(v)^2 D_{\omega(v)}\sum_k |b_{v,k}|^2 .}              \tag{1}
$$
星号限本原特征。$\tau(v)$ 是除数个数，带特征作自变量时 $\tau(\chi)$ 表示 Gauss 和。

先对 $x\bmod c$ 的单位类取
$$
             L_c(x)=\sum_{(v,c)=1}\sum_k b_{v,k}\mathrm e_c(k x\bar v).
$$
如 [573 第 2 节](573-even-moments-for-integer-denominators.md)，用 $y=x+jc,\ 0\le x<c,\ 0\le j<V$ 代表，互反后为
$\mathrm e_v(-k y\bar c)\mathrm e((kV/v)y/(cV))$。在 $y/(cV)$ 上乘固定的光滑紧支截断，在 $[0,2]$ 等于 1。实模式的 Fourier 系数有一致可积包络。除出包络后，有限斜率上的每项系数至多 $|b_{v,k}|$ 乘绝对常数。由 $(k,v)=1$，各个 $v$ 上补零到非有限斜率后是本原分量。每个 $k\bmod v$ 的重数至多 3，故平方均值 $\ll\sum_k|b_{v,k}|^2$。以形变 $\operatorname{diag}(\sqrt V,1/\sqrt V)$ 和半径 $\sqrt5 C\sqrt V$ 对本原方向 $(c,y)$ 用 571 式 (2)，对实模式用积分三角不等式。每个 $x$ 的代表至少有 $V$ 个，除以 $V$ 后得到 $\sum_{c\le C}\sum_x^*|L_c(x)|^2$ 满足 (1) 右侧。

对本原 $\chi$，
$$
 \sum_x^*\overline{\chi(x)}\mathrm e_c(jx)=\tau(\bar\chi)\chi(j),
                    \qquad |\tau(\bar\chi)|^2=c .
$$
单位频率换元即可。若 $(j,c)>1$，在单位群到模 $c/(j,c)$ 的单位群的映射核上，$\chi$ 非平凡，否则由该映射满射便从真因子诱导。以核中某个特征值不为 1 的单位乘 $x$，加性相位不变，和为零。再对全部 $j$ 作加性 Parseval 得模方公式。模 1 直接成立。因此 $L_c$ 的乘法变换为 $\tau(\bar\chi)$ 乘 (1) 中的内和。在单位群 Parseval 中只保留本原项，因 $c/\varphi(c)\ge1$，即得 (1)。

## 2. 两枚素数上的差

$S\le s,t\le 2S$ 为不同素数，$0<|a|,|b|\le H_0<S/4$。设
$$
         v=s t,\qquad k=a t-b s,\qquad
 D_B(\chi)=\sum_{s\ne t,a,b} B_{s,t,a,b}\chi(k)\overline{\chi(v)} .
$$
有 $(k,v)=1$，特别是 $k\ne0$。给定 $(v,k)$，至多两种有序分解，每种中由 $k\bmod s,t$ 恢复 $a,b$。取 $Q=4S^2,\ V=S/(2H_0)$，故对任意联合系数有
$$
           \boxed{\displaystyle
   \sum_{c\le C}\sum_\chi^*|D_B(\chi)|^2
       \ll_\epsilon S^\epsilon(C^2+S^3 H_0)
                              \sum_{s,t,a,b}|B_{s,t,a,b}|^2 .}       \tag{2}
$$
这里只用到 $D_2$。

## 3. 回到第一盒

在 [574 式 (2)](574-removing-repeated-sample-columns.md) 全部标签 $\mathcal I$ 上取指示 $E_c$。按 [554 第 1 节](554-completing-every-solution-of-the-congruence.md)，记共同帽为 $\beta_{s,a}=\psi_s(a/H)$，置 $B_{s,t,a,b}=\beta_{s,a}\overline{\beta_{t,b}}$。快速衰减的尾可先在 $H_0=H A^\delta$ 截去，$\delta>0$ 任意充分小且固定，或分倍区间求和。将 $W_c$ 中同一 $s$ 的平方合计减去，余下为 $U_c$，非单位点仍补零。由 554 第 3 节的补零 Poisson 及除数界，单位点上所减部分 $\lesssim S H$。其样本配对除以 $\mathcal D$ 至多
$$
                 \lesssim C N S H/\mathcal D=H/S .
$$
而 $U_c$ 满足 [577 式 (1)](577-joint-frequency-masks-on-the-sample.md)。这些估计用原帽，截尾误差可作任意负幂。

写 $\chi=\chi_u\chi_r$，变换取 $\widehat U_c(\chi)=\sum_x U_c(x)\overline{\chi(x)}$。由 577 式 (2)，可删去任一侧为主特征的项。两侧均非主时 $\chi$ 本原，由第 1 节和样本公式，
$$
 \begin{aligned}
       \widehat U_c(\chi)&=\tau(\bar\chi)\chi(A)D_B(\chi),\\
       \widehat E_c(\chi)&=\sum_{(l,g)\in\mathcal I}
          \overline{\chi_u(-\bar l)}\,\overline{\chi_r(g)}\,\chi_r(u-lg).
 \end{aligned}
$$
$s$ 或 $t$ 整除 $c$ 的项在 $D_B$ 中自动为零。令 $\mathcal M_c$ 为本原特征中满足 577 式 (3) 者，所用的模长为
$$
     |X|=\sqrt{c/C}\, |D_B(\chi)|/(S H),\qquad
     |Y|=|\widehat E_c(\chi)|/\sqrt N .
$$
于是第一盒的一条充分条件为对某个固定 $\eta>0$，
$$
   \boxed{\displaystyle
    \Re\sum_{c\in\mathcal C}\frac1{\varphi(c)}
       \sum_{\chi\in\mathcal M_c}
          \tau(\bar\chi)\chi(A)D_B(\chi)\overline{\widehat E_c(\chi)}
                       \ \le\ O(\mathcal D A^{-\eta}) .}           \tag{3}
$$
只需单侧上界。用 (2) 和样本二范数对绝对值做 Cauchy，在 $\mathcal D$ 单位下仍为 $H/\sqrt S$，中心处差 $.0025$。式 (3) 待证。

[程序](check_578.py) 对 261 个本原特征核对相位及变换，含 4,404 项非单位频率，另以全体特征还原配对。[RationalDifferencesInPrimitiveCharacters.lean](RationalDifferencesInPrimitiveCharacters.lean) 检查 9 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_578.py`。解析证明待独立复核。
