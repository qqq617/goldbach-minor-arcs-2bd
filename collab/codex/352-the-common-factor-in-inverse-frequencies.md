# 逆元相位分母的公因子与平方自由层

## 1. 目标和固定除数

设 $s\asymp S$、$v\ge1$ 均平方自由，$(s,v)=1$，取
$$
    S^{1/7}\lesssim R\lesssim \sqrt S,\qquad X=vR\lesssim S,\qquad
                            S\lesssim T\lesssim S X .
$$
沿用 [349 第 1 节](349-inverse-twists-with-a-squarefree-modulus.md) 的光滑条件、谱高、$\lesssim$ 和 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的 $\mathscr A_\pi,\langle\ \rangle_Q$。在 $Q=st$ 上对平方自由的 $t\asymp S,\ (t,sv)=1$ 的任意子集求和。设 $a=\pm1$，
$$
 C_s(m)=\sum_{\substack{0<|r|\lesssim R\\(r,s)=1}}
               z_r\,\mathrm e_s(a m\overline{v r}),\quad
        |z_r|\le1,\qquad c_m=H(m/T)C_s(m)
$$
对 $t$ 共用。这次不要求 $XR\lesssim S$。书面估计为
$$
 \boxed{\displaystyle
  \sum_t\left\langle\mathscr A_\pi(c;T R)^4\right\rangle_{Q}
        \lesssim W+\frac{S^2 R}{T},\qquad
           W=\max(Sv^2,S^{3/7}X^2).}                              \tag{1}
$$
改进来自第二次变换后不同分母的最小公倍数，以及对 [342](342-one-original-column-and-one-transformed-column.md) 中共同公因子的保留。最小公倍数的改进只用于相位间距。单项的实际变换长度仍可能带 $X^2$。

先取平方自由 $b_0$，$(b_0,sv)=1$，以及正整数 $d_*$ 满足
$$
           b_0\le d_*\lesssim R,\quad Y\gtrsim S,\quad d_*Y\lesssim S X .
$$
沿用 349 式 (2) 中 $B_n$（将 $R_0$ 换成 $R$），即两个长 $Y$、带 $C_s(d_* j)$ 的光滑列的乘法卷积除以 $Y R$。先证
$$
       \sum_{t\asymp S,\ b_0\mid t}\sum_f
        \left|\sum_n B_n R_f^{(st)}(n)\right|^2\lesssim W'=W/b_0 .   \tag{2}
$$
这个和允许去掉 $t$ 的其余限制。由 349 式 (3)，因 $d_* R\lesssim S$，有 $\sum|B_n|^2\lesssim1$。按 349 第 2 节乘以 $\asymp W/S$ 的提升因子，固定层的 $s b_0$ 部分，余下的层变量长 $W'$。记
$$
 L_0=\frac{Y^2}{S W}\lesssim d_*^{-2}\min(R^2,S^{4/7}).
$$
$L_0\le 1$ 用普通谱大筛。其余情形换层条件仍成立，特别是 $L_0\lesssim W'$ 且 $d_*\lesssim S^{2/7}$。几何参数 $Z$、换层后的谱高 $V\ge1$ 和层 $P$ 满足
$$
 P=s b_0 l,\qquad l\asymp_{\log} L_0/Z,\qquad
          \Omega=V^2/Z,\qquad P V^2\asymp_{\log} Y^2\Omega/W' .
$$
$E=V^{-2}\sum_f^{V,*}|\sum_n B_n R_f^{(P)}(n)|^2$，低位双平凡来源按 349 扣回。归一化 Mellin 模式并入两帽。用
$$
 \begin{gathered}
 b=(l,v),\quad b_s=(l,s),\quad l_v=(l,v^\infty),\\
 \mathfrak b(l)=l_v\prod_{\ell\nmid v}
            \ell^{\lfloor\operatorname{ord}_\ell(b_0 l)/2\rfloor},
 \qquad
 \mathfrak c(l)=\prod_{\ell\mid v,\ \ell^2\mid l}\ell^2,\qquad
 \mathcal B(l)=b b_s+\mathfrak b(l)+\mathfrak c(l)
 \end{gathered}
$$
（乘积取素数）。则
$$
                    \sum_l \mathcal B(l)\lesssim L_0/Z.             \tag{3}
