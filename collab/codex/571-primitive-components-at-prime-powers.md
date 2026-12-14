# 素数幂上的本原分量与一般模数

## 1. 模 $p^a$ 的直线

对 $p$ 为素数、$a\ge1$，用 $\mathcal L_{p^a}$ 表示模 $p^a$ 至少一个坐标为单位的向量，按单位伸缩取商。代表元为
$$
    (1,z),\quad z\bmod p^a,\qquad
    (p z,1),\quad z\bmod p^{a-1}.
$$
记 $J_{p^a}=p^a+p^{a-1}$。降到 $\mathcal L_{p^{a-1}}$ 时，每个点有 $p$ 个原像，$a=1$ 时降到单点有 $p+1$ 个原像。一般 $q$ 按 $p^a\parallel q$ 取乘积空间 $\mathcal L_q$，$J_q=q\prod_{p\mid q}(1+1/p)$，$E_q$ 为该空间上的平方均值。整数本原方向 $u$ 在这些空间上都有值 $[u]_q$。

称 $f_q$ 是本原分量，若固定别的坐标后，每个 $p^a\parallel q$ 上在上述每组原像中和为零。模 1 的常数也算。照 [567](567-primitive-directions-at-prime-level.md) 在不本原的向量上补零，即任一 $p\mid q$ 同时整除两坐标时为零。则对所有 $v$，
$$
      \boxed{\displaystyle
       \sum_{u\bmod q} f_q(u)\mathrm e_q(\det(v,u))=q f_q(v).}       \tag{1}
$$
对 $Q=p^a$，在一条由 $w$ 生成的直线上，单位伸缩的核和为
$$
             Q\,\mathbf1_{Q\mid\det(v,w)}
                  -(Q/p)\,\mathbf1_{Q/p\mid\det(v,w)} .
$$
$v$ 在 $p$ 上本原时，首项只取 $[v]_Q$，次项取这个点降一级后的全部原像。若 $p\mid v$ 的两个坐标，则两项都只依赖 $w\bmod Q/p$，所以合计为零。多素数在各坐标顺次变换，中国剩余定理中的单位乘子不改变直线。故 (1) 成立。对 $q>1$ 的本原分量，[567 式 (3)](567-primitive-directions-at-prime-level.md) 的实变换及沿方向合并原样成立，仍是 $D=q/T$，射线权仍为
$$
                    P_{q,T}=\sum_{d\mid {\rm rad}(q)}\mu(d)P_{T/d}.
$$
这里变换长度使用整个 $q$，容斥只使用其根基。两个本原分量模数互素时，相乘为乘积模数上的本原分量。

## 2. 每枚素数只出现一种正指数时

若给每枚素数指定 $a_p\ge1$，只取所有 $p$ 进指数属于 $\{0,a_p\}$ 的模数，则 [570 式 (1)](570-a-squarefree-projective-large-sieve.md) 对这些本原分量仍成立，常数不变。逐项给出所需改动。

* 对平方自由 $b$ 写 $b^+=\prod_{p\mid b}p^{a_p}$。$X_b$ 与 $E_b^*$ 仍按 $b\mid q$ 合计，此时等价于 $b^+\mid q$。固定 $\mathcal L_{b^+}$ 的一个值，在各个 $p^{a_p}$ 上，向量与给定本原代表的行列式为零给出满射到 $\mathbb Z/p^{a_p}$ 的核。中国剩余定理合并后格指数为 $b^+$。选正行列式整基，原本原方向拉回仍本原。基矩阵在 $q/b^+$ 上可逆，其置换与各次降幂相容，故保留本原分量。
* 在 [569 式 (2)](569-conditioning-on-common-projective-lines.md) 右端将 $J_b/b$ 换成 $J_{b^+}/b^+=J_b/b$，并以 $Q^2/b^+$ 代替 $Q^2/b$。归纳层仍由 $k$ 降到 $k-\omega(b)$。在 569 式 (3) 中，半径按 $de$ 缩小，模数按 $(bd)^+$ 缩小。因 $(bd)^+\ge bd$，该式不变。这里 $b,d,e$ 均为平方自由数。
* [570 式 (2)–(4)](570-a-squarefree-projective-large-sieve.md) 只对共同素因子及射线容斥作计数，等式与界均不变。两个模数互素时用本篇 (1)，相对变长的参数仍为 $v=qq'/R^2$。故 570 式 (5) 的双边吸收不变。这也说明为何不能先把所有模数换成其根基。

## 3. 同一枚素数允许出现不同幂次

设 $Y\ge3$，$\Lambda$ 如 569，记
$$
             D_j=C_0 j!(C_1\Lambda)^j
$$
为 570 式 (1) 的常数，增大 $C_0,C_1$ 使二者均至少为 1。对每个 $1\le q\le Q\le Y$ 取本原分量 $f_q$。对所有 $T>0$ 及所有行列式为 1 的实形变，有
$$
 \boxed{\displaystyle
    \left\|\sum_{q\le Q} f_q\right\|_T^2
       \ll (1+\log Y)^2 (T^2+Q^2)
                         \sum_{q\le Q}\tau(q)^2 D_{\omega(q)} E_q(f_q).} \tag{2}
$$
先按模数大小分倍区间，再按 $\omega(q)$ 分层，两者合计 $O((1+\log Y)^2)$ 个小表，对这些表用一次 Cauchy。固定一表，对所有 $p\le Y$ 独立指定正整数 $a_p$，取到 $j$ 的概率为 $1/(j(j+1))$，和为 1。保留 $q$ 若每个 $p^j\parallel q$ 都有 $a_p=j$。记保留概率为 $w_q$，则
$$
              w_q^{-1}=\prod_{p^j\parallel q} j(j+1)\le\tau(q)^2 .
$$
保留后将相应 $f_q$ 乘 $1/w_q$，随机和的期望恰为原和。对期望用 Cauchy，再逐个结果用第 2 节，能量取期望恰为 $\sum_q E_q(f_q)/w_q$。这就给出 (2)。抽样不要求不同 $q$ 的保留事件独立。

## 4. 复验

[程序](check_571.py) 对十个素数幂的 5,209 个频率，以分圆多项式精确核对 (1)，含 506 个非本原频率。另核 693 个直线置换位置和 27 个指数模式的期望恢复。[PrimitiveComponentsAtPrimePowers.lean](PrimitiveComponentsAtPrimePowers.lean) 检查 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_571.py`。解析证明及其上游输入待独立复核。
