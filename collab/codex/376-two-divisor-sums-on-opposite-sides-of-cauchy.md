# 两次平方之间和之后的除数分别计数

## 1. 目标及记号

在 [370](370-an-absolute-estimate-in-a-shrinking-strip.md) 外侧取
$$
                      L^{-9/20}<\Delta<.00002,\qquad L=\log(2A).
$$
按 [341 第 2 节](341-two-right-factors-and-the-smallest-left-prime.md) 和 [350 第 1–2 节](350-two-fourth-moments-for-the-six-prime-range.md) 的顺序进行。为免与层因子混用，这里把 $(l,A)=1$ 的容斥除数写成 $\mathfrak t$，把 $v_0\mid A$ 专留给第二次平方后的 Hecke 关系。用 350 的
$$
      p=P_x,\quad d=P_yP_w,\quad l=bj_0,\quad m=P_z P_t P_u,
       \qquad N=B_1D,\qquad F=N/P,\qquad S=B_1 R^2 .
$$
$B_1,D,P,M,R$ 依次是 $p,d,l,m,r$ 的尺度。第一次平方后两份左积写成 $c,dp$，两枚右素数为 $u_1,v\asymp R$，$R\ge A^{.0624}$。由 369 及 [374 第 5 节](374-a-logarithmic-fourth-moment-of-the-inverse-column.md)，有 $MN\asymp_{\log} A$，$F\ge A^{.03}$，$F\le A^{.06272}$。本篇的目的是在临界项中将求和的额外损失限制在 $\exp(O(\sqrt L))$。

## 2. 在非零频展开以前截短容斥

先在 $(l,A)=1$ 下处理完整周期及去掉相同标签，至 350 第 2 节的 $(c,dp)=1,\ u_1\ne v$。考虑真乘积减真周期，$c-dp=\pm lg$，$g>0$。单位条件、互素性、$(g,u_1v)=1$ 等照 350。展开 $(l,A)=1$ 后，每份仍保留 $l\mid c-dp$，真乘积取
$$
          m c\equiv A\bmod l u_1,\qquad
          m d p\equiv A\bmod l v.
$$
由于 $(c,dp)=1$，$c,dp$ 均与 $l$ 互素。两同余相容，给出模 $l u_1 v$ 的一类，即使 $(l,A)>1$ 也是如此。后者是放宽后的定义。原来 $(l,A)=1$ 时与真乘积相同，放宽的行按容斥抵消。不要在此附加 $(m,l)=1$。

固定 $\mathfrak t\mid A,\ \mathfrak t\mid l$。有
$$
    \boxed{\displaystyle
         |\text{真乘积}|_{\rm abs}+|\text{真周期}|_{\rm abs}
              \ll L^{C}\frac{MN^2}{P\mathfrak t}.}                 \tag{1}
$$
这里 $|\cdot|_{\rm abs}$ 表示该部分所有行先取绝对值。第一次放宽后 $m,l$ 的大权有界，标签的绝对权和重数至多对数幂。

对真乘积，$\mathfrak t\mid m$。写 $m=\mathfrak t m_1$，从
$$
                      A/\mathfrak t-m_1 c\ne0
$$
取除数 $l/\mathfrak t$。非零由 $c>1,\ (A,c)=1$。$u_1$ 是 $A-mc$ 的大素因子，只有有界个可能。再数 $dp\equiv c\bmod l$，至多 $O(N/P)$ 种，分解为标签的重数有界。整数 $A-mdp$ 同样非零，其大素因子 $v$ 的选择也有界。若 $m_1$ 的支撑非空，则
$$
 \sum_{m_1\asymp M/\mathfrak t,\ c\asymp N}
     \mathbf1_{m_1c\ne A/\mathfrak t}
                \tau(|A/\mathfrak t-m_1 c|)
       \ll \sum_{\substack{j\ll MN/\mathfrak t\\j\ne A/\mathfrak t}}
                        \tau(j)\tau(|A/\mathfrak t-j|)
       \ll L^C MN/\mathfrak t.
$$
最后由 Cauchy、$\sum_{n\le X}\tau(n)^2\ll X\log^3(2X)$ 及 $A\ll L^C MN$ 得到。真周期直接按 $O(P/\mathfrak t)$ 个 $l$、$O(N^2/P)$ 对左积计数，乘 $O(M/(P u_1 v))$ 后按两枚右素数的倒数合计。这证明了 (1)。

取 $T_0=\exp((\log L)^3)$，$\alpha=1/\log L$。将 $A$ 的各素因子升序排列，第 $i$ 枚至少为 $i+1$，共有 $O(L)$ 枚，故
$$
   \sum_{\substack{\mathfrak t\mid A\\\mathfrak t>T_0}}
            \frac{\mu^2(\mathfrak t)}{\mathfrak t}
     \le T_0^{-\alpha}\prod_{p\mid A}(1+p^{-1+\alpha})
     \le \exp(-(\log L)^2+O(\log L)).
$$
所以 (1) 可在任意对数精度下删去这部分。余下至多 $T_0$ 份可在第二次 Cauchy **之前**逐个取绝对值。对每份，$d$ 在模 $g\mathfrak t$ 下是单位，因为 $g\mathfrak t\mid c-dp$ 且 $(c,dp)=1$。350 式 (3)–(4) 直接适用。

## 3. 位置重数放到周期列

