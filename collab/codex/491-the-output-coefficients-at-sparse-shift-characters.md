# 少量大模特征下的实际输出系数

## 1. 目标

沿用 [488](488-primitive-roots-in-the-lattice-of-the-shift.md)–[490](490-positive-major-arcs-at-the-full-shift.md) 的假设及符号，特别是
$$
     M\ge A^{.12},\qquad M\le A^{.27},\qquad
     X=MN\in[A/L^C,A],\qquad D=A/Y,\qquad T=L^B.
$$
$x=mn$ 的所有配对均小于 $A$，与 $A$ 互素，无 $\le Z=\exp(L^{.24})$ 的素因子。$F=\alpha*\beta$，支撑、大小条件如 488 第 1 节。任取 $|\Phi_*|=A^{o(1)}$ 的 490 第 2 节的基向量，不要求其特征超过截断阈值。固定 $B,K$，有
$$
    \boxed{\displaystyle
       \sup_{|\xi|\le64T}\left(\sum_{\phi\in\Phi_*}
        |V_\phi(\xi)-U_\phi(\xi)|^2\right)^{1/2}
                    \ll A\exp(-L^{.1}/2).}                           \tag{1}
$$
这里阈值可依赖 $|\Phi_*|$ 的次幂上界。由此得到 [490 式 (8)](490-positive-major-arcs-at-the-full-shift.md)，在 [489 式 (1)](489-minor-arcs-with-width-depending-on-both-labels.md) 的书面估计下也就有 [490 式 (9)](490-positive-major-arcs-at-the-full-shift.md)。式 (1) 的证明独立于次弧估计。

由 $C_F(h)$ 的定义和 $1\le a/Y\le4$，
$$
  V_\phi-U_\phi
    =\sum_a w_a\overline{\chi_\phi(a)}\sum_{m,n}
        \alpha_m\beta_n\phi(A-mn)
        \mathrm e\left(-\xi\frac{A-mn}{aD}\right)
            \left(\mathbf1_{mn\equiv A\bmod a}-\frac1a\right).       \tag{2}
$$
等号保持实频的符号和权重。若 $a\mid A-mn$，$h=(A-mn)/a$ 自动在 $1\le h\le D$。

## 2. 在短模数上分离平移

先固定 $d\le T,\ g\mid d,\ (g,A)=1,\ Q=Ad/g$。由 [490 式 (3)](490-positive-major-arcs-at-the-full-shift.md) 只须考虑其中一组互异特征 $\chi\bmod Q$，总数 $A^{o(1)}$。确实可先把每个入选的单位群特征补齐同一本原特征的全部最大公因子层，再用正交变基。每个 $d$ 的不同 $\chi_\phi$ 在指定 $g$ 层出现时对应不同的 $\chi$。总共只有 $L^{O_B(1)}$ 个 $d,g$。归一因子 $(Ad/\varphi(Q))^{1/2}$ 也在此损失内。

对 $(x,Ad)=1$，取 $i$ 满足 $x i\equiv1\bmod d$。设 $u=A i-1$。则
$$
        x u\equiv A-x\bmod Ad,\qquad (u,Ad)=(A-x,Ad).
$$
$u\bmod Ad$ 只依赖 $x\bmod d$。因此
$$
     \mathbf1_{g\mid A-x}\chi((A-x)/g)
                =c_\chi(x\bmod d)\chi(x),\qquad
     c_\chi(x\bmod d)=
        \begin{cases}
           \chi(u/g)& (u,Ad)=g,\\
           0&\text{其他}.
        \end{cases}                                                 \tag{3}
$$
这只用了 $x$ 在 $Ad$ 上可逆，没将 $A$ 在 $d$ 上约去。分别限制 $m,n$ 的模 $d$ 类，损失至多 $d^2$，剩下 $|c_\chi|\le1$ 不参与后面的正交。

再取固定光滑紧支函数 $\eta$ 在 $[0,\log4]$ 为 1，将
$$
         \eta(t)\mathrm e\left(-\xi\frac Ya(1-(X/A)e^t)\right)
$$
作 Fourier 反演，$t=\log(m/M)+\log(n/N)$。系数在频率 $w$ 上有共同包络 $O((1+T)^2/(1+w^2))$，由两次分部积分得到。以下固定 $w$，将两个虚幂及两个模 $d$ 类的限制收入 $\alpha',\beta'$。新列绝对值仍 $\le L^C$。所有估计均匀于 $w$，最后按包络积分。这样允许 $(2)$ 的外系数依赖 $\chi,a$，只用绝对值。

## 3. 先合并由不同标签诱导的同一特征

