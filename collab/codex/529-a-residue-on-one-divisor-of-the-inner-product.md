# 只在内列的一个因子上指定剩余类

## 1. 第二次平方

在 [417 第 4 节](417-a-marked-prime-in-any-short-product.md) 中改变标记。把一枚左素数 $p$ 与第一份右内列中的一个因子 $r$ 合成 $s=pr$。固定外位置时只知道 $p$ 的类，未必知道 $s$ 的类。下面给出相应的独立估计。

逐个取充分大的正整数 $A$。各尺度及倒数为 $A$ 的固定幂以内，$\lesssim$ 允许任意固定小幂损失，$\asymp_{\log}$ 允许固定次对数幂。设 $C=DS,\ D\ge 1,\ S$ 大于 $A$ 的某个固定正幂，
$$
 C^2\asymp_{\log} AFH,\qquad 1\le G\lesssim F,\qquad
 S^{7/25}\lesssim H\lesssim S,\qquad F^2\lesssim B\lesssim S .
$$
取整数 $\delta\ge1$，一张有位置的正整数表 $(p,r)$，$p\asymp B,\ s=pr\asymp S,\ (s,A)=1$，每个 $s$ 的重数至多除数级。$p,r$ 都不必是素数。设 $|\lambda_{p,r}|\lesssim1$，$w_1,w_2$ 为正半轴紧支非负光滑帽，$\psi$ 为实轴紧支光滑帽，允许 $\psi(0)\ne0$。各固定阶导数允许固定对数幂。记
$$
 \begin{aligned}
 W={}&\sum_{g\asymp G}\sum_{(c,d)=1} w_1(c/C)w_2(d/D)
    \sum_{i\bmod \delta g}
 \left|\sum_{\substack{p,r:\ p\equiv i\bmod\delta g\\
                       (s,cg)=1}}\lambda_{p,r}
    \sum_{a\ne0}\psi(a/H)\mathrm e_c(Ag a\overline{ds})\right|^2 ,
       \qquad {\cal D}=D^2 S^3/G .
 \end{aligned}
$$
$g,c,d$ 均正，允许只取部分 $g$。用 [295 式 (3)](295-two-cusp-product.md) 的两尖点估计，得到
$$
 \boxed{\displaystyle
 \frac W{\mathcal D}\lesssim
       \frac{F^2 H}S+\frac{F H^2}C+
       \frac{F H^{3/2}\sqrt S}D
                    \left(1+\frac{\sqrt{AF}}{S^2}\right)^{1/2}.}     \tag{1}
$$
关键是保留 $p$ 的类到展开之后。若去掉这个类，两个不同的标记也要按所有 $g$ 付费。

## 2. 合并两个位置

展开平方，第二个位置记为 $(p',r')$，$t=p'r'$，写
$$
   m=(s,t),\qquad s=m u,\quad t=m v,\qquad Q=m u v,\quad k=a v-b u .
$$
$(u,v)=1$，两个频率为 $a,b\ne0$。因 $s\mid Q,\ t\mid Q$，合并后的相位为
$\mathrm e_c(A g k\overline{dQ})$，且 $(Ag,Q)=1$。$p\equiv p'\bmod\delta g$，不要求 $s\equiv t\bmod g$。取 $m\asymp M$。

* 先忘掉 $g$，有 $\lesssim S^2/M$ 对。确实对每个 $m$ 只须数两个 $m$ 的倍数，再按 $s,t$ 各自的重数放宽。
* 若 $p\ne p'$，每对只允许除数级多个 $g$。若 $p=p'$，按所有 $G$ 付费，但 $p\mid m$，故 $M\gg B$，有 $G\lesssim\sqrt M$。

所以有 $g$ 的位置数统一为 $\lesssim S^2/\sqrt M$。第二种情形中还保留 $S^2G/M$ 的原界。$k=0$ 时每对只有 $O(Hm/S)$ 个频率对，因 $a=u n,\ b=v n,\ n\ne0$。两类都用 $G S^2/M$，乘上 $CD$，除以 $\mathcal D$ 后至多 $\lesssim G^2H/S$。

$k\ne0$ 时在 $d$ 上 Poisson，几何因子为
$$
 \frac D c\sum_{j\in\mathbb Z}\widehat w_2(jD/c)
                    S(A g k\overline Q,j;c),\qquad (c,Q)=1.         \tag{2}
