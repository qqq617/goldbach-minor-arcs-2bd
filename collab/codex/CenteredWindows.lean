import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Note 290. Only inequalities for logarithmic coordinates. -/
namespace GoldbachCollab.MajorBridge

-- q is log_A(be), β is log_A(u*r₀), s is log_A(d).
def WindowCosts (q β s : ℝ) : Prop :=
  (13/100) ≤ s ∧ s ≤ (241/1000) ∧ β ≤ (44/100) ∧ q + (2/10000) ≤ β+s ∧
  2*β+s ≤ (9998/10000) ∧
  7/64 + β + q + 4*s + max 0 (1/4 - s) ≤ (1986/1000) ∧
  (7/32)*(2*β+3*s-1) - (β+s+q-1) ≤ -(6/1000) ∧
  2*β + q + 2*s - 2 ≤ -(217/1000)

theorem window_costs {q β s : ℝ} (hq : (538/1000) ≤ q) (hq' : q ≤ (542/1000))
    (hs : (13/100) ≤ s) (hs' : s ≤ (241/1000)) (hb : β ≤ (44/100))
    (h1 : q + (2/10000) ≤ β+s) (h2 : 2*β+s ≤ (9998/10000)) (h3 : β+3*s ≤ 10836/10000) :
    WindowCosts q β s := by
  unfold WindowCosts
  rw [max_eq_right (show 0 ≤ 1/4-s by linarith)]
  exact ⟨hs, hs', hb, h1, h2, by linarith, by linarith, by linarith⟩

-- Modes (a*p₁,1,d), (p₃,e,d), (p₃,1,d), with a prescribed switching rule.
theorem window_switch {b e z ν s : ℝ}
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hz : (316/1000) ≤ z) (hz' : z ≤ (344/1000)) (hn : ν ≤ (429/1000))
    (hs : (1375/10000) ≤ s) (hs' : s ≤ (241/1000))
    (hstart : b+e+(4/10000) ≤ ν+s)
    (hmid : 2*ν+b-z ≤ (9996/10000)) (hlast : z+b+3*e ≤ (9996/10000)) :
    WindowCosts (b+e)
      (if s ≤ b-z+(2/10000) then ν else if s ≤ b+e-z+(2/10000) then z+e else z) s := by
  have hq : (538/1000) ≤ b+e := by linarith
  have hq' : b+e ≤ (542/1000) := by linarith
  have hs0 : (13/100) ≤ s := by linarith
  split
  · exact window_costs hq hq' hs0 hs' (by linarith) (by linarith)
      (by linarith) (by linarith)
  · split <;> exact window_costs hq hq' hs0 hs' (by linarith) (by linarith)
      (by linarith) (by linarith)

theorem window_replacement {a b e t f : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (ht' : t ≤ f) (hf : f ≤ (139/1000)) (hgap : e+f+(4/10000) ≤ a) :
    e+t-a ≤ -(4/10000) ∧ a+b+e-1 ≤ -(257/1000) ∧
    a+2*b+e-t-1 ≥ (77/1000) ∧ b-t ≥ (340/1000) ∧
    -1+7/64+1/4+2*a+e+t ≤ -(38625/1000000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

-- A common sufficient set for both narrow boxes.
theorem window_first_two {a x z b e : ℝ}
    (ha : (1999/10000) ≤ a) (ha' : a ≤ (2001/10000)) (hx : (2019/10000) ≤ x) (hx' : x ≤ (2181/10000))
    (hz : (3209/10000) ≤ z) (hz' : z ≤ (3291/10000))
    (hb : b ≤ (4801/10000)) (he : e ≤ (601/10000)) :
    e+(139/1000)+(4/10000) ≤ a ∧ b+e+(4/10000) ≤ a+x+(139/1000) ∧
      2*(a+x)+b-z ≤ (9996/10000) ∧ z+b+3*e ≤ (9996/10000) ∧ a+x ≤ (429/1000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

-- w = y+z. The lower bound on ν+w is imposed only on the central portion.
theorem window_wide {a ν w z b e : ℝ}
    (ha : (199/1000) ≤ a) (hb : b ≤ (481/1000)) (he : e ≤ (61/1000))
    (hw : (583/1000) ≤ w) (hw' : w ≤ (595/1000))
    (hz : (316/1000) ≤ z) (hz' : z ≤ (3355/10000))
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1) :
    e+(1375/10000)+(4/10000) ≤ a ∧ b+e+(4/10000) ≤ ν+(1375/10000) ∧
      2*ν+b-z ≤ (9996/10000) ∧ z+b+3*e ≤ (9996/10000) ∧ ν ≤ (429/1000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

theorem window_last_scales {x b e : ℝ}
    (hx : (134/1000) ≤ x) (hx' : x ≤ (1401/10000)) (hb : (479/1000) ≤ b)
    (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000)) :
    4*x ≥ (536/1000) ∧ e-x ≤ -(73/1000) ∧ x+b+e-1 ≤ -(317/1000) ∧
    2*(x+e)-b ≤ -(768/10000) ∧ x+2*b+e-1 ≥ (151/1000) ∧
    (7/32)*(4*x+2*b-1)-(x+2*b+e-1) ≤ -(37/1000) ∧
    -2+7/96+2*(b+e)+6*x ≤ -(24/10000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith, by linarith⟩

theorem window_last_support {a x w : ℝ}
    (ha : (199/1000) ≤ a) (hw : (661/1000) ≤ w) (hn : a+x+w ≤ 1) :
    x ≤ (14/100) := by linarith

-- The short factor is now p₂, not p₃, in the middle interval.
theorem window_upper_band {ν w y z b e s : ℝ}
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hw : (652/1000) ≤ w) (hw' : w ≤ (656/1000))
    (hy : y ≤ z) (hz : z ≤ (344/1000)) (hyz : w = y+z)
    (hgap : y < (283/1000) ∨ (316/1000) < y)
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1)
    (hs : (1375/10000) ≤ s) (hs' : s ≤ (241/1000)) :
    (s ≤ (166/1000) → WindowCosts (b+e) ν (s+e)) ∧
    ((166/1000) ≤ s → s ≤ (200/1000) → WindowCosts (b+e) (y+e) s) ∧
    ((200/1000) ≤ s → WindowCosts (b+e) ν s) := by
  have hq : (538/1000) ≤ b+e := by linarith
  have hq' : b+e ≤ (542/1000) := by linarith
  have hy' : (316/1000) < y := hgap.resolve_left (by linarith)
  refine ⟨fun _ => ?_, fun _ _ => ?_, fun _ => ?_⟩
  all_goals apply window_costs hq hq' <;> linarith

-- The two tests at the endpoints cover the gap even if z is large.
theorem window_middle_band {ν w z b e s : ℝ}
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hw : (6035/10000) ≤ w) (hw' : w ≤ (606/1000)) (hz : (316/1000) ≤ z) (hz' : z ≤ (344/1000))
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1)
    (hs : (1375/10000) ≤ s) (hs' : s ≤ (241/1000)) :
    WindowCosts (b+e) ν (s+e) ∨ WindowCosts (b+e) ν s ∨
      WindowCosts (b+e) (z+e) s ∨ WindowCosts (b+e) z s := by
  have hq : (538/1000) ≤ b+e := by linarith
  have hq' : b+e ≤ (542/1000) := by linarith
  by_cases ha : 2*ν + s ≤ (93875/100000)
  · left
    apply window_costs hq hq' <;> linarith
  right
  by_cases hc : s ≤ (2066/10000)
  · left
    apply window_costs hq hq' <;> linarith
  right
  by_cases hd : s ≤ b+e-z+(2/10000)
  · left
    apply window_costs hq hq' <;> linarith
  · right
    apply window_costs hq hq' <;> linarith

theorem window_wedge {ν w z b e : ℝ}
    (hb : b ≤ (481/1000)) (he : e ≤ (61/1000)) (hw' : w ≤ (595/1000))
    (hz : z ≤ (3355/10000)) (hcross : 14814/10000 ≤ 2*w+z)
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1) :
    b+e+(4/10000) ≤ ν+(1375/10000) ∧ 2*ν+b-z ≤ (9996/10000) ∧
    z+b+3*e ≤ (9996/10000) ∧ ν ≤ (429/1000) := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

-- Remaining closed/open endpoints in the local three-prime problem.
theorem window_residual {y z w : ℝ} (hw : w = y+z) (hy : (256/1000) < y) (hz : (316/1000) < z)
    (hband : ((572/1000) < w ∧ w < (586/1000)) ∨ ((590/1000) < w ∧ w < (606/1000)) ∨
      ((652/1000) < w ∧ w < (667/1000)))
    (hA : ¬(w ≤ (595/1000) ∧ z ≤ (3355/10000) ∧ 14814/10000 ≤ 2*w+z))
    (hB : ¬((6035/10000) ≤ w ∧ w < (606/1000))) (hC : ¬((652/1000) < w ∧ w ≤ (656/1000)))
    (hD : w < (661/1000)) :
    ((572/1000) < w ∧ w < (5827/10000) ∧ 2*w+z < 14814/10000) ∨
    ((5915/10000) < w ∧ w < (6035/10000) ∧ ((595/1000) < w ∨ (3355/10000) < z)) ∨
    ((656/1000) < w ∧ w < (661/1000)) := by
  rcases hband with ⟨h1,h2⟩ | ⟨h1,h2⟩ | ⟨h1,_⟩
  · have hc : 2*w+z < 14814/10000 := lt_of_not_ge fun h =>
      hA ⟨by linarith, by linarith, h⟩
    exact Or.inl ⟨h1, by linarith, hc⟩
  · have hc : (595/1000) < w ∨ (3355/10000) < z := by
      by_cases h : w ≤ (595/1000)
      · exact Or.inr (lt_of_not_ge fun h' => hA ⟨h, h', by linarith⟩)
      · exact Or.inl (lt_of_not_ge h)
    right
    left
    exact ⟨by rcases hc with h | h <;> linarith, lt_of_not_ge fun h => hB ⟨h,h2⟩, hc⟩
  · exact Or.inr (Or.inr ⟨lt_of_not_ge fun h => hC ⟨h1,h⟩, hD⟩)

end GoldbachCollab.MajorBridge
