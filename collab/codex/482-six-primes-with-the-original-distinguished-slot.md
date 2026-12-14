# 六枚真素数上保留原指定槽

## 1. 允许的权和选格

$A$ 逐个取充分大的偶数，$L=\log(2A),\ U=\lfloor A^{1/16}\rfloor,\ Y=\lfloor A^{.1336}\rfloor$。按 [481 第 1 节](481-five-primes-from-a-short-parent.md) 取 $n,B,e,D_{Be}$ 的原端点、$(nBe,A)=1$ 和完整 $e$ 区间。$n$ 现在是六枚大于 $Y$ 的素数之积，其中一个指定素数 $a_0\le\lfloor A^{1/4}\rfloor$。允许下述左标签。

* 可把这六枚分组还原原四槽或五槽，每个分组保留位置、固定个乘积比较、阈值和次序。穿格、端带、重复按 [306](306-three-right-groups-in-the-high-range.md)、[309](309-six-slots-through-1099-over-2000.md) 和 [386 第 2 节](386-expanding-the-largest-of-four-primes.md) 处理。在穿格费用中先选所需精度，再取新的细格。若保留原格的若干乘积区间，其边界总数为固定对数幂，细格可在这些区间给定后再选。
* 在取 $e$ 的前缀前，可按左格及 $B$ 的区间选子族。每组左标签的还原数有固定上界。各完整矩形的左权 $H$ 是 $\log P_i$ 的线性组合，系数有界且在矩形上固定，其中 $P_i$ 遍历六枚素数。特别可取 $H=\log(n/a_0)$。同一原和不能因分格再累加次数无界的重数。
* 取 $\pi=\log_A B,\ \eta=\log_A e,\ q=\pi+\eta$。右权仍是 $(\log B)\mu(e)$。以下不主张对任意选取的 $e$ 子集有同一结论。

在所引书面估计下，
$$
 \boxed{\displaystyle
    \sum H(\log B)\mu(e)D_{Be}(n)\ll A L^{-1/2}.}                    \tag{1}
$$
七枚也有 (1)。这次只用原有的逐格估计、两个前缀及绝对值上界。[378 式 (1)](378-removing-the-six-prime-remainder.md) 的原结论含特定的分段权和 $5!$ 重数，单用该式不能推出 (1)。

## 2. 薄段与上段

按 $\log n$ 归一，六枚的指数依次记为 $x\le y\le z\le t\le u\le w$。无论 $a_0$ 的位置如何均可先取这一次序。按原端点把 $Be$ 分为
$$
  (A^{.529},A^{17/32}],\qquad
  (A^{17/32},A^{.5495}],\qquad
  (A^{.5495},A^{9/16}] .
$$
在每一段的全部左格与 $B$ 倍区间上，先处理下文会用到的靠近平方根的三枚积。可以一次取全部十对互补三元组，按固定顺序删去仍在的整块。对每对取代表上较大者 $V$。若 $V/B$ 在一整块不能保证超过所需对数幂，整块的 $V,B$ 均在 $\sqrt A$ 的固定对数倍内，用 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md)。这里 $E_B$ 取
$$
             \min(U,\lfloor A^\gamma/B\rfloor),
       \qquad \gamma=.529,\ 17/32,\ .5495,\ 9/16
$$
中本段的两个上限。末个上限等于 $U$。对每个倍区间，正前缀上限之比有界，按 $B$ 取子集也不破坏此性质。只在完成 $e$ 的合计后取绝对值。$|H|\ll L$，原左标签的有界重数可在此处支付。格数、分离费用与所需完整周期精度先定，最后定 $V/B$ 的对数幂。对已被其他互补对删去的块无需重复估计。

以下才切开 $e$，处理 $Be$ 穿界。用 [344](344-the-short-prime-through-13938.md) 的短素数估计及其低段，取 $x\ge.13938$。在三段内，若 $t+u+w\ge q+.0002$，直接用 [324 式 (1)](324-six-primes-and-the-simultaneous-thin-bound.md)。该文第 3 节对窄带的真行和中心都取了绝对值，$|\mu(e)|\le\tau_3(e)$，左权只用 $O(L)$。对该窄带的并集支付一次费用即可。

其余格均有 $t+u+w\le q+.0002$。在第一段先由 [307 第 1 节](307-triples-through-17-over-32.md) 取 $x\ge.144$。取 $t,u,w$ 三枚，乘积至少在平方根量级，且与 $B$ 的对数比已在前面保证。由该文第 3 节的判据，$\nu=t+u+w\le.53145$，满足该文式 (4) 的尺度要求。第二段用 [309 第 3–5 节](309-six-slots-through-1099-over-2000.md)。该文第 3 节的三对均已处理薄段，最小指数下界比 $.1379$ 强，故其式 (4) 及后续二对的选择均可用。以上两文原权中的 $l(v)$ 只在独立区间前的比较中使用。进入判据后保留短积的真素数，补积权受固定除数幂控制。新权可逐列分部求和，所需格内精度任取。

