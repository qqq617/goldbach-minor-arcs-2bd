# 长尺度对角上的两个完整周期

## 1. 每条线的同一个主项

用 [539](539-one-line-for-the-retained-right-prime.md) 的 $\mathcal G$ 及 [540](540-the-fourier-sign-in-the-basis-of-the-retained-line.md) 的有序对、全体整数坐标和高斯权 $w$，特别是 $Q_{ss}=s^2$。记
$$
      H_s=\sum_{a\ne0}|\phi_s(a/H)|^2,\qquad
                  M_1=\sum_s s(s-1) H_s .
$$
对每个 $\gamma$ 和每枚 $s$，任意固定 $J>0$，
$$
 \boxed{\displaystyle
       K_\gamma(s,s)=s(s-1)H_s+O_J(A^{-J}).}                        \tag{1}
$$
用 540 式 (2)–(3) 即得
$$
 \boxed{\displaystyle
       W_\gamma+K_\gamma=M_1+O_\epsilon(A^\epsilon F S H),
       \qquad K_\gamma\le M_1+O_\epsilon(A^\epsilon F S H).}         \tag{2}
$$
这里 $W_\gamma$ 只可能因 540 式 (1) 的快速衰减尾而略低于零。$M_1$ 与 $\gamma$ 无关，有 $M_1\lesssim S^3 H$。不能对 $s=t$ 套用相异素数时的反号恒等式。

## 2. 先对坐标，再对斜率

令 $s$ 固定，$(a,b)$ 为任一模 $s$ 的坐标对。对偶定义中每一份的纯几何权为
$$
 U_{a,b}=\frac F{s^2}
 \sum_{\substack{i\equiv a,\ j\equiv b\bmod s}}
       w\!\left(\frac{\sqrt{F^2 i^2+j^2}}{s^2}\right) .
$$
因 $w(|\cdot|)$ 在二维的变换为其负，Poisson 给出
$$
        U_{a,b}=-\sum_{k,l\in\mathbb Z}
                         \mathrm e_s(ka+lb)
              w\!\left(\sqrt{(s k/F)^2+(s l)^2}\right).             \tag{3}
$$
前因子是 $(F/s^2)(s^2/F)s^2/s^2=1$。零频为 $-w(0)=1$，其余为 $O_J(A^{-J})$，因 $\sigma-f\ge.272055$，故 $s/F$ 超过固定幂。这个误差对 $(a,b)$ 一致，任意预定的多项式合计均可在选 $J$ 时预付。

而 $z_s[i,j]$ 在两个坐标上的周期都是 $s$ 的因子。$B_\gamma$ 的矩阵在模 $s$ 下可逆，所以坐标在 $\mathbb F_s^2$ 上恰取一次。第一坐标为零时函数取零。否则每个有限斜率有 $s-1$ 个原像，故
$$
   \sum_{a,b\bmod s}|z_s[a,b]|^2
       =(s-1)\sum_{x\bmod s}\left|
            \sum_{j\ne0}\phi_s(j/H)\mathrm e_s(-jx)\right|^2
                          =s(s-1)H_s .
$$
最后一步因帽的支长度比 $s$ 小固定幂。乘回 (3) 即为 (1)。这次用的是全整数坐标，故与 [537](537-the-diagonal-at-both-lattice-scales.md) 中先按格内本原方向分组的系数不同。

## 3. 充分下界的精度

由 539 式 (4) 和 540 式 (1)，下列条件足够，$\epsilon_0>0$ 固定，
$$
          \boxed{\displaystyle
            \sum_{\gamma\in\mathcal G}(M_1-K_\gamma)
                \lesssim\Gamma_* F S^2 A^{-\epsilon_0}.}           \tag{4}
$$
这是单侧条件。因为 $H/S\le A^{-.147155+o(1)}$，(2) 的误差可用。在中心，每条线的满表预算 $S^3 H$ 指数为 $1.0525$，(4) 的每线预算 $F S^2$ 指数为 $.6275$，两者差 $.425$。这个精度只指长尺度完整和中主项的差，不能和 [538](538-a-one-sided-deficit-on-the-long-lattice-scale.md) 的相对误差直接比较。下面需把变换到这里时已能得到的精度也算在这条尺度上。

[脚本](check_541.py) 用 12 组斜格和 16,122,264 个带权位置检查两次周期补全，另查 8 组指数端点。[DualDiagonalWithBothPeriodsComplete.lean](DualDiagonalWithBothPeriodsComplete.lean) 核对 7 条局部结论。运行 `python -B -X utf8 collab/codex/check_541.py`。双变量求和与换长为书面推导，(4) 尚未证明。
