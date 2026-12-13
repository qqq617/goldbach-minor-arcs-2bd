# 小 $v$ 时逆元列第四矩只付对数幂

## 1. 适用的形状与结论

沿用 [373](373-a-smaller-lift-for-the-inverse-column.md) 的约定。$S$ 在大参数 $A$ 的固定正幂之间，$L=\log(2A)$。$s,t'\asymp S$ 各为三枚不同素数之积，其中两枚属于 $[S^{.226},S^{.232}]$，另一枚属于 $[S^{.53},S^{.55}]$。$v,s,t'$ 两两互素，$v$ 平方自由，$Q=st'$。规定
$$
 S^{.30}\le R\le S^{.3522},\qquad 1\le v\le S^{.0001},\qquad
         S^{1.29}\le T\le SX,\qquad X=v R .
$$
取共同光滑帽 $H$、共用权 $|z_r|\le1$，置
$$
 C_s(n)=\sum_{\substack{0<|r|\ll R\\(r,s)=1}}
               z_r\,\mathrm e_s(\pm n\overline{v r}),\qquad
                     c_n=H(n/T)C_s(n).
$$
取 [348 式 (4)](348-fourth-moment-of-the-periodic-column.md) 的归一化，含全部旧形式。对每个原层取 $|t_\pi|,k\le B$ 内的两类尖点谱。存在固定 $J,C_1,C_2$，使得对支于固定正紧区间的 $H$，$2\le B\le S$，有
$$
 \boxed{\displaystyle
 \frac1{S^2}\sum_{s,t'}\langle\mathscr A_\pi(c;TR)^4\rangle_Q
       \ll (B L\tau(v))^{C_1}\|H\|_{C^{J}}^4 .}                     \tag{1}
$$
这里对任意位置子集求和，每个有序对至多一次。下文用 $C_2$ 表示中间界中的固定幂，可随行改变。可设 $\|H\|_{C^J}\le1$。

## 2. 带除数权的加性平方和

设 $D\le S^{.56}$，$S^{.73}\le Y\ll S^2$。任意固定 $a\ge0$ 有
$$
          \sum_{n\asymp Y}\tau(n)^a |C_s(D n)|^2
                        \ll_a (L\tau(D))^{C_2}Y R .                 \tag{2}
$$
先对 $n$ 抽出 $m\mid n,\ m\le S^{.01}$。此步只需
$$
                \tau(n)^a\ll_a\sum_{m\mid n,\ m\le S^{.01}}\tau(m)^{C_2}.
$$
事实上，按重数大于 $S^{.005}$ 的素因子只有固定常数个。余下素因子按任意次序依次相乘，在积首次超过 $S^{.005}$ 时结束这一组。除最后一组外，每组乘积大于 $S^{.005}$ 且至多 $S^{.01}$。组数有固定上界，按 $\tau$ 的次乘性选 $\tau$ 最大的一组即可，允许空组取 1。

考虑模 1 的点 $\alpha_r=Dm\overline{vr}/s$。长度 $c/(vR^2)$ 的任意圆弧内至多有 $O(\tau(Dm))$ 个标签，$c$ 为充分小的绝对常数。确实，若 $r,r'$ 在此弧中，则可取带符号的整数 $j$ 使
$$
      |j|\le c s/(vR^2),\qquad
           j v r r'\equiv Dm(r'-r)\pmod s .
$$
左边绝对值小于 $s/3$，右边 $\ll S^{.56+.01+.3522}=o(s)$。所以是整数等式。这仅推出
$$
               \frac{Dm}{v r}-\frac{Dm}{v r'}\in\mathbb Z .
$$
两分式可以不同，但其既约正分母 $k$ 相同。$|r'|$ 由 $k$ 和 $(Dm,v|r'|)\mid Dm$ 确定，给出所称重数界。

在 $n=m j'$ 的和中展开平方，对 $j'$ 用几何级数。固定 $r$ 后，按离 $\alpha_r$ 的距离每 $c/(vR^2)$ 一段合计，所得上界为
$$
         \ll\tau(Dm)(Y/m+ v R^2 L)\ll \tau(Dm) L\,Y/m .
$$
末步因 $.73-.01>.0001+2(.3522)$。对 $r$ 求和，再用 $\sum_{m\le S^{.01}}\tau(m)^{C_2}/m\ll L^{O(1)}$，得 (2)。这一步允许 $D$ 与 $s$ 有公因子。

## 3. 在原层恢复缩放和 Hecke 乘法

对每个本原层 $C\mid Q$ 记 $D_0=Q/C$。由 [372 第 2 节](372-the-cost-of-two-residues-with-a-squarefree-divisor.md) 及 $\tau(Q)=64$，只需考虑
$$
         a_{D,j}=\sqrt{D/(TR)}\,c_{Dj},\qquad
                      D\mid D_0,\quad N_D=\sum_j|a_{D,j}|^2 .
$$
本篇所有求和均可先逐层分开 $C,D$，因每层选择数有绝对上界。

**$D>S^{.56}$。** 用 [352 第 4 节](352-the-common-factor-in-inverse-frequencies.md) 的原层普通谱大筛和 $d=(D,s)$。每层在 $(1+B)^{C_2}A^\epsilon$ 以外，费用为
$$
       \ll \frac{N_D^2}{D}+\left(\frac{T N_D}{DS}\right)^2,\qquad
       N_D\ll\min\{R,(1+S D/(dT))(1+R d/S)\}.
