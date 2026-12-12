# 在原整数窗口中取单位类中心

## 待证估计

沿用 [291](291-marked-cofactor.md) 与 [293](293-totient-center.md) 的所有取整端点，$0<n<A$。令
$$
 \begin{aligned}
 G_A(n)&=\{g\mid n:g\mid A,\ \log g\le(\log L(A))^3\},\\
 D_q(t;x)&=\mathbf1_{q\mid x-t}
                -\frac{\mathbf1_{(q,t)=1}}{\varphi(q)},\\
 R_A^\circ(n)&=\sum_{b\in\mathcal B_A}(\log b)
  \sum_{g\in G_A(n)}\mu(g)
  \sum_{\substack{1\le u\le\lfloor U(A)/g\rfloor\\(u,A)=1}}
       \mu(u)D_{bu}(n/g;A/g).
 \end{aligned}
$$
$\mathcal B_A$ 是原区间 $\lfloor A^{111/256}\rfloor<b\le\lfloor A^{1/2}\rfloor$ 中不整除 $A$ 的素数。左侧两行分别用 `primeRow` 和 `cofactorRow`，对每个 $n$ 按 `left A n` 求和，记为 $P_A(n)$ 和 $C_A(n)$。目标是对每个自然数 $J$，在**所有**充分大的整数 $A$ 上将原积分同
$$
  \sum_{h<n<A-h}\big(P_A(n)+C_A(n)\big)\,R_A^\circ(n)              \tag{1}
$$
比较，误差为 $O(A/L(A)^J)$。还要把中心化前后的两个和分别比较，以便单独估计其中一项。

## 精确的标签与中心

当 $b\mid A-n,\ e\mid (A-n)/b$ 时有 $be\mid A-n$。先保留 [291 的 `shortPrefix`](GcdTail.lean) 中的平方自由与对数限制。取 $g=(e,A),\ u=e/g$，则 $g\mid n,\ (u,A)=1$。反之若 $g\in G_A(n)$ 且 $u$ 满足上式范围，则 $(gu,A)=g$，且
$$
 bgu\mid A-n\quad\Longleftrightarrow\quad bu\mid A/g-n/g.
$$
因 $(g,u)=1$，有 $\mu(gu)=\mu(g)\mu(u)$。去掉平方自由限制只增加零项。这个双射也包括 $g=1,u=1$。模数 $bu$ 与 $A$ 互素，$b>U$ 还给出 $(b,u)=1$。没有对 $t=n/g$ 假设 $(t,A)=1$。

写 $R_A^0(n)$ 为 `shortRight A n` 减去 $R_A^\circ(n)$。逐个 $b,g$ 的中心内和为
$$
 \frac{\mathbf1_{(t,b)=1}}{\varphi(b)}
       \sum_{\substack{1\le u\le U/g\\(u,At)=1}}
                   \frac{\mu(u)}{\varphi(u)} .                       \tag{2}
$$
式中保留 $At$。分子 $n$ 与 $A$ 的公共因子可能没有在 $g$ 中全部除完。对充分大的 $A$，$\sqrt{\log(2A)}<\log A$，在 291 的 `shortGcd_below_mark` 取 $p=A,\ C=256,\ e=g$，便有 $g\le A^{1/256}$。该引理只要求对数门槛。$1\le At\le A^2$，故 (2) 中的完整和可用 [293 式 (1)](293-totient-center.md)。再按 $g\mid n$ 计数，利用 $\sum_{b\in\mathcal B_A}\log(b)/\varphi(b)\le L(A)^3$，对任意自然数 $K$ 有
$$
        |R_A^0(n)|\le \tau(n)L(A)^3L(A)^{-K}.                         \tag{3}
$$

在 $P_A(n)$ 的支撑上 $(n,A)=1$，所有真项都满足 $g=1$，故 `shortRight` 与原右权相等。两种左行的绝对值各自至多 $\tau(n)^2 L(A)$。取 $K=J+12$，由 $\sum_{n\le A}\tau(n)^3\le A L(A)^8$，每行乘回 (3) 后求和的绝对值至多 $A L(A)^{-J}$。记
$$
 P^\circ(A)=\sum_{h<n<A-h}P_A(n)R_A^\circ(n),\qquad
 C^\circ(A)=\sum_{h<n<A-h}C_A(n)R_A^\circ(n).
$$
将这两次误差与 291 已证的 $24A L(A)^{-J}$ 相加即得
$$
 \boxed{\big|I(A)-P^\circ(A)-C^\circ(A)\big|\,L(A)^J\le26A.}         \tag{4}
$$
$I(A)$ 是 `originalIntegral A`。这里比较的是复数范数。

## Lean 结论与剩余命题

[CenteredCut.lean](CenteredCut.lean) 中下列声明均在 `GoldbachCollab.MajorBridge`。

| 声明 | 已核对的内容 |
|---|---|
| `shortLabels`、`shortRight_centered` | 有限双射与真项减中心的等式 |
| `freePart_mean`、`meanRight_bound` | (2)、(3) |
| `prime_centering_all_log`、`cofactor_centering_all_log` | 两次独立的全窗误差界 |
| `integral_centered_all_log` | (4)，适用于所有充分大的整数 |
| `two_bd_iff_centered` | 冻结命题等价于 $E(P^\circ+C^\circ)$ |
| `prime_difference_iff_centered` | $E(T-P)$ 等价于 $E(C^\circ)$ |
| `two_bd_iff_centered_prime_of_cofactor` | 假设 $E(C^\circ)$ 时冻结命题等价于 $E(P^\circ)$ |

$E(f)$ 表示对每个 $\epsilon>0$，存在 $N$ 使所有偶数 $A\ge N$ 都有 $|\Re f(A)|\le\epsilon A$。$T$ 是 `aggregate original`，$P$ 是 `aggregate primeRow`。此处尚无 $E(C^\circ)$ 或 $E(P^\circ+C^\circ)$ 的 Lean 证明。任何进一步限制 $u$ 的操作都要保留 $D_{bu}$，因为 (2) 仅用于完整的 $u$ 和。

在仓库根运行

```powershell
python -B -X utf8 collab/codex/check_294.py
```

2026-12-12 [复验程序](check_294.py) 匹配两个冻结类型，用 Lean 4.36.0 及 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` 从源文件重编。474 条本地定理通过，包括 293 的 12 条和本篇的 25 条。没有编译警告，公理检查仅涉及 `propext`、`Classical.choice` 和 `Quot.sound`。没有使用 GRH 或归档证明体。
