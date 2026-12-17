# 第一盒原 J：真标记 p 的整数比值

接 [原 J 的双中心 Gram](2026-12-16-first-box-native-j-double-centered.md)；沿真 \(U=Y,l=D,p=P_0,b=e\) 支。\(c=ur,\ r\asymp V_b=S/B,\ C_0=NV_b,\ F=N/P_l,\ J=C_0/P_l,\ V=S/R,\ p\sim R,\ C=NS=C_0 B,\ \mathscr D=V^3 H/B\)。全部采用共同 \(\beta\) 的原真单位条件及小公因子分组。先保持原双中心文中已线性删掉的 \(\nu_u=0\) 或 \(\nu_r=0\)。本篇另切真实 \(\nu/p\) 为整数的线性项；绝不把 p 依赖的筛当作共用右表，也不移用物理 \(l=l'\) 或旧对偶 \(t=0\)。

## 1. 真 p 整除 \(\nu\) 的线性项

先用原非零差表，尚不暂复零差。以 p 的单位代换，
\[
 S_c(m/p,-\nu)=S_c(m,-\nu/p),\qquad
 K_c^{(1)}(h)=\sum_{Q,k}\beta_{Q,k} S_c(Ak\bar Q,-h).
\]
若 \(p\mid\nu\)，取真实整数 \(h=\nu/p\)。始终让 p 筛留在真实线性项，写
\[
 W_{p\mid\nu}=\sum_c\frac B{J_c}
        \sum_h K_c^{(1)}(h)
        \sum_p w_p\widehat w_c(p h/J_c)G_r(p h),\qquad
 G_r(p h)=\sum_{g\sim G}w_g e_r(hp\bar g),
\]
并保留 \(h\) 的双单位掩码（p 是两模数单位）。在 \(p/R,hR/J\) 上平滑真帽 Fourier 分离，快速尾以倍段吸收。每模式 p,g 有统一有界权；只在第一个正 Cauchy 因子完成 \(h\bmod r\)，真长度 \(J/R\) 至多付 \(O(1+F/R)\) 个 r 周期。\(p/g\equiv p'/g'\ (r)\) 等价整数 \(p g'=p'g\)，因 \(R G\ll r\)。同 p 强迫同 g；不同真素数 p,p′ 强迫 \(g=p d,\ g'=p'd\)，正 d 至多 \(O(G/R)\)（当小于 1 时无解）。故完整能量 \(O_*(r R G)\)；包括 \(g\) 真的可整除 p 的情况。对 c 各模式系数一致，第二正平方可补满 h 模 c，应用无 p 的 #578 加性界后 Parseval：
\[
 \sum_{c,h\bmod c} |K_c^{(1)}(h)|^2\ll_* C_0^3 V^2 H^2
 \quad(\mathscr D\ll C_0^2).
\]
于是相对原 W 第一容量平方，节省
\[
         \ll_* (1+F/R)/F\ll_* 1/F+1/R.
\]
两真实 \(\nu\) 轴的掩码可在这个正因子内去掉而不踩不同有号交集。以后只保留 \(p\nmid\nu\)。之后可按双中心原论证在余下双单位 \(\nu\) 暂复零差：此时 Kloosterman 乘积为 1，原同一个 \(BH/(V P_l)\) 的 W 界用绝对值即适用于任意真 p 掩码。

以上只在原有号 W 删除真整数比值，未对任何中心化 Gram 或同类交集作推断。

[有限复验](check_first_box_native_j_marked_p.py) 检查相位、除数约束与归一端点；未形式化。