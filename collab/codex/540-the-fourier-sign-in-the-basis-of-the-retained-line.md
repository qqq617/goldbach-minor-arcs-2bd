# 在保留直线的格基上取傅里叶反号

## 1. 在一条轴外处处非负

取 [539](539-one-line-for-the-retained-right-prime.md) 的 $\gamma\in\mathcal G$，右内素数 $s$ 在与 $r$ 不交的一种颜色内，$s\nmid A$。写
$$
 z_s[m,g]=z_s(B_\gamma(m,g)),\quad Z[m,g]=\sum_s z_s[m,g],
 \qquad w(x)=(2\pi x^2-1)e^{-\pi x^2}.
$$
$B_\gamma(0,0)$ 处各项定义成零。使用**所有**整数坐标，含非本原对。设
$$
       W_\gamma=\sum_{m,g\in\mathbb Z}
             w\!\left(\sqrt{m^2+(g/F)^2}\right)|Z[m,g]|^2 .
$$
任意固定 $J>0$ 及 539 的固定 $K_0$ 有
$$
 \boxed{\displaystyle
        W_\gamma\ \ge\
          c(K_0)\sum_{1\le g\le K_0 F}|Z[1,g]|^2-O_J(A^{-J}),
              \qquad c(K_0)>0.}                                    \tag{1}
$$
事实上 $m\ne0$ 时权为正，$m=1,\ |g|\le K_0 F$ 时用 $w$ 在 $[1,\sqrt{1+K_0^2}]$ 的正下界。$m=0$ 时在 $0<|g|<\min s$ 上有 $Z[0,g]=Z[0,1]$，因为所有模 $s$ 的斜率和分母可逆性均未变。剩余尾按平凡界 $\lesssim S H$ 及 $S/F$ 超过固定幂支付。于是这条轴合计为
$$
                 2p(1/F)|Z[0,1]|^2+O_J(A^{-J}),
      \qquad p(x)=\sum_{i\ge1}w(ix)>0
$$
（[520 式 (1)](520-a-fourier-sign-with-positive-ray-sums.md)）。素数表为空时结论也成立。这一步避免了对逐点负权取绝对值带来的 $F$ 倍损失。

## 2. 两个坐标交换长度

对有序素数对 $s,t$ 置 $Q_{st}=st$，定义
$$
 \begin{aligned}
 K_\gamma(s,t)&=\frac F{Q_{st}}\sum_{i,j\in\mathbb Z}
        w\!\left(\frac{\sqrt{F^2 i^2+j^2}}{Q_{st}}\right)
                    z_s[i,j]\overline{z_t[i,j]},\\
 K_\gamma&=\sum_{s,t} K_\gamma(s,t),\qquad
 D_\gamma=\sum_{s}\sum_{m,g\in\mathbb Z}
                   w\!\left(\sqrt{m^2+(g/F)^2}\right)|z_s[m,g]|^2 .
 \end{aligned}
$$
则逐条直线有精确式
$$
       \boxed{\displaystyle
         W_\gamma+K_\gamma=D_\gamma+\sum_s K_\gamma(s,s).}          \tag{2}
$$
对于 $s\ne t$，$z_s[m,g]\overline{z_t[m,g]}$ 是 [535 式 (2)](535-the-index-in-the-fourier-sign.md) 的 $f$，所用矩阵是两列 $rY,J_\gamma$，行列式为 $Ar$。因 $s,t\nmid Ar$ 且 $H$ 比 $s,t$ 小一个固定幂，每一列的非零频率在有限斜率上均值为零。由同一有限变换，在频率 $(-j,i)$ 处给出 $Q_{st}\,z_s[i,j]\overline{z_t[i,j]}$。对实权作变换，在频率 $(-j,i)/Q_{st}$ 处给出
$$
                -F w\!\left(\sqrt{j^2+F^2 i^2}/Q_{st}\right).
$$
两坐标 Poisson 前因子 $1/Q_{st}^2$。因此每对相异素数的两项准确抵消。相同素数不使用有限变换，移项得 (2)。注意实权已取在基坐标上，不能再把 $Ar$ 乘入对偶长度。

## 3. 原尺度的对角和两条轴

有
$$
 \boxed{\displaystyle
  |D_\gamma|\lesssim F S H,\qquad
  \left|\sum_{mg=0} w\!\left(\sqrt{m^2+(g/F)^2}\right)
                   |Z[m,g]|^2\right|\lesssim S^2 .}                 \tag{3}
$$
只需看 $|m|\le L,\ |g|\le F L$，尾按快速衰减。在这个矩形内，除去原点，第一坐标 $c=r(m d+g l)$ 不为零，否则 $d\mid g$，因 $|g|<d$ 得 $g=m=0$。$g\ne0$ 时 $X\equiv g b\not\equiv0\bmod r$，故 $c\nmid X$。$g=0,\ m\ne0$ 时用 $X/c=n/d$ 也不是整数。由 [536 第 3 节](536-integral-slopes-in-a-lattice-of-index-a.md) 对非零差的计数和单项平凡界，
$$
             \sum_s|z_s[m,g]|\lesssim S,\qquad
             \sum_s|z_s[m,g]|^2\lesssim S H .
$$
权的绝对和 $\ll F$，给第一界。对 $m=0$ 使用第 1 节及 $p(1/F)\ll1$，对 $g=0$ 直接合计，给第二界。按 539 式 (4) 的每条线预算 $F S^2$，两界都已足够。这并未估计 (2) 的长尺度非对角项。

[复算程序](check_540.py) 检查 16 组两素数变换及 1,813,104 个带权位置，截断后最大残差小于 $6.1\cdot10^{-14}$，若未交换两轴则超过 100。另查 100 组轴上符号。[SignedWindowOnTheRetainedLines.lean](SignedWindowOnTheRetainedLines.lean) 核 8 条局部代数。运行 `python -B -X utf8 collab/codex/check_540.py`。