记 $\mathcal E$ 为当前固定 $d,g$ 的特征集。令 $\mathcal J$ 为主特征模 1 及所有本原 $\psi\bmod l$，$l>1$ 整除某个 $a$。因此 $l\le4Y,\ (l,Q)=1$，且非平凡时 $l\ge P_0=\exp(L^{.1})$。有 $|\mathcal J|\ll Y^2+1=A^{o(1)}$。对 $a$ 与 $x$ 互素的情形（本篇全都如此）
$$
  \mathbf1_{x\equiv A\bmod a}-\frac1a
     =\left(\frac1{\varphi(a)}-\frac1a\right)
        +\frac1{\varphi(a)}
           \sum_{\substack{l\mid a\\l>1}}\ \sum_{\psi\bmod l}^{*}
                        \overline{\psi(A)}\psi(x).                   \tag{4}
$$
星号表示本原。诱导特征的附加互素条件在 $x,A$ 上都满足，故上式逐点成立。对每个非平凡 $\psi$，把能诱导它的全部 $a$ 相加，绝对系数由
$$
    \sum_{Y\le a\le4Y,\ l\mid a}^{\rm 标签}\frac{|w_a|}{\varphi(a)}
       \ll_K\frac1l\le\frac1{P_0}
$$
控制，因为 $\varphi(a)/a=1+O_K(1/P_0)$，相应整数个数 $\le4Y/l$。主特征用 $\sum_a |w_a|(1/\varphi(a)-1/a)\ll_K P_0^{-1}$。两式都未乘标签总数的额外因子。

## 4. 两次不同的 Bessel 估计

设
$$
       A_{\chi,\psi}=\sum_m\alpha'_m\chi(m)\psi(m),\qquad
       B_{\chi,\psi}=\sum_n\beta'_n\chi(n)\psi(n).
$$
需要的两条界是
$$
     \max_{\chi\in\mathcal E}\sum_{\psi\in\mathcal J}
                    |A_{\chi,\psi}|^2\ll M^2 L^{2C},\qquad
     \sum_{\chi\in\mathcal E,\ \psi\in\mathcal J}
                    |B_{\chi,\psi}|^2\ll N^2 L^{2C}.                \tag{5}
$$
第一条固定 $\chi$，直接吸收到系数中。取 $[M,2M]$ 上的所有整数位置，$\psi$ 与不同的 $\psi'$ 的内积是非主特征的不完全和，按完整周期，绝对值 $\le (4Y)^2$。这是因为不同本原特征的提升不会相同。对角至多 $M+1$。行绝对和 $O(M)$，由 Gram 矩阵范数和 $\sum|\alpha'_m|^2\ll ML^{2C}$ 得第一条。

第二条的测试向量为 $[N,2N]$ 上的 $\chi\psi$。两组不同的指标 $(\chi,\psi),(\chi',\psi')$ 给非主的比特征，模数
$$
                  Q[l,l']\le AT(4Y)^2=A^{1+o(1)}.
$$
确实 $Q$ 与 $[l,l']$ 互素，若比特征在其单位群上平凡，分别限制两群，得到 $\chi=\chi',\ \psi=\psi'$。因此由 [490 第 4 节](490-positive-major-arcs-at-the-full-shift.md) 所用的区间特征和界，非对角 $O(A^{1/2+o(1)})$，行内总数 $A^{o(1)}$，而 $N\ge A^{.73}/L^C$。行绝对和为 $O(N)$。用 $\sum|\beta'_n|^2\ll NL^{2C}$ 即得第二条。两个 Gram 矩阵均在完整整数区间上计算，系数的稀疏限制只在向量一边。

由第 3 节，除去共同可积包络后的 (2) 在固定 $d,g$、两剩余类和频率下的二范数平方至多
$$
   \begin{split}
   &\ll_K P_0^{-2}\sum_{\chi\in\mathcal E}
          \left(\sum_{\psi\in\mathcal J}
                         |A_{\chi,\psi}B_{\chi,\psi}|\right)^2\\
   &\le O_K(P_0^{-2})
          \left(\max_\chi\sum_\psi |A_{\chi,\psi}|^2\right)
                     \sum_{\chi,\psi}|B_{\chi,\psi}|^2
    \ll_K P_0^{-2} X^2 L^{4C}.
   \end{split}                                                       \tag{6}
$$
恢复各个模式和模数只损 $L^{O_{B,C}(1)}$，即得 (1)。这里允许 $A$ 有大素数幂，也没有对 $A$ 求平均。

## 5. 复验

`python -B -X utf8 collab/codex/check_491.py`。[程序](check_491.py) 查 60,604 个平移类、45,094 个诱导特征项及 368 个中心和、228 个合并模数、544 个完整 Gram 差。特征数值用复浮点数，合并权用有理数。[HybridOutputCoefficients.lean](HybridOutputCoefficients.lean) 的 8 条局部定理检查 (3) 的约因子、主系数、(6) 的 Cauchy 合计、实频分离和长短尺度，锁定 Lean 4.36.0 与 Mathlib 复编通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。没有形式化特征和与 Bessel 估计。下一步需证 [490 式 (9)](490-positive-major-arcs-at-the-full-shift.md) 右侧模型 $H_u$ 与 [488 式 (1)](488-primitive-roots-in-the-lattice-of-the-shift.md) 中的 $G R$ 正交到任意给定对数精度。