$$
若 $D\ge S^{.75}$，用 $N_D\ll R$、$T\le S^{1.3525}$ 即有两项平方根均 $\ll S^{-.02}$。若 $S^{.56}<D<S^{.75}$，则 $d\ge S^{.226}$。否则 $D\mid t'$，其指数要么至多 $.55$，要么至少 $.53+.226$。展开第二个 $N_D$ 上界，在除以 $\sqrt D$ 后四项至多为
$$
       D^{-1/2},\quad \frac{S\sqrt D}{dT},\quad
                \frac{R d}{S\sqrt D},\quad\frac{R\sqrt D}T .
$$
乘 $T/(DS)$ 时则为 $T/(DS),1/d,RdT/(D S^2),R/S$。由 $d\le D$ 和 $T\ge S^{1.29}$ 全部 $\ll S^{-.02}$。可吸收固定小幂。

**$D\le S^{.56}$。** 有 $T/D\ge S^{.73}$。由 (2)，归一化后
$$
      \sum_j\tau(j)^a|a_{D,j}|^2\ll_a L^{C_2}.
$$
对本原 Hecke 乘法取公因子 $h_0$，$Y=T/(D h_0)$。先将 $Y\le S$ 各列合并。单列卷积的二范数由 Cauchy 及 $\tau(i j)\le\tau(i)\tau(j)$ 至多为 $\sum_i\tau(i)|a_{D,h_0 i}|^2$，合计至多 $\sum_j\tau(j)^2|a_{D,j}|^2$。合并列长至多常数倍 $S^2$，用 [371 式 (1)](371-a-quantitative-trace-bound-at-the-original-level.md) 在本原层 $C$ 上按倍区间估计，计回 $1/D_0$ 后只费 $(BL)^{C_2}$，因为 $Q\asymp S^2$。

## 4. 长列的对角和换层

剩下 $Y>S$，$d_*=D h_0\le X\le S^{.3523}$，恰有 $v_*=1$，无须提升到倍数层。令 $D=D_s b_0,\ D_s\mid s,\ b_0\mid t'$。卷积系数为 $B_n/h_0$，其中
$$
 B_n=\frac1{Y R}\sum_{ij=n}
                 H(i/Y)H(j/Y) C_s(d_* i)C_s(d_* j).
$$
未缩放本原向量从 $C$ 升到 $Q$ 的群指数至多 $64D_0$。所以在固定 $D_s,b_0,h_0$ 后，按 348 第 3 节可对全层的 $R_f^{(Q)}$ 估计这个卷积。按刚才的二范数计算和 (2)，
$$
                         \|B_n\|_2^2\ll (L\tau(h_0))^{C_2} .
$$
对 $b_0\mid t'$ 的层先放大至所有 $t'\asymp S$ 的这些倍数。此时 $B_n$ 不随 $t'$ 变化。若 $L_0=Y^2/S^2\ll1$，371 式 (1) 直接给出目标。其余照 373 第 2 节，采用 371 式 (2)。对角及双极点分别由上式及 372 式 (1) 控制。$l$ 和谱高的合计用 373 式 (2)；Mellin 模式在核上有固定幂费用，光滑层帽可取任意阶衰减，故只花固定对数幂。于是计入每个 $s$ 的全部 $t'$ 后，这两项合计至多
$$
              \ll (B L\,\tau(h_0)\tau(v))^{C_2} S/b_0 .
$$
余下按 373 式 (3)，允许对所有 $D_s\mid s$ 的位置一起计费。其 $S^{-.0002}$ 足以吸收任意小幂。准确地说，先在该式取例如 $S^{.0001}$ 的总损失。各次截断与分部所需导数阶数都是有限常数，其中对原始帽 $H$ 的最大需求取为 $J$。原谱高只在 371 的对角和几何测试处进入，取出 $B$ 的固定幂后，该几何测试的每个所需半范数有界。第一次换层后已经没有 $B$ 依赖。任意大幂的尾部截断可用固定的 $B\le S$ 选择。因而不需要令 $J$ 随 $A$ 增大。

合计 $s,t'$ 后所需的谱二范数平方在提出 $1/h_0$ 后至多
$$
           \ll (B L\,\tau(h_0)\tau(v))^{C_2}\frac{S^2}{D_s b_0}.
$$
先在二范数中按 $h_0^{-1}$ 恢复 $h_0$，用 $\sum_{h_0\ll X}\tau(h_0)^{C_2}/h_0\ll L^{O(1)}$。最后对 $D_s,b_0$ 在平方和中按调和和合计，因各原层实际只有常数个缩放。这就证明了 (1)。

## 5. 尺度检查

[EffectiveSix.lean](EffectiveSix.lean) 核对 370 的带宽、372 的 Gram 分子恒等式、373 两次换层的指数余量和本篇第 3 节的两段大 $D$ 界，还包括从 369 式 (5) 所用条件推出
$$
  .27075<\sigma<.2741,\quad .305\sigma<r_0<.3518\sigma,\qquad
  3f-25\sigma/32<-.023,\quad
    .226\sigma<\rho<.232\sigma,\quad .53\sigma<x<.55\sigma.
$$
锁定 Lean 4.36.0 及 Mathlib 的局部检查共 47 条，新增 8 条，无警告，公理限于 `propext`、`Classical.choice`、`Quot.sound` 的子集。这些仅是局部代数及尺度引理。

在仓库根目录运行 `python -B -X utf8 collab/codex/check_374.py`。[脚本](check_374.py) 以有理数检查 4,851 个 Gram 等式系数和 19,282 组换层范围。48,000 组极点整除中有 16,162 组同时用到分母及 $\mathfrak c(l)$ 的非平凡因子。1,450,224 对不同频率标签中有 7,287 对满足短弧内的距离限制，其中 4,437 对符号相反。脚本也复编上述 Lean 引理。
