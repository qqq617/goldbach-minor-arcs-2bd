# 在两次变换中一起计算公因子和放大素数

## 1. 要改进的混合平方和

[463 式 (1)](463-best-dilation-at-each-of-the-remaining-samples.md) 的一项来自 [439 式 (11)](439-keeping-both-dilation-primes-inside-the-spectral-square.md) 中的 $T^2/S^3$。在 [438](438-a-smooth-first-column-and-arbitrary-second-coefficients.md) 中第二列完全任意，换层后只变换了第一列。以下利用 439 的逆元相位对第二列也作变换。先给出后续所需的具体目标。各尺度和倒数有固定幂界，$\lesssim$ 容许任意预定的小幂，光滑帽和低谱高度的选择见 [462](462-the-order-of-cutoffs-in-the-balanced-box.md)。令
$$
 S\ge A^{c_0},\quad s\asymp S\ \text{为固定素数},\quad P=1
       \ \text{或}\ P\ge A^{c_0},\qquad B=1\ \text{或}\ P,
 \qquad P^8\lesssim S,\qquad 1\le R,\qquad P^{3/2}R\lesssim S^{3/4}.
$$
$c_0>0$ 固定，$a,b$ 分别为 $(P,2P],(B,2B]$ 内的素数，当相应尺度等于 1 时只取整数 1。要求 $(a,b)=1$。令 $0<|r|\lesssim R$，取固定整数 $v$，只取 $(vr,b s)=1$ 的标签。对任意模长 $\le1$ 的系数（允许随 $s,v$ 变动）记
$$
  C_s(m)=\sum_{a,b,r} z_{a,b,r}\,\mathrm e_{b s}(a m\overline{v r}),
                  \qquad K=P B R.                                  \tag{1}
$$
所有共同光滑权和系数必须与第二枚层素数 $t$ 无关。以下 $Q=st$，$t\asymp S$ 为不等于 $s$ 的素数。两谱列在 438 第 1 节的低位 Maaß 尖点谱、归一化和光滑帽下，目标为
$$
 \begin{aligned}
 &\frac1{S J T K}
   \sum_t\sum_f^{V_0}
   \left|\sum_{(j,Q)=1}F(j/J)\lambda_f(j)
                 \sum_m G(m/T)C_s(m) R_f^{(Q)}(m)\right|^2\\
 &\hspace{40mm}\lesssim
                       1+\frac{P^{3/2}T}{S^{7/4}},\\
 &\hspace{18mm} 1/2\le J\lesssim S,\qquad
                   S^{3/2}\lesssim T\lesssim S^2.                    \tag{2}
 \end{aligned}
$$
在很短的块仍可直接用 438。本篇只证两种方向的加性相位估计。在 (2) 右端要求的是平方和，不对 $A$ 作平均。

## 2. 分母中的素数没有约掉

给定与 $s$ 互素的 $d_0$，取 $u\asymp U,\ s\nmid u$。所有标签可作任意删减，允许任意有界权。对 $(b,d_0 u)=1$ 的部分，取下列任一方向的频率
$$
         \frac{w_b a u\overline r\bmod b s}{b s},\qquad
         \frac{w_b r\overline{a u}\bmod b s}{b s},\qquad
                 (w_b,b s)=1 .                                    \tag{3}
$$
$w_b$ 可依赖 $b$，不依赖 $a,u,r$。记频率为 $\xi$。在任意长为 $O(M)$ 的整数区间，$M\gtrsim1$，有
$$
       \sum_m\left|\sum_{a,b,u,r} z_{a,b,u,r}\mathrm e(m\xi)\right|^2
           \lesssim (M+B^2 S)\,K U (1+P U R/S).                     \tag{4}
$$
分数均已既约，因此相等的频率必有相同的 $b$。再降至模 $s$，两个方向均需
$$
                a u r'\equiv a'u'r \pmod s .                       \tag{5}
$$
固定 $a,u,r'$ 后，$a'u'r$ 至多有 $\lesssim 1+P U R/S$ 个整数值，每个值非零，故可按除数界拆分。合计 $b$ 给出 $\lesssim K U(1+P U R/S)$ 个碰撞对，允许 $P=1$ 或 $B=1$。两个不同频率的圆周间距至少为常数乘 $1/(B^2S)$，因为两分母都含 $s$。先合并相等频率，合计系数平方由碰撞数控制。对其余不同频率之差用几何和界与 $2|zz'|\le |z|^2+|z'|^2$，按间距分壳求和即得 (4)。若 $b$ 固定，间距可改为常数乘 $1/(BS)$，且碰撞数上界中 $K$ 可换为 $P R$。若再固定 $a$，$K$ 可换为 $R$，$P U R/S$ 可换为 $U R/S$。

## 3. 分母约为 $s$ 时的重数

设 $B=P>1$ 且 $b\mid d_0u$。原方向的相位为
$$
        \mathrm e_s(m\,a(d_0u/b)\overline{v r}),
$$
对偶方向为
$$
        \mathrm e_s(m\, w r\overline{a(d_0u/b)}),
                \qquad (w,s)=1 .                                   \tag{6}
$$
这里 $w$ 与 $a,b,u,r$ 无关。两个方向都满足 (4)，并可把 $B^2 S$ 换成 $S$。先分 $b\mid d_0$ 的有限种选择，固定每个 $b$，应用上节的乘积计数。再看 $b\nmid d_0,\ u=b u_1$。有项时 $u_1\asymp U/P\gg1$。合并 $b$ 后每个 $a,u_1,r$ 的系数至多 $O(P)$。模 $s$ 中按 (5) 用 $u_1$ 替代 $u$，故碰撞对加权合计至多
$$
          \lesssim P^2\cdot P(U/P)R(1+U R/S)
                     \le K U(1+P U R/S).
$$
这一步不要求 $u$ 平方自由。

## 4. 两处用法

* 取 $U=1,u=1,d_0=d$，其中 $(d,s)=1$。只要 $Y\gtrsim P^2 S$，由 $P R\lesssim S^{3/4}$ 得
$$
                       \sum_{m\asymp Y}|C_s(d m)|^2\lesssim Y K .     \tag{7}
$$
* 在换层后的 [285 式 (9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 中，原第二列指标是 $d b_2 u m$。取 $d_0=d b_2$。若 $s\nmid d_0u$，第 2–3 节的原方向即可应用。在 $U\le U_0=S^{1/4}/\sqrt P$ 上有 $P U R\lesssim S$。若模数未约且 $b$ 不整除本原层 $C$，对偶方向的额外单位含 $W_C=C/(s,C)$，取 $w_b=\pm v\overline{d b_2 W_C}\bmod b s$。若模数已约，对偶方向取 $w=\pm v\overline{W_C}\bmod s$。这些都是 (3) 或 (6) 所允许的单位。$s\mid d_0u$ 和本原层含 $b$ 的情形需另计。

## 5. 复验

[程序](check_464.py) 枚举 77,400 个标签，含由 $u$ 约分的 3,996 个和由 $d_0$ 约分的 5,220 个。两个方向共核对 91,628 个圆周间距、472,880 个碰撞对。[DilationPhaseSpacing.lean](DilationPhaseSpacing.lean) 五条局部定理核对两方向的交叉乘积、约分、重数和 $U_0$ 的长度。未将 (2) 作为前提。
