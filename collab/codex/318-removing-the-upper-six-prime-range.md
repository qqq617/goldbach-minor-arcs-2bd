# 消去最大素数超过 $A^{.296}$ 的六因子余项

## 1. 结论

沿用 [310 第 1 节](310-seven-primes-and-the-two-six-prime-ranges.md) 的记号与端点。在 $\mathcal U_6$ 中把 $H(n,W)$ 的第三行改为零，即令
$$
 H_<(n,W)=
 \begin{cases}
     -15\log n,&\lfloor A^{.212}\rfloor<W\le\lfloor A^{1/4}\rfloor,\\
     -3(4\log n+\log W),&\lfloor A^{1/4}\rfloor<W\le\lfloor A^{.272}\rfloor,\\
     0,&\text{其余},
 \end{cases}
$$
得到 $\mathcal U_{6,<}$。在所引书面输入下，对每个充分大的偶数 $A$，
$$
 \boxed{\displaystyle
   \mathcal T_5(A)=\frac1{120}\mathcal U_{6,<}(A)+O(A L^{-1/2}),\qquad
   I(A)=2\mathcal T_3(A)+\frac1{60}\mathcal U_{6,<}(A)+O(A L^{-1/2}).}   \tag{1}
$$
$\mathcal T_3$ 如 [308 第 7 节](308-four-slots-through-529.md)，$be>A^{.529}$。这里 $\mathcal T_5$ 按 310 取 $be>A^{.5495}$。第二式还用 [314 第 7 节](314-short-variance.md) 消去 $C^\circ$。第一式的改动只需在真素数上处理 310 式 (5)，不把粗糙数当成素数。

## 2. 选择两枚作内列

按 310 第 3–4 节做过薄段处理和固定物理格后，六枚左素数的指数为
$$
 .1336\le x\le y\le z\le t\le u\le w,\qquad
       x+y+z+t+u+w=1+o(1).
$$
设 $q=\log_A(be)$，保留的上段有
$$
 .5504\le q\le .5625,\quad x+w\ge1-q-.0002,\quad
     y+z+t+u\le q+.0002,\qquad 2q+6x+7/96\ge2-.0003 .               \tag{2}
$$
纯数允许一致的 $o(1)$ 扰动。$w$ 那枚素数记为 $d$，前两枚素数之积记为 $s$，余下三枚之积为 $m$。尺度为 $D,S,M$，$P$ 取前两枚区间端点共同的下界，指数为 $x$。$Q$ 为 $be$ 的尺度，$N=DS,\ MN\asymp_{\log} A,\ F=N/Q,\ H=L^4 Q/M$。置
$$
   \sigma=x+y,\quad \nu=w+\sigma,\quad f=\nu-q,\quad h=\nu+q-1 .
$$
此处 $\nu\le.5992$，$4y\le q+.0002$。又
$$
 \begin{gathered}
   .2672\le\sigma\le .28135,\qquad
   .0084\le f\le 1-3x-q\le 7/192+.00015<.03662,\\
   .1334\le h\le.1617,\qquad h-f\ge.1008,\qquad
   \sigma-h=1-w-q\le x+.0002 .
 \end{gathered}
$$
故符合 [317 式 (1)](317-the-paired-column.md)。关键边界是
$$
       \nu+1.5\sigma-1=1.5(x+y)-(z+t+u)+o(1)\le o(1).                \tag{3}
$$
五枚较短素数等尺度时右边没有固定负余量。下文在第二次开平方之前再省 $A^{-\kappa/2}$。

## 3. 第一次平方

对上述每个独立格证明单位类中心差为 $O_J(A L^{-J})$，任意固定 $J$。各标签取不整除 $A$ 的区间素数。先分离对数权及排序，重复和穿界的处理同 310。$s$ 由两枚互异素数构成，格上乘积重数有绝对上界。用 $l$ 表示整数 $be$，允许 $m,l$ 上的联合外权有固定对数幂和除数幂包络。写 $\alpha_n$ 为格内 $ds=n$ 的标签权，分部求和后可取标签计数。内列差为
$$
         \sum_n\alpha_n
            \left(\mathbf1_{mn\equiv A\bmod l}
                     -\frac{\mathbf1_{(mn,l)=1}}{\varphi(l)}\right).
