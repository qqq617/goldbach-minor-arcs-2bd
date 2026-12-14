# 移动截点附近一个除数和一对除数的带权估计

## 1. 计每一个标签

取 [504 第 1 节](504-cutting-the-original-prime-row-at-the-product.md) 的 $A,L,U,r,v,b,c$ 及全部原位置，记 $\ell=1+\log L$。本篇只用上界筛，不用图或谱估计。固定 $0<\epsilon<.01$，取任一组素数 $\mathscr P$ 满足
$$
   p\in\mathscr P\Longrightarrow p\le Z=\exp(\sqrt L),\qquad
         \sum_{p\in\mathscr P}\frac1p\ge (1/2-\epsilon)\log L-O(1).
$$
记 $P_*=\prod_{p\in\mathscr P}p$，用 $\sum^*$ 表示在 $rv+bc=A$ 的原行上附加 $(c,P_*)=1$，每行含权 $(\log v)(\log b)$。例如 [494 式 (7)](494-wider-bands-by-charging-only-first-appearances.md) 的任一避开条件均适用。以下 $\ll_\ell$ 允许损失 $\ell^{O(1)}$，参数均为固定常数。

对每个 $b$ 任取两实数 $E_i=E_i(b)\in[A^{.028},U]$，允许相等。固定
$$
      0<\alpha<\beta<1/2,\qquad
            \Delta=L^\alpha,\qquad H=\exp(L^\beta/2).
$$
取 $I_i=(E_i e^{-\Delta},E_i]$，用 $N_i(c)$ 计落在 $I_i$ 内的平方自由除数 $d_i\mid c$。对每个有序对 $(d_1,d_2)$，写
$$
           g=(d_1,d_2),\qquad x=d_1/g,\quad y=d_2/g .
$$
在两个窗口的 $N_1(c)N_2(c)$ 对中，以 $B_s(c)$ 计 $\min(x,y)<Z,\ \max(x,y)\ge H$ 的对，以 $B_l(c)$ 计 $\min(x,y)\ge Z$ 的对。$\omega(c)$ 为不同素因子数。则逐个充分大的偶数 $A$ 有
$$
 \boxed{\begin{aligned}
   \sum^* u^{\omega(c)}N_i(c)&\ll_\ell
             A L^{\alpha-1+u(1+2\epsilon)}
                                 &&(1/2\le u\le2),\\
   \sum^* B_s(c)&\ll_\ell A L^{2\alpha-\beta+4\epsilon},\\
   \sum^* u^{\omega(c)} B_l(c)&\ll_\ell
             A L^{2\alpha-2+2u(1+2\epsilon)}
                                 &&(1/2\le u\le1).
 \end{aligned}}                                                       \tag{1}
$$
这里 $u$ 是权参数。第二式容许 $x=1$ 或 $y=1$，上限不用两窗口相距很近的假设。第三式取 $u=1$ 时并不能直接给出 $o(A)$。下一篇会在同一批原行上取第一式 $u>1$、第三式 $u<1$。

## 2. 先固定公倍数

定义 $a_u(n)=\mathbf1_{(n,P_*)=1}u^{\omega(n)}$。固定原来的 $r,b$。对所有 $1\le w\le A^{1/8}$，有
$$
 \sum_{\substack{v,c\\rv+bc=A,\ w\mid c}}
                   (\log v)a_u(c)
        \ll_\ell \frac A{br}\ L^{-1+u(1/2+\epsilon)}\frac{a_u(w)}w .  \tag{2}
$$
若 $(w,A)>1$ 则没有原行。否则用 [500 式 (1)](500-positive-products-on-the-prime-row.md)，$\mathscr P$ 上取零，其余取 $u$。所需的放宽是将该文的上限 $A^{1/10}$ 改到 $A^{1/8}$。仍有 $r>A^{.127}>w$。在 500 第 2 节 $d\le A^{.051}$，故 $X=A/(brwd)\ge A^{.074}$，仍可吸收 $Y^8\log(2Y)\ll A^{.008}L$，包括 $V(Y)\gg(1+\log Y)^{-2}$ 的因子。第 3 节的首次越界、Euler 积及 $2^j$ 之和均不动。该文的 $\mathfrak s(A)D(w)\ll_\ell 1$，因为 $D(w)\ll(w/\varphi(w))^2$，将 $p>2$ 时的因子相除只余 $1+O(p^{-2})$。指数中的素数和至多 $u(1/2+\epsilon)\log L+O(1)$，得 (2)。

一个标签取 $w=d_i$，两个取 $w=[d_1,d_2]=gxy\le U^2$。因两个 $d_i$ 平方自由，$g,x,y$ 两两互素，故在第二种情形精确有
$$
              \frac{a_u(w)}{w}=
            \frac{a_u(g)}g\frac{a_u(x)}x\frac{a_u(y)}y.             \tag{3}
$$
随后才能去掉互素及平方自由限制。这里即使 $c$ 有重复素因子，$a_u(c)$ 也只计每枚一次。合计 $r,b$ 时 $\sum_r 1/r\ll1,\ \sum_b(\log b)/b\ll L$，所以 (2) 留下公因子 $A L^{u(1/2+\epsilon)}$ 乘除数的调和和。下面的调和估计对每个 $b$ 一致。