## 3. 第三段的下半部

现在 $.5495\le q\le.5625$。按 [310 第 3、5 节](310-seven-primes-and-the-two-six-prime-ranges.md)，设 $m=\max(.520,(1.008+q)/3)$。在任一互补三元组中，若较大者的指数 $N\le m$，用该组最小的指数 $s$。有
$$
  3N-\pi+\eta-s\le.99612,\qquad s+\eta\le.237,\qquad
  N+\eta+1.5(s+\eta)+7/192+2(.25-s-\eta)/3\le.987 .
$$
这里 $s\ge.13938,\ 3s\le N$。因此该文的近半分估计仍足。依次看
$$
                  y+t+w,\quad x+t+w,\quad x+z+w,\quad x+y+w .
$$
各和只能 $\le 1-m$ 或 $\ge m$，由 310 的交换论证得
$$
 \begin{gathered}
       m\le\nu=x+y+w\le t+u+w\le q+.0002,\qquad
          .14576\le z\le.16,\quad u\le.18848,\quad w\le.27118 .
 \end{gathered}
$$
$w\le q/2-.0626$ 时仍取该文第 5 节的 $y$ 作标记，剩下 $w\ge.21215$。至此所有端点和尺度均落在 [319 第 1 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的真素数范围。此处不需要把原左权按指定槽加起来，也不使用 $l(v)=0$。

按 [326 式 (2)](326-the-complementary-right-factor.md) 和 [329 第 2–6 节](329-the-entire-low-end-of-the-six-prime-range.md) 先在完整的格内 $\mu(e)$ 上工作，留下
$$
           w\ge.2495,\qquad
           w\ge.265\quad\text{或}\quad 2.6w+2\pi-\eta\ge1.5993 .
$$
326 明许分列对数权。329 中的两种处理分别先在短积上去权，再在第一次平方中用剩余左积的除数包络或两份独立区间。两者都保留原短素数的独立性，$H$ 逐列分离即可。以下才用 319 式 (2) 后的**第一种**分解，先估整个有合格除数的部分。在余下的 $e=j_0r$ 上按 [341 第 1 节](341-two-right-factors-and-the-smallest-left-prime.md) 取 $r$，$\rho=\log_A r,\ \xi=\eta-\rho$。前缀不再使用。

## 4. 对数权在最后几个估计中的位置

下面是第三段后半部分的使用顺序。$P_w$ 记成 $W$，置
$$
 \sigma=x+2\rho,\quad f=\nu-q+\rho,\quad h=2q+f-1,\qquad
 \Delta=(z-x)+(t-x)+(u-x)+(.5-\pi)+8(.0625-\eta)+7\xi .
$$
|步骤|先支付的格或标签|如何使用左权|
|---|---|---|
|[341](341-two-right-factors-and-the-smallest-left-prime.md)|$\rho\le.037$，含所有两枚大右素因子的情形|先分离左对数，保留 $P_x,P_y,W$ 三列及区间。完整周期的短素数分布仍在 $W$ 上用。|
|[350](350-two-fourth-moments-for-the-six-prime-range.md)|$.037<\rho\le.0515$|其余三枚在 $m$ 上，取除数包络。$P_x$ 的权在两份右素数固定前去掉，不改变层上的共同模式。|
|[353](353-the-six-prime-range-after-the-signed-transform.md)、[360](360-a-single-scale-for-the-six-prime-remainder.md)|先按 353 式 (1)，包括 $\rho\le.05625$，再取 $\sigma\le.269228$ 的其余格|左槽的比较早已去掉，合并正负频率仍用同一光滑帽。|
|[369](369-five-nearly-equal-primes-and-two-upper-endpoints.md)|$\Delta\ge.00002$|长列单位模式在所有位置用同一个分离，外部对数只给固定对数幂。|
|[378](378-removing-the-six-prime-remainder.md)|$L^{-9/20}<\Delta<.00002$|第 3–5 节中先在原尺度支付完整周期和大公因子尾部，主模式吸收固定对数幂。[363](363-poles-with-a-required-denominator.md) 的单极点处采用 [442](442-the-spectral-height-in-the-single-residue-bound.md) 的更正。|
|[370](370-an-absolute-estimate-in-a-shrinking-strip.md)|$\Delta\le L^{-9/20}$|在原标签的并上分别上界真行与中心。|

表中前五行对**整格**提供任意对数精度。每格将 $H$ 写成至多六个单坐标对数，使用
$$
     \sum_{P\in (u,v]}(\log P)c_P
       =(\log v)\!\!\sum_{P\in(u,v]}c_P
          -\int_u^v\!\left(\sum_{P\in(u,t]}c_P\right)\frac{dt}{t}.
$$
这里 $c_P$ 包含其余标签的完整和。所需的是这些证明中的无权子区间估计。各处的素数计数上界用原区间，完整周期的大筛用原长度与上界，小导子用两端之差。分部求和改变一枚的端点，不缩小证明中记作 $B_1,D,M$ 等的尺度。所有条件仍用母格代表，右端在 319 选好的整数截点不随积分点移动。选短积时补积仍是有界重数。因而权在第一次平方前只花 $O(L)$，不会进入 350 以后的层平均。表中第三行以后的原证明还可直接使用同一尺度恒等式
$$
                    2q+f+3\sigma=2-\Delta .
$$

最后一行不作分部求和。由 $.21215\le w\le.27118$，真实 $W$ 在 [318 第 1 节](318-removing-the-upper-six-prime-range.md) 的两个非零权段内，保留其四次根整数界。两段上都有
$$
     12\log(n/a_0)\le |H_<(n,W)|,\qquad |H|\ll |H_<(n,W)|.
$$
第一式用 $\log(n/a_0)\le\log n$，第二式还用 $n\ge A/L^{C_0}$。也可直接在 370 第 2–3 节用 $|H|\log B\ll L^2$。该证明只用三个左指数距 $x$ 至多带宽、$\pi,\eta,\xi$ 的三个端点及左标签计数。故带宽取 $d=L^{-9/20}$ 后，乘有界还原数得 $O(A L^2 d^6)=O(A L^{-7/10})$。该行按所有来源一并估计，不另乘格数。这就证明了 (1)。

## 5. 七枚与四槽的应用

七枚指数记为 $a_1\le\cdots\le a_6\le s$。按 [310 第 2 节](310-seven-primes-and-the-two-six-prime-ranges.md)，$s\le.1984$，在 $i=1,2,3$ 中取首个使
$$
        D_i+s\ge q+.0002,\qquad D_i=a_i+a_{i+1}+a_{i+2}
$$
成立的 $i$。仍有 $D_i+s\le.5992,\ D_i+q\le.9916$。用四枚标记 $s$。从 $17/32$ 到 $.529$ 的下端放宽采用 [323 第 2 节](323-five-primes-with-a-large-factor.md) 的同一替换，$f\le.0702$。该处整模证明用三枚时的数值检查全部以 $\nu=D_i+s,\sigma=s$ 进行，添一枚与 310 相同，短积的标签有界、最小素数下界不变，完整周期可在 $s$ 上单独用小导子估计。七枚部分在穿格后就有逐格任意对数精度。

取 481 式 (1) 的任何父格族且其他条件同该文，对原四槽和 $\mathcal P_4$，把每一槽的素数条件改成
$$
          R_Y(W)=\mathbf1_{P^-(W)>Y},\qquad W>Y ,
$$
其他比较、位置、单位条件及权全部不变，记为 $\mathcal G$。则在这些书面输入下
$$
   \boxed{\displaystyle
        \mathcal P_4=\mathcal G-\mathcal S_{5,*}+O(A L^{-1/2}).}     \tag{2}
$$
确实指定位置不能拆成两枚，其余位置至多各拆一次。把 $\mathcal G$ 分成恰有零、一、二、三槽为合数的四类。一类内的两枚一律按大小放置。零个的部分还原 $\mathcal P_4$，一个的部分是 481 式 (2) 的 $\mathcal S_5$，两个和三个的部分分别用 (1) 及七枚估计。分组内重数由素因子分解唯一性控制。若另有 $y\le.2774$，三个同时拆开的部分在最小左素数通过 $.13938$ 后已不可能存在。这里 (2) 中只有一个减号，二次修正无需另取交叠系数。

同理，在五枚格上若只让两个指数小于 $.3546$ 的非指定位置换成 $R_Y$，其他三枚仍为真素数，真和与新和相差 $O(A L^{-1/2})$。条件是两个槽的原下端都超过 $Y$、所选左标签可按第 1 节处理并且仍取完整 $e$ 区间。不能直接在 481 式 (3) 刚按 $\eta$ 截开的子区间上使用这个推论。

## 6. 局部复核

运行 `python -B -X utf8 collab/codex/check_482.py`。[程序](check_482.py) 在 556,992 组六枚与 $q$ 的整数格上检验分支，对 $\Delta$ 及其端点界另验 63,420 次，在 309,048 组七枚与 $q$ 上检查三种选择。暂不加整数区间时，五、六、七个互异因子还原指定槽及另三个无序槽的办法至多为 30、90、105 种。按各槽内部有序计一次。[SixPrimeWeightTransfer.lean](SixPrimeWeightTransfer.lean) 的 8 条局部定理已通过锁定的 Lean 4.36.0 及 Mathlib，仅依赖 `propext`、`Quot.sound`、`Classical.choice` 的子集。表中解析输入、(1) 及 (2) 的渐近估计未形式化。
