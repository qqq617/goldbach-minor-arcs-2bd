# 在原有的稀疏层集上合计非零行列式

## 1. 所用尺度

沿用 [450 式 (1)](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 的逆元列 $C_1,C_2$ 及导数约定。取 $S\ge A^{c_0}$，$c_0>0$ 固定，正整数 $p,q_0\asymp S$，允许对数幂或任意小幂伸缩。设
$$
 \begin{gathered}
    1\le R\le X=vR,\quad X\lesssim\sqrt S,\qquad
    Y=T/S\gtrsim1,\quad |\kappa| T\lesssim pX,\quad\kappa\ne0,\\
    \mathscr T\subset\{t\asymp S\},\quad \#\mathscr T\lesssim P=S/G,\quad
                       1\le G\le S .
 \end{gathered}
$$
取正整数 $\ell$，非零整数 $m$，范围为 $\ell\lesssim L_0,\ |m|\lesssim M_0,\ L_0 M_0\lesssim Y^2$。对 $c=q_0 t\ell$ 考虑
$$
 \begin{aligned}
 \mathcal N={}&\frac1{P T^2R}\sum_{t\in\mathscr T}\sum_{\ell,m}
 \sum_{\alpha\bmod c}^*\sum_{\substack{uw-ik=cm\\u\equiv\alpha i,\ k\equiv\alpha w\bmod c}}
                 C_1(i)\overline{C_2(k)}
       W_{t,\ell,m}(i/T,k/T,u/T,w/T).
 \end{aligned}                                                       \tag{1}
$$
$i,k\asymp T$ 为正整数，$|u|,|w|\lesssim T$，$W$ 为归一化光滑权，可含任意依赖 $t,\ell,m$ 的有界系数。$C_1,C_2$ 的标签权对整个和共用。则
$$
 \boxed{\displaystyle
       |\mathcal N|\lesssim
       \frac YR+
       \frac{Y^2}{T}\sqrt{1+G/Y}\,
                   \sqrt{T(1+X/R^2)+X^2R^2}.}                     \tag{2}
$$
不要求 $t$ 与 $q_0,\ell$ 互素，也不对 $\mathscr T$ 的分布另设条件。

## 2. 两次本原限制

$u,w\ne0$，因为 $i,k\lesssim S^{3/2}<c$ 且 $\alpha$ 可逆。先明确排除两条轴。后面若只对一个非零坐标求和，会在反演后补回另一条轴，第 3 节说明如何处理。

按 [354 第 4 节](354-a-determinant-after-two-fourier-transforms.md)，令
$$
 D\mid c,\quad b,d\mid c/D,\quad
 k_*=(c/D,bd),\quad K=D k_*,\quad
 \Delta=D b d/k_*,\quad B=D b,\quad C=D d .
$$
两向量模 $c/D$ 各自本原时可逆比例唯一，提升到 $c$ 的重数 $\varphi(c)/\varphi(c/D)$。对两本原条件分开反演，故权为 $\mu(b)\mu(d)\varphi(c)/\varphi(c/D)$，绝对值至多 $D$。写
$$
        i=B I,\quad w=B W',\quad k=C J,\quad u=C U',\qquad
        K\Delta=BC.
$$
反演后的约束为 $(c/K)\mid U' W'-I J$，故
$$
       m=\Delta m',\quad U' W'-I J=(c/K)m'.                          \tag{3}
$$
若 $B>C$，同时交换 $i,k$ 及 $u,w$，$b,d$ 也交换。两逆元列共轭后互换并改 $\kappa$ 的符号即可。可设 $B\le C$。

## 3. 轴、标签与尺度

对交换以后的 $U'$ 分正负和倍区间，记 $|U'|\asymp U\lesssim T/C$。为在 [450 式 (1)](450-completion-on-a-hyperbola-with-a-sparse-determinant.md) 中使用完整的 $W'$ 和，可以加入再减去 $W'=0$。在此轴上 $ik=-cm$，每个固定的 $t,\ell,m$ 只有除数个正因子对，原 $u$ 坐标至多 $\lesssim T/C$ 个选择。每份权至多 $\lesssim D R^2$，$D\le C$，$D,b,d$ 各只有除数个选择。合计轴项的绝对值至多
$$
            \lesssim Y^2 R/T = YR/S\lesssim Y/R ,
$$
用 $R^2\lesssim S$。此步在反演**以后**作，不能仅用原来有单位比例就把反演后的轴逐项置零。

为分开可变的 $W_{t,\ell,m}$，对四个实坐标在略大的盒子上用 Fourier 展开并加共同外帽。各频率的系数可依赖 $t,\ell,m$，对所有位置有共同可求和的上界，乘上后续所用固定次频率幂仍可求和。可先将小幂内的支撑、导数、截断损失取足够小。这样每份新的光滑权对所有位置共用，留下的标量系数仍 $\lesssim1$。

固定 $D,b,d,K$，作精确分解
$$
 \begin{gathered}
 r_0=(K,q_0),\qquad \tau=(K/r_0,t),\qquad \ell_0=K/(r_0\tau)\mid\ell,\\
 a=\ell_0\Delta=\frac{BC}{r_0\tau},\qquad
 \sigma=q_0/r_0,\qquad n=(t/\tau)(\ell/\ell_0)m'.
 \end{gathered}
$$
$K\mid q_0t\ell$ 足以推出所列整除，允许公共素因子和高赋值。于是 (3) 右侧恰为 $\sigma n$。对固定 $\tau$，令 $P_\tau=\#\{t\in\mathscr T:\tau\mid t\}$，略去空集。因为 $m'\ne0$，一个 $n$ 至多来自除数个三元组。故在 450 式 (2) 第一行可取
$$
         M=P_\tau Y^2/a .
$$
在第二行固定 $t$，将 $t/\tau$ 并入 $\sigma$，则可取 $M=N=Y^2/a$。若非空而上式在小幂内小于 1，按 1 计。这些放宽只用于计数，条件 $k_*=(c/D,bd)$ 等保留在系数里。

## 4. 合计两种补全费用

置
$$
          Z=\sqrt{T(1+X/R^2)+X^2R^2}.
$$
450 第一行中 $\rho\le|\kappa| C/p$，从而 $\rho X U\lesssim|\kappa|T X/p\lesssim X^2$，根式至多 $\lesssim Z$。乘上 $D/P$，用 $D/B=1/b$，一组非空参数的费用至多
$$
     \lesssim\frac{Y^2 Z}{P T}\frac1{b a}
        \left(P_\tau+\sqrt{\frac{P_\tau T}{Y^2}}\sqrt{\frac aC}\right).
                                                                        \tag{4}
$$
关键是
$$
      r_0\tau\mid D b d,\qquad
      \frac1{b a}=\frac{r_0\tau}{D b d}\frac1{D b},
      \qquad \frac aC=\frac{D b}{r_0\tau}.                            \tag{5}
$$
固定 $r_0,\tau$，$K\mid D b d$ 只有除数个选择。将 $D b d$ 按 $r_0\tau$ 的倍数合计，乘积只需取到固定幂，每个乘积的分解为除数个。于是 $r_0\tau/(D b d)$ 的总和 $\lesssim1$。$r_0\mid q_0$ 也只有除数个。第一项剩下 $\sum_\tau P_\tau\lesssim P$，第二项用
$$
       \sum_{\tau\lesssim S}\sqrt{P_\tau/\tau}\lesssim \sqrt P .
$$
所以 (4) 合计用 $T/(PY^2)=G/Y$ 得 (2) 第二项。全程用 $\mathscr T$ 的实际倍数个数。

大除数部分按上述约定固定 $t$，先不计外面的 $1/P$。450 第二行乘 $D$ 后至多
$$
     \lesssim\frac{Y}{b R\sqrt a}
           \left(\frac1C+\frac1{\sqrt a}\right)
           \lesssim \frac{Y}{b a R},
$$
用 $p\asymp S$ 及 $a\le BC\le C^2$。仍按 (5) 合计，$\tau\mid t$，再平均 $t$ 得 (2) 第一项。

## 5. 复验

[SparseDeterminantCosts.lean](SparseDeterminantCosts.lean) 的五条局部定理核对行列式分解、(5)、变动的 $\tau$、相位分子和共振项的尺度，依赖限于 `propext`、`Quot.sound`、`Classical.choice` 的子集。[脚本](check_452.py) 验证 10,919 个非零行列式的可逆比例重数与两次反演一致，又核查 26,548 组分解，含 8,763 组 $\tau>1$，3,516 组 $(b,d)>1$。以上没有对 (2) 的解析部分作形式化证明。