固定 $\mathfrak t\le T_0$，取第二次平方后无公共标签的模式。$s=p u_1 v,\ t'=p' u_1' v'$，$Q=s t'$。均按物理格的实际整数取值。$Q\asymp S^2$ 平方自由、$(Q,A)=1$，且有 374 第 1 节规定的素因子大小。$g\mathfrak t\mid p-p'$，$p\ne p'$。固定 $s,t'$ 后，分解为素数标签的选择数有绝对上界，$i\bmod g\mathfrak t$ 由 $p$ 确定。定义 $M_{s,t'}\ge1$ 为有贡献的这一对在 $g$ 和标签上的重数，则
$$
             \sum_{s,t'} M_{s,t'}^a\ll_a S^2 L^{O_a(1)}
                                   \quad(a>0\ \text{固定}).        \tag{2}
$$
右边允许在左边每份再乘 $\tau(g)$ 的任何固定幂。确实 $g$ 的选择数及 $\tau(g)$ 均至多 $\tau(|p-p'|)$。固定 $p$ 后用长 $O(B_1)$ 的正整数差的除数矩，再乘 $O(B_1 R^4)$ 种其余标签。按格删去某些位置只会改善此上界。

记 $P_\pi$ 为第一列归一化范数，$U_\pi$ 为第二列归一化范数。固定分离后的一个共用模式，使 $U_\pi$ 只依赖 $(s,t')$ 和表示。$\langle\cdot\rangle_Q$ 如 348 式 (4)，有
$$
 \begin{aligned}
  &\frac1{S^2}\sum_{\rm 位置}
        \langle |\lambda_\pi(A/v_0)| P_\pi U_\pi\rangle_Q\\
  &\le
 \left(\frac1{S^2}\sum_{\rm 位置}
                  \langle|\lambda_\pi(A/v_0)|^2\rangle_Q\right)^{1/2}
 \left(\frac1{S^2}\sum_{\rm 位置}
                  M_{s,t'}\langle P_\pi^4\rangle_Q\right)^{1/4}
 \left(\frac1{S^2}\sum_{s,t'}\langle U_\pi^4\rangle_Q\right)^{1/4}.
 \end{aligned}                                                       \tag{3}
$$
这是在两列放入 $M_{s,t'}^{1/4}$ 和 $M_{s,t'}^{-1/4}$ 的 Hölder 不等式，末项每个有序对只出现一次。由 374 第 5 节，$Q>A^{.53}$ 且 $g^3 Q^{-25/64}\le A^{-.01}$。故前两项用 [371 式 (3)](371-a-quantitative-trace-bound-at-the-original-level.md) 和 [375 式 (1)](375-a-logarithmic-fourth-moment-of-the-periodic-column.md)，只费固定对数幂以及输入辅助参数和原谱高的固定幂。

## 4. 第二次平方后的除数与连续谱

若各 $v_0$ 在 (3) 以外及末因子中合计给出 $v_0^{-1/2}\tau(v_0)^C$，则
$$
       \sum_{v_0\mid A}\mu^2(v_0)
              \frac{\tau(v_0)^C}{\sqrt{v_0}}
       =\prod_{p\mid A}(1+2^C/\sqrt p)
       \le\exp(O_C(\sqrt L)).                                      \tag{4}
$$
仍只用升序第 $i$ 枚素因子的初等下界。这与第 2 节的 $T_0$ 相乘也满足所需精度。所有已有固定幂余量的部分可直接用 $\tau(A)\ll_\epsilon A^\epsilon$。

另核对无公共标签时的连续谱。这部分在 [353 第 2 节](353-the-six-prime-range-after-the-signed-transform.md) 原来只按 $A^{E_0+o(1)}$ 估计。由于 $Q$ 平方自由，本原连续来源只有 $C=1$。原谱高先取任意小幂。保留 $|k|\asymp K,\ D'=C_2 HS/K\ge1,\ |j|\asymp J_1\lesssim GS$ 的块，仍在原始两列上工作。以 $\lesssim$ 允许任意预定小幂。按 350 的记号，
$$
  \sup_{\pi\ {\rm cont.}}\mathscr P_\pi\lesssim\sqrt{J_1},\qquad
  \langle1\rangle_{Q,{\rm cont.}}\lesssim Q^{-1},\qquad
  \langle\mathscr Q_\pi^2\rangle_{Q,{\rm cont.}}
        \lesssim H^{-1}+(D')^{-1}.
$$
第一式用 372 第 2 节和 $|\lambda_\pi(n)|\le\tau(n)$。第二式用本原层 1 上的 371 式 (1)，取单个指标 1。第三式是把旧空间范数求和后用 371 式 (1) 和 341 式 (12)，$K/v_0\ll Q$。层外 $\lambda_\pi(A/v_0)$ 也至多 $\tau(A)$。三式合用，在 350 式 (5) 之前的谱和中比原有界多出
$$
                \sqrt{J_1/Q}\lesssim\sqrt{F/S}\le A^{-.10}
$$
的节省（可在最后取小幂稍小的余量）。$D'$ 的 $\theta$ 次幂仍由 $H\ge (HS)^{2\theta}$ 和 $\theta<1/2$ 支付，$\theta=7/64$。高谱尾仍按原有大筛及分部积分。这使连续谱无需调用尖点的有符号变换，也没有留下 $\tau(A)$ 的临界损失。
