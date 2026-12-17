# #478 moving-cusp shifted modifier: joint square-root polygon

This is a stronger **arithmetic window** for the already proved [exact moving-cusp comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-small-shift.md). Keep its original weight-two, unit physical b, formal physical d=E=1, trivial original Hecke divisor/no auxiliary/terminal, balanced smooth dyads, actual h/shifted ℓ/nonzero ν, and neutral-unmarked Θ scopes. As there let \(c=c_Rc_E\), \(u\mid c_R\), \(r_R=c_R/(c_R,\ell A_e)\), and \(w=r_R/(r_R,u)>1\). This note replaces the tiny pure w cutoff, **for the four baseline scale rows only**, by
\[
                              w^2\le c_R.
\]
It uses the same exact cusp partition, prime-weight masks, real arches, and moving-cusp Hecke joins, not a newly averaged spectral space. In particular the upper window can be \(w\) on scale \(A^{.014}\), and it is not restricted to the older fixed \(A^{.000200}\) cutoff. The genuine large-w sector \(w^2>c_R\) is not claimed.

Write \(z_R=\log_A c_R,\ z_E=\log_A c_E,\ z_u=\log_A u,\ z_w=\log_A w,\ z=z_R+z_E\). Keep the actual w in the **length** factor of that earlier proof, rather than uniformly extracting \(w^{1/4}\) from its square root. Its actual q₀ is at most \(c_Er_R\le c_Eu w\). The exact aggregate exterior cost is at most \(c_E\sqrt{u w}\), with at most w genuine resulting cusps after the original product-index regrouping. The relative prefactor cost exponent is thus \(z_E+z_u/2+3z_w/2\). The right length floor is
\[
         \frac{\sqrt{w}\,VT}{B L c_E^{3/2}c_R\sqrt u},
\]
whereas the infinity fixed norm, exceptional compensation and both arch scales are unchanged from the earlier note. Thus in the [divisible baseline ledger](2026-12-17-478-native-holo-uncut-common-two-address-third-shared-prime-reduced-modifier.md) replace the leading cost by the indicated prefactor and the shift in the right product-length term by
\[
                   -3z_E/2-z_R-z_u/2+z_w/2 .
\]
No other floor or exponent changes; there is no new physical loss in addition to these exact factors. In particular it would be incorrect also to add the former global \(7z_w/4\) debt.

The actual exponent region is
\[
  z_E,z_R\ge0,\quad z_E+z_R\le g,\quad
       0\le z_u,\ 0\le z_w\le z_R/2,\quad z_u+z_w\le z_R .
\]
The last inequality follows from \(w\mid c_R/u\). Its four vertices in \((z_u,z_w)\) at fixed \(z_R\) are \((0,0),(z_R,0),(0,z_R/2),(z_R/2,z_R/2)\); the \((z_R,z_E)\) vertices are \((0,0),(g,0),(0,g)\). These together with the original independent corners and \(\xi=0,H,T_{\max}\) suffice by convexity on each occupancy piece. The same \(d,e\) endpoint reduction and native debt .001492 apply. The finite checker uses twice-integral coordinates for the half vertices.

| h aperture | V cap | effective \(T_*\) cap | worst native exponent numerator /\(256\cdot10^6\) |
|---|---|---|---:|
| full | \(A^{.213700}\) | full | −58432 |
| \(A^{.006000}\) | \(A^{.284400}\) | full | −74112 |
| full | natural | \(A^{.332800}\) | −183744 |
| \(A^{.006000}\) | natural | \(A^{.404500}\) | −72064 |

Here full effective \(T_*\) is the original \(A^{.443100}\) ceiling and natural V is \(GS^2\). These are four full-spectrum shifted **large allowed w** bounds in the original comparison. They do not extend the four stronger large-\(c_R\) shelves from the small-w note. As a literal arithmetic example outside the old tiny cutoff, take a prime p with \(p^2\mid c_R,\ v_p(J_1)=1,\ p\nmid\ell A_e\); for the pure \(c_R=p^2\) case this gives \(w=p\) and \(w^2=c_R\), a genuine displaced p-power chart.

[Exact rational polygon corners](check_478_uncut_common_two_address_third_shared_prime_shift_polygon.py).
