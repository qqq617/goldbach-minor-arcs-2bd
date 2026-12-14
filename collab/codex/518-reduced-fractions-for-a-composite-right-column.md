# 右内列含一枚素数和一个整数时的约分

## 1. 两种权

沿用 [517 式 (2)](517-a-right-prime-and-the-actual-projective-sample.md)，允许右内列改为
$$
 t=jv,\qquad j\asymp R,\qquad v\asymp V\ {\rm 为素数},\qquad
 S=RV,\qquad a=\log_A R\ge0,\qquad w=\log_A V .
$$
各区间独立，允许 $j=1$。$(jv,A)=1$，不限制 $(j,v)$ 或 $(jv,l)$。保持 $\nu=\log_A N,\ q=\log_A(PS),\ \sigma=a+w$ 以及 $f=\nu+\sigma-q,\ h=\nu+\sigma+q-1$。假设
$$
 \boxed{\begin{gathered}
     .529\le q\le.5625,\qquad 0<f<.1336,\qquad
              \nu+a+w<2/3,\quad \nu+a<2w,\\
                  2h<\min(w,\nu+a) .
 \end{gathered}}                                                      \tag{1}
$$
严格处有固定余量。当内权可写为 $\beta_j\gamma_v$，各有固定除数幂和对数幂包络时，在 [517](517-a-right-prime-and-the-actual-projective-sample.md) 的书面输入下有
$$
  \boxed{\displaystyle
     \sum_{m,l,U,j,v}\lambda_{m,l}\alpha_U\beta_j\gamma_v
            D_{ljv}(mU)\ll_J A L^{-J}}                              \tag{2}
$$
对每个固定 $J>0$ 成立。若改为任意联合内权 $\beta_{j,v}$，最后一行加强为 $2h+a<\min(w,\nu+a)$ 也足够。外权 $\lambda_{m,l}$ 可联合，$U$ 仍为 [417](417-a-marked-prime-in-any-short-product.md) 的独立真素数短积。

## 2. 新的外位置

先把 $t$ 的所有标签合在一起，每个整数的重数至多 $\tau(t)$。由 [476 第 2 节](476-a-short-right-factor-beyond-the-old-diagonal.md) 的第一次方差归约（到第二次 Cauchy 以前为止），完整周期和混合项可照用，因 $P/N=A^{-f+o(1)}$ 且 $1.5(\nu+a+w)-1<0$。删掉 $U_1=U_2$ 和 $\delta=(t_1,t_2)>L^{C_2}$。固定余下的 $\delta$，写
$$
  t_1=\delta s,\quad t_2=\delta r,\quad
          U_1=u,\quad U_2=d,\quad u-d=l\delta g>0 .
$$
另一半交换。$g\ll F/\delta,\ F=N/P$。因 $f<.1336$，保留下来的 $(u,d)=1,\ (ur,ds)=1$。$v\asymp V$ 是素数且 $w>2h>0$，因此第一份 $t_1=jv$ 中有 $\delta\mid j$。写 $j=\delta i,\ s=iv$。所需相位为
$$
       {\rm e}\!\left(\frac{A k}{u l\delta i v r}\right)
                    {\rm e}_{ur}(A g k\overline{d i v}) .
$$
光滑权和实相位在 $k/(H/\delta), i/(R/\delta),v/V$ 上作分离，$H=L^{C_1} P S^2/M$。各模式用 [476](476-a-short-right-factor-beyond-the-old-diagonal.md) 的对数预算。也可只把 $i$ 分离，保留 $v/V$ 对帽的依赖。内层只余 $v\nmid ur$，因为 $(ir,u)$ 中的 $i$ 限制和 $(i,r)=1$ 已在外层，$v$ 与 $l$ 允许有公因子。$v\nmid A$ 可以加入素数表。

