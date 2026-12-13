# 五素数修正项中保留拆出的那一对

## 1. 要估计的和

从 [378 式 (1)](378-removing-the-six-prime-remainder.md) 的 $\mathcal H_4^{(344)}$ 出发。取任一充分大的偶数 $A$，$L=\log(2A)$。保留 [322 第 1 节](322-the-four-prime-intervals.md) 的整数端点和指定槽，按 [325 第 3–5 节](325-two-rectangles-and-one-half-weight.md) 选整格，右列在每格上已还原为真素数 $b$ 与 $\mu(e)$。指数记号如下。
$$
 \begin{gathered}
  x\le y\le z\le w,\quad x+y+z+w=1,\quad y\le.2774,\quad w\le y+z,\quad
    x\ge.13938,\\
  \pi=\log_A b,\quad\eta=\log_A e,\quad
  q=\pi+\eta,\quad .529\le q\le.5625,\quad \pi\le.5,\quad \eta\le.0625,\\
             .512\le\max(x+w,y+z)\le q+.00021 .
 \end{gathered}                                                       \tag{1}
$$
左列指数按 $\log n$ 归一，取每格一组实际标签。$n,A-n\ge A/L^{C_0}$，改回 $\log A$ 及格内变动均只有一致 $o(1)$ 的影响。最后一个上界已先用 322 第 3 节。以下希望把最大的左素数 $W$ 展开为粗糙整数，保留另外三枚 $P_x,P_y,P_z$。四列中 $a$ 的标记不动。对新出现的五素数项写 $W=P P'$ 且 $P\le P'$，两枚都是 $>\lfloor A^{.1336}\rfloor$ 的素数，指数 $r\le s$，$r+s=w$。要估计的具体式子为
$$
  \sum_{\rm 格}
   (\log v)(\log b)\mu(e)
     \left(\mathbf1_{be\mid A-P_xP_yP_z P P'}
            -\frac{\mathbf1_{(be,P_xP_yP_z P P')=1}}{\varphi(be)}
     \right) \ll_J A L^{-J} \quad (J>0).                            \tag{2}
$$
其中 $(be,A)=(P_xP_yP_z P P',A)=1$。拆出的一对乘积保留 $W$ 的区间及指定的左槽比较，沿 325 在新物理格上先处理重复和边界。只在独立列上要求 (2)。$P$ 或 $P'$ 的指数不超过 $.13938$ 的格可先由 [344 式 (2)](344-the-short-prime-through-13938.md) 连同其低段输入去掉。主要范围是
$$
          .13938\le r\le s,\qquad x+r+s\le q+.00021,\qquad w\ge .36 . \tag{3}
$$
这里以及后文的分界若须在拆分前后加减一致 $o(1)$，都在证明中取有余量的条件。目标是证明 (2) 后再用 [004 第 3–4 节](moments/004-the-long-integer-factor.md) 的两种补全处理整数列。

## 2. 为什么考虑三枚的整模估计

若 $s\ge.2774$，按 $x,r,s$ 的次序取 [323 式 (1)](323-five-primes-with-a-large-factor.md)，因 $x\le y\le z$ 且 $x+r+s\le q+.00021$，已得 (2)。当 $s<.2774$ 时，直接取这三枚，第一次平方中的短积可以比 $be$ 小。改取其他三枚也可能遇到等号。例如在
$$
          x=y=r=s=3/16,\quad z=1/4,\quad \pi=1/2,\quad\eta=1/16       \tag{4}
$$
的极限尺度上，不含 $z$ 的三枚恰与 $be$ 等长。含 $z$ 的三枚有 $\nu=5/8,\ \sigma=1/4$，$\sigma$ 是标记的 $z$，第二次平方的对角满足 $2\nu-\sigma=1$。在 [309 第 2 节](309-six-slots-through-1099-over-2000.md) 取极小的辅助指数 $\alpha>0$ 可以处理这条等号，但该文最后一步的谱指数为
$$
            -1+(\nu+q)/2+1.5(\sigma+\alpha)+7/64
                    =5/64+1.5\alpha>0.
$$
这组尺度只用来说明需要改进哪一行，不据此推断原和很大。

考虑一般的 $\nu,\sigma$，把 $f=\nu-q,\ h=\nu+q-1$ 与辅助素数指数 $\alpha$ 固定。针对 (4)，先要求
$$
   f>\alpha>0,\qquad h<\sigma,\qquad 2\nu-1-\sigma<\alpha,\qquad
   \sigma+\alpha<2h,\qquad 7(\sigma-h)>\sigma .
$$
拟把上述谱指数中 $7/64$ 的一项换为
$$
   (.25-\sigma-\alpha)_+
     +\tfrac14\big(3(f+\alpha)-25\sigma/32\big)_+
     +\tfrac12\big(\sigma+\alpha-h-6(\sigma+\alpha)/17\big)_+ .       \tag{5}
$$
还需另外计入相同素数、很短的对偶块、两坐标轴及大 Hecke 除数。比如 (4) 取 $\alpha=.001$，则 (5) 等于零，预期主指数为 $-.02975$。后续给出各项条件，凡未由这些条件覆盖的格暂留。
