# 用一组公共整数端点控制所有短标记前缀

## 1. 要证明的推论

沿用 [311](311-exact-prime-windows.md)、[312](312-two-weighted-moments.md)，$L=1+\log(A+2)$ 是误差预算中的实数，与冻结弧宽中的整数对数分开。设
$$
 \begin{aligned}
 M_A(S,k)&=\sum_{1\le m\le A}m|F_A(S;m,k)|^2,\\
 E_A(S)&=\sum_{1\le m\le A}\sum_{p\in S}|Z_A(p,m)|^2,\\
 \mathcal G(A,J)&=\{\lfloor j2^i/J\rfloor:
       0\le i\le\lfloor\log_2 A\rfloor+1,\ 0\le j\le J\},\\
 J_A&=\lceil L^{28}\rceil .
 \end{aligned}
$$
$i,j$ 都取整数，$A,J\ge1$。以下为短标记行的一个充分条件 `fixedTest`
$$
 \boxed{\quad\text{对每个充分大的偶数 } A,\quad
       \forall k\in\mathcal G(A,J_A),\quad
             L^{50}M_A(S_A,k)\le A^2 .\quad}                       \tag{1}
$$
目标是**证明 (1) 推出** 312 的 `peakTest`，并由此得到
$$
 (1)\quad\Longrightarrow\quad
 \Big(\text{2bd154 冻结命题}\iff
       |\Re P^\circ(A)|=o(A)\ \text{逐偶数成立}\Big).               \tag{2}
$$
若再有 $L^5 M_A(T_A,A)\le A^2$ 对所有充分大偶数成立，便可推出冻结命题。长素数行也可以直接攻带符号的线性和。下文第 2–4 节是这两个推论的有限估计和极限步骤，第 5 节说明已有书面方差输入若获核实，如何足以证明 (1)。

## 2. 端点误差

对 $0<k\le A$ 取 $Q=2^{\lfloor\log_2 k\rfloor+1}$，所以 $k<Q\le2k$。选 $j=\lfloor kJ/Q\rfloor+1$，$t=\lfloor jQ/J\rfloor$。则 $1\le j\le J$，$k\le t$ 且 $(t-k)J\le 2k$。$k=0$ 时取 $t=0$。先将每个 $m$ 达到最大值的端点截到 $k\le\lfloor A/m\rfloor$，这不改变前缀，因为窗外 $Z_A=0$。区间 $(k,t]$ 只有 $t-k$ 个整数。Cauchy 给出
$$
 |F_A(S;m,t)-F_A(S;m,k)|^2
       \le(t-k)\sum_{p\in S}|Z_A(p,m)|^2 .
$$
由 $m(t-k)J\le2A$，用 $|a|^2\le2|b|^2+2|b-a|^2$，放宽到全部公共端点再求和即得
$$
         J B_A(S)\le 2J\sum_{t\in\mathcal G(A,J)}M_A(S,t)
                           +4A E_A(S).                             \tag{3}
$$
这一部分对任意有限自然数集合 $S$ 有效。即使 $J$ 远大于小端点，取整也没有产生额外的一个整数。[MarkedGrid.lean](MarkedGrid.lean) 中对应 `endGrid_round`、`markPrefix_clip`、`markPrefix_diff_sq`、`peak_grid`。

## 3. 样本平方和

对 $0<n<A$，由 $\sum_{d\mid A-n}\Lambda(d)=\log(A-n)$，右边的真整除项满足
$$
 |\mathrm{shortRight}(A,n)|
 \le \tau(A-n)\sum_{\substack{b\in\mathcal B_A\\ b\mid A-n}}\log b
 \le L\,\tau(A-n).
$$
[294](294-centered-cut.md) 的 `meanRight_bound 2` 给出所有充分大整数 $A$ 上 $|\mathrm{meanRight}(A,n)|\le L\,\tau(n)$。由 `shortRight_centered` 及 $n\mapsto A-n$ 的单射性，
$$
 \sum_{n\in I_A}|R_A^\circ(n)|^2
 \le 2L^2 \sum_{n\in I_A}\left(\tau(n)^2+\tau(A-n)^2\right)
 \le 4A L^6 .
