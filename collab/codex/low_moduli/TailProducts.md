# 长积段如何交换求和

使用 [短积段](ShortProducts.md) 的 $n,T,L,K,V$。置 $R=P_{11/12}$，允许把长积门槛 $z$ 取为任意 $z\ge R$。这也覆盖删除旧远端矩形需要的两个端点。

## 把 $c$ 放在长区间

若 $P_{1/16}<a\le P_{1/4}$，$z<ac\le n$，则
$$ P_{2/3}<c\le P_{15/16}, \qquad 1\le x=aj\le \lfloor(n-1)/c\rfloor\le P_{111/256}< b. $$
第一条用 $1/4+2/3=11/12$，保留对 $ac$ 的严格下界。于是 $b$ 为素数时 $b\nmid a$，条件 $b\nmid ac$ 等价于 $b\nmid c$。见 [LowTailGeometry.lean](LowTailGeometry.lean) 的 `c_geometry` 和 `c_range`。

令 $h=(n,c)$，则 $(n,ac)=h(n/h,a)$。原三元组和新三元组之间有双射
$$ (a,c,j)\longleftrightarrow(c,x,a),\qquad x=aj,\quad j=x/a.$$
保留所有 $a\mid x$，要求 $a$ 仍在原取值区间、$(d,n)\mid a$ 且 $h(n/h,a)\le P_{1/4096}$。仍只取无平方因子的 $c$。固定 $x,h,i,a$，记 $F_i=\mathrm{fixedTypeIIProductCutoff}(n,i)$，$v=bd$，则 $c$ 的其余范围为
$$
 \max\!\left(\left\lfloor F_i/a\right\rfloor,
             \left\lfloor z/a\right\rfloor,
             \left\lfloor\lfloor K/v\rfloor/a\right\rfloor\right)
 < c \le
 \min\!\left(\left\lfloor(n-P_{1593/1600}-1)/a\right\rfloor,
             \left\lfloor(n-1)/x\right\rfloor\right).
$$
式中自然数减法按 Lean 截断。若不同的 $a$ 给出重叠区间，各自系数全部保留。[LowTailReindex.lean](LowTailReindex.lean) 的 `old_to_new`、`new_to_old`、`triple_sum`、`tail_reindex` 核对双向映射及权重。

## 短列允许去掉分母权重

沿用短积段的 $C(q,a')$，这里用 $a'$ 表示频率分子。非空的 $q$ 必须满足 $q\ge b>J$，所以
$$
 \sum_{q\le V}\sum_{a'}^* |C(q,a')|^2
 \le J(ATL)^2\sum_{q\le V}\left(\frac{(n,q)}q+\frac1q\right)
 \le 2JA^2T^3L^3.
$$
又有 $P_{15/16}\le V^2$。因而长变量 $c$ 可直接使用未加权的加性大筛。对每个 $a$ 的区间作精确有限傅里叶展开，再把区间系数随 $a\mid x$ 相加。列系数范数至多 $T^2L$ 乘该频率公共上界。长变量的卷积系数范数至多 $TL$。

[LowTailSieve.lean](LowTailSieve.lean) 给出 `unweighted_energy` 和 `short_column_sieve`。[LowTailBlock.lean](LowTailBlock.lean) 和 [LowTailFinal.lean](LowTailFinal.lean) 逐块求和后，每个 $h\mid n$ 的截断波至多 $40\sqrt n\,V T^5L^6$，另加中心误差至多 $n^{145/256}T^5L^3$。对原模数 $v\le V$ 得到整段上界 $41\sqrt n\,V T^6L^6$。
