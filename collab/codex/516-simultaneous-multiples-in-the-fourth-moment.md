# 同时放大模数和剩余类使第四矩的额外指数减半

## 1. 估计

沿用 [515 第 1 节](515-a-fourth-moment-for-projective-prime-sums.md) 的全部记号和范围。对 $s$ 的任一整数子区间 $I$，用 $T_I$ 表示只对 $s\in\mathcal P\cap I$ 求和。则
$$
 \boxed{\displaystyle
    \frac1{C^2}\sum_{C\le c\le2C}\ \sum_{x=1}^{c-1}
                \max_I |T_I(c,x)|^4
       \lesssim (MH)^2\left(1+\frac{S^{5/2}}{C\sqrt M}\right).}      \tag{1}
$$
特别地，满表用 $M=S$ 时，额外因子为 $1+S^2/C$。下面放大的样本多为非本原对 $(c,x)$。这要求 515 的结论允许 $(c,x)>1$，同时仍须排除 $c\mid x$。

## 2. 放大的每一份均有相同的和

先不取最大值。令
$$
              K=\max\left(1,\frac{S^{5/2}}{C\sqrt M}\right).
$$
$K$ 有界时 515 式 (1) 已够。否则 $K\le S^{3/2}$，取所有
$$
           k=i j,\qquad \sqrt K\le i,j\le 2\sqrt K .
$$
有 $\gg K$ 个有序对，且每个因子均小于 $S$。因而每一枚 $s$ 都与 $k$ 互素，$s\nmid kc$ 等价于 $s\nmid c$，且
$$
           \mathrm e_{kc}(h k x\bar s)=\mathrm e_c(h x\bar s).
$$
这是因为模 $kc$ 的逆元在模 $c$ 下仍为逆元。故 $T(kc,kx)=T(c,x)$，并有 $0<kx<kc$。

给定新对 $(c',x')$，两个因子 $i,j$ 都是 $c'$ 的除数，故重数至多 $\tau(c')^2$，由 $c'\ll S^{5/2}$ 可吸收。将第四次方相加，放大到 $KC\le c'\le8KC$ 上的全部非零类，用常数个倍区间及 [515 式 (1)](515-a-fourth-moment-for-projective-prime-sums.md)。新尺度仍 $\ge SH$ 且 $\le S^3$。于是
$$
 \begin{aligned}
   K\sum_{c,x}|T(c,x)|^4
       &\lesssim (KC)^2(MH)^2\left(1+\frac{S^5}{(KC)^2 M}\right)\\
       &\lesssim K^2 C^2 (MH)^2 .
 \end{aligned}
$$
这就给 (1) 的固定表版本。归一化体积多出 $K^2$，真正获得的复制数为 $K$，不能按 $K^2$ 除回。

## 3. 移动的截点

将素数表按次序补零到二次幂长度，作二分树。任一整数区间对应至多 $O(\log S)$ 个不交节点。由 Hölder，最大值的四次方至多 $O((\log S)^3)$ 乘全部节点和的四次绝对值之和。固定一层，令 $T_J$ 为各节点和，取独立等概率正负号 $\varepsilon_J$。逐点有
$$
   \sum_J |T_J|^4
       \le\left(\sum_J|T_J|^2\right)^2
       =\left(\mathbb E\left|\sum_J\varepsilon_J T_J\right|^2\right)^2
       \le\mathbb E\left|\sum_J\varepsilon_J T_J\right|^4 .
$$
每次选出的符号只改变 $s$ 的光滑帽的符号，仍取原 $M$。对右边先用固定表版本，再对各层求和即得 (1)。这也允许在 $s$ 的次序上附加总变差与上确界均为固定对数幂的位置相关权，按分部求和即可。$h$ 上的帽仍须是各位置共用的，或另作共同光滑分离。

## 4. 复验

[程序](check_516.py) 计 15,504 次放大、283,840 个非零频率相位、8,246 个像和 7,931 组尺度。[SimultaneousMultiplesAndMoments.lean](SimultaneousMultiplesAndMoments.lean) 有 8 条局部引理，含逆元投影、样本放大、重数及尺度平衡。执行 `python -B -X utf8 collab/codex/check_516.py`。仍未形式化 (1) 的平均界。
