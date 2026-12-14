# 在行列式直线上放宽两个坐标

## 1. 光滑大权

用 [539](539-one-line-for-the-retained-right-prime.md)、[543](543-the-single-row-and-its-reduced-frequencies.md) 中第一盒 $56$ 的 $N,P,S,H,V=S/H,\ F=N/P$ 和 $Y=(d,n)$。改用 $p=l r$ 专记乘积，不表示素数。取
$$
     B=P S V L^{C_2},\qquad L=\log(2A),\qquad
           \Gamma_*=N P S V\asymp_{\log} A .
$$
先选充分大的固定 $C_2$ 使 539 中所有 $|b|\le B$。取 $l\asymp P,\ r\asymp S,\ (r,A)=1$，两者都可以取全部这样的正整数。$l$ 不要求与 $A$ 互素。放宽到
$$
    d,b\in\mathbb Z,\qquad (d,p)=1,\qquad
         d b\equiv A\bmod p,\qquad n=(d b-A)/p .                   \tag{1}
$$
保留 $B_\gamma(m,g)=(r(md+g l), m r n+g b)$，以 $\gamma=(d,n,r,l)$ 记标号。$\phi_s$ 及 $z_s$ 为 [534](534-the-unique-short-direction-in-the-first-box.md) 的共同帽和斜率和，素数 $s\asymp S,\ s\nmid A$。对每个固定 $r$ 可只取 $s\nmid r$，因为 $s\mid r$ 时第一坐标被 $s$ 整除，该列自动为零。

取非负实偶 Schwartz 函数 $\Phi,\Psi,\psi$，实变换用负号，三份变换均支于 $[-1,1]$。要求在 539 所用 $d/N,\ b/B,\ g/F$ 的固定范围上分别至少为 1，按 543 第 1 节的缩放构造。定义
$$
 \begin{aligned}
   U_\gamma&=\sum_{g\in\mathbb Z}\psi(g/F)
                       \left|\sum_s z_s(B_\gamma(1,g))\right|^2,\\
   \mathcal U&=\sum_{l,r}\sum_{d,b\ {\rm in}\ (1)}
                         \Phi(d/N)\Psi(b/B)\,U_\gamma .
 \end{aligned}
$$
原始标号确有 $(d,p)=1$，因 $l<d<r$ 且 $d,r$ 是素数。因此
$$
         \boxed{\mathcal U\lesssim\Gamma_* F S^2 A^{-\epsilon_0}}  \tag{2}
$$
对固定 $\epsilon_0>0$ 是 539 式 (4) 的充分条件。这里的大权放在整行绝对平方之后，未将原短素数的系数直接改成光滑权。可在放大时插入支在相同倍区间、在实际位置至少为 1 的非负有界 $l,r$ 权。

## 2. 不要求 $d$ 是素数

由 $p\asymp P S$ 且 $B/p\gg V$，对每个固定 $l,r,d$，$b$ 的总权 $\ll B/p$。故全部标号总权
$$
            \ll N B\lesssim \Gamma_* .                             \tag{3}
$$
$d=0$ 被 $(d,p)=1$ 排除。任取足够小的固定 $\delta>0$，可截于
$|d|\le N A^\delta,\ |b|\le B A^\delta,\ |g|\le F A^\delta$，被截的贡献按平凡界和 Schwartz 尾为任意负幂。为此先定 $\delta$ 再定衰减阶数。由 (1)
$$
       |n|\ll_{\log} N V A^{2\delta},\qquad
             (d,n)\mid A,\qquad (b,r)=1 .                           \tag{4}
$$
写 $u=d+g l,\ c=r u,\ X=r n+g b$。因 $l>1$ 且 $(d,l)=1$，$u\ne0$。有 $d X-c n=A g,\ u b-l X=A$。

在 $0<|g|\le F A^\delta$，由 $|g|<r$ 及 $(b,r)=1$，$r\nmid X$，故 $c\nmid X$。对 $g=0$，$c\mid X$ 当且仅当 $d\mid n$，也即 $d\mid A$。故非整数斜率位置照 [536 第 3 节](536-integral-slopes-in-a-lattice-of-index-a.md) 得 $\sum_s|z_s|\lesssim S,\ \sum_s|z_s|^2\lesssim S H$。$d\mid A$ 的零行只用 $|Z|\lesssim S H$，其标号总权至多 $\lesssim B\lesssim\Gamma_*/N$。所以
$$
 \boxed{\begin{aligned}
   &\mathcal U\text{ 中 }g=0\text{ 的总贡献，加上 }
                        g\ne0\text{ 的同素数对角}\\
   &\hspace{8mm}\lesssim\Gamma_*(S^2+S^2 H^2/N+F S H)
                    \lesssim\Gamma_* F S^2 A^{-.01182}.             \tag{5}
 \end{aligned}}
$$
最后一步用 $2h-z-f\le-.01182,\ f\ge.02734,\ h-\sigma\le-.147155$。若要把同素数项整列删掉，包括 $g=0$ 上同素数项，也可直接用 (5)。$g=0$ 上异素数交叉项的绝对值至多为整个平方与对角之和。

## 3. 合数 $r$ 的公因子

后面还需保持 542 的精度。对 $g\ne0$ 令
$$
           e=(r,g)=(r,X),\quad k=(c,X),\quad k_0=k/e .
$$
由于 $(e,A)=1$，由 $u b-l X=A$ 以及 $k/e\mid u$ 得
$$
                 \boxed{k_0\mid A,\qquad k_0\mid u.}               \tag{6}
$$
具体地 $k/e\mid u$ 由 $k\mid r u,\ (k,r)=e$ 约去。若把 $k\mid A$ 直接从 542 的 $m=1$ 照搬到合数 $r$，会漏掉 $e$。例如 $A=42,\ l=2,\ r=25,\ d=3,\ b=14,\ n=0,\ g=5$ 给 $c=325,\ X=70,\ k=5$。有限例只说明整除关系。

[脚本](check_544.py) 核 24,730 个标号及 148,380 个非零移位，含合数 $d$、负整数和 $l$ 与 $A$ 有公因子的情形。[SmoothColumnsOnTheDeterminantLine.lean](SmoothColumnsOnTheDeterminantLine.lean) 核对 8 条局部代数及例外行的预算。运行 `python -B -X utf8 collab/codex/check_544.py`。(2) 仍待证明。
