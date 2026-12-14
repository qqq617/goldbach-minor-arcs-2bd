# 缺段整数上的完整 Möbius 前缀二次矩

## 1. 对每个右素数分别取绝对值

令 $\mathcal B$、$r,v,h_0,U$ 等如 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md)。对任意子集 $\mathcal B'\subseteq\mathcal B$ 写
$$
    H(\mathcal B')=\sum_{b\in\mathcal B'}\frac{\log b}{b},\qquad
    S_b(A)=\sum_{\substack{r,v\\rv+bc=A,\ c\ge1}}(\log v) M_U(c).
$$
保持 $r,v$ 的真实范围和 $(rv,A)=1$，$A$ 逐个为充分大偶数。则在 [494 式 (6)](494-wider-bands-by-charging-only-first-appearances.md) 所用书面输入下，对任给 $\eta,J>0$，
$$
      \boxed{\displaystyle
          \sum_{b\in\mathcal B'}(\log b)|S_b(A)|
           \ll_{\eta,J} A H(\mathcal B') L^{-1/2+\eta}
                           +A L^{-J}.}                              \tag{1}
$$
所以对任意固定 $\sigma>0$，若 $H(\mathcal B')\le L^{1/2-\sigma}$，则左边 $\ll_\sigma A L^{-\sigma/2}$。这包括 $b$ 在任意位置、总数至多 $L^{1/2-\sigma}$ 个普通倍区间内的情形，允许任意子集。实际由 Chebyshev 每个倍区间费用 $O(1)$，固定常数并入隐常数。

[493 式 (1)](493-the-full-prime-row-with-prescribed-right-divisors.md)、494 式 (6) 对每个 $b$ 的 $\log b$ 前乘任意 $|z_b|\le1$ 仍成立。因为此权只在 493 式 (4) 的短中心外，及式 (6) 的 $k=b$ 系数上出现，从未要求它对 $b$ 光滑。取 $z_b$ 为所需子集上的符号即可。下文估计的缺段部分甚至在 $M_U(c)$ 上取绝对值。全窗 $H(\mathcal B)\asymp L$，故 (1) 在全窗只给 $O_\eta(A L^{1/2+\eta})$。

## 2. 避开的素数与两列计数

用 494 第 5 节，固定 $\epsilon\in(0,1/4)$，稍后按 $\eta$ 选择。每个容斥项都有一组素数 $\mathscr P$，写 $P=\prod_{p\in\mathscr P}p$，仅在互素条件中使用这个乘积。令 $\ell=1+\log L$。有
$$
    e^{L^\alpha}<p\le e^{L^\theta},\qquad
    \sum_{p\in\mathscr P}\frac1p=\gamma\log L+O(1),\qquad
    1/2-\epsilon<\gamma<\theta<1/2,\qquad (P,A)=1.
$$
$b$ 大于所有这些素数，故 $A-rv=bc$ 避开它们等价于 $(c,P)=1$。

固定 $r,b$。令 $T_0,T_2$ 为原窗的 $c$ 在 $(c,P)=1$ 上的计数及 $M_U(c)^2$ 的和，$v$ 由 $c$ 唯一确定。将证明
$$
     T_0\ll\frac{A}{br}L^{-1-\gamma}\ell^{O(1)},\qquad
     T_2\ll\frac{A}{br}L^{-1-\gamma+3(\theta-\gamma)}\ell^{O(1)}.     \tag{2}
$$
这里和下文的常数可依赖所选段。对固定 $r,b$ 在 $c$ 上作 Cauchy，乘 $\log v\le L$，再用 $\sum_{A^{.127}<r\le A^{.25},\,r\ {\rm 素数}}1/r\ll1$，总费用
$$
     \ll A H(\mathcal B') L^{-\gamma+\frac32(\theta-\gamma)}
              \ell^{O(1)}.
$$
因指数小于 $-1/2+5\epsilon/2$，取 $\epsilon<\min(1/4,\eta/4)$ 即够。只剩 (2)。

## 3. 平方后再做局部计数

原行有 $(c,A)=1$，故将 $M_U(c)$ 先写为 $\sum_{i\le U,\ i\mid c,\ (i,AP)=1}\mu(i)$。保留此表达式的平方再放大计数集。取 $z=\exp(L/\ell^2)$。放大为所有 $1\le c<A/b$，要求 $r\mid A-bc$，并在所有 $p\le z,\ p\nmid A$ 处禁止
$$
       A-bc\equiv0\bmod p,\qquad
       \text{若 }p\in\mathscr P\text{ 还禁止 }c\equiv0\bmod p .
$$
因为 $v>h_0/r,\ r,b>z$，原行均通过。每个禁集有 $\lambda_p=1+\mathbf1_{p\in\mathscr P}$ 个类，二者同时出现时互异。此处 $A$ 为偶数，$2$ 不在这些素数中。

设 $u=[i,j]$，$1\le i,j\le U,\ (ij,AP)=1$，故 $(u,br)=1$，用到 $r,b>U$。对条件 $u\mid c$，$p\mid u$ 的禁集自动避开，其他全部禁集可由中国剩余定理计数。记 $N(u)$ 为放大集内 $u\mid c$ 的个数。对每个固定 $D_0>0$，
$$
 \begin{split}
      V&=\prod_{\substack{p\le z\\p\nmid A}}
                    (1-\lambda_p/p)\ll L^{-1-\gamma}\ell^{O(1)},\\
      N(u)&=\frac{A}{bru}
              V \prod_{\substack{p\mid u\\ p\le z}}(1-1/p)^{-1}
          +O_{D_0}\left(\frac{A}{bru}L^{-D_0}+A^{o(1)}\right)\\
          &=\frac{A}{br}\frac V{\varphi(u)}
          +O_{D_0}\left(\frac{A}{bru}L^{-D_0}+A^{o(1)}\right).
 \end{split}                                                        \tag{3}
$$
第一行由 Mertens、$A/\varphi(A)\ll\ell^{O(1)}$ 和 $\prod_{p\in\mathscr P}(1-1/(p-1))\ll L^{-\gamma}$。第二行的证明用奇偶相邻的 $O_{D_0}(\ell)$ 阶容斥。截断主项夹差至多 $(\sum_{p\le z}\lambda_p/p)^s/s!$，取 $s=\lceil C_{D_0}\ell\rceil$ 充分大可使它 $\ll L^{-D_0}$。保留的每个素数乘积 $t\le z^s=A^{o(1)}$，类数 $\le2^s$，舍入合计 $A^{o(1)}$。最后一行只补 $p>z$ 的因子，相对误差 $O(L/z)$，可吸收到任意对数精度。

取 $u=1$ 已给 $T_0$。对平方的展开逐对用两侧误差 (3)，没有把带符号项直接代入单侧上界。舍入至多 $U^2 A^{o(1)}\le A^{.125+o(1)}$，而 $A/(br)\ge A^{.25}$；另外 $\sum_{i,j\le U}1/[i,j]\ll L^3$，按最大公因子求和可见。故任意 $D_1>0$ 都有
$$
       T_2\le \frac{A}{br}\left(V\mathcal Q+
              O_{D_1}(L^{-D_1})\right),\qquad
       \mathcal Q=\sum_{\substack{i,j\le U\\(ij,AP)=1}}
                         \frac{\mu(i)\mu(j)}{\varphi([i,j])}.          \tag{4}
$$

## 4. 有许多被排除素数时的前缀

用 [302 式 (4)](302-a-thin-left-product-and-the-endpoint-prime.md) 的有限重排，定义
$$
      B(Y;D)=\sum_{\substack{m\le Y\\(m,DP)=1}}
                         \frac{\mu(m)}{\varphi(m)} .
$$
则
$$
      \mathcal Q=\sum_{\substack{g\le U\\(g,AP)=1}}
         \frac{\mu(g)^2\prod_{p\mid g}(p-2)}{\varphi(g)^2}
                         B(U/g;Ag)^2.                               \tag{5}
$$
事实上在非零项上 $\varphi(i)\varphi(j)/\varphi([i,j])=\varphi((i,j))$，把它按 $\sum_{g\mid(i,j)}\prod_{p\mid g}(p-2)$ 展开。302 的一般大小条件不能直接用于 $AP$，因为 $P$ 可能超过 $A$ 的所有固定幂。

令 $Y_0=\exp(L^\theta\ell^2)$。对 $1\le D\le A^2$ 有
$$
   |B(Y;D)|\ll
   \begin{cases}
       L^{\theta-\gamma}\ell^{O(1)}&1\le Y\le Y_0,\\
       L^{-D_2}&Y_0\le Y\le A,\quad D_2>0\text{ 任给}.
   \end{cases}                                                       \tag{6}
$$
短段用平方自由数的绝对 Euler 积 $\prod_{p\le Y_0,\ p\nmid P}(1+1/(p-1))$，由 $Y_0$ 包含全部被排除的素数即得。

长段先只排除 $D$。对任意固定 $h\ge2$，[302 式 (3)](302-a-thin-left-product-and-the-endpoint-prime.md) 的证明将幂 2 换成 $h$ 给出
$$
     \left|\sum_{\substack{m\le t\\(m,D)=1}}\frac{\mu(m)}{\varphi(m)}\right|
                       \ll_h\ell^{O_h(1)}(1+\log t)^{-h}.
$$
确实 [BridgeFinal.lean](major_bridge/BridgeFinal.lean) 的 `harmonic_mu_all` 在模数 1 时可取任意精度。把 $\mu(m)/m$ 卷上 302 第 2 节 $B=1$ 的局部因子，同一绝对矩 $\sum |g(d)|d^{1/\ell}\ll\ell^{O(1)}$ 足够，因为 $(1+\log d)^h\ll_h\ell^h d^{1/\ell}$。这一段没有把 $P$ 计入 $D$。

现在与仅支在 $p\in\mathscr P,\ p\nmid D$ 的数上的乘性系数 $a$ 卷积，$a(p^j)=(p-1)^{-j}$，其余素数的正幂取零。这精确去掉了这些素数上的 Euler 因子。取 $\sigma=L^{-\theta}$，有
$$
     \sum_d a(d)d^\sigma
           =\prod_{\substack{p\in\mathscr P\\p\nmid D}}
                          \left(1-\frac{p^\sigma}{p-1}\right)^{-1}
                \ll L^{O(1)}.
$$
因为 $p^\sigma\le\exp(1)$ 且 $\min\mathscr P$ 趋于无穷。$d>\sqrt Y$ 的绝对尾乘上 $L^{O(1)}$ 仍 $\ll L^{O(1)}\exp(-\ell^2/2)$。剩余 $d$ 有 $\log(Y/d)\ge L^\theta\ell^2/2$，取 $h$ 足够大即得 (6)。

(5) 的外系数非负，至多 $1/\varphi(g)\ll\ell^{O(1)}/g$。对 $g\le U/Y_0$ 用 (6) 的长段，合计省任意固定对数幂。对 $g>U/Y_0$，每个倍区间 $G\le g<2G$ 内满足 $(g,P)=1$ 的个数 $\ll G L^{-\gamma}$。用第 3 节的同一截断只筛 $\mathscr P$ 上的零类即可，因为 $G\ge U/(2Y_0)=A^{1/16-o(1)}$，舍入仅 $A^{o(1)}$。这些倍区间至多 $O(1+\log Y_0)$ 个。所以
$$
    \sum_{\substack{U/Y_0<g\le U\\(g,P)=1}}\frac1g
                      \ll L^{\theta-\gamma}\ell^2,\qquad
    \mathcal Q\ll L^{3(\theta-\gamma)}\ell^{O(1)} .
$$
代入 (4) 得 (2)，完成 (1)。若 $b$ 的范围有固定正宽的指数长度，这个求绝对值的步骤没有给出 $o(A)$。

## 5. 复算

`python -B -X utf8 collab/codex/check_495.py`。[程序](check_495.py) 核 1,000 个筛后 Gram 和、270 个完整局部周期的 14,698 个候选、8,000 个去 Euler 因子系数及 15,000 组指数。[SiftedPrefixSecondMoment.lean](SiftedPrefixSecondMoment.lean) 的 10 条局部定理与 493、494 合计 24 条，通过锁定的 Lean 4.36.0 和 Mathlib，公理仅限 `propext`、`Quot.sound`、`Classical.choice`。本篇的渐近界和上游解析输入未形式化。
