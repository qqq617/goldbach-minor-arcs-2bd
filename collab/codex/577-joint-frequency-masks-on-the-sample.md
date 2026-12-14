# 第一盒可按两枚素数共同选择频率

## 1. 在样本配对中删项

用 [574 第 1 节](574-removing-repeated-sample-columns.md) 的 $c=u r$、$E_c$、$\mathcal D=N^2S^3$、$M_0=S H$。令 $U_c$ 为任意复矩阵，在非单位位置补零，满足
$$
                 \sum_{c\in\mathcal C}\|U_c\|_{\rm F}^2
                              \lesssim C^2 M_0^2 .                  \tag{1}
$$
例如取 574 的 $W_c$，也可先减去该文第 3 节允许的低秩部分后再限制到单位。$E_c$ 可以先删重复列，或取任意有界样本权。按 [576 第 1 节](576-mixed-coordinates-on-the-sample.md) 的六种坐标，对每个 $c$ 选一组。记两组频率数的乘积为 $J_c$，即在加法侧取相应素数，在乘法侧取该素数减 1，再相乘。$J_c\asymp C$。置
$$
              X_{c,\chi,\psi}=\frac{\widehat U_c(\chi,\psi)}{\sqrt C M_0},
         \qquad Y_{c,\chi,\psi}=\frac{\widehat E_c(\chi,\psi)}{\sqrt N}.
$$
各变换均无前因子。把所有模数和频率合起来取一个任意子集 $\mathcal B$，则
$$
  \boxed{\displaystyle
     \frac1{\mathcal D}\sum_{\mathcal B}
               \frac{|\widehat U_c\,\widehat E_c|}{J_c}
          \lesssim\frac H{\sqrt S}
                              \left(\frac{\#\mathcal B}{C^2}\right)^{1/4}.} \tag{2}
$$
尤其允许两张变换表确定以后再选 $\mathcal B$。

确实，由 Parseval、(1) 和 576 式 (1)，
$$
                 \sum |X|^2\lesssim C^2,\qquad
                 \sum |Y|^4\lesssim C^2 .
$$
使用指数 $2,4,4$ 的 Hölder，并代入
$$
           \frac{C^2\sqrt C\, M_0\sqrt N}{C\mathcal D}=\frac H{\sqrt S},
$$
就得 (2)。若不取绝对值，全体频率上的 $\widehat U_c\overline{\widehat E_c}/J_c$ 还原为 $\langle U_c,E_c\rangle$。本篇直接控制这个配对，无需先将部分频率的投影转回所有非单位点。

## 2. 可删部分和中间尺度

由 [534 式 (1)](534-the-unique-short-direction-in-the-first-box.md) 有 $2h-\sigma\le.005285$。取
$$
                  \gamma=.0027,\qquad 4\gamma=.0108 .
$$
凡 $\#\mathcal B\lesssim C^2 A^{-4\gamma}$，(2) 的指数上界为
$.005285/2-\gamma=-.0000575$。例如，每个 $c$ 上以下选择均可删去，允许取固定次并集。

* 在整个频率平面任意选至多 $A^{.579}$ 个点。
* 第一侧任取至多 $A^{.2791}$ 个频率，第二侧全取。
* 第二侧任取至多 $A^{.2890}$ 个频率，第一侧全取。

确实 $z+\sigma\ge.58984,\ z\ge.28995,\ \sigma\ge.29989$。这些结论作用于 574 式 (3) 的一次样本配对，并未对 [561 式 (1)](561-deleting-additive-classes-at-both-primes.md) 的全部平移相关作相同断言。

再按全表的范数，两类异常大值
$|X|>A^{2\gamma}$ 或 $|Y|>A^\gamma$ 合计只有 $\lesssim C^2 A^{-4\gamma}$ 个。两类小值 $|X|< A^{-\gamma}$ 或 $|Y|<A^{-\gamma}$ 则直接用 $\sum |Y|,\sum |X|\lesssim C^2$。于是可只留
$$
           \boxed{\quad A^{-.0027}\le |X|\le A^{.0054},\qquad
                         A^{-.0027}\le |Y|\le A^{.0027}.\quad}       \tag{3}
$$
两种删法均使 (2) 左端 $\lesssim A^{-.0000575}$，实际取稍小幂节省即可。全表上只用二范数仍为 $H/\sqrt S$。因而还需估计 (3) 内的有符号配对。

[程序](check_577.py) 核对 52,432 个联合频率的六种 Parseval 配对，以及按两表乘积自选的 288 个子集。[JointFrequencyMasksOnTheSample.lean](JointFrequencyMasksOnTheSample.lean) 有 8 条局部代数定理。运行 `python -B -X utf8 collab/codex/check_577.py`。解析估计待独立复核。
