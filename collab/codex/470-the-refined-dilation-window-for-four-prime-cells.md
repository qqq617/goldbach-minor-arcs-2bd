# 变换两列和提出同一枚素数后的放大窗口

## 1. 一般判据

沿用 [440 第 1 节](440-projecting-at-the-entire-right-modulus-before-dilation.md) 的全部算术假设和 (1)。$U$ 为两或三枚左素数的短积，指数 $\nu$，标记其中一枚指数 $\sigma\le.43$。右外模数为 $l$，右内列指数 $\rho$，$q$ 为整个右模数的指数，$f=\nu+\rho-q,\ h=2q+f-1$。取放大指数 $\alpha$。除 440 式 (1) 外，要求
$$
 \begin{gathered}
   8\alpha<\sigma,\quad 4\alpha<h,\quad
    7\sigma/25+\alpha<h,\quad 23\alpha<9(\sigma-h),
               \quad 3\alpha/2+\sigma/4<2q-1,\\
   2f+h-\sigma-\alpha<0,\qquad 2h+\alpha-q<0,\qquad
   5f/4+2h-q+1/4-\sigma/2-\alpha/4<0,\\
    q+f+3\sigma/2<1,\qquad 4q+5f+2\sigma-3<\alpha .                 \tag{1}
 \end{gathered}
$$
每个严格不等式均保留固定余量，实际格内可有一致 $o(1)$ 的指数扰动。在 [468](468-summing-the-hecke-divisors-after-two-transforms.md)、[469](469-keeping-the-equal-dilation-prime-out-of-the-large-index.md)、[440](440-projecting-at-the-entire-right-modulus-before-dilation.md) 和 [295 式 (3)](295-two-cusp-product.md) 的书面输入下，有 **440 式 (2)**，逐个充分大偶数 $A$、任意固定 $J>0$ 的 $O_J(A\log(2A)^{-J})$ 界。

## 2. 同时检查所有小公因子

只需 440 式 (3)。按 [441 第 2 节](441-a-dilated-criterion-for-the-four-prime-remainder.md) 的记号，$\delta\le A^{\alpha+\varepsilon_0}$ 是第一轮两个右内标签的最大公因子，$\xi=\log_A\delta$。用 $S=A^{\sigma+o(1)},\ P=A^\alpha$，取
$$
     C'=C/\delta,\quad H'=H/\delta,\quad H'_1=P H',\qquad
               F_*=F/(P\delta),\quad R_0=P S/H'.
