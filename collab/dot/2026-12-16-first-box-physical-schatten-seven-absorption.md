# 第一盒矩形：七素数项由已付低重数 Gram 吸收

延 [原矩形](2026-12-16-first-box-physical-schatten-rectangle.md)、[公共素数带](2026-12-16-first-box-physical-schatten-bands.md)、
[本原斜率格](2026-12-16-first-box-physical-schatten-lattice.md)、
[三重星](2026-12-16-first-box-physical-schatten-triple-star.md) 与 [六素数两单边](2026-12-16-first-box-physical-schatten-six-edges.md)。
这些已付所有 \(j\le6\)，总预算记 \(L=A^{o(1)}\mathcal V_4(1+H^2/S)\)。
这里吸收恰七枚右素数的两种布局（唯一重复素数位于相邻或相对两个角）。
充分条件只剩**八枚不同右素数的完整有号中心迹**。不是对八素数迹的估计，
也不是把七素数项独立界成 \(O(L)\)。

## 1. 同一包络与颜色

保留既定共同帽 \(T_s(c,x)\)。允许每个右素数乘一个模长 \(\le1\)
的复权（与 \(c\) 或物理位置无关），并固定原 \(s\nmid c\)。
对两组这样的权 \(\alpha,\beta\)，置
\[
   U_{\alpha,\beta}
       =\Pi_u\left[\sum_{s\ne t}\alpha_s\overline{\beta_t}
                           T_s\odot\overline{T_t}\right]\Pi_r
\]
在物理单位坐标取值；\(\Pi_v\) 为单位常数的补正交投影。
允许权在右素数子集上为零，故互异色类两表的逐元积和投影是其子类。
对所有 \(c\) 的矩阵族，记
\[
     \mathscr M=\sup_{\alpha,\beta}\sum_c\|U_{\alpha,\beta,c}\|_{S_4}^4,
     \qquad
     \mathscr D_8=\sup_{\alpha,\beta}|\text{这族矩阵的八素数有号迹项}|.
                                                                    \tag{1}
\]
两者有限；不在 \(\alpha,\beta\) 上引入独立位置权或人为挑选频率。
如需原帽的有限尾截断，可先按全有限频率写，尾再以任意高阶小量传递。

已付各布局的界可用于四角不同的此类有界色权：
频率桶、格、带和物理 Frobenius 计算只用统一帽与权包络。
有理重复时，原矩形 §2 的同一表平方收缩对混合权换为
两个不同投影谱行、列或单格的积，再用 Cauchy。
例如邻边相等固定 \(z\) 得 \(c^2\|P_1(z_u,:)\|_2\|P_2(z_u,:)\|_2\)，
对角相等得 \(c^2|P_1(z_u,z_r)P_2(z_u,z_r)|\)；
三标签合一及两边合一仍用相同桶与全能量。
任意交项以固定次数包含排除，既不假定正，也不要求不同角标签系数相等。

七素数型唯一重复的 \(p\) 用指定颜色，六单现角色用另外六个互异颜色；
取同一染色的迹再期望乘 \(7^7\)，恢复该布局。每角的频谱分母都不同，
且单现素数保证 \(\Delta\ne0\)，所以不把额外有理掩码插在矩阵中。
记重复 \(p\) 两角为 \(A_p,B_p\)，其各为 \(T_p\) 与另一个固定色类
聚合表的逐元积再投影，可含共轭与 \(p\) 权。余两角 \(C,D\)
各为两个不同色类的投影积，属于 (1) 的包络。

以下出现的堆叠二次能量，展开后最多六枚不同右素数：
两份 \(p,q\) 变量各在两个角出现；若 \(p=q\) 则同一素数出现四次。
其他四次出现都是单现色类的聚合，可有组内重复。
正式分割它们的精确相等型：若槽需相同素数，就共用素数变量；若需不同，
用额外独立染色精确恢复。有限个相等型和方向由各已付布局分别控制。
所有这类堆叠能量（含真正相等交项）因此 \(\lesssim L\)。
注意它们是堆叠后的完整投影矩阵二次能量，不是把 j≤6 每个同余模式
单独绝对相加。

## 2. 相邻七素数

适当循环/共轭后迹为 \(\sum_{c,p}\operatorname{Tr}(A_p B_p^* C D^*)\)
（共用的是列；共用行时转置）。设 \(Q_c=\sum_p A_p B_p^*\)。
由 Frobenius Cauchy 和 \(\|CD^*\|_F\le\|C\|_{S_4}\|D\|_{S_4}\)，
\[
  |\text{相邻型}|
       \le (\sum_c\|Q_c\|_F^2)^{1/2}
                 (\sum_c\|C\|_{S_4}^2\|D\|_{S_4}^2)^{1/2}
       \lesssim \sqrt{L\mathscr M}.
\]
第一能量就是 \(\sum_{c,p,q}\operatorname{Tr}(A_p B_p^* B_q A_q^*)\)
的循环表示，含至多六枚右素数（其四个单现槽可进一步相等）。

## 3. 对角七素数

迹写成 \(\sum_{c,p}\operatorname{Tr}(A_p C^* B_p D^*)\)。
先在 \(c,p\) 作 Frobenius Cauchy，得到
\[
 |\text{对角型}|\le
 \left(\sum_{c,p}\|A_p C^*\|_F^2\right)^{1/2}
 \left(\sum_{c,p}\|B_p D^*\|_F^2\right)^{1/2}.
\]
第一平方内和为
\[
 \sum_c \operatorname{Tr}\big((\sum_p A_p^*A_p) C^* C\big)
  \le \left(\sum_c\|\sum_p A_p^*A_p\|_F^2\right)^{1/2}
       \left(\sum_c\|C\|_{S_4}^4\right)^{1/2}
  \lesssim \sqrt{L\mathscr M}.
\]
另一平方同理。正堆叠的 Frobenius 能量展开仍为四角、有至多六素数，
域及投影都未改变。因此此型也 \(\lesssim\sqrt{L\mathscr M}\)。

