# 只取第一行时可去掉短频率和全部非单位频率

## 1. 一个没有大主项的条件

用 [539](539-one-line-for-the-retained-right-prime.md) 的 $\mathcal G,\Gamma_*,F$ 和 [540](540-the-fourier-sign-in-the-basis-of-the-retained-line.md) 的 $z_s[m,g]$。对每个 $\gamma$ 定义模 $s$ 的两个函数
$$
       f_s(x)=z_s[1,x],\qquad
       B_s(k)=\sum_{x\bmod s} f_s(x)\mathrm e_s(kx).
$$
为简短略去 $\gamma$ 下标。固定非负实偶 Schwartz 函数 $\psi$，在 $[-K_0,K_0]$ 上至少为 1，$\widehat\psi$ 支于 $[-1,1]$。可取一个非负实偶光滑函数，支在零点充分小的邻域，积分为 2，再将其实 Fourier 变换平方。实变换用负号。置 $I=V A^{-.001}$，$V=S/H$。写
$$
 \boxed{\begin{aligned}
 \mathcal C_\gamma
   =\sum_{s\ne t}\frac F{st}
       \sum_{\substack{I<|i|\le st/F\\ (i,st)=1}}
         \widehat\psi(F i/(st))
            B_s(i\bar t)\,\overline{B_t(-i\bar s)} .
 \end{aligned}}                                                      \tag{1}
$$
在所列的共同帽、两种不交颜色及每个原格上，若对某个固定 $\epsilon_0>0$ 有
$$
 \boxed{\displaystyle
          \sum_{\gamma\in\mathcal G}\mathcal C_\gamma
                    \lesssim\Gamma_* F S^2 A^{-\epsilon_0},}        \tag{2}
$$
则 [531 式 (1)](531-only-one-right-pair-in-the-first-box.md) 的第一盒 56 有任意对数精度。(1) 为实数，因为换 $(s,t,i)$ 成 $(t,s,-i)$ 取共轭。这里也只需上界。中心所剩频率按指数在 $.1465$ 至 $.5725$ 之间。与 541 式 (4) 相比，(2) 没有两大项相减。

## 2. 完整周期与变换

在 539 式 (4) 中取非负光滑大权，考虑
$$
        U_\gamma=\sum_{g\in\mathbb Z}\psi(g/F)
                          \left|\sum_s f_s(g)\right|^2 .
$$
先把 $|g|>F A^\delta$ 的部分按任意负幂截断，$\delta>0$ 为任意足够小的固定数，尾用平凡界和 Schwartz 衰减。$g$ 在此范围时 540 第 3 节关于非整数斜率的证明仍成立，因为 $|g|<d,r$，也包括 $g=0$。故对角合计 $\lesssim F S H$，其中允许任意小幂，或直接保留 $\psi$ 的绝对和。

若 $s\ne t$，按 $g\bmod st$ 补全，由中国剩余定理得到
$$
       \frac F{st}\sum_{|i|\le st/F}
        \widehat\psi(F i/(st))B_s(i\bar t)\overline{B_t(-i\bar s)} .
                                                                    \tag{3}
$$
复共轭内的负号来自两条 Fourier 变换都用正号。因为矩阵的行列式 $Ar$ 是模 $s$ 的单位，沿 $[1,x]$ 的 $s$ 个点遍历模 $s$ 的射影直线去掉 $[0,1]$ 后的像。斜率函数零均值，在无穷点取零，故
$$
       B_s(0)=-z_s[0,1],\qquad
       \sum_{k\bmod s}|B_s(k)|^2
        =s\left(s H_s-|z_s[0,1]|^2\right)\lesssim S^2 H .           \tag{4}
$$
这里 $H_s=\sum_{a\ne0}|\phi_s(a/H)|^2$，斜率正交见 541 第 2 节。由 $(b,r)=1$，$J_\gamma=(lr,b)$ 斜率不是整数，故
$\sum_s|B_s(0)|\lesssim S$，同 540 第 3 节。

## 3. 两次不同的 Parseval 估计

先对 (3) 中 $s\mid i$ 的全部项写 $i=s j$，于是第二列是 $B_t(-j)$，$|j|\le t/F$。由 (4) 和 Cauchy，连同 $i=0$ 合计至多
$$
      \lesssim\frac F{S^2}\,S\cdot S (S/F)^{1/2} S\sqrt H
         = F S^2\sqrt{\frac H{FS}} .
$$
$t\mid i$ 同理，重复的零频只须按绝对值覆盖一次。因 $(h-\sigma-f)/2\le-.0872475$，有固定幂节省。此处用到的是第一列零频在所有 $s$ 上的总量。

对剩下的每个 $i$，固定 $s\nmid i$ 后，$t\mapsto i\bar t\bmod s$ 有有界重数，因为 $t$ 在长度 $O(S)$ 的区间内。故
$$
     \sum_{\substack{s\ne t\\(st,i)=1}}|B_s(i\bar t)|^2
           \lesssim S^3 H,
$$
第二列相同。用 Cauchy 后所有 $0<|i|\le I$ 的单位项合计至多
$$
           \lesssim (F/S^2) I S^3 H= F S^2 A^{-.001} .
$$
两次估计均逐 $\gamma$ 成立。由此得到
$$
        \boxed{\displaystyle
            U_\gamma=\mathcal C_\gamma+
                  O_\epsilon(A^{\epsilon-.001}F S^2).}              \tag{5}
$$
取 $\epsilon<.001$，用 539 式 (1)、(4) 得 (2) 的蕴含。

## 4. 已有精度如何传到 (1)

由 [542 第 2–3 节](542-counting-after-adding-the-gaussian-weights.md) 只取 $m=1$，有
$$
       \sum_\gamma |\mathcal C_\gamma|
             \lesssim \Gamma_* F S^2 H/\sqrt S .                    \tag{6}
$$
具体地，用 (5) 和 $U_\gamma\ge0$。$g=0$ 由每条线 $\lesssim S^2$ 支付。对截断 $|g|\le F A^\delta$，542 中 $k\mid A$，$|u|\ll N A^\delta$，$|c|\ll C A^\delta,\ |X|\ll_{\log} C V A^\delta$。小 $k$ 的原点数至多 $\lesssim\Gamma_* F A^\delta$，在 521 各以 $C A^\delta/k$ 取代 $C/k$，仍满足窗口，第四矩至多多出 $A^{2\delta}$。大 $k$ 在数 $u$ 时多出 $A^\delta$。故可在目标任意小幂确定后再选 $\delta$，得到 (6)。这没有对 (1) 中的核再逐项取绝对值。

[脚本](check_543.py) 用复帽核对两个频率的符号、漏掉的方向、Parseval 及中国剩余定理。[OnlySeparatedReducedFrequencies.lean](OnlySeparatedReducedFrequencies.lean) 复核 8 条局部代数式，运行 `python -B -X utf8 collab/codex/check_543.py`。539–543 合计 38 条局部定理。式 (2) 仍未达到，(6) 的中心平方比值多出 $A^{.0025+o(1)}$。
