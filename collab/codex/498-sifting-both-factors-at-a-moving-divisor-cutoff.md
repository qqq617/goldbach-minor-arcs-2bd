# 右除数的窄带上同时筛两个因子

## 1. 单条窄带的估计

沿用 [493 第 1 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的 $A,L,r,v,b,\mathcal B,y=A-rv$。所有原整数端点和互素条件不动。$b$ 为右素数，允许任意子集 $\mathcal B'\subseteq\mathcal B$。$r$ 可限于原窗的任意子集 $\mathcal R$。记
$$
 H_r=\sum_{r\in\mathcal R}1/r,\qquad
 H_b=\sum_{b\in\mathcal B'}(\log b)/b .
$$
固定 $\eta,J>0$。对每个 $b$ 独立给出实数
$$
   \exp(\sqrt L)\le E_b\le F_b\le A^{1/10},\qquad
                   \Delta_b=\log(F_b/E_b).
$$
取任意复值积性函数 $a$，$|a|\le1$。令 $e_>$ 为 $e$ 的所有 $>\exp(\sqrt L)$ 的素因子的完整幂次之积，允许任意联合权 $|\xi_{b,e_>}|\le1$。写
$$
 \begin{aligned}
 \mathcal T_b &=
   \sum_{\substack{r\in\mathcal R,v}}\log v
    \sum_{E_b<e\le F_b} a(e)\,\xi_{b,e_>}
        \left(\mathbf1_{be\mid y}-\frac{\mathbf1_{e\mid y}}b\right),\\
 \mathcal S_b &=
   \sum_{\substack{r\in\mathcal R,v\\ b\mid y}}
          (\log v)\big(M_{\lfloor F_b\rfloor}(y/b)
                                 -M_{\lfloor E_b\rfloor}(y/b)\big).
 \end{aligned}
$$
也可对每个 $b$ 分别在 $r,v,rv$ 上再限各自的区间。原 $U=\lfloor A^{1/16}\rfloor$ 只规定所求前缀，比较式中的 $F_b$ 可稍越过 $U$。

在 [493](493-the-full-prime-row-with-prescribed-right-divisors.md)–[494](494-wider-bands-by-charging-only-first-appearances.md) 的书面输入下，对每个充分大的偶数 $A$，
$$
 \boxed{\displaystyle
   \sum_{b\in\mathcal B'}(\log b)(|\mathcal T_b|+|\mathcal S_b|)
      \ll_{\eta,J} A H_r L^{-1+\eta}
                  \sum_{b\in\mathcal B'}\frac{\log b}{b}\Delta_b
                    +A L^{-J}.}                                     \tag{1}
$$
例取 $H_r\ll1,\ H_b\ll L$ 的原窗。若 $\Delta_b\le L^{-\sigma}$，$\sigma>0$ 固定，则 (1) 为 $O_\sigma(A L^{-\sigma/2})$，即使每个 $b$ 独立选择窄带的位置也成立。取 $\Delta_b\le1$ 则 (1) 为 $O_\eta(A L^\eta)$。前者可以平滑原整数截点，后者还不能消去一个完整倍区间。这里利用了 $a$ 的积性，和 [497 式 (6)](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 允许的任意逐对符号不同。

## 2. 命中段的部分

按 [494 第 5 节](494-wider-bands-by-charging-only-first-appearances.md) 取 $\epsilon<\min(1/4,\eta/8)$，保留 $m$ 个区间，$K$ 与格上精度先定。对 $\mathcal T_b$ 乘实现绝对值的相位。用 $\mathcal Z_K(y)$ 表示命中少于 $K$ 个区间的指示，这里读 $y$ 的全部段内素数。先证任给 $J_1>0$，把各 $\mathcal T_b$ 中的和再乘 $1-\mathcal Z_K(y)$ 后，左边的相应总量 $\ll A L^{-J_1}$。

用 [493 第 3 节](493-the-full-prime-row-with-prescribed-right-divisors.md) 的选择及其计数分母。为了不与积性函数混淆，把 $K$ 枚标记的积写作 $a_*$，令 $y=a_* h$。删掉平方位置以后 $(a_*,h)=1$。在两项整除中都有 $e\mid y$，写成 $e=d_I(a_*)j,\ d_I(a_*)\mid a_*,\ j\mid h$，其中 $I$ 为标记位置的子集。因 $b$ 大于各段素数，且 $a_*$ 每个素因子都不超过 $\exp(L^\theta)$，$\theta<1/2$，有
$$
 \begin{aligned}
  a(e)\xi_{b,e_>}&=a(d_I(a_*))\,a(j)\xi_{b,j_>},\\
  be\mid y &\iff bj\mid h,\\
  E_b<e\le F_b &\iff
     \lfloor E_b/j\rfloor<d_I(a_*)\le\lfloor F_b/j\rfloor .
 \end{aligned}                                                       \tag{2}
$$
第一行的分离不要求 $a$ 完全积性。用 $V=\lfloor A^{1/10}\rfloor$，限 $j\le V$。对 (2) 最后一行的两个比较，按 493 第 4 节分别用模 $2V+1$ 的有限 Fourier 展开，系数绝对和 $O(L)$。所有 $b$ 的变化只进 $j,b$ 一侧。$r,v,rv$ 的额外区间按 [496 第 4 节](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 分离，$\mathcal R$ 直接留在左列。两列除数包络、删平方及补平方仍由 496 第 2 节的移位矩控制，$2^K$ 不改变除数矩的阶数。取 $k=b,\ jb\le A^{.60}$，应用 [492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md) 及 494 的推广即得所需命中段界。

## 3. 缺段同时限制 $e$ 与商

$\mathcal Z_K(y)=1$ 蕴含 $y$ 完全避开一组 $\mathscr P$，取法有限，见 [494 式 (7)](494-wider-bands-by-charging-only-first-appearances.md)。令 $P_*=\prod_{p\in\mathscr P}p$，则 $\sum_{p\in\mathscr P}1/p=\gamma\log L+O(1)$，$\gamma>1/2-\epsilon$。先在缺段项内取绝对值。取 $n=be$ 或 $n=e$。因 $n\mid y$，必有 $(e,P_*)=1$。对固定 $b,r,e$，若 $(n,A)>1$ 或 $r\mid n$ 则相应项为零。否则按 [497 第 3 节](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 数 $z=y/n$。原列中 $z$ 避开 $\mathscr P$，$A-nz=r v$，$A/(r n)\ge A^{3/20}$。同一上界筛给出
$$
    \sum_{\substack{v\\n\mid y,\ (y,P_*)=1}}\log v
               \ll \frac A{rn} L^{-\gamma}\ell^{O(1)},
                           \qquad \ell=1+\log L.                    \tag{3}
$$
此处 $n=e$ 时也保持 $(y,P_*)=1$，因为两项一开始就用同一 $y$ 判定缺段。

还需在 $e$ 上筛一次。对任意固定 $D_1>0$ 和 $E\ge\exp(\sqrt L),\ F\ge E$，
$$
    \sum_{\substack{E<e\le F\\(e,P_*)=1}}\frac1e
                  \ll L^{-\gamma}\log(F/E)+O_{D_1}(L^{-D_1}).       \tag{4}
$$
确实在 $(E,t]$ 内对每个 $p\in\mathscr P$ 只禁零类，按 [495 第 3 节](495-second-moment-of-the-sifted-full-prefix.md) 的 $O(\ell)$ 阶上截断，计数
$$
            \ll (t-E)L^{-\gamma}+\exp(O(L^\theta\ell)).
$$
取整只用 $\max\mathscr P\le\exp(L^\theta)$，不必用 (3) 中筛 $v$ 的大截点。部分求和时常数项总共付 $\exp(O(L^\theta\ell))/E$，由于 $\theta<1/2$ 足够。主项为 $\int_E^F L^{-\gamma}dt/t$。无须把 $\log(F/E)$ 放宽到 $1+\log(F/E)$。

(3) 在 $n=e$ 时除以 $b$，与 $n=be$ 同阶。按 (4) 合计，代入 $L^{-2\gamma}\ell^{O(1)}\ll_\eta L^{-1+\eta}$。用 $H_r\ll1,\ H_b\ll L$ 支付 (4) 的尾部，证得 (1) 的 $\mathcal T_b$ 部分。缺段时 $e,z$ 由乘积相连。两次计数先固定 $e$ 求 $z$ 的一致上界，再求 $e$ 的调和和，未使用独立性假设。

## 4. 去掉完整 Möbius 前缀的短中心

令 $a=\mu,\ \xi=1$。因 $b> A^{1/10}$，$\mathcal S_b-\mathcal T_b$ 是
$$
 \frac1b\sum_{r,v}(\log v)
        \sum_{\substack{E_b<e\le F_b\\ e\mid y}}\mu(e).             \tag{5}
$$
仍限 $r\in\mathcal R$ 和各自区间。对每个固定 $b,r$，$v$ 的窗为区间，$e<r,\ (e,A)=1$，按 [497 式 (4)](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 换成该区间的长度除以 $\varphi(e)$，误差可取任给负对数幂乘 $A/r$。主项用
$$
      \sum_{\substack{e\le t\\(e,A)=1}}\frac{\mu(e)}{\varphi(e)}
                         \ll_h \ell^{O_h(1)}(1+\log t)^{-h}.
$$
这是 [495 第 4 节](495-second-moment-of-the-sifted-full-prefix.md) 只排除 $A$ 时的估计，两端均有 $\log t\ge\sqrt L$。合计 $r,b$ 后 (5) 可忽略。结合前三节得到 (1)。

(5) 的估计也适用于任一完整前缀 $\sum_{e\le t}$，$t\in[\exp(\sqrt L),A^{1/10}]$。因此在原行中改变 $U$ 为随 $b$ 而变的 $U_b\in[\exp(\sqrt L),A^{1/10}]$，若
$\sum_b(\log b)|\log(U_b/U)|/b\le L^{1-\sigma}$，可只付 $O_\sigma(A L^{-\sigma/2})$。这是把 (1) 的两个端点按大小互换所得。

## 5. 局部复算

运行 `python -B -X utf8 collab/codex/check_498.py`。[程序](check_498.py) 查 1,811 组移动端点的和、11,421 个同时含有标记范围内外素因子的样本、1,890 组短调和和、964,656 次两因子互素及 11,622 组指数。[SiftingBothDivisorFactors.lean](SiftingBothDivisorFactors.lean) 的 9 条局部定理在锁定 Lean 4.36.0 和 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。两次渐近筛计数和式 (1) 未形式化。