$$
这里 $\sum_{n\le A}\tau(n)^2\le A L^4$ 由 `tau_harm` 得出。对任意有限素数集合 $S$，交换有限和可得
$$
 E_A(S)=\sum_{n\in I_A}|\{p\in S:p\mid n\}|\,|R_A^\circ(n)|^2
                    \le 8A L^7,                                   \tag{4}
$$
因正整数 $n\le A$ 至多有 $\lfloor\log_2 A\rfloor\le 2L$ 个不同素因子。这里保留了 $g\mid(A,n)$ 所有真实标签。[MarkedEnergy.lean](MarkedEnergy.lean) 的 `shortRight_linear`、`right_total_sq`、`sampleSquare_reindex`、`sampleSquare_bound` 给出这一过程。

## 4. 幂次与量词

$|\mathcal G(A,J_A)|\le(\lfloor\log_2 A\rfloor+2)(J_A+1)\le12 L^{29}$。因此 (1) 给出 $\sum_t M_A(S_A,t)L^{21}\le12A^2$。在 (3) 中使用 (4) 与 $J_A\ge L^{28}$，得到
$$
     L^{21} B_A(S_A)\le24A^2+32A^2=56A^2.
$$
$L\ge224$ 时，$4L^{20}B_A(S_A)\le A^2$。代入 312 即得 (2)。[MarkedFixed.lean](MarkedFixed.lean) 的 `fixed_peak`、`peak_of_fixed`、`cofactor_of_fixed`、`two_bd_iff_prime_of_fixed`、`two_bd_of_fixed_long` 均在 `GoldbachCollab.MajorBridge` 名下。`fixedTest` 与 `longTest` 是显式前提，未将任何谱估计写成公理。

## 5. 与书面方差的接口

**以下为条件推导，尚未形式化。** 取 $L_0=\log(2A)\asymp L$。假设 [shift_gram/013 式 (5)–(6)](shift_gram/013-all-log-prime-reduction.md) 的方差界对 $D_*=320$、$C_1=400$ 成立，且对下列全部区间一致。令 $g\mid A$ 平方自由，$g\le W=\exp(400(\log L_0)^2)$，$x=A/g$。取 $p\asymp N$ 属于 $S_A$ 的任意子区间，$r\asymp M$，$x/L^{60}\ll MN\ll x$，$b\in\mathcal B_A$ 取倍区间，$u\le U/g,\ (u,A)=1$ 也取倍区间。按 $p\le A^{.064}$ 或 $p>A^{.064}$ 分开，在第一种情形写 $(l,j_0)=(1,u)$，第二种写 $(l,j_0)=(u,1)$，$l\asymp P$，单项 $1$ 允许单列。所用输入为
$$
 \sum_l\sum_r\psi(r/M)
   \left|\sum_{p,b,j_0}(\log b)\mu(j_0)
      D_{lbj_0}(pr;x)\right|^2
 \ll M N^2 P^{-1} L^{-320}.                                      \tag{5}
$$
这里 $l$ 限于 $(l,A)=1$，$j_0$ 同理，$\psi\ge0$ 且在 $[1,2]$ 上至少为 1。扩展至整块时 $D_q(t;x)$ 中的真同余按整数差 $x-t$ 解释。实际 $pm\in I_A$ 时 $t<x$，故与 294 的自然数减法一致。以下核对从 (5) 到 (1) 的损失。

**先剔除少数整列。** 若 $\tau(m)>L^{100}$ 或存在 $g\mid(m,A),\ g>W$，直接对该 $m$ 的整条原前缀取绝对值。这样的 $n=pm$ 也具有相应性质。前一种 $n\le A$ 的数量至多 $AL^{-196}$。后一种的数量至多
$$
 A\sum_{g\mid A,\ g>W}1/g\ll A L_0^{-340}.