$$
此处 $S(\cdot,\cdot;c)$ 是 Kloosterman 和。$j=0$ 用 Ramanujan 和以及
$\sum_{c\asymp C}(A g k,c)/c\lesssim1$。按总位置数 $\lesssim S^2$ 和每个位置 $\ll H^2$ 个频率对，费用是 $\lesssim DH^2 S^2/\mathcal D=G H^2/C$。$|j|$ 大于 $S$ 乘任意小幂的部分由快速衰减付清。

## 3. 共同因子与非零补全

取 $|j|\asymp J,\ |k|\asymp K$，符号各自固定，$1/2\le J\lesssim S$，
$D_1=H S/(M K)\gg1$。将 $a,b$ 两个帽按 $k$ 合并为 $\beta_k$。给定 $a$，短差只容许 $O(1+H/D_1)$ 个 $b$，给定 $k$，两解之差沿 $(u,v)$，所以重数为 $O(1+MH/S)$。于是
$$
 \|\beta\|_2^2\lesssim H^2(1+MH/S)(1/H+1/D_1).
$$
令 $\theta=7/64$。由 $D_1\ll HS,\ (HS)^{2\theta}\lesssim H$，
$$
                D_1^\theta\|\beta\|_2\lesssim H\sqrt M .           \tag{3}
$$

用 295 式 (3)，该处 $(a,r,s)=(Ag,Q,1)$，两列长度为 $J,K$。此处要求 $(Ag,Q)=1$，对 $(A,c)$ 或 $(g,c)$ 不另加条件。Bessel 自变量的平方尺度为
$$
 \frac{A G K J}{Q C^2}
      \asymp_{\log} \frac G F\cdot\frac J S\cdot\frac1{D_1}.
$$
如 [475 第 3 节](475-keeping-the-second-right-factor-in-the-level.md)，以自变量和 $j/J,k/K$ 表示 $c/C$，对后两者作光滑分离。分离后固定位置在 (2) 中有因子 $D\sqrt Q$。对任意给定的小幂预算，先将 $J/S$ 截于足够小的幂，再按 295 所需有限阶选分离衰减。用 $J^{1/2}(S/J)^\theta\lesssim S^{1/2}$ 及 (3)，该位置的界至多
$$
 \begin{aligned}
 &\lesssim D\sqrt Q\,\sqrt S\,H\sqrt M\,(F/G)^\theta
      (1+\sqrt{AF}/Q)^{1/2}(1+JK/Q)^{1/2}\\
 &\lesssim D S\sqrt S\,H^{3/2}\sqrt M\,(F/G)^\theta
                         (1+\sqrt{AF}/S^2)^{1/2}.
 \end{aligned}
$$
这里 $Q\asymp S^2/M,\ JK/Q\lesssim H$。位置计数 $S^2/\sqrt M$ 正好支付末行的 $\sqrt M$。除以 $\mathcal D$，用 $G(F/G)^\theta\lesssim F$，合回各段即得 (1)。这一步允许两列共同有大因子，也允许 $s=t$ 但 $k\ne0$。

## 4. 可用的指数

令 $\log_A(C,F,H,S)=(q+f,f,h,\sigma)$ 至 $o(1)$，$h=2q+f-1$。则三项的指数依次为
$$
 \boxed{\displaystyle
  2f+h-\sigma,\quad 2h-q,\quad
  \max\{q+f+3\sigma/2-1+h/2,\quad
                 q+5f/4+\sigma/2-3/4+h/2\}.}                       \tag{4}
$$
例如 $q=.5625,\ f=.010,\ h=.135,\ \sigma=.210$ 时为 $-.055,-.2925,-.0025$。若只将 $.15$ 的左因子放入内和，首项是 $+.005$。

[程序](check_529.py) 枚举 1,524 个位置，260 个不满足全乘积同余，另核 55,188 个逆元相位、13,528 个短差平方界及 7,776 组归一化。[MarkedPartOfAnInnerProduct.lean](MarkedPartOfAnInnerProduct.lean) 的 9 条定理检查合并、重合、归一化及指数。运行 `python -B -X utf8 collab/codex/check_529.py`。两尖点输入和 (1) 的解析推导未形式化。