## 3. 调和和

对 $0<R\le2L$，令 $Q_u(R)=\sum_{\log n\le R}a_u(n)/n$。由 Euler 积，
$$
           Q_u(R)\ll L^{u\epsilon}
                     \max(1,R/\sqrt L)^u.                           \tag{4}
$$
事实上 $R\le\sqrt L$ 时可先放到 $\sqrt L$，其上限已包含全部 $\mathscr P$。更大时用 Mertens，另有 $\log(R/\sqrt L)+O(1)$ 的素数调和质量。高次幂在 Euler 积的对数中只付 $O(1)$。

对任意 $R\ge1$，一段对数长度至多 $2\Delta$ 的区间 $I\subseteq[R,2L]$，若 $R_0$ 为实际下端，$R_0\ge2\Delta$，则
$$
 \sum_{\log d\in I}\frac{a_u(d)}d
          \ll \frac{\Delta}{R_0}L^{u\epsilon}
                         \max(1,R_0/\sqrt L)^u.                    \tag{5}
$$
给各项乘 $\log d/R_0$，用 $\log d=\sum_{p^j\parallel d}j\log p$。拆下完整幂 $p^j$ 后，固定 $d/p^j$，内和中的 $p^j$ 仍落在对数宽度至多 $2\Delta$ 的区间中。按 Chebyshev 每个单位对数段的 $\sum_p(\log p)/p\ll1$，而 $\sum_p\sum_{j\ge2}j(\log p)/p^j$ 收敛。权 $u$ 有界。去掉互素条件，用 (4) 到 $R_0+2\Delta\le2R_0$ 即得 (5)。空区间按零计。下端或上端开闭不影响这个上界。

因此，$\log d\gg L$ 时 (5) 至多 $O(\Delta L^{-1+u(1/2+\epsilon)})$。应用于 $I_i$ 得 (1) 第一式。还要用两种较短的范围。

* $u=1,\ \log d\ge L^\beta/2$，则 (5) 至多 $O(\Delta L^{\epsilon-\beta})$，因为 $\beta<1/2$。
* $1/2\le u\le1,\ \log d\ge R\ge\sqrt L$，则 (5) 至多 $O(\Delta L^{u\epsilon-u/2}R^{u-1})$，这里 $u-1\le0$。

两处都可以先与附加下限取交，$R_0\ge2\Delta$ 对充分大的 $A$ 成立。

## 4. 一个小商或两个大商

在 $B_s$ 上先算 $x\le y$，反过来时交换窗口即可。$x<Z$，由 $gx\in I_1$ 知 $g\ge A^{.02}$。给定 $x$，则
$$
    |\log y-\log x-\log(E_2/E_1)|\le\Delta,\qquad
                            y\ge H.                                \tag{6}
$$
给定 $x,y$，$g$ 落在对数宽度至多 $\Delta$ 的区间。按 (4) 合计 $x$，再用 (5) 分别计 $y,g$（实际先对 $g$ 求和），连同 (2) 得
$$
      \sum^* B_s(c)
      \ll_\ell A L^{1/2+\epsilon} L^\epsilon
              (\Delta L^{\epsilon-\beta})(\Delta L^{\epsilon-1/2}).
$$
两窗口不同时，(6) 的中心随 $b$ 改变，不会增加对数长度。

在 $B_l$ 上取 $1/2\le u\le1$。若 $g\le A^{.01}$，则 $x,y\ge A^{.017}$。先给定 $g$，用两次长端的 (5)，再用 (4) 对 $g$ 求和。此项至多
$$
       \ll_\ell A L^{2u(1/2+\epsilon)}
                         (\Delta L^{-1+u(1/2+\epsilon)})^2 .
$$
余下 $g>A^{.01}$。仍可先算 $x\le y$。将 $\log x$ 以 $[R,2R)$ 分段，$\sqrt L\le R\le L$，仅有 $O(\ell)$ 段。对 $g$ 用长端估计，对 $y$ 用 (6) 的第一式及 $\log y\ge R$，再对 $x$ 用 (4)。每段费用为
$$
 \begin{aligned}
 &\ll_\ell A L^{u(1/2+\epsilon)}
   (\Delta L^{-1+u(1/2+\epsilon)})
        (\Delta L^{u\epsilon-u/2}R^{u-1})
                   (L^{u\epsilon-u/2}R^u)\\
 &\ll_\ell A L^{2\alpha-2+2u(1+2\epsilon)} .
 \end{aligned}
$$
末步 $2u-1\ge0$，可用 $R^{2u-1}\le L^{2u-1}$。这证明 (1)。没有把 $\sum^*1$ 解释成独立概率，两个窗口只在 (3) 之后进入正的调和和。

## 5. 复验

[脚本](check_506.py) 核 41,248 对平方自由数的权和比值限制、60,000 条对数分解及 16,224 组块指数。[WeightsForTwoDivisors.lean](WeightsForTwoDivisors.lean) 的 10 条定理检查筛余量、(6)、四种指数合计以及有限标签的单射计数。执行 `python -B -X utf8 collab/codex/check_506.py`。式 (1) 的无穷估计尚未形式化。