$$
第一项按 $sv$ 的除数计数，第三项按 $v^2$ 的除数计数。第二项分离 $l_v$，可取的 $v$-光滑数只有 $A^{o(1)}$ 个，随后对 $k^2\mid b_0 l/l_v$ 用 $k$ 作权。因 $b_0$ 平方自由，$k^2/(k,b_0)$ 整除 $l/l_v$。所得和只多 $\sum_{k\le A^{O(1)}}(k,b_0)/k\lesssim1$，由调和和和除数界得到。

按 [343 式 (4)–(5)](343-the-fourth-moment-with-a-common-divisor.md) 的核合计，足证
$$
             L_0 E\lesssim W'\mathcal B(l)V(1+\Omega+V/\Omega).      \tag{4}
$$
具体地，(3) 使右边除以 $L_0$ 再对 $l$ 合计至多 $W' V(1+\Omega+V/\Omega)/Z$。恢复 $V^2$ 后乘 343 第 2 节的核，$Z\ge1$ 时含 $V/\Omega$ 一项给 $W'\Omega(1+\Omega)^{-D}$，其余项及 $Z\le1$ 同文可和。

## 2. 同一个 $v$ 在两份分母里出现

沿用 342 第 1 节的 $C\mid P,\ D_0=P/C,\ b_i\mid D_1\mid D_0,\ Z_0\le D_0^{-1}$，及 343 式 (5) 的共同公因子写法。即 $u\asymp U$，$I_i=Y/(b_i U),\ D_i=d_* b_i u$，两列为
$$
 \mathcal U_{i,\pi}(u)=\frac1{\sqrt{I_i R}}\sum_j
        F_i(b_i u j/Y)\lambda_\pi(j) C_s(D_i j)
          =\mathcal P_{i,\pi}(u)+\mathcal V_{i,\pi}(u).
$$
$\mathcal P_i$ 为移线的极点，$\mathcal V_i$ 为对偶余项。固定局部选择及 $U$ 以后需估计
$$
 E_{\rm block}=
 Z_0 V^{-2}\sum_{\pi\ {\rm prim.}\ C}^{V,*} w_\pi
        \left|\frac1U\sum_{u\asymp U}\xi_u
                   \mathcal U_{1,\pi}(u)\mathcal U_{2,\pi}(u)\right|^2,
                \qquad |\xi_u|\lesssim1 .                          \tag{5}
$$
这是 [285 式 (6)–(9)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 在取三角不等式以前的形式，$\xi_u$ 保留公因子权和 $(u,C D_1)=1$。其余离散选择只有除数级。实相位的上界由 $D_i I_i\lesssim S X$ 给出。

对第 $i$ 列用 [338 式 (4)–(13)](338-small-denominators-in-the-inverse-twist.md)。在 $|r|\asymp M$ 的块上，把 $r$ 的符号并入 $a$，写
$$
 g=(aD_i,v|r|),\quad k_0=\frac{v|r|}{g w},\quad b_w=(v,w),
 \qquad B\asymp 1+\frac{D_i I_i}{s v M},\qquad B v M\lesssim X.
$$
这里 $w$ 收集 $v|r|/g$ 中指数严格介于 0 与本原层 $C$ 的相应指数之间的素数幂，$c_0=(C,k_0)$。所以 $b_w\mid b,\ b_w^2\mid l$，第二个结论用 $v$ 平方自由且 $(v,s b_0)=1$。对两列的任意两个 $w_1,w_2$ 亦有
$$
                         b_{w_1} b_{w_2}\le\mathfrak c(l).
$$

338 式 (10) 对偶相位的既约分母是 $k_0$。两个分母即使来自**不同** $u,\tilde u$，仍有
$$
   [k_0,\tilde k_0]\mid v[|r|,|\tilde r|]\ll v M^2,\qquad
             B/\delta_0\lesssim XR                              \tag{6}
$$
其中 $\delta_0$ 为不同相位的圆周间距下界，用 $B v M\lesssim X,\ M\lesssim R$。最后一式若将两个分母直接相乘，会得到 $X^2$。固定 $u$ 时，每个分母对应的 $r$ 只有除数个，因为 $g\mid aD_i$。这时允许先对 $g$ 分组。以下 $T'$ 表示一段对偶指标，$E_{T'}$ 表示 338 式 (13) 中合计过 Gauss 权的平方范数上界，亦含所需的一次谱参数导数。则
$$
 \boxed{\displaystyle
        E_{T'}\lesssim b_w R,\qquad
        T' E_{T'}\lesssim b_w\left(XR+\frac{X^2 C V^2}{I_i}\right).} \tag{7}
