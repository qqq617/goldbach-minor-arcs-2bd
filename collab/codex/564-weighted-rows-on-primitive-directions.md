# 本原方向上两张素数表的带权估计

## 1. 允许每一对素数独立取权

接下来将 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md) 中平方后的两个素数系数换成一张矩阵。先取 $[S,2S]$ 内的两张不交素数表 $\mathcal S,\mathcal T$，$1\le H\le S^{1-\epsilon_0},\ V=S/H$，$\epsilon_0>0$ 固定，$\lesssim$ 允许任意小幂 $S^\epsilon$。对 $s\in\mathcal S,\ t\in\mathcal T$ 写
$$
  z_s(c,x)=\mathbf1_{s\nmid c}\sum_{j\ne0}\phi_s(j/H)\mathrm e_s(-j x\bar c),
   \qquad
  y_t(c,x)=\mathbf1_{t\nmid c}\sum_{j\ne0}\psi_t(j/H)\mathrm e_t(-j x\bar c).
$$
两组帽均按 521，允许复值，在固定紧区间光滑，固定各阶导数一致有界或只损固定对数幂。不要求 $\phi_s(0),\psi_t(0)$ 为零。记
$$
  \mu_s=\sum_{j\ne0}|\phi_s(j/H)|^2,\qquad
         h_s=|z_s|^2-\mu_s\mathbf1_{s\nmid c}.
$$
$\mu_s\lesssim H$。当 $s\nmid c$ 时 $h_s$ 在模 $s$ 的斜率上均值为零，因为各个 $j$ 互异模 $s$。交换两张表同样适用。

沿 [520](520-a-fourier-sign-with-positive-ray-sums.md)，$\sum^*$ 过 $c\ge1,x\in\mathbb Z,(c,x)=1$。写
$$
        R_M=\sqrt{c^2+(x/V)^2}/M,\quad B_M=(1+R_M)^{-12},
       \qquad \|a\|_2^2=\sum_{s,t}|a_{st}|^2
$$
其中 $a$ 为任意复矩阵。以下尺度可乘任意固定的正紧区间因子。

## 2. 一个周期足够时的两个界

若 $H\le M\ll S^2$，则
$$
 \boxed{\begin{aligned}
  \sum^* B_M\sum_s |h_s|\left(\sum_t|a_{st} y_t|\right)^2
            &\lesssim (M^2 V S H^2+V S H^4)\|a\|_2^2,\\
  \sum^* B_M\left(\sum_{s,t}|a_{st}z_s y_t|\right)^2
            &\lesssim (M^2 V S^2 H^2+V S^2 H^4)\|a\|_2^2 .
 \end{aligned}}                                                      \tag{1}
$$
先看固定 $s$。在 $1\le c\le 2^i M,\ |x|\le 2^i M V$ 上，每个 $c$ 用 $x$ 的完整周期放宽 $|z_s|^2$，因为 $M V\ge S$。以 $2^{-12i}$ 合计 $i\ge0$，便有
$$
                \sum^* B_M |h_s|\lesssim M^2 V H .
$$
这里可去掉本原限制。后面估斜率为整数的点时仍须用回。

在同一矩形内用 [521 第 2 节](521-the-fourth-moment-on-primitive-directions.md) 的除数计数，有
$$
   \sum_t |y_t|\lesssim(1+i) S+S H\,U(c,x),\qquad
     U(c,x)=\mathbf1_{c=1}(1+|x|/V)^{-10}.
$$
确实补入零频后 Poisson 只数 $t\mid x-bc$，带权 $O(H(1+|b|/V)^{-K})$，$K$ 可预定。非零被除数的素因子数 $\ll\log(2+|x-bc|)$。若 $x=bc$，本原性强制 $c=1$，于是 $b=x$。再用 $\max_t |y_t|\lesssim H$，两张表的绝对平方和均
$$
                      \lesssim(1+i) S H+S H^2 U(c,x).
$$
对 (1) 首行先在每行用 Cauchy，乘 $\sum_t|y_t|^2$。取第一项时在 $|h_s|$ 上用周期界，取第二项时用 $|h_s|\lesssim H^2,\ \sum^* U\ll V$。对 (1) 次行一次用全矩阵 Cauchy，乘两表绝对平方和的积。因 $U^2\le U$，得到所列两项。所有额外的 $(1+i)^2$ 均可由几何衰减吸收。

## 3. 两个周期的长度

若 $S H\le M\ll S^2$，则 $M V\ge S^2$。有
$$
 \boxed{\begin{aligned}
       \sum^* B_M\left|\sum_t b_t y_t\right|^2
                          &\lesssim M^2 V H\sum_t|b_t|^2 ,\\
       \sum^* B_M (|z_s|^2+|h_s|)|y_t|^2
                          &\lesssim M^2 V H^2 .
 \end{aligned}}                                                      \tag{2}
$$
首行在每个固定 $c$ 上用加性大筛。频率 $-j\bar c/t$ 均既约，每枚 $t$ 上无重数，间距 $\gg S^{-2}$。给定 $c$ 后已去掉 $t\mid c$，二范数平方 $\lesssim H\sum_t|b_t|^2$。按 [557 第 2 节](557-a-second-moment-on-products-of-frequencies.md) 的光滑间距证明，在 $|x|\le 2^i M V$ 上费用至多 $O(2^i M V+S^2)$ 乘此二范数平方，再合计 $c$ 与环带。次行则在每个 $c$ 上按模 $s t$ 放宽到完整周期，均值因 $s\ne t$ 而分开。与首行的区别是这里先有逐项非负性。

## 4. 复验

[脚本](check_564.py) 核 7,791 个本原方向的矩阵不等式、56 个既约频率及完整周期。[WeightedRowsOnPrimitiveDirections.lean](WeightedRowsOnPrimitiveDirections.lean) 的 8 条局部定理核整数斜率、分离、周期长度与加权代数。运行 `python -B -X utf8 collab/codex/check_564.py`。矩形和及 Poisson 为书面推导。
