# 第一盒的重复列与低秩矩阵

## 1. 两个坐标

取 [534 第 1 节](534-the-unique-short-direction-in-the-first-box.md) 的 $N,P,S,F=N/P,C=NS,H$，$u\asymp N,\ r\asymp S$ 为不整除 $A$ 的素数，$c=ur$。以下 $r$ 只表示较大的素因子。记 $\mathcal C$ 为这样的全部 $c$，分解唯一。沿 [554 第 1 节](554-completing-every-solution-of-the-congruence.md) 的共同帽，在 $x\bmod c$ 上取
$$
         W_c(x)=\mathbf1_{(x,c)=1}|T(c,A x)|^2,\qquad
            \mathcal D=N^2 S^3 .
$$
按中国剩余定理将 $W_c$ 写成以 $x\bmod u$ 为行、$x\bmod r$ 为列的矩阵。Frobenius 范数采用计数测度。由 [573 式 (1)](573-even-moments-for-integer-denominators.md) 或 [522 式 (1)](522-primitive-residues-and-bounded-common-factors.md)，
$$
          \boxed{\ \sum_{c\in\mathcal C}\|W_c\|_{\rm F}^2
                                \lesssim C^2(SH)^2 .\ }              \tag{1}
$$
这里 $S^3H/C^2$ 有固定幂节省，$(A,c)=1$，允许任意小幂损失。

取固定充分大的常数或对数幂 $K$，将样本扩为同一组整数标签
$$
       0<|l|\le KP,\qquad 1\le g\le K F,\qquad d=u-l g ,
       \qquad
    \boxed{\quad x_u=-\bar l\bmod u,\qquad
                      x_r=g\bar d\bmod r.\quad}                      \tag{2}
$$
$2KP<u,\ KF<u,\ |d|\ll K^2N<r$。$u$ 是素数，$d$ 不为零，$(d,g)=1$。两坐标都是 $g\bar d$ 的投影。固定 $c$ 时第一坐标恢复 $l$，再由第二坐标的倒数 $u\bar g-l$ 恢复 $g$，故没有重数。这也包括 [560 第 2 节](560-short-translations-of-the-centered-square.md) 平移后仍为单位的点，适当扩大 $K$ 即可。

记 $E_c$ 为这些点上模长至多 1 的任意权，其他位置为零。以 $\langle X,Y\rangle=\sum X\overline Y$ 记矩阵内积。若 $E_c$ 取整个 (2) 的指示，则按 534 第 2 节和原位置计数，第一盒的充分条件为
$$
                  \sum_{c\in\mathcal C}\langle W_c,E_c\rangle
                          \lesssim\mathcal D A^{-\eta}              \tag{3}
$$
对某个固定 $\eta>0$ 成立。确实原位置 $(u,d,r,g)$ 有 $d=u-l g$，在 (2) 中有唯一标签。一次绝对和的点数 $\lesssim N^2 S$，用 Cauchy 后得到 (3) 的尺度。区间最大值仍可先用 [516 第 3 节](516-simultaneous-multiples-in-the-fourth-moment.md) 的二分树转成共同帽。以下删项估计允许 $E_c$ 也取任意子集或复权。

## 2. 删去所有发生碰撞的列

在整个 (2) 中，若一列出现至少两次，将该列上所有样本删去。剩余矩阵记为 $E_c^\circ$。有
$$
 \boxed{\displaystyle
       \sum_c\|E_c-E_c^\circ\|_{\rm F}^2\lesssim N^3,\qquad
                        \|E_c^\circ\|_{\rm op}^2\lesssim F .}         \tag{4}
$$
固定 $u$ 和两组不同标签 $(l,g),(m,h)$，同列要求
$$
                    r\mid u(g-h)+(l-m)g h .
$$
右端不为零，否则两个既约分数 $g/(u-l g)$ 和 $h/(u-m h)$ 相同。因分子均正，即使分母为负也能由既约性恢复分子和分母，从而两标签相同。于是 $r$ 只有除数级选择。每个 $u$ 只有 $\lesssim (PF)^2=N^2$ 对标签，一列中 $a\ge2$ 个点可用 $a(a-1)$ 个有序对支付。这给第一式。剩余矩阵每列至多有一个非零元，每行至多有 $KF$ 个。各行的支集互不相交，故第二式成立。

结合 (1) 和 Cauchy，删去部分对 (3) 的贡献除以 $\mathcal D$ 后，绝对值的平方至多
$$
               \lesssim\frac{N^3 C^2(SH)^2}{\mathcal D^2}
                        =\frac{N H^2}{S^2}\le A^{-.004555+o(1)} .
$$
用了 $z-\sigma\le-.00984$ 和 $2h-\sigma\le.005285$。这一项的节省来自 $r$ 比 $u$ 长，未对每个模数断言有同样的碰撞比例。

## 3. 任意低秩部分

设 $U_c$ 为与 $W_c$ 同形的复矩阵，允许与各标签相关，只要求
$$
              \sum_c\|U_c\|_{\rm F}^2\lesssim C^2(S H)^2 .
$$
若 $\sum_c {\rm rank}(U_c)\lesssim C R$，则
$$
 \boxed{\displaystyle
      \left(\frac{\sum_c|\langle U_c,E_c^\circ\rangle|}
                       {\mathcal D}\right)^2
                      \lesssim R F H^2/(NS) .}                     \tag{5}
$$
将 $U_c$ 写成奇异值分解。每个单位秩一矩阵与 $E_c^\circ$ 配对至多为其算子范数。奇异值之和至多为 $\sqrt{{\rm rank}(U_c)}\,\|U_c\|_{\rm F}$，再在 $c$ 上用 Cauchy 和 (4) 即得。特别地，可在 (3) 将 $W_c$ 换成 $W_c-U_c$，取 $R=A^{.2568}$。这是因为
$$
     z-f=q-\sigma\ge.262215,\qquad
      .2568+f+2h-z-\sigma\le-.000130 .
$$
若保留原样本矩阵 $E_c$，只须再用第 2 节的重复列估计。典型选择是减掉每张 $W_c$ 最大的 $R$ 项奇异值展开，也可在任意两侧正交基上选取行或列。对剩余矩阵与样本的配对仍须另估。

[程序](check_574.py) 核 3,780 个样本、2,942 个碰撞见证和删列后的 740 个非空行。[DeletingRepeatedSampleColumns.lean](DeletingRepeatedSampleColumns.lean) 核 8 条局部定理。运行 `python -B -X utf8 collab/codex/check_574.py`。解析估计待独立复核。
