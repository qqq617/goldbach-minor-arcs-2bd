# 五枚左素数中最小、居中、最大的一组

## 1. 要估计的和

沿用 [323 第 1 节](323-five-primes-with-a-large-factor.md) 的五枚左素数、右侧 $b,e$、区间、取整和单位中心。每枚素数各取独立区间，左积为 $n$，$(n,A)=1$。取固定 $C>0$，允许 $L^C$ 及除数固定幂包络的右权，$L=\log(2A)$。在每个物理格取一组标签，五枚左素数的对数按 $\log n$ 归一，升序写成
$$
     a\le b_1\le c\le d\le k,\qquad a+b_1+c+d+k=1 .
$$
这里 $k$ 是最大素数的指数，$b_1$ 与右素数 $b$ 无关。右模数指数 $q=\log_A(be)$。需要的范围是
$$
 \boxed{\qquad .529\le q\le .5625,\quad
                     .13938\le a,\quad k\le .265 .\qquad}           \tag{1}
$$
保留 $n,A-n\ge A/L^{C_0}$，所以改用 $\log A$ 及在格内取其他点都只改变一致 $o(1)$。在 [383](383-the-repeated-prime-and-short-dual-blocks.md) 的书面输入下，对每一个充分大的偶数 $A$ 和每个固定 $J>0$，有
$$
       \sum_{\rm 格} \lambda(b,e)
          \left(\mathbf1_{be\mid A-n}
                    -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                                  \ll_J A L^{-J}.                    \tag{2}
$$
独立左列可以带固定次对数权，用分部求和即可。标签回到整数 $l=be$ 时合并重数至多除数级。该命题也适用于 [379 式 (2)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 展开后五枚都在 (1) 的整格。$a<.13938$ 若仍有原素数右权和 $\mu(e)$，可先用 [344](344-the-short-prime-through-13938.md) 的短素数界及其低段。这里不对展开后的乘积重加未分离的端点条件。

## 2. 两个充分条件

取三枚左素数的指数和 $v$，其中一枚标记为 $s$。在 381、383 用 $\nu=v,\ \sigma=s,\ \alpha=(2v-1-s)_++ .0001$。下列两组任选其一。

* 第一组用 381 的 II。要求
$$
 \begin{gathered}
   q+.0005\le v\le.604,\qquad .15\le s\le.231,\qquad
                 1.078\le v+q\le .99+s,\quad v-s\ge.345,\\
        (v+q)/2+s\le.8199,\qquad 5v-q+(4-25/32)s\le3.2795 .
 \end{gathered}                                                     \tag{3}
$$
* 第二组用 383 式 (2)。要求
$$
 \begin{gathered}
       v\ge.569,\quad 2v\le1+s,\quad .20\le s\le.265,\quad
                                 s+.0005\le2(v+q-1),\\
   5v+167s/32-q\le3.9983,\qquad
                   3v+(167/32+22/17)s-3q\le1.9984 .
 \end{gathered}                                                     \tag{4}
$$

在第一组记 $f=v-q,\ h=v+q-1,\ \beta=s+\tau,\ 0\le\tau\le\alpha$。有 $\beta\le.2311$。若 $2v-1\ge s$，以 $J_c\le f/2$ 得 $L_c\le3v-1+.0001-.8203125<-.0001$。否则 $\tau\le.0001$，取 $J_c\le(3(f+\tau)-25s/32)_+/4$。正部为零时由 (3) 的倒数第二式，正部非零时由末式得 $L_c<-.0001$。因 $f-\alpha+h/2-s<-h/2$，383 式 (1) 也成立。

在第二组有 $\alpha=.0001$ 和 $s<7(s-h)$。对 $B+J_c+K_c$ 取上界
$$
 \frac{v+q}2+\frac{3\beta}2-1+(.25-\beta)_+
       +\frac{(3(f+\tau)-25s/32)_+}4
       +\frac{(11\beta/17-h)_+}2 .
$$
将三个正部展开，八个仿射式均小于 $-.0001$。当 $\beta\ge.25$ 且中间一项正时，由 (4) 末行分别给出两式。重复标记的费用用 $L_c\le B+J_c+7/128$ 及 $f+h/2-s\le-.0645$。两组的其余条件见 [FiveMiddle.lean](FiveMiddle.lean) 的 `five_small_ok` 和 `five_large_ok`，包括 381 式 (1) 的全部前提。

## 3. 选择规则与用途

默认的三枚为最小、居中、最大，写 $v=a+c+k$。注意 $b_1+d\le c+k$ 以及 $b_1+d\ge a+c$，所以
$$
                 \frac{1+a}2\le v\le\frac{1+k}2 .
$$
这就同时有 $v\ge .56969$ 和 $2v\le1+k$。依次采用以下规则。

1. 若 $2(v+q-1)\le k+.0005$，保留这三枚，以 $c$ 为标记。此时 $(v,c)$ 满足 (3)。
2. 否则若 $5v+167k/32-q\ge3.9983$ 或 $3v+(167/32+22/17)k-3q\ge1.9984$，改选中间三枚，以 $c$ 为标记。此时 $(b_1+c+d,c)$ 满足 (3)。
3. 其余保留这三枚，以 $k$ 为标记。此时 $(v,k)$ 满足 (4)。

前两步仅用 (1) 以及和为 1 的升序关系。各自的全部仿射蕴含由 `five_too_short`、`five_too_long` 验证，`five_middle_choice` 串起三步。选定三枚后，其余两枚合入 381 的 $m$，右侧不作任何筛分。于是得到 (2)。

例如四素数中 $x=y=z=.23,\ w=.31$，将最大一枚拆为两枚不小于 $.13938$ 的因子时，五枚都符合 (1)。若 $x=y=.15,\ z=.30,\ w=.40$，同一结论不能直接使用，因为 $z>.265$。本篇处理了展开中的一部分修正项，仍须估计展开后的长整数列及其余修正项。

## 4. 复验

在仓库根运行 `python -B -X utf8 collab/codex/check_384.py`。[脚本](check_384.py) 检查 439,236 组有符号频率、3,906 个非空平方和块及 5,052 个完整周期的整数计数。在 32,297 组有理尺度上分别使用了 2,167 次居中标记、3,575 次改选中间三枚、26,555 次最大标记，其中 1,336 组在 $\tau=\alpha$ 时违反 381 式 (2)。另在锁定的 Lean 4.36.0 和 Mathlib 下复编 9 条局部定理，无警告，仅使用 `propext`、`Classical.choice`、`Quot.sound`。连续实数参数的选法由 Lean 检查。两次平方、谱估计及其解析用途仍为书面推导。
