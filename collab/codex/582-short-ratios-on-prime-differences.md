# 乘上短有理数后仍可使用两素数差的大筛

## 1. 任意联合系数

用 [534 式 (1)](534-the-unique-short-direction-in-the-first-box.md) 的尺度与 [578 第 2 节](578-rational-differences-in-primitive-characters.md) 的 $s,t,a,b$，令 $0<|a|,|b|\le H$，$s,t\in[S,2S]$ 为不同素数。再取
$$
        1\le m\le M,\qquad R/2<n\le R,\qquad
          (m,n)=1,\qquad M,R\ge1,\quad M R\le A^{.127} .
$$
此处 $m,n,M,R$ 只表示伸缩参数。令 $D_j$ 为 [571 第 3 节](571-primitive-components-at-prime-powers.md) 的常数，取 $Y=\max(3,4S^2 R)$。对任意复表 $b_{\iota}$，$\iota=(s,t,a,b,m,n)$，记
$$
       \mathcal L(\chi)=\sum_\iota b_\iota
          \chi\big((a t-b s)m\big)\overline{\chi(s t n)} .
$$
$b$ 作频率时无下标。则
$$
 \boxed{\displaystyle
   \sum_{c\in\mathcal C}\sum_{\chi\bmod c}^*|\mathcal L(\chi)|^2
              \lesssim C^2\sum_\iota
                     (a,b,n)D_{\omega(n)+2}|b_\iota|^2 .}         \tag{1}
$$
这里 $\mathcal C$ 为 [574](574-removing-repeated-sample-columns.md) 的两素数积，星号限本原特征。若逐项 $|b_\iota|\le1$，则
$$
 \boxed{\displaystyle
         \sum_{c\in\mathcal C}\sum_{\chi\bmod c}^*|\mathcal L(\chi)|^2
                           \lesssim C^2(S H)^2 M R .}              \tag{2}
$$
两式都允许 $H$ 含固定对数幂。没有要求短分母与 $a t-b s$ 互素。

## 2. 不同约分途径

置 $k=a t-b s$，$z=k m/(s t n)$，记 $v$ 为既约分母。因 $(k,s t)=1$ 且 $m<S$，
$$
           v=s t n/(k,n),\qquad s t\mid v .
$$
对 $c\in\mathcal C$，两枚素因子均超过 $R$，故约分前后特征值相同，包括 $s t$ 与 $c$ 有公因子的零项。由 $n<S$，$v$ 的两枚不小于 $S$ 的素因子恢复无序对 $\{s,t\}$。换顺序时将 $(a,b)$ 换为 $(-b,-a)$，以下固定顺序。

若两组频率与短分数 $(a,b,m,n)$ 和 $(a',b',m',n')$ 给出同一 $z$，则
$$
              t(a m n'-a' m'n)=s(b m n'-b' m'n).
$$
由 $\sigma-h\ge.14745$ 得 $2H M R<S$，故两括号各为零。写 $d=(a,b)>0$，因此在同一 $z$ 上，
$$
                   (a/d,b/d)\quad\text{和}\quad d m/n
$$
都已固定。若 $d m/n=i/j$ 为既约正分数，$e=(d,n)$，则 $(m,n)=1$ 给出
$$
                n=e j,\qquad (d/e)m=i .
$$
固定 $e$ 后，$m$ 只有除数级选择，余下标签全部确定。于是同一个 $z$ 上 $\sum_\iota 1/e\lesssim1$，用带权 Cauchy 得
$$
       \left|\sum_{\iota:\,z(\iota)=z} b_\iota\right|^2
              \lesssim\sum_{\iota:\,z(\iota)=z}(a,b,n)|b_\iota|^2 . \tag{3}
$$
这里 $e$ 可以小于 $(k,n)$，不能用约分后的实际分母直接读取 $e$。

## 3. 大筛的两项

对 $z$ 合并后用 578 式 (1)，模数上限取 $C$ 的固定倍数，使用
$$
             Q=4 S^2 R,\qquad V=S R/(4H M)\ge1 .
$$
确实 $|z|\le 4H M/(S R)$，$v\le Q$。第二项
$$
       Q^2/V=64S^3 H M R,\qquad
       2z_{\rm left}-\sigma-h=z_{\rm left}-2\sigma-q+1\ge.12708 ,
$$
这里 $z_{\rm left}$ 为 534 的 $\log_A N$，与有理数 $z$ 区分。因此第二项小于 $C^2$ 固定幂。再用 $\tau(v)\lesssim1$，$D_{\omega(v)}\le D_{\omega(n)+2}$ 和 (3) 得 (1)。

固定 $n$ 后，
$$
     \sum_{a,b}(a,b,n)\ll H^2\sum_{e\mid n}1/e\lesssim H^2.
$$
由 [572 第 4 节](572-projective-moments-from-local-projections.md) 末尾的阶乘合计，或对 $\omega(n)=j$ 用
$\sum 1/n\le\Lambda^j/j!$ 再用 $j\ll\log Y/\log\log Y$，
$$
               \sum_{n\le R}D_{\omega(n)+2}\lesssim R .
$$
相较于 572，额外的两个因子只付 $C_1^2\Lambda^2(j+1)(j+2)$。合计便得 (2)。

[程序](check_582.py) 以有理数核对 54,720 组标签、21,080 个不同结果，其中 14,784 组有非平凡约分。[ShortRatiosOnPrimeDifferences.lean](ShortRatiosOnPrimeDifferences.lean) 检查 9 条局部定理。运行 `python -B -X utf8 collab/codex/check_582.py`。解析估计待独立复核。