$$
确实，标签个数 $M_1\lesssim M b_w/w$，平凡 Cauchy 给
$w M_1^2(1+B)/R\lesssim b_w R$，因为 $B M\lesssim R$。用 (6) 和 338 式 (12) 另得
$$
   T' E_{T'}\lesssim (e b')^{2\theta-1} b_w (T'+XR).
$$
这里 $e,b'$ 是 338 式 (10) 的局部指标，$\theta=7/64$。按 342 式 (5) 之前的计算，$T'\lesssim e C' V^2 X^2/(b' I_i w^2)$，$C'/C\le w,\ e\mid w^2$。因 $4\theta<1$，代入即得 (7)。不同的 $u$ 一起处理时不用固定 $g$，(6) 保持不变，重复的相位按下节计数。

还需要 343 式 (8) 对单个 $u$ 的细化
$$
          E_{T'}\lesssim b+\frac{X}{\sqrt R}
                            \sqrt{\frac{I_i\mathfrak b(l)}{C V}} .   \tag{8}
$$
同一证明中固定 $g$，用 $k_0\asymp K=v M/(gw)$ 的间距 $K^{-2}$，在 $\Re z=1/2$ 和 $1/4$ 比较两次上界。需核对的局部条件是
$$
     \frac{M_1}{R}\frac{C c_0}{C'}
          \lesssim\frac{(v,w c_0)}{w}(C,w^2)\le\mathfrak b(l).
$$
第一步用 $w c_0\mid v|r|$ 及 343 第 3 节扭转再逆扭转的导子界。由于 $(v r,s)=1$，$w c_0$ 自动与 $s$ 互素。在 $\ell\mid v$ 处至多付 $l$ 在此处的全部幂。在 $\ell\nmid v$ 处，若 $\ell^\alpha\Vert w$，则只付 $\min(\operatorname{ord}_\ell C,2\alpha)-\alpha\le\lfloor\operatorname{ord}_\ell(b_0l)/2\rfloor$，其余处费用为 1。故 (8) 不需要 $X$ 比 $s$ 的所有素因子短。

## 3. 共同公因子的三个区间

以下先列出处理 (4) 的尺度关系，均由 $W$ 的两项给出
$$
     W\ge S,\quad W\ge S^{3/7}X^2,\quad
     W^2\ge S^{8/7}X^3,\quad W^3\ge S^{9/7}X^6,\quad
     L_0 X^2\lesssim S^{1/7} W/d_*^2 .                            \tag{9}
$$
第三式取第一式的 $1/2$ 次幂和第二式的 $3/2$ 次幂。$L_0 R\lesssim W'$，因为 $R\le X$ 且 $R\gtrsim S^{1/7}$。按 349 式 (3)，第 $i$ 列的原系数平方范数在 $u$ 上平均至多
$$
 \lesssim\min\left(R,\left(1+\frac{S b_i}{d_iY}\right)
                         \left(1+\frac{R d_i}S\right)\right)
                  \lesssim \min(R,b_i),\qquad d_i=(s,d_* b_i).
$$
这里先合并 $u j$，再用 $d_i\le d_* b_i,\ R d_*\lesssim S$。

**$U\ge S^{2/7}$。** 原列逐个 $u$ 使用 [285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md)，两个平方根范数的平均用 Cauchy。常数项用 $Z_0 b_1 R\le R$，长度项用 $Z_0 b_1 b_2 I_1 I_2/(C V^2)\lesssim W'/(\Omega U^2)$。乘 $L_0$ 即由 $L_0\lesssim S^{4/7}\le U^2$ 得 (4)。

**$S^{1/7}\le U\le S^{2/7}$。** 先估 (5) 中 $\mathcal U_1\mathcal V_2$ 的部分。仍用 342 第 3 节的两相位矩阵。记 $g_1=(d_* b_1,s),\ p_1=s/g_1$。同时撞在两相同频率上的三元组对数
$$
              \lesssim U R(1+U R/p_1)M b_w/w
$$
由先固定 $u,\tilde r$，再用 $u\tilde r\equiv\tilde u r\bmod p_1$ 及非零整数的除数界得到；第二相位在固定 $\tilde u$ 上的同分母重数至多除数级。第一坐标按模 $p_1$ 正交，第二坐标只对不同频率使用 (6)，相同的先合并。按 342 式 (7) 的归一化及 (7) 的长度估计，矩阵平方范数合计的上界满足
$$
 T'H_B^2\lesssim
   \frac{b_1}U(1+SU/Y)(1+d_* UR/S)\,b_w
                            (XR+X^2 C V^2/I_2).                    \tag{10}
$$
具体地，$(1+p_1/I_1)(1+UR/p_1)\lesssim b_1(1+S U/Y)(1+d_* UR/S)$，因为 $1\le g_1\le d_* b_1$，先展开再放宽。对偶的特征、局部标量和谱高导数按 342 第 3 节处理，$g$ 没有在 $u$ 外固定。

用 [330 式 (1)](330-a-matrix-form-of-the-spectral-sieve.md)。常数项如 342 第 4 节，按张量积取三角不等式，用原列平均及 (7)，除以 $V b_w$ 后至多 $R$。长度项为 $Z_0 I_1 T'H_B^2/(C V^2)$ 再乘一次 $V$。代入 (10)，用 $Z_0 b_2\le1$，可得此部分总费用除去 $V b_w$ 后至多
$$
 R+\frac{X^2}U (1+SU/Y)(1+d_* U R/S)
                        \left(1+\frac{Y R}{X P V^2 U}\right).       \tag{11}
$$
为核对 (4)，先不乘 $(1+d_* UR/S)$，对其余两括号展开，连同 $L_0 X^2/(U W')$ 依次有
$$
 \begin{array}{ll}
 \displaystyle\frac{L_0 X^2}{U W'}\lesssim\frac1{d_*},&
 \displaystyle\frac{L_0 X^2 S}{Y W'}
              \lesssim\frac{b_0 S X^3}{d_* W^2}\le S^{-1/7},\\[4pt]
 \displaystyle\frac{Y X R}{S W U^2\Omega}
              \lesssim\frac{X^2 R}{d_* W U^2\Omega}
              \lesssim\frac1{d_*\Omega},&
 \displaystyle\frac{X R}{W U\Omega}\lesssim\frac{S^{-3/7}}{U\Omega}.
 \end{array}
$$
这时 $UR/S\lesssim S^{-3/14},\ d_*\lesssim S^{2/7}$，所以补回遗漏的括号后四项仍至多 $\lesssim1+1/\Omega$。余下的 $\mathcal U_1\mathcal P_2$ 在下一节将第一列展开处理。

**$U\le S^{1/7}$。** 先取两列都是对偶余项。逐个 $u$ 用 342 第 4 节末的乘积大筛；仅在此处对 $u$ 的和直接取三角不等式。两份谱高依赖在同一个单位区间内处理，故常数项、长度项各只多一个 $V$。

常数项除以 $V$，可由 (7) 给 $\lesssim\mathfrak c(l) R^2$。若 $v\ge S^{1/14}$，则由 (9) 有 $L_0 R^2\lesssim W'$。若 $v\le S^{1/14}$，改用 (8) 和平方和不等式，常数项除以 $V$ 至多
$$
         \lesssim b^2+\frac{X^2 Y\,\mathfrak b(l)}{R P V}.
$$
因 $b^2\le b v\le b X,\ L_0 X\lesssim W'$，且
$$
       L_0\frac{X^2 Y}{R P V}
        \lesssim\frac{X^2 Y}{S b_0 R}\frac V\Omega
        \lesssim W'\frac V\Omega
$$
（用 $X^3/R=v X^2\le W$），符合 (4)。

长度项除去 $V\mathfrak c(l)$，由 (7) 取两次，利用 $Z_0/C\le1/P,\ C b_i\le P$ 得
$$
 \lesssim \frac{X^2 R^2}{P V^2}
                     +\frac{X^3 R U}Y+\frac{X^4 U^2 P V^2}{Y^2}.
$$
三项乘 $L_0/W'$ 后分别至多
$$
    \lesssim\frac{X^2 R^2}{S W\Omega},\qquad
    \lesssim\frac{b_0 X^4 R U}{d_* W^2},\qquad
    \lesssim\frac{b_0^2 S X^6 U^2}{d_*^2 W^3}\Omega .
$$
用 $R\lesssim S^{1/2},\ U\le S^{1/7},\ b_0\le d_*$ 及 (9)，三项之和至多 $\lesssim1+\Omega+\Omega^{-1}$。

## 4. 极点和回到 $st$ 的缩放

两份极点同时出现时，由 338 式 (2) 及 349 第 3 节得
$$
              E_{\rm block}\lesssim I_1 I_2/(P R^2)
                       \lesssim W' Z/R^2.
$$
由 $L_0\lesssim R^2,\ Z=V^2/\Omega$ 即够。若仅第一列取极点，用该文同一单列大筛，但将另一列的平方范数和长度费用改成 (7)。$C$ 必为平方，故 $D_0\ge s/b_s$，从而
$$
 \begin{aligned}
      V^{-1} E_{\rm block}
       &\lesssim\frac{I_1 b_w}{D_0 R}
                      \left(R+\frac{XR}{CV^2}+\frac{X^2}{I_2}\right)\\
       &\lesssim b\left(\frac{b_s X}{d_*}
                        +\frac{X W'}{\Omega Y}+\frac{X^2}{R}\right).
 \end{aligned}                                                       \tag{12}
$$
这里 $I_1/D_0\lesssim b_s X/d_*$、$I_1/(D_0 I_2)\le1$。乘 $L_0$，用 $L_0 X\lesssim W',\ L_0 X/Y\lesssim X^2/(d_* W),\ L_0 X^2/R\lesssim W'$；末式用 (9) 和 $R\gtrsim S^{1/7}$。第二列取极点时交换两列。至此 (4) 全部成立，故得 (2)。

最后回到原层 $Q=st$。照 349 第 4 节取本原层 $C\mid Q,\ D_0=Q/C,\ D\mid D_0,\ d=(D,s)$，令
$$
  a_{D,m}=\sqrt{D/(T R)}\,c_{D m},\qquad N_D=\sum_m |a_{D,m}|^2 .
$$
由 349 式 (3)
$$
 N_D\lesssim\min\{R,(1+SD/(dT))(1+R d/S)\}.
$$
349 式 (11) 第一式只需 $R^2\lesssim S$，第二式在这里改写成
$$
  N_D/\sqrt D\lesssim1+\sqrt{SR/T},\qquad
           T N_D/(D S)\lesssim1+T/(D S)+RX/S .
$$
事实上第二式乘开后 $RTd/(D S^2)\lesssim RX/S$。因 $RX/S=vR^2/S\lesssim v$，当 $T/D\le S$，含原层权 $1/D_0$ 的这一份第四矩至多
$$
     \lesssim N_D^2(1/D_0+T^2/(D^2 Q))
                \lesssim v^2+S R/T.
$$

当 $T/D>S$ 时，$D\lesssim X,\ N_D\lesssim 1+RD/S\lesssim v$。仍用本原 Hecke 乘法，公因子记为 $h$，$d_*=D h,\ Y=T/d_*$。$Y\le S$ 的所有项并成一列，长度 $\lesssim S^2$，二范数 $\lesssim\sum_h\sum_i|a_{D,hi}|^2\lesssim N_D$。乘回原层权后的平方费用 $\lesssim v^2$。

若 $Y>S$ 而 $d_*>R$，对固定 $h$，由完整周期估计
$$
        \sum_i |a_{D,hi}|^2\lesssim \frac1h(1+R d_*/S).
$$
故该卷积的二范数有同一界。用谱大筛并取平方根，含 $D_0^{-1/2}$ 的费用至多
$$
 \lesssim h^{-1}(1+R d_*/S)(1+X/d_*)\lesssim v/h .
$$
末步由 $R<d_*\lesssim X$。在范数上恢复 $h$ 只付调和和。以上原层短列和大缩放部分合计 $\lesssim S v^2+S^2 R/T$。

余下 $d_*\le R,\ Y>S$。取 $D=D_s b_0,\ D_s\mid s,\ b_0\mid t$。$b_0$ 平方自由且 $(b_0,sv)=1$。对每个 $h$，卷积正是 $B_n/h$，固定 $D_s,b_0,h$ 后与 $t$ 无关。按 349 第 4 节将未缩放本原向量提升到 $Q$，保留 $b_0\mid t$，用 (2) 得到去掉 $1/h$ 后的平方和 $\lesssim W/b_0$。先对 $h$ 作范数的调和和，再对 $D_s\mid s,\ b_0\lesssim R$ 作平方和的合计，即得 (1)。放宽层和换层均在每个原层分开 $D$ 之后进行。
