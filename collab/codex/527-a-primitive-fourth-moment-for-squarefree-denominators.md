# 平方自由分母的本原第四矩

## 1. 定理

取 [525](525-large-divisors-on-primitive-rays.md) 的 $Y,L,K,S,H,V,\mathcal S$ 和 $\phi_s$。表内每个 $s$ 平方自由且 $\omega(s)\le K\le(\log L)^3$。任取 $1\le C\le Y^3$，写
$$
   F(c,x)=\sum_{\substack{s\in\mathcal S\\(s,c)=1}}
       \sum_{h\ne0}\phi_s(h/H)\mathrm e_s(-h x\bar c).
$$
则
$$
 \boxed{\displaystyle
       \|F\|_{C,4}^4\ll L^{O(K^2)}(C^2 V+S^4)(S H)^2 .}             \tag{1}
$$
这里用 525 的本原方向正权，不限 $(h,s)=1$。所付 $L^{O(K^2)}=Y^{o(1)}$ 对上述全部 $K$ 一致。先有互素频率的情形由 [526 式 (1)](526-prescribed-divisors-lower-the-number-of-primes.md) 的归纳给出，再在第 4 节恢复其余频率。

## 2. 含指定除数的方向权误差

设 $\mathsf P(k-1)$ 成立，$1\le k\le K$。写 $z_s$ 为 525 的互素频率列。可先取其实部或虚部，因为频率取反仍为互素频率。把 $\mathcal S$ 限于 $0\le\log(s/S_0)\le\delta$ 的一段，$S_0\in[S,2S]$，$0<\delta\le 1/10$，仍保留原来 $S,H$ 的尺度。固定这段后设
$$
 X_T=\sup_{\lambda_s\in[-1,1]}
       \left\|\sum_s\lambda_s z_s\right\|_{T,4},\qquad
                \mathcal B_T=(T^2V+S^4)(SH)^2,\quad T\in\mathcal I_k^+ .
$$
上确界取实标量。复标量模长不超过 1 时相同范数至多 $2X_T$。本节的一般项为四元组 $s_1,\dots,s_4$ 两两互素，$m=\prod s_i,\ u=m/S_0^4$，单项乘子 $\prod_i\lambda_{s_i} z_{s_i}(c,x)$。对所有这类四元组和本原方向求和，考察权
$$
           \sum_{\substack{d\mid m\\d>1}}\mu(d)\,
                                  u^{-1}P(d R_T/u) .
$$
也允许此处将 $u$ 整体改为 1。我们证明所得和的绝对值对任意固定 $\varepsilon>0$ 至多
$$
 \boxed{\displaystyle
      \varepsilon X_T^4+
                  O_\varepsilon(L^{O(K)} M_{k-1}^4 \mathcal B_T).}   \tag{2}
$$
对 $d>V$，按 [520 式 (2)](520-a-fourier-sign-with-positive-ray-sums.md)，权的这一部分至多 $O(2^{4k}(1+V R_T)^{-12})$。先取绝对值，再用 525 式 (1) 首行即够。

对 $1<d\le V$，先将 $u^{-1}P(d R_T/u)$ 分离。取 [521 第 4 节](521-the-fourth-moment-on-primitive-directions.md) 的实轴帽，把其中 $G_r$ 换为
$$
      \chi(v)e^{-\delta v}P(r e^{-\delta v})/P(r),\qquad r=d R_T .
$$
两个导数有绝对常数上界，Fourier 变换 $\ll (1+|\xi|)^{-2}$。每个模式只把列换成 $\zeta_s z_s$，$|\zeta_s|\le1$，并留下共同的 $P(R_{T/d})$ 及受上述可积界控制的方向因子。对 $u=1$ 的版本直接用原列。

用 [524 第 3 节](524-six-mobius-factors-in-a-fourth-power.md) 分配 $d_1d_2d_3d_4=d$。在每个模式、每个方向上先对四元组用 524 式 (1) 首行，再对方向用四次 Hölder。得到至多 $2^{12k}$ 乘
$$
                        \prod_i\|N_{d_i}(\zeta z)\|_{T/d,4} .
$$
当 $d_i>1$，由 $P(R_{T/d})\ll P(R_{T/d_i})$ 及 526 式 (2)，每个因子至多 $U_T/d_i$，其中 $U_T=L^{C_1K}M_{k-1}\mathcal B_T^{1/4}$，取足够大的绝对常数 $C_1$。当 $d_i=1$，按 $N_1^2=|Z_1|^2+B$，同样比较 $P$ 后至多 $O(X_T+U_T)$。至少有一个 $d_i>1$。积分再求和，利用
$$
           \sum_{d\le V}\frac{\tau_4(d)}d\ll L^4
