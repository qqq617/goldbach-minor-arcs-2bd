# 第一盒实际样本的加法能量

## 1. 两素数上的联合变换

用 [574 式 (2)](574-removing-repeated-sample-columns.md) 的完整标签表 $\mathcal I$，所有 $c=u r$ 使用同一组 $l,g$。记 $d=u-l g$，写 $x(l,g)=(x_u,x_r)=(-\bar l,g\bar d)$。设 $E_c$ 取任意模长不超过 1 的权，支集在这张表上。可以先删 574 的重复列。定义无归一化变换
$$
   \widehat E_c(a,b)=\sum_{l,g} E_c(x(l,g))\,
                 \mathrm e_u(-a x_u)\mathrm e_r(-b x_r) .
$$
则有
$$
     \boxed{\displaystyle
     \sum_{c\in\mathcal C}\sum_{a\bmod u,\ b\bmod r}
                          |\widehat E_c(a,b)|^4\lesssim C^2 N^2 .}  \tag{1}
$$
按所有模数和频率平均，四次根的上界为 $\sqrt N$ 量级，允许任意小幂。这里 $\#\mathcal I\lesssim PF=N$。系数可依赖两枚模数素数及所有样本标签。

## 2. 既约分母上的重数

先记一条有理数事实。对每个 $i=1,2,3,4$ 给一组非零既约分数，分母绝对值至多 $K_1\ge1$，每个给定分母在一组中重数 $\lesssim1$。所有出现的数和 $K_1$ 在 $A$ 的固定幂以内。满足
$$
                         y_1+y_2=y_3+y_4
$$
的四元组数 $\lesssim K_1^2$。确实设四个分母绝对值为 $d_i$，$D=[d_1,d_2,d_3,d_4]$。若某素数的最高正阶只出现一次，乘以 $D$ 后在该素数处恰一项非零，矛盾。因此 $D^2\mid\prod_i d_i$，尤其 $D\le K_1^2$。给定 $D$ 后仅需选其四个除数、符号及分母上的标签。该证明允许零和对及重复标签。

对 $1/l$ 用 $K_1=K P$。固定 $u$ 后，对 $g/(u-l g)$ 也可用这个事实，取 $K_1\ll K^2 N$。由 574 第 1 节知分数既约，给定有符号的 $d$ 后，$g$ 是非零整数 $u-d$ 的除数，$l=(u-d)/g$ 随即确定。禁止 $l=0$ 正是为了这里的重数界。

## 3. 先选哪枚素数

写 $\Delta y=y_1+y_2-y_3-y_4$。两次正交后，对固定 $c$，(1) 左端的该份至多是 $c$ 乘以下两条件同时成立的有序四元组数
$$
             \Delta(1/l)\equiv0\bmod u,\qquad
             \Delta(g/(u-l g))\equiv0\bmod r .                      \tag{2}
$$
每个有理分母均在相应素数处为单位。合计 $u,r$ 时分三类。

1. 第二个有理数在 $\mathbb Q$ 中已为零。先定 $u$，第 2 节给 $\lesssim N^2$ 个四元组，放去第一条件，$r$ 任取。总数 $\lesssim N^3 S$。
2. 第二个有理数非零，第一个在 $\mathbb Q$ 中为零。四个 $l$ 有 $\lesssim P^2$ 种，四个 $g$ 任取。再选 $u$，$r$ 必须整除第二个有理数的非零分子。合计 $\lesssim P^2 F^4 N=N^3F^2\le N^3S$。
3. 两个有理数均非零。先定全部 $l,g$，由第一个分子确定除数级多个 $u$，再由第二个分子确定除数级多个 $r$。总数 $\lesssim N^4\le N^3 S$。此处没有先在 $u$ 上取绝对和。

因此加法能量在 $c$ 上的总和为
$$
   \boxed{\displaystyle
      \sum_c\#\{\text{满足 (2) 的四元组}\}\lesssim C N^2 .}           \tag{3}
$$
乘回 $c\asymp C$ 得 (1)。只要两组同余按上述先后选择，两次除数估计都适用于多项式大小的非零整数。$A$ 无需参与分解，若将两个坐标乘 $A$，只是两个加性频率分别作置换。

[程序](check_575.py) 枚举有符号的 $l$，核对 9,544 次碰撞与两两求和的独立计数，三类依次为 8,080、728 和 736 次。[AdditiveEnergyOfTheReciprocalSample.lean](AdditiveEnergyOfTheReciprocalSample.lean) 有 8 条局部定理。运行 `python -B -X utf8 collab/codex/check_575.py`。解析估计待独立复核。
