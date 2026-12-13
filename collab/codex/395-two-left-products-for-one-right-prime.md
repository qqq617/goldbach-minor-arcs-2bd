# 用两个左乘积应对同一枚右素数

## 1. 目标及选择

在 [390 第 1 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的整格上，左边四枚或五枚真素数以 $\log n$ 归一，每枚指数 $\ge .13938$。右边 $b$ 仍为原窗素数，$e$ 有权 $\mu(e)$，所有整数端点及互素条件同该文，$\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。对每个充分大的偶数 $A$，$L=\log(2A)$。取两个指数和 $B,C$，各为单槽或两槽，另有一枚单素数的指数 $a\in[.13938,.20]$。当 $B$ 由两枚组成时可自动取其中较小者。假设
$$
 \boxed{\begin{gathered}
  .529\le q\le.5625,\qquad \pi\le.5,\quad \eta\le.0625,\\
  B\le.3546,\quad C\ge.3746,\qquad 2C-B+q\le.9995 .
 \end{gathered}}                                                       \tag{1}
$$
两组可以重叠。以下在 390 使用的书面输入下证明其式 (2)，即对独立区间及对数权 $\lambda$、任意固定 $J>0$，
$$
     \sum_{\rm 格}\lambda\,(\log b)\mu(e) D_{be}(n)
                      \ll_J A L^{-J} .                               \tag{2}
$$
例如 $(B,C,\pi,\eta)=(.34,.385,.50,.0625)$，两个乘积单独都不在 390 式 (1) 上。

## 2. 完整筛权及合数分组

由 (1) 有 $C\le.41255$。取 $f_0=\pi-C+.00025\in[.0542,.12565]$，$F_0=\lfloor A^{f_0}\rfloor$，故 $F_0^3<b$。若 $B$ 为两枚，较小者的指数在 $[.13938,.1773]$。按 390 第 2 节展开 $\mathbf1_{P^-(b)>z_0}M_{F_0}(b)$，得到 $t\le\pi-C+.0003\le.1257$。因此 $t+.0002\le a$，390 式 (3) 只需前两行。该文完整筛权的核对可把其中的乘积参数取为 $.3746$，因为只需 $t\le\pi-.3746+.0003$；实际的单槽用上述 $a$。完整筛权有 (2) 所需精度。

按 390 第 3 节用同一阈值分解粗糙平方自由合数，取 $b=D V$，
$$
              \pi-C+.0002\le d=\log_A D\le\pi/2
$$
至一致的 $o(1)$。保持 $-M_{F_0}(b)$，先分格和分离标签，再按下面两步选列。
$$
 \begin{aligned}
   \sigma&=
      \begin{cases}
       d,&C+d\ge q+.00015,\\
       d+\eta,&C+d\le q+.00015,
      \end{cases}\\
   \beta&=
      \begin{cases}
        B,&B+\sigma\ge q+.00015,\\
        C,&B+\sigma\le q+.00015 .
      \end{cases}
 \end{aligned}                                                         \tag{3}
$$
等号任选。这两步先按较大乘积决定 $e$ 归哪一列，再尽量用较小的左乘积。第一行 $s_0=D,\ l=V e$，第二行 $s_0=D e,\ l=V$，都取 $r_0=1$。重复因子按 [389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 删除。两个左积只作估计选择，不在同一色散和内相乘。上例中 $d=.14,.17,.205,.24$ 依次给 $(C,d+\eta),(B,d+\eta),(C,d),(B,d)$。

## 3. 两个谱条件

有 $C+\sigma\ge q+.00015$，并且
$$
    \sigma\le\max(.25,q+\eta+.00015-C)\le.25055 .
$$
$\beta=B$ 时 $2\beta+\sigma\le.95975$。$\beta=C$ 时利用 $B+\sigma\le q+.00015$ 及 (1) 得 $2\beta+\sigma\le.99965$。因此两种情况均有
$$
  \beta+\sigma-q\ge.00015,\quad \beta+q\le.97505,\qquad
                 2\beta+q+2\sigma\le1.81270 .
$$
若 $\beta+q+4\sigma+7/96+\frac43(.25-\sigma)_+\le1.9998$，用 [307 式 (3)](307-triples-through-17-over-32.md)。$\beta=B$ 总能如此。其余情况 $\beta=C$，由 $2C+\sigma\le.99965$ 和上述谱项 $>1.9998$ 可知 $\sigma>.23$。置 $f=C+\sigma-q,\ h=C+\sigma+q-1$，有 $2h-\sigma\ge.0372$。此外
$$
 \begin{aligned}
  3f-\sigma
    &<6C+14\sigma+4(.25-\sigma)_+-3(1.9998-7/96)\\
    &\le3(.99965)+11(.25055)-3(1.9998-7/96)<0 .
 \end{aligned}
$$
所以可转用 389 式 (1)。其谱项无最后一个正部时至多 $.97505+4(.25055)$；加上该正部的线性项时变成
$1+62\sigma/17+2(.25-\sigma)_+\le1+62(.25055)/17$。均小于 2 且有统一余量。这证明所有分组可行，恢复真项和中心给出 (2)。
