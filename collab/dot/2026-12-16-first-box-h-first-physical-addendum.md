# 固定右对 h-first Gram 补注：保留单位的物理反转及 R=S

[固定右对 Gram](2026-12-16-first-box-double-dg-right-gram.md) 的 §4 已给固定右坐标局部相关和主估计。本补注只替换其边界/计数的组织，并给出 $R=S$ 的角点；不重叙 §4。

**完全保留局部单位。** 对单位 $m=n(at-bs)$、单位 $c$，逐素数对中心三阶核做精确 $h$ 逆变换：
\[
\sum_{h\bmod p}1_{h\ne0}[L_p(h,m,c)+1/(p-1)]e_p(-v h)
 =p1_{v\ne0}[\mathrm{Kl}_{2,p}(cm/v)-1/(p-1)].
\]
这里 $L_p(h,m,c)=\sum_{x,y\bmod p}^*e_p(hx+my+c/(xy))$。在完整 $h$ 和里正交选 $x=v$，去掉 $h=0$ 值 $1$ 后加中心常数即得。按 CRT 并带原差商位移，直接反转到 $u=d+g\ell\asymp N$、$v=u\bar g\bmod Q$，其中 $(u,Q)=1$；剩前因子 $R/Q$。将 $m$ 的单位指示放进每条局部二阶核，故无须另外放宽任何 $h$ 单位边界；非单位 $n,k$ 在 primitive 部分本来补零。固定共同模式、先分离 $d/N$ 帽是 §4 的同一前提。

**同左素数的物理计数。** $M=YSH\gg Q$，同 $d$ 的闭式只留模 $Q$ 完整零频，primitive 二阶局部相关为 $p^2 1_{\alpha=\beta}-p-1-1/(p-1)$。这里两边参数相等当且仅当 $p\mid u g'-u'g$。任两枚相等即相同标签：$|u g'-u'g|\ll NG\ll\min(ds,dt,st)$，故该整数为零；$u/g$ 既约是因为 $\gcd(u,g)=\gcd(d,g)=1$。任一枚相等仅 $O(NG)$ 对每 $d$（固定 $g,g',\ell$，对 $\ell'$ 有一个模 $p$ 类），完整对角 $O(N)$。异 $d,d'$ 时零频由单左素数上的 primitive 平均严格消失；其他有效频率在四素数上皆单位，因为 $dd'B/M\ll\min(d,d',s,t)$。按 §4 的逐点固定右相关及 $d,d'$ 单边完整变换即可。保留这些单位后不需要 §4 单独列的 $H^2/N$ 等边界项。

**$R=S$ 仍满足所有尺度。** 此时 $Y=NB/S$、$M=YSH=NBH$；$M/(NB)=H\gg1$，$M/(N^2 S)\asymp SH/N\gg1$，$dd'B/M\asymp N/H\gg1$ 且 $N/H\ll\min(d,d',s,t)$，全为固定幂余，允许 Schwartz 尾和少量 $A^\epsilon$ 的窗放宽。于是原相同、异左两项归一为
\[
                         H\sqrt{SH/N}+H\sqrt N.
\]
第一项角点 $+.23417$；第二项角点 $h+z/2=+.29776$，低于 $R=A^{.303}$ 的 $+.2991675$。两项仍为正幂。这证明同一固定模式、全 $h$ 的 primitive 界，不把高 gcd 硬条与此式相交；若需要高 gcd 削除，走独立的精确投影链。
