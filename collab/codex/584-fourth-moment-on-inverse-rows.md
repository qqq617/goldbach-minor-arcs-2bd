# 只在第一坐标限制倒数的四次矩

## 1. 一个逐点充分条件

回到 [534 式 (1)](534-the-unique-short-direction-in-the-first-box.md) 和 [574 式 (2)](574-removing-repeated-sample-columns.md)。固定充分大的偶数 $A$，$c=u r$，两枚素数分别在 $N,S$ 倍区间且不整除 $A$。令
$$
   \mathcal L=\{l\in\mathbb Z:0<|l|\le K P\},\quad
   \mathcal X_c=\{X\bmod c:X\equiv-A\bar l\bmod u,\ l\in\mathcal L\}.
$$
$K$ 是充分大的固定对数幂，$2KP<u$。第二坐标可取全部 $r$ 个值，包括零。每个 $X$ 只对应一个 $l$。$s$ 过 $[S,2S]$ 中的素数，$0<|a|\le H$，$H$ 可含固定对数幂。取任意共同复表 $|b_{s,a}|\le1$，
$$
   z_s(c,X)=\mathbf1_{s\nmid c}\sum_a b_{s,a}\mathrm e_c(a X\bar s),\qquad
           T=\sum_s z_s,\qquad B=\sum_s|z_s|^2,\quad D_4=C^2(S H)^2.
$$
第一盒的一条充分条件是
$$
        \boxed{\displaystyle
         M_4=\sum_c\sum_{X\in\mathcal X_c}|T(c,X)|^4
                      \lesssim D_4 A^{-.0054}.}                     \tag{1}
$$
事实上，[517 式 (4)](517-a-right-prime-and-the-actual-projective-sample.md) 上实际点有 $X=A g\bar d$，$d=u-l g$，正落在这些行里。由 574 同一 $c$ 内的单射，及至多 $\lesssim N^2 S$ 个原位置，Hölder 给
$$
      \left(\frac{\mathcal R}{N^2 S^2}\right)^4
           \lesssim\frac{(N^2S)^3 M_4}{(N^2 S^2)^4}
           =\frac{H^2}S\frac{M_4}{D_4}.
$$
若有 (1)，一次绝对和的指数上界为 $-.00002875$。位置相关的区间可用 [580 第 1 节](580-large-values-on-dilated-samples.md) 的随机符号处理，实际光滑模式的固定对数损失不影响结论。这里不用 (1) 以外的四次矩控制 $X\equiv0\bmod r$。

## 2. 每个模数上任意选择少数行

更一般地，允许逐 $c$ 选任意至多 $2KP$ 个模 $u$ 的类，再将每行的第二坐标全部取到。则
$$
 \boxed{\displaystyle
        \sum_c\sum_{X\in\text{所选行}} B(c,X)^2
        \lesssim \frac{D_4}F\left(1+\frac{H^2}S\right)
                           \lesssim D_4 A^{-.022055}.}             \tag{2}
$$
展开 $B^2$ 后，固定 $s,t$，两对频率的差记为 $i,j$。在一行上写 $X=X_0+u k$，$k\bmod r$。求和得零，除非
$$
                     r\mid i t+j s,\qquad |i|,|j|\le2H.
$$
命中时付 $r$。$r=s$ 或 $r=t$ 的原项为零。

若 $s=t$，因 $4H<r$ 必有 $i+j=0$，四频率有 $O(H^3)$ 种，合计 $\lesssim S^2 H^3$，这里数入了 $r$ 的选择。若 $s\ne t$ 且 $i t+j s=0$，则 $i=j=0$，同口径费用 $\lesssim S^3 H^2$。非零时先定 $s,t$ 和四频率，$r$ 只有除数级选择，费用 $\lesssim S^2 H^4$。乘 $O(N)$ 个 $u$、每个模数的行数和单行正交因子，得到
$$
           \lesssim N P S (S^3 H^2+S^2 H^4).
$$
这就是 (2)。末步用 $f\ge.02734,\ 2h-\sigma\le.005285$。选择哪几行完全没有进入整除判定。

## 3. 四枚不同素数

将 $T$ 分成实部和虚部。每部分仍有相同的表示，只须把 $b_{s,a}$ 换成
$(b_{s,a}+\overline{b_{s,-a}})/2$ 或 $(b_{s,a}-\overline{b_{s,-a}})/(2\mathrm i)$。因 $|T|^4\le2((\Re T)^4+(\Im T)^4)$，以下只取各 $z_s$ 为实数的表。记
$$
     E_4=\sum_{s_1,s_2,s_3,s_4\ {\rm 互异}}
                      z_{s_1}z_{s_2}z_{s_3}z_{s_4} .
$$
按有序四元组计数。按重合类型展开，或用初等对称式的 Newton 恒等式，
$$
        E_4=T^4-6T^2 B+3B^2+8T\sum_s z_s^3-6\sum_s z_s^4 .
$$
因 $|\sum z_s^3|\le B^{3/2}$，$\sum z_s^4\le B^2$，有
$$
        |T^4-E_4|\le 10 T^2 B+13 B^2\le T^4/2+63 B^2 .
$$
回到第 1 节所选行。由 (2)，只须证明单侧条件
$$
        \boxed{\displaystyle
           \sum_c\sum_{X\in\mathcal X_c} E_4(c,X)
                                  \le O(D_4 A^{-.0054}).}           \tag{3}
$$
反过来 (1) 也蕴含 (3)。若只用全体单位类上的 [573 式 (1)](573-even-moments-for-integer-denominators.md)，即使先去掉非单位点，仍缺这个固定幂。式 (3) 待证。

[程序](check_584.py) 在 48 行的 1,632 个位置核对四次展开和 27,488 个频率命中，含 3,488 个非零整除见证。[FourthMomentOnInverseRows.lean](FourthMomentOnInverseRows.lean) 检查 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_584.py`。解析论证待独立复核。