$$
取 $R_0=A^\kappa$，$\kappa>0$ 足够小，满足 317 第 6 节且小于 $.0001$。照 [278 第 2 节](278-the-whole-large-third-prime-range.md) 对 $a\in(R_0,2R_0]$、$(a,lA)=1$ 的素数作平均，再把 $n$ 按模 $a$ 的单位类分组。此处 $a$ 专指辅助素数，$\mathcal T_5$ 原标签已在左六枚之中。Cauchy 后只须证明
$$
 \sum_{\substack{l\ge1\\(l,A)=1}}w_0(l/Q)
   \sum_a\sum_i^*\sum_m\psi(m/M)
    \left|\sum_{n\equiv i\bmod a}\alpha_n
      \left(\mathbf1_{mn\equiv A\bmod l}
           -\frac{\mathbf1_{(mn,l)=1}}{\varphi(l)}\right)\right|^2
    \ll_J \frac{M N^2}{Q} L^{-J}.                                    \tag{4}
$$
$w_0,\psi$ 是覆盖所需区间的非负光滑大权。外权的平方费用 $\ll M Q L^{O(1)}$，因为分组前平均的分母平方支付了对所有余类及辅助素数求和的费用，只损对数幂。完整周期必须合计辅助素数再用大筛。

* 同 278 改减模 $la$ 的全部单位类均值只会增加完整周期方差。每个 $la$ 有 $O_\kappa(1)$ 种拆分，$Q R_0/N\le A^{\kappa-.0084+o(1)}$。按 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)，诱导中的非平凡除数至少 $A^{.1336+o(1)}$，小导子在 $d$ 列用 Siegel–Walfisz。$\alpha_n$ 是三枚素数的区间计数，固定另两枚后这一列仍是整个区间去掉整除 $A$ 的素数。乘性大筛给任意对数精度。
* 双中心及混合项按 278。每类均值 $\ll N/(R_0\varphi(l))$。混合项固定第一份时第二份只有 $O(N/R_0)$ 种，补全时 $\sum_{0<|h_1|\ll H}(h_1,n)^{1/2}\lesssim H$。相对费用 $\lesssim\sqrt N/M$，指数 $\le1.5(.5992)-1=-.1012$。两份 $n$ 一样时的真项与周期项相对至多 $\lesssim R_0/F$。
* 余下两份写为 $c,ds$，$c-ds=l f_0\ne0$，$(c,ds)=1$。因为 $|f_0|\ll F$ 小于所有左素因子，共同素因子只能来自 $l$，而原格点要求 $(l,c ds)=1$。由 $a\nmid l$ 得 $a\mid f_0$。

在最后一项先除去 $a^2\mid f_0$，再撤掉 $a\nmid l$，始终保留 $a\mid f_0$。按真项和周期项分别处理。前一误差固定 $m,c$，由 $l\mid A-mc$ 取 $l$，再对每个 $a$ 数 $ds\equiv c\bmod la^2$，合计相对 $\lesssim R_0/F+1/R_0$。$A-mc\ne0$ 因为 $c>1,\ (c,A)=1$。后一误差先按 $a\mid l$ 取 $a$，只需数 $ds\equiv c\bmod la$，相对 $\lesssim1/F+1/R_0$。周期项先固定 $c,l$ 并乘 $M/l$，界相同。写
$$
        f_0=\pm a g,\quad g\asymp G,\quad
                        1\le G\ll F/a,\quad (a,g)=1 .
$$
对 $(l,A)=1$ 展开为 $\sum_{\delta\mid(l,A)}\mu(\delta)$。可保留所有 $\delta\mid A$，因为下面用类平方和放宽模 $g\delta$ 的条件，没有损失 $\delta$ 倍。即使 $l$ 与 $A$ 不互素，真项仍是单个 $m\equiv A\bar c\bmod l$ 及其周期均值。

## 4. 第二次平方只放宽一部分同余

固定 $a,\delta,G$ 及符号。按 277 式 (5)–(6) 在 $m$ 上作 Poisson，保留 $0<|h_1|\le H$，另有任意小尾项。提出 $M/Q$ 后，每个 $a$ 的目标尺度是 $N^2/a$，因为 (4) 还要合计 $a$。按 [284 第 4 节](284-the-balanced-three-prime-window.md) 的分离，先在 $h_1/H$ 作光滑 Fourier 展开，再在 $s$ 上按总变差与子区间分离。$l=(c-ds)/(\pm a g)$ 关于 $s$ 单调，归一化后的权在 $s$ 上总变差没有 $F/(aG)$ 的损失。留下共同的 $\lambda_s$ 与光滑 $\eta(h_1/H)$，相位为
$$
                      {\rm e}_c(A a g h_1\overline{ds}).
