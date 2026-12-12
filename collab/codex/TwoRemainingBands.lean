import ShortDualColumn

/-! Note 297. The bounds at the closed endpoints do not require enumeration. -/
namespace GoldbachCollab.MajorBridge

theorem band_one_geometry {w y z q : ℝ}
    (he : w=y+z) (hw : (572/1000) ≤ w) (hw' : w ≤ (586/1000))
    (hy : (256/1000) ≤ y) (hz : (316/1000) ≤ z)
    (hq : (538/1000) ≤ q) (hq' : q ≤ (542/1000)) :
    (30/1000) ≤ w-q ∧ w-q ≤ (48/1000) ∧
    (110/1000) ≤ w+q-1 ∧ w+q-1 ≤ (128/1000) ∧
    y ≤ (270/1000) ∧ z ≤ (330/1000) ∧
    2*y/5 ≤ w+q-1 ∧ w+q-1 ≤ 2*y/3 ∧
    3*w-q-1-y ≤ -(36/1000) ∧ 3*w/2-1 ≤ -(121/1000) ∧
    (7/32)*(w+q-1+y)-(w+q-1) ≤ -(26/1000) ∧
    7/64+z-q+(w+q-1)/2 ≤ -(34/1000) ∧
    w-q+2*(w+q-1)-w ≤ -(282/1000) := by
  repeat' first | apply And.intro | linarith

theorem band_one_spectrum {w y q : ℝ}
    (hw : w ≤ (586/1000)) (hy : y ≤ (270/1000)) (hq : (538/1000) ≤ q) :
    -1+w+3*y/2+max 0 (1/4+(w-q)/4-y)+
      max 0 (y/4+(25/32)*(1-2*q))/2 ≤ -(79/16000) := by
  have h₁ : max 0 (y/4+(25/32)*(1-2*q)) ≤ 13/1600 :=
    max_le (by norm_num) (by linarith)
  have h₂ : max 0 (1/4+(w-q)/4-y) ≤ (270/1000)-y :=
    max_le (by linarith) (by linarith)
  linarith

theorem band_two_correction {a x y z l d m : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hy : (256/1000) ≤ y) (hz : (3355/10000) ≤ z)
    (hw : y+z ≤ (6035/10000)) (hn : (9999/10000) ≤ a+x+y+z)
    (hn' : a+x+y+z ≤ 1) (hl : (127/1000) ≤ l) (hl' : 2*l ≤ z)
    (hd : d = min (x+z-l) (y+l)) (hm : m = max (x+z-l) (y+l)) :
    (195/1000) ≤ x ∧ (362/1000) ≤ d ∧ d ≤ m ∧
    m ≤ (439/1000) ∧ d ≤ (401/1000) ∧
    (561/1000) ≤ a+d ∧ a+d ≤ (601/1000) ∧ 2*d+a ≤ 1 := by
  rcases le_total (x+z-l) (y+l) with h|h
  · rw [min_eq_left h] at hd
    rw [max_eq_right h] at hm
    repeat' first | apply And.intro | linarith
  · rw [min_eq_right h] at hd
    rw [max_eq_left h] at hm
    repeat' first | apply And.intro | linarith

theorem band_two_correction_costs {a d q : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hd : (362/1000) ≤ d) (hd' : d ≤ (401/1000))
    (hq : (538/1000) ≤ q) (hq' : q ≤ (542/1000)) (hn : a+d ≤ (601/1000)) :
    (19/1000) ≤ a+d-q ∧ a+d-q ≤ (63/1000) ∧
    (99/1000) ≤ a+d+q-1 ∧ a+d+q-1 ≤ (143/1000) ∧
    7/64-1+(d+q)/2+2*a+3*(2/1000)/2 ≤ -(14/1000) ∧
    (7/32)*(a+d+q-1+2/1000+a)-(a+d+q-1) ≤ -(32/1000) := by
  repeat' first | apply And.intro | linarith

theorem band_two_long {a b e z g β h j t : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hz : (3355/10000) ≤ z) (hz' : z ≤ (344/1000))
    (hg : 0 ≤ g) (hg' : g ≤ e)
    (hβ : β=a+e) (hh : h=b+e-z) (hj : j=β+b+e+z-1) (ht : t=β-g) :
    (258/1000) ≤ β ∧ β ≤ (262/1000) ∧
    (194/1000) ≤ h ∧ h ≤ (2065/10000) ∧
    h-β ≤ -(535/10000) ∧ 2*h-b ≤ -(68/1000) ∧
    (1315/10000) ≤ j ∧ j ≤ (148/1000) ∧
    (199/1000) ≤ t ∧ t ≤ β ∧
    (705/10000) ≤ j-g ∧ j-g ≤ t ∧ j-g ≤ h ∧
    (7/32)*(h+t)-h ≤ -(94/1000) ∧
    j-g-h+(7/32)*(j-g+h-β) ≤ -(31/1000) ∧
    1/2-2*β ≤ -(16/1000) ∧ 1/2+h-3*β+g ≤ -(105/10000) ∧
    3*β+b+e-z-1 ≤ -(3/400) := by
  repeat' first | apply And.intro | linarith

theorem band_two_common {β h g : ℝ}
    (hg : 0 ≤ g) (hh : h ≤ β)
    (h₁ : 1/2-2*β ≤ 0) (h₂ : 1/2+h-3*β+g ≤ 0) :
    -g+max 0 (1/2-2*β+g)+max 0 (h-β+g) ≤ 0 := by
  apply (short_dual_common hg hh).trans
  exact max_le (le_refl _) (max_le h₁ h₂)

theorem band_two_equal {a h β g q : ℝ}
    (ha : (199/1000) ≤ a) (hh : h ≤ (2065/10000))
    (hb : (258/1000) ≤ β) (hg : 0 ≤ g) (hq : q ≤ (542/1000)) :
    -a+h/2-g/2+max 0 (1/2-2*β+g)/2+max 0 (2*q-1-g)/2 ≤ -(53/1000) := by
  have h₁ : max 0 (1/2-2*β+g) ≤ g := max_le hg (by linarith)
  have h₂ : max 0 (2*q-1-g) ≤ (84/1000) := max_le (by norm_num) (by linarith)
  linarith

theorem band_two_normalize {a b e z g β h j d : ℝ}
    (hβ : β=a+e) (hh : h=b+e-z) (hj : j=β+b+e+z-1) :
    2*((2*β-g)+(d+a)+(j-g)/2+h-(d+b+2*β)) =
      3*β+b+e-z-1-3*g := by linarith

end GoldbachCollab.MajorBridge
