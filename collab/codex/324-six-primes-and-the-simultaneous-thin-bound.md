# 六枚左素数和同时靠近端点时的计数

## 1. 目标及两种精度

用 [323 第 1 节](323-five-primes-with-a-large-factor.md) 的 $A,b,e,\pi,\eta,q,L,U$ 及单位类中心。左边六枚区间素数均 $>\lfloor A^{.1336}\rfloor$，不整除 $A$，乘积 $n\in I_A$。排序记作 $P_x,\ldots,P_w$，在格代表点用
$$
   .1336\le x\le y\le z\le t\le u\le w,\qquad x+y+z+t+u+w=1
$$
表示按 $\log n$ 归一的指数。$q\in(.529,.5625]$ 仍用 $\log A$。只要求左侧原权至多 $O(L)$，在独立区间上可用有限次对数分离与分部求和去掉。右权是 $(\log b)\lambda_e,\ |\lambda_e|\le\tau_3(e)$，$\tau_3=\mathbf1*\mathbf1*\mathbf1$。实际应用允许绝对常数倍。先照 322、323 作端带、重复、穿格及对数分离，端点与排序只须有固定多个比较。对满足
$$
                         t+u+w\ge q+.0002                            \tag{1}
$$
的整格，在所引书面估计下，逐个充分大的偶数，乘上所述权的 $D_{be}(n)$ **合计**为 $O(A L^{-1/2})$。特别是 $w\ge.2774$ 时，$5(t+u+w)\ge2+3w$，所以 $t+u+w\ge.56644$，(1) 自动成立。

精确地，第 2 节中用方差估计的整格可取任意 $O_J(AL^{-J})$，允许 $\lambda_e$ 有任意固定除数幂及对数幂包络。第 3 节则在真行和中心上分别用 $\tau_3$，直接估计所有窄带的并集，不能在此处再乘一个分格数。各格使用归一化指数只改变 $o(1)$。若由实际的比较保证 (1)，先用格内相应实际代表点即可。

## 2. 选三枚

短素数先用 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md)，余下可设 $2q+6x+7/96\ge2-.0003$。若 $x>.173$，这个不等式也自动成立。

* 若 $u+w+q\le.9998$，由 [310 式 (2)](310-seven-primes-and-the-two-six-prime-ranges.md) 取 $t,u,w$，内列为 $t$。有 $t\le.2,\ t+u+w\le.5992$。该文给出的 $q\ge17/32$ 下限在这里改为 $.529$，对应的整个参数范围已在 [323 式 (3)](323-five-primes-with-a-large-factor.md) 复核。
* 若 $u+w+q\ge.9998,\ u\le.205$，改取 $x,u,w$，则 $q+.0084\le x+u+w\le.5992$。当 $x+w+q\le.9998$ 时用相同判据，内列为 $u$。否则 $x+w\ge1-q-.0002$，结合 $4x\le q+.0002$ 和短素数下界给 $q\ge.5504$，故满足 [318 式 (2)](318-removing-the-upper-six-prime-range.md)。该文用 $x+y$ 作内列的证明适用。完整 $be$ 留在方差外面，六枚的标签不需要指定哪枚充当 $a$。
* 以下 $u+w+q\ge.9998,\ u\ge.205$。本次改取 $P_zP_tP_w$，记该整数为 $V$，$\nu=z+t+w$。若 $V/b$ 在格上能保证超过所需的 $L^{B_*}$，取 $j=1,\ \rho=\eta$，以 $P_w$ 为内列。否则整格留到第 3 节。$B_*$ 按格数和各列分解所需精度预先取定。

最后一种选择满足
$$
 \begin{gathered}
 .5\le\nu\le.5278,\qquad .21865\le w\le.2606,\\
 3\nu-\pi+2\eta-1-w
   \le 1.1877-3(x+y)-2u\le-.0239.                                    \tag{2}
 \end{gathered}
$$
第一条下界由 $z\ge x,\ t\ge y,\ w\ge u$。对角上界直接用 $\nu=1-x-y-u,\ q+w\ge.9998-u$，不需要短素数法的下界。取 $f=\nu-\pi,\ h=\nu+\pi+2\eta-1$，则
$$
 0\le f\le.0613,\quad .058\le h\le.1528,\quad
 1.5(\nu+\eta)-1\le-.114,\quad 2h-q\le-.25.
$$
若 $w\le.24$，用 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md)，$\tau=w$，六阶谱指数至多 $-.0065$。其余 $w>.24$ 时沿 [319 第 2 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 及 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md)。两枚较短素数均比差商大固定幂，$H$ 也比内素数短固定幂。相同素数的非零模式指数
$$
 \nu+\eta+1.5w-1+7/64+f+h/2-w\le-.012 .