$$
负号可取共轭。$\delta\mid l$ 要求 $ds\equiv c\bmod a g\delta$。$d$ 是单位，因 $d\nmid A$ 且 $d>a,g$。又 $(a,g\delta)=1$。在 $g,c,d$ 上作 Cauchy，位置数 $\ll G N D$。只对模 $g\delta$ 用全部类平方和覆盖指定类，**模 $a$ 仍保留指定类**。放宽 $c,d$ 为非负光滑大权后，要证下面的 $\mathcal W/\mathcal D$ 有固定幂节省
$$
\begin{split}
 \mathcal W={}&\sum_{\substack{g\asymp G\\(g,a)=1}}
    \sum_{\substack{c,d\ge1\\(c,ad)=1}}
       w_1(c/N)w_2(d/D)\sum_{i\bmod g\delta}
 \left|\sum_{\substack{s\asymp S,\ (s,c)=1\\s\equiv i\bmod g\delta\\
                                      ds\equiv c\bmod a}}
       \lambda_s\sum_{h_1\ne0}\eta(h_1/H)
                         {\rm e}_c(A a g h_1\overline{ds})\right|^2,\\
 \mathcal D={}&\frac{(N^2/a)^2}{G N D}
                  =\frac{D^2 S^3}{G a^2}.
\end{split}                                                         \tag{5}
$$
$s$ 原有素因子限制及 $(s,A)=1$ 都在 $\lambda_s$ 中。展开为 $s,s'$，有 $a g\mid s-s'$。两相位合并为 $\mathrm e_c(A a g k\overline{d s s'})$，其中 $k=h_1 s'-h_2 s$。

若 $k=0$，每对 $s,s'$ 至多有 $O(H(s,s')/S)$ 个非零频率对。由 $\sum_{s,s'\ll S}(s,s')\lesssim S^2$ 和每个 $c$ 只有 $O(D/a)$ 个 $d$，相对费用
$$
               \lesssim a G^2 H/S\lesssim F^2 H/(a S).
$$
即使丢掉 $1/a$，指数也至多 $2(.03662)+.1618-.2672=-.03216$。

## 5. 补全和三种公因子

