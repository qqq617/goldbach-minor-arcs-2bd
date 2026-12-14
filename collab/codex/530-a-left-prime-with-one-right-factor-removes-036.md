# 左边一枚素数与右边一个因子合用，消去第一盒的 036

## 1. 混合取列

沿 [417 式 (1)](417-a-marked-prime-in-any-short-product.md) 的逐个充分大偶数 $A$、独立区间及单位中心。在左短积 $U$ 中标出一枚素数 $p$，$U$ 由一至三枚指数至少 $.1336$ 且不整除 $A$ 的区间素数组成。写 $m$ 为左补积，$l$ 为公共模数，右内列分成 $r w$。各自尺度为
$$
 U\asymp N,\quad p\asymp B,\quad m\asymp M,\quad
 l\asymp P,\quad r\asymp R_1,\quad w\asymp R_2,\quad R=R_1 R_2,
       \qquad MN\asymp_{\log} A .
$$
要求 $(lrw,A)=1$，$r$ 的每枚素因子均大于 $A^{f+\epsilon_0}$，$\epsilon_0>0$ 固定。允许 $r=1$ 及 $(r,w)>1$。记
$$
 \begin{gathered}
 (x,\nu,\rho,q)=\log_A(B,N,R,PR),\quad
        f=\nu+\rho-q,\quad h=2q+f-1,\quad
                  S=B R_1,\qquad \sigma=\log_A S .
 \end{gathered}
$$
假设 $.529\le q\le.6015$，以下严格不等式均有固定余量，
$$
 \boxed{\begin{gathered}
    0<f<.1336,\quad 2f<x,\quad q+f<2/3,\quad 7\sigma<25 h,\\
    2f+h<\sigma,\qquad 2h<q,\qquad
      q+f+3\sigma/2+h/2<1,\qquad
      q+5f/4+\sigma/2+h/2<3/4 .
 \end{gathered}}                                                     \tag{1}
$$
则在 417 第 2–4 节和 [529 式 (1)](529-a-residue-on-one-divisor-of-the-inner-product.md) 的书面输入下，$J>0$ 任取，
$$
 \boxed{\displaystyle
     \sum_{m,l,U,r,w}\lambda_{m,l}\alpha_U\beta_r\gamma_w
       \left(\mathbf1_{lrw\mid A-mU}
            -\frac{\mathbf1_{(mU,lrw)=1}}{\varphi(lrw)}\right)
          \ll_J A\log(2A)^{-J}.}                                    \tag{2}
$$
$\alpha_U$ 是素数槽的标签数，可用分部求和附加对数。其余三列权各有固定次除数幂与对数幂包络。$r,w$ 之间只允许已作分离的权。这里 $\sigma$ 用到 $r$ 一次，$w$ 没有进入 $\sigma$。

## 2. 先分出公因子

取 $F=N/P,\ H=L^{C_1}P R^2/M,\ L=\log(2A)$。将 $\beta_r,\gamma_w$ 及 $\tau(r),\tau(w)$ 各自在 $L^{C_2}$ 截断。原和上超限项先多提取一份对应量除以截点，再合成 $t=rw$ 付移位除数矩与调和除数矩，如 417 第 2 节。此后 $t$ 上的总权仍有对数幂界，因为 $\tau(rw)\le\tau(r)\tau(w)$。只在完整周期、混合项及大公因子等处按 $t$ 合计，实际非零频率仍按有位置的 $(r,w)$ 求和。

按 417 第 2–3 节，在 $m,l$ 上 Cauchy 后使用单位解放大。两份标签写作 $t_i=r_i w_i$。相同短积及 $\delta=(t_1,t_2)>L^{C_3}$ 的真乘积和周期按 $F^{-1}$ 和 $L^{-C_3}$ 支付。小 $\delta$ 完整周期用 $PL^{C_3}/N$ 及一个真素数槽上的 Siegel–Walfisz。混合项的相对费用 $\lesssim R\sqrt{NR}/M$，指数为 $1.5(q+f)-1<0$。这些处理均不要求 $t$ 平方自由。

只剩 $\delta\le L^{C_3}$，于是 $(r_1r_2,\delta)=1$，$\delta\mid w_1,w_2$。对差为正的一半写
$$
 U_1=c_0,\quad U_2=d_0p,\quad
 c_0-d_0p=l\delta g>0,\qquad g\ll F/\delta .
$$
另一半交换两份。若两份短积有共同素数，它与 $l\delta$ 互素，须整除 $g$，因 $f<.1336$ 不可能。令
$$
 c=c_0 r_2 w_2/\delta,\quad d=d_0 w_1/\delta,\quad
 s=p r_1,\qquad C=NR/\delta,\quad D=C/S .
$$
原来的 $U_2 t_1/\delta$ 正好是 $d s$。以小 $\delta$ 和差式为前提，$(c,ds)=1$ 恰好保留
$(U_1,U_2)=(U_1,t_1/\delta)=(U_2,t_2/\delta)=(t_1/\delta,t_2/\delta)=1$。反向也推出 $(U_1U_2,l\delta)=1$。$r_1,w_1$ 的公因子会进入 $s,d$ 两处，允许 $(s,d)>1$。又因 $p$ 和 $r_1$ 的素因子下界，有 $(s,g)=1$。