$$
用于 468 和 469 时，里面的 $C,H,H_1$ 分别取这里的 $C',H',H'_1$。先令 $0\le\xi\le\alpha$，用 (1) 第一行和 $2\alpha<f$，
$$
 \begin{aligned}
 &F_*>1,\qquad F_*<S,\qquad (C')^2\asymp_{\log} A F_* H'_1,\qquad
                      P^8<S,\quad P^3<H',\quad H'_1<S,\\
 &(S H')^{2\theta}<H',\quad(S H'_1)^{2\theta}<H'_1,\quad
                    P^2<R_0^{9/16},\qquad
                    F_*P^{3/2}R_0<S^{3/4},\quad\theta=7/64 .
 \end{aligned}
$$
确实，$F_*<S$ 用 $f<\lambda\le\sigma$。长度 $H'$ 在 $\xi=\alpha$ 最短，此时 $7\sigma/25<h-\alpha$。$R_0$ 在 $\xi=0$ 最短，$2\alpha<9(\sigma+\alpha-h)/16$ 正好是 $23\alpha<9(\sigma-h)$。最后一项除以 $S^{3/4}$ 的指数为 $3\alpha/2+\sigma/4-(2q-1)$，与 $\xi$ 无关。统一余量允许把 $\xi$ 的上端改为 $\alpha+\varepsilon_0$，先取 $\varepsilon_0$ 足够小。

在 440 第 5 节对共同权得到平方和后，按 441 的二分树分开 $a\mid g$ 的单元素与不整除 $g$ 的块。每个 $g$ 只需对数个块，固定树层的共同块两两不交。完全按 441 第 2 节，零差、非零差补全零频、相同标记素数的非零频，其相对费用指数为 (1) 第二行三式的左端分别再减 $3\xi,2\xi,13\xi/4$。

在不同标记素数 $s\ne t$ 上，有 $\delta g\mid s-t$，所以 468 和 469 所用的 $g\mid s-t$ 及重数限制均满足。原平方中每个块的两枚放大素数不同时用 468 式 (2)，相同则用 469 式 (2)，后者也允许单元素中 $a\mid g$。两种估计有共同的 $1+\sqrt{A F_*}/S^2$。按 441 式 (4)–(5) 乘回外因子并用 $G(F_*/G)^\theta\lesssim F_*$，得到
$$
       \lesssim\frac{F_* S^{3/2} H'_1}{C'}
                    (1+\sqrt{A F_*}/S^2)^{1/2} .                    \tag{2}
$$
指数至多
$$
       q+f+3\sigma/2-1-\xi+
                         \left((1+f-\alpha-\xi)/4-\sigma\right)_+ .
$$
在 $\xi=0$ 的两支恰为 (1) 最后一行。取各处总损失在固定余量内，得到 440 式 (3)。按 440 式 (13) 对 $\delta$ 只需调和合计。原中心的对数精度在放大前确定，截断顺序用 [462](462-the-order-of-cutoffs-in-the-balanced-box.md)，各次预算随这里的最小余量减小。这证明第 1 节。

## 3. 有理端点与实际余项

给定 $m_0=.0001$。以下为避免各不等式的尺度歧义，要求
$$
 \begin{gathered}
  f-\lambda,\ \rho-\lambda,\ q+f+3\sigma/2-1\ \le -m_0,\\
  \max\{m_0,\ 2f+h-\sigma+m_0,\ 5f+8h-4q+1-2\sigma+4m_0,\
                           4q+5f+2\sigma-3+4m_0\}\le\alpha,\\
  \alpha\le\min\big\{(f-m_0)/2,\ (\lambda-m_0)/3,\ 2/3-q-f-m_0,\
            q-2h-m_0,\ (\sigma-m_0)/8,\ (h-m_0)/4,\\
     h-7\sigma/25-m_0,\ [9(\sigma-h)-16m_0]/23,\
                       (2/3)(2q-1-\sigma/4-m_0)\big\}.
 \end{gathered}                                                     \tag{3}
$$
右端给出的闭区间若非空即可取中点。这样 440 的 $\alpha>0$ 和其余严格式、441 式 (2) 前两行、(1) 的新约束均有统一余量，最后两项按 463 的原始指数尺度计。$3\alpha-h$、$h+\alpha-\sigma$、$7(\sigma+h)/32-h$ 的余量已由更强的条件保证。

在 [461 第 5 节](461-common-primes-and-the-short-prime-through-14582.md) 的余项上，用所有两槽和三槽积、其中任一标记素数，取 $\lambda=.1336,\ l=b$ 或 $be$，$\rho=\eta$ 或 $0$，仍要求 $\sigma\le.43$。删去至少有一组满足 (3) 的实际整格。原来的标签、指定素数、次序、取整、互素、端带和重复项仍按 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md) 与 441 第 4 节。原来 $b,e$ 的分解权均在 440 式 (2) 的包络内。于是书面上
$$
          \boxed{\displaystyle
             I(A)=2\mathcal H_4^{(470)}(A)+O(A L^{-1/2}),\qquad
                              L=\log(2A).}                         \tag{4}
$$
(4) 未给出 $\mathcal H_4^{(470)}=o(A)$。在 [446](446-six-remaining-right-factorizations-in-two-boxes.md) 的 I、II 两个中心，对全部选列按 [463 式 (2)](463-best-dilation-at-each-of-the-remaining-samples.md) 重新优化上述费用，最小值依次为 $1/400,3/400$，分别由 $yz$ 标记 $y$、$l=b$ 和 $zw$ 标记 $z$、$l=be$ 取得。两者 $q+f+3\sigma/2-1$ 已为正，这是 (2) 中不含大指标的常数项。长槽中心 $(.15,.15,.29,.41;.5,.0625)$ 的最小值是 $1/40$。

## 4. 诊断和局部证明

[463](463-best-dilation-at-each-of-the-remaining-samples.md) 中第 457 篇删格后仍有 45 个样本。对它们以有理数取 (3) 与逐行优化两法相互核对，新增通过 22 个，两个种子分别余 10 和 13 个。这 22 个均可用 $yz$ 标记 $y$、$l=b$。下表列出 (3) 的左右端和在该列按 463 的费用归一化可得的最大统一余量，显示值舍入至小数点后七位，实际判定使用分数。它们不能用来估算真实余式的质量。

| 编号 | $\alpha$ 下端 | $\alpha$ 上端 | 统一余量 |
|---|---:|---:|---:|
| 31.01 | 0.0198930 | 0.0261766 | 0.0042891 |
| 31.04 | 0.0028024 | 0.0260380 | 0.0071486 |
| 31.05 | 0.0001000 | 0.0213133 | 0.0001396 |
| 31.08 | 0.0144757 | 0.0250393 | 0.0056239 |
| 31.09 | 0.0049501 | 0.0251889 | 0.0047509 |
| 31.10 | 0.0049465 | 0.0193171 | 0.0087224 |
| 31.11 | 0.0054416 | 0.0259297 | 0.0108915 |
| 31.14 | 0.0017642 | 0.0242508 | 0.0135920 |
| 31.21 | 0.0027916 | 0.0256546 | 0.0041245 |
| 31.22 | 0.0068334 | 0.0241889 | 0.0036717 |
| 47.04 | 0.0142251 | 0.0260529 | 0.0060412 |
| 47.05 | 0.0042621 | 0.0228382 | 0.0112452 |
| 47.06 | 0.0079934 | 0.0257951 | 0.0037177 |
| 47.08 | 0.0033808 | 0.0242614 | 0.0089997 |
| 47.13 | 0.0099517 | 0.0255959 | 0.0101806 |
| 47.14 | 0.0043154 | 0.0166289 | 0.0074881 |
| 47.17 | 0.0135835 | 0.0269166 | 0.0085291 |
| 47.21 | 0.0198384 | 0.0275388 | 0.0050500 |
| 47.22 | 0.0025306 | 0.0251149 | 0.0098809 |
| 47.24 | 0.0038668 | 0.0099273 | 0.0037363 |
| 47.25 | 0.0001000 | 0.0220291 | 0.0001361 |
| 47.26 | 0.0014530 | 0.0182216 | 0.0101611 |

[程序](check_470.py) 另在 10,000 个有理位置交叉检查 (3)，其中 1,055 个非空。可用 `python -B -X utf8 collab/codex/check_470.py --table` 生成表格。[RefinedDilation.lean](RefinedDilation.lean) 核对连续的 $\xi$ 条件、三项初始费用、(2) 和窗口的余量。此处未将解析输入形式化。