$$
此处取 $\theta=1/\log L_0$，以 $W^{-\theta}\prod_{p\mid A}(1-p^{-1+\theta})^{-1}$ 控制倒数和，按 [shift_gram/012 式 (7) 后](shift_gram/012-two-divisor-windows.md) 分 $p\le L_0^2$ 与更大的素数，乘积 $\ll L_0^{60}$。由第 3 节点态界和 $\sum_{n\le A}\tau(n)^4\le A L^{16}$ 得 $\sum_{n\in I_A}|R_A^\circ(n)|^4\ll A L^{20}$。每个 $n$ 的重数至多 $2L$，故被删整列的样本平方和 $\ll L\,(AL^{-196})^{1/2}(AL^{20})^{1/2}=A L^{-87}$。每个 $m$ 的非零样本数至多 $A/m$，再用 Cauchy，删列在 $M_A(S_A,k)$ 中至多花 $O(A^2L^{-87})$。此步在分 $g$ 前完成，故不需另估截断后的中心项。

**处理两个活动端点。** 固定任意 $k$，先分出 $pm<A/L^{60}$ 的部分。每列至多 $A/(mL^{60})$ 项，用 (4) 付 $O(A^2L^{-53})$ 的加权平方和。余下的 $p\in S_A,\ p\le k$ 先分倍区间及 $.064$ 的两侧，再分相对长至多 $L^{-60}$ 的连续子区间，共 $O(L^{61})$ 段。对每个 $m$，只有至多两个子区间和允许的实区间 $\{p:pm\in I_A,\ pm\ge A/L^{60}\}$ 的端点相碰，这里 $I_A$ 先按相同开端点作实区间。穿过端点且含有合格素数的两段合计至多 $O(A/(m L^{60})+1)$ 个合格整数。有贡献时 $A/m\ge p>\exp(\sqrt{L_0})$，足以吸收 1。再用 (4)，同样只付 $O(A^2L^{-53})$。各类之和的平方用固定常数倍的平方和控制。

**完整子区间。** 选定一段 $p$ 后，只在该段完整可用的 $m$ 上计算。$p\nmid A$ 给出 $g\mid (pm,A)\iff g\mid(m,A)$。对余下的 $m$，公因子数至多 $L^{100}$，且都不超过 $W$。$W$ 在充分大 $A$ 时也低于 294 的公因子截断。按 $p$ 子区间、$g$ 及 $b,u$ 的倍区间作 Cauchy，点态至多损失 $O(L^{61+100+2})$。固定这些指标，写 $m=gr$，再按 $r\asymp M$ 分块。在平方内的 $l$ 列作 Cauchy，因 $|\mu(l)|\le1$，损失 $O(P)$。此时可在非负平方外放宽 $r$ 至整块。由 (5)，每块贡献至多
$$
       O(g M P)\, M N^2 P^{-1} L^{-320}
          \ll (A^2/g)L^{-320}.
$$
对 $g$ 的倒数和至多 $L$，$p$ 段、$b,u,r$ 块分别至多 $O(L^{61})$、$O(L^3)$ 种。因此这一部分至多 $O(A^2 L^{163+1+61+3-320})=O(A^2 L^{-92})$。合并得 $M_A(S_A,k)\ll A^2 L^{-53}$，对所有 $k$ 一致，足够推出 (1)。此处仍需独立核实 (5)，尤其两尖点谱界和 $N$ 下端的一致性。这里没有对 $T_A$ 作同样假设。

## 6. 复验

从仓库根目录运行 `python -B -X utf8 collab/codex/check_313.py`。此命令从冻结定义重新编译 311–313 的完整依赖并检查公理，不验证第 5 节的谱输入或条件推导。

2026-12-12 完整复编通过，Lean 4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。两个冻结类型均匹配。523 条本地定理含全部历史依赖及本篇新增 23 条，未出现警告，公理依赖仅有 `propext`、`Classical.choice`、`Quot.sound`。第 311–313 篇合计新增 49 条。