$$
不同素数的指数按 322 式 (3) 取 $\mathscr S(\nu+\eta,w,q)$。前四项至多 $-.014$，最后的正部至多 $.01$。这些估计只要求 $V/b$ 超过足够大的对数幂，因 (2) 及上述谱项都有固定余量。确实，第一次平方使用 [009 第 2 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的大筛及重复计数，第二次分离只用 $F\ll A^{.0613+o(1)}$，$G$ 从 1 起，按 301 中 $G(F/G)^{7/64}$ 求和。故此处允许 $f=0$ 的极限。

## 3. 两组素数同时集中

对留下的整格取固定 $C_1$，使格上 $V/b\le L^{C_1}$。由于 $V^2\ge n\ge A/L^{C_0}$ 及 $b\le\sqrt A$，每个实际标签都满足
$$
 b\ge\sqrt A/L^{C_1+C_0/2},\qquad
 \frac{P_t}{P_x},\ \frac{P_w}{P_u}
  \ \le\ \frac{P_zP_tP_w}{P_xP_yP_u}
       =\frac{V^2}{n}\le L^{2C_1+C_0}.                               \tag{3}
$$
两条左侧比较只用了排序。故四枚较短素数都在 $P_x$ 的固定对数倍内，后两枚也彼此在固定对数倍内。

记 $\ell=1+\log L$。包含所有这些标签的素数倍区间笛卡尔积并集内，左标签总数至多
$$
                            \ll A\ell^4/L^5.                         \tag{4}
$$
倍区间放宽最多把 $n\le A$ 和 (3) 各放大固定常数。先对 $P_x$ 取全段倒数和，费用 $O(1)$。随后 $P_y,P_z,P_t$ 各用 $O(\ell/L)$。固定这四枚，$P_u$ 与 $P_w$ 之积在 $A/(P_xP_yP_zP_t)$ 的固定对数倍内，且两者比也在固定对数倍内，故 $P_u$ 还可用 $O(\ell/L)$。最后按乘积上界用 Chebyshev 对 $P_w$ 计数，得到 (4)。这里每个素数都大于 $A^{.1336}$，放宽后至少为该量的固定正倍，所有倒数估计在同一范围有效。

现在对 $|\lambda_e|$ 用 $\tau_3(e)$，左权和 $\log b$ 合付 $O(L^2)$。单位中心按每个 $n$ 用
$$
 \sum_{e\le U}\frac{\tau_3(e)}{\varphi(e)}
  \le \left(\sum_{i\le U}\frac1{\varphi(i)}\right)^3
  \ll L^3,\qquad
 \sum_{b\ {\rm 满足}\ (3)}\frac1{\varphi(b)}\ll\ell/L .
$$
首式用 $\varphi(i j)\ge\varphi(i)\varphi(j)$。中心故至多 $O(A\ell^5/L)$。

真行采用 [302 第 3 节](302-a-thin-left-product-and-the-endpoint-prime.md) 的上界筛，但本次不展开 Möbius 前缀的平方。具体地，保留 $(B e,A)=1$，以该文式 (6) 的非负 $W_z(B)$ 及光滑帽覆盖每一段的真素数 $b$，$z=A^{1/1000}$。允许所有 $e\le U$，所以无需任何依赖 $B$ 的端点。左边取上述倍区间并集，保持各素数不整除 $A$，指定 $P_x$ 为短列。这里 $x\le1/6$，放宽后该条件有 $o(1)$ 误差。乘积可能大于 $A$，但 $P_x\nmid A$ 保证不等于 $A$。上界筛展开有 $B=d k$，$d\le A^{.002}$，公共模数 $d e\le A^{.0645}$，$k$ 的尺度指数在 $[.498,.5]$，总模数指数在 $[.5,.5625]$，均容许对数幂。故 [302 式 (8)](302-a-thin-left-product-and-the-endpoint-prime.md) 的每一上界仍成立。由该文所引 279 的方差，可将真同余换成单位中心，合计任意负对数精度。$d,e$ 的外权含 $\tau_3(e)$，合并 $de$ 后仍有固定阶除数幂包络。

换完再重组 $W_z$，由该文式 (6) 在每个 $B$ 倍区间有 $\sum W_z(B)/\varphi(B)\ll\ell^{O(1)}/L$。只有 $O(\ell)$ 个这样的倍区间。借 (4) 和上面的 $L^3$ 界可得
$$
    \ll L^2\frac{A\ell^4}{L^5}\frac{\ell^{O(1)}}L L^3
          = O(A\ell^{O(1)}/L).
$$
此界在原始真项及单位中心上都支付了绝对值，覆盖 (1) 中全部未走方差的格。前面的其余格用任意对数精度，结论成立。

## 4. 复核

运行 `python -B -X utf8 collab/codex/check_324.py`。[复算](check_324.py) 在 95,000 组有理尺度上检验分支，其中 60,571 组符合 (1)，另用 177,100 组有序六元组核对 (3) 的乘积比较。用 `--smt` 可再用 Z3 验证连续尺度没有遗漏。[SixUpperBand.lean](SixUpperBand.lean) 中的 8 条局部引理已在锁定 Lean 4.36.0 和 Mathlib 下复编，无警告，仅用三项标准公理的子集。上界筛、素数计数与无穷估计未形式化。