令 $c=ur\asymp NS/\delta,\ x\equiv A g\overline{di}\bmod c$。固定一个分离模式，要求
$$
 \mathcal R=\sum_{u,d,r,g,i}^{\dagger}
       \left|\sum_{\substack{v\asymp V\\v\nmid c}}\sum_{k\ne0}
         \psi_v(k\delta/H)\,{\rm e}_c(k x\bar v)\right|
          \lesssim N^2 S^2 A^{-\epsilon_1}                          \tag{3}
$$
某个 $\epsilon_1>0$ 即可。这里 $\lesssim$ 可损任意小幂，固定对数幂及除数幂已经提出。$\dagger$ 仍保留原外位置，$l$ 由差式唯一确定。按 (1)，$0<f<h<w$，故 $g<c$，且 $(c,A)=1$，从而 $x\not\equiv0\bmod c$。

## 3. 公因数的两个相反作用

按 $b=(g,i)\asymp B$ 分块。该块中

* 总位置数 $\lesssim N^2 S R/B$。固定 $u,d$ 后 $g$ 是 $u-d$ 的除数，$b$ 是 $g$ 的除数。每个 $b$ 至多 $O(R/(\delta B))$ 种 $i$，其余 $r$ 至多 $O(S/\delta)$ 种。
* 每个 $c,x$ 的原像数 $\lesssim B$。确实，$r\mid c$ 给出 $u$。两组原像满足 $c\mid g_1d_2 i_2-g_2d_1 i_1$，右边绝对值 $\ll FNR/\delta^2<c$，因为 $f<w$。故有同一正有理数 $g/(di)$。又 $(g,d)=1$，所以其既约分子分母恰为 $g/b,d i/b$。选 $b$ 后 $g$ 唯一，$d$ 是既约分母的除数，$i$ 也随之确定。

令 $C=NS$。由 $2h<\nu+a,\ \nu+a<2w$，有 $V(H/\delta)<C/\delta<V^3$ 的固定余量。用 [516 式 (1)](516-simultaneous-multiples-in-the-fourth-moment.md) 的满表参数 $V$，在每块上取四次 Hölder，得到
$$
 \begin{aligned}
 \mathcal R_B^4
   &\lesssim (N^2 S R/B)^3 B\, C^2(VH)^2(1+V^2/C),\\
 \boxed{\displaystyle
   \left(\frac{\mathcal R_B}{N^2 S^2}\right)^4
    \lesssim \frac1{B^2}\left(\frac{H^2}{V}+\frac{H^2}{N R}\right).}
                                                                    \tag{4}
 \end{aligned}
$$
对数级 $\delta$ 的放缩被 $\lesssim$ 吸收。各块求和即得 (3) 和 (2)。这里 $NR$ 的好处来自在同一个第四矩中累加所有 $i$ 的样本。若忽略 $b$，会把非本原分数的重复算得过少。

联合权的情形改为先固定 $i$。对每个 $c$，由 $(i,c)=1$，乘 $\bar i$ 是非零类的置换。于是可用 [517 第 3 节](517-a-right-prime-and-the-actual-projective-sample.md) 的原像估计，每个 $i$ 只有 $\lesssim N^2 S$ 个位置，且允许帽随 $i$ 变。对 $i$ 的至多 $O(R)$ 份作三角不等式，所得 (4) 右边把 $B^{-2}$ 换成 $R$。这证明第 1 节的另一种断言。

## 4. 复验

[程序](check_518.py) 枚举 69,105 个原位置，其中 31,416 个与先前像重合，固定 $b$ 后同像仍可有 7 个不同的分解。另核 255,277 组相位和双同余及 432 组有理尺度。[CompositeRightProjectiveFibres.lean](CompositeRightProjectiveFibres.lean) 的 8 条局部定理核交叉相乘、约分、重数和两套费用。运行 `python -B -X utf8 collab/codex/check_518.py`。未形式化的部分包括第一次方差、射影四次矩和解析结论 (2)。
