# 本原射影分量和的所有固定偶次矩

## 1. 不限制素因子数或重数

取 [571](571-primitive-components-at-prime-powers.md) 的一般模数、本原分量、平方均值 $E_s$、实形变 $B$ 和正权 $P_T$。设 $m$ 为任意固定正整数。对 $1\le i\le m$，$1\le s\le S_i$ 取本原分量 $z_{i,s}$，其中 $s$ 取整数，允许补零。若 $E_s(z_{i,s})\le H_i$，令 $Q=\prod_i S_i\ge1$。对任意 $\epsilon>0$，
$$
 \boxed{\displaystyle
   \sum_{\mathcal U}P_T
       \prod_{i=1}^m\left|\sum_{s\le S_i} z_{i,s}(u)\right|^2
      \ll_{m,\epsilon} Q^\epsilon (T^2+Q^2)
                                 \prod_{i=1}^m (S_i H_i).}           \tag{1}
$$
特别地同一表的 $2m$ 次矩有体积因子 $T^2+S^{2m}$。常数独立于 $B$、$T>0$ 和函数的选择。这里无需素因子数截断。关键是在计算乘积的各本原分量能量时，一起支付 571 式 (2) 里出现的阶乘。

## 2. 有限乘积空间上的分解

对一个有限模数表，用这些模数的最小公倍数 $L_*$，在 $\mathcal L_{L_*}$ 上取均匀概率测度。每个素数坐标独立。$0\le j\le v_p(L_*)$ 时记 $P_{p,j}$ 为该坐标保留模 $p^j$ 的值、其余提升取均值的正交投影，别的坐标不动。$P_{p,0}$ 只保留均值。定义
$$
    D_{p,0}=P_{p,0},\qquad D_{p,j}=P_{p,j}-P_{p,j-1}\quad (j>0),
       \qquad \Pi_q=\prod_{p\mid L_*}D_{p,v_p(q)}\quad(q\mid L_*).
$$
有限正交分解 $\sum_{q\mid L_*}\Pi_q=1$ 逐点成立。$\Pi_q$ 的输出只依赖 $\mathcal L_q$ 且为本原分量。若一项只依赖模 $R\mid L_*$，它在 $q\nmid R$ 时的投影为零。

令 $Z=\prod_i\sum_s z_{i,s}$。每个单项只依赖至多 $Q$ 的一个模数，故 $Z=\sum_{q\le Q}\Pi_q Z$，缺失的投影取零。此处仅要求每个单项的最小公倍数 $\le Q$，没有使用 $L_*\le Q$。用 [571 式 (2)](571-primitive-components-at-prime-powers.md)，取 $Y=\max(3,Q)$，$D_j$ 专表其中的常数，便只需证
$$
       \sum_{q\le Q}\tau(q)^2 D_{\omega(q)}
                    \langle\Pi_q Z,Z\rangle
                \ll_{m,\epsilon} Q^\epsilon\prod_i (S_iH_i).        \tag{2}
$$
内积在有限概率空间取，每项是 $E_q(\Pi_q Z)$。

## 3. 局部最高幂上的两次出现

在 (2) 展开两侧，令 $F=\prod_{i=1}^m f_i,\ G=\prod_{i=m+1}^{2m} f_i$，其中 $f_i$ 分别是所选各表的函数，模数写为 $s_i$。记 $L=[s_1,\ldots,s_{2m}]$，于是 $L\le Q^2$。若 $q\nmid L$，内积为零。还有
$$
 \boxed{\displaystyle
  |\langle \Pi_q F,G\rangle|
      \le \frac{2^{\omega(q)}}{J_L}\prod_{i=1}^{2m}
                                      \sqrt{J_{s_i} E_{s_i}(f_i)} .} \tag{3}
$$
若对某个 $p\mid L$，$e=v_p(L)$ 只在一个 $s_i$ 上达到，左边精确为零。

为证这些结论，把 $\Pi_q$ 各差展开为至多 $2^{\omega(q)}$ 项。每项在每个 $p$ 上可以如下实现。两侧各取一个均匀的模 $p^e$ 直线值，先共用均匀的模 $p^j$ 直线，再独立选各自的均匀提升。这里 $j$ 是该项中 $P_{p,j}$ 的下标。这是条件期望与内积的定义，包括 $j=0,e$。若只有一个最高幂因子，固定其他素数后，$j=e$ 时两边共用顶层，$j<e$ 时两边在最后一级独立提升，两种情况下在该因子的最后一级取平均都给零。

其余情形下，对每个 $p$ 任选两个达到 $e$ 的因子。固定其余素数的值，对这两个因子用概率形式的 Cauchy。即使它们位于同一侧，二者所见的边缘分布也各自均匀。其余各因子用该坐标上的最大值，至多为该坐标平方均值的平方根乘 $\sqrt{J_{p^{v_p(s_i)}}}$，约定 $J_1=1$。所以这一步将各因子都换为该坐标的二范数，另付
$$
                  J_{p^e}^{-1}\prod_i\sqrt{J_{p^{v_p(s_i)}}}.
$$
各素数的耦合相互独立，逐个积分即可。最高幂的两次出现只用原来的模数表决定，后续 Cauchy 不要求取过范数的函数仍为本原分量。这证明 (3)。

## 4. 先按最小公倍数合计

$L\le Q^2$ 时，$\tau(L)^{O_m(1)}\ll_{m,\epsilon} Q^\epsilon$，且 $J_s/s\le\tau(s)$。每个给定的 $L$ 至多有 $\tau(L)^{2m}$ 组 $s_i$，每组的 $q$ 还须为 $L$ 的除数。因 $\prod s_i\le Q^2,\ J_L\ge L$，由 (3) 及 $D_j$ 单调，(2) 左端至多
$$
     \ll_{m,\epsilon} Q^\epsilon\prod_i(S_i H_i)
                          \sum_{L\le Q^2}\frac{D_{\omega(L)}}L .
$$
固定 $r=\omega(L)$，按不同素数的有序选择计数，有
$$
      \sum_{\substack{L\le Q^2\\\omega(L)=r}}\frac1L
            \le \frac1{r!}
                \left(\sum_{p\le Q^2}\frac1{p-1}\right)^r
            \le \frac{(C\Lambda)^r}{r!}.
$$
末步用 [569 第 3 节](569-conditioning-on-common-projective-lines.md) 的估计和 $p>Q$ 部分的界，具体地 $1/p\le 1/(p-1)\le 2/p$，且
$\prod_{p\le Q}(1-1/p)^{-1}\ge\sum_{n\le Q}1/n$ 给 $\Lambda\gg 1+\log\log Y$，取对数时高次项和为 $O(1)$。于是 $r!$ 抵消。由 $r!\le L$ 得 $r\ll \log Y/\log\log Y$（有界 $Y$ 另计）。故
$$
        \sum_{L\le Q^2}\frac{D_{\omega(L)}}L
              \ll \sum_{r\ll \log Y/\log\log Y}(C'\Lambda^2)^r
              \ll_\epsilon Q^\epsilon .
$$
统一缩小前面的小幂便得 (2)、(1)。

[复算](check_572.py) 以精确有理数对四次、六次情形核 46,185 个投影配对，含 27,621 个由最高幂或投影范围判定的零项。[ProjectiveMomentsFromLocalProjections.lean](ProjectiveMomentsFromLocalProjections.lean) 核 9 条局部代数结论。运行 `python -B -X utf8 collab/codex/check_572.py`。大筛和一般次数的证明仍为书面推导。
