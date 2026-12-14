# 仅在上截点不起作用处平均下端

## 1. 留下一个固定截点和一个光滑和

仍用 [504](504-cutting-the-original-prime-row-at-the-product.md) 的逐个大偶数 $A$、原窗、$L,U,T,V_b$ 及 $\mathcal Z_K$，其中段数按 $J\ge2$ 选定。记 $\sum^\#$ 为求和时已含 $(\log v)(\log b)$，且另要求
$$
              b>A^{1866/4000}=A^{.4665},\qquad \mathcal Z_K(c)=1.
$$
取 $I=[2113/4000,2115/4000]$ 的任意概率测度 $\nu$，定义
$$
  W(x)=\nu\{s\in I:s\ge x\},\qquad
  B_W(b,c)=\sum_{d\mid c}\mu(d) W(\log_A(bd)).
$$
对原来的 $M_U(c)$ 和 $P(A)$，在 504 的书面输入下
$$
       \boxed{\displaystyle
           P(A)=\sum^\#\big(M_U(c)-B_W(b,c)\big)
                                    +O(A L^{-1/2}).}                 \tag{1}
$$
界对 $\nu$ 一致。特别可取 $I$ 内部固定的光滑紧支密度。此时 $B_W$ 中没有任何整数硬截点。若固定 $b,c$ 没有平方自由除数 $d\in(A^{2113/4000}/b,U]$，则该行之差正好为零。若 $s$ 有原子，$W$ 仍取上面规定的包含等号的尾概率。

关键是保持 $b$ 的左端不随 $s$ 变。取
$$
      S=\lfloor A^s\rfloor,\qquad D_b(s)=\lfloor S/b\rfloor .
$$
在 $\sum^\#$ 中，
$$
       A^{.028}\le D_b(s)\le A^{1/16-1/4000}<U
$$
对充分大 $A$ 成立，因为 $s-\log_A b\ge.02825$。在此范围
$e\le D_b(s)$ 就等价于 $be\le A^s$。在 $b\le A^{.4665}$ 处对 $e\le U$ 必有 $be\le T$，原 504 式 (2) 的差已为零。故只须在 $b>A^{.4665}$ 上证
$$
        \sum^\#\big(M_{V_b}(c)-M_{D_b(s)}(c)\big)
                      \ll A L^{-1/2}\qquad(s\in I).                 \tag{2}
$$
将 (2) 加到 [504 式 (2)](504-cutting-the-original-prime-row-at-the-product.md) 上再对 $\nu$ 积分即得 (1)。所有的和都是有限和，$D_b(s)$ 的阶梯在跳点取新值。

## 2. 为什么可以改变这条带的下端

先去掉 $\mathcal Z_K$。用 [504 第 2 节](504-cutting-the-original-prime-row-at-the-product.md) 在
$$
               b>A^{.4665},\quad e\le U,\quad S<be\le T             \tag{3}
$$
作同一个展开。这里不以带符号总和的子集继承总和界。具体核对如下。

1. 短中心及零频中完整前缀的下界仍是 $A^{.028}$，对每个 $b$ 用两次 504 式 (4)。两次整数比较仍可取模 $2U+1$，不会增加任何一个端点的 Fourier 绝对和上界。短标记用的右权都是 $b$ 列的额外区间和 $e$ 列的模长 1 因子。需要把 $be$ 当单列时，将 (3) 直接加到该列上。长整数的尺度、$v$ 上各限制和重复素因子误差均不依赖 $s$。所以 504 式 (3) 可用于 (3)，左右两侧都取相同的带。
2. 所有实际标签的 $q=\log_A(be)$ 都在 $.525<q\le.529$。四槽用 [308 第 1–6 节](308-four-slots-through-529.md)，六槽用 [307 第 3–5 节](307-triples-through-17-over-32.md)。不需要对 $q\le.525$ 再作处理。两篇的选择取决于格中实际的 $q$ 和其他标签，子区间保留原来的余量。薄段先按 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md) 用 $V_b$ 和 $D_b(s)$ 两个完整前缀，任一 $b$ 倍区间上每个前缀的变化倍数有固定上界。这里 302 允许直接限制 $b$ 的子集。
3. 余下的物理格若穿越某个乘积端点，[306 第 2 节](306-three-right-groups-in-the-high-range.md) 的计数只用乘积属于相对宽度为负对数幂的窄带。这里 $S,T$ 均是 $A$ 的固定幂以上，整数舍入包含在同样的窄带。把 $b$ 的新左端并入原素数区间。在右素数被替换的格上仍保留该区间和两个乘积比较，按 504 第 3 节列出的各分组，在第一次平方以前对两端作 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 的分离。半整数分隔给出的频率范围可按 $A$ 的同一个固定幂选取。以上均不在已放大的光滑列上追加任何截点。

于是无 $\mathcal Z_K$ 的 (2) 成立。按 504 第 4 节恢复缺段指示。对 $D_b(s)$ 的短中心，除去记录素数积的任一除数后上限仍 $\ge A^{.027}$。长段用 $d_I(a)\le\lfloor D_b(s)/j\rfloor$，把右端连同 $b>A^{.4665}$ 交给 $(b,j)$ 的联合权，大小和支集满足 [492 式 (1)](492-centered-right-divisors-after-one-sided-marking.md)。$V_b$ 照旧。两个前缀共用同一批段，取固定精度后对全部 $s$ 一致。这就证明了 (2)。

## 3. 复验

[程序](check_511.py) 在 4,095 行核 24,570 个下截点和有理概率平均，含 108 次等号、3,798 行候选为空的情形。另核 28,161 组尺度。[AveragingTheLowerProduct.lean](AveragingTheLowerProduct.lean) 有 7 条局部定理，含整数带相加、有限加权平均及几条端点不等式。运行 `python -B -X utf8 collab/codex/check_511.py`。解析输入及其一致性只作书面核对。
