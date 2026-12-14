# 放宽到合数直线后的两个公因子

## 1. 合并后的 Kloosterman 和有多大

取 [544](544-smoothing-the-two-columns-on-the-determinant-line.md) 的 $l,r,d,b$、光滑权和 $\mathcal U$，并用 [546 式 (1)](546-the-single-kloosterman-sum-after-two-completions.md) 的 $\mathcal K$，包括其中两个不同的频率标签。可以让 $r$ 取与 $A$ 互素的任意整数，$l$ 可与 $r$ 和 $A$ 有公因子。以 $0\le w(l,r)\lesssim 1$ 的共同外权求和也成立。由 [521 式 (1)](521-the-fourth-moment-on-primitive-directions.md)，
$$
    \boxed{\displaystyle
      \mathcal U,\quad |\mathcal K|\ \lesssim\
                   \Gamma_* F S^2 H/\sqrt S,\qquad
                        \Gamma_* F=N^2 S V .}                       \tag{1}
$$
这给 546 的带符号和一个估计。还可以在 (1) 的 $|\mathcal K|$ 中先对每个固定 $(l,r)$ 将 $s,t,h_i,i,j$ 都加起来，再对这个内部和取绝对值，最后按 $w(l,r)$ 求和。确实 546 式 (2) 在每个 $(l,r)$ 处的差为**非负**对角项，内部的 $\mathcal U$ 也非负，所以逐项用两者之和即可。不能由此在每对 $s,t$ 上先取绝对值。

## 2. 小公因子时并不要求 $Y$ 本原

固定任意小的 $\delta>0$，以下所有 $A^{O(\delta)}$ 在最后付。截断及 $g=0$ 按 544 第 2 节。其余 $u=d+g l\ne0,\ c=r u,\ X=r n+g b$。写
$$
        k=(c,X)=e k_0,\qquad e=(r,g),\quad (e,A)=1,\quad
                       k_0\mid A,\quad k_0\mid u.
$$
先取 $k_0\le A^{.05}$。对同一 $c,X$ 的两对 $Y=(d,n),Y'=(d',n')$，由 $d X-c n=A g$，仍有 $A\mid k(dn'-d'n)$。用 $(e,A)=1$，只须
$$
    k_0 |dn'-d'n|\ll_{\log} A^{.05+3\delta}N^2 V
                      \ll A .
$$
最后的比值趋于零，因为 $.05+f-\sigma\le-.222055$，$\delta$ 足够小。故两方向平行。由 $(d,n)\mid A$ 和 $d\ne0$，给定方向，包含两个符号也只有 $2\tau(A)$ 种。$g$ 随之固定，$r$ 由 $c$ 的除数选择，$l=(c/r-d)/g$，再由 544 式 (1) 的行列式确定 $b$。总重数 $\lesssim1$。这里既没有假设 $e=1$，也没有假设 $(d,n)=1$。

$k\ll F A^{.05+\delta}$ 小于每个 $s$，可同时除去 $k$ 并将第一坐标变正。在 521 中取尺度 $C/k$，其中 $C=NS$，则
$$
      \log_A\frac{C/k}{S H}\ge z-h-f-.05-\delta+o(1)
                                    \ge.05938-\delta+o(1),
                       \qquad C/k\le S^2 .
$$
矩形因截断会放大 $A^{O(\delta)}$，由射线权的幂尾只损 $A^{O(\delta)}$。因此第四矩在所有这些位置上至多
$$
 \begin{aligned}
  &\lesssim A^{O(\delta)}
   \sum_{\substack{k_0\mid A\\ k_0\le A^{.05}}}
   \sum_{e\ll F A^\delta}
       \left(\frac{C^2 V}{e^2 k_0^2}+S^4\right)(S H)^2\\
  &\lesssim A^{O(\delta)} C^2 V(S H)^2 .                           \tag{2}
 \end{aligned}
$$
此处第二项按所有 $e$ 付了一次 $F$，用 $F S^4/(C^2 V)\asymp_{\log} S^3/A$，其指数至多 $-.099445$。这也是没有把 $k\mid A$ 从素数 $r$ 的情形搬来的原因。用 544 式 (3) 和截断总位置数 $\lesssim A^{O(\delta)}\Gamma_* F$，Cauchy 后得 (1) 的量级。

## 3. 大公因子

对 $k_0>A^{.05}$，先取 $k_0\mid A$，非零 $u$ 是 $k_0$ 的倍数，至多 $O(N A^\delta/k_0)$ 种。固定 $u,d$ 后 $g\mid u-d\ne0$，$l$ 随之固定，再给 $r$ 至多 $O(S)$ 种。$b$ 在模 $p=l r$ 的一类中，至多 $O_{\log}(V A^\delta)$ 种。因此总位置数 $\lesssim A^{O(\delta)-.05}\Gamma_* F$，不再分别枚举 $e$。$r\nmid X$ 给 [536 第 3 节](536-integral-slopes-in-a-lattice-of-index-a.md) 的非整数斜率界，付 $\lesssim S^2$ 每点即可。取 $\delta$ 足够小并恢复各尾，得 (1)。

[程序](check_547.py) 复核 36,456 个位置，其中 2,100 个 $k$ 不整除 $A$，19,512 个 $Y$ 不本原。另查 16 组角点。[TwoPartsOfThePlaneCommonFactor.lean](TwoPartsOfThePlaneCommonFactor.lean) 复核 7 条局部结论。运行 `python -B -X utf8 collab/codex/check_547.py`。这里仍然保留 $H/\sqrt S$ 的中心缺口。
