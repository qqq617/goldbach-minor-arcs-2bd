# 先变换一个素因子，再逐列删去大的坐标

## 1. 一份非负的充分条件

在 [562 第 3 节](562-tensor-blocks-of-the-translation-average.md) 中取 $r=d e$ 为原来的两素数积，次序任选。令 $\lambda_{r,k}=\lambda_k$ 为固定非负光滑帽 $\chi(k/P)$ 除以其总和，$\chi$ 紧支在 $(-1,1)$ 内，不恒为零。$P=N/F$，故 $\kappa=\sum_k\lambda_k^2\ll1/P$。写
$$
   F_0(t)=\left|\sum_k\lambda_k e(k t)\right|^2,\quad
    \mathcal J_p=\{\infty\}\cup\mathbb Z/p,\quad
    \tau_p(i)=
    \begin{cases}i/p\bmod1,& i\ne\infty,\\0,& i=\infty.\end{cases}
$$
按 562 式 (1)，$B_p(a,\infty)=p^{-1/2}$，$B_p(a,i)=D_p(a,i)$ 对有限 $i$。以 $\nu_r$ 表示 [561](561-deleting-additive-classes-at-both-primes.md) 中删完频率后的系数，定义
$$
       b_{r,j}(a)=\sum_{b\bmod e}\nu_r(a e+b d)\, B_e(b,j),
          \qquad j\in\mathcal J_e,\quad a\bmod d .
$$
因只保留单位，$b_{r,j}(0)=0$。有
$$
   \boxed{\displaystyle
   \mathcal E=\sum_r r\sum_{j\in\mathcal J_e}\sum_a |b_{r,j}(a)|^2
        =\sum_r r\sum_{w\bmod r}|\nu_r(w)|^2\lesssim C^2(S H)^2 .}   \tag{1}
$$
这里用了 $B_e B_e^*=I$，末式为 561 式 (2) 的投影收缩。下式的幂节省足以得到 [560 式 (3)](560-short-translations-of-the-centered-square.md) 改用 561 式 (1) 的版本
$$
 \boxed{\displaystyle
 \sum_r r\sum_{j\in\mathcal J_e}\sum_{i\in\mathcal J_d}
     F_0(\tau_d(i)+\tau_e(j))
      \left|\sum_a b_{r,j}(a) B_d(a,i)\right|^2
                        \lesssim C N S^4 A^{-\epsilon}.}             \tag{2}
$$
确实，将 562 式 (5) 加回相同平移，右边多出 $\kappa r\sum_w|\nu_r(w)|^2$，非负。对两个素因子分别用 562 式 (1) 的分解，按平移求和后正好得到 (2) 的左边。模 $r$ 的频率 $w=a e+b d$ 对应 562 中的两个局部坐标 $a,b$。

## 2. 每个 $j$ 都能重新选择

任取 $\mathcal I_{r,j}\subset\mathbb Z/d$，每个集合至多有
$L_0=\lfloor A^{.2567}\rfloor$ 个元素，记
$$
       b^\flat_{r,j}(a)=b_{r,j}(a)\mathbf1_{a\notin\mathcal I_{r,j}} .
$$
则 (2) 中可直接换用 $b^\flat$。理由在于对一个固定的 $j$，先看删去的部分。由 562 第 2 节在含相同平移时的 $5\kappa$ 界，
$$
 \begin{aligned}
  \sum_i F_0(\tau_d(i)+\tau_e(j))
        \left|\sum_{a\in\mathcal I_{r,j}} b_{r,j}(a) B_d(a,i)\right|^2
    &\le 5\kappa\left(\sum_{a\in\mathcal I_{r,j}} |b_{r,j}(a)|\right)^2\\
    &\le 5\kappa L_0\sum_a |b_{r,j}(a)|^2 .
 \end{aligned}
$$

对 $r,j$ 合计，除以 $C N S^4$，由 (1) 至多
$$
        \lesssim\frac{H^2}{S}\frac{L_0}P
             \lesssim A^{-.00023},\qquad
        2h-\sigma\le.005285,\quad q-\sigma\ge.262215 .
$$
在带权二范数中使用 $|x+y|^2\le2|x|^2+2|y|^2$，所以没有丢弃未估的交叉项。特别地，各列都可以先删除模长最大的 $L_0$ 个元素，然后有
$$
       \max_a |b^\flat_{r,j}(a)|^2\le
                                  \frac1{L_0}\sum_a |b_{r,j}(a)|^2.
$$
右边是原列的质量。该操作在 $e$ 侧变换以后进行，允许每列的集合不同。

## 3. 缩短最后的窗口

在未删大坐标前，(2) 中可以去掉 $i,j$ 任一个为 $\infty$ 或零的项。先用 $F_0\le1$。$j=0$ 时 $b=0$ 的原系数为零，$B_e(b,0)=-1/e$ 对其余 $b$ 成立，故 Cauchy 后的费用至多 (1) 中各行乘 $1/e$。$j=\infty$ 时，$r\sum_a |b_{r,\infty}(a)|^2$ 正是
$\sum_{x\bmod r,\ e\mid x}|V_r(x)|^2$，这是在 $x\bmod d$ 上的 Parseval。用 561 式 (3) 即可。$i$ 的两项交换两个素因子处理。此后再用第 2 节，删去部分的非负平方仍可在全部 $i$ 上估计。

取 $\delta=.0001$。$F_0(t)\ll_B(1+P\|t\|)^{-B}$ 对任意固定 $B>0$ 成立，由分部求和即得。由 (1) 和两次收缩，可以忽略 $P\|t\|>A^\delta$ 的尾到任意负幂。故只需证明
$$
 \boxed{\displaystyle
  \sum_r r\sum_{j\bmod e}^*
    \sum_{\substack{i\bmod d\\i\ne0\\
               \|i/d+j/e\|\le A^\delta/P}}
       \left|\sum_{a\ne0} b^\flat_{r,j}(a) D_d(a,i)\right|^2
                  \lesssim C N S^4 A^{-\epsilon}.}                 \tag{3}
$$
每列的 $i$ 至多 $1+2 d A^\delta/P$ 个。取 $d=u$ 时个数的指数至多 $.027935$，中心为 $.0276$。取 $d=r_0$ 时至多 $.03807$，中心为 $.0376$。仅靠 (1) 和各个变换的收缩，中心仍多 $.005$ 的指数。第 2 节对最大坐标的限制还没有推出 (3)。

## 4. 复验

[程序](check_563.py) 核 52 列、102 个删除坐标及 612 个谱位置，并与含相同平移的原空间计算直接比较。[SparseDeletionsAfterOneLocalTransform.lean](SparseDeletionsAfterOneLocalTransform.lean) 查 8 条局部代数。运行 `python -B -X utf8 collab/codex/check_563.py`。559–563 合计 41 条 Lean 定理，均只核局部步骤。
