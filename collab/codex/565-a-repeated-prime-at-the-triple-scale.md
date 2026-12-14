# 共用一枚素数时在三素数乘积上换长

## 1. 要估的行平方

取 [564](564-weighted-rows-on-primitive-directions.md) 的两张不交表和矩阵 $a_{st}$。对 $S H\le M\le S^2$，允许上下端乘固定正常数，有
$$
 \boxed{\displaystyle
    \sum^* P(R_M)\sum_s |z_s|^2
                  \left|\sum_t a_{st}y_t\right|^2
            \lesssim (M^2 V+S^4) H^2\|a\|_2^2 .}                   \tag{1}
$$
$P$ 取 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md) 的正射线权。交换两表同时转置矩阵，结论不变。这里 $S^4$ 与四枚互异素数的乘积同阶。证明中只需对三枚互异素数变换。与逐行对两个因子各用一次 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md) 相比，(1) 不要求每行有一整张素数表的非零系数。

分解 $|z_s|^2=\mu_s\mathbf1_{s\nmid c}+h_s$。平均项由 $\mu_s\lesssim H$ 及 564 式 (2) 首行，合计 $\lesssim M^2 V H^2\|a\|_2^2$。余下展开行平方，$t=t'$ 由 564 式 (2) 次行有同一上界。因此只需估
$$
      \sum_{s,t\ne t'}a_{st}\overline{a_{st'}}
                \sum^* P(R_M)h_s y_t\overline{y_{t'}} .             \tag{2}
$$
求和指 $s\in\mathcal S$、$t,t'\in\mathcal T$ 且 $t\ne t'$。因两张表不交，模数 $m=s t t'$ 平方自由。

## 2. 双边的权怎样比较

设
$$
      D=\frac{S^3}{M V}=\frac{S^2 H}M,\qquad
      D_m=\frac{m}{M V}\asymp D,\qquad H\le D\le S .
$$
$h_s,y_t,\overline{y_{t'}}$ 都在各自的有限斜率上均值为零，并在对应素数整除 $c$ 时为零。逐组用 520 式 (3)，记 $F=h_s y_t\overline{y_{t'}}$，则
$$
 \begin{aligned}
   \sum^*P(R_M)F
      &=\sum^*(P-P_m)(R_M)F
                 -\frac M{D_m}\sum^*P_m(R_{D_m})F,\\
             P_m(R)&=\sum_{b\mid m}\mu(b)P(b R).
 \end{aligned}
$$
因非平凡除数至少 $S$，有
$$
        |(P-P_m)(R_M)|\ll B_{M/S},\qquad
            |P_m(R_{D_m})|\ll B_D .
$$
代回 (2) 后两份均可对各个系数取绝对值，放入 564 式 (1) 首行。原侧用 $M/S\ge H$，对偶侧用 $D\ge H$，相应的第二坐标各自至少有一枚素数的周期。

## 3. 两处整数斜率的费用

提出 $\|a\|_2^2$ 后，原侧的上界是
$$
         (M/S)^2 V S H^2+V S H^4
                        \ll M^2 V H^2/S .
$$
第二项用 $S H\le M$。对偶侧是
$$
  \frac M D (D^2 V S H^2+V S H^4)
              = S^4 H^2 + M^2 V H^2\,\frac H S .
$$
第一项用 $M D V=S^3$，第二项也用 $V=S/H$。这证明 (1)。若在这里直接允许所有整数斜率的倍数，$V S H^4$ 可能还要乘 $D$。因此 564 保留本原性确实用到了。

还有一项在使用时需要说明。若要在 (1) 左边的平方展开中只留 $t\ne t'$，且两个位置分别取矩阵 $a,a'$，则在每个方向上对行平方用 Cauchy，再对方向求和。删去的 $t=t'$ 以 564 式 (2) 支付。所得上界仍是 (1) 的尺度，只把 $\|a\|_2^2$ 换为 $\|a\|_2\|a'\|_2$。允许在每个方向的行和外再乘一个模长不超过 1 的复数。

## 4. 复验

[脚本](check_565.py) 在 135,240 个带权本原方向上核 18 次三素数换长，用 520 的单项高斯射线权。最大绝对误差小于 $10^{-12}$，另核 1,302 组三种长度。[ARepeatedPrimeAtTheTripleScale.lean](ARepeatedPrimeAtTheTripleScale.lean) 的 8 个局部命题核中心分解、周期、尺度及费用。运行 `python -B -X utf8 collab/codex/check_565.py`。换长和行平方估计未形式化。