$$
可将小除数总费用估为 $L^{O(K)}U_T(X_T+U_T)^3$。用 Young 不等式得 (2)。这个估计对固定 $\delta$ 一致，且放大 $M_{k-1}$ 的次数至多为四次，和原矩的次数相同。

## 3. 两个正矩同时归纳

令 $C\in\mathcal I_k$，$D=S_0^4/(CV)$，则 $C,D\in\mathcal I_k^+$，并有
$$
             (C/D)\mathcal B_D\asymp\mathcal B_C .
$$
记 $Q_T(\lambda)=\|\sum_s\lambda_s z_s\|_{T,4}^4$，$\mathcal E_T(\lambda)$ 是 524 的两两互素和按 $P(R_T)$ 在本原方向上的加权和。由 524 式 (3) 和 526 式 (2)，有
$$
 \begin{aligned}
 Q_T(\lambda)&\le2\mathcal E_T(\lambda)
                          +O(L^{O(K)} M_{k-1}^4\mathcal B_T),\\
 \sum^*P(R_T)|\mathcal E(\zeta z)|&\le32 X_T^4
                          +O(L^{O(K)} M_{k-1}^4\mathcal B_T).
 \end{aligned}                                                       \tag{3}
$$
若 $S=1$ 则 $H=1$ 结论直接成立。否则对每个四元组用 525 第 1 节的局部变换和 520 式 (3)。原权、对偶权中 $P_m$ 与 $P$ 的差分别由 (2) 支付。剩下的对偶差 $u^{-1}P(R_D/u)-P(R_D)$ 完全按 521 第 4 节分离，模式的共同界为 $O(\delta(1+|\xi|)^{-2})$，故由 (3) 次行，其含 $X_D^4$ 的费用只为 $O(\delta) X_D^4$。

于是先取 $\varepsilon$，再取 $\delta$，均为足够小的**绝对**常数。由 (3) 首行和双边等式，得
$$
 Q_C(\lambda)+(C/D)Q_D(\lambda)
        \le \tfrac18(X_C^4+(C/D)X_D^4)
            +O(L^{O(K)}M_{k-1}^4\mathcal B_C).
$$
分别对两项取上确界后相加，吸收右边的四分之一。这给出
$X_C\ll L^{O(K)}M_{k-1}\mathcal B_C^{1/4}$。合并固定多个素数乘积区间及实虚部只需固定常数。由 $M_0=1$，可取
$$
              M_k=L^{C_2 K k}\qquad(0\le k\le K)
$$
其中 $C_2$ 充分大且绝对。这完成互素频率归纳。所有求和交换都可先固定表和 $Y$ 进行，$P$ 的尾绝对可和，分离只用可积的一维 Fourier 上界。

## 4. 恢复全部非零频率

按 $a=(h,s)$ 写 $s=a m,\ h=a b$，则 $1\le a<H$，$(m,a)=(m,b)=1$。对每个固定 $a$，$c$ 上多一个 $(c,a)=1$ 的条件，在取第四范数时可以去掉。内相位成为 $\mathrm e_m(-b x\bar c)$，新的尺度为 $S/a,H/a$，纵横比仍为 $V$，帽取 $\phi_{am}$。新表仍由平方自由数构成，至多 $K$ 枚素因子。用 $\mathsf P(K)$，这一份所需的体积上界满足
$$
    \left(C^2 V+(S/a)^4\right)\left(SH/a^2\right)^2
                               \le a^{-4}\mathcal B_C .
$$
四次范数相加只需 $\sum_{a<H}1/a\ll L$，即得 (1)。这里保留的是 $h\ne0$，若将 $h=0$ 也放进 $F$，上面的分解不适用。

## 5. 复验

[程序](check_527.py) 核 144 个除数分配、24 组方向修正、916 个有限和中的 41,544 个频率及 2,280 组吸收不等式。[SquarefreeFourthMomentInduction.lean](SquarefreeFourthMomentInduction.lean) 的 8 条局部定理含 Young 不等式、两份上确界、共同尺度及 $a^{-4}$。运行 `python -B -X utf8 collab/codex/check_527.py`。解析估计和归纳尚未形式化。