$k\ne0$ 时，在 $d\equiv c\bar s\bmod a$ 内补全，取 $d\equiv a y\bmod c$。用 $(a,c)=1$ 得
$$
 \frac{D}{a c}\sum_{j\in\mathbb Z}
      \widehat w_2(j D/(a c))\,{\rm e}_a(j\bar s)\,
                     S(A g k\overline{s s'},j;c).                     \tag{6}
$$
两重逆元的模数分别为 $a,c$。当 $s\ne s'$，$(g,s,s')$ 合计 $\lesssim S^2/a$，因 $s\equiv s'\bmod a$，且 $g$ 只取 $s-s'$ 的除数。$s=s'$ 时 $O(GS)\ll S^2/a$。在 $j=0$ 用 Ramanujan 和及 $\sum_{c\asymp N}(A g k,c)/c\lesssim1$，除以 (5) 目标后至多 $\lesssim G H^2/(D S)$，其指数至多 $2(.1618)-.5504<0$。

其余 $0<|j|\ll_{\log}a S$，对 $(c,a)=1$ 用容斥分成 $a_0\mid c$，$a_0=1$ 或 $a$。在 $|j|\asymp J,\ |k|\asymp K\le K_0=C_0 H S$ 上分离 $c/N$ 及光滑权，照 284 式 (9) 和 277 第 6 节保留两列频率的光滑性。谱界外部归一化为 $D\sqrt{ss'}/a\asymp D S/a$，Bessel 自变量的尺度为
$$
 X\asymp\frac{\sqrt{A G K J}}{S N}
       \asymp_{\log}\left(\frac{aG}F\frac K{K_0}\frac J{a S}\right)^{1/2}.
$$
因为 $A H\asymp_{\log} Q N$。对每组符号，$j$ 列含 (6) 的模 $a$ 加性相位。

**互素。** 使用 317 式 (2)。相对 (5) 的费用至多
$$
 \begin{split}
 \lesssim\frac{(D S/a)(S^2/a)\sqrt{a S}\ H}{D^2 S^3/(G a^2)}
                       \left(\frac F{aG}\right)^\theta
       &\lesssim \frac{F H\sqrt S}{D\sqrt a}\\
       &\le A^{-\kappa/2+o(1)} .                                    \tag{7}
 \end{split}
$$
末步用 (3)，因为 $\log_A(FH\sqrt S/D)=\nu+1.5\sigma-1+o(1)$。若在 317 中未保留 $1/a$ 的密度，这一步不足以处理五枚相同尺度的情形。

**共一枚素数。** 不同的 $s,s'$ 若有公因子 $p$，则另一枚素数都至少为 $P$。即使不数模 $a$ 的同余，位置也只有 $\lesssim S^2/P$，因为对每个 $p\ge P$ 至多 $(O(S/p))^2$ 对，$g$ 仍只取除数。给定 $k$，$h_1$ 只在模 $s/p$ 的一类中，再由等式确定 $h_2$，重数 $\ll1+H/P$。所以差值列二范数至多
$$
                 \ll H\sqrt{(1+H/P)(1/H+K/K_0)}.
$$
在 277 式 (11) 中固定指标用 $A$，把 $g|k|$ 放入变动列，其长度 $\ll F H S\ll S^2$。$A$ 与 $a_0 s s'$ 互素，允许该层含平方因子。合计小频率用 $K_0^{2\theta}\lesssim H,\ 2\theta<1$。与 (7) 比，这一项至多多乘
$$
              \lesssim a A^\theta\sqrt{1+H/P}/P .
$$
指数不计 $\kappa$ 时至多 $7/64+.5(.1618-.1336)-.1336=-.010125$。

**相同乘积。** 此时重数 $\ll H$，位置数 $O(GS)$。用同一个 277 式 (11) 与小频率处理，相对 (7) 至多多乘 $a G A^\theta\sqrt H/S$，指数至多 $.03662+7/64+.1618/2-.2672=-.040305$。这两种公因子都还有严格余量。代回两次平方，所有固定幂节省足以支付 $\delta\mid A$、分离、格数和对数因子。完整周期取任意对数精度，得到 (4) 和第 3 节所述的整格估计。

## 6. 恢复原端点

在 310 第 6 节比较真素数权时，直接在差 $\mathcal T_5-\mathcal U_{6,<}^{\rm pr}/120$ 中使用原来的薄段操作和各整格判据。对于 310 式 (7) 的格，标签计数及 $l(v)=0$ 的系数照旧抵消。对于该文式 (5) 的格，$\mathcal U_{6,<}^{\rm pr}$ 此时没有贡献，余下的 $\mathcal T_5$ 用本篇第 2–5 节。其他格仍由 310 处理。这样不必对一个已经合计估过的任意子集再作推断。原来固定 $W$ 的端点可以先切格。重复素数、乘积窗和排序穿格同 309–310。

在较低的两个 $W$ 区间，由真素数改为 $R_{R_1}$ 时可能多出两枚素数之积，仍由 310 第 2 节的七枚估计支付。随后按该文第 6 节逐列替换为 $R_{z_0}$。故得 (1) 第一式。再用 308、309 的 $\mathcal T_3,\mathcal T_5$ 规约、[294](294-centered-cut.md) 和 314 得第二式。全窗目标还需要对 (1) 右侧的带权和证明实部为 $o(A)$，并核查所有所引解析输入。

## 7. 局部核对

在仓库根运行 `python -B -X utf8 collab/codex/check_318.py`。[程序](check_318.py) 复核 317 的整数和有理数计算，并检查 101,792 个补全相位，其中 15,972 个共一枚素数，70,980 个两份乘积相同。还核对 309,200 个频率对和 28,584 组排序尺度，其中 32 组在 (3) 取等。[UpperSix.lean](UpperSix.lean) 新增 8 条局部引理，315–318 共 38 条在锁定的 Lean 4.36.0 及 Mathlib 下复编通过，无警告，仅使用三项标准公理。`upper_scales` 及 `upper_sorted_gain` 覆盖实数尺度，不限于抽样点。解析引理和式 (1) 仍待独立审阅，未作形式化声明。
