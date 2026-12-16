# 真 Q 互素 Gram：备用的本原角近 Frobenius 支

用[真 Q 互素 Gram](2026-12-16-4718-true-q-coprime-gram.md) §1 的**完整单位中心表 \(F_c\)**、真 \((Q,\kappa)\) 帽及同一真样本，直接在原有理列上开 Frobenius。这是[完全外活跃块近 m](2026-12-16-4718-true-q-near-frob.md)的**备用扩张**，不是在该近 m 剪切之后再去掉角近。特别，完全外活跃项反变换为未作单位去均值的有限斜率表；本篇从头保留原六枚外局部中心，二者不混。

## 1. 真样本 \(L^4\) 和射影平方分解

设 \(\mathcal A=\{(Q,\kappa):Q\text{ 真四素数积},\,(\kappa,Q)=1,\ \psi(\kappa/Y)\ne0\}\)，\(Y=SH A^{\epsilon_1}\)，其方向只取 \(Q>0\)。零心椭圆形变取行列式 1，半径平方 \(\mathcal D\asymp S^2Y\) 可罩住整个 \(\mathcal A\)。

由[近 m 稿式 (1)](2026-12-16-4718-true-q-near-frob.md)的原真 d 加性碰撞，原 \(N^{-1/2}\) 正规化样本指数表在模 c 的全加性斜率上有
\[
          \sum_c \frac1c\sum_{z\bmod c}
               \left|N^{-1/2}\sum_X\omega_c(X)e_c(Xz)\right|^4
                   \ll_* C .
\]
转到 \(F_c\) 时，先各素轴限制到单位斜率，然后减单位均值，并在零点和无穷远填零。逐轴限制是收缩，逐轴均值是 \(L^4\) 收缩，**差算子**的 \(L^4\) 范数只需 \(\le2\)，不称为 \(L^4\) 正交收缩。在完整射影平方均值 \(E_c\) 的计数归一中 \(J_c=\prod_{p|c}(p+1)\asymp c\)，故
\[
              \sum_c E_c(|F_c|^2) \ll_* C,\qquad
              \sum_c E_c(|F_c|^4) \ll_* C.                       \tag{1}
\]
第一式也可由原稿样本单射直接得出。真 d 素性仍是加性四碰撞的输入。

记 \(A_0(\alpha)=\sum_c |F_c([\alpha]_c)|^2\)。把每份 \(|F_c|^2\) 逐真实 CRT 素轴作常数/零均值正交分解：
\[
        |F_c|^2=\sum_{b|c}G_{c,b},\quad
        G_{c,b}=\prod_{p|b}(I-\mathbb E_p)
                   \prod_{p|c/b}\mathbb E_p\,(|F_c|^2).
\]
这里 \(G_{c,b}\) 是模 b 的逐轴本原表，并在其它轴上常数。其 \(E_b(|G_{c,b}|^2)\) 是相对于全射影点的正规平方均值；按 b 合计恰为 \(E_c(|F_c|^4)\)。对 b=1 直接用 (1)，常数总和 \(\ll_*C\)。

对一个非空的实际外槽子集（固定尺度 \(B_1\asymp b\)），先按实际 b 把 \(\sum_{c:\,b|c}G_{c,b}\) 合成**一张**仍模 b 本原的表。每 b 的外 \(c\asymp C\) 至多 \(O(C/B_1)\) 个，且各 c 对固定槽型只出现一次；Cauchy 给
\[
 \sum_{b\ \mathrm{该槽型}} E_b\!\left(\left|\sum_{c:b|c}G_{c,b}\right|^2\right)
                           \ll_*\frac{C^2}{B_1}.
\]
在模数确为 b 的这张表对 \(\mathcal A\) 用 [#570](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/570-a-squarefree-projective-large-sieve.md)，尺度 \(\mathcal D\)、\(B_1\)，所付
\((\mathcal D+B_1^2)C^2/B_1 \ll C^2\mathcal D\)，因 \(1\le B_1\ll C\ll\mathcal D\)。b=1 用原正方向数 \(O(\mathcal D)\)，有限个槽型合在一起，得
\[
                         \sum_{\alpha\in\mathcal A} A_0(\alpha)^2
                                    \ll_* C^2\mathcal D .        \tag{2}
\]
这里在同一原正平方上只向罩它的径向帽放大；未将若干 c 的切片当作不同的新模数。

## 2. 原有理列的角近付款

对原互素项令
\[
 R_{cc'}=\sum_{\alpha=(Q,\kappa)\in\mathcal A}
                \psi(\kappa/Y) F_c([\alpha]_c)
                                  \overline{F_{c'}([\alpha]_{c'})}.
\]
原 \(\big|\sum_{(c,c')=1}R_{cc'}\big|\) 的一个充分上界是 \(C(\sum_{(c,c')=1}|R_{cc'}|^2)^{1/2}\)。展开该正 Frobenius 平方；对固定 \(\alpha,\alpha'\)，真正互素 \(c,c'\) 的项的绝对值不超过 \(O(A_0(\alpha)A_0(\alpha'))\)，由 Cauchy（可在此绝对值界才放开互素外模）可见。

令 \(\Delta=\det(\alpha,\alpha')=Q\kappa'-Q'\kappa\)。给定本原 \(\alpha\) 和一个实际整数 \(\Delta\)，若存在 \(\alpha'\)，全体整数解形如某一解加 \(j\alpha\)。因 \(Q\asymp S^2\) 和 \(Q'\asymp S^2\) 的固定宽倍区间，每个 \(\Delta\) 只可能给 \(O(1)\) 个 \(\alpha'\)。若 \(\Delta=0\)，因两个方向本原且 \(Q,Q'>0\)，正好同一方向。故 \(|\Delta|\le O(1)\) 的近图中每个顶点的度为 \(O(1)\)，由 \(2 A_0(\alpha)A_0(\alpha')\le A_0(\alpha)^2+A_0(\alpha')^2\) 及 (2)，该实际 Frobenius 近支绝对 \(\ll_* C^2\mathcal D\)。

同样，若标记两份内 Q 之间的一组非空共素因子槽、乘积 \(B_*\mid\gcd(Q,Q')\)，则 \(B_*\mid\Delta\)。对明确的标记事件考察 \(|\Delta|\le O(B_*)\)：给定 \(\alpha\)，实际 \(B_*\mid Q\) 仅有限（四枚真实质因子），\(\Delta/B_*\) 只有限种，遂仍 \(O(1)\) 度。同样支付。这里不需要将 \(Q,Q'\) 之共同素数从原 W 的份内互素条件中放开；标记的是**两份有理列**之间的相等。

因此在 Frobenius 里这些实际角近支，可用 \(C^2\mathcal D\) 的绝对预算。线性互素 Gram 尺度相对 \(C^3\) 归一为
\[
             \sqrt{\mathcal D}/C
             \asymp \frac{\sqrt{SH}}{N} A^{\epsilon_1/2}
             \le A^{-.0044195+\epsilon_1/2}.
\]
在原 \(\mathfrak m\le.003989\) 的 W 门槛有固定差 .0004305，先把帽幂与可预留损耗取得足够小。**角远项完全未付**，也未证明能与近 m 在同一个 signed Frobenius 展开里同时删除。见[角近图与射影 ANOVA 有限复验](check_4718_true_q_angular_frob.py)。

