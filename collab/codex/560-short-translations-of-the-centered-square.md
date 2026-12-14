# 中心平方的短平移

## 1. 去掉整零类并减去均值

沿用 [559](559-removing-the-partial-zero-classes.md) 的 $r=u r_0\in\mathcal C,\ T_r(x)$，取包括全部原模数的表。写
$$
 \begin{aligned}
  \mu_r &=\frac1{r-1}\sum_{x\not\equiv0\bmod r}|T_r(x)|^2,\qquad
  W_r(x)=\mathbf1_{x\ne0\bmod r}(|T_r(x)|^2-\mu_r),\\
  B_r(z)&=\mathbf1_{(z,r)=1} W_r(\bar z).
 \end{aligned}
$$
此处 $B_r$ 是时域函数，替代 557 中的频率系数。$W_r(0)=0$ 且 $\sum_x W_r(x)=0$。有
$$
 \mu_r\lesssim SH,\quad
       \sum_{r\in\mathcal C}\sum_{z\bmod r} B_r(z)^2
                            \lesssim C^2(S H)^2 .                   \tag{1}
$$
确实完整 $x$ 平方和除以 $r$ 恰为 $\sum_{s\nmid r}\sum_{a\ne0}|\psi_s(a/H)|^2$。两频率相等要求 $r\mid a t-b s$，而 $|a t-b s|\lesssim H S<r$ 有固定余量，用 $s,t$ 的素性及非零频率可知两处相同。故均值有上界。(1) 次式用 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md)，这里 $(A,r)=1$。

## 2. 先作任意一组短平移

对每个 $r$ 各选非负权 $\lambda_{r,j}$，支在整数 $|j|\le P=N/F$ 上，条件为
$$
        \sum_j\lambda_{r,j}=1,\qquad
          \sum_j\lambda_{r,j}^2\lesssim A^{-.0054}.
$$
可只取 $1\le j\le\lceil A^{.0054}\rceil$ 等权，也可以相距很远。对每套共同帽分别选择。定义
$$
      Y=\sum_{r\in\mathcal C}\sum_{z\bmod r}
                        \left|\sum_j\lambda_{r,j}B_r(z+j)\right|^2.
$$
以 $\mathcal R$ 表 [554 第 1 节](554-completing-every-solution-of-the-congruence.md) 在 $1\le g\ll F$ 上的合计，则
$$
       \boxed{\displaystyle
       \left(\frac{\mathcal R}{N^2 S^2}\right)^2
                 \lesssim\frac H S+\sqrt{\frac{Y}{C N S^4}}.}       \tag{2}
$$
证明先在原位置作 Cauchy，所需平方和的相对尺度是 $N^2 S^3$。如 [549 式 (1)](549-the-twentieth-moment-of-the-reciprocal-centers.md)，实际的 $z$ 为
$$
         z\equiv d\bar g\equiv u(\bar g\bmod r_0)-l\bmod r,
                            \qquad l\ll P .
$$
在固定的 $r$ 上，$u(\bar g\bmod r_0)$ 的不同中心在圆周上相隔至少 $u$，而 $P=o(u)$。给定原来的 $z$ 就恢复了 $g,l$，进而得到 $d$。用 $I_r$ 表示中心两侧各取 $K P$ 的区间并，固定 $K$ 足够大，使每个原 $z$ 减去任意所选 $j$ 仍在其中。总长度 $\sum_r\# I_r\ll C F P=C N$。

先用非负的 $\mathbf1_{(z,r)=1}|T_r(\bar z)|^2$，在 $I_r$ 上对每个 $j$ 分别放宽后再取加权平均。减去 $\mu_r$ 的费用至多 $\lesssim C N S H$。余下对 $(r,z)$ 作 Cauchy 得 $\sqrt{O(C N)Y}$，除以 $N^2 S^3$ 即为 (2)。分离前的区间最大值先在原位置的平方上按 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 处理，使位置权不会跟随平移。

## 3. 只需一个有符号的相关上界

对 $0<|v|\le2P$ 记
$$
        K_r(v)=\sum_{\substack{x\bmod r\\(1+v x,r)=1}}
                    W_r(x) W_r\left(\frac{x}{1+v x}\right).
$$
分式在模 $r$ 下计算。一个充分条件为
$$
 \boxed{\displaystyle
       \sum_r\sum_{j\ne k}\lambda_{r,j}\lambda_{r,k} K_r(k-j)
                           \lesssim C N S^4 A^{-\epsilon}.}         \tag{3}
$$
只须上界。事实上 $Y$ 的相同平移部分除以 $C N S^4$，由 (1) 至多
$\lesssim (H^2/S) A^{-.0054}\lesssim A^{-.000115}$。
对不同平移，令 $v=k-j$，在 $z$ 上先平移掉 $j$。若 $z,z+v$ 均为单位，有
$$
             x=\bar z,\qquad\overline{z+v}=x/(1+v x).
$$
故对应的相关等于 $K_r(v)$ 中的单位部分。多出的 $x=0$ 为零，部分零类用 [559 第 4 节](559-removing-the-partial-zero-classes.md)，因为 $0<|v|<\min(u,r_0)$。该节首个估计对 $v$ 的选择逐行一致，取加权平均后仍是 $\lesssim C S^4 H$。这证明 (3) 的充分性。用 $Y\ge0$ 反过来得到 (3) 左边的负部有 $\lesssim C N S^4 A^{-.000115}$ 的界。

中心 $S=A^{.30}, H=A^{.1525+o(1)}$ 时，对 (3) 直接两次用 (1) 的平方根会多 $.005$ 的指数。这里的改动是允许只对 $|v|\le A^{.0054}$ 的平移研究相关，和 [558 式 (5)](558-two-local-fourier-variables-at-the-sample.md) 不需要同时成立。

## 4. 复验

[脚本](check_560.py) 核 68,376 个单位位置和 4,512 个补入的部分零位置，用不等权及双向平移比较两种展开。[ShortTranslationsOfTheCenteredSquare.lean](ShortTranslationsOfTheCenteredSquare.lean) 查 9 个局部命题，含平移恒等式和两种归一化。运行 `python -B -X utf8 collab/codex/check_560.py`。(3) 仍待证。