## 4. 吸收

对 (1) 中任意权，完整迹分成 \(j\le6\)、\(j=7\)、\(j=8\)，
每项有理相等或 \(\Delta=0\) 的既付交项按原分割处理。合计有限布局并取上确界，
\[
                \mathscr M\le \mathscr D_8+ O(L+\sqrt{L\mathscr M})
                    \ll \mathscr D_8+L+\tfrac12\mathscr M ,
\]
末式中通过 Young 使 \(\mathscr M\) 的实际吸收系数不超过 \(1/2\)。
所以 \(\mathscr M\ll \mathscr D_8+L\)。同样由原分割可得反向
\(\mathscr D_8\ll\mathscr M+L\)（可不再吸收）。
八素数中的四个有理标签当然两两不同，且由单现右素数 \(\Delta\ne0\)；
不丢中心核的任何非同余部分。
若对 (1) 这个有界色权包络证明
\(\mathscr D_8\lesssim A^{.016}\mathcal V_4\)，则原矩形的 Schatten 充分条件成立。
目前没有此上界；不能从七素数吸收直接推出第一盒节省。


有限核查 `check_first_box_physical_schatten_seven_absorption.py`：
核随机小复矩阵的两种 Frobenius 堆叠恒等式与精确素数位置数。


## 5. 原权版本：随机着色噪声不需未知的一致界

上面的统一包络适合将来可对任意色权估计八素数项的情形。
如果原始右素数权具有额外分析结构（例如光滑素数权），其实只需对原权的
八素数项证明目标。下面在一次固定共同帽和原权 \(\alpha,\beta\) 下工作。
记原完整四次 \(M=\sum_c\|U_{\alpha,\beta,c}\|_{S_4}^4\)，
原有号八素数项 \(D_8(\alpha,\beta)\)，不再取上确界。

作第 1 节的七色独立着色。对每个颜色 \(i\) 令
\[
               \mathbf1_{\mathrm{col}(s)=i}=1/7+\varepsilon_i(s),
        \qquad\mathbb E\varepsilon_i(s)=0 .
\]
同一个右素数的不同色变量可以相关，不同右素数的颜色独立。
定义双线性（第二变元共轭线性）映射
\(U_{\gamma,\delta}=\Pi_u[\sum_{s\ne t}\gamma_s\bar\delta_t T_s\odot\bar T_t]\Pi_r\)，
从开始就保留 \(s\ne t\)。对于 \(i\ne j\)，色表
\(C=U_{\alpha\mathbf1_i,\beta\mathbf1_j}\) 等于
\[
    7^{-2}U_{\alpha,\beta}
      +7^{-1}U_{\alpha\varepsilon_i,\beta}
      +7^{-1}U_{\alpha,\beta\varepsilon_j}
      +U_{\alpha\varepsilon_i,\beta\varepsilon_j}.              \tag{2}
\]
若色布局共轭方向倒过来，则使用 \(U_{\beta,\alpha}=U_{\alpha,\beta}\) 的逐元
共轭（\(\Pi_u,\Pi_r\) 皆实），其 Schatten 范数相同；
整个迹形式或共轭均可直接估计。注意未用不带 \(s\ne t\) 的原平方替代 (2)。

任一误差表的四次迹，每个角至少有一个带中心选择器的右素数槽，
共至少四个带标槽。若一个带标槽所用素数只出现一次，
条件于其他所有素数颜色，该项精确期望为零。
在 \(j=8\) 所有槽单现；在 \(j=7\) 只有两个非单现槽，不足以覆盖四个标槽，
故两型均精确消去。这不要求在同一个素数处的选择器相互独立。
余下 \(j\le6\) 的有界权逐次实现值全部由已付低重数预算 \(O(L)\)。
因此误差各有 \(\mathbb E\sum_c\|U_{\rm err}\|_{S_4}^4\lesssim L\)，
按 \(L^4\) 三角（\(c\) 及染色共同）得
\[
         (\mathbb E M_4(C))^{1/4}
                           \le 7^{-2} M^{1/4}+O(L^{1/4}).      \tag{3}
\]
实际 \(C,D\) 两个色表均可用 (3)。固定同一染色，前两节的堆叠能量
依旧一致 \(\lesssim L\)，给界 \(\sqrt L(M_4(C)M_4(D))^{1/4}\)。
取染色期望，以概率 Hölder/ Cauchy 上界
\[
   \sqrt L(\mathbb E M_4(C)\,\mathbb E M_4(D))^{1/4}
                 \ll L+\sqrt{LM}.
\]
乘固定颜色恢复常数及有限布局数，Young 吸收 \(M\) 得
\[
       \boxed{\displaystyle M\ll |D_8(\alpha,\beta)|+L.}
\]
反向也由同一分割给 \( |D_8(\alpha,\beta)|\ll M+L\)。
因此现在只要求**原共同帽、原系数**的八素数有号迹，而不要求证明它
对所有未知素数权一致。已付低重数的有界权一致性仅用于随机着色噪声。
此改进并未估计原八素数迹本身。

有限核查 `check_first_box_physical_schatten_seven_coloring.py` 枚举
七、八素数的重复位置和所有中心标槽，并以精确有理概率检查随机着色消项。