## 3. 只保留 $p$ 的类

由 417 第 4 节，在 $m$ 上作 Poisson，$\mathcal L=l[t_1,t_2]$。非零频率相位为
$$
       \mathrm e\left(\frac{A a}{c_0\mathcal L}\right)
                   \mathrm e_c(Ag a\overline{d s}) .
$$
频率用 $H'=H/\delta$，提出 $M\delta/(P R^2)$。固定 $g\asymp G\ll F'=F/\delta$，实际只需对 $G\ge1/2$ 求和。外位置为 $g,c_0,d_0,w_1,r_2,w_2$，$l$ 由差式恢复。内位置为 $p,r_1,a$。实相位及光滑帽对 $a/H',r_1/R_1$ 的各阶导数只损对数幂，因为 $A H'/(N\mathcal L)\asymp_{\log}1$。对 $p$ 的依赖可先看成对
$(c_0-d_0p)/(P\delta g)$ 的依赖，后者单调，支集上总变差只损对数幂。具体可先对前两个连续坐标作带光滑截断的 Fourier 分离，各模式及一次变差都快速衰减。再把随外位置变化的 $p$ 权扩零，在长度 $O(B)$ 的共同整数段上作离散 Fourier 展开，按到零频的距离 $j$，系数由一次差分控制为 $\ll L^{O(1)}/(1+j)$。故逐模式只须对共同的 $(p,r_1)$ 权和整实轴频率帽估计，分离总损失为对数幂。

此时 $p\equiv c_0\overline{d_0}\bmod\delta g$。只在外位置上作 Cauchy，按全体 $i\bmod\delta g$ 的平方和代替这一个类。分解 $c,d$ 的重数至多除数级，现在才可将 $c,d$ 放宽到两列光滑正整数。平方中的类条件是 $p\equiv i$，$r_1$ 仍在内和。若先把 $r_1$ 放在外面，就不能使用这里的 $S$。

由 529 式 (1)，取该处参数 $F',H'$，有 $C^2\asymp_{\log}A F'H'$，$D\gg1$（按标签尺度，在常数倍内），$F'^2\lesssim B$。由 (1) 及 529 式 (4)，存在固定 $\epsilon_1>0$ 使 $W\lesssim D^2 S^3 A^{-\epsilon_1}/G$。因而相对首次方差目标，该块费用为
$$
   \lesssim \frac{\delta}{N^2 R^2}\sqrt{GCDW}
       \lesssim \frac{\delta C^2}{N^2 R^2} A^{-\epsilon_1/2}
        =\frac1\delta A^{-\epsilon_1/2} .
$$
合计模式、$G$ 和小 $\delta$，完成 (2)。

## 4. 第一盒

在 [446 式 (2)](446-six-remaining-right-factorizations-in-two-boxes.md) 的 I 型 $036$ 中，右三枚素数记为 $b_0,b_3,b_6$，取
$$
       U=X T,\quad p=X,\quad m=Y Z,\quad
       l=b_3 b_6,\quad r=b_0,\quad w=e .
$$
$T$ 为一枚或两枚素数均可。编号区间已保证严格次序。$e$ 的原标签及 $\mu(e)$ 留在 $w$，不需 $(e,b_0)=1$。乘积边界、$\log b$ 及原左权按 446 第 3 节与 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 在平方前分离。记 $o=\log_A b_0$，$t$ 为 $T$ 的代表指数。于是
$$
    .05810\le o\le .06030,\qquad \sigma=x+o,\quad
    f=x+t+o-\pi,\quad h=x+t+o+\pi+2\eta-1.
$$
在全闭盒上逐个代入端点有
$$
 \begin{gathered}
     .20805\le\sigma\le.21035,\quad .008\le f\le.01045,\quad
     .13285\le h\le.13540,\quad q+f\le.57290,\\
     x-2f\ge.12915,\quad o-f\ge.04985,\qquad
           7\sigma<25h .
 \end{gathered}
$$
529 式 (4) 的前两项及最后两分支的上界，按次序为
$-.05410,-.29170,-.043875,-.001625$。这保留了 $f,h$ 中 $\pi$ 的相反符号。故在所列书面输入下，逐个充分大的偶数 $A$ 有
$$
          \boxed{\qquad {\rm I}:\quad
                    \mathcal T_{036}\ll_J A L^{-J} .\qquad}         \tag{3}
$$
整项可删，不需要先取 [472 式 (4)](472-the-long-column-on-the-right-divisor-axis.md) 的子区间。

## 5. 复验

[程序](check_530.py) 核对 61,238 个位置，含 12,697 个非平凡 $\delta$，24,350 个同一右标签内部有重复素因子的例子及 17,827 个 $(d,s)>1$ 的例子，另核 32 组端点。[LeftAndRightInOneColumn.lean](LeftAndRightInOneColumn.lean) 核 8 条换元、尺度和连续余量。运行 `python -B -X utf8 collab/codex/check_530.py`。首次方差、谱估计及 (2) 和 (3) 未形式化。
